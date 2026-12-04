
## 2-dic-2026 — Calidad de fuentes en V-06 (corrección de Rodolfo)
- Aporrea, La Patilla, La Izquierda Diario, clubensayos, tesis de grado y el PDF de Vidovic solo orientan. Nunca sostienen un dato.
- Para huelgas y leyes laborales de 1936-37 lo que sostiene es: la Gaceta Oficial, la Serie Legislativa de la OIT, los informes de ingenieros (AIME en onemine.org), la prensa de la época y revistas académicas (JLAS).
- FRUS 1936/1937 vol. V sobre Venezuela es solo comercio. No buscar ahí la huelga.
- Dato de método: comprobar la aritmética de fechas entre fuentes (14-dic a 25-ene = 42 días, igual que dice AIME 1936).
- El texto de la ley de 1936 no está libre en línea. Puertas: Gaceta del 16-jul-1936, edición oficial de 1939, Serie OIT, Anuario OIT 1938-39.
- Ley del Trabajo de 1928: el texto de época es libre (BLS Boletín 549, 1931, traducción al inglés, FRASER). No hace falta fiarse de resúmenes del libro. Pendiente: confirmar artículos con el PDF. Ojo: la herramienta de lectura da resúmenes, no el texto; para citar un artículo hay que abrir la página del PDF.
- Ley de 1936: texto sin copia libre (Justia no la indexa). Seguir con Gaceta/hemeroteca u OIT.
- Anuario de la OIT 1936-37 (libre en webapps.ilo.org): fuente de época para la ley de 1936 (jornada 8 h / 48 semanales vs 9 h en 1928). WebFetch lee en bloques de 100.000 caracteres: para un PDF grande hay que pedir los 5 bloques con offset y avisar que lo que no aparece no está confirmado. No dice nada sobre sindicatos ni huelgas.
- La ley de 1990 deroga la de 1936 (NATLEX/OIT). Respalda el título «La ley que nadie retiró».
- Prensa de la época de la huelga 1936-37: Papers Past, Trove y Chronicling America no devolvieron notas sobre Venezuela en dic-1936/ene-1937 (sí sobre México y Trinidad). No inventar «cobertura de prensa». Las puertas reales son Lucena (1982), despachos del Departamento de Estado y El Universal del 21-ene-1937.
- Cuidado con una nota de Time sobre una huelga petrolera venezolana: es de otra década; no es de 1936.
- Cifra a no heredar: «cientos de obreros muertos» (JWSR, sin fuente primaria y sin ligarla a la huelga). Sin verificar.
- Lucena (1982) no está libre. Los despachos del Departamento de Estado (831.6363, 836.6, 850.4) están en NARA y no en línea; se anotaron sus referencias para pedirlos.
- La herramienta de lectura de PDF largos resume por bloques de 100.000 caracteres y puede dar versiones distintas del mismo dato («por día» / «por hora»). Para cifras y decretos hay que abrir la página, no fiarse del resumen.

## V-06: escritura (2-dic-2026)
- El esquema propio traía errores que se cazaron antes de enseñarlo: una cuenta de días (el 14-dic-1936 está 3 días ANTES del aniversario del 17-dic-1935, no después), cifras de producción, un congreso con fecha y una cita que no estaban en las notas verificadas. Regla: antes de enviar un esquema, contrastar cada cifra y cada cita con la ficha.
- Aritmética de fechas de la huelga: 14-dic a 25-ene = 42 días de diferencia (43 contando ambos extremos); 11-dic a 22-ene también da 42/43; 11-dic a 26-ene da 46/47; 14-dic a 22-ene da 39. Dos pares de fechas distintos pueden dar la misma duración, así que la duración no prueba las fechas.
- Del 17-dic-1935 al 14-dic-1936 hay 363 días (1936 fue bisiesto).
- Texto de 1928 confirmado contra el PDF del Boletín 549: art. 9 (nueve horas), art. 10 (ocho solo bajo tierra en minas), sin tope semanal, arts. 38 a 41 (huelga), art. 42 (asociaciones), art. 4 (inspección posible), sin artículo sobre contratos colectivos.
- No afirmar la edad ni la profesión de Caldera en 1936 («joven abogado»): no está verificado. Se dejó «entonces muy joven».
- No se puede generar imagen nueva si se agota la cuota gratuita de ZeroGPU en Hugging Face (error «quota exceeded»); se reutilizaron ilustraciones simuladas ya hechas con pies honestos. Pendiente: generar ilustraciones nuevas cuando haya cuota.
- Se descartó el mapa de la cuenca del Lago: sin datos verificados de ubicación en nuestras fuentes, no se dibuja.

## V-06: publicación (2-dic-2026)
- Título sin «Crónica N»: las crónicas de «Petróleo y poder» (V-04, V-05) se publican con título propio; etiquetas usadas: Chronicles, Crónicas, Historia de Venezuela, Petróleo.
- Método que funciona: subir el HTML a `_tmp/post_p3.html` del repositorio, abrir entrada nueva desde «Create New Post» (la URL `/post/create/...` da 404), `CodeMirror.setValue` con el texto traído de raw.githubusercontent, título con `fill`, etiquetas escritas separadas por comas en Post settings, Publish y Confirm.
- `tabs.get` imprime un volcado enorme cuando el editor tiene el HTML cargado: usar `tabs.switch` (no imprime) y `tabs.create('about:blank')` + `goto`. Límite de 5 pestañas: cerrar las viejas.
- La página en vivo no muestra las clases `sl-sec`/`cr6-ficha` en el HTML crudo (igual que V-05): la plantilla las reconstruye; se verifica por texto, títulos y URLs de imágenes.
- Verificación por servidor: texto ES y EN presentes, 13 imágenes de jsDelivr con código 200. El navegador del Mac dio ERR_CERT_AUTHORITY_INVALID en eedh.us: no se salta; queda pendiente la revisión visual.

## V-07: fuentes y auditoría (3-dic-2026)
- Los telegramas del Departamento de Estado (FRUS, history.state.gov) son la puerta libre más sólida para 1945 y 1948: cada documento se abre por su número (`frus1948v09/d103`). Fuente de EE. UU.: se dice siempre quién habla y desde dónde.
- Los artículos del Boletín de la Academia Nacional de la Historia están libres en biblat.unam.mx (ruta `hevila/BoletindelaAcademiaNacionaldelaHistoriaCaracas/AÑO/volN/noN/N.pdf`). WebFetch da resumen, no texto: antes de citar una cifra, reabrir la página.
- Rodríguez (1999) fue secretario de un dirigente de AD: se avisa en el texto. Una versión «de parte» entra marcada.
- Las páginas de search.library.wisc.edu (FRUS escaneado) dan «browser not allowed» a WebFetch; el extracto del buscador sí muestra frases sueltas. Usar history.state.gov cuando exista.
- El libro de Valente se contradice a sí mismo sobre la CTV (texto: huelga 1949; cuadro: 1949 tras el golpe), y atribuye a AD un origen en el trienio (AD es de 1941). Regla: cada fecha de organización se contrasta con la de su fundación.
- Los números de la Constituyente de 1946 vienen del archivo del CSE vía López Maya, con cifra oficial de participación (86,5 %) y recálculo de la autora (84,57 %): se muestran los dos.
- Para elegir entre dos pares de resultados de 1947 (Machado 38.587 o 36.514) falta la Gaceta Oficial 22.507.

## V-07: escritura y armado (3-dic-2026)
- Cuota gratuita de imágenes con IA (ZeroGPU) agotada otra vez: V-07 sale con 3 ilustraciones simuladas ya hechas (pies honestos: «escena imaginada», «no es de 1948») más 4 gráficas propias. Pendiente: fotos simuladas nuevas (cola de votantes, cuartel, radio) cuando haya cuota.
- La auditoría del propio borrador cazó más de 10 afirmaciones sin respaldo (siete miembros de la Junta, «dos años y once días», quién mató a Delgado Chalbaud, la visita del agregado aéreo). Regla: tras escribir, reabrir cada documento FRUS citado y comparar frase por frase.
- Plazo del ultimátum (FRUS 103): vencía el 23-nov-1948 y se cumplió con un día de retraso; Delgado Chalbaud «salió con Barrios» como último esfuerzo.
- Tres años, un mes y seis días entre los golpes (18-oct-1945 a 24-nov-1948). Gallegos: 9 meses y 9 días en el cargo.
- Pequeñas discrepancias aún no mostradas: electores inscritos 1.621.607 (López Maya) frente a 1.621.687 (Nohlen).
- Importar `charts_p3` regenera las gráficas de V-06 (inofensivo).
- Armado: `build_p4.py` (copia de build_p3) con numeración romana hasta XIV; se necesita `HASH` del commit con las imágenes ya subidas.

## V-07: publicación (3-dic-2026)
- Etiquetas: escribirlas en el cuadro «Separate labels by commas» antes de publicar NO las guardó (la entrada salió sin etiquetas). Se arregló reabriendo la entrada, escribiéndolas con `pressSequentially`, Enter y botón «Update»; el feed confirmó las cuatro. Regla: tras publicar, comprobar las etiquetas en el feed (`/feeds/posts/default?alt=json`).
- Con `browser_repl`, los primeros resultados de `tabs.getActive/create` imprimen una página enorme: guardar la variable `tab` y reutilizarla.

## Indexación y alojamiento (3-dic-2026)
- Paso final de toda publicación: pedir la indexación en Search Console, siempre en la propiedad de dominio `sc-domain:eedh.us` (no en las de prefijo). Inspeccionar la URL, ver la prueba en vivo y pulsar «Solicitar indexación». La cuota es de unas 10 al día: se reparte entre lo nuevo y lo pendiente, empezando por lo nuevo.
- Google es quien decide: pedir indexación acelera, no garantiza. Al 3-dic, 28 páginas indexadas y 109 no, la mayoría por ritmo de Google («rastreada, sin indexar» / «descubierta») más entradas inofensivas (?m=1, redirecciones, 404).
- «Redirect error» que Search Console mostraba en entradas nuevas era dato viejo, de cuando el dominio aún pasaba por el WordPress de GoDaddy. La prueba en vivo da «URL disponible, puede indexarse» y `curl` responde 200 sin redirecciones. Regla: ante un error de Google, mirar primero la prueba en vivo y `curl -IL`, no el último rastreo.
- Lección del apex/caché: el navegador enseñó el WordPress antiguo en eedh.us por caché; el servidor ya redirigía a www. Comprobar siempre con `curl`, no con lo que se ve en un navegador.
- WordPress administrado de GoDaddy (plan de eedh.us) eliminado el 3-dic-2026 a petición de Rodolfo, sin copia. Dominios, correo y DNS de Cloudflare quedan intactos. GoDaddy exige confirmar por correo («Sí, deseo eliminar»): esa parte la hace él.
- En GoDaddy no hay interruptor de autorenovación por producto: solo «Cancelar plan» o «Cancelar dominio». Para que no se cobre nada solo, quitar la tarjeta en «Métodos de pago».
- El panel integrado del navegador puede quedar en formato estrecho: el cuadro «Inspect any URL» de Search Console queda oculto tras el icono de la lupa; hay que pulsarla primero.

## V-08 (3-dic-2026)
- Valente (1979) no menciona el Pacto de Punto Fijo, a Larrazábal ni a la Junta; sobre 1958 afirma cosas que se contrastan (huelgas que frenan intentos; AD y COPEI «socios» en 1958).
- Plebiscito: 15-dic-1957 (despacho de la Embajada + Filippi 1993); circulan tres fechas erradas. 39 días hasta la caída.
- Julio de 1958: dos versiones que no se concilian (testigo vs. NIE 89-58). La palabra «intento» va entre comillas.
- Gancho nuevo: decreto petrolero del 19-dic-1958 (49 días tras el Pacto), con FRUS VE-16/VE-19 y Time. El anexo del Pacto (programa mínimo) queda como puerta abierta.
- Nulos del 7-dic-1958: 111.220 vs 104.732; la participación de 93,42 % cuadra con la primera, sin cerrar la duda.
- Time atribuye a Betancourt el 50-50 de 1945; choca con el 12-nov-1948 de la V-07; no se usó.
- Lección de proceso: Rodolfo avisó que las fotos se repiten entre crónicas; hay que tener fotos nuevas por crónica antes de armar la página, o decirlo desde el principio.

## V-09 (3-dic-2026, primera tanda de fuentes)
- Casi todo lo abierto en línea sobre la guerrilla es de EE. UU. (FRUS, CIA, estudios del Ejército). Eso es una voz; hay que buscar las de los alzados y las de los gobiernos de la época antes de escribir.
- Valente (1979) compacta en una página lo que tiene tres versiones (huelga de 1960, «91 %» de 1963, «derrota en 1965», «sin represión extrema»): cada una se contrasta por separado.
- Cifras de muertos de 1962 solo aparecen en fuentes secundarias y no coinciden; no se publican como hecho.
- WebFetch a veces devuelve la portada en lugar del documento (CIA, «Cuban Subversive Activities»): no contar un documento como leído si no se vio su texto.

## V-04 (3-dic-2026, cierre de puertas)
- Un título bonito puede ser inexacto: «el subsuelo cambió de dueño» no es cierto (la Nación siempre fue la dueña; cambió el negocio). Revisar cada título contra la fuente primaria antes del esquema.
- Una fuente de 1976 (SIC) decía que la palabra «nacionalización» no aparece en la ley; el texto en Justia la tiene (art. 6 Cuarta y art. 24). Un comentario de época no sustituye el texto de la ley.
- «Petroven» era el nombre de uso en 1975-76 (Departamento de Estado, SIC, Bureau of Mines); Valente no se equivocó. Antes de llamar «error» a algo, mirar el uso de la época.
- «1-ene-1975 / 101 millones» en Valente es el hierro. Al auditar cifras, ubicar de qué sector habla cada párrafo.
- Una opinión de 2025 («sin incidente con EE. UU.») choca con los telegramas de 1975 (gestiones y desacuerdo sobre el estándar de compensación). Los documentos de la época mandan.
- Dos fuentes primarias de Washington difieren con una venezolana sobre cuántas empresas aceptaron el 28-oct («todas menos dos» vs. «una excepción»): se muestra la discrepancia, no se elige.
- FRUS llama «ley» a un decreto; un índice escaneado imprime «1.170» por «1.770». No copiar números de OCR sin verlos en facsímil.
- Pendiente de consultar: Brewer-Carías (1981), Informe de la Comisión de Reversión, discurso del 1-ene-1976, Tugwell (1977, citado por Valente), *Memorias proscritas*.

## V-04 (3-dic-2026)
- WebFetch devuelve resúmenes de un modelo pequeño: toda cifra de Pratt, Coronel o Caracas Chronicles se marca como de segunda mano.
- Errores que no heredamos: ley «de julio de 1975» (el 9 de julio fue el voto del art. 5; la ley es del 29 de agosto); plazos de aceptación (45 de la ley / 15 del telegrama / 60 de Pratt); contratos de asistencia técnica (2 o 4 años según la fuente); «bandera izada» no verificada, no se afirma.
- Página: las figuras con marco deben llevar clear:both cuando la ficha flota a la derecha; los *cursivas* del texto se convierten en <em> en build; la carátula con imagen de IA dice «Ilustración simulada con IA».
- Revisión visual: google-chrome --headless=new --screenshot sobre preview con imágenes en base64 (/tmp/mkprev.sh).

## V-04 · correcciones tras publicar (3-dic-2026)
- Nunca reutilizar imágenes de otras crónicas: confunde al lector. Cada crónica lleva sus propias imágenes (carátula + ficha + figuras). Comprobar antes de construir con `grep` de nombres de archivo entre contenido_p*.py.
- Cifra del voto del artículo 5: 104 (AD) + 2 (Cruzada Cívica Nacionalista) contra 94 = 106 a 94. Sumar siempre las partes antes de repetir una cifra de una sola fuente.
- Cuando el generador de IA no está disponible (cuota ZeroGPU), se dibujan ilustraciones propias con código (art_p6.py: cabezal de pozo, tanques, corte del subsuelo) y el pie dice «Ilustración propia, hecha con código».
- Actualizar un post ya publicado: editor Blogger → vista HTML → CodeMirror.setValue desde jsdelivr (_tmp/post_p6.html@commit) → Update → verificar en el feed y con scroll (imágenes lazy).

## Hotfix 3-dic-2026 (auditoría externa, verificada antes de aplicar)
- Corregidos en vivo (ES+EN, verificados por feed): Nogales Bey murió 10-jul-1937; Caulín franciscano (Crónica 1); «Tratado de El Pardo» (Crónicas 8 y 20); Manuel Taborda (no Rafael) en «La ley que nadie retiró»; quitado el nº de Gaceta 5.152 como Ley del Trabajo 1936 en «Sembrar el petróleo» (5.152 Ext. es la reforma de 1997; en «La ley que nadie retiró» se usa bien, como artículo derogatorio de la LOT).
- Pendiente: nº real de la Gaceta de la Ley del Trabajo de 1936; fecha de disolución de la CTV (artículo 64 «Entre dos golpes») sin fuente clara aún; resto de la tabla de errores urgentes de la auditoría.
- Regla nueva antes de publicar: dos fuentes por fecha o nombre, página por dato, Wikipedia no cuenta como autoridad, ninguna imagen repetida.

## Limpieza técnica 3-dic-2026 (auditoría, verificada por feed)
- Enlaces rotos: 10 enlaces a elespectadordehistorias.blogspot.com (serie colonial: «Crónicas de la Venezuela colonial» y Crónica I) pasaron a https://www.eedh.us/...; las dos rutas responden 200.
- Etiquetas: las 6 entradas sin etiqueta (Crónicas 16-20 del Orinoco y «Hagan ustedes las leyes») ya tienen las de su serie; 0 de 66 sin etiqueta.
- Método Blogger para etiquetar: abrir editor, «Post settings», escribir en el campo con teclas reales (fill no guarda) y Enter, luego Update. Si el editor por URL rebota a la lista, abrir clicando el enlace de la entrada.
- Pendiente técnico: enlaces internos «anterior · índice · siguiente» en las series; etiquetas duplicadas ES/EN; portadas repetidas.

## Navegación entre entregas y reparación (3-dic-2026)
- Bloque `<nav class="sl-serie-nav">` (ES y EN, antes del pie de cada idioma) en 32 entradas: Petróleo y poder (6), El Orinoco de los misioneros (20), El Dorado (6). Muestra «entrega N de M», anterior, siguiente y enlace a la etiqueta de la serie. Falta la serie colonial (Crónica I, II y la entrega índice).
- Fallo técnico hallado y reparado: «Crónica IV · El Dorado · Los Welser» tenía el bloque EN anidado dentro del ES (al cambiar a inglés se escondía todo) y al ES le faltaban fuentes y cierre. Se le puso pie ES con la misma lista de fuentes y se cerró el `<div>`. Revisadas las 66 entradas: no hay más casos.
- Regla: tras publicar, comprobar con DOMParser que `div.sl-v[lang=en]` NO está dentro de `div.sl-v[lang=es]` y que cada idioma tiene su pie.

## Serie colonial y etiquetas (3-dic-2026)
- Navegación añadida a Crónica I y II de «Crónicas de la Venezuela colonial» (enlace «Ver el índice de la serie» → entrega índice). Total 34 entradas con nav, todas con bloque ES y EN. Las citas en bloque usan `<footer class="fm-cita-a">`: al insertar buscar solo `<footer class="sl-pie"`.
- Etiquetas duplicadas ES/EN: NO se borran. El menú del sitio depende de /search/label/Chronicles, Philately y Numismatics; quitar las inglesas rompería las secciones. Cualquier unificación exige cambiar primero el menú.

## Fechas de Abalos (Crónica I colonial) — fuentes en desacuerdo (3-dic-2026)
- La auditoría pedía cambiar «22 de agosto de 1777» por «22 de septiembre». No se aplicó: el Diccionario de Historia de Venezuela (BiblioFEP, «Ábalos, José de») da llegada a La Guaira 22-ago-1777, Caracas el 24, toma de posesión 17-nov-1777, traspaso en Maiquetía 22-ago-1783, embarque a España 30-nov-1783. El estudio de Dialnet (texto con errores de lectura) da septiembre de llegada, 1-oct-1777 como inicio de gestión y 18-jul-1783 como cese. Scielo (Cuadernos de Historia 51): salió de Caracas hacia Maiquetía el 19-jul-1783; Saavedra llegó a La Guaira el 21-ago-1783.
- El texto mezclaba dos fuentes (22 ago del Diccionario + 1 oct de Dialnet). Ahora cada fecha va atribuida a su fuente y se dice que no coinciden; pie de imagen de Crame sin mes. Pendiente: leer el artículo de Dialnet sin errores de lectura o ir a la fuente primaria (AGI/AGN) para decidir.
- Regla: cuando dos fuentes serias discrepan, no se elige en silencio ni se obedece a una auditoría: se atribuye cada fecha y se marca la discrepancia.

## Errores de contenido verificados y corregidos (3-dic-2026, 2.ª tanda)
- Crónica 19 (Gumilla): ingreso a la Compañía 13-jun-1704 (Diccionario de Historia de Venezuela, Larramendi/Polígrafos, Centro Gumilla); biografiasyvidas y Mienciclo dan 1702. Texto, cronología y nota metodológica en ES+EN; la discrepancia queda dicha.
- El mango en Venezuela: «17 de mayo de 1913» -> 17 de abril (DHV, entrada Linares Alcántara: exilio en abril de 1913; el día 17 sale de Wikipedia, Delgado Chalbaud, pendiente de fuente académica). La lista de fuentes no traía NADA del episodio de 1913: se añadió DHV y se avisó de lo que falta (Regina y el diálogo de los mangos sin fuente documental). Pendiente: buscar fuente académica de ese episodio.
- Pendientes de la tabla de la auditoría aún sin verificar: 12 café (2.592 vs 2.560 sacos, FNC), 29 (Banco Comercial, marzo 1883), 30 (primera emisión BCV), 27 (emisión 31-dic-1812), 40 (fechas Gil Fortoul, Montenegro, El culto a Bolívar), 33 (Santillana/Sailer, «cuatro meses»), 51, 55, 44, 1 (Congreso de Panamá), 10, 20, 23, 47.

## Café 1835 (3-dic-2026)
- Post «Una semilla sin pasaporte» (1823790713715422230): la cifra de la primera exportación (Cúcuta, 1835) ya no se da como dato único.
- Fuentes: cafedecolombia.com (FNC, sitio oficial) confirma 1835 y la aduana de Cúcuta, sin cifra. Portafolio: 2.560 sacos. Semana: unos 2.592 («se cree», habla de producción). Un estudio de la CUN da otra cifra (250 sacas de 15.625 kg, destino Venezuela). Destino también varía (Portafolio dice Estados Unidos).
- Wikipedia no se usó como autoridad. Registro aduanero original: no visto. Pendiente: fuente académica primaria (Palacios, «El café en Colombia»).
- Aplicado en ES, EN, línea de tiempo y datos del mapa. Verificado por feed.

## Mango / Delgado Chalbaud: fecha del arresto (3-dic-2026)
- Post del mango (1460521620956540894): el cuerpo dice 17 de abril de 1913 (escena de Tirado y el coche). Esa fecha viene de la biografía en Wikipedia.
- Dos columnas de José Luis Farías en La Patilla (ago-2025) fechan el arresto el 17 de mayo de 1913. Son columnas de opinión, no fuente académica.
- Otras fuentes consultadas (Aporrea, La Patilla/Perozo, Wikipedia en inglés, prabook) dicen solo «1913», sin día ni mes.
- Corrección de una nota anterior: no logré reproducir en esta sesión el apoyo de Correo de Lara/El Impulso al 17 de abril. No se cita como confirmación.
- Aplicado: la nota de fuentes (ES y EN) declara la discrepancia. El texto del cuerpo NO se tocó; pendiente decidir con Rodolfo si se suaviza la fecha.
- Pendiente: fuente académica (Boletín de la Academia Nacional de la Historia, Capriles Méndez 1991, Pocaterra).

## Mango: fecha del arresto, decisión (3-dic-2026)
- Rodolfo pidió usar «la que sirva de mejor fuente». Resultado: las fuentes de más peso apuntan a lados distintos, así que el cuerpo muestra ambas.
- 17 de abril de 1913: Juan José Peralta (Correo de Lara y El Impulso, mismo autor en dos medios), Reinaldo Chirinos (Aporrea, 26-oct-2026), Wikipedia es.
- 17 de mayo de 1913: Biblioteca Biográfica Venezolana vol. 33, Ocarina Castillo D'Imperio (historiadora, serie publicada), José Luis Farías (La Patilla / El Nacional 2025), un blog.
- Chequeado y sin día/mes: Boletín ANH 1990 (Villegas) solo da 14 años de cárcel.
- Choque de cadena: el Diccionario de Historia de Venezuela (BiblioFEP) sitúa la huida de Linares en abril de 1913, lo que encaja con abril. La escena detallada (Tirado, coche, 6 a. m.) viene de Peralta.
- Aplicado: cuerpo ES/EN («un 17 de 1913, abril según unas fuentes, mayo según otras») y nota de fuentes. Pendiente: documento primario (prensa de la época, Pocaterra, Capriles Méndez 1991).

## Audit 29: bancos de 1882-1883 (3-dic-2026)
- Post «Un nombre para el dinero» (3157914765545746198) decía: Banco Comercial fundado 20-jul-1882 y Banco de Maracaibo «de la misma fecha». Era un error: son dos bancos y dos fechas.
- Banco de Maracaibo: 20-jul-1882 (El Zuliano Rajao, historia del banco; El Universal). Primera operación de descuento 3-nov-1882.
- Banco Comercial (Caracas): 1883 (EcuRed, actualidad-24, BDV en inglés); 24-mar-1883 y operaciones en agosto 1883 según Banknote Book (Greysheet). Se transforma en Banco de Venezuela el 2-sep-1890.
- Aplicado en ES y EN, con atribución del 24 de marzo al Banknote Book. Verificado por feed.
- Pendiente de revisar en el mismo párrafo: Banco de Carabobo «diciembre de 1883» frente a 11-ago-1883 (actualidad-24, fuente débil); «Banco de Maracaibo emitió desde 1883» sin fuente vista.
- Pendiente: acta o Gaceta de la fundación del Comercial (fuente primaria).

## Audit 30: primera emisión del BCV y fecha de creación (3-dic-2026)
- «El bolívar que valía» (4621630212924382480) ya traía corregido: primeros billetes de 50, 100 y 500 Bs, fechados en diciembre de 1940. Verificado: el 500 dice «FECHA DIC.» (Numisquare); el BCV, citado por Pulzo, da el 6-dic-1940 para el 500 (fuente secundaria). El 10 Bs es de 1945 (19-jul-1945) y el 20 Bs de 15-feb-1941 (Catálogo Numismático de Venezuela). Sin cambios en ese post.
- Hallazgo: «Un nombre para el dinero» (3157914765545746198) decía que el BCV se creó el 13-jul-1939 (infobox y cuerpo: «el Congreso creó…, existió desde el 8 de septiembre»). Sin fuente para el 13 de julio.
- BCV (notas a los estados financieros 2019): creado por la Ley del 8-sep-1939, inicia operaciones el 15-oct-1940. Catálogo Numismático de Venezuela da 7-sep-1939 (discrepancia de un día; no se usa). Inauguración formal 1-ene-1941 (columna de Cacique, La Patilla).
- Aplicado en ES y EN: 8-sep-1939 (ley) y 15-oct-1940 (operaciones). Verificado por feed. Alineado con «El bolívar que valía».
- Pendiente: Gaceta Oficial n.º 19.974 (aparece en dos fuentes, no vista la Gaceta); si el 13-jul-1939 fue una sanción del Congreso, falta el documento.

## Audit 27: tercera emisión de 1812 (3-dic-2026)
- «Moneda de guerra» (1327995029975123910) decía «tercera emisión del 31 de diciembre de 1812». Imposible: el 25-jul-1812 la República capituló y los realistas recogieron y quemaron los billetes. Ninguna fuente vista da esa fecha.
- Fuentes de la tercera emisión (firmas Sata, Yarza y Salicrup): Memorias de Venezuela, «sale a circulación en mayo de 1812»; Ven para Saber, tres meses después del 7-feb-1812 (≈ mayo); Greysheet, introducción 05-1812 «sin confirmar». Todas son fuentes secundarias o de catálogo.
- Aplicado en ES y EN: «una tercera que, según las fuentes consultadas, salió hacia mayo de 1812». Coincide con «Pena de muerte al falsificador» (≈ dos meses antes del 25-jul-1812). Verificado por feed.
- Pendiente: Gaceta de Caracas o el decreto del Congreso de la tercera emisión; en «Pena de muerte» sigue pendiente verificar el 7-feb-1812 (audit 25) y el titular «81 días».

## Audit 25: segunda emisión y «81 días» (3-dic-2026)
- «Pena de muerte al falsificador» (4867726115493774995): ley 27-ago-1811, circulación 18-nov-1811, segunda emisión autorizada 7-feb-1812. Cuenta: del 18-nov al 7-feb hay 81 días (30+31+20... verificado: 18-nov→18-dic=30, →18-ene=61, →7-feb=81). El titular se mantiene.
- Fuentes de las fechas: Memorias de Venezuela (leída de nuevo: 27-ago, 18-nov, 7-feb, mayo 1812) y Ven para Saber (27-ago, 18-nov, 7-feb). Tedejo2 (blog) también da 18-nov. Ninguna da «30/31 de enero»; esa alternativa de la auditoría no está respaldada.
- Todas son fuentes secundarias. Aplicado: nota en la lista de fuentes (ES y EN) con las fechas y la advertencia de que falta la ley o la Gaceta de Caracas. Cuerpo y titular sin cambios.
- Por vigilar: el post dice que el 23-nov-1811 se autorizaron billetes de 2 reales; tedejo2 (blog) da un acuerdo del 27-nov-1811 para billetes pequeños de cartón (20.000 pesos). Memorias de Venezuela no da fecha. Sin resolver.
- Por vigilar: la lista de fuentes del post incluye Wikipedia («Venezuelan peso»), contra el criterio de no usarla como autoridad.
- Pendiente: Mondolfi Gudat (Boletín ANH n.º 359, 2007) para fechas primarias.

## Audit 40: «Quién escribió Venezuela» (Gil Fortoul, Montenegro, El culto a Bolívar)
Post 2012842492863435305. Verificado el 2026-12-03 con fuentes no-Wikipedia.
- Gil Fortoul: nació 25-nov-1861 (Fundación Polar; otra fuente da 29-nov), murió 15-jun-1943 (Polar, ACIENPOL, Cámara de Comercio de Caracas). El post decía 1861-1942 en los dos pies de foto -> corregido a 1861-1943. (Una fuente menor dice 15 de julio; no se usa.)
- Montenegro: Polar dice que los 4 tomos de la «Geografía general…» se imprimieron en Caracas de 1833 a 1837, y que el último es la historia de Venezuela de 1492 a 1836. El post decía 1840 (error; 1840 es el Compendio de Yanes) -> separado: 1837 Montenegro, 1840 Yanes. Año exacto del tomo 4 dentro de 1833-1837 no visto en la portada; se dice «1833-1837». Fecha de Yanes (1840) NO recomprobada.
- «El culto a Bolívar»: fuentes en conflicto. 1970: Akademos 2013 (el propio autor cita [1970]), Tiempo y Espacio 2020 (bio) y 2022, entrevista en Historia da Historiografia 2015, Saber UCV («culminaba en 1969 su libro publicado el año siguiente»). 1969: ficha de biblioteca (Irún), nota de Tiempo y Espacio 2020 (UCV 1969, 303 p.), Acami. Decisión: se deja 1970 y se avisa que algunas fichas dan 1969. La auditoría decía 1969 como si fuera cierto: no es tan simple.
- «Tesis doctoral»: ninguna fuente vista lo dice. Carrera Damas se doctoró en Historia en la UCV en 1971 o 1972 (Tiempo y Espacio 2020; Procesos Históricos 2015: 1972), después del libro. Se quitó «su tesis doctoral» del texto y de la cronología (ES+EN) por no estar respaldado.
- Sin tocar: «tercer tomo» de la Historia constitucional (Polar solo dice «un nuevo tomo»; venezuelatuya dice tercero; la edición de 1953-54 tiene 3 vols.). «Séptima edición» (la ANH habla de 8 reediciones: otra forma de contar).
- Lección: la auditoría externa acertó en 2 de 3 puntos y el tercero (1969) es un conflicto de fuentes, no un error claro; además destapó una afirmación sin respaldo (tesis doctoral).

## Audit 33: «Crónica IV · Los Welser» (Santillana/Sailer y «cuatro meses»)
Post 7580724281788999277. Verificado el 2026-12-04. Fuentes: Fundación Polar («Conquista», «Welser», «Alfínger», «Federmann»), Real Academia de la Historia (Historia Hispánica: Jerónimo Sailer, Alfinger), Brewer-Carías (Los ruidos de la calle, 2020), Mañongo 17 (Quintero).
- «Cuatro meses»: la capitulación es del 27-mar-1528 y Polar («Conquista») dice que Ampíes llegó al golfete de Coro en noviembre de 1528 con ~50 españoles. De marzo a noviembre son 7 u 8 meses, no 4. El texto decía «Cuatro meses antes…» (EN: «Months before…», vago) -> «Siete u ocho meses antes… (el 27 de marzo de 1528)». Nota: Polar (Welser) da 28-feb-1529 para la llegada de la flota alemana; otras fuentes 24-feb; el post usa 24-feb (no tocado).
- Santillana/Sailer: Jerónimo Sailer es el firmante de la capitulación (con Heinrich Ehinger) y se quedó en España, Amberes o Suiza (RAH). Bartolomé de Santillana fue teniente de Alfinger en Coro (Polar, Federmann, Mañongo: de junio de 1531 a noviembre de 1533, depuesto por los alcaldes). Polar mismo dice «Santillana (o según otros Bartolomé Sailer)»; Mañongo cita una carta de Spira de 1535 con «Bartolomé Sailler (Bartolomé de Santillana)»; la RAH tiene fichas separadas de Santillana y de Jerónimo Sailer, y dice que un hermano Bartolomé de Jerónimo servía en Venezuela. Conclusión prudente: Santillana puede ser el Bartolomé Sailer, pero NO es Jerónimo Sailer. Texto ES+EN corregido para decirlo; la identificación Santillana=Bartolomé Sailer queda como «algunas fuentes».
- Sin tocar: Wikipedia sigue en la lista de fuentes del pie («Klein Venedig» y «Ambrosius Ehinger»); contra el criterio de Rodolfo -> pendiente de reemplazar por fuentes primarias. Fecha 24-feb-1529 (Polar da 28-feb en «Welser»).
- Herramienta: el entorno del navegador se reinició; `fix3` ya no existe. Edición ahora: abrir https://www.blogger.com/blog/post/edit/<blogId>/<postId> (vista HTML, CodeMirror) -> `document.querySelector('.CodeMirror').CodeMirror` getValue/setValue -> clic en «Update» -> verificar por feed.

## Audit 1: «Bolivarianismo: una filosofía, no un partido» (4 dic 2026)
- Error: «convocó en 1826 el Congreso de Panamá». Fuentes: Fundación Polar (Dic. Hist. Venezuela), Biblioteca Ayacucho (Doctrina del Libertador) y Cancillería del Perú: la circular de convocatoria es de Lima, 7-dic-1824; el Congreso se instaló el 22-jun-1826 y cerró el 15-jul-1826.
- Corrección ES+EN: «convocó en diciembre de 1824, desde Lima, el Congreso de Panamá (que se reunió en 1826)».
- Además: la lista estaba desordenada y decía «ese mismo 1829» tras «1826». Reordenada cronológicamente; carta a Campbell (Guayaquil, 5-ago-1829, Archivo del Libertador doc. 2083) y decreto de minas (Quito, 24-oct-1829) confirmados → «ese mismo año».
- Sin cambios: referencias a la Constitución de Bolivia de 1826 (correctas).
- Pendiente anotado: referencia «Carrera Damas, El culto a Bolívar, 1969» en el pie (otras fuentes dan 1970; ver audit 40).

## Audit 51: Crónica 11 «Andalucía en el Orinoco» (4 dic 2026)
- Texto decía «un historiador del siglo XIX» (sin nombre) para la cita del hato de Centurión. Es Bartolomé Tavera Acosta (1865-1931; catálogo Internet Archive/LCCN), historiador venezolano y gobernador de Amazonas a inicios del siglo XX (Haro 2017).
- Cita verificada en Haro 2017 (UCV, nota 419): «Anales de Guayana», p. 160, y Haro cita la edición de Caracas, 1954. La cita textual (hato en Atures y Esmeralda, 1770, Alférez Manuel Astor) coincide.
- NO verificado: la auditoría pedía «guayanés» y «1905; 2.ª ed. 1913-1914». Solo Wikipedia da 1905 para el tomo I; no lo usé. Haro no da edición de 1905. Pendiente: confirmar año de primera edición con ficha de biblioteca (BNV/Harvard) antes de afirmarlo.
- Corregido ES+EN; la nota de método (pie) ya decía que la cita llega solo vía Haro: sin cambios.
- Aprendizaje: las ediciones modernas de Tavera Acosta tienen otra paginación que la de 1905; citar siempre con la edición.

## Audit 55: Crónica 15 «Medewadi» (4 dic 2026)
- Error: «el último conflicto, entre los propios ye'kwana». Fuente primaria leída (biblat.unam.mx, Antropológica 99-100, 2003, pp. 73-95, resumen e introducción): «el último conflicto bélico en la región, el cual ocurre entre los Ye'kwana y los Sanema». Abstract en inglés igual.
- Corregido ES+EN → «último conflicto bélico, entre los ye'kwana y los sanema».
- Matiz del propio artículo (no puesto en el texto): los Sanema se enfrentaron a los Ye'kwana desde fines del s. XIX hasta mediados del XX; jefe ye'kwana Kalomera (Gheerbrant 1948). Silva Monterrey 2018 (Anuário Antropológico 43-2, p. 35): los ye'kwana vencen a los sanema hacia fines de los años 1950. Fecha «principios del siglo XX» se mantiene como la da el resumen; posible matiz futuro en la Crónica del caucho.
- Rango de páginas: el artículo impreso dice 73-95 (PIB lo da 73-96): se mantiene 73-95.
- Aprendizaje: aquí sí se pudo leer la fuente original (PDF en biblat); la nota del pie «solo resumen e introducción» sigue siendo honesta, aunque ahora leímos más (pp. de la guerra Ye'kwana-Sanema).

## Audit 44: Crónica 4 «El Casiquiare» (cifras de longitud y caudal)
- Problema: la crónica decía «unos 345 km (medición reciente)» y «entre 1/8 y poco menos de 1/4» del Orinoco, sin fuente. Ninguna de las dos cifras aparece en la literatura que sí citamos.
- Verificado (2026-12-04):
  - Laraque et al. 2019, Water 11(10), 2068 (doi:10.3390/w11102068; medición de campo de septiembre de 2000): canal de 356,4 km; toma entre el 20 % y el 30 % del caudal del alto Orinoco (varía con la época).
  - Stokes et al. 2018, Geophysical Research Letters (doi:10.1029/2018GL078129): río de unos 355 km; desvía cerca del 25 % del caudal, a partir de mediciones del Cuerpo de Ingenieros de EE. UU. de 1943.
  - Enciclopedia Banrepcultural (Alvarado 1990): ≈326 km y ≈25 % (21,9-24,5 % según el Cuerpo de Ingenieros). Otra entrada de esa misma enciclopedia dice 10-20 %. Las fuentes no coinciden entre sí: lo dejamos dicho en el texto («según el estudio y la época»).
- Corregido (ES+EN): ficha (356 km; 20-30 % del alto Orinoco), párrafo de la Parte IV, «Mitos y verdades» y fuentes (Laraque y Stokes con autores, año y doi).
- Juicio sobre Caulín: antes «en el porcentaje exageró»; ahora «se pasó algo» (su 1/3 queda por encima del rango 20-30 %, no muy lejos). Sus 50 leguas castellanas (≈5,6 km c/u, cuenta nuestra, marcada así en el texto) dan ≈280 km frente a 356: «se quedó corto, aunque no descaminado». Se quitó el «no andan lejos».
- NO verificado: la equivalencia exacta de la legua que usaba Caulín (la legua castellana es una suposición razonable, no una cita).

## Audit 10: «La espada de oro» (descripción de la Espada del Perú)
- Problemas encontrados en el texto:
  - Decía que la espada la dio «el Perú / la nación peruana»; el donante fue la Municipalidad de Lima (O'Leary, citado por Landaeta Rosales 1908 y por Olano García; Rojas 1892; Museo Nacional de Colombia). La dedicatoria sí dice «El Perú a su Libertador».
  - «Mide 83,5 cm»: sin fuente. Coincide con una vara castellana (≈83,6 cm). La «razón» de Lima que copia O'Leary dice «una vara y siete pulgadas» (casi 1 m con medidas castellanas: cuenta nuestra; otra fuente militar da 109 cm, probablemente con pulgada inglesa; no lo afirmamos).
  - La placa «C. Freyre, Comisionado, Año 1825» está en la VAINA, junto a la boca (Rojas 1892), no en «una placa del cinturón». Freyre = Cayetano Freyre, intendente de Lima (Museo Nacional de Colombia).
  - El pomo: Rojas describe un busto de oro, el Genio de la Libertad, con gorro frigio de brillantes (155 piedras) y corona de laurel de diamantes. El Museo Nacional de Colombia describe una cabeza indígena con corona de plumas. El texto decía «cabeza... como un emperador inca»: era una interpretación sin fuente. Ahora se citan las dos descripciones.
  - «Nada en ella es casual» y la lectura de que las figuras indígenas «recuerdan a los pueblos de la última campaña»: interpretación sin fuente; quitada. Las fuentes describen símbolos, ninguna explica la intención del orfebre.
  - «Óvalo de diamantes» alrededor de la dedicatoria: Rojas habla de una cinta de treinta brillantes. Se cambió por «cinta».
  - La placa de la Parte VII se llamaba «la firma»; la firma real del orfebre es «Chungapoma me fecit en Lima», en la hoja (Rojas).
- Datos que NO coinciden entre fuentes (dejados dichos en el texto): número de brillantes (Rojas 1.380; Landaeta 1.433); fecha del regalo (1, 3 y 19 de octubre de 1825 según la obra de Landaeta o la «razón» de O'Leary; el texto solo dice 1825); tomo de O'Leary (XXIII en Landaeta, 28 en Olano).
- NO verificado: el tomo original de O'Leary (solo lo leímos citado); entrega por el coronel Salazar en Chuquisaca el 30-oct-1825 (aparece en la revista militar y en una nota de la UNELLEZ, no en el texto); no se puso en el artículo.
- Corregido (ES+EN): lede, párrafo de descripción, pie de foto de la dedicatoria, atribución a Lima y a Chungapoma, Parte VII, pie de la placa, ficha «Documentado» y lista de fuentes (Rojas, Landaeta, Museo Nacional de Colombia, O'Leary vía Olano, BCV).

## Audit 20: «El mapa que viajaba por correo» (sellos Apoteosis de Miranda, 1896)
- Moneda: el bolívar se dividía en 100 céntimos desde 1880 (StampWorldHistory). En la imagen del sello de 50 se lee «CS» junto al valor: céntimos, no «centavos». Corregido en ES y EN (texto, pies de foto y alt).
- Colores según Stanley Gibbons (SG 169-173, citado en The Stamp Forum, no visto de primera mano): 5 c verde amarillento, 10 c azul, 25 c amarillo anaranjado, 50 c rojo rosa, 1 B malva. El sitio filatelia.fi dice que el 25 c genuino también existe en naranja. El ejemplar de Commons del 50 c se ve rojizo anaranjado: el artículo ahora dice «de un tono rojizo anaranjado (SG: rojo rosa; el tono varía)».
- NO verificado: catálogo Scott/ASOFILCA de primera mano; el nombre exacto del tono en Scott. 
- Pendiente: «Wikipedia» sigue en la lista de fuentes de este artículo; reemplazar por fuentes primarias/académicas.

## Auditoría 23: «Un caballo que cambió de rumbo» (sellos OFICIAL, 1898-1912)

Post 1193308063359546323. Corregido en ES y EN el 2026-12-04.

**Qué estaba mal**
- Decía que los sellos OFICIAL «sirvieron para el correo del propio Estado». La fuente primaria dice otra cosa: el decreto de Crespo del 20 de enero de 1898 los crea para franquear la correspondencia oficial dirigida al exterior. La correspondencia oficial interior iba libre de porte (Ley de Correos, Recopilación, tomo de 1911).
- Afirmaba «no he hallado documentado» el motivo de las emisiones. Los decretos sí explican las renovaciones (cambio de gobierno, fraude, agotamiento de existencias).
- Voz en primera persona («mi álbum»): pasada a voz neutra («el álbum del autor»).
- Fuente única (StampWorld + álbum): añadidos Recopilación de Leyes y Decretos de Venezuela y Will Castillo.

**Fuentes primarias leídas** (CIDEP, tomos en https://www.cidep.online/files/recopilacion/tomo-NN-YYYY.pdf)
- Decreto 20-ene-1898 (tomo XXI): sello 28 x 24 mm, escudo, «oficial» en negro, 5 c verde oscuro, 10 rojo, 25 azul, 50 amarillo, 1 B violáceo.
- Decreto 26-ene-1900 y resolución 27-ene-1900 (tomo XXIII): nueva emisión; oficiales encargadas a la American Bank Note Co.
- Decreto 21-ago-1903 y resoluciones 21/22-ago-1903 (tomo XXVI): nueva emisión, cambios visibles de grabado y color contra el fraude.
- Decreto 23-nov-1910 (tomo XXXIII): nueva emisión «en la forma actual», colores nuevos.
- Resolución 12-ene-1911 (tomo XXXIV): clichés y vigilancia de la impresión en la Lit. y Tip. del Comercio; Ley de Correos.
- Will Castillo, «Enteros Postales Siglo XX: Cantidades Emitidas hasta 1912» (willcastillo.com): Fomento ya encargaba tarjetas a esa litografía en 1907-1908.

**Discrepancias y dudas (no resueltas, no inventadas)**
- Decreto de enero de 1898: el encabezado dice una fecha y el índice otra (10 vs 20 de enero). Se usó el 20 por el cuerpo del decreto; verificar en el original si se puede.
- Decreto de 1910: 23 de noviembre en una lectura y 29 de noviembre en otra. Se dejó el 23.
- OCR ruidoso de 1903: colores del 50 c y del 1 B (magenta) y la cifra «500.000» no son seguros. El texto lo dice («la copia digitalizada es difícil de leer»).
- El cambio de dirección del caballo (derecha en 1898/1904, izquierda en 1912) NO está documentado: el decreto de 1910 pide mantener la forma en uso.
- La sobrecarga a mano de 1899 y la sobrecarga «1900» (según catálogos) no las explica ningún decreto leído. Sí consta una anulación de la emisión sin resellar por decreto de 13-dic-1899 (citada en una resolución de 1900, no leída en origen).
- Las fechas de 1904 y 1912 son fechas de catálogo (StampWorld); las órdenes son los decretos de 1903 y 1910.
- Pendiente: Wikipedia sigue en las imágenes (escudos, ABN), solo para crédito de dominio público; no es fuente de datos.

**Cómo se verificó:** feed JSON del post tras editar; textos nuevos = 1 en ES y EN, viejos = 0, «sl-pie» = 2.

## Auditoría 47 · Crónica 7 «Los franciscanos de Píritu en el Caura» (4-dic-2026)

**Qué estaba mal:** la crónica decía «un capítulo de 2008» (el libro es de 2003), solo había visto un extracto de búsqueda del capítulo del IRD, y la biografía de Bueno se apoyaba en Wikipedia.

**Fuentes leídas:**
- Mansutti Rodríguez, «Enfermedades y despoblamiento», en Alès y Chiappino (dir.), *Caminos cruzados*, IRD Éditions / Universidad de los Andes, 2003, p. 53 párr. 48: «todos menos uno murieron (Bueno 1965: 134)». Leído en el PDF abierto del IRD.
- Morey, Antropológica n.º 52 (1979), p. 92: da 1788, Aripao y más de 30 arenacotos; la causa epidémica es lectura de Morey, Bueno no la da.
- Humboldt: San Francisco de Aripao existía hacia 1800.
- Pedralbes (Univ. de Barcelona): confirma el 20-mar-1734 (1734 ya tiene dos fuentes; 1732 sigue con una).

**Qué se cambió:** ES y EN. Atribución a Mansutti y Morey, 2003 en vez de 2008, causa atribuida a quien la infiere, biografía de Bueno sin Wikipedia (catálogo Banrep + dos textos de segunda mano, marcados por confirmar), lista de fuentes actualizada.

**Sigue sin resolverse:**
- Bueno (1965) sigue sin leerse: Mansutti y Morey citan la misma página, así que es UNA fuente primaria, no dos.
- Detalle del «niño sobreviviente» (Morey): sin verificar, no se usa.
- Fechas de Bueno (1785, 9 y 18 años, diario 1800-1804): secundarias; falta cotejar con la introducción de Lejarza (sin copia abierta).

**Cómo se verificó:** feed JSON; textos nuevos = 1 en ES y EN, «2008» = 0, «Wikipedia» = 0, «sl-pie» = 2.

## Auditoría · Disolución de la CTV, post «Entre dos golpes» (4-dic-2026)

**Qué estaba mal (error NUESTRO, no del libro):** la crónica decía que «no hallamos que la CTV se disolviera en 1949» y que «las fuentes apuntan a 1950». Era falso: el libro guía acierta en 1949. Habíamos confundido dos hechos distintos.

**Qué dicen las fuentes:**
- CTV disuelta el 25-feb-1949: revista Gaceta Laboral (Univ. del Zulia), vol. 21 n.º 1, 2015, p. 54. Yáñez Andrade (Anuario IHA, 17(1), e036) la sitúa a fines de feb-1949, con la acusación de «actividades políticas no autorizadas». Resumen semanal de la CIA del 1-mar-1949 (OCR defectuoso) ya menciona la acción de la Junta al disolver la CTV. Cronología de la Fundación Polar la ubica en 1949.
- 1950 es OTRO hecho: tras la huelga petrolera de mayo de 1950, la Junta disolvió la federación comunista de petroleros, 20 de sus sindicatos y 24 sindicatos de AD (FRUS 1950 vol. II / 1951 vol. II); decreto del 13-may-1950 disolvió el PCV.
- Paro petrolero AD del 17-ene-1949 en el este del lago de Maracaibo: informe CIA del 14-mar-1949. El golpe fue el 24-nov-1948 (el libro lo fecha en 1949: ese sí es error del libro).

**Sin verificar / pendiente:**
- Texto del decreto en la Gaceta Oficial. El «decreto n.º 56 de 25-feb-1949» y las «24 federaciones regionales» solo aparecen en Wikipedia y copias (rocml.org): no se usan como dato. La cifra 24 aparece con dos fechas distintas según la fuente; cautela.
- Gaceta Laboral y Yáñez Andrade no dan número de decreto ni de Gaceta.
- Ojo: una reseña de Wiki Culturalia habla de una resolución del 24 de marzo que disolvió la CVT y 91 sindicatos; es de otra época (CVT de 1936), no mezclar.

**Qué se cambió:** ES y EN. Infobox, «En un minuto», Parte VIII, «Mitos y verdades», línea de tiempo, «Puertas por abrir» y lista de fuentes.

**Lección:** cuando una fuente secundaria dice «disolvió federaciones» sin fecha clara, no fechar por la huelga más famosa; buscar la fecha en una fuente que cite el día. Un error de «el libro se equivoca» debe probarse, no suponerse.

**Cómo se verificó:** feed JSON; textos nuevos = 1 en ES y EN, textos viejos = 0, «sl-pie» = 2.

## Auditoría · Gaceta de la Ley del Trabajo de 1936 (post «La ley que nadie retiró»)
- Resultado: no había error. El post nunca afirmó un número de Gaceta; ya declaraba la Gaceta del 16-jul-1936 como «no consultada».
- Dato añadido (atribuido, no verificado en el original): una cronología de la Fundación Polar dice que salió en Gaceta extraordinaria «sin número». Solo se vio en un fragmento de búsqueda (la página bloquea WebFetch). Se redactó como «según…».
- Número real: no hallado. El 18.893 (29-feb-1936) es del decreto que crea la Oficina Nacional del Trabajo, NO de la ley. No mezclar.
- Nota rvlj.com.ve cita «16-06-36»: probable errata de 16-07-36; sin confirmar, no usada.
- Pendiente: ver la Gaceta original o una reproducción para fijar número y fecha.

## Audit 29b: fundación del Banco de Carabobo (4-dic-2026)
- Post «Un nombre para el dinero» (3157914765545746198) decía «fundado en Valencia en diciembre de 1883».
- Las fuentes vistas no coinciden:
  - 25-jun-1883: Víctor Torrealba (monedasdevenezuela.com) y Noticias 24 Carabobo. Capital 800.000 Bs; fundador Domingo Antonio Olavarría.
  - 11-ago-1883: actualidad-24 (resumen de banca; fuente débil).
  - Diciembre de 1883: Catálogo Numismático de Venezuela y Banknote Book (Greysheet).
  - «1883» sin día: Diccionario de Historia de Venezuela (BiblioFEP) y Memorias de Venezuela (inicio de operaciones).
- Señal de choque: el propio Catálogo Numismático da producción de billetes en agosto de 1883 (American Bank Note Co.), así que «diciembre» no puede ser la fundación. Puede ser otro hito (apertura, inscripción): sin documento.
- Aplicado en ES y EN: «fundado en Valencia en 1883 (las fuentes dan fechas distintas: 25 de junio, 11 de agosto o diciembre)». Verificado por feed.
- Hallazgo nuevo: la lista de fuentes de este post es solo Wikipedia («Currency of Venezuela», «Venezuelan bolívar»). Pendiente reemplazarla por fuentes primarias/académicas (BCV, Catálogo Numismático, Gaceta de la ley de 1879).
- Pendiente: «Banco de Maracaibo emitió desde 1883» sin fuente vista; acta/Gaceta de fundación del Carabobo.

## Audit 29c: «Banco de Maracaibo emitió billetes desde 1883» (4-dic-2026)
- Post «Un nombre para el dinero» (3157914765545746198). La frase no tenía fuente vista.
- Catálogo Numismático de Venezuela (numismatica.info.ve): banco fundado en 1882 con capital de Bs. 160.000; producción de billetes el 29-sep-1882 (5.500 de 20 Bs y 660 de 100 Bs, American Bank Note Co.); un solo billete con fecha registrado, de 20 Bs, «Enero 01 1883» (un ejemplar conocido, ficha en revisión). Numisquare cataloga los de 50 y 100 Bs como 1882.
- Conclusión: «desde 1883» era impreciso. Producción en 1882; primer billete fechado visto, 1-ene-1883. No hay documento que diga cuándo salió a circulación.
- Aplicado en ES y EN, atribuido al Catálogo Numismático. Verificado por feed.
- Pendiente: fuente primaria o académica del inicio de emisión (Gaceta, memoria del banco, Rajao); lista de fuentes del post (solo Wikipedia).

## Audit 29d: lista de fuentes de «Un nombre para el dinero» (4-dic-2026)
- La lista era solo Wikipedia («Currency of Venezuela», «Venezuelan bolívar»). Reemplazada en ES y EN; verificado por feed.
- Ahora cita lo realmente consultado: Catálogo Numismático de Venezuela (Maracaibo, Carabobo), Greysheet Banknote Book (Carabobo, Comercial), Torrealba (Monedas de Venezuela), Archipiélago UNAM «Carabobo, Bolívar y el bolívar» (31-mar-1879). Wikipedia queda como «punto de partida, no autoridad».
- Por confirmar (declarado en el post): casa de moneda 16-oct-1886; ley 2-jun-1887 con 290,322 mg de oro, 5,18 por dólar y 25,22 por libra; ley 24-jun-1918; billetes de bancos privados posteriores a 1890; ley 22-jul-1941.
- Lo visto: Wikipedia cita a Mercedes C. de Pardo, «Monedas venezolanas» (BCV, 1961) para 1879 y 1886. Es la fuente a buscar. onlinecoin.club repite el texto de la ley de 1887 y la de 1918 (24-jun-1918, 290,323 mg), pero es una página de catálogo, no el original.
- No se encontró en esta sesión una fuente libre para 16-oct-1886 con día (solo Wikipedia/Pardo); La Patilla (Perozo Padua, 2022) confirma la inauguración por Guzmán Blanco, sin fecha visible en el fragmento.
- Pendiente: Pardo (BCV), Gaceta Oficial de 1879 y 1887, historia del BCV.

## Audit 25b: billetes de 2 reales en «Pena de muerte al falsificador»
- El post decía «23 de noviembre» sin fuente. El texto del Standard Catalog (visto solo de segunda mano, vía Wikipedia «Venezuelan peso») y el blog tedejo2 dan el 27-nov-1811: suplemento que autorizaba 20.000 pesos en billetes pequeños de cartón de 2 reales.
- Memorias de Venezuela no da fecha. Mondolfi Gudat (BANH 359, 2007) confirma 27-ago, 25-oct y 18-nov-1811 y no menciona los billetes de 2 reales.
- Corregido en ES y EN: se muestra el 27 con su fuente y se marca el 23 como por confirmar. Wikipedia fuera de la lista de fuentes; el Standard Catalog queda como «no consultado directamente».
- Pendiente: ver el Standard Catalog (Krause) o la Gaceta de Caracas de noviembre de 1811 para cerrar la fecha.
- Aprendido: el post usa primera persona («Yo me quedo con esa cautela», «las fuentes que consulté»), contra la voz neutra; revisar en la fase de estilo.
- Lista de control para próximas crónicas: ver CHECKLIST-ANTES-DE-PUBLICAR.md.

## Audit 31: Crónica 14 (Esequibo), cifras atribuidas a Wikipedia
- Error de atribución: el post decía que «la misma Wikipedia» daba el 94 % del laudo de 1899. La Wikipedia («Paris Arbitral Award») dice «casi el 90 %» y BBC Mundo dice 90 %. El 94 % viene de un estudio de país de EE. UU. reproducido en GlobalSecurity (que además dice decisión «3 a 2», mientras Wikipedia, BBC y Kaieteur dicen unánime). Corregido en ES+EN mostrando ambas cifras con su fuente.
- 1814: lo firmado es el Convenio de Londres, 13-ago-1814 (Hansard, Cámara de los Comunes, 9-jun-1815). Wikipedia añade ratificación neerlandesa 20-nov-1815 (no verificada en fuente primaria). El post ahora dice «firmado el 13 de agosto de 1814».
- Kyk-Over-Al: Wikipedia da a Joost van der Hooge; otras fuentes dan la iniciativa al capitán Groenewegen (primer gobernador 1616-24). Marcado en el texto. Pendiente: Hulsman o Netscher para resolverlo.
- Aprendido: antes de escribir «según X», comprobar en X; una cifra vista en un sitio puede venir de otro.
- Pendiente (serie «El Orinoco de los misioneros», crónicas 12-19): usan Wikipedia como fuente de datos (1744 Manuel Román; 1775-76 resistencia ye'kuana; Funes 1913; caudal del Caura). El post lo declara «fuente débil». Falta sustituir por estudios o documentos.

## Audit 32: Crónica 15 (Caura), datos que venían solo de Wikipedia
- Población ye'kuana: el post presentaba 6.250 (Wikipedia, «censo 2001») y 7.997 (Silva Monterrey) como «cuentas que cambian». Error de planteamiento: 7.997 es del censo INE de 2011 (Silva Monterrey 2018, Anuário Antropológico 43(2), cita «Resultados Población Indígena, XIV Censo 2011»). Además la propia Wikipedia da dos cifras para 2001: 6.250 (pueblo) y 6.523 (página de la lengua). Dato INE de 2001 no visto. Corregido ES+EN.
- 1744, Manuel Román: confirmado por un extracto académico de Project MUSE (libro no identificado en el extracto; Wikipedia cita a Guss 1990, p. 5). Dice además que Román los llamó «makiritare» en informes y mapas. Corregido.
- Longitud/caudal del Caura: 723 km, 52.000 km², 3.544 m³/s son de Wikipedia; EcuRed y Hispanopedia las copian (no independientes). Una enciclopedia lituana (VLE) da 745 km, 52.000 km², ~2.700 m³/s. Añadido como contraste.
- Quedan sin verificar: Salto Pará 64 m y 5.608 m de ancho (World Waterfall Database vía Wikipedia; sospechoso); caudal del Orinoco 32.760 m³/s; la imagen «cifras-del-caura» mezcla 6.250 (2001) con 7.997 (2011) en una sola tarjeta («6.250 a 7.997»): rehacer con años.
- Aprendido: dos números distintos pueden ser dos años y no dos fuentes discrepantes; mirar la fecha antes de llamarlo discrepancia.

## Audit 33: Crónica 16 (Centurión y la noche de 1775)
- Post 8118680676344141077, ES+EN, verificado por feed.
- 1744 vs 1759 (primera mención ye'kwana): 1744 queda respaldado fuera de la Wikipedia por un extracto de un libro de University of California Press en Project MUSE (muse.jhu.edu/books/9780520910638, cap. "The People"): el informe del jesuita Manuel Román, 1744. 1759 es lo que lee Silva Monterrey (cita a Coppens). Conjetura anotada: son dos cosas distintas (informe misionero vs crónicas de la Expedición de Límites). No vimos a Coppens. Autor del extracto no identificado.
- Funes: la Wikipedia (Night of the Machetes) da el 8 de mayo de 1913; un agregador (time.graphics) da "24 de abril" y "460 muertos": no se usa. Cifras de la noche según la Wikipedia: Alcalde 65, Rivera >100 (novela La vorágine), Tavera Acosta 130, González Gómez >400, "480 en los registros de Funes". Libros no vistos.
- Captura/fusilamiento: Botello, Oldman, "Los movimientos antigomecistas en el llano venezolano (1914-1921)", Boletín ANH vol. 80 n.º 317, 1997, pp. 207-215 (biblat.unam.mx): Arévalo Cedeño cruza el 31-dic-1920 y toma Atabapo; Funes acusado de >400 supuestos crímenes; el artículo da 1921 como muerte de Funes sin reconciliarlo con dic-1920.
- "Unos 2.000 makiritare muertos": la Wikipedia lo atribuye a Bernucci (estudio sobre La vorágine), no a un estudio etnohistórico. No hay respaldo histórico visto. Pendiente: Tavera Acosta (Río Negro) y González Gómez en origen.
- Pendiente Crónica 16: Civrieux 1970 y Barandiarán 1979 en origen; AGI partes de Centurión 1775-76; "y 1776" sigue sin estudio.

## Audit 34: Crónica 12 (¿Quién fundó La Esmeralda?)
- Post 1542352668198788144, ES+EN, verificado por feed.
- ERROR HEREDADO: el post decía "655 habitantes en 2011 según el censo que recoge Wikipedia". La Wikipedia en español (La Esmeralda (Venezuela)) da 655 para 2011 pero cita a Zuleima Jiménez, no al INE. citypopulation.de (datos INE) da 655 para TODO el municipio Alto Orinoco en el censo de 2001 y 12.687 en el de 2011. El 655 no se puede asignar con seguridad ni al 2011 ni al pueblo: se quitó la afirmación y se dejaron las tres cifras con su origen. Pendiente: tabla del INE censo 2011 por centro poblado/parroquia.
- Escena del 17-mar-1767 (60 españoles, caciques Wadena y Wasaha, 3.000 indígenas): está en la Wikipedia en inglés (Alto Orinoco Municipality), NO en la española de La Esmeralda (esa solo dice 1767 y cita a Lucena Giraldo 1993, Laboratorio tropical). Fuente primaria sigue sin verse.
- González del Campo (Boletín ANH vol. 76 n.º 303, 1993; americanistas.es 05-019, p. 297): en 1768 Centurión envía informe a la Corona con los primeros resultados de la expedición de Díaz de la Fuente y PROPONE fundar un pueblo llamado Esmeralda con un hato; el rey aprueba 6.000 pesos de la caja de Cumaná (San Ildefonso, 5-oct-1768, nota 3). Confirma la orden que antes solo estaba en la cronología de Américo Fernández. Tensión: en 1768 aparece como proyecto aprobado, no como pueblo ya fundado en 1767 (Estraño). No se resuelve. Dice además que el Consejo de Indias encargó la exploración en 1762 (no usado en el texto).
- Quinta fecha: 1758 (ficha de la Wikipedia en inglés; elbibliote.com atribuye primera fundación al sargento Francisco Fernández de Bobadilla). Sin fuente primaria; anotada como tal.
- Pendiente: Lucena Giraldo 1993, Arellano 1982/1986, Civrieux 1970 en origen; Haro 2017 y el estudio de la UNIA ya estaban citados.

## Audit 35: Crónica 13 (El lago que no estaba)
- Post 6160994579860285803, ES+EN, verificado por feed.
- Fuentes nuevas leídas: Amodio 1995 (Revista de Indias LV n.º 203, «El Dorado ilustrado», CSIC), Porro 2013 (Biblio 3W n.º 1032, UB), Keymis 1596 (texto en eada.lib.umd.edu), Humboldt Personal Narrative vol. III (trad. 1852, pp. 34-35).
- CONFIRMADO: Keymis (1596) nombra Parime (los caribes) / Roponowini (los iaos) y supone que Manoa está junto al lago. Horstman 1739: Esequibo, Rupununi, Amucu, río Branco (Porro; Humboldt cita su diario por copia de D'Anville). Humboldt recogió informes de portugueses en San Carlos; no visitó Amucu. Cruz Cano 1775 dibuja el lago enorme y el Amucu aparece como «Amaca» (Porro).
- ERRORES/DISCREPANCIAS CORREGIDAS:
  - «Pinkerton 1818, de los últimos mapas»: solo es-/en-wiki. Porro da Pinkerton 1810, Arrowsmith 1812, Carey 1814, Thomson 1817 como últimos con el lago; los primeros sin él, 1827-1830. Ahora el post da las dos versiones.
  - Expedición de Martínez «unos cuatro meses» (es-wiki): Porro dice salida en enero de 1772 y regreso en septiembre; Amodio también septiembre.
  - Santos: Amodio no lo nombra; habla de una 3.ª expedición (1775) del cadete Antonio López y capturas portuguesas en 1775 (Cada Cada, boca del Mao). Polar dice «hacia 1776». Posible identidad Santos = López: CONJETURA, marcada.
  - Levantamiento de 1777 (Polar): Amodio cuenta uno en Guirior hacia abril-mayo de 1776, con declaración de fray Félix de Villanueva de julio de 1777. No se sabe si es el mismo hecho. Tratado de San Ildefonso, 1-oct-1777, dejó fuera la reclamación española del Parime (Amodio).
  - Schomburgk «1840»: estuvo en el Amucu a fines de 1835 (primera expedición). El 1840 puede ser su obra posterior; no se vio el pasaje de flooding en Waterton ni Schomburgk. Porro atribuye la idea de inundaciones a Humboldt.
  - Fechas de expediciones: Amodio da 1772, 1773, 1775; Pouyllau 1771-1775. Sin resolver.
- Pendiente: camino La Esmeralda-Caura (solo Polar; Amodio no lo trata); Pouyllau sobre «ferviente doradista»; Waterton 1812 en su texto; infobox/timeline todavía dicen «1812 y 1840».

## Auditoría 36: Crónica 18 (Oviedo y Baños: las ciudades que caminaron) — 2026-12-04
- Trujillo: Briceño Perozo (Boletín ANH vol. 68 n.º 270, 1985, biblat.unam.mx) sigue dando el 9-oct-1557. Columnas de prensa regional (Diario de los Andes) dicen que la fecha se fijó para el cuatricentenario y que un libro sobre García de Paredes (conde de Canilleros) concluye principios de 1558. Son opinión; libro NO visto.
- Documento de asentamiento del 27-oct-1570 («fundación y reedificación»): solo por cita de prensa regional; favorece 1570 (Briceño). No visto.
- Rebelión de Miguel: Ramos Guédez (AGN, Encomiendas; informaciones de Francisco Fernández Escorcha y Juan Angulo de Villegas) atribuye la muerte a Diego de Escorcha; cinco capitanes Diego; 1553 año clave; rebelión dic 1552–inicios 1553. Documentos NO vistos. Wikipedia/Ortega→García de Paredes queda como versión discrepante; probanza de Ortega no vista (en-wiki la liga a la entrada RAH, dbe.rah.es/biografias/21231, sin abrir).
- Pendiente: Ramos Guédez (el texto visto no indica revista ni año); Wikipedia sigue en 12 menciones (fuentes/cuerpo) en esta crónica.

## Auditoría 37: Crónica 19 (Gumilla y «El Orinoco ilustrado») — 2026-12-04
- Acuña 1639 «describió el Casiquiare»: solo lo dice en-wiki (cadena Britannica 1911); NO confirmado. Acuña bajó el Amazonas con Teixeira en 1639 y publicó en Madrid en 1641 (Brasiliana USP, UCM). Texto ES/EN reescrito como «Wikipedia atribuye…, sin confirmar» en 4 sitios (Parte II, Parte III, Mitos, línea de tiempo).
- Comisión de límites 1756: Frechione (Antropológica 90, 1999, biblat) confirma que Solano llegó a Atures en febrero de 1756 con el encargo de explorar alto Orinoco–Casiquiare–alto Río Negro; que «verificó» el paso a Román es lo que dice en-wiki. Informe de la comisión NO visto.
- Gumilla: 3 mayo 1686 (Donís Ríos, Boletín ANH n.º 273, 1986). Discrepancia: texto de la Academia de Ciencias Geográficas de Colombia (sogeocol.edu.co, sin autor visible) dice «1687 o 1688» y cita el registro de embarque de 1705 con 18 años. Anotada sin decidir. Ingreso en la Compañía 1702 (Biografías y Vidas, Cervantes Virtual) vs 13-jun-1704 (Polar, Polígrafos): ya anotado. Muerte 1750; día 16 julio solo en Lecturalia/Hispanopedia.
- Aviso: una fuente portuguesa (dl.uc.pt «quem notificou para a Europa») fecha el viaje de Román en «1643» (probable errata de 1743/44); no usada.
- Pendiente: Wikipedia sigue citada para Casiquiare (Román 1744, Humboldt ~1800) y biografías; Humboldt 1799 vs 1800; sub-fuente de la bio «Biografías y Vidas, Lecturalia y Wikipedia».

## Auditoría 38: Crónica 17 (Oviedo y Baños, el hombre) — 2026-12-04
- Solo 2 menciones de Wikipedia (ES) y ambas eran sobre Salamanca. RAH (dbe.rah.es/biografias/7661): nació en Santafé de Bogotá, educado en Lima y Caracas con su tío el obispo, «no una formación universitaria»; murió el 20-nov-1738 (el encabezado de la RAH dice 22; ya anotado).
- es-wiki HOY dice «fue profesor de Derecho Canónico en la Universidad de Salamanca» y «educado en Lima» (atribuye al hijo la carrera del padre, salmantino y doctor en cánones según RAH). en-wiki no menciona educación. El texto decía «la ficha de Wikipedia lo muestra como educado en Salamanca»: no pudimos releer la ficha hoy (WebFetch no ve infobox). Reescrito a lo verificado + aviso de que una consulta anterior de la ficha lo mostraba así.
- Wikipedia añadida como fuente explícita «solo para señalar lo que dice», no autoridad.
- Fechas de nacimiento: RAH diciembre 1671 (otras fuentes solo 1671). Sin cambio.
- Pendiente: Parra León/Picón Febres de primera mano; Tesoro de noticias 1703 vs 1710; Yanes 1840 (ver otros).

## Auditoría 39 (Crónica 8, «Un discípulo de Linneo en el Orinoco») — 4 dic 2026
- Única mención de Wikipedia: la fuente «Pehr Löfling. Wikipedia (en inglés), para datos biográficos básicos». El párrafo de la Parte I copiaba su versión («el embajador de España pidió a Linneo un botánico»; «llegó a España en 1751 para aprender el idioma»; «febrero de 1754»).
- Puig-Samper (CSIC, «La formación científica de Pehr Löfling», core.ac.uk): la iniciativa fue de Linneo; el embajador español en Suecia, Gerolamo Grimaldi, la transmitió a José de Carvajal; respuesta positiva en enero de 1751. Löfling llegó a Madrid el 20 oct 1751 (desembarcó antes en Oporto el 25 jul 1751); zarpó de Cádiz el 15 feb 1754; llegó a Cumaná el 11 abr 1754. Muerte: feb 1756 (el inventario da el 22) en San Antonio del Caroní.
- Nacimiento: 31 ene 1729 (Puig-Samper, EcuRed, Wikipedia) frente a 20 ene 1729 (Dunér, Univ. de Lund; IK Foundation). Siempre 1729. Matrícula en Uppsala: 1745 (Puig-Samper, RAH) frente a 1743, llegada a Uppsala (Dunér).
- Dunér/Lund (Svenska Linnésällskapets årsskrift 2006, resumen): muerte el 22 feb 1756 en San Antonio de Caroní, enterrado bajo un naranjo, 27 años. Confirma el texto.
- Hecho: reescrita la frase en ES+EN con las fechas de Puig-Samper y la discrepancia con Wikipedia señalada; fuente sustituida; nota sobre 31 vs 20 enero. «Para aprender el idioma» se quitó: solo aparece en Wikipedia.
- Pendiente: la entrada RAH (historia-hispanica.rah.es/biografias/26765) no se pudo leer con WebFetch; no se cita.

## Auditoría 40 (Crónica 6, «Los capuchinos catalanes en Guayana») — 4 dic 2026
- Única mención de Wikipedia: fuente «Battle of San Félix (1817). Wikipedia, para la toma de las misiones del Caroní por Piar». El texto decía «a comienzos de 1817» y «base de abastecimiento».
- Osorio-Bortolussi, J. A., «La Guayana venezolana como escenario geoestratégico en la guerra de Independencia (1810-1819)», Anuario de Historia Regional y de las Fronteras, vol. 29, n.º 1, 2024, pp. 65-86, DOI 10.18273/revanu.v29n1-2024004 (Dialnet 9284281): Piar, tras sitiar Guayana y Angostura en enero, tomó las misiones del Caroní en febrero de 1817 y puso cuartel en Upata; sacó reclutas, carne, caballos, mulas y armas; las misiones habían sostenido a la Corona y luego financiaron al ejército patriota. No vincula Caruachi con los frailes; dice que los capuchinos «habían sido asesinados por las fuerzas independentistas» y que fray Serafín de Arens sobrevivió y lo relató desde Martinica.
- Hecho: frase ES+EN con febrero de 1817 y Upata; fuente Wikipedia sustituida. El texto ya trataba el número de muertos y la responsabilidad como no resueltos; no se tocó.
- Discrepancia anotada: Wikipedia (San Félix) dice que las misiones fueron base de los realistas y luego de los revolucionarios; coincide en lo esencial. La fecha 17 feb (Fitzgerald vencido) y 6 feb (Upata) vienen de Hispanopedia/Wikipedia, no usadas.
- Pendiente: el artículo de Redalyc no abrió con WebFetch; se leyó la copia de Dialnet.

## Auditoría 41 (Crónica 2, «El raudal que no se dejaba pasar») — 4 dic 2026
- Mención de Wikipedia: fuente «Wikipedia en español. «Expedición de Límites del Orinoco»». Los datos que podían venir de ahí están en la Parte IV (convoy de Solano, cifras, fechas).
- Perera, «La expedición de límites de 1750 en la Guayana española» (Dialnet 5764614) los confirma: Solano salió en febrero de 1756 de «Ciudad Guayana» (así lo escribe Perera; no se interpreta); 8 champanes de carga, 1 piragua de cocina, 3 falúas, 3 piraguas, 3 curiaras; 126 indígenas y 13 soldados; 28 de marzo de 1756, «decantado imposible», tres días y medio; Maipures a ~60 km; jefe guaipunabi «Cuseru (Crucero)». Sánchez Galán murió en noviembre de 1755 en Atures. Barcos frente a Cumaná el 8 abr 1754; Iturriaga escribe desde Cumaná el 28 abr 1754.
- Dos retoques: (1) Löfling «murió de fiebres» pasa a «murió en febrero de 1756, después de estar con fiebres desde septiembre de 1754» (Perera no da causa explícita de la muerte). (2) El jefe es Cuseru en Perera y Cruzero en Frechione (Crónica 8): añadido «Crucero o Cruzero, según la fuente».
- Fuente Wikipedia sustituida por nota de contraste con Perera. «Wikipedia no se usa como autoridad.»
- Pendiente no verificado en esta crónica: Caulín (nueve champanes) y la nota de 1743 de la traducción inglesa de Humboldt ya estaban tratadas antes; no se tocaron. La entrada «Fundación Empresas Polar» no se pudo abrir (bibliofep bloqueado).
- Lección técnica: en el REPL, `load(id, '2')` sobrescribe la variable global `t2` (la pestaña de eedh.us). Usar claves 'c2', 'c1', etc. y no '2'. Se recreó con `browser.tabs.create('https://www.eedh.us/', {active:false})`.

## Auditoría 42 — Crónica 1 (Gumilla), 4 dic 2026
- Única mención de Wikipedia: la fuente «fechas de nacimiento, cargos y muerte». Reemplazada por Cervantes Virtual, Donís Ríos (BANH 69, n.º 273, 1986) y el artículo de la Sociedad Geográfica de Colombia; la nota dice que Wikipedia no se usa como autoridad.
- Nacimiento 3 mayo 1686 (Donís Ríos); el texto sogeocol deduce 1687 o 1688 del registro de embarque de 1705 (18 años). Edad en 1705: «dieciocho o diecinueve, según la fuente». Quitado «a los 29 años» (cuenta hecha desde 1686) y «a los veintinueve años» del cuerpo.
- Noviciado: 1702 (Cervantes Virtual, Biografías y Vidas) vs 13-jun-1704 (Diccionario de Historia de Venezuela). Dicho en el texto.
- Rector: Cartagena (Biografías y Vidas, manresa-sj.org) vs Tunja (texto sogeocol, según la portada del libro). Dicho en cuerpo e infobox; no se decide.
- Muerte: 1750 en Los Llanos (Cervantes Virtual). El «16 de julio» solo aparece en Hispanopedia/Lecturalia (derivados de Wikipedia): quitado de cuerpo, infobox y línea de tiempo; nota «el día exacto no se ha podido confirmar».
- Procurador 1738-1743 se mantiene (1738: Biografías y Vidas, manresa; regreso 1743: sogeocol). Superior 1724-1730 no estaba en el texto y no se añade (solo Hispanopedia).
- Incoherencia interna corregida: el dek decía «treinta años» en los Llanos y el cuerpo «veintitrés»; ahora «más de veinte años».
- Lección REPL: si `edit` falla con «tab is not fronted», cerrar pestañas viejas de Blogger (`browser.tabs.close`) y reintentar; comprobar siempre el feed, no la captura.

## Auditoría 43 — Crónica 18 (Oviedo, ciudades), 4 dic 2026
- Las 12 menciones de Wikipedia (6 ES + 6 EN) ya eran atribuciones abiertas («Wikipedia da…», «no vimos la probanza de Ortega»), no datos sin fuente. Se mantienen: la versión existe y hay que decirla; no se presenta como hecho.
- Ajuste: la atribución del golpe a García de Paredes (testimonio de Ortega) aparece en el artículo de Wikipedia sobre García de Paredes; ahora se dice así. «Fernández de Serpa» → «Diego Hernández de Serpa» (forma de Ramos Guédez y BlackPast).
- Fuente: añadido «Wikipedia no se usa como autoridad; solo se deja constancia de lo que sostiene».
- Reverificado: Ramos Guédez (UNAM, Archipiélago) rebelión dic 1552 – primeros meses de 1553, sin fecha de muerte; las probanzas que cita (Fernández Escorcha, Angulo de Villegas) atribuyen la muerte a Diego de Escorcha; no menciona probanza de Ortega. Oviedo (índice cap. VIII): Losada «lo vence y mata en una batalla». BlackPast: 1555, Losada.
- Aviso: un resumen automático de WebFetch dijo que Oviedo «no narra la muerte de Miguel»; es falso según el índice del cap. VIII. Los resúmenes de WebFetch no valen como lectura del texto.
- Pendiente: «en 628» (Nirgua) copia la abreviatura de Oviedo (1628); valorar aclararlo.

## Auditoría 44 — Crónica 19 (Gumilla y el Casiquiare), 4 dic 2026
- Acuña 1639 «describió el Casiquiare»: solo lo dice Wikipedia en inglés, y en su artículo sobre el Casiquiare esa frase no lleva nota. Un estudio de Domingos Maurício Gomes dos Santos (Universidad de Coimbra, dl.uc.pt) atribuye el primer aviso decisivo a Europa al jesuita João Ferreira (su carta, que reenvía la de Román, llega a La Condamine en marzo de 1745) y, según el resumen leído, no atribuye a Acuña la descripción. Se deja como «no confirmado», ahora con ese estudio.
- Román: la relación lleva en el título «del 4 de febrero al 15 de octubre de 1744» (nota 24 del estudio de Coimbra). Ese mismo estudio escribe «1643» en un punto: errata, no se usa. Muse (libro sobre los yekuana), MDPI 2019 y enciclopedia.cat también dan 1744.
- Solano 1756: Wikipedia en inglés lo toma del artículo «Amazon» de George Earl Church, Encyclopaedia Britannica 1911, p. 787 (no leído). Se dice así en el texto.
- Humboldt: 1799 es el año de salida de España (5 de junio, Seemann, HiN XXI, 41, 2020); el Casiquiare se navegó en mayo de 1800 (Water 11(10), 2068, 2019, da el 10 de mayo; enciclopedia.cat dice que el 12 de mayo empezó a remontarlo: dos días distintos, por eso el texto dice «mayo de 1800»). Resuelta la duda «1799/1800» que estaba abierta.
- Gumilla (armonizado con Crónica 1): ingreso 1702 (Cervantes Virtual, Biografías y Vidas) o 13 de junio de 1704 (Diccionario de Historia de Venezuela); el día de la muerte («16 de julio») no está en fuentes académicas, se quita «varias fuentes»; Wikipedia fuera de la fuente de biografías.
- ERROR PROPIO corregido en la misma sesión: puse que «provincial» no se podía confirmar, pero la portada de 1745 (leída en la propia crónica) dice «provincial que fue del Nuevo Reino de Granada». Lección: antes de marcar un dato como no confirmado, buscarlo en el texto del propio artículo.
- Pendiente: Gomes dos Santos fue leído por resumen de WebFetch (no el PDF completo); el título exacto del estudio no consta; Church 1911 no leído; informe de la comisión de límites no visto.

## Auditoría 45 — «Los ojos de Francia: Depons y Dauxion Lavaysse» (2026-12-04)

Texto primario leído (parcial, vía WebFetch con paginación): Depons, *Voyage à la partie orientale de la Terre-Ferme* (París, 1806), tomo 1 (introducción y cap. III) y tomo 2, en Manioc. El shell no alcanza manioc.univ-antilles.fr; WebFetch resume, así que las citas de página son orientativas y el artículo dice «lectura parcial».

Corregido (ES+EN, verificado en el feed):
- «Hacia 1790 vivía en Saint-Domingue… cuando la isla se rebeló, se fue»: era solo Wikipedia en inglés. Lo comprobado por la BnF: en 1790 firma como «M. de Pons» unas *Observations sur la situation politique de Saint-Domingue*. Lo de vivir allí y huir de la revuelta queda marcado como no confirmado. La portada del libro lo llama «ex-agent du gouvernement françois à Caracas».
- «Terminó el libro en 1805»: lo que consta es el mapa fechado en 1805 y la obra publicada en 1806, en tres tomos.
- Caracas 40.000: atribuido a Wikipedia en inglés (cita una página de divulgación); no aparece en los capítulos leídos.
- «Plata de México» → «dinero acuñado».
- Cacao «no era más que una cuarta parte» → «no llegaba a la cuarta parte».
- Error de fondo: el artículo decía «no hay censo exacto… un hombre que suma lo que le dicen, lo que ve y lo que le sirve» y «sus cifras no dicen cuál fue su fuente». Falso para la población: Depons declara su fuente (secretaría del obispado, 1800-1801, registros anuales de confesión y comunión), da el desglose 500.000 + 100.000 + 80.000 + 34.000 + 14.000 = 728.000 y avisa de que el conteo se queda corto en una cuarta o quinta parte. Reescrito en esas tres frases (cuerpo, Parte V, mitos y verdades) y en la línea de tiempo.
- Fuentes: Wikipedia deja de ser autoridad; entra el texto primario (tomo 1 y 2, Manioc).

Lección: un escepticismo exagerado también es un error. «Sus cifras no dicen su fuente» sonaba rigurosa, pero no se había leído el capítulo donde la dice. Antes de dudar de un autor, leer su método.

Pendiente aquí: la desagregación de los 728.000 por grupos no se nombra en el artículo (no verificada grupo a grupo); «libro de 1807» (segundo libro de Depons) sin releer; los 40.000 de Caracas sin fuente primaria. Posts hermanos que citan a Depons y pueden heredar el error: «Quién escribió Venezuela» (2012842492863435305) y «Escribir América sin verla: la polémica de 1750» (8857037975167755567).

## Auditoría 46 — «Crónica IV · El Dorado · Los Welser», pendientes del pie (2026-12-04)

Post 7580724281788999277. Cierra los dos pendientes de la auditoría 33.
- Fecha de llegada de Alfinger a Coro: 24 de febrero de 1529 en Wikipedia (inglés) y en sus copias (p. ej. Hispanopedia); 28 de febrero en la Fundación Polar («Welser»). Ninguna fuente primaria vista. El texto ya no dice «las fuentes dan el 24»: dice que unas fuentes, entre ellas Wikipedia, dan el 24 y la Polar el 28. La línea de tiempo añade «(el 28, según la Fundación Polar)».
- Leyenda del cacique Mara: Wikipedia en español la presenta como mito y atribuye a Gustavo Ocando Yamarte (*Historia del Zulia*, Caracas, 1986) que esos hechos no constan en fuentes originales; sus fuentes para el relato son una web (Venezuela Tuya) y Rodríguez Díaz y Escamilla Vera (*500 años del nombre de Venezuela*, 1999). El texto pasa de «tradición que recoge Wikipedia» a «leyenda», con la advertencia atribuida. Ocando Yamarte no se ha visto: así consta en el pie.
- Pie de fuentes: Wikipedia ya no aparece como fuente sin más. Queda marcada «solo como atribución» de la fecha del 24 y de la leyenda; «1519 imperial election» queda «solo para las cifras habituales de la elección». Los pies ES y EN comparten estas dos líneas en español (el pie EN ya estaba así de antes).

Lección: una fecha que «dan las fuentes» y que solo se ve en Wikipedia y sus espejos es una sola fuente, no varias.

Pendiente aquí: reemplazar Wikipedia por la capitulación/probanza o por Häberlein/Friede para la fecha de llegada; ver a Ocando Yamarte; la cifra 850.000/543.000 de 1519 sin fuente fuera de Wikipedia (el texto ya la da como «cifras que suelen citarse»); el pie EN con líneas en español.

## Auditoría 47 — Crónica 15, imagen «cifras del Caura»

- Fallo: la imagen con texto incrustado estaba solo en español y se usaba también en la mitad en inglés. La tarjeta 4 mezclaba años y fuentes («censo de 2001 y estudio de 2018») y la tarjeta del caudal daba un solo valor (3.544 m³/s) aunque el texto declara la disputa con ~2.700 m³/s.
- Corrección: dos imágenes nuevas (`cifras-del-caura-v2.webp` en español y `cifras-del-caura-en.webp` en inglés), con cada cifra con su año y su fuente tal como en el texto: 6.250 en 2001 (Wikipedia) y 7.997 en el censo de 2011 (Silva Monterrey 2018); caudal con la cifra alternativa (2.700, Visuotinė lietuvių enciklopedija); longitud 580 a 723 km (745 en una tercera fuente). Textos alternativos actualizados en ambas mitades.
- Verificado en el feed: ruta nueva ES 1, EN 1, ruta vieja 0, pie 2, bloque de lectura 2.
- Lecciones:
  1. Una imagen con texto incrustado necesita una versión por idioma.
  2. Las cifras de la tarjeta deben llevar año y fuente exactamente como el texto; la imagen no puede ocultar una disputa que el texto declara.
  3. Revisar texto alternativo y pie de foto cada vez que cambia la imagen.
- Pendiente en esta crónica: Salto Pará (64 m de altura, 5.608 m de ancho, 257 km de la desembocadura) y caudal del Orinoco sin contrastar con fuente primaria.

## Auditoría 48 — Crónica 15, Salto Pará y caudal del Orinoco

- Orinoco en Ciudad Bolívar: 32.760 m³/s (Wikipedia en inglés, período 1926–2011) y unos 32.700 m³/s de promedio anual (documento del IRD, Francia, sobre el bajo Orinoco; autor no identificado). Coinciden. El Caura (3.544 m³/s) queda en algo más de una décima parte; el cálculo sigue marcado como nuestro. La Wikipedia da al Caroní el 15,5 % del caudal del Orinoco, coherente con ser el primer afluente.
- Salto Pará: 64 m de altura total y 5.608 m de ancho medio (Wikipedia en inglés, que cita el World Waterfall Database); una página de turismo repite los 5.608 m y habla de siete saltos. El ancho es la suma de brazos alrededor de una isla (entre 7 y 9 millas de largo, según un explorador de The Geographical Journal citado en esa Wikipedia), no una sola pared. Antes decíamos que «merece un segundo vistazo»; ahora el texto explica por qué.
- Discrepancias que declaramos sin resolver: distancia a la desembocadura 210 km (Wikipedia en inglés) frente a 257 km (páginas de turismo y enciclopedias en español); altura 64 m frente a un desnivel de 168 m en 7 km entre rápidos y salto, según Pablo Vila (no visto; citado por esas páginas).
- Lecciones: (1) una cifra rara a veces tiene explicación en la definición (ancho total frente a pared única); averiguarla antes de poner «cuidado». (2) Dos páginas que repiten una cifra pueden copiarse entre sí; no cuentan como dos fuentes. (3) Si una fuente cita a un autor, anotarlo como «no visto».
- Pendiente: ver la obra de Pablo Vila o una medición oficial (INE, Ministerio del Ambiente) del Salto Pará.

## Auditoría 49 — Crónica 14 (Fuego en el Cuyuní): Kyk-Over-Al, cesión de 1814-1815 y laudo de 1899

- Post 1815278054386426496, ES+EN, verificado por feed.
- Kyk-Over-Al: Wikipedia en inglés da 1616 como inicio de obra y a Joost van der Hooge al frente de los zelandeses; otras páginas atribuyen la iniciativa al capitán Adriaen Groenewegen, primer comandante 1616–1624 (fuentes débiles: sitio de historia antigua, manual escolar de Stabroek News). Stabroek News dice «quizá hacia 1616» y un resumen de Taylor & Francis dice que la fecha exacta del primer asentamiento es motivo de debate. El texto ahora lo dice; no elegimos fundador.
- Cesión del Esequibo: el registro de Hansard (Cámara de los Comunes, 9 jun 1815) muestra que el cuerpo del Convenio de Londres (13 ago 1814) excluía Demerara, Esequibo y Berbice y las partes se reservaban disponer de ellas por un acuerdo posterior; un artículo adicional cede las colonias «en plena soberanía» (leído por resumen automático de la página, hay que releerlo en el original). La Wikipedia dice cesión oficial el 13 ago 1814 y ratificación neerlandesa el 20 nov 1815; el catálogo de los Archivos Nacionales del Reino Unido (FO 93/46/9) registra un convenio sobre las tres colonias del 12 ago 1815. El texto anterior («pasó a ser territorio británico por el Convenio de 1814») era demasiado seguro; ahora da cada dato con su fuente y no fija una sola fecha.
- Laudo de 1899: ninguna versión del texto decía «3 a 2» ni «unánime», así que no había error que quitar. Se añadió el relato de Mallet-Prevost (Martens quería una decisión unánime y propuso una línea de compromiso, aceptada por los dos árbitros estadounidenses), tal como lo recoge un artículo del American Journal of International Law, junto a la posición del Gobierno de Guyana (el laudo resolvió la disputa). La unanimidad del fallo final no se comprobó en el texto del laudo; pendiente.
- Lecciones: (1) la fecha de un tratado no es la fecha en que el territorio cambia de manos; mirar artículos adicionales, ratificaciones y convenios suplementarios. (2) La Wikipedia y los textos de época pueden decir cosas distintas; dar ambas. (3) Un resumen automático de una página no basta para afirmar algo delicado: releer el original.
- Pendiente: leer el texto del laudo (RIAA XXVIII, pp. 331-340) y los artículos adicionales del Convenio de 1814 en el original; confirmar si el fallo fue unánime; identificar el registro «Berbice» de British Empire citado por Wikipedia para el 20 nov 1815.

## Auditoría 50 — Crónica 16 (Centurión y la noche de 1775)

- Se leyó el artículo original de Silva Monterrey (Antropológica 99-100, 2003, pp. 73-95, biblat.unam.mx). Dice solo 1775, atribuye el dato a «los estudiosos» sin nombrarlos y cita a Civrieux 1970, p. 17, para la quema de los fortines. No menciona 1776. Barandiarán 1979 no se cita en ese pasaje: aparece en la introducción como compilador de episodios bélicos ye'kwana, el que más trabajó en el Caura. El texto del blog ya coincidía; se añadió «página 17».
- La versión que vimos del artículo no trae bibliografía. Por otras fuentes: Civrieux 1970 sería «Watunna. Mitología makiritare» (Monte Ávila); una tesis de la UNEG atribuye a «Civrieux 1970:17» la misma acción. Barandiarán 1979 sería «Introducción a la cosmovisión de los indios ye'kuana-makiritare» (UCAB), según la bibliografía de Encyclopedia.com. Ambos quedan «por confirmar»: no vimos las obras.
- «Partes de Centurión de 1775 y 1776» en el AGI: no se pudo comprobar que existan. Sí consta que hay cartas suyas en legajos «Caracas» del AGI (Caracas 136 y 137, citados por un artículo de la UNIA) y que sus papeles están en el Archivo General de la Nación de Caracas (citado por González del Campo, BANH 1993). El texto ahora pide buscar «correspondencia» y dice que falta comprobar los partes de 1775-1776.
- «Y 1776»: sin cambios. La Wikipedia inglesa lo dice («1775 and 1776»); ningún estudio lo respalda. 1776 es el fin del gobierno de Centurión (Estraño).
- Lección: no escribir en el texto que un documento de archivo «existe» solo porque queremos buscarlo; decir qué fondo guarda qué, con fuente, y qué falta comprobar. Y si un artículo citado no trae bibliografía, los títulos deducidos por otras fuentes se marcan «por confirmar».
- Pendiente de esta crónica: leer Watunna (introducción, p. 17) y a Barandiarán 1979; revisar PARES por documentos de Centurión de 1775-1776; el dato de la Wikipedia sobre 1744 vs 1759 ya está anotado como conjetura.

## Auditoría 51 — Crónica 12 (¿Quién fundó La Esmeralda?)

- Post 1542352668198788144, ES+EN, verificado por feed (títulos nuevos 3+3, antiguos 0, bloques sl-pie 2 y sl-v 2).
- Fecha de 1759: es solo el inicio de las exploraciones de Diez de la Fuente (dic 1759–nov 1760), no una fecha de fundación. El subtítulo (dek) enumeraba 1759 como fundación; ahora dice 1758, 1760, 1767 o 1768. 1758 viene de una página de divulgación (elbibliote.com, «Amazonas: la vida en la colonia») y de la ficha de la Wikipedia en inglés, que hablan de una primera fundación del sargento Francisco Fernández de Bobadilla; no vimos fuente primaria.
- Título de la sección «Cuatro fechas»: pasó a «Varias fechas para un pueblo» (hay 1758, 1760, 1767 y 1768, y además la escena de 1767 y la discusión de qué es «fundar»; no conviene fijar un número).
- 5 oct 1768: González del Campo (BANH n.º 303, 1993, p. 297, nota 3) lo describe como un oficio a Centurión que aprueba la expedición de «A. Díaz de la Fuente» (San Ildefonso) y dispone 6.000 pesos de las cajas reales de Cumaná. Ella no lo llama orden real; la cronología de Américo Fernández sí habla de orden del rey. Texto: cada uno con su palabra, sin resolver. Lectura de la nota hecha por resumen automático de la página: indicativa, falta releer el original.
- Apellido del alférez: aparece como Diez, Díez o Díaz de la Fuente según la fuente. Se anotó en el texto y se mantiene «Diez».
- Escena del 17 marzo 1767 (60 españoles, caciques Wadena y Wasaha, 3.000 indígenas): la trae la Wikipedia en inglés y la repite la Wikipedia en español en su artículo del municipio Alto Orinoco; la ficha en español de La Esmeralda solo dice 1767 y cita a Lucena Giraldo (1993). De ese autor y año hay «Laboratorio tropical. La Expedición de Límites al Orinoco, 1750-1767» (Monte Ávila y CSIC, 1993), pero no pudimos confirmar que sea la obra citada: queda dicho en el texto. Zuleima Jiménez: no se halló su obra.
- Humboldt (80 habitantes, error mineralógico, pobreza, zancudos, tres lenguas): comprobado contra «Personal Narrative» (Cambridge); sin cambios.
- Lecciones: (1) un año que aparece en una lista de «fechas de fundación» hay que comprobar si es de fundación o de otra cosa (aquí, exploración). (2) Cuando dos fuentes llaman distinto a un documento (oficio / orden real), dar las dos palabras. (3) Si hay varias obras posibles del mismo autor y año, no escoger una: decirlo.
- Pendiente: releer en el original la nota 3 de González del Campo (p. 297); buscar el documento de 1768 en archivo (AGI, Caracas); ver Lucena Giraldo 1993 y confirmar qué cita la Wikipedia; fuente primaria del sargento Fernández de Bobadilla (1758).

## Auditoría 52 — Crónica 13 (El lago que no estaba): Waterton, Schomburgk y «1812 y 1840»

- Post 6160994579860285803, ES+EN, verificado por feed (12 reemplazos nuevos presentes; sl-pie 2, sl-v 2).
- Waterton, «Wanderings in South America» (Project Gutenberg 8159), primer viaje, que empieza en abril de 1812: lee en el texto original que las partes bajas de la llanura parecen un lago en las lluvias periódicas y que «no es improbable» que de ahí viniera la idea del Parime, pero lo llama conjetura; además dice que la existencia del lago es dudosa y cita a un viejo oficial portugués que lo tenía por imaginario. Conclusión: «Waterton, 1812» es correcto como año del viaje y su idea es la inundación, pero como conjetura y junto a la duda general. No comprobamos el año de publicación del libro (no lo decimos en el texto).
- Schomburgk: su informe «Journey from Fort San Joaquim, on the Rio Branco, to Roraima, and thence by the rivers Parima and Merewari to Esmeralda, on the Orinoco, in 1838-9» (Journal of the RGS, vol. 10, 1840, darwin-online) propone otra cosa: pregunta si las barreras de montañas contuvieron un antiguo lago al que atribuir la tradición del Parime. La inundación estacional se la atribuye la Wikipedia a su «Description of British Guiana» (1840, p. 6), que NO vimos. Y «1840» es año de publicación, no de visita (Amucu a fines de 1835, por un artículo divulgativo; el informe lo ubica en 1838-39). Texto corregido en cuerpo, resumen, línea de tiempo, fuentes y nota de método.
- Humboldt como autor de la idea de inundación: solo lo dice Porro; se mantiene «según la fuente».
- Lecciones: (1) una atribución de Wikipedia («X propuso Y en el año Z») puede mezclar año de viaje, año de publicación y obra distinta; leer la obra o decir que no la vimos. (2) Distinguir conjetura de tesis: Waterton lo dice como conjetura. (3) Cuando el autor propone otra explicación (antiguo lago), no pegarle la etiqueta de la Wikipedia.
- Pendiente: ver «Description of British Guiana» p. 6 (Cambridge University Press, 2010, reimpresión de 1840) y confirmar si propone la inundación; año de publicación de Wanderings; camino La Esmeralda–Caura (Polar vs Haro: 19 vs 20 puestos) y levantamiento de 1777 siguen con una sola fuente cada uno, ya marcados en el texto.

## Auditoría 53 — Crónica 17 (Oviedo y Baños, *Tesoro de noticias*)
- Fecha del *Tesoro de noticias*: el título completo de la obra, según la ficha de la Real Academia de la Historia (DBE) y el catálogo de la edición de 1967, dice «el año de 1703». La Fundación Tavera (LANIC) dice que el original está en el Archivo Municipal de Caracas y llega hasta 1703; la continuación posterior sería del regidor Juan Luis de Escalona.
- Lemmo (siguiendo a Parra León) dice 1710. Se mantiene atribuida a ellos. Que 1710 sea otra cosa (Oviedo fue alcalde ese año) es conjetura nuestra y está marcada como tal en el texto.
- Picón Febres: título del artículo no confirmado por búsqueda; se deja «no lo hemos leído, no sabemos su fecha».
- Editado ES+EN: párrafo del Tesoro, dos fuentes nuevas (DBE y Fundación Tavera/LANIC) y nota de método. Verificado en el feed (nuevos 1, viejos 0 salvo prefijos, sl-pie 2, sl-v 2).
- Pendiente: leer el manuscrito/edición de 1971 para confirmar el título; fecha del artículo de Picón Febres; Spanish Wikipedia dice regidor perpetuo 1722 (Polar: 1703), se usa Polar.

## Auditoría 54 — Crónica 18 (Barquisimeto, Valencia, Trujillo, rebelión de Miguel)
- Ramos Guédez, «La rebelión del negro Miguel en la historiografía venezolana»: es un artículo de la revista *Archipiélago* (UNAM), sección «La tercera raíz de América» (Afroamérica México A.C.), pp. 58-62. El PDF no imprime número ni año; habla de los 450 años de la rebelión «conmemorados en 2003», así que lo situamos hacia 2003 (inferencia, marcada). Existe también como capítulo («un balance crítico») en su libro *La africanía en Venezuela* (Caracas; año sin confirmar). Dice: rebelión entre diciembre de 1552 y comienzos de 1553; cita AGN, Encomiendas, tomos II (Francisco Fernández Escorcha) y III (Juan Angulo de Villegas): ambos dan la muerte de Miguel al capitán Diego de Escorcha; ambos tienen interés familiar en la encomienda.
- Wikipedia en español («Rebelión del Negro Miguel»): da 1555 para la rebelión, sin año para la muerte de Miguel, no menciona la muerte del sacerdote; atribuye la muerte a García de Paredes según el capitán Diego de Ortega. Corregida la frase: antes parecía que Wikipedia fechaba también el ataque y la muerte del sacerdote (eso es de BlackPast).
- Trujillo 1570: Briceño Perozo, discurso leído el 9 oct 1984 (427 años) y publicado en el *Boletín ANH* vol. 68, n.º 270 (1985): entre 1557 y 1569 la ciudad deambula, luego fija su asiento. Su *Historia de Trujillo* (Italgráfica, Caracas, 1984), transcrita por Diario de los Andes: 1570, cabildo instalado el 27 oct 1570 en el valle del Castán. Otros lo estiman en 1571-72 (Briceño Iragorry según un columnista; Alfaro-Pareja 1572). Se deja abierta; 1570 respaldada por Briceño, 1572 por Alfaro-Pareja.
- Editado ES+EN: 10 reemplazos; verificado en el feed.
- Pendiente: ver el libro de Briceño (1984) y el documento del 27 oct 1570 en original; año de *La africanía en Venezuela*; número de *Archipiélago* donde salió el artículo; BlackPast no releído en esta pasada.

## Auditoría 55 — Crónica 19 (Gumilla, El Orinoco ilustrado)
- Gomes dos Santos: título exacto «Quem notificou para a Europa a ligação do Orenoco com o Amazonas?»; el PDF de Coimbra no imprime revista ni año (solo «T. XIV» en el encabezado). Revista y año, sin confirmar.
- La frase del estudio sobre Acuña nos llegó cortada («O P. Cristóvão de Acuña, com-…»). Antes decíamos que el estudio «no cuenta a Acuña»: se retiró esa afirmación. Solo consta que, para el estudio, antes de Román había sospechas nacidas de vagas tradiciones indígenas desde Orellana.
- Britannica 1911, «Amazon» (visto en Wikisource): atribuye la comprobación de 1756 a la comisión de «Yturriaga y Solano» y da a Acuña (1639) como primero en informar del canal. La página solo muestra las iniciales «G. E. C.»; la atribución a George Earl Church viene de Wikipedia. Se cambió «que no hemos leído» por lo que dice el texto.
- Retractación: el estudio cita las Mémoires de Trévoux (enero de 1748, pp. 189-191; rectificación de febrero de 1748, pp. 370-383, provocada por La Condamine): la reseña de la edición de 1745 decía que Gumilla ya no sostenía la negativa. Es de segunda mano (Trévoux no visto) y no es una retractación impresa de Gumilla. Texto de la crónica corregido en ES y EN (resumen en un minuto y parte de adversarios).
- Pendientes: informe de la comisión de límites (no visto); revista/año del estudio de Coimbra; Trévoux original; fecha de regreso de Gumilla a América (1743 en en.wikipedia vs después de 1745 en nota del Banco de la República; no decidida y no incluida en el artículo); autor del Boletín ANH n.º 258 (1982) (Yépez Castillo, sin confirmar en el artículo).
- Lección: una frase truncada por el extractor no se convierte en afirmación sobre lo que el estudio «no dice».

## Auditoría 56 — Crónica 2 (el raudal de Atures)
- «Nueve champanes y varias falúas de buen porte» NO es un texto de Caulín que hayamos visto. Viene de una nota de la traducción inglesa de Humboldt por Helen Maria Williams (1821, vol. V parte I, cap. XX): remite a la Historia corográfica de Caulín, p. 72, y dice que Caulín «parece pensar» que los raudales se habían vuelto más fáciles desde Gumilla porque la expedición de Solano hizo subir «nine large boats (champanes)». Las «falúas» de esa frase no aparecen en la nota (en el convoy de Perera sí: 3 falúas). Corregido: la cifra se da como la cita Humboldt, Caulín no visto, y se señala el choque con los 8 champanes de carga de Perera.
- La nota que fecha en 1743 el éxito de Solano está en esa misma nota de Williams; el propio Humboldt escribe 1756 en otros pasajes (cap. XXII y otros). No sabemos si el 1743 es de Humboldt, de la traducción o de la imprenta. Se quitó la frase «Hasta un gran viajero pudo desordenar los años», que suponía que era error de Humboldt. En la traducción de Ross (Gutenberg 7014), los fragmentos leídos no mostraron esa nota; no se afirma nada sobre ella.
- Convoy de Solano confirmado en Perera (Procesos 41, 2015): febrero de 1756, 8 champanes de carga, 1 piragua de cocina, 3 falúas, 3 piraguas, 3 curiaras, 126 indígenas, 13 soldados; «decantado imposible» el 28 de marzo de 1756, tres días y medio (cita de Solano, «Viaje…»).
- Fundación Polar: la entrada «Expedición de Límites de 1754-1761» es de Manuel Lucena Giraldo (Solano alcanza los raudales en febrero de 1756 y cruza Atures al mes siguiente); la entrada «Solano y Bote, José de» da el 28.3.1756. Añadido el autor a la fuente.
- Humboldt (Williams) también dice que Caulín acompañó la expedición de Iturriaga y Solano, y que la información de Caulín sobre el Alto Orinoco venía de los militares de Solano; coherente con que Caulín no pasara Maipures.
- Pendientes de Crónica 2: texto de Caulín p. 72 en su edición (1779 o la de la ANH 1992); latitud 5°37'34" y los «más de cinco grados» de error de Gumilla contra Humboldt; muerte de Löfling (RAH); Sánchez Galán (Perera lo da: enfermó y murió en noviembre de 1755).
- Lección: una cifra «según Caulín» que llega por una nota de Humboldt es de Humboldt hasta que se lee a Caulín.

## Auditoría 57 — Löfling (Crónicas 2, 6 y 8)
- Confirmado con varias fuentes: llegada a Madrid 20 oct 1751 (Puig-Samper vía Larramendi; cronología de es.wikipedia solo como pista); salida de Madrid 20 oct 1753; salida de Cádiz 15 feb 1754 (RJB-CSIC, Medina Rubio, Dunér/Populär Historia con su diario); Cumaná 11 abr 1754 (Medina Rubio, Lund, Traviezo); muerte 22 feb 1756 en San Antonio de Caroní, 27 años (SBL, BnF, RJB, SGE, Medina Rubio, inventario de bienes citado por Puig-Samper); entierro al pie de un naranjo (SBL, Dunér, Puig-Samper).
- Valores atípicos descartados y anotados: llegada a Madrid 9 oct y salida de Cádiz 28 ene (PDF de jornadas, Caracas 2023); salida 14 feb (Traviezo); muerte «1755» en «Murucuri» (JSTOR Global Plants). Nacimiento: 31 ene (Puig-Samper, BnF, Traviezo) frente a 20 ene (SBL, Dunér); ya señalado en la Crónica 8.
- «Fiebres desde septiembre de 1754» (Crónica 2): se sostiene. RJB-CSIC y Puig-Samper recogen fiebres y recaídas en Cumaná en el último trimestre de 1754; hubo otro episodio en septiembre-octubre de 1755 en Guayana/Caroní. La Crónica 2 no se cambia.
- Crónica 8 corregida (ES+EN): origen de la misión (Wikipedia y JSTOR lo cuentan como petición del lado español, Puig-Samper como propuesta de Linneo; documento original pendiente); retirado «el mejor y el más amado» (solo consta «más amado», SBL); retirado «gracias a sus dos ayudantes» (no hallado en fuentes; consta que los manuscritos están en el Real Jardín Botánico y Linneo recibió copias de Madrid); añadidas tres fuentes (SBL, JSTOR, RJB).
- Pendientes: Dunér/Lund llama «Purísima Concepción del Caroní» a las ruinas de la misión (nombre posterior según Populär Historia); Medina Rubio y RJB difieren en la llegada a Guayana (3 mayo / 29 abril); inventario de bienes original; confirmar con Puig-Samper (core.ac.uk dio 403) el pasaje del origen de la misión; RAH sin consultar.

## Auditoría 58 — Crónica 1 (Gumilla)

**Qué se corrigió en la Crónica 1 (ES+EN, verificado en el feed):**
- Inicio de las misiones: «hacia 1715 o 1716 según la fuente» y fin «1737 o 1738»; años en la Orinoquía: «entre 21 y 23», ya no «unos 23».
- Procurador: 1738-1743 (Illes i Imperis, SVHM, Del Cairo) frente a 1739-1743 (Fundación Polar); ambas cifras en la ficha.
- Cuándo supo Gumilla de la conexión hallada por Román: ya no se afirma «1743» como hecho. Se muestran las versiones (Castro Roldán/Backer: 1743, y el hallazgo en 1740; tesis UAB: 1744 en Cartagena; viaje documentado de Román: 4 feb-15 oct 1744, Haro Cuesta). Las fechas no encajan; documento original pendiente.
- Muerte: la frase «el día exacto no se ha podido confirmar en fuentes académicas» era falsa. La RAH (Diccionario Biográfico) y la Fundación Polar (DHV) dan el 16 de julio de 1750. Lugar distinto: RAH, Llanos del Orinoco; Polar, San Ignacio de Betoyes.
- Fuentes: se quitó la afirmación de que 16 de julio de 1750 y los cargos «solo aparecen en sitios derivados de Wikipedia» (desmentida). Se añadieron RAH, Polar, Illes i Imperis, SVHM, Haro Cuesta y la tesis UAB 2024.

**Discrepancias entre fuentes (cada cifra atribuida, ninguna zanjada por nuestra cuenta):**
- Inicio de misión 1715 (Sogeocol, RAH, Illes i Imperis, biografiasyvidas) / 1716 (Polar, Gumilla.org–Rey Fajardo). Fin 1737 (RAH, Polar, Illes) / 1738 (Sogeocol).
- Rector: Cartagena 1737-1738 (Polar, SVHM) / Tunja (portada, edición Sogeocol).
- Regreso: Cádiz feb 1743 con ocho religiosos (Sogeocol) / «siete jesuitas más» (derivados de Wikipedia, SVHM).
- Descubrimiento del Casiquiare: 1740 (Castro Roldán/Backer) / 1744 (Haro Cuesta, ULA-Röhl); un artículo de Rey Fajardo lo atribuye a Bernardo Rotella (choca con Román).
- Sogeocol: «treinta y seis años en Indias y veintiséis en misiones» al ser procurador (≈1741): cifra que no cuadra con las demás.

**Pendientes (documentos primarios no vistos):** Informe del P. Román 1749 (ANH, Caracas); relación «Descubrimiento de la comunicación…» 1744 (ANB, Reales Cédulas t. 14); título completo de la tesis UAB; lugar exacto de la muerte.

**Lección:** una frase del tipo «solo aparece en sitios derivados de Wikipedia» es una afirmación negativa muy fuerte; hay que buscar en diccionarios biográficos institucionales (RAH, Polar) antes de escribirla. Y ante fechas que no encajan, mostrar las versiones con su fuente en vez de elegir una.

## Auditoría 59 — Crónica 6 (capuchinos catalanes en Guayana)

**Qué se corrigió (ES+EN, verificado en el feed: 14 cambios, todo nuevo=1, antiguo=0):**
- Caruachi 1817: la crónica decía «las fuentes no coinciden en cuántos». Había cifras. Una obra capuchina (Los franciscanos capuchinos en Venezuela, t. II, Misión de Cumaná; bidicap.org, registro BCCCAP…504; autor NO visible en la copia) da: 34 religiosos presos y llevados a Caruachi; 14 muertos de viruela y privaciones; 20 ejecutados el 7 de mayo de 1817 (18 misioneros y 2 enfermeros) por los indios de la guarnición; 7 huyeron y 2 de ellos murieron en el viaje. Serafín de Arens (superviviente, carta desde Martinica, vía Osorio-Bortolussi 2021 que cita Carrocera III, p. 325): 41 misioneros vivos a fines de febrero, 34 muertos, 20 a lanza y machete en Caruachi. Cuadra: 41 = 34 presos + 7 huidos.
- Responsables (versiones, ninguna zanjada): Obando 1828 culpa a Bolívar; obispo de Popayán lo defiende y señala a Piar, Lara y Monzón; el vicario Blanco no nombra culpable; Piar desaprobó el hecho y lo atribuyó a Bolívar; rumor de Baralt y Díaz sobre una frase de Bolívar; Torrente culpa a Piar (22 muertos); la biografía de Piar de la BNV niega premeditación; J. D. Díaz dice que Piar actuó por instrucciones de Bolívar; el diario de Piar no menciona el hecho (Osorio-Bortolussi); leyenda de Peraza (orden de «despachar» mal entendida) tratada como leyenda y no usada.
- Reparto de territorios entre las tres órdenes: la crónica daba solo 1732 (Reja y Fistel). Del Cairo y Rozo (2006) y Donís Ríos (Montalbán, UCAB) hablan de convenio/concordia de 1734, aprobada luego por el rey. Un artículo de prensa local da el 20 de marzo de 1734 en Santo Tomé (no usado: fuente débil). Ahora: «1734 (o 1732)», sin decidir si fue uno o dos actos.
- Línea de tiempo: se quitó «1735 Taricura destruye San Antonio de Caroní», sin respaldo. Un artículo de prensa local (Primicia, 2025) dice lo contrario: en 1735 Taricura atacó Mamo y, al llegar a San Antonio del Caroní, los caribes huyeron. Se dejó 1733 (informe que dice que Taricura recibió ayuda de algunos holandeses), que sí sostiene el cuerpo del texto.
- Fuentes añadidas: obra capuchina, Osorio-Bortolussi 2021, biografías de Piar (BNV), Donís Ríos, Del Cairo y Rozo.

**Discrepancia menor:** fecha de la matanza 7 de mayo (obra capuchina, El Debate 2026) frente al 6 de mayo (columna de El Nacional, que además cuenta 20 más 2 enfermeros indígenas). Se usó el 7.

**Pendientes (no vistos):** relación de Duarte Level (sobre la que se apoya el detalle del 7 de mayo); Carrocera III, p. 325 (carta de Arens); autor de la obra capuchina; cartas originales de 1750-1758 y los capítulos de De Gruyter (no re-verificados en esta auditoría); cifra de 21.246 indios de 1816; mapa de 1779 y «doce años de residencia» (nota de Strickland).

**Lección:** una frase «las fuentes no coinciden» hay que comprobarla con una fuente de la propia orden: en este caso la obra capuchina y la carta del superviviente sí daban cifras claras y coherentes entre sí. Y toda línea de la cronología debe poder rastrearse al cuerpo del texto o a una fuente.

## Auditoría 60 — Crónica 8 (Löfling y la Expedición de Límites)

Fecha: 2026-12-04. Post 7583538716998263889 (ES + EN, verificado en el feed: 20 cambios, ninguno pendiente).

Errores encontrados y corregidos:
- «Llegada a Santo Tomé: 22 de junio de 1755» estaba mal leído. Perera solo dice «el 22», después de la muerte de Haller en junio. Haro Cuesta (UCV, 2017) y la Cronología de la Fundación Polar dan el 22 de julio de 1755. El diccionario de la Fundación Polar dice «abril de 1755», que no cuadra con la salida de Iturriaga de Cumaná el 22 de abril. Corregido a 22 de julio, con las tres versiones dichas en el texto.
- El convoy del 6 de agosto de 1754 (15 embarcaciones) llevaba a tres comisarios (Alvarado, Urrutia, Solano), no a Iturriaga, que salió de Cumaná el 22 de abril de 1755 (Perera). La ficha y la línea de tiempo decían «la expedición zarpa». Corregido.
- Referencia cruzada heredada de la Crónica 6: «Taricura la destruyó en 1735». Ya no se sostiene (auditoría 59). Quitada; en su lugar, itinerario de Löfling según el Real Jardín Botánico (Santo Tomé 29 de abril de 1755; misiones de Guayana desde comienzos de mayo; fiebre en septiembre).
- Urrutia y Guillén: «fechas que el artículo no precisa». Perera sí las sitúa entre enero y febrero de 1755; Haro da el 13 de enero de 1755 para Urrutia y Atehortúa (Univ. de Antioquia) para los dos. Añadido.
- «Fue el principio de un ciclo de muertes» era falso en el orden (Urrutia murió antes). Cambiado a «Hubo un ciclo de muertes».

Verificado sin cambios: Iturriaga nació en Azpeitia el 23 de diciembre de 1699 y murió en Pampatar el 14 de diciembre de 1767 (RAH); Löfling murió el 22 de febrero de 1756 en San Antonio de Caroní (RAH, SBL, RJB, Lund); salida de Cádiz el 15 de febrero de 1754; Moitaco en abril de 1755 (Lund, RJB); Haller murió en junio de 1755 (Perera); Sánchez Galán en noviembre de 1755 (Perera, Haro).

Discrepancias que se dejan dichas, no resueltas:
- Llegada de Löfling a Cumaná: 11 de abril de 1754 (Puig-Samper, Dunér/Lund); 9 de abril en un artículo de Dialnet n.º 5576264; 10 de abril en Wikipedia (no es autoridad).
- Nacimiento de Löfling: 31 de enero (Puig-Samper, RAH) o 20 de enero de 1729 (Dunér, SBL). Podrían ser el mismo día en dos calendarios (once días de diferencia entre juliano y gregoriano). Es una conjetura nuestra, no está en las fuentes; no se escribió en el artículo.
- Dónde murió Haller: una carta de Bruno Salvador Carmona (citada en el artículo «Pedro Virgili y Pehr Löfling», revista.raha.es) dice que en Trinidad. No se añadió; falta verificar la carta.
- La misión del Caroní: el resumen de Lund menciona las ruinas de la Purísima Concepción del Caroní cerca de Ciudad Guayana; todas las fuentes sobre la muerte dicen San Antonio de Caroní. No se tocó.

Lección: una fecha que una fuente da solo por el día («el 22») no se completa con el mes del párrafo anterior. Se contrasta con una segunda fuente o se dice que falta el mes. Y cuando se corrige una crónica, hay que buscar las referencias cruzadas a ese dato en las demás.

## Auditoría 61 — Crónica 2 (El raudal que no se dejaba pasar)

Verificado contra Williams (1821), tomo V (traducción de Humboldt):
- Latitud de Atures 5° 37′ 34″ N: confirmada. Humboldt dice que Gumilla se equivocó en "más de 5° 10′"; el artículo decía solo "más de cinco grados". Corregido a "cinco grados y diez minutos".
- Nota sobre Caulín (Historia corográfica, p. 72, nueve champanes): confirmada en la nota de Williams. El artículo ya señalaba, en la Parte VI y en «Mitos y verdades», que la misma nota fecha en 1743 la expedición de Solano; no se repitió.
- Ni Gumilla, ni Gilij, ni Caulín pasaron el raudal de Maipures: confirmado.
- Sánchez Galán: murió en Atures el 28 de noviembre de 1755 (Haro). Añadido el día con atribución.

Pendiente (no escrito en el artículo):
- Humboldt da otra latitud de Atures en el cap. XX (5° 38′ 4″, por alturas de estrellas): no verificada en el texto, sin añadir.
- Carmona (carta citada en «Pedro Virgili y Pehr Löfling») describe a Galán como teniente coronel de Artillería; Perera y Haro lo llaman cosmógrafo. Discrepancia sin resolver.
- Texto propio de Caulín (p. 72) no consultado; el artículo sigue citándolo vía Humboldt.

Lección: antes de añadir una aclaración, buscar si el artículo ya la hace en otra sección (casi duplico la nota del 1743).

## Auditoría 62 — Crónica 12 (¿Quién fundó La Esmeralda?)

Verificado:
- González del Campo (Boletín ANH 303, 1993; copia en biblat.unam.mx): la nota 3 es "Oficio a Centurión, aprobando la expedición de A. Díaz de la Fuente", San Ildefonso, 5-10-1768, AGN Caracas, Papeles de Centurión n.º 19. En el texto, el rey aprueba el proyecto de fundar Esmeralda y ordena 6.000 pesos de las cajas reales de Cumaná. Por tanto la "diferencia" oficio/orden real que el artículo decía no resolver NO existía: coincide con la cronología de Fernández. Corregido en el cuerpo, la línea de tiempo, las fuentes y la nota de método.
- Página: la copia de americanistas.es se citaba como p. 297; la de Biblat tiene otra numeración. Se quitó el número de página y se cita la copia vista.
- Lucena Giraldo 1993: la Wikipedia en español cita el capítulo «La supervivencia del proyecto expedicionario…» (pp. 294-302) de Laboratorio tropical (Monte Ávila y CSIC, 1993); Estraño lista el libro. El capítulo no se vio.
- 1758 (Bobadilla): según Estraño (cita a Arellano 1982) fue una exploración (cacao, yekuanas, sitio para puesto en el Casiquiare), no una fundación.
- Fundación Polar (lámina 161, Guayana: paisaje humanizado) da 1767 y nombra como fundadores a Díaz de la Fuente y al capuchino andaluz José Antonio de Jerez. Añadido con atribución.

Pendiente (no escrito):
- Texto de Estraño sobre el capítulo de Lucena y el documento original de 1768 en el AGN: no vistos.
- Origen de la cifra 1767 en Arellano (1982) y Ramos (2016 [1946]) sin consultar.

Lección: cuando un artículo dice "no resolvemos la diferencia" entre dos fuentes, volver a leer la fuente: a veces la diferencia es de nombre (oficio/orden) y desaparece al leer el texto completo.

## Auditoría 63 — Crónica 13 (El lago que no estaba)
- Leída la página 6 de Schomburgk, *A Description of British Guiana* (Londres, 1840), en Google Books. Contiene dos cosas: (1) la idea de un antiguo lago interior ("inland sea") y la pregunta de si de ahí viene la fábula del Parime y El Dorado; (2) que el lago Amucu, en lluvias, inunda las tierras bajas vecinas y sus aguas van en parte al Rupununi y en parte al Rio Branco. NO presenta la inundación como origen del mito del Parime.
- La Wikipedia en inglés ("Lake Parime") apoya la cita del lago antiguo en la p. 6 (nota 46), pero la idea de "sabana inundada = origen del mito" va en otra nota (nota 45, Watkins y otros, que no vimos). Su "Schomburgk 1840" es año de publicación, no de visita (estuvo en Amucu a fines de 1835).
- Artículo corregido (ES+EN): ya no dice que no vimos la *Description*; dice que se leyó la p. 6, qué contiene y que la atribución de la Wikipedia no se pudo confirmar en esa página. Fuente nueva añadida; cronología y nota de método ajustadas ("no el libro entero").
- Pendiente: Watkins y otros (nota 45 de la Wikipedia), Harris y Villiers (2017) para Horstman, Amodio 1995 en el original; el resto de la *Description* (solo se vio la p. 6).
- Lección: cuando el artículo dice "no vimos" una fuente, volver a intentarla; muchas veces está libre en Google Books y la corrección resulta distinta de lo que decía la Wikipedia.

## Auditoría 64 — Crónica 17 (Oviedo y Baños)
- Picón Febres, «El historiador Oviedo y Baños fue un plagiario»: la bibliografía de la Real Academia de la Historia (historia-hispanica.rah.es/biografias/34921) lo da en el Boletín del Archivo del Estado de Mérida, n.º 1, diciembre de 1935. Picón Febres murió en 1918 (Biografías y Vidas, fuente secundaria), así que, si la fecha es buena, es una publicación póstuma; cuándo lo escribió, no se sabe. No leído.
- Misma bibliografía: E. Sanabria, «¿El historiador Oviedo y Baños fue un plagiario?», Crónica de Caracas, X, n.os 55-57 (1963), pp. 413-418. No leído; no se afirma que sea una respuesta, solo que el título es casi igual.
- *Tesoro de noticias*: no hay contradicción 1967/1971. Existen dos ediciones de Caracas: Ministerio de Educación, 1967 (la citan otras fichas de la Academia) y Concejo Municipal del Distrito Federal, 1971 (ficha de la Academia y Polar). Nota: la ficha actual de la Academia pone «desde su fundación, 1703», no «el año de 1703»; lo del título sigue como estaba.
- Wikipedia en español (leída hoy): el cuadro de datos y las categorías dan a José como educado y profesor en Salamanca; pero el párrafo con «profesor de Derecho Canónico» sigue con datos del padre (fiscal de la Audiencia en 1664, muerte en enero de 1672). Es un error de la Wikipedia (mezcla de padre e hijo), no un desacuerdo entre fuentes. La Academia sí dice literalmente «no una formación universitaria».
- Defecto de formato encontrado y corregido: en la lista de fuentes, dos ítems (Academia dbe.rah.es y Fundación Tavera) estaban pegados sin cerrar el <li>, en ES y EN.
- Pendiente: leer el artículo de Picón Febres y el de Sanabria; manuscrito del *Tesoro* en el Archivo Municipal; comparar Oviedo y Simón texto a texto.
- Lección: cuando un artículo dice «no sabemos su fecha», buscar la bibliografía de la ficha de la Academia; y cuando hay dos años distintos para «la misma edición», comprobar primero si son dos ediciones.

## Auditoría 65 — Crónica 18 (Oviedo y Baños: las ciudades que caminaron)

Hecho (2026-12-04), ES y EN, verificado en el feed:
- ERROR DE AUTOR en las fuentes: «Historia de la fundación de la ciudad de Trujillo» (Caracas, Lit. y Tip. Vargas, 1929) es de Mario Briceño-Iragorry, no de Briceño Perozo (lo confirman el PDF de la BNV y la bibliografía del propio libro de Briceño Perozo). Se separó en un ítem propio y se marcó «no confundir». Solo se vio en fragmentos; su advertencia dice que en enero de 1928 la ciudad conmemoró su fundación honrando a Francisco de la Bastida como poblador.
- Briceño Perozo, «Historia del Estado Trujillo» (Biblioteca de la ANH n.º 55, Caracas, 1984, Italgráfica): ahora consultado en el PDF de la Academia (pasajes de fundación y mudanzas). Confirma: preparativos en 1556; fundación 9-X-1557 con el nombre de Nueva Trujillo; repoblación de 1558 por Francisco Ruiz (nombre Miravel); 1569 asiento en tierras de Pampán; 1570 valle del Castán y quebrada de Los Cedros; cabildo instalado el 27-X-1570 y, en otro pasaje, «primer documento municipal que conocemos» = reunión de ese día. Es el mismo libro que el artículo del diario regional citaba como «Historia de Trujillo» (Italgráfica, 1984): ya no es «que no hemos visto».
- Ramos Guédez: la versión en journals.unam.mx es de Archipiélago, vol. 28, n.º 111 (2021), sección Afroamérica, en línea 15-IV-2021; su resumen habla de los 450 años de la rebelión (2003) y la sitúa entre dic. 1552 y comienzos de 1553. Reeditado en La africanía en Venezuela (Los Teques, CIHBV; registro BNV: 2019) y en Contribución a la historia de las culturas negras en la Venezuela colonial, t. II. Primera publicación: sin fechar.
- BlackPast (Samuel Momodu, 4-IV-2020): reinado 1552-1555; Miguel muerto en 1555 por fuerzas del capitán Diego de Losada; ataque a Nueva Segovia con muerte del sacerdote en 1555. Se añadió autor, fecha y la muerte de Miguel a la discrepancia de fechas y de vencedor.
- BANH vol. 68 n.º 270 (1985): corroborado de forma indirecta (ruta del PDF en biblat citada por Diario de los Andes).

Pendiente (no se cambió): el discurso de 1984/85 no se leyó (la frase «entre 1557 y 1569» sigue viniendo de la lectura anterior); el documento de «fundación y reedificación» solo conocido por cita; págs. 58-62 de Ramos Guédez; si «instalación del cabildo» y «primer documento municipal conocido» son lo mismo (el propio Briceño los dice en pasajes distintos); libro del conde de Canilleros sobre García de Paredes (1558); probanza de Ortega.

Lección: cuando una fuente se cita con dos obras en el mismo ítem, comprobar el autor de CADA obra; un título parecido (Briceño Perozo / Briceño-Iragorry) arrastra atribuciones falsas. Y al conseguir el libro que antes solo se conocía por citas, volver al texto y quitar el «no hemos visto».

## Auditoría 66 — Crónica 19 (Gumilla, «El Orinoco ilustrado»)

Fecha: 2026-12-04. Post 2506322595562496973. 38 sustituciones (ES+EN), verificadas en el feed (sl-pie 2, sl-v 2).

**Cambios aplicados**
- Muerte: 16 de julio de 1750, en los Llanos (San Ignacio de Betoyes según Polar/Del Rey Fajardo). Mismo día en la Real Academia de la Historia (Rodríguez de la Torre: «Cárcer, 3.V.1686 – Llanos del Orinoco, 16.VII.1750»). La página de la Cátedra HCH da el 6 de julio y nacimiento hacia 1687 (discrepancia anotada). Una tesis (CUNY) cita a Del Rey Fajardo diciendo que no hay nota necrológica: el día no está documentado con partida de defunción; no la hemos visto.
- Nacimiento 3 de mayo de 1686 e ingreso 13 de junio de 1704: confirmados también por la RAH y Polar.
- ACUÑA (hallazgo principal): leído el texto original (reimpresión de 1891 de la edición de 1641, Colección de libros que tratan de América raros o curiosos, t. II, archive.org, hacia pp. 153-154). Acuña recoge noticia de oídas de un brazo del Río Negro que saldría al mar del Norte y dice que ese río grande «en ninguna manera es el Orinoco» (se inclina por el río Felipe). NO describe el Casiquiare. La frase de Wikipedia en inglés («primera descripción en 1639») queda sin respaldo en el libro; la de la Britannica 1911 (G. E. C.) tampoco. Lección: ir al texto primario antes de repetir una atribución de enciclopedia.
- Gomes dos Santos, «Quem notificou…», Revista Portuguesa de História, t. XIV (Coimbra), 1974: revista y año vienen del listado de academia.edu; el PDF solo imprime «T. XIV».
- Trévoux: la rectificación de La Condamine (febrero de 1748, pp. 370-383) la confirman Castro Roldán y otros; las pp. 189-191 «de enero» son la cita de Gomes dos Santos, mes sin comprobar (Del Rey y Castro las listan en el trimestre enero-marzo de 1748). Trévoux octubre-diciembre de 1747 trae extractos amplios de la edición de 1745. No hemos visto Trévoux.
- Fuentes completadas: Donís Ríos BANH n.º 273, enero-marzo 1986, pp. 157-176 (Polar lo cita como n.º 271); Nina, Iberoromania n.º 84 (2016), pp. 243-257; estudio sin nombre = Castro Roldán, «El Orinoco ilustrado en la Europa dieciochesca», Fronteras de la Historia 16-1 (2011), pp. 42-73; Dias, Territórios & Fronteiras (Cuiabá) vol. 10 n.º 1, ene.-jul. 2017, desde p. 238 (el documento está en el Arquivo Público do Pará con título «Regimento das tropas de Resgates, 1738»; el artículo lo trata como de 1741); BANH vol. 65 n.º 258 (abril-junio 1982): Polar lista allí a Áureo Yépez Castillo, «Guayana en función del Tratado de Límites de 1750 y de la expedición de Iturriaga» — no comprobado que sea el artículo citado.
- Del Cairo y Rozo Pabón: ICANH y Redalyc dan pp. 153-181 (se mantiene); el registro de la Javeriana y Callsen dan 145-172. No se cambió el artículo.

**Pendientes / abiertos**
- Regreso a América: Polar dice 1743 (misiones de los Llanos, San Ignacio de Betoyes); Biografías y Vidas y una tesis de la UAB, 1743; el resumen de la Biblioteca Virtual de Polígrafos lo pone tras la edición de 1745; Centro Gumilla, 1744-1750. Castro Roldán: en agosto de 1743 acababa de llegar a Santafé. Queda sin resolver cómo la edición de 1745 es «aumentada por su mismo Autor» si ya estaba en América. No se afirmó nada en el artículo.
- Pistas no vistas: Ramos Pérez, «Las ideas geográficas del P. Gumilla…», Estudios Geográficos (Madrid) n.º 5 (1944), pp. 179-199; Román decidió el viaje el 14-I-1744 (Del Rey Fajardo, Dialnet 5576264); carta de Román a Gumilla, Cabruta, 11-VI-1741 (AGI Santo Domingo 634).
- Informe original de la comisión de límites, Trévoux original, Hernández González (identificar el estudio), Whitehead y Whitaker (detalle) siguen sin verse.

## Auditoría 67 — Crónica 20 (cierre de la serie, «Lo que callan las fuentes»)

Método: se cargó el texto de las 20 crónicas vivas y se cotejó cada cifra, fecha y atribución del cierre contra las crónicas 1 a 19 ya corregidas. Fuera de las crónicas, solo se verificó fuera Funes (1913-1921: Wikipedia es/en, Noche de los machetes, fuentes locales coinciden en 8 de mayo de 1913 y fusilamiento en enero de 1921) y la cifra de Atures (la Catholic Encyclopedia también da 320 en tiempo de Solano y 47 en 1800).

Corregido en la Crónica 20 (ES+EN, 24 cambios):
- La Esmeralda: el cierre decía «1759, 1760, 1767 o 1768»; la Crónica 12 da 1758, 1760, 1767 y 1768 (1759-1760 es el viaje de exploración, no una fecha de fundación). Ahora dice quién da cada una (1758: Wikipedia en inglés, que Estraño/Arellano leen como exploración).
- Arresto de 1767: se quitó «un pliego guardado más de un mes sin abrir». Según Rey Fajardo (Crónica 9), Centurión recibió el pliego el 30 de mayo, lo abrió el 14 de junio y llegó a Carichana el 2 de julio. Los «ocho misioneros» quedan atribuidos a Rey Fajardo.
- Gumilla: la parte VI decía que solo se leyó el prólogo y unas páginas; la Crónica 19 leyó los dos tomos de 1745 (atención especial al prólogo y a pp. 40-44, 368 del t. I y 85-86 del t. II). Se añadió la reseña de Trévoux de 1748, conocida de segunda mano por Gomes dos Santos, y se aclara que no sería una retractación escrita por él. La línea de tiempo de 1750 recoge la muerte el 16 de julio (Polar y RAH).
- Atures: 320 queda atribuido a la traducción inglesa de 1821 (Crónica 9); los atures no llegan «solo por un visitante» sino por misioneros y por Humboldt; el cementerio de Ataruipe es descripción de Humboldt; se quitó «lo único que quedó de ellos» (sobreafirmaba).
- Funes: ya no «el primer capítulo del Caura» sino «la Crónica 15»; actuó desde 1913.
- Expediciones de Centurión al Parime (1771-1775): atribuidas a Pouyllau (Crónica 13). La Esmeralda en 1800: «unos ochenta» habitantes.

Hallazgos que quedan abiertos en otras crónicas:
- Crónica 9: el resumen dice «pliego guardado sin abrir más de un mes», pero su propio cuerpo da recibo el 30 de mayo y apertura el 14 de junio. Corregir en la auditoría de la Crónica 9.
- Crónica 16: «el capítulo 1 nombraba [a Funes]» es ambiguo; Funes se nombra en la Crónica 15.
- Crónica 2: la ficha cita «Madrid, 1741; ed. ampliada 1745» sin decir cuál edición se leyó; la Crónica 19 dice que solo se leyó la de 1745.
- Pendiente de fuente primaria: Humboldt, relato personal, tomo V p. 12 (cifra de 320 en Atures), no visto en el original.

## Auditoría 68 — Crónica 9 («Ocho jesuitas y un pliego sellado»)
Fecha: 2026-12-04. Post 4421621182648982843. 17 correcciones ES+EN, verificadas en el feed (longitud final 67757).

Correcciones:
1. Entradilla: decía «pliego guardado sin abrir más de un mes». Contradecía la Parte I. Ahora: recibido el 30 de mayo; abierto el 14 de junio según la cronología de Rey Fajardo.
2. Decreto de expulsión: el texto impreso de 1767 (Colección del Real Decreto, Imprenta Real de la Gazeta; edición digital Cervantes Virtual) dice «En el Pardo a veinte y siete de Febrero». Rey Fajardo (Estudios Eclesiásticos 79, 2004, p. 101) da el 20. Burgoa (Anuario Brigantino 26, 2003) anota que el 20 la Junta elevó la propuesta al rey y que el decreto se firmó el 27: posible origen de la diferencia. Se actualizaron ficha, Parte I y «Mitos y hechos». Se quitó «otras tres fuentes dan el 27», que no podíamos sostener.
3. Casanare: el texto decía «reunió a los misioneros en Cravo el 6 de noviembre, ciento catorce días después». Del 21 de agosto al 6 de noviembre son 77 días, no 114. Rey Fajardo dice que gastó 114 días en cumplir la orden, y que informó el 6 de noviembre. Ahora se dan los dos datos y se avisa que no coinciden.
4. Centurión: «veinte pueblos más» no figura en la entrada de Polar. La entrada dice: pueblos de españoles +4, 44 pueblos de indios fundados, 9.000 indígenas reducidos, según su relación de abril de 1776.
5. Fuentes: se añadieron el decreto impreso y Burgoa. Mansutti: título tomado del índice de IRD; el índice dice siglos XVI y XVII, pero la crónica cita de ese capítulo fases de 1738 a 1788. Capítulo no abierto; páginas 69-100 sin verificar. Se dejó el aviso en la fuente.

Lecciones:
- Una cifra «X días después» hay que comprobarla con la resta de las fechas que la rodean.
- Cuando un diccionario da cifras, copiarlas tal cual; «veinte» no estaba en la fuente.
- Si dos fechas chocan, buscar el texto primario impreso (aquí, el decreto de 1767 en biblioteca digital) antes de escribir «no hay explicación».

Pendientes (Cr9): Humboldt (47 indios, un matrimonio en 32 meses, interregno de 18 años, franciscanos desde 1785) sigue atribuido y sin ver el original; Concordia de 1734/1736, los 22 expulsados y el 4/8 de agosto en La Guaira vienen de Rey Fajardo, sin archivo propio; Dominus ac Redemptor 21 de julio de 1773 no se recontrastó; Pombal 1755/1758 queda como tesis de Rey Fajardo; Cabruta 1774/1781 solo de Polar.

## Auditoría 69 — Crónica 10 (Los huesos de Ataruipe)

Fuente base: Humboldt, Personal Narrative, vol. II, trad. Ross (Gutenberg 7014); el original francés no se pudo ver.

Confirmado con Humboldt (Ross): fundación de Atures por Francisco González en 1748; 47 indios en 1800 y un solo matrimonio en 32 meses; lámpara de plata; 20-30 mil cabezas de ganado, Paso del Ganado, interregno de 18 años, desaparición del ganado desde 1795; cerca de 600 esqueletos; varios cráneos, un niño y dos adultos; cráneo en la obra de Blumenbach; naufragio con fray Juan González; tesoro: Audiencia de Caracas, gobernador en Angostura, 150 leguas, San Borja; tumbas de ≈ un siglo; comparación con los guanches.

Correcciones:
1. Gili 1767. Humboldt cita a Gili en una nota: en su tiempo no quedaban más de unos veinte atures en el raudal (tomo I, p. 334), y después los militares de la expedición de límites decían haber hallado otra tribu al este de La Esmeralda. NO dice que en 1767 existieran «las últimas familias». Corregido en Parte VI, Mitos y Línea de tiempo (ES+EN).
2. Cifra de Solano (320). Las traducciones inglesas (Ross; Williams 1821; Enciclopedia Católica) dan 320; otras versiones en español dan 520 o 620. Se añadió el aviso en la nota de método. Falta el original francés.
3. Retrato de Stieler: «a los 74 años» pasa a «73 o 74» (Humboldt nació el 14 de septiembre de 1769; el cuadro se fecha solo por el año).
4. Tenerife: «diez meses antes» pasa a «casi un año antes» (junio de 1799 a fines de mayo de 1800).
5. Gili/Gilij: se aclara que es Filippo Salvatore Gilij, el de la Crónica 5.

Lecciones:
- Una nota al pie citada no equivale a la frase que uno resume: copiar lo que dice la nota, no lo que sugiere.
- Cuando dos traducciones dan cifras distintas, atribuir cada cifra a su edición y decir que falta el original.
- Un retrato fechado solo por año no permite dar la edad exacta.

Pendiente en Cr10: «un blanco que vivía entre el Meta y el Apure» (no localizado en el pasaje leído); «casi seguro Zea» (inferencia ya marcada); el mapa de Petermann (15-16 de abril, 31 de mayo); Riris 2017 («más de medio siglo», solo resumen); fecha de «hacia 1756».

## Auditoría 70 — Crónica 3 (Caulín)

**Confirmado con fuentes:** muerte 19-nov-1802 y 83 años; llegada a Nueva Barcelona 1-sep-1742; elección de 1739; salida en dic-1741; cronista 1750; definidor 1753; hospicio hasta 1755; Surville/Muela/Ramos/Vázquez 1778; «dos veces provincial»; detalles de la fuga de 1757; cita de Gumilla y «desagraviar»; Román en 5 días; correo de 10 días frente a 50-60; laguna a 2°30′ con sus tres nombres; dieciséis pueblos; acusación de Rojas y respuesta de Parra León.

**Correcciones (ES+EN):**
1. Dek: «llegó al Orinoco a los veintitrés años» → llegó a **Venezuela** (a Nueva Barcelona en 1742; el Orinoco vino en 1754).
2. Nacimiento: 16 o 17 de abril de 1719. Parra León cita la partida (nace 16, bautizo 20); la Real Academia de la Historia da el 17. Se atribuye cada dato a su fuente (infobox, Parte I, línea de tiempo).
3. Muitácu: ya no se confunde con Guazaipáro. Muitácu es la casa fuerte «cerca de allí», abierta en 1752; Caulín la presenta como la primera fundación del Orinoco (no «primera franciscana»).
4. «8 de mayo de 1656»: el día no está verificado → «mayo de 1656», «según cuenta él mismo en su obra» (se quitó «libro tercero»).
5. Manuscrito: se quitó «se conserva en el Archivo de Indias» y la afirmación de «tres dibujos suyos». Ahora: no comprobamos dónde está el original; la Real Biblioteca guarda una copia de 1766 (II/1072); según Parra León, las tres láminas se prepararon durante la impresión.

**Lecciones:** un dato de lugar (Archivo de Indias) no se afirma sin ver el catálogo; un día exacto copiado de memoria hay que verificarlo o quitarlo; «llegar a un lugar» y «llegar al río» son hechos distintos en una biografía de misionero.

**Pendiente Cr3:** Civrieux / Ruiz Blanco cap. 4 (no visto en el original); «otro crítico» sin nombre; 4.500 pesos; día 8 de mayo de 1656 y libro exacto; paradero del manuscrito original.

## Auditoría 71 — Crónica 5 (Gilij)

**Confirmado con fuentes (Treccani DBI vol. 54, RAH, Tovar/Pérez en BRAE, Hoff 1955, Del Rey Fajardo):** nace en Legogne en 1721 (Treccani 26-jul, RAH 27-jul; el post solo da el año); entra en la Compañía en 1740; sale de Cádiz en 1743 con Gumilla (amistad estrechísima); teología en Bogotá y tres años de retórica; ordenado en 1748; llega a La Encaramada el 1-mar-1749; 18 años de misión; superior 1761-1765; La Guaira 4-ago-1767 a marzo de 1768 (Tovar); rector en Montesanto y Orvieto; Azara le abre fuentes en Roma; nueve lenguas matrices con sus nombres; treinta y nueve lenguas (Hoff); veinte variedades caribes y siete maipures más el moxo; libro de las lenguas en el tomo III, pp. 135-213; Jones 1786.

**Correcciones (ES+EN):**
1. Muerte: la RAH y Hervás dan el 10-mar-1789, pero Treccani dice que día y mes no están atestiguados (otra web dice el 19). Ahora el infobox atribuye la fecha a la RAH, la línea de tiempo a Hervás y la Parte VI añade la reserva de Treccani.
2. Traducción: Tovar tradujo los tomos I a III (Caracas, 1965). El tomo IV lo tradujeron Romero y Bruscantini en Bogotá, 1955. Antes se decía solo «Tovar, 1965» como si fuera toda la obra.
3. La Guaira: la línea de tiempo decía «agosto de 1767: expulsión». Lo documentado es que llega a La Guaira el 4 de agosto y pasa siete meses; se escribe «1767» y se separa cada hecho.

**Lecciones:** cuando una fuente (Treccani) y otra (RAH) discrepan en un día exacto, se atribuye cada una y no se elige en silencio; una traducción «de la obra» hay que precisar de qué tomos; una fecha de llegada a un lugar no es la fecha de un decreto.

**Pendiente Cr5:** el año del hallazgo arawak (1782 el año del tomo, 1783 según Oxford y Wikipedia); página 208 y páginas 210-211 sin cotejar en el ejemplar; los cinco manuscritos según Hervás; Mooney 1912 (hacia 1840); fecha de salida de Cádiz (Zarco habla de abril de 1741 hacia Sevilla); Key (cita de 1997 vista vía Pérez, no en el original).

## Auditoría 72 — Crónica 16 (Centurión)
- Hallazgo: el texto decía «el capítulo 1» y «el capítulo anterior» para referirse a la Crónica 15. Ese «capítulo 1» es de la subserie Caura (Cr15 = «Caura, capítulo 1»; Cr16 = «Caura, capítulo 2»). Un lector puede confundirlo con la Crónica 1 (Gumilla, 1741).
- Corrección (ES+EN, 8 cambios): ahora dice «la Crónica 15 (Caura, capítulo 1)» / «Chronicle 15 (Caura, chapter 1)» en las cuatro referencias. Comprobado en el feed: cada texto nuevo 1 vez, cada texto viejo 0, sl-pie 2, sl-v 2.
- Lección: las referencias cruzadas se escriben con el número de la serie (Crónica N), nunca con el número de la subserie. Si hace falta, se añade la subserie entre paréntesis.

## Auditoría 73 — Crónica 19 (Gumilla)
- Revisión: la crónica no afirma ningún «regreso a América en 1743»; esa duda de la lista no se aplica a este texto. Sí se revisó la fecha de la comprobación del Casiquiare.
- Hallazgo: el texto, la ficha y la línea de tiempo daban «1756» como año en que la comisión de límites verificó el Casiquiare. Esa fecha venía de Britannica 1911 (vía Wikipedia en inglés). Humboldt (edición digital de la Biblioteca Nacional de Venezuela) dice que en 1756 Solano llegó a la boca del Guaviare y se estableció en la confluencia con el Atabapo, y que fue la expedición la que dio a conocer el enlace en detalle. Un artículo divulgativo de la Sociedad Geográfica Española da 1759 para la comprobación documentada.
- Corrección (ES+EN, 8 cambios): 1756 queda como llegada de Solano a la zona, no como fecha firme de la comprobación. Ficha: «comisión de límites, desde 1756». Línea de tiempo reescrita. Añadidas dos fuentes (Humboldt, SGE). Comprobado en el feed: cada texto nuevo 1 vez, sl-pie 2, sl-v 2.
- Dato por vigilar (no está en el texto): desde dónde salió Román. Humboldt dice Carichana; un texto de la Univ. Nacional de Colombia dice Cabruta. Salida: 4 de febrero de 1744 (Humboldt, Haro Cuesta); otro estudio da 14 de enero como decisión. Regreso: 15 de octubre de 1744.
- Lección: una fecha de «verificación» heredada de una enciclopedia antigua se contrasta con el testigo principal (Humboldt) y con estudios recientes; si difieren, se distingue «llegada» de «comprobación».

## Auditoría 74 — Crónica 2 (Atures)
- Latitud: Humboldt da DOS valores para Atures en el mismo Viaje (traducción de Williams, vol. V): 5° 37′ 34″ en el pasaje sobre el error de Gumilla (dice que Gumilla se equivocó «en más de 5° 10′», creyendo estar en 1° 4′), y 5° 38′ 4″ en la nota sobre la posición de la misión (alturas meridianas de Canopo y la Cruz del Sur). Gumilla situaba la misión en 1° 30′ y Gilij en 3° 50′. El texto solo traía el primer valor; ahora anota ambos y explica cuál usa (diferencia de unos 30″).
- Caulín p. 72: la nota de Humboldt dice que la expedición de Solano subió nueve champanes «en 1743». Ya estaba tratado en el texto (8 champanes según Perera; 1756 según los documentos). Nada que corregir.
- Galán: Perera (Procesos 41) lo llama cosmógrafo y da «noviembre de 1755» (sin día); el 28 de noviembre es de Haro. Un estudio de la Universidad Nacional de Colombia lo llama «geógrafo Juan Galán». Añadidos ambos datos y la fuente (solo fragmento visto).
- Comprobado en el feed: cada texto nuevo 1 vez, sl-pie 2, sl-v 2. Editadas ES+EN (6 cambios).
- Lección: una cifra de Humboldt puede aparecer dos veces con valores distintos en la misma obra; se citan ambas con su origen antes de elegir una. Los títulos de los expedicionarios varían de una fuente a otra: se atribuye cada uno.

## Auditoría 75 — Crónica 10 (Ataruipe)
- Hallazgo: la cifra de indios de Atures «en tiempo de Solano» difiere entre traducciones de Humboldt. Inglesas (Williams 1821; Ross) dicen 320; la traducción española de la Biblioteca Venezolana de Cultura (1942, tomo IV, Alvarado y Röhl; texto OCR de archive.org) dice 520. No vimos el original francés.
- Esto explica el «520» que una fuente de segunda mano dio en la Crónica 9: coincide con la traducción española, no con las inglesas.
- Corrección en el blog (ES+EN): ficha, «En un minuto», nota de método y fuentes ahora muestran ambas cifras con su fuente; se mantiene 320 marcado como cifra de las traducciones inglesas.
- Lección: ante una cifra de Humboldt, citar siempre la traducción usada; las traducciones difieren entre sí. No elegir una en silencio.
- Pendiente: revisar la Crónica 9 por coherencia con 320/520; fechas de Petermann (15-16 abril, 31 mayo) y «hacia 1756» siguen como están, atribuidas a Humboldt/Petermann.

## Auditoría 76 — Crónica 9 (coherencia 320/520)
- La Cr9 decía «una fuente secundaria nos había dado 520, y la corregimos». Tras la Auditoría 75 eso era inexacto: 520 es la cifra de la traducción española de 1942 (BVC, tomo IV); 320 es la de las inglesas.
- Corregido ES+EN: se dan las dos cifras con su traducción, se aclara que no vimos el francés, y «Ese 520 es de antes de la expulsión» pasa a «Esa cifra, sea 320 o 520».
- Añadidas a Fuentes: Humboldt trad. Alvarado y Röhl (BVC 1942) y trad. Williams (1821, vol. V), solo para la cifra de Atures.
- Lección: una corrección que decimos haber hecho hay que revisarla cuando aparece un dato nuevo; «corregimos» puede dejar de ser verdad.
- Siguen abiertos en Cr9 (sin tocar): Concordia 1734/1736, 22 expulsados, desembarco en La Guaira (4 u 8 ago), Dominus ac Redemptor (21 jul 1773), Pombal 1755/1758, Cabruta 1774/1781, y la «p. 12» del tomo V inglés sin verificar.

## Auditoría 77 — Crónica 9 (Concordia, expulsados, Centurión, Cabruta)
- Concordia de Guayana: firmada en Santo Tomé el 20-03-1734 ante el gobernador Carlos Sucre; Real Cédula de aprobación 16-09-1736. Un artículo de 2022 la sitúa en Caracas el 28-11-1736 y Haro menciona una de 1732: se anota la discrepancia y se sigue a Rey Fajardo y Haro (citan el AGI).
- Barco de 1768: Rey Fajardo recoge que el padre Velasco habla de la fragata «La Caraqueña» y los documentos oficiales del navío «San Pedro y San Pablo».
- Los 22 expulsados según Rey Fajardo = 9 de Casanare + 5 del Meta + 8 del Orinoco (los ocho de la crónica). La «nota de cautela» pasa a explicación atribuida.
- Cifra de 8.621 (Haro, 1771) = informe de Centurión del 20-04-1771, misma obra de González del Campo (p. 136); sigue pareciendo dígito invertido frente a 8.261.
- Fechas de Centurión: diccionario Polar (posesión 25-11-1766; teniente 1-1-1767) frente a Haro (25-12-1766; comunicación de Iturriaga 2-1-1767). Se dan las del diccionario y se anota Haro, en texto y en cronología.
- Cabruta: fragmento de «Misión de los capuchinos en los llanos de Caracas» (Fuentes para la historia colonial de Venezuela) habla de una casa capuchina con misioneros enfermos 1767-1771; solo vimos el fragmento (añadido a fuentes).
- Sin confirmar: que «Guayana y el gobernador Centurión: 1766-1776» (ANH, 1984) sea la misma obra que la tesis de 1984.
- Lección: cuando dos fuentes serias dan fechas distintas, no elegir en silencio: atribuir cada una y decirlo en la cronología también, no solo en el cuerpo.

## Auditoría 78 — Román 1744: punto de partida y duración (Cr1 y Cr19)
- El título de la relación de Román, tal como lo cita Rey Fajardo (2014, nota 86): «viaje de Carichana al Río Negro: desde el 4 de febrero hasta el 15 de octubre de 1744». Por eso Cr1 y Cr19 decían «de Carichana».
- Un texto de la Universidad Nacional de Colombia (2012) dice que salió de Cabruta el 4 de febrero. Humboldt sitúa su misión de Pararuma cerca de Carichana. No se resuelve: se anotan las dos versiones en ambas crónicas.
- Duración: del 4-feb al 15-oct son ocho meses y once días; Humboldt y otras fuentes dicen siete meses; el texto de la UNAL dice ocho meses en dominios portugueses; una traducción de un documento portugués (Wright 1991) habla de tres meses en el arrayal del Río Negro. Cifras de estancia distintas no son contradicción del viaje total: medir siempre «qué mide cada fuente».
- Alerta de atribución: un artículo divulgativo (El Ucabista, 2024) atribuye el hallazgo del Casiquiare a Bernardo Rotella en 1744; Rey Fajardo 2014 lo atribuye a Román. Rotella hizo el mapa de 1747. No usar esa atribución.
- Lección: el título de un documento fija sus propias fechas y su lugar de origen; una paráfrasis posterior puede cambiar uno y otro.

## Auditoría 79 — Crónica 8 (Löfling: nacimiento, llegada a Cumaná, viaje a Guayana)
- Llegada a Cumaná: 11-abr-1754 la dan Puig-Samper (CSIC), el Diccionario Polar y un artículo de la Universidad Yacambú (2023, que añade un paso previo por Araya). El Svenskt biografiskt lexikon solo dice «principios de abril». No apareció ninguna fuente con 9 o 10: bandera cerrada.
- Nacimiento: 31-ene-1729 (Puig-Samper, RAH, Polar, BnF, Yacambú); 20-ene-1729 (Dunér y Svenskt biografiskt lexikon). Dos grupos, mismo año; se anotan los dos en fuentes.
- Viaje a Guayana: el RJB dice llegada a Santo Tomé el 29-abr-1755; el diccionario Polar dice salida por tierra el 23-abr y llegada «en mayo». No coinciden: anotado en el texto, sin resolver.
- Muerte: 22-feb-1756, San Antonio del Caroní (RAH, Polar, BnF, SBL, Yacambú). Sin discrepancia.
- Lección: cuando una bandera dice «9/10/11» y solo aparece una fecha, no se inventa el resto: se cierra la bandera diciendo qué fuentes se consultaron y que no hay otra.

## Auditoría 80 — Crónica 2 (el 1743 de Humboldt/Caulín)
- Hallazgo: la nota de Humboldt sobre Caulín dice «en 1743» el éxito de la expedición de Solano en la traducción inglesa de Williams (1821) Y en la española de Lisandro Alvarado (1942, tomo IV, libro VII, cap. XX, nota 34). Como dos traducciones independientes coinciden, no es un desliz de traductor: viene del texto francés que ambas siguieron (Humboldt o imprenta). No vimos el original francés.
- Humboldt escribe 1756 en otros pasajes; los documentos de la expedición fechan el paso el 28-03-1756. Seguimos 1756.
- Corregido en ES+EN: texto, mitos y verdades, y línea de fuentes (edición digital 1942, solo para el 1743 y las nueve embarcaciones).
- Pendiente: ver el texto propio de Caulín (PDF Cenal, Colección Bicentenario Carabobo 134) y la edición francesa.
- Lección: antes de culpar a «la traducción», comparar dos traducciones; si coinciden, el origen está en el original.

## Auditoría 81 — Crónica 5 (Gilij y el año del hallazgo arawak)
- Fuentes en conflicto: la Oxford Research Encyclopedia of Linguistics («Morphology in Arawak Languages») dice «as early as 1783». Hoff (1955) y la tesis de Facundes (2001, citando a Noble 1965 y Payne 1991) dicen 1782. Schmidt (1926, citado en «Los jesuitas y el lenguaje») cita el tomo III del Saggio, Roma 1782, p. 239, donde Gilij nombra «maipure» a la familia.
- El tomo III es de 1782 (Treccani). No encontramos de dónde sale el 1783.
- La comparación «tres años antes de Jones» solo vale con 1783; con 1782 son cuatro (Jones, 1786). Anotado en el texto.
- Corregido ES+EN: texto, y fuente Schmidt/Pérez añadida. Wikipedia (que da 1782 y 1783 a la vez) no se usó como autoridad.
- Pendiente: ver el tomo III original (p. 239) para confirmar el pasaje; Aikhenvald 1999 como origen probable del 1783.
- Lección: si una cifra aparece como «hacia X» en una enciclopedia y como «X-1» en otra, buscar quién la cita primero antes de elegir.

## Auditoría 82 — Crónica 3 (Caulín: 1656, 4.500 pesos, «otro crítico»)
- Verificado en el texto propio de Caulín (edición Parra León, Colección Bicentenario Carabobo, BNV): libro III, cap. II, los ocho primeros misioneros embarcaron en Sevilla a principios de marzo de 1656 y llegaron a Cumaná el 8 de mayo de 1656 (día de la Aparición de San Miguel), gobernando Pedro de Brizuela. Dussel (Historia general de la Iglesia en América Latina, t. VII) da la misma fecha.
- Libro III, cap. XXXI (epílogo): «los diez y seis más antiguos» contribuyen con «cuatro mil y quinientos pesos, poco más o menos» al año a la Real Hacienda, y más de doscientos al Protector. Es cifra de su época (c. 1755-59).
- «Otro crítico» identificado: el P. Laín de Roxas, antiguo súbdito de Caulín en la provincia de Granada, citado por Fr. Atanasio López y recogido por Parra León: dudó de su cultura (pasó al Orinoco «de corista») y sugirió que la obra era del P. Borrego. Parra León responde: Borrego murió en 1758, y Laín puede ser «parte sospechosa». No vimos el texto de Laín.
- Confirmado: Caulín cita a Ruiz Blanco una sola vez (libro II, cap. XV, p. 204, según Sarion); Civrieux lo llama paráfrasis del cap. IV de la Conversión de Píritu.
- Pendiente: dónde está el manuscrito original de 1759; el artículo de Atanasio López.
- Lección: «según cuenta él mismo» solo vale si lo hemos visto en su texto. Esta vez sí: libro III, cap. II.

## Auditoría 83 — Crónica 10 (Atures: 1756, 1748, el «blanco» y Petermann)
- «Hacia 1756» (expedición de Solano): confirmado. Humboldt lo da en un apéndice (Williams, vol. VI: Solano pasó solo los raudales; comisarios de vuelta de Santa Fe en 1756). Fundación Polar (Diccionario de Historia de Venezuela): salió de Guayana en febrero y cruzó Atures en marzo de 1756 (28.3.1756 en la entrada «Solano y Bote»). Ahora el texto dice 1756, no «hacia».
- 1748 y Francisco González: ya no es «solo de Humboldt». Lo repiten la Catholic Encyclopedia (Mooney, 1913) y Gómez (1978) citado por la U. Nacional de Colombia, que añade fundaciones de 1682 (Ignacio Fiol) y 1734 (Olmo). Pueden depender de Humboldt; no vimos documentos jesuitas. Wikipedia da 1684 para Fiol: no la usamos.
- «Un blanco entre el Meta y el Apure» y «ciento cincuenta leguas»: correctos (Humboldt, trad. Williams, cap. XXI; trad. Ross, cap. XXI). El hablante es «el misionero» que sigue a la mención del padre Zea; dejamos «casi seguro Zea».
- Petermann: «Specialkarte von A. v. Humboldt's Reisen in Venezuela und am Orinoko-Strom», Petermanns Geographische Mitteilungen, 1869 (catálogo DIA, UPenn). Año correcto. Las fechas 15-16 abril y 31 mayo las leímos nosotros en el mapa.
- Pendiente: censo de 1757 (278 indios, según Wikipedia; sin fuente primaria vista), original francés, Gilij I p. 334.
- Lección: una frase «no pudimos cotejarlo» se revisa de nuevo cuando aparecen fuentes; y «hacia» se quita cuando hay fecha.

## Auditoría 84 — Crónica 19 (fechas de Solano y el Casiquiare)
- Error corregido: el texto decía que Solano «llegó a Atures en febrero de 1756» (atribuido a «un estudio académico») y que Humboldt lo lleva «ese año de 1756» al Guaviare. El estudio (Procesos 41, 2015, Dialnet 5764614) dice que salió de Ciudad Guayana en febrero de 1756 y venció el raudal de Atures el 28 de marzo, según el diario del propio Solano. La Fundación Polar dice que alcanzó los raudales en febrero y cruzó Atures un mes después. Humboldt (Williams, apéndice) dice que Solano pasó Atures y Maipures y no pasó de la boca del Guaviare, donde fundó San Fernando de Atabapo, sin fecha.
- San Fernando de Atabapo: 1758 (U. Nacional de Colombia); ya existía el 1 de enero de 1759 (carta de Solano a Wall, en el mismo estudio). No es de 1756.
- Casiquiare: el mismo estudio documenta como primera expedición al Casiquiare y Río Negro la del alférez Simón Santos López de la Puente, salida el 2 de agosto de 1759. Cuadra con la fecha de 1759 de la Sociedad Geográfica Española. La comisión «verificó» el canal en 1756 (Britannica 1911) sigue sin respaldo documental visto.
- Pendiente: no vimos el diario de Solano ni el informe de la comisión; Trévoux 1748 original; Hernández González, Whitehead y Whitaker solo por extractos; Yépez Castillo.
- Técnica: el REPL del navegador puede reiniciarse y perder `t2`, `edit` y los H. Reconstruir con: pestaña eedh.us (feed), pestaña editor Blogger con `.CodeMirror.CodeMirror` (getValue/setValue) y botón Update. Un `const P19` viejo oculta `globalThis.P19`: usar nombres nuevos.

## Auditoría 85 — Crónica 18 (Oviedo y Baños: las ciudades que caminaron), 2026-12-04
- Quién mató al negro Miguel: había una frase inexacta («así lo cuenta Oviedo» para Losada). Oviedo y Aguado dan a Losada el MANDO, pero ninguno dice que él diera el golpe. Aguado (Historia de Venezuela, t. I, ed. Bécker 1918, cap. XVI): «uno de los españoles» le dio una estocada, sin nombre. Castellanos (Elegías, parte II, elegía III, canto IV; leído en la nota (A) de Bécker, Gutenberg 39947): Diego de Escorcha, con ballesta, jara de la frente a la nuca. Polar (entrada García de Paredes): Paredes lo «hiere mortalmente» (sin documento a la vista). Wikipedia: Paredes, citando a Ortega (probanza no vista).
- Escorcha: Tardieu (Resistencia de los negros en la Venezuela colonial, Iberoamericana-Vervuert 2013, Tiempo Emulado 31) lee una probanza donde Escorcha dice haberse hallado «en matar al negro rrey» y NO se presenta como quien lo mató. El hno. Nectario María sí lo da por muerto a manos de Escorcha. Probanza de Ortega: sigue sin verse.
- Error de dedo que se propaga: Venezuela Tuya trae «1533» para la rebelión (y un libro de Dialnet lo copia). Ramos Guédez: dic. 1552-1553. Ya anotado en el texto.
- Trujillo: Polar (entrada Trujillo) fecha la fundación entre marzo y abril de 1558 y el cabildo del 27 oct 1570 (coincide con Briceño Perozo). Briceño Perozo (Historia del Estado Trujillo): ocho meses de empresa, de ahí «octubre», día «asignándose como día el 9» → mes y día son un cálculo, no un acta. Reseña de Gabaldón Márquez, Boletín ANH vol. 68 n.º 271 (1985): el libro apareció a fines de 1984.
- «Fundación y reedificación» (27 oct 1570): lo cita un artículo de Diario de los Andes tomándolo de «Vargas, citado por Medina Machado (2019)» → tercera mano; documento no visto.
- Pendiente (no resuelto): probanza de Ortega; AGN informaciones de Fernández Escorcha / Angulo de Villegas; libro de Canilleros; discurso 1984 (solo vemos la ficha del Boletín n.º 270); fecha 1570 vs 1572 (Alfaro-Pareja).
- Técnica: 18 pares ES+EN, todos con ancla única (conteo previo), edit2 sin abortar, feed verificado (sl-pie 2, sl-v 2).

## Auditoría 86 — Crónica 17 (Oviedo y Baños)
- Picón Febres: año de muerte 1918 (Biografías y Vidas, Treccani); día y lugar (6 jun., Curazao) solo vía Wikipedia, que cita a Cejador 1919 y López Bohórquez 2011, no vistos. El número 1 del Boletín del Archivo del Estado Mérida (dic. 1935) salió más de 17 años después de su muerte: la fecha de escritura del artículo sigue desconocida.
- Bibliografía RAH (Picón 1935; Sanabria, Crónica de Caracas X, 55-57, 1963, pp. 413-418) confirmada tal cual en la ficha de la RAH; ninguno de los dos artículos leído.
- Edición Ayacucho: la nota 6 dice que cierta narración corresponde «casi textualmente» a Simón (ed. ANH 1963) y que los cronistas se copiaban con libertad; añadido en la defensa. Varner (4 libros apoyados en cronistas, 3 originales) ya estaba.
- Pendiente: Picón 1906 («autenticidad de sus noticias», segunda parte quemada; solo extracto), artículo de 1935, artículo de Sanabria, manuscrito del Tesoro, el 1710 de Lemmo.

## Auditoría 87 — Crónica 13 (lago Parime)
- Horstman (Horstmann en otras fuentes): las fechas no coinciden. Wikipedia ES (cita a Harris y Villiers 2017, no visto): contratado 1738, viaje 1739. Carta n.º 54 de Storm van 's Gravesande (vía artículo de la UFR de Roraima, solo extracto): salió el 3 nov. 1739. HAHR 70:2 «How Brazil Acquired Roraima» (extracto): salida a fines de 1739, lago Amucu en mayo de 1740. Humboldt: 1739. Dialnet: 1740. El título del diario dice 1739 (memoria brasileña de límites).
- Cr13 decía «1738 y 1739» en resumen, cronología y cuerpo; ahora «desde fines de 1739» y «1739 y 1740», con cada fecha atribuida. Añadidas dos fuentes y nota de método.
- Lección: una fecha que solo viene de Wikipedia no se repite como hecho; se cruza con carta o artículo y se atribuye.
- Pendiente Cr13: Watkins et al. (no aparece en el texto), Harris y Villiers 2017, original de Amodio 1995, resto de la Description de Schomburgk.

## Auditoría 88 — Crónica 8 (Löfling y la expedición de límites)
- Haller (jesuita, astrónomo): Perera/Procesos 41 y Medina/UdeA dicen «junio de 1755», fiebres. Una monografía digitalizada por el RJB-CSIC (autor y título sin confirmar en el extracto) da el 24 de junio por carta de Iturriaga del 28 de junio, en el capítulo sobre la estancia en Trinidad: muerte probable en Trinidad o cerca; ninguna fuente dice el lugar con esas palabras. Añadido con esa cautela.
- Perera (Dialnet 5764614) confirma: Iturriaga y Solano llegaron a Santo Tomé el 22 (julio) tras la muerte de Haller; Urrutia y Guillén murieron en el Caroní el 13 de enero de 1755 según UdeA (Perera dice enero-febrero).
- Pendiente Cr8: Puig-Samper vs. Wikipedia sobre quién pidió al botánico (documento original), inventario original de manuscritos.
- Lección: un «murió en junio» se afina buscando la carta del comisario, pero el lugar no se infiere del capítulo donde aparece.

## Auditoría 89 — Crónica 6 (capuchinos catalanes, Caruachi 1817)
- Cifras de Caruachi confirmadas por dos fuentes capuchinas independientes de Cr6: Pena González 2020 (Duarte Level) y diccionario Polar «Capuchinos»: 41 misioneros, 7 huidos (2 murieron), 34 presos, 14 muertos presos, 20 asesinados el 7 de mayo de 1817; Bolívar: «locos y desalmados» (Polar).
- Carta de Serafín de Arenys (Arens en Cr6): isla de Martinica, 26 nov. 1817, recibida el 5 mayo 1818 (Sol de los Andes cita el archivo de Sarrià); Carrocera, Misión de los Capuchinos en Guayana, ANH 1979, tomo III, p. 325 (nota 50 del Anuario de Historia Regional y de las Fronteras 29:1). Citado, no leído.
- Tercera versión: Libro de defunciones de la provincia capuchina de Cataluña (vía Valentí Serra, en Pena González): «24 religiosos», Bolívar hace matar con flechas a cuatro y luego a sablazos y flechas. Un solo texto, sin ver; no cuadra con 20. Añadida con esa cautela.
- Fecha: 7 de mayo en casi todas; El Nacional (2026) dice 6 de mayo; España en la historia escribe «17 de mayo» (errata evidente). Se anota solo la variante del 6, atribuida.
- No se pudo comprobar la estadística de 1816 (21.246): sigue «citada por Carrocera».
- Pendiente Cr6: Duarte Level original, autor de la obra capuchina, cartas originales, mapa de 1779.

## Auditoría 90 — Crónica 12 (La Esmeralda)
- Fundación: sigue sin acta única vista. Nuevas pistas: Montalbán/UCAB — primer viaje de Diez de la Fuente 3 dic. 1759 a principios de feb. 1760, informe del 26 abr. 1760, segundo viaje 17 mar.–18 abr. 1760; relato de la expedición franco-venezolana 1951 (Sogeocol) — pueblo trazado el 9 nov. 1760 y orden de volver a España el 14; Haro (UCV 2017, doc. n.º 7, solo título del índice): oficio del comandante general, Guayana, 24 sept. 1774, da cuenta de haberse verificado la fundación de la villa y hato «conforme a la orden de 5 de octubre de 1768». Lectura posible (marcada como no afirmada): 1768 proyecto aprobado, 1774 noticia de que se hizo.
- Otras fechas vistas: 17 mar. 1767 (Wikipedia ES, municipio Alto Orinoco, sin fuente a la vista; 60 españoles y 3000 indígenas); «1760» en SGE (divulgación); 1758 solo Bobadilla explorando (Arellano 1982 vía Estraño).
- Humboldt 1800: 80 habitantes (Estraño citando a Humboldt 1985) frente a «12 a 15 familias» (Montalbán); posiblemente compatibles; texto original no visto. Estraño ve error aparente en que Humboldt atribuya la fundación a Solano.
- Lección: el título de un documento en un índice basta para plantear una hipótesis, no para afirmar un hecho; se marca como lectura posible.
- Pendiente Cr12: oficio de 1768 y de 1774 en el AGN, Arellano 1982, Ramos 2016.

## Auditoría 91 — Crónica 1 (Gumilla; El Orinoco ilustrado)
- Cuándo supo Gumilla del error del Casiquiare: Gilij, que lo visitó en San Ignacio de Betoyes, cuenta que en enero de 1749 Gumilla le leyó una adición en la que retractaba su error y describía el hallazgo de Román (Del Rey Fajardo, «Misiones jesuíticas de la Orinoquia: entre la Ilustración y la Modernidad», Estudios Eclesiásticos 79, 2004, pp. 97-128). Es un tope: a más tardar enero de 1749. Polar (Del Rey Fajardo) dice que esas adiciones de 1749 no se conservan.
- Lugar de muerte: Polar = San Ignacio de Betoyes; RAH = Llanos del Orinoco; la visita de Gilij apoya que vivía en Betoyes, pero no hay documento que fije el lugar exacto. Día 16 de julio de 1750 (RAH, Polar). Wikipedia francesa dice 15 de julio: no es autoridad, no se usa.
- Román: salida de Carichana el 4 feb y regreso a Pararuma el 15 oct 1744 (Polar; Humboldt dice «siete meses»; UNAL dice que salió de Cabruta). Polar añade carta de Román a Felipe V en 1742 sobre el brazo que comunica con el río Negro; relación y mapa de 1744 sin paradero conocido. Un artículo (INTI 2025) pone la salida en 1743: fuente secundaria, atípica, no se usa.
- Lección: antes de dejar un «pendiente» en la prosa, buscar testimonio contemporáneo indirecto (Gilij) que fije un tope; un tope no zanja la fecha pero acota la duda.
- Pendiente: UAB (Cartagena 1744) vs. Gilij; relación original de Román; carta de 1742; informe de 1749.

## Auditoría 92 — Crónica 9 (expulsión de los jesuitas del Orinoco)
- Dominus ac Redemptor: 21 de julio de 1773, confirmado por Portal Jesuit Studies (BC), jesuits.global, Brill (Vogel/Maryks) y RADE. Sin cambio.
- Portugal expulsó a los jesuitas de todos sus dominios el 3 de septiembre de 1759 (Trocadero, Univ. de Cádiz; Arbor 2014). Se añadió como contexto de la tesis Pombal de Rey Fajardo (1755 retiro de la frontera; 1758 sugerencia a la corte). La atribución a Rey Fajardo no cambia.
- Cabruta 1774 / 1781: la entrada completa de Polar (Cabruta) dice que el obispo de Caracas la entregó interinamente a los capuchinos (fray Damián de Jerez hasta su muerte en 1772, luego fray Alfonso de Marchena), fue sede de la misión capuchina, en 1774 pasó al «ordinal» (sic; ordinario), el obispo Martí la halló despoblada el 29 feb 1780 y la erigió parroquia el 5 sep 1781. 1774 y 1781 son dos hechos distintos, no dos versiones. Haro (nota 375, AGI Caracas 1771) dice que para 1771 Cabruta y otras cuatro misiones estaban sin atención espiritual: contradicción abierta con Polar, sin documentos para zanjarla. Un informe capuchino de 1777 (Bidicap) da por muerto en Cabruta a fray Damián de Jaén (Polar dice Jerez): nombre sin resolver.
- «p. 12» de Williams vol. V (320 vs 520 indios en Atures): no se pudo cotejar; los PDF encontrados eran otro volumen. Sigue como pendiente declarado en el texto.
- La Guaira 4 u 8 de agosto de 1767: sigue siendo Rey Fajardo vs. registro del Archivo; no hay documento nuevo.
- Lección: cuando una entrada de diccionario aparece solo en extracto, la versión completa suele resolver el «no pudimos resolverlo»; antes de dejar un pendiente, leer la entrada entera.

## Auditoría 93 — Crónica 2 (raudales de Atures y Maipures)
- Caulín leído en su propio texto (BNV, Colección Bicentenario, libro I cap. X): responde a Gumilla («ya nos ha hecho la experiencia vér lo contrario»), dice que hoy se pasan a la vela en verano, lo atribuye a la erosión, y piensa que las embarcaciones de Gumilla eran piraguas de indios. La frase de los nueve champanes NO apareció en los fragmentos leídos: la cifra sigue viniendo vía Humboldt.
- Original francés de Humboldt (Voyage aux régions équinoxiales, t. II, 1819; OCR imperfecto): la nota lee «1~43» (1743 con el 7 dañado) y nueve grandes champanes. El 1743 es de Humboldt o de su imprenta, no de los traductores. El mismo texto da 1756 para Solano en otros pasajes. Página de Caulín ilegible en el OCR; se mantiene p. 72 de las traducciones.
- Humboldt en francés confirma 320 indios en Atures en tiempos de Solano y un solo matrimonio en 32 meses (el «520» de Alvarado parece error de traducción). Pendiente: pequeña corrección en Cr9.
- Lección: abrir la fuente primaria cambia "no vimos el original" por una frase comprobada; marcar siempre qué parte sigue sin verse.
- Pendiente Cr2: frase exacta de los nueve champanes en Caulín; número de página.
