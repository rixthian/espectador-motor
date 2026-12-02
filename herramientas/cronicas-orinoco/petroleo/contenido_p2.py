# -*- coding: utf-8 -*-
# V-05 «Hagan ustedes las leyes» · contenido bilingüe
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p2_a as A, p2_b as B, p2_c as Cc, p2_d as D
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/petroleo/'
IA=' Ilustración simulada, generada con IA para esta crónica. © El Espectador de historias.'
IAE=' Simulated illustration, AI-generated for this chronicle. © El Espectador de historias.'
GR=' Gráfica propia, hecha con las cifras citadas en el texto. © El Espectador de historias.'
GRE=' Own chart, made with the figures cited in the text. © El Espectador de historias.'
TITLE=('Hagan ustedes las leyes: Gómez y la invención del Estado petrolero (1908-1935)','You Write the Laws: Gómez and the Invention of the Oil State (1908–1935)')
FIG={
 'zum':dict(u=H+'zumaque-1914.webp',w=1536,h=864,mx=520,
   alt=('Fotografía simulada en sepia de una torre de perforación de madera junto a una casa de máquinas, con obreros de sombrero blanco.','Simulated sepia photograph of a wooden drilling derrick beside an engine house, with workmen in white hats.'),
   cap=('Una torre de perforación de la época del Zumaque I, en 1914.'+IA,'A drilling derrick of the Zumaque I era, in 1914.'+IAE)),
 'despacho':dict(u=H+'despacho-1921.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en sepia de cinco hombres con bata blanca alrededor de una mesa con planos y papeles, bajo un ventilador de techo y frente a un gran mapa de concesiones.','Simulated sepia photograph of five men in white coats around a table of plans and papers, beneath a ceiling fan and facing a large map of concessions.'),
   cap=('Una oficina técnica con planos de concesiones, hacia 1921. Escena imaginada: no representa a personas reales.'+IA,'A technical office with concession maps, around 1921. An imagined scene: it does not depict real people.'+IAE)),
 'barroso':dict(u=H+'barroso-1922.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en sepia de una torre de perforación en el lago, con una columna de crudo negro que sube al cielo y hombres con el agua a la rodilla.','Simulated sepia photograph of a drilling derrick on the lake, with a column of black crude rising into the sky and men standing knee-deep in water.'),
   cap=('Un reventón en el lago, como el de Barroso 2 en diciembre de 1922. Escena reconstruida a partir de los relatos de la época.'+IA,'A blowout on the lake, like Barroso 2 in December 1922. A scene reconstructed from accounts of the time.'+IAE)),
 'muralla':dict(u=H+'muralla-1922.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en blanco y negro de una fila de obreros con sombrero de paja que cargan carretillas de tierra en la orilla del lago, con una torre petrolera al fondo.','Simulated black-and-white photograph of a line of workmen in straw hats moving wheelbarrows of earth on the lakeshore, with an oil derrick in the background.'),
   cap=('Obreros abriendo tierra en la orilla del lago. Escena imaginada de los campos de los años veinte.'+IA,'Workmen moving earth on the lakeshore. An imagined scene of the oil fields of the 1920s.'+IAE)),
 'prod':dict(u=(H+'prod-es.svg',H+'prod-en.svg'),w=1200,h=675,mx=760,
   alt=('Gráfica de barras de la producción anual de petróleo en Venezuela de 1917 a 1929, que sube de 227.000 barriles a unos 136 millones.','Bar chart of annual oil production in Venezuela from 1917 to 1929, rising from 227,000 barrels to about 136 million.'),
   cap=('La producción venezolana, de 227.000 barriles en 1917 a unos 136 millones en 1929.'+GR,'Venezuelan production, from 227,000 barrels in 1917 to about 136 million in 1929.'+GRE)),
 'escalera':dict(u=(H+'escalera-es.svg',H+'escalera-en.svg'),w=1200,h=675,mx=760,
   alt=('Gráfica en escalera con cuatro años, 1923, 1925, 1926 y 1928, en los que el petróleo supera al cacao, al café, a ambos y a todo lo tradicional.','Staircase chart with four years, 1923, 1925, 1926 and 1928, in which oil passes cacao, coffee, both, and all traditional exports.'),
   cap=('Cuándo las exportaciones de petróleo dejaron atrás a las de siempre.'+GR,'When oil exports left the traditional ones behind.'+GRE)),
 'capital':dict(u=(H+'capital-es.svg',H+'capital-en.svg'),w=1200,h=675,mx=760,
   alt=('Dos gráficas de barras: la inversión estadounidense pasa de 8 a 247,2 millones de dólares entre 1914 y 1930, y las importaciones de crudo venezolano en Estados Unidos pasan de 12,5 a 50,7 millones de barriles entre 1926 y 1929.','Two bar charts: American investment goes from 8 to 247.2 million dollars between 1914 and 1930, and US imports of Venezuelan crude go from 12.5 to 50.7 million barrels between 1926 and 1929.'),
   cap=('Inversión extranjera e importaciones de crudo venezolano en Estados Unidos.'+GR,'Foreign investment and US imports of Venezuelan crude.'+GRE)),
}
KICKER=('Petróleo y poder · Crónica','Oil and Power · Chronicle')
DEK=('Cómo el dinero petrolero centralizó el poder. En 1908 Venezuela era un país de caudillos regionales y cuentas sin pagar. En 1930, el dictador cancelaba la deuda exterior el día de la muerte de Bolívar. Entre los dos 17 de diciembre hubo una cacería de concesiones, un médico que escribió una ley, tres leyes en tres años, un pozo que lanzó petróleo al cielo durante nueve días y una frase que se le atribuye a Gómez sin que nadie haya hallado el documento.',
     'How oil money centralized power. In 1908 Venezuela was a country of regional strongmen and unpaid bills. In 1930 the dictator was cancelling the foreign debt on the day of Bolívar’s death. Between the two 17ths of December there was a hunt for concessions, a physician who wrote a law, three laws in three years, a well that threw oil into the sky for nine days, and a phrase attributed to Gómez that no one has found a document for.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('Juan Vicente Gómez gobernó Venezuela desde el 19 de diciembre de 1908 hasta su muerte, el 17 de diciembre de 1935: veintisiete años. El libro guía de esta serie habla de «veintitrés» y de 1936. Los dos datos son erróneos.',
  'Juan Vicente Gómez governed Venezuela from 19 December 1908 until his death on 17 December 1935: twenty-seven years. The guide book for this series speaks of “twenty-three” and of 1936. Both figures are wrong.'),
 ('La producción pasó de 227.000 barriles en 1917 a unos 136 millones en 1929. En 1928, Venezuela era el segundo productor del mundo, detrás de Estados Unidos.',
  'Production went from 227,000 barrels in 1917 to about 136 million in 1929. In 1928 Venezuela was the world’s second producer, behind only the United States.'),
 ('El mecanismo del poder tiene cuatro piezas: un ejército nacional pagado, un telégrafo, presidentes de fachada y una deuda exterior saldada. El petróleo financió las cuatro, pero no hizo a Gómez: le dio los medios para durar.',
  'The mechanism of power has four pieces: a paid national army, a telegraph, figurehead presidents and a settled foreign debt. Oil financed all four, but it did not make Gómez: it gave him the means to last.'),
 ('«Gómez no cobró impuestos» es una media verdad. Cobró, pero las exoneraciones aduaneras de 1923 a 1927 superaron lo que las compañías pagaron. Y «hagan ustedes las leyes» sigue siendo una atribución sin documento.',
  '“Gómez charged no taxes” is a half-truth. He did charge, but customs exemptions from 1923 to 1927 exceeded what the companies paid. And “you write the laws” remains an attribution without a document.')]
SEC=A.SEC+B.SEC+Cc.SEC+D.SEC
# ilustraciones dentro del texto (posición explícita)
_torres=[s for s in SEC if s['id']=='pt-torres'][0]; _torres['body'].insert(2,('fig','despacho'))
_campo=[s for s in SEC if s['id']=='pt-campo'][0]; _campo['body'].insert(3,('fig','muralla'))
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Regalía','Royalty','Parte de lo extraído, o de su valor, que la compañía paga al Estado como dueño del subsuelo. La ley de 1920 la fijó entre el 8 y el 15 por ciento.','Share of what is extracted, or of its value, that the company pays the State as owner of the subsoil. The 1920 law set it between 8 and 15 percent.'),
 ('Reversión','Reversion','Cláusula por la cual, al terminar la concesión, los bienes pasan al Estado. Fue una de las ideas de Torres.','Clause by which, when the concession ends, the assets pass to the State. It was one of Torres’s ideas.'),
 ('Exoneración aduanera','Customs exemption','Permiso para introducir equipos y materiales sin pagar derechos de importación. El artículo 48 de las leyes de 1922 y 1925 la concedía a las petroleras.','Permission to bring in equipment and materials without paying import duties. Article 48 of the laws of 1922 and 1925 granted it to the oil companies.'),
 ('Caudillo','Caudillo','Jefe militar regional con hombres armados propios. Gómez los fue reemplazando por un solo ejército nacional.','Regional military chief with his own armed men. Gómez replaced them with a single national army.'),
 ('Concesión','Concession','Permiso del Estado a una compañía para explorar y explotar petróleo en una zona, a cambio de impuestos y regalías.','Permit from the State to a company to explore and exploit oil in an area, in exchange for taxes and royalties.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«Gómez no cobró impuestos al petróleo».','Media verdad: el Estado cobró regalías, derechos y otros impuestos, pero las exoneraciones aduaneras de 1923 a 1927 fueron mayores que lo que las compañías pagaron, según un estudio de 2009. Y parte de lo que debía ir al Estado pasó por una intermediaria ligada al círculo de Gómez.','“Gómez charged no taxes on oil.”','Half-truth: the State collected royalties, duties and other taxes, but customs exemptions from 1923 to 1927 were greater than what the companies paid, according to a 2009 study. And part of what should have gone to the State passed through an intermediary tied to Gómez’s circle.'),
 ('«Gómez dijo: hagan ustedes las leyes».','Sin documento: la frase se le atribuye desde hace décadas por vía indirecta. No hemos hallado ni el texto ni un testigo ni una fecha.','“Gómez said: you write the laws.”','No document: the phrase has been attributed to him for decades through indirect channels. We have found neither text, nor witness, nor date.'),
 ('«La ley petrolera de 1922 se hizo después del reventón de Barroso 2».','Falso: la ley es de junio de 1922 y el reventón, del 14 de diciembre de ese año. El orden de los hechos es el contrario.','“The 1922 oil law was made after the Barroso 2 blowout.”','False: the law is from June 1922 and the blowout from 14 December that year. The order of events is the opposite.'),
 ('«El petróleo hizo a Gómez».','Matizado: Gómez llevaba unos quince años en el poder cuando el petróleo superó al cacao en las exportaciones. El petróleo le dio los medios para durar, no el poder.','“Oil made Gómez.”','Nuanced: Gómez had been in power about fifteen years when oil passed cacao in exports. Oil gave him the means to last, not the power.'),
 ('«Gómez murió en 1936 y gobernó veintitrés años».','Falso: murió el 17 de diciembre de 1935 y gobernó veintisiete años, desde el 19 de diciembre de 1908.','“Gómez died in 1936 and ruled twenty-three years.”','False: he died on 17 December 1935 and ruled twenty-seven years, from 19 December 1908.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1908','19 de diciembre: Gómez toma el poder mientras Castro está en el extranjero.','1908','19 December: Gómez takes power while Castro is abroad.'),
 ('1914','El pozo Zumaque I entra en producción (31 de julio, según una fuente; otra dice 15 de abril).','1914','The Zumaque I well goes into production (31 July by one source; another says 15 April).'),
 ('1917','Producción del año: 227.000 barriles.','1917','Output for the year: 227,000 barrels.'),
 ('1920','Ley petrolera de Gumersindo Torres (26 de junio, según el documento estadounidense).','1920','Oil law of Gumersindo Torres (26 June, according to the American document).'),
 ('1921','Reforma de la ley; despacho de la legación de Estados Unidos en mayo.','1921','Reform of the law; despatch of the US legation in May.'),
 ('1922','Junio: nueva ley y vuelta de Gómez a la presidencia. 14 de diciembre: reventón de Barroso 2.','1922','June: new law and Gómez’s return to the presidency. 14 December: Barroso 2 blowout.'),
 ('1923','Se funda la Compañía Venezolana de Petróleo. El petróleo supera al cacao en exportaciones.','1923','The Compañía Venezolana de Petróleo is founded. Oil passes cacao in exports.'),
 ('1926','El petróleo pasa a ser el primer producto de exportación, según una cronología.','1926','Oil becomes the leading export product, according to one chronology.'),
 ('1928','Conspiración de jóvenes oficiales. El petróleo supera a todas las exportaciones tradicionales juntas.','1928','Conspiracy of young officers. Oil passes all traditional exports combined.'),
 ('1929','Agosto: expedición del Falke. Producción: unos 136 millones de barriles.','1929','August: the Falke expedition. Output: about 136 million barrels.'),
 ('1930','17 de diciembre: acto en que se da por pagada la deuda exterior.','1930','17 December: ceremony declaring the foreign debt paid.'),
 ('1935','17 de diciembre: muere Gómez en Maracay.','1935','17 December: Gómez dies in Maracay.'),
 ('1936','14 de julio: «Sembrar el petróleo». Diciembre: huelga petrolera.','1936','14 July: “Sowing the Oil.” December: oil strike.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Foreign Relations of the United States, 1921, Venezuela: despacho de mayo de 1921 de la legación estadounidense y nota de los editores sobre la ley de 1921 y su sustitución por la de 1922 (Oficina del Historiador, history.state.gov). Documento primario, consultado.',
 'Hopkins, Wasson y otros. «Petroleum Development in Venezuela during 1929». American Institute of Mining and Metallurgical Engineers, 1929 (tabla de producción 1917-1929). Consultado en onemine.org.',
 'AAPG Explorer, notas del centenario de Barroso 2 (2022); calendario de El Archivo (2024); crónicas de La Patilla (Grisanti, Farías, Perozo, Barrios Nieves). Consultados; las columnas de opinión se señalan como tales en el texto.',
 'Capítulo sobre Shell y Gómez, en Manifold, Energy in the Americas (University of Chicago Press): fechas de 1908 y 1935, deuda, inversiones e importaciones de crudo. Consultado; datos de una sola fuente.',
 'Knudson, Jerry. Journal of Latin American Studies (Cambridge): duración del régimen. Venezuela’s nascent oil industry and the 1932 US tariff (Cambridge): producción por pozo 1922-1935. Consultados.',
 'Maldonado-Veloza, Fernando. Estudio de economía de la Universidad del Zulia, Dialnet: orden en que las exportaciones petroleras superaron a las tradicionales; artículo 48 y sentencias de 1938. Consultado.',
 'Darwich Osorio, Gregorio. Ponencia en el congreso de ALAS, 2009 (cdsa.aacademica.org): exoneraciones aduaneras 1923-1927, Compañía Venezolana de Petróleo y la frase «hagan ustedes las leyes». Consultada.',
 'Boletín Americanista (Universidad de Barcelona), sobre el ejército y el telégrafo; Villegas (Boletín de la Academia Nacional de la Historia) y Martínez Dorsi (Universidad de Los Andes), sobre el Falke; Papers Past (Nueva Zelanda, 1930), sobre la cuota venezolana de la producción mundial. Consultados.',
 'Betancourt, Rómulo. Venezuela, política y petróleo, p. 64, como origen indirecto de la frase atribuida; no se vio el libro, solo la referencia de Darwich. Eumed.net y Wikipedia, usados con cautela y solo donde otra fuente coincide.',
 'Guía de lectura, no fuente: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Filadelfia: Wharton School, University of Pennsylvania, 1979.',
 'No consultados: la Gaceta Oficial con el texto de las leyes de 1920, 1921 y 1922; Baptista, Bases cuantitativas de la economía venezolana (peso fiscal del petróleo); Lieuwen, Petroleum in Venezuela (edición original); McBeth, Juan Vicente Gómez and the Oil Companies; Tinker Salas, The Enduring Legacy.',
 'Las ilustraciones fotográficas de esta crónica son simuladas, generadas con IA, y no son fotografías de archivo. Las gráficas son propias.']
FUENTES_EN=[
 'Foreign Relations of the United States, 1921, Venezuela: May 1921 despatch from the American legation and editors’ note on the 1921 law and its replacement by that of 1922 (Office of the Historian, history.state.gov). Primary document, consulted.',
 'Hopkins, Wasson and others. “Petroleum Development in Venezuela during 1929.” American Institute of Mining and Metallurgical Engineers, 1929 (production table 1917–1929). Consulted at onemine.org.',
 'AAPG Explorer, Barroso 2 centenary notes (2022); El Archivo calendar (2024); La Patilla pieces (Grisanti, Farías, Perozo, Barrios Nieves). Consulted; opinion columns are flagged as such in the text.',
 'Chapter on Shell and Gómez, in Manifold, Energy in the Americas (University of Chicago Press): dates of 1908 and 1935, debt, investment and crude imports. Consulted; single-source data.',
 'Knudson, Jerry. Journal of Latin American Studies (Cambridge): length of the regime. Venezuela’s nascent oil industry and the 1932 US tariff (Cambridge): output per well 1922–1935. Consulted.',
 'Maldonado-Veloza, Fernando. Economics study of the University of Zulia, Dialnet: order in which oil exports passed traditional ones; article 48 and the 1938 rulings. Consulted.',
 'Darwich Osorio, Gregorio. Paper at the ALAS congress, 2009 (cdsa.aacademica.org): customs exemptions 1923–1927, the Compañía Venezolana de Petróleo and the phrase “hagan ustedes las leyes.” Consulted.',
 'Boletín Americanista (University of Barcelona), on the army and the telegraph; Villegas (Bulletin of the National Academy of History) and Martínez Dorsi (Universidad de Los Andes), on the Falke; Papers Past (New Zealand, 1930), on Venezuela’s share of world output. Consulted.',
 'Betancourt, Rómulo. Venezuela, política y petróleo, p. 64, as the indirect origin of the attributed phrase; the book itself was not seen, only Darwich’s reference. Eumed.net and Wikipedia, used with caution and only where another source agrees.',
 'Reading guide, not a source: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Philadelphia: Wharton School, University of Pennsylvania, 1979.',
 'Not consulted: the Official Gazette with the text of the laws of 1920, 1921 and 1922; Baptista, Bases cuantitativas de la economía venezolana (fiscal weight of oil); Lieuwen, Petroleum in Venezuela (original edition); McBeth, Juan Vicente Gómez and the Oil Companies; Tinker Salas, The Enduring Legacy.',
 'The photographic illustrations in this chronicle are simulated, AI-generated, and are not archival photographs. The charts are our own.']
FICHA={'es':{'titulo':'Juan Vicente Gómez y el petróleo','sub':'Venezuela · 1908 a 1935','pie':'Resumen de la crónica; no se contrastó con la Gaceta Oficial.','filas':[
  ('Periodo','19 de diciembre de 1908 al 17 de diciembre de 1935 (27 años)'),
  ('Frase atribuida','«Hagan ustedes las leyes» (sin documento hallado)'),
  ('Leyes petroleras','1920 (Torres), 1921 y 1922; artículo 48, de 1922 y 1925'),
  ('Producción','De 227.000 barriles en 1917 a unos 136 millones en 1929'),
  ('Reventón célebre','Barroso 2, 14 de diciembre de 1922'),
  ('Deuda exterior','Acto de cancelación el 17 de diciembre de 1930'),
  ('Instrumentos del poder','Ejército nacional, telégrafo, presidentes de fachada, deuda saldada'),
  ('Pregunta abierta','¿Cuánto del ingreso fiscal era petróleo? No consultado'),
  ('Documento de archivo','Solo el despacho estadounidense de 1921')]},
 'en':{'titulo':'Juan Vicente Gómez and oil','sub':'Venezuela · 1908 to 1935','pie':'Summary of the chronicle; not checked against the Official Gazette.','filas':[
  ('Period','19 December 1908 to 17 December 1935 (27 years)'),
  ('Attributed phrase','“Hagan ustedes las leyes” (no document found)'),
  ('Oil laws','1920 (Torres), 1921 and 1922; article 48, of 1922 and 1925'),
  ('Output','From 227,000 barrels in 1917 to about 136 million in 1929'),
  ('Famous blowout','Barroso 2, 14 December 1922'),
  ('Foreign debt','Cancellation ceremony on 17 December 1930'),
  ('Instruments of power','National army, telegraph, figurehead presidents, settled debt'),
  ('Open question','How much of fiscal revenue was oil? Not consulted'),
  ('Archive document','Only the American despatch of 1921')]}}
