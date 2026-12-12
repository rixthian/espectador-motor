# Diseño «Archivo» (12 dic 2026)

Rediseño de la portada y la cabecera para las paletas **Claro** y **Beige** (Oscuro no se tocó).
Escudo «H» azul y dorado con el nombre en letra de imprenta, menú limpio con raya de latón,
tarjetas sin cajas y títulos en Source Serif 4.

- **Dónde vive:** pegado al final del `<b:skin>` de la plantilla de Blogger, entre las marcas
  `DISENO-ARCHIVO` y `FIN DISENO-ARCHIVO`. `archivo.css` es una copia exacta de ese bloque.
- **Cómo deshacerlo:** Tema → Editar HTML → borrar el bloque entre las dos marcas → Guardar.
  También hay una copia de seguridad de la plantilla anterior descargada por Rodolfo (12 dic 2026).
- **Cómo probarlo sin publicar:** `captura.py` (carpeta `diseno-nuevo` del espacio de trabajo)
  carga la portada en vivo, inyecta el CSS y hace capturas en escritorio y móvil.
