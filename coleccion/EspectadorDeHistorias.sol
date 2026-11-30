// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {ERC721} from "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import {ERC2981} from "@openzeppelin/contracts/token/common/ERC2981.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";
import {Ownable2Step} from "@openzeppelin/contracts/access/Ownable2Step.sol";
import {ReentrancyGuard} from "@openzeppelin/contracts/utils/ReentrancyGuard.sol";
import {Strings} from "@openzeppelin/contracts/utils/Strings.sol";

/// Fuente de precio (interfaz de Chainlink).
interface IFuente {
    function latestRoundData() external view returns (uint80, int256, uint256, uint256, uint80);
    function decimals() external view returns (uint8);
}

/// @title El Espectador de historias: certificados de autoría
/// @notice Cada certificado corresponde a un artículo del blog. El certificado es un
/// coleccionable: no transfiere los derechos de autor del texto, que siguen siendo del autor.
/// El precio de venta directa sigue la «regla del vino»: crece con el largo del texto,
/// con sus fotos y con los años desde su publicación. Se fija en dólares y se paga en ETH
/// al cambio del día. El pago llega al autor en la misma operación.
contract EspectadorDeHistorias is ERC721, ERC2981, Ownable2Step, ReentrancyGuard {
    using Strings for uint256;

    struct Articulo {
        uint64 publicado; // fecha de publicación (segundos Unix)
        uint32 palabras;
        uint16 fotos;
        bool enVenta;
    }

    /// Importes en dólares con 6 decimales (20 $ = 20_000_000).
    struct Regla {
        uint64 base;
        uint64 porCienPalabras;
        uint64 porFoto;
        uint16 crecimientoAnualBps; // 1000 = 10 % al año
    }

    uint256 public constant MAX_ANTIGUEDAD_PRECIO = 1 days;
    uint256 public constant GRACIA_RED = 1 hours;
    uint256 public constant MAX_ANIOS = 100;
    uint96 public constant MAX_REGALIA_BPS = 1500;
    /// Gas máximo para entregar un pago; si no alcanza, el pago queda guardado para retirarlo.
    uint256 public constant GAS_PAGO = 60_000;

    IFuente public immutable fuenteEthUsd;
    IFuente public immutable fuenteRed; // estado de la red Base; address(0) en redes de prueba locales

    mapping(uint256 => Articulo) public articulos;
    Regla public regla;
    uint256 public total;
    string private _uriBase;
    bool public uriCongelada;
    /// Pagos que no se pudieron entregar al momento; el autor los retira cuando quiera.
    mapping(address => uint256) public pendiente;

    event Agregado(uint256 indexed id, uint64 publicado, uint32 palabras, uint16 fotos);
    event Vendido(uint256 indexed id, address indexed comprador, uint256 dolares, uint256 pagadoWei);
    event ReglaCambiada(uint64 base, uint64 porCienPalabras, uint64 porFoto, uint16 crecimientoAnualBps);
    event VentaCambiada(uint256 indexed id, bool enVenta);
    event UriCambiada(string uriBase);
    event UriCongelada();
    event PagoPendiente(address indexed a, uint256 monto);
    event Retirado(address indexed a, uint256 monto);

    error SinPermisoParaRenunciar();
    error NoEstaEnVenta(uint256 id);
    error YaNoEsDelAutor(uint256 id);
    error PagoInsuficiente(uint256 requerido, uint256 enviado);
    error PrecioNoDisponible();
    error RedEnPausa();
    error ReglaInvalida();
    error DatosInvalidos();
    error UriYaCongelada();
    error PagoFallido();
    error NadaQueRetirar();

    constructor(
        IFuente fuenteEthUsd_,
        IFuente fuenteRed_,
        string memory uriBase_,
        Regla memory regla_,
        uint96 regaliaBps,
        uint64[] memory publicado,
        uint32[] memory palabras,
        uint16[] memory fotos
    ) ERC721("El Espectador de historias", "EEDH") Ownable(msg.sender) {
        if (address(fuenteEthUsd_) == address(0)) revert PrecioNoDisponible();
        fuenteEthUsd = fuenteEthUsd_;
        fuenteRed = fuenteRed_;
        _uriBase = uriBase_;
        _ponerRegla(regla_);
        if (regaliaBps > MAX_REGALIA_BPS) revert ReglaInvalida();
        _setDefaultRoyalty(msg.sender, regaliaBps);
        _agregar(publicado, palabras, fotos);
    }

    // ── Lectura ──────────────────────────────────────────────────────────────

    /// Precio de hoy en dólares (6 decimales) según la regla del vino.
    function precioDolares(uint256 id) public view returns (uint256 p) {
        _requireOwned(id);
        Articulo memory a = articulos[id];
        Regla memory r = regla;
        p = uint256(r.base) + (uint256(r.porCienPalabras) * a.palabras) / 100 + uint256(r.porFoto) * a.fotos;
        uint256 edad = block.timestamp > a.publicado ? block.timestamp - a.publicado : 0;
        uint256 anios = edad / 365 days;
        uint256 resto = edad % 365 days;
        if (anios >= MAX_ANIOS) {
            anios = MAX_ANIOS;
            resto = 0;
        }
        for (uint256 i; i < anios; ++i) p = (p * (10_000 + r.crecimientoAnualBps)) / 10_000;
        p += (p * r.crecimientoAnualBps * resto) / (365 days * 10_000);
    }

    /// Precio de hoy en ETH (wei), al cambio del día.
    function precioEnWei(uint256 id) public view returns (uint256) {
        return _aWei(precioDolares(id));
    }

    /// Precio de hoy en dólares y en ETH, y si se puede comprar ahora mismo.
    function cotizar(uint256 id) external view returns (uint256 dolares, uint256 enWei, bool disponible) {
        dolares = precioDolares(id);
        enWei = _aWei(dolares);
        disponible = articulos[id].enVenta && _ownerOf(id) == owner();
    }

    function tokenURI(uint256 id) public view override returns (string memory) {
        _requireOwned(id);
        return string.concat(_uriBase, id.toString(), ".json");
    }

    /// Datos de la colección para los mercados.
    function contractURI() external view returns (string memory) {
        return string.concat(_uriBase, "coleccion.json");
    }

    function supportsInterface(bytes4 i) public view override(ERC721, ERC2981) returns (bool) {
        return super.supportsInterface(i);
    }

    // ── Compra directa ───────────────────────────────────────────────────────

    /// Compra el certificado al precio de hoy. Lo que sobre del pago se devuelve.
    function comprar(uint256 id) external payable nonReentrant {
        address autor = owner();
        if (!articulos[id].enVenta) revert NoEstaEnVenta(id);
        if (_ownerOf(id) != autor) revert YaNoEsDelAutor(id);
        uint256 dolares = precioDolares(id);
        uint256 requerido = _aWei(dolares);
        if (msg.value < requerido) revert PagoInsuficiente(requerido, msg.value);

        articulos[id].enVenta = false;
        _transfer(autor, msg.sender, id);

        (bool ok, ) = payable(autor).call{value: requerido, gas: GAS_PAGO}("");
        if (!ok) {
            pendiente[autor] += requerido;
            emit PagoPendiente(autor, requerido);
        }
        if (msg.value > requerido) {
            uint256 cambio = msg.value - requerido;
            (ok, ) = payable(msg.sender).call{value: cambio, gas: GAS_PAGO}("");
            if (!ok) {
                pendiente[msg.sender] += cambio;
                emit PagoPendiente(msg.sender, cambio);
            }
        }
        emit Vendido(id, msg.sender, dolares, requerido);
    }

    /// Retira los pagos que no se pudieron entregar al momento.
    function retirar() external nonReentrant {
        uint256 m = pendiente[msg.sender];
        if (m == 0) revert NadaQueRetirar();
        pendiente[msg.sender] = 0;
        (bool ok, ) = payable(msg.sender).call{value: m}("");
        if (!ok) revert PagoFallido();
        emit Retirado(msg.sender, m);
    }

    // ── Solo el autor ────────────────────────────────────────────────────────

    function agregar(uint64[] calldata publicado, uint32[] calldata palabras, uint16[] calldata fotos)
        external
        onlyOwner
    {
        _agregar(publicado, palabras, fotos);
    }

    function cambiarRegla(Regla calldata r) external onlyOwner {
        _ponerRegla(r);
    }

    function ponerEnVenta(uint256[] calldata ids, bool enVenta) external onlyOwner {
        for (uint256 i; i < ids.length; ++i) {
            _requireOwned(ids[i]);
            articulos[ids[i]].enVenta = enVenta;
            emit VentaCambiada(ids[i], enVenta);
        }
    }

    function cambiarRegalia(uint96 bps) external onlyOwner {
        if (bps > MAX_REGALIA_BPS) revert ReglaInvalida();
        _setDefaultRoyalty(owner(), bps);
    }

    function cambiarUri(string calldata uriBase_) external onlyOwner {
        if (uriCongelada) revert UriYaCongelada();
        _uriBase = uriBase_;
        emit UriCambiada(uriBase_);
        emit BatchMetadataUpdate(1, total);
    }

    /// Deja la dirección de los datos fija para siempre.
    function congelarUri() external onlyOwner {
        uriCongelada = true;
        emit UriCongelada();
    }

    /// Evita dejar la colección sin dueño por accidente.
    function renounceOwnership() public view override onlyOwner {
        revert SinPermisoParaRenunciar();
    }

    // ── Interno ──────────────────────────────────────────────────────────────

    event BatchMetadataUpdate(uint256 _fromTokenId, uint256 _toTokenId);

    function _agregar(uint64[] memory publicado, uint32[] memory palabras, uint16[] memory fotos) internal {
        uint256 n = publicado.length;
        if (n == 0 || palabras.length != n || fotos.length != n) revert DatosInvalidos();
        address autor = owner();
        for (uint256 i; i < n; ++i) {
            if (publicado[i] == 0) revert DatosInvalidos();
            uint256 id = ++total;
            articulos[id] = Articulo(publicado[i], palabras[i], fotos[i], true);
            _mint(autor, id);
            emit Agregado(id, publicado[i], palabras[i], fotos[i]);
        }
    }

    function _ponerRegla(Regla memory r) internal {
        if (r.base == 0 || r.crecimientoAnualBps > 5000) revert ReglaInvalida();
        regla = r;
        emit ReglaCambiada(r.base, r.porCienPalabras, r.porFoto, r.crecimientoAnualBps);
    }

    function _aWei(uint256 dolares6) internal view returns (uint256) {
        if (address(fuenteRed) != address(0)) {
            (, int256 caida, uint256 desde, , ) = fuenteRed.latestRoundData();
            if (caida != 0 || desde == 0 || block.timestamp - desde <= GRACIA_RED) revert RedEnPausa();
        }
        (, int256 px, , uint256 actualizado, ) = fuenteEthUsd.latestRoundData();
        if (px <= 0 || actualizado == 0 || block.timestamp - actualizado > MAX_ANTIGUEDAD_PRECIO) {
            revert PrecioNoDisponible();
        }
        uint256 d = fuenteEthUsd.decimals();
        // dólares(6 dec) → wei: dolares6 * 1e12 * 10^d / precio(d dec)
        return (dolares6 * 1e12 * (10 ** d)) / uint256(px);
    }
}
