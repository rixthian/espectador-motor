# -*- coding: utf-8 -*-
# V-06 «La ley que nadie retiró» · contenido bilingüe
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p3_a as A, p3_b as B
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/petroleo/'
IA=' Ilustración simulada, generada con IA. © El Espectador de historias.'
IAE=' Simulated illustration, AI-generated. © El Espectador de historias.'
GR=' Gráfica propia, hecha con las cifras citadas en el texto. © El Espectador de historias.'
GRE=' Own chart, made with the figures cited in the text. © El Espectador de historias.'
TITLE=('La ley que nadie retiró: la Ley del Trabajo y la huelga petrolera (1936-1937)','The Law Nobody Withdrew: The Labor Law and the Oil Strike (1936–1937)')
FIG={
 'zum':dict(u=H+'redaccion-1936.webp',w=1536,h=864,mx=520,
   alt=('Fotografía simulada en blanco y negro de una máquina de escribir antigua con una hoja puesta, entre dos pilas de papeles y un tintero, junto a una ventana.','Simulated black-and-white photograph of an old typewriter with a sheet in it, between two stacks of papers and an inkwell, beside a window.'),
   cap=('Una máquina de escribir y pilas de papeles. Escena imaginada: no representa un lugar real.'+IA,'A typewriter and stacks of papers. An imagined scene: it does not depict a real place.'+IAE)),
 'muralla':dict(u=H+'muralla-1922.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en blanco y negro de una fila de obreros con sombrero de paja que cargan carretillas de tierra en la orilla del lago, con una torre petrolera al fondo.','Simulated black-and-white photograph of a line of workmen in straw hats moving wheelbarrows of earth on the lakeshore, with an oil derrick in the background.'),
   cap=('Obreros en la orilla del lago. Escena imaginada de los campos petroleros de aquellos años; no es una fotografía de archivo.'+IA,'Workmen on the lakeshore. An imagined scene of the oil fields of those years; it is not an archival photograph.'+IAE)),
 'despacho':dict(u=H+'despacho-1921.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en sepia de cinco hombres con bata blanca alrededor de una mesa con planos y papeles, bajo un ventilador de techo y frente a un gran mapa de concesiones.','Simulated sepia photograph of five men in white coats around a table of plans and papers, beneath a ceiling fan and facing a large map of concessions.'),
   cap=('Una oficina técnica de la industria petrolera. Escena imaginada: no representa a personas reales.'+IA,'A technical office of the oil industry. An imagined scene: it does not depict real people.'+IAE)),
 'zumaque':dict(u=H+'zumaque-1914.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en sepia de una torre de perforación de madera junto a una casa de máquinas, con obreros de sombrero blanco.','Simulated sepia photograph of a wooden drilling derrick beside an engine house, with workmen in white hats.'),
   cap=('Una torre de perforación de madera, como las de los primeros campos. Escena imaginada.'+IA,'A wooden drilling derrick, like those of the first fields. An imagined scene.'+IAE)),
 'jornada':dict(u=(H+'jornada-es.svg',H+'jornada-en.svg'),w=1200,h=675,mx=760,
   alt=('Gráfica de barras: jornada máxima de 9 horas diarias en 1928 (8 bajo tierra en minas) y de 8 en 1936; tope semanal de 48 horas a obreros manuales y 44 a comercio y oficinas en 1936.','Bar chart: maximum day of 9 hours in 1928 (8 underground in mines) and 8 in 1936; weekly cap of 48 hours for manual workers and 44 for commerce and offices in 1936.'),
   cap=('La jornada máxima según el texto de cada ley.'+GR,'The maximum working day according to the text of each law.'+GRE)),
 'fechas':dict(u=(H+'fechas-es.svg',H+'fechas-en.svg'),w=1200,h=675,mx=760,
   alt=('Tres barras horizontales con las fechas posibles de la huelga: del 14 de diciembre al 25 de enero, del 11 de diciembre al 22 de enero y del 11 de diciembre al 26 de enero.','Three horizontal bars with the possible dates of the strike: 14 December to 25 January, 11 December to 22 January and 11 December to 26 January.'),
   cap=('Las fechas que no cuadran: solo la primera fila sale de un documento de la época.'+GR,'The dates that do not add up: only the first row comes from a document of the period.'+GRE)),
 'barriles':dict(u=(H+'barriles-es.svg',H+'barriles-en.svg'),w=1200,h=675,mx=760,
   alt=('Barra dividida: 5,75 millones de barriles perdidos en 1936 y unos 4,25 millones en 1937, de un total aproximado de 10 millones.','Divided bar: 5.75 million barrels lost in 1936 and about 4.25 million in 1937, out of an approximate total of 10 million.'),
   cap=('Barriles perdidos en la huelga, según los ingenieros.'+GR,'Barrels lost in the strike, according to the engineers.'+GRE)),
 'linea':dict(u=(H+'linea-ley-es.svg',H+'linea-ley-en.svg'),w=1200,h=675,mx=760,
   alt=('Línea de tiempo de 1928 a 1991 con la ley de 1928, la de 1936, su reglamento de 1938, las reformas de 1945 a 1983 y la derogación de 1990-91.','Timeline from 1928 to 1991 with the 1928 law, that of 1936, its 1938 regulation, the amendments of 1945 to 1983 and the repeal of 1990–91.'),
   cap=('La ley de 1936, vigente casi cincuenta y cinco años.'+GR,'The 1936 law, in force for almost fifty-five years.'+GRE)),
}
KICKER=('Petróleo y poder · Crónica','Oil and Power · Chronicle')
DEK=('Tres días antes del primer aniversario de la muerte de Gómez empezó la huelga petrolera de 1936. Entre una fecha y otra hubo una ley de ocho horas, una oficina del Estado, un congreso sindical y una pregunta: ¿qué se retiró y qué no? El libro guía dice que la ley fue retirada. No lo fue: siguió vigente, con reformas, hasta 1990. Esta crónica sigue los papeles de la época, muestra las fechas que no cuadran y deja anotado lo que todavía no se ha podido leer.',
     'Three days before the first anniversary of Gómez’s death, the oil strike of 1936 began. Between one date and the other there was an eight-hour law, a State office, a trade-union congress and a question: what was withdrawn and what was not? The guide book says the law was withdrawn. It was not: it remained in force, with amendments, until 1990. This chronicle follows the papers of the time, shows the dates that do not add up, and notes what has not yet been possible to read.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('La Ley del Trabajo del 16 de julio de 1936 fijó ocho horas diarias y 48 semanales a los obreros manuales, y 44 semanales a comercio y oficinas. La de 1928 ponía un máximo de nueve horas diarias, y ocho solo bajo tierra, en las minas.',
  'The Labor Law of 16 July 1936 set eight hours a day and 48 a week for manual workers, and 44 a week for commerce and offices. That of 1928 set a maximum of nine hours a day, and eight only underground, in mines.'),
 ('El libro guía dice que la ley de 1936 fue «retirada» a fines de ese año. No hallamos ninguna derogación: siguió en vigor, con reformas, hasta la Ley Orgánica del Trabajo de 1990-91.',
  'The guide book says the 1936 law was “withdrawn” at the end of that year. We found no repeal: it remained in force, with amendments, until the Organic Labor Law of 1990–91.'),
 ('La huelga petrolera empezó el 14 de diciembre de 1936 y terminó el 25 de enero de 1937, según los ingenieros de la época: 42 días. Otras fuentes dan fechas y duraciones distintas. Mostramos todas.',
  'The oil strike began on 14 December 1936 and ended on 25 January 1937, according to the engineers of the time: 42 days. Other sources give different dates and durations. We show them all.'),
 ('No sabemos qué decía la ley de 1936 sobre sindicatos y huelga: el texto no está libre en línea. Y una cifra de «varios cientos de obreros muertos» que circula no tiene fuente primaria, por lo que no la damos como hecho.',
  'We do not know what the 1936 law said about unions and strikes: the text is not freely available online. And a figure of “several hundred workers killed” that circulates has no primary source, so we do not state it as fact.')]
SEC=A.SEC+B.SEC
def _ins(i,n,k): [s for s in SEC if s['id']==i][0]['body'].insert(n,('fig',k))
_ins('pt-calle',1,'muralla')
_ins('pt-1928',1,'zumaque')
_ins('pt-ocho-horas',3,'jornada')
_ins('pt-huelga',2,'fechas')
_ins('pt-huelga',4,'despacho')
_ins('pt-huelga',6,'barriles')
_ins('pt-nadie',2,'linea')
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Jornada','Working day','Horas que un trabajador puede trabajar en un día. La de 1936 fue de ocho para obreros manuales.','Hours a worker may work in a day. That of 1936 was eight for manual workers.'),
 ('Derogar','Repeal','Dejar sin efecto una ley mediante otra posterior. La Ley del Trabajo de 1936 fue derogada por la Ley Orgánica del Trabajo de 1990-91, no antes.','To cancel a law by means of a later one. The 1936 Labor Law was repealed by the Organic Labor Law of 1990–91, not before.'),
 ('Reglamento','Regulation','Norma que desarrolla los detalles de una ley. El primero de la ley de 1936 es del 30 de noviembre de 1938.','Rule that develops the details of a law. The first of the 1936 law is dated 30 November 1938.'),
 ('OIT','ILO','Organización Internacional del Trabajo, con sede en Ginebra. Un asesor suyo, David Blelloch, ayudó a redactar la ley de 1936, según una revista de derecho laboral.','International Labour Organization, based in Geneva. One of its advisers, David Blelloch, helped draft the 1936 law, according to a labor-law journal.'),
 ('Gaceta Oficial','Official Gazette','Publicación donde el Estado imprime sus leyes y decretos. Es la puerta que nos falta para leer el texto de 1936.','Publication where the State prints its laws and decrees. It is the door we lack to read the 1936 text.'),
 ('AIME','AIME','American Institute of Mining and Metallurgical Engineers. Sus balances anuales de la industria petrolera dan las fechas de la huelga que más usamos.','American Institute of Mining and Metallurgical Engineers. Its annual reviews of the oil industry give the strike dates we use most.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«La ley del trabajo de 1936 fue retirada a fines de ese año».','Falso: no hallamos ninguna derogación en 1936. Siguió vigente, con reformas, hasta la Ley Orgánica del Trabajo de 1990-91. Lo que ocurrió en enero de 1937 fue represión sindical, no una derogación.','“The 1936 labor law was withdrawn at the end of that year.”','False: we found no repeal in 1936. It remained in force, with amendments, until the Organic Labor Law of 1990–91. What happened in January 1937 was trade-union repression, not a repeal.'),
 ('«La de 1936 fue la primera ley laboral de Venezuela».','Matiz: ya existía la del 23 de julio de 1928, y antes hubo normas sueltas, como una ley de talleres de 1917. Lo nuevo en 1936 fue la jornada de ocho horas, la oficina del trabajo y las protecciones que cuenta el anuario de la OIT.','“The 1936 law was Venezuela’s first labor law.”','Nuance: that of 23 July 1928 already existed, and before it there were scattered rules, such as a workshop law of 1917. What was new in 1936 was the eight-hour day, the labor office and the protections the ILO year-book describes.'),
 ('«Antes de 1936 ya había jornada de ocho horas».','Matiz: la ley de 1928 puso un máximo general de nueve horas, y ocho solo bajo tierra, en las minas (arts. 9 y 10, según la traducción de 1931).','“Before 1936 there was already an eight-hour day.”','Nuance: the 1928 law set a general maximum of nine hours, and eight only underground, in mines (arts. 9 and 10, according to the 1931 translation).'),
 ('«La huelga petrolera duró tantos días y empezó tal día».','Sin cerrar: los ingenieros dan del 14 de diciembre de 1936 al 25 de enero de 1937 (42 días). Otras fuentes dan el 11 de diciembre, el 22 o el 26 de enero y 43 o 47 días. Falta el decreto, la prensa o un despacho para cerrarlo.','“The oil strike lasted so many days and began on such a day.”','Not closed: the engineers give 14 December 1936 to 25 January 1937 (42 days). Other sources give 11 December, 22 or 26 January and 43 or 47 days. A decree, the press or a despatch is needed to close it.'),
 ('«Las tropas mataron a varios cientos de obreros».','Sin verificar: aparece en un artículo académico sin fuente primaria y sin ligarla a la huelga de diciembre. No hallamos documento que la sostenga ni que la desmienta, y no la damos como hecho.','“Troops killed several hundred workers.”','Unverified: it appears in an academic article without a primary source and without linking it to the December strike. We found no document that supports it or refutes it, and we do not state it as fact.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1928','23 de julio: Ley del Trabajo, con jornada máxima de nueve horas.','1928','23 July: Labor Law, with a maximum day of nine hours.'),
 ('1935','17 de diciembre: muere Gómez en Maracay.','1935','17 December: Gómez dies in Maracay.'),
 ('1936','Febrero: se crea la Oficina Nacional del Trabajo. Junio: paro de cinco días en la zona del lago (ingenieros de minas y petróleo). 14 de julio: «Sembrar el petróleo». 16 de julio: Ley del Trabajo, con jornada de ocho horas. 14 de diciembre: empieza la huelga petrolera, según los ingenieros.','1936','February: the National Labor Office is created. June: five-day stoppage in the lake area (mining and petroleum engineers). 14 July: “Sowing the Oil.” 16 July: Labor Law, with an eight-hour day. 14 December: the oil strike begins, according to the engineers.'),
 ('1936','26 de diciembre: congreso fundacional de la primera confederación sindical nacional, en plena huelga.','1936','26 December: founding congress of the first national trade-union confederation, in the midst of the strike.'),
 ('1937','Enero: termina la huelga (el 25, según los ingenieros; el 22 o el 26, según otras fuentes). La confederación es disuelta en enero o a principios de febrero. Se crea la Guardia Nacional.','1937','January: the strike ends (on the 25th, according to the engineers; the 22nd or 26th, according to other sources). The confederation is dissolved in January or early February. The National Guard is created.'),
 ('1938','30 de noviembre: primer reglamento de la ley de 1936, vigente hasta 1973.','1938','30 November: first regulation of the 1936 law, in force until 1973.'),
 ('1945-1983','Reformas parciales de la ley: 1945, 1947, 1966, 1974, 1975 y 1983.','1945–1983','Partial amendments of the law: 1945, 1947, 1966, 1974, 1975 and 1983.'),
 ('1990-91','La Ley Orgánica del Trabajo deroga la ley de 1936.','1990–91','The Organic Labor Law repeals the 1936 law.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Larson, Ethel Y. (dir.). «Labor Legislation of Venezuela», Bulletin n.º 549, U.S. Bureau of Labor Statistics, octubre de 1931 (FRASER, Reserva Federal de St. Louis). Traducción de época de la Ley del Trabajo del 23 de julio de 1928 y normas conexas. Consultado; artículos 9, 10, 38 a 42 y 4 leídos en el texto.',
 'Oficina Internacional del Trabajo. Anuario 1936-37 (Ginebra, 1937): ley venezolana del 16 de julio de 1936; jornada, descansos, trabajo nocturno, mujeres y niños; Rafael Caldera como corresponsal. Consultado por bloques; la numeración de páginas puede fallar en una.',
 'American Institute of Mining and Metallurgical Engineers: balances de la industria petrolera venezolana de 1936 (paro de junio y huelga de diciembre) y de 1937 (14 de diciembre de 1936 a 25 de enero de 1937; unos 10 millones de barriles perdidos). Consultados en onemine.org. Fuente única de ingenieros de la industria.',
 'Journal of World-Systems Research (2024), «The Mexican Haunting of Venezuela’s Oil Workers (1912-1948)»: reclamos de la huelga, duración, disolución del sindicato y Guardia Nacional, todo de segunda mano (Lucena, McBeth, Tinker Salas y otros). Consultado.',
 'Journal of Latin American Studies (Cambridge), «Oil politics in Venezuela during the López Contreras administration, 1936-1941»: solo las notas visibles (cita El Universal del 21 de enero de 1937 y despachos del Departamento de Estado); el texto está tras muro de pago. No leído.',
 'Taborda, Rafael. «Petróleo y clase obrera» (CLACSO): testimonio sindical, mecanoscritos de los años setenta; muertes en Lagunillas (1935), sindicato de Maracaibo (1 de enero de 1936), matanza de Caracas (14 de febrero de 1936), decreto del gobierno y versión de Zadel Taborda. Leído por bloques; pasajes pendientes de comprobar en la página.',
 'Ley Orgánica del Trabajo, artículo derogatorio (Gaceta Oficial n.º 5.152 Ext.) y registro NATLEX de la OIT: derogación de la ley de 1936 y fechas de las reformas. Exposición de motivos de la ley laboral de 2012 (casi 55 años de vigencia). Estudio sobre la jurisdicción del trabajo (Tribunal Supremo de Justicia): reglamento de 1938 a 1973. Consultados.',
 'Estudios jurídicos: Gaceta Laboral (Universidad del Zulia), redalyc, una revista de derecho laboral (David Blelloch, OIT) y un artículo de la Universidad de Los Andes (reforma de 1947). Consultados; son secundarios y se citan como tales.',
 'Dialnet (artículo sobre el congreso fundacional de la confederación) y revista SIC, Centro Gumilla, 2013 (ilegalización en febrero de 1937). Consultados. La Patilla (2026), Aporrea y La Izquierda Diario: medios de opinión, usados solo para orientar, nunca para sostener un hecho.',
 'Foreign Relations of the United States, 1936 y 1937, volumen V (Venezuela): revisado; trata solo del acuerdo comercial y se descartó. Papers Past, Trove y Chronicling America: sin notas de prensa sobre la huelga.',
 'Guía de lectura, no fuente: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Filadelfia: Wharton School, University of Pennsylvania, 1979.',
 'No consultados: la Gaceta Oficial del 16 de julio de 1936; la edición oficial de 1939 de la ley (Ministerio del Trabajo y de Comunicaciones); la Serie Legislativa de la OIT de 1936; Lucena, «El movimiento obrero petrolero» (1982); los despachos del Departamento de Estado en los Archivos Nacionales de EE. UU.; El Universal del 21 de enero de 1937; Monthly Labor Review de agosto de 1936; Greymouth Evening Star del 23 de julio de 1936.',
 'Las ilustraciones fotográficas de esta crónica son simuladas, generadas con IA, y no son fotografías de archivo. Las gráficas son propias.']
FUENTES_EN=[
 'Larson, Ethel Y. (dir.). “Labor Legislation of Venezuela,” Bulletin no. 549, U.S. Bureau of Labor Statistics, October 1931 (FRASER, Federal Reserve Bank of St. Louis). Period translation of the Labor Law of 23 July 1928 and related rules. Consulted; articles 9, 10, 38 to 42 and 4 read in the text.',
 'International Labour Office. Year-Book 1936–37 (Geneva, 1937): Venezuelan law of 16 July 1936; working day, rest, night work, women and children; Rafael Caldera as correspondent. Consulted in blocks; page numbering may be off by one.',
 'American Institute of Mining and Metallurgical Engineers: reviews of the Venezuelan oil industry for 1936 (June stoppage and December strike) and 1937 (14 December 1936 to 25 January 1937; about 10 million barrels lost). Consulted at onemine.org. A single source from industry engineers.',
 'Journal of World-Systems Research (2024), “The Mexican Haunting of Venezuela’s Oil Workers (1912–1948)”: strike demands, duration, dissolution of the union and National Guard, all second-hand (Lucena, McBeth, Tinker Salas and others). Consulted.',
 'Journal of Latin American Studies (Cambridge), “Oil politics in Venezuela during the López Contreras administration, 1936–1941”: only the visible notes (it cites El Universal of 21 January 1937 and State Department despatches); the text is behind a paywall. Not read.',
 'Taborda, Rafael. “Petróleo y clase obrera” (CLACSO): union testimony, typescripts of the 1970s; deaths at Lagunillas (1935), Maracaibo union (1 January 1936), Caracas massacre (14 February 1936), government decree and the version of Zadel Taborda. Read in blocks; passages still to be checked on the page.',
 'Organic Labor Law, repealing article (Official Gazette no. 5,152 Ext.) and the ILO’s NATLEX record: repeal of the 1936 law and dates of the amendments. Statement of motives of the 2012 labor law (almost 55 years in force). Study on labor jurisdiction (Supreme Tribunal of Justice): regulation of 1938 to 1973. Consulted.',
 'Legal studies: Gaceta Laboral (University of Zulia), redalyc, a labor-law journal (David Blelloch, ILO) and an article from the University of Los Andes (1947 amendment). Consulted; they are secondary and are cited as such.',
 'Dialnet (article on the confederation’s founding congress) and SIC magazine, Centro Gumilla, 2013 (made illegal in February 1937). Consulted. La Patilla (2026), Aporrea and La Izquierda Diario: opinion outlets, used only for orientation, never to support a fact.',
 'Foreign Relations of the United States, 1936 and 1937, volume V (Venezuela): reviewed; it deals only with the trade agreement and was discarded. Papers Past, Trove and Chronicling America: no press notes on the strike.',
 'Reading guide, not a source: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Philadelphia: Wharton School, University of Pennsylvania, 1979.',
 'Not consulted: the Official Gazette of 16 July 1936; the official 1939 edition of the law (Ministry of Labor and Communications); the ILO Legislative Series for 1936; Lucena, “El movimiento obrero petrolero” (1982); the State Department despatches in the US National Archives; El Universal of 21 January 1937; Monthly Labor Review of August 1936; Greymouth Evening Star of 23 July 1936.',
 'The photographic illustrations in this chronicle are simulated, AI-generated, and are not archival photographs. The charts are our own.']
FICHA={'es':{'titulo':'La Ley del Trabajo de 1936','sub':'Venezuela · 1936 a 1990','pie':'Resumen de la crónica; no se contrastó con la Gaceta Oficial de 1936.','filas':[
  ('Promulgación','16 de julio de 1936'),
  ('Antecedente','Ley del Trabajo del 23 de julio de 1928'),
  ('Jornada','8 horas diarias y 48 semanales (manuales); 44 semanales (comercio y oficinas)'),
  ('Redacción','Oficina Nacional del Trabajo, con Caldera y la OIT (David Blelloch, asesor)'),
  ('Huelga petrolera','14 de diciembre de 1936 al 25 de enero de 1937, según ingenieros de la época'),
  ('Barriles perdidos','Unos 10 millones (5,75 millones en 1936)'),
  ('Reglamento','30 de noviembre de 1938, vigente hasta 1973'),
  ('Derogación','Ley Orgánica del Trabajo, 1990-91'),
  ('Pregunta abierta','Qué decía la ley de 1936 sobre sindicatos y huelga: no visto')]},
 'en':{'titulo':'The Labor Law of 1936','sub':'Venezuela · 1936 to 1990','pie':'Summary of the chronicle; not checked against the 1936 Official Gazette.','filas':[
  ('Promulgation','16 July 1936'),
  ('Predecessor','Labor Law of 23 July 1928'),
  ('Working day','8 hours a day and 48 a week (manual); 44 a week (commerce and offices)'),
  ('Drafting','National Labor Office, with Caldera and the ILO (David Blelloch, adviser)'),
  ('Oil strike','14 December 1936 to 25 January 1937, according to engineers of the time'),
  ('Barrels lost','About 10 million (5.75 million in 1936)'),
  ('Regulation','30 November 1938, in force until 1973'),
  ('Repeal','Organic Labor Law, 1990–91'),
  ('Open question','What the 1936 law said about unions and strikes: not seen')]}}
