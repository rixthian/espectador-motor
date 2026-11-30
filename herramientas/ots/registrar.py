#!/usr/bin/env python3
"""Registro de los sellos de autoría en la blockchain de Bitcoin (OpenTimestamps).

Cada vez que corre:
  1. Lee los sellos del servicio de sellos (sellos.json).
  2. Para cada sello nuevo escribe una constancia (texto corto con la ruta, la huella
     SHA-384 del artículo, la firma del autor y la fecha) y la envía a los servidores
     gratuitos de OpenTimestamps. Solo viaja la huella de la constancia, nunca el texto.
  3. Para cada prueba pendiente pregunta si Bitcoin ya la confirmó y, si es así,
     guarda la prueba completa con su número de bloque, su fecha y la transacción de
     Bitcoin que la lleva (comprobada en un explorador público), para enlazarla.
  4. Para cada artículo sellado, registra también una huella por párrafo (una sola constancia
     por artículo), para poder probar con fecha aunque alguien copie solo una parte.
  5. Escribe sellos/ots/estado.json, que lee la ventana del sello en el blog.
  6. Escribe sellos/ots/obra.json con las fuentes y los mapas o documentos de cada
     artículo, que el panel de la Colección usa para la Valoración EEDH.

Cualquiera puede comprobar una constancia en https://opentimestamps.org subiendo el
archivo .txt y su prueba .ots.
"""
import base64
import hashlib
import html.parser
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.request

SELLOS = os.environ.get('EEDH_SELLOS', 'https://eedh-sellador.espectador-historias.workers.dev/sellos.json')
SITIO = 'https://www.eedh.us'
CARPETA = os.path.join('sellos', 'ots')
ESTADO = os.path.join(CARPETA, 'estado.json')


def leer_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'eedh-ots/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def ident(huella):
    """Nombre de archivo estable para un sello: depende solo de su huella."""
    return hashlib.sha256(huella.encode()).hexdigest()[:24]


def constancia(ruta, s):
    return (
        'El Espectador de historias\n'
        'Constancia de sello de autoría\n'
        '\n'
        f'Artículo: {SITIO}{ruta}\n'
        f'Huella SHA-384 del texto: {s["h"]}\n'
        f'Firma digital Ed25519 del autor: {s.get("f", "")}\n'
        f'Fecha del sello: {s.get("t", "")}\n'
        '\n'
        'Esta constancia está registrada en la blockchain de Bitcoin mediante OpenTimestamps.\n'
        'Para comprobarla, sube este archivo y su prueba (.ots) a https://opentimestamps.org\n'
    )


def bloque_bitcoin(ots_path):
    """Número de bloque de Bitcoin si la prueba ya está confirmada; None si sigue pendiente."""
    info = subprocess.run(['ots', 'info', ots_path], capture_output=True, text=True).stdout
    alturas = [int(x) for x in re.findall(r'BitcoinBlockHeaderAttestation\((\d+)\)', info)]
    return min(alturas) if alturas else None


def transaccion(ots_path, altura, vistas):
    """Transacción de Bitcoin que lleva la prueba al bloque `altura`, comprobada en mempool.space.

    El cliente escribe en `ots info` la línea "Transaction id ..." justo antes de la rama que
    termina en BitcoinBlockHeaderAttestation(altura); se toma esa y se confirma que de verdad
    está en ese bloque. Si no se puede comprobar ahora, devuelve None y se intenta otra vez.
    """
    info = subprocess.run(['ots', 'info', ots_path], capture_output=True, text=True).stdout
    ultima = None
    for linea in info.splitlines():
        m = re.search(r'Transaction id ([0-9a-f]{64})', linea, re.I)
        if m:
            ultima = m.group(1).lower()
            continue
        m = re.search(r'BitcoinBlockHeaderAttestation\((\d+)\)', linea)
        if not (m and ultima and int(m.group(1)) == altura):
            continue
        if ultima not in vistas:
            try:
                vistas[ultima] = leer_json(f'https://mempool.space/api/tx/{ultima}/status').get('block_height')
            except Exception:
                vistas[ultima] = None
        if vistas[ultima] == altura:
            return ultima
    return None


def fecha_bloque(altura):
    """Fecha del bloque (UTC) según mempool.space; vacía si no responde."""
    try:
        req = urllib.request.Request(f'https://mempool.space/api/block-height/{altura}',
                                     headers={'User-Agent': 'eedh-ots/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            h = r.read().decode().strip()
        b = leer_json(f'https://mempool.space/api/block/{h}')
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(b['timestamp']))
    except Exception:
        return ''


# ── Huellas por párrafo ──────────────────────────────────────────────────────
# Cada párrafo del artículo tiene su propia huella SHA-384. Todas van en una sola constancia
# que también se registra en Bitcoin. Así, si alguien copia solo un párrafo, ese párrafo
# también se puede probar con fecha. El texto se normaliza igual que en el blog: Unicode NFC,
# sin caracteres invisibles y con los espacios reducidos a uno.
INVISIBLES = {c: None for c in (0x200B, 0x200C, 0x200D, 0xFEFF, 0xAD)}
MINIMO_PARRAFO = 40


def normalizar(s):
    s = unicodedata.normalize('NFC', s).translate(INVISIBLES)
    return re.sub(r'\s+', ' ', s).strip()


def huella_texto(s):
    return 'sha384-' + base64.b64encode(hashlib.sha384(s.encode('utf-8')).digest()).decode()


class Parrafos(html.parser.HTMLParser):
    """Texto de cada <p> y <li>. Un salto de línea (<br>) también separa, como al copiar en el navegador."""
    BLOQUES = {'p', 'li'}
    OCULTOS = {'script', 'style', 'noscript', 'template'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lista, self.actual, self.dentro, self.oculto = [], [], 0, 0

    def cerrar(self):
        t = normalizar(''.join(self.actual))
        if len(t) >= MINIMO_PARRAFO:
            self.lista.append(t)
        self.actual = []

    def handle_starttag(self, tag, attrs):
        if tag in self.OCULTOS:
            self.oculto += 1
        elif tag in self.BLOQUES:
            if self.dentro:
                self.cerrar()
            self.dentro += 1
        elif tag == 'br' and self.dentro:
            self.cerrar()

    def handle_endtag(self, tag):
        if tag in self.OCULTOS and self.oculto:
            self.oculto -= 1
        elif tag in self.BLOQUES and self.dentro:
            self.cerrar()
            self.dentro -= 1

    def handle_data(self, data):
        if self.dentro and not self.oculto:
            self.actual.append(data)


def parrafos(contenido):
    p = Parrafos()
    p.feed(contenido)
    p.close()
    return p.lista


def contenidos_del_blog():
    """Contenido HTML de cada artículo, tal como lo entrega el blog (el mismo que lleva la huella del sello)."""
    salida, inicio = {}, 1
    for _ in range(40):
        j = leer_json(f'{SITIO}/feeds/posts/default?alt=json&max-results=25&start-index={inicio}')
        entradas = (j.get('feed') or {}).get('entry') or []
        for en in entradas:
            alt = next((l.get('href', '') for l in en.get('link', []) if l.get('rel') == 'alternate'), '')
            ruta = re.sub(r'^https?://[^/]+', '', alt).split('?')[0].split('#')[0]
            if ruta:
                salida[ruta] = (en.get('content') or {}).get('$t', '')
        total = int(((j.get('feed') or {}).get('openSearch$totalResults') or {}).get('$t', 0) or 0)
        if not entradas:
            break
        inicio += len(entradas)
        if inicio > total:
            break
    return salida


def constancia_parrafos(ruta, s, datos):
    lineas = [
        'El Espectador de historias',
        'Constancia de huellas por párrafo',
        '',
        f'Artículo: {SITIO}{ruta}',
        f'Huella SHA-384 del artículo sellado: {s["h"]}',
        f'El texto actual coincide con el sellado: {"sí" if datos["coincide"] else "no (el autor lo editó después)"}',
        f'Párrafos: {datos["n"]} (texto normalizado: Unicode NFC, sin caracteres invisibles, espacios simples)',
        f'Fecha de esta constancia: {datos["creado"]}',
        '',
    ]
    lineas += [f'Párrafo {i}: {h}' for i, h in enumerate(datos['parrafos'], 1)]
    lineas += [
        '',
        'Esta constancia está registrada en la blockchain de Bitcoin mediante OpenTimestamps.',
        'Para comprobarla, sube este archivo y su prueba (.ots) a https://opentimestamps.org',
        '',
    ]
    return '\n'.join(lineas)


# ── Medidas de la obra (Valoración EEDH) ─────────────────────────────────────
# Además de las palabras y las fotos de cada certificado, el panel de la Colección valora
# las fuentes consultadas y los mapas o documentos históricos de cada artículo.
OBRA = os.path.join(CARPETA, 'obra.json')
DOCUMENTO = re.compile(r'(?i)\b(mapas?|planos?|cartas?|portulano|atlas|documentos?|manuscritos?|acta|c[eé]dula|'
                       r'c[oó]dice|folio|partida de|facs[ií]mil|expediente|decreto|real orden|portada del|'
                       r'p[aá]gina \d+|tomo|grabado|edici[oó]n de 1[5-8]\d\d)\b')
PORTADA_IMG = re.compile(r'(?i)^\s*(car[aá]tula|cover)\b')


def contar_fuentes(c):
    """Entradas de la lista de fuentes del artículo (la primera, en español)."""
    m = re.search(r'<ul[^>]*class="[^"]*sl-fuentes[^"]*"[^>]*>(.*?)</ul>', c, flags=re.S)
    if m:
        cuerpo = m.group(1)
    else:
        h = re.search(r'<h[2-4][^>]*>(?:(?!</h[2-4]>).)*?(Fuentes|Bibliograf[ií]a|Referencias)(?:(?!</h[2-4]>).)*?</h[2-4]>'
                      r'\s*(?:<[^>]+>\s*)*?<(ul|ol)[^>]*>(.*?)</\2>', c, flags=re.S)
        if not h:
            return 0
        cuerpo = h.group(3)
    return len(re.findall(r'<li[\s>]', cuerpo))


def contar_mapas_documentos(c):
    """Imágenes de mapas, cartas, documentos o páginas de libros antiguos (sin la carátula)."""
    vistos, n = set(), 0
    for f in re.finditer(r'<figure[^>]*>(.*?)</figure>', c, flags=re.S):
        src = re.search(r'<img[^>]+src="([^"]+)"', f.group(1))
        if not src or src.group(1) in vistos:
            continue
        vistos.add(src.group(1))
        texto = html.unescape(re.sub(r'<[^>]+>', ' ', f.group(1))) + ' ' + ' '.join(re.findall(r'alt="([^"]*)"', f.group(1)))
        if DOCUMENTO.search(texto) and not PORTADA_IMG.search(texto):
            n += 1
    for im in re.finditer(r'<img[^>]+>', c):
        src = re.search(r'src="([^"]+)"', im.group(0))
        if not src or src.group(1) in vistos:
            continue
        vistos.add(src.group(1))
        alt = re.search(r'alt="([^"]*)"', im.group(0))
        texto = html.unescape(alt.group(1)) if alt else ''
        if DOCUMENTO.search(texto) and not PORTADA_IMG.search(texto):
            n += 1
    return n


def escribir_obra(contenidos):
    if not contenidos:
        return
    obra = {ruta: {'fuentes': contar_fuentes(c), 'mapas': contar_mapas_documentos(c)} for ruta, c in sorted(contenidos.items())}
    with open(OBRA, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obra, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print(f'Medidas de la obra: {len(obra)} artículos · {sum(x["fuentes"] for x in obra.values())} fuentes · '
          f'{sum(x["mapas"] for x in obra.values())} mapas o documentos')


def huellas_por_parrafo(sellos, estado):
    """Crea la constancia de párrafos de cada artículo sellado y recoge su confirmación en Bitcoin."""
    try:
        contenidos = contenidos_del_blog()
    except Exception as ex:
        print('No se pudo leer el blog para las huellas por párrafo:', ex)
        contenidos = {}
    escribir_obra(contenidos)
    nuevas = confirmadas = 0
    for ruta, s in sorted(sellos.items()):
        e = estado.get(ruta)
        if not e or not isinstance(s, dict) or not s.get('h'):
            continue
        pid = 'p' + ident(s['h'])
        txt = os.path.join(CARPETA, pid + '.txt')
        ots = txt + '.ots'
        lista = os.path.join(CARPETA, pid + '.json')
        pe = e.get('p') if isinstance(e.get('p'), dict) and e['p'].get('id') == pid else None
        if not pe or not os.path.exists(ots):
            contenido = contenidos.get(ruta)
            ps = parrafos(contenido) if contenido else []
            if not ps:
                continue
            datos = {
                'articulo': SITIO + ruta,
                'h': s['h'],
                'coincide': huella_texto(contenido) == s['h'],
                'creado': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                'n': len(ps),
                'parrafos': [huella_texto(x) for x in ps],
            }
            with open(lista, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(datos, f, ensure_ascii=False, indent=1)
                f.write('\n')
            with open(txt, 'w', encoding='utf-8', newline='\n') as f:
                f.write(constancia_parrafos(ruta, s, datos))
            r = subprocess.run(['ots', 'stamp', txt], capture_output=True, text=True)
            if r.returncode != 0 or not os.path.exists(ots):
                print('No se pudieron registrar los párrafos de', ruta, r.stderr.strip()[:200])
                for x in (txt, lista):
                    if os.path.exists(x):
                        os.remove(x)
                continue
            pe = {'id': pid, 'n': datos['n'], 'coincide': datos['coincide'], 'estado': 'pendiente', 'enviado': datos['creado']}
            nuevas += 1
        if pe.get('estado') != 'bitcoin':
            subprocess.run(['ots', 'upgrade', '--timeout', '20', ots], capture_output=True, text=True)
            if os.path.exists(ots + '.bak'):
                os.remove(ots + '.bak')
            altura = bloque_bitcoin(ots)
            if altura:
                pe.update({'estado': 'bitcoin', 'bloque': altura, 'fecha': fecha_bloque(altura)})
                confirmadas += 1
        e['p'] = pe
    print(f'Huellas por párrafo: {nuevas} constancias nuevas · {confirmadas} confirmadas ahora · '
          f'{sum(1 for v in estado.values() if isinstance(v.get("p"), dict))} artículos con huellas por párrafo')


def main():
    os.makedirs(CARPETA, exist_ok=True)
    try:
        sellos = leer_json(SELLOS)
    except Exception as e:
        print('No se pudo leer sellos.json:', e)
        return 1
    estado = {}
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding='utf-8') as f:
            estado = json.load(f)
    nuevos = confirmados = 0
    vistas = {}  # transacciones ya comprobadas en esta vuelta
    for ruta, s in sorted(sellos.items()):
        if not isinstance(s, dict) or not s.get('h'):
            continue
        i = ident(s['h'])
        txt = os.path.join(CARPETA, i + '.txt')
        ots = txt + '.ots'
        e = estado.get(ruta)
        if not e or e.get('h') != s['h']:
            e = {'h': s['h'], 'id': i, 'sello': s.get('t', ''), 'estado': 'pendiente'}
        if not os.path.exists(ots):
            with open(txt, 'w', encoding='utf-8', newline='\n') as f:
                f.write(constancia(ruta, s))
            r = subprocess.run(['ots', 'stamp', txt], capture_output=True, text=True)
            if r.returncode != 0 or not os.path.exists(ots):
                print('No se pudo registrar', ruta, r.stderr.strip()[:200])
                os.remove(txt)
                continue
            e['enviado'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
            nuevos += 1
        if e.get('estado') != 'bitcoin':
            subprocess.run(['ots', 'upgrade', '--timeout', '20', ots], capture_output=True, text=True)
            if os.path.exists(ots + '.bak'):
                os.remove(ots + '.bak')  # el cliente guarda una copia de la prueba vieja
            altura = bloque_bitcoin(ots)
            if altura:
                e.update({'estado': 'bitcoin', 'bloque': altura, 'fecha': fecha_bloque(altura)})
                confirmados += 1
        if e.get('estado') == 'bitcoin' and not e.get('tx') and e.get('bloque'):
            tx = transaccion(ots, e['bloque'], vistas)
            if tx:
                e['tx'] = tx  # la ventana del sello enlaza esta transacción
        estado[ruta] = e
    huellas_por_parrafo(sellos, estado)
    with open(ESTADO, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(estado, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print(f'{len(estado)} sellos · {nuevos} enviados ahora · {confirmados} confirmados ahora · '
          f'{sum(1 for v in estado.values() if v.get("estado") == "bitcoin")} en Bitcoin · '
          f'{sum(1 for v in estado.values() if v.get("tx"))} con su transacción')
    return 0


if __name__ == '__main__':
    sys.exit(main())
