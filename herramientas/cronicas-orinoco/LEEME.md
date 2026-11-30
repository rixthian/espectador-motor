# Serie «El Orinoco de los misioneros» (Serie 2): documentación

Estado a 30 de noviembre de 2026: **serie cerrada, 20 crónicas**, publicadas en eedh.us.
La Crónica 20, «Lo que callan las fuentes», cierra la serie y enlaza las 19 anteriores.

## Qué hay en esta carpeta

- `Plan_cronicas_Lemmo.md`: mapa de fuentes sacado de la tesis de Angelina Lemmo, «Historiografía colonial de Venezuela». Es solo una guía: las crónicas se escriben desde fuentes originales de dominio público, no desde el libro. Tiene 36 crónicas en tres series.
- `orinoco/` a `orinoco7/`: los scripts de cada crónica.
  - `contenido_gN.py`: el texto bilingüe (ES/EN), figuras, palabras, mitos, línea de tiempo, fuentes y ficha.
  - `build_gN.py`: arma el HTML de Blogger a partir del contenido.
  - `coverN.py`: dibuja la carátula (1200×675, plantilla única azul marino y dorado, línea roja inferior).
- Las carátulas terminadas están en `imagenes/<tema>/caratula-NN.jpg`.

Nota: en los scripts, N es el número de trabajo interno y no siempre coincide con el número público de la crónica.

## Índice de las 20 crónicas

Dirección: `https://www.eedh.us/2026/11/cronica-N-el-orinoco-de-los-misioneros.html`

1. El jesuita que quiso sacar un río a la luz (Gumilla)
2. El raudal que no se dejaba pasar
3. Fray Antonio Caulín y la Nueva Andalucía
4. El Casiquiare, el camino que no se creía
5. Gilij y las lenguas del Orinoco
6. Los capuchinos catalanes en Guayana
7. Los franciscanos de Píritu en el Caura
8. Un discípulo de Linneo en el Orinoco
9. Ocho jesuitas y un pliego sellado
10. Los huesos de Ataruipe
11. Andalucía en el Orinoco
12. ¿Quién fundó La Esmeralda?
13. El lago que no estaba
14. Fuego en el Cuyuní
15. Medewadi, el río y sus pueblos
16. Centurión y la noche de 1775
17. José de Oviedo y Baños, el hombre que escribió Venezuela
18. Oviedo y Baños: las ciudades que caminaron
19. José Gumilla y «El Orinoco ilustrado»
20. Lo que callan las fuentes (cierre)

## Reglas de la serie

- Antes de publicar, se muestra el borrador a Rodolfo y se espera su visto bueno.
- Nivel «Smithsonian»: todo se verifica contra las fuentes y las discrepancias se dicen.
- Historia delicada: se cuenta entera, con las distintas versiones. Las voces críticas van en una parte aparte.
- Bilingüe, español e inglés, en la misma página.
- Una carátula con la plantilla única y al menos 3 imágenes públicas. Si una imagen tiene derechos, se simula con el generador.
- Ficha tipo Wikipedia con «Documento de archivo: No consultado», barra de audio lectura. Sin exámenes y sin «Aura».
- Revisión con texto limpio: cero marcas, sin rayas largas, y nunca el nombre «Palestina».
- Si se usan mapas, la Guayana Esequiba se muestra como parte de Venezuela y se rotula solo «Guayana Esequiba».

## Cómo se publica una crónica

1. Escribir `contenido_gN.py` y construir con `build_gN.py` (variable `HASH`).
2. Hacer `commit` y `push` de **todas** las imágenes, incluida la carátula, **antes** de calcular el `HASH`. Las imágenes se sirven por jsDelivr fijadas a ese `HASH`.
3. Revisar: texto limpio, imágenes cargan, vista previa con imágenes incrustadas para Rodolfo.
4. Con su aprobación, copiar el HTML a `_tmp/postNN.html`, subirlo, y pegarlo en el editor de Blogger con el navegador integrado. Publicar y confirmar.
5. Verificar en vivo: imágenes, ficha, barra de lectura, secciones, y que no aparezca «Palestina».
6. Borrar `_tmp` del almacén.

## Estado del libro de Lemmo

En pausa (30 nov 2026), no terminado, por rotar a otros libros. Avance cerca del 40 % del plan de 36 crónicas.

- Serie 1, El Dorado: 5 o 6 de 11.
- Serie 2, El Orinoco de los misioneros: cerrada (8 de los 14 temas del plan, más 12 crónicas extra).
- Serie 3, Venezuela vista por los viajeros: sin empezar.
- Pendientes de la Serie 2 sin escribir: Gilij contra los despreciadores, Pelleprat, Ruiz Blanco, Martí, los jesuitas de los Llanos, Cumaná y Margarita. Funes (1913) queda aparte.
- Hoja de cálculo con el avance: https://claude.ai/artifact/4yjKnquJD2kWg7CfE62Koa

## Cosas conocidas

- Las carátulas de las crónicas 1 a 4 están solo en español.
- Hay una numeración doble de «Crónica II» entre series.
- No volver a ejecutar `linea_roja.py`: la línea roja ya está aplicada a las carátulas.
