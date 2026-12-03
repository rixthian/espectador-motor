# -*- coding: utf-8 -*-
# V-04 «El día que el dueño tomó el negocio» · contenido bilingüe
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p6_a as A, p6_b as B, p6_c as Cc
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/petroleo/'
IA=' Ilustración simulada, generada con IA. © El Espectador de historias.'
IAE=' Simulated illustration, AI-generated. © El Espectador de historias.'
IL=' Ilustración propia, hecha con código; no es una fotografía. © El Espectador de historias.'
ILE=' Own illustration, made with code; not a photograph. © El Espectador de historias.'
GR=' Gráfica propia, hecha con las cifras citadas en el texto. © El Espectador de historias.'
GRE=' Own chart, made with the figures cited in the text. © El Espectador de historias.'
TITLE=('El día que el dueño tomó el negocio: 1 de enero de 1976','The Day the Owner Took Over the Business: 1 January 1976')
FIG={
 'zum':dict(u=H+'zumaque-1914.webp',w=1536,h=864,mx=520,
   alt=('Fotografía simulada en sepia de una torre de perforación de madera junto a una casa de máquinas, con obreros de sombrero blanco.','Simulated sepia photograph of a wooden drilling derrick beside an engine house, with workmen in white hats.'),
   cap=('Una torre de perforación de 1914, como las del campo de Mene Grande. Imagen ilustrativa; no es el pozo Zumaque n.º 1.'+IA,'A drilling derrick of 1914, like those at the Mene Grande field. An illustrative image; it is not the Zumaque No. 1 well.'+IAE)),
 'ban':dict(u=H+'bandera-1976.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en color de una multitud con los brazos alzados ante un pozo petrolero en el que ondea una bandera tricolor.','Simulated colour photograph of a crowd with raised arms before an oil well on which a tricolour flag waves.'),
   cap=('Una multitud, un pozo y una bandera. Escena imaginada del traspaso: no reproduce una fotografía del acto ni muestra a personas reales.'+IA,'A crowd, a well and a flag. An imagined scene of the transfer: it does not reproduce a photograph of the ceremony or show real people.'+IAE)),
 'derr':dict(u=H+'maracaibo58.webp',w=1536,h=864,mx=700,
   alt=('Ilustración de torres de perforación sobre el agua al atardecer, un petrolero en primer plano y una pequeña llama en una torre.','Illustration of drilling derricks over the water at dusk, a tanker in the foreground and a small flame on one derrick.'),
   cap=('Torres de perforación sobre el agua y un petrolero al atardecer. Imagen ilustrativa del tema; no es un lugar ni un año concretos.'+IL,'Drilling derricks over the water and a tanker at dusk. An illustration of the topic; it is not a specific place or year.'+ILE)),
 'camino76':dict(u=(H+'camino76-es.svg',H+'camino76-en.svg'),w=1200,h=675,mx=760,
   alt=('Dos líneas de tiempo. Arriba, de diciembre de 1973 a mayo de 1975: elección de Pérez, proyectos y decreto de la Comisión, informe, proyecto del Gobierno y subcomisión. Abajo, de julio de 1975 a enero de 1976: voto del artículo 5 (104 a 94), sanción, ley y decreto, oferta, pago, aprobación y traspaso.','Two timelines. Above, December 1973 to May 1975: Pérez’s election, bills and Commission decree, report, government bill and subcommittee. Below, July 1975 to January 1976: vote on article 5 (104 to 94), sanction, law and decree, offer, payment, approval and transfer.'),
   cap=('Del voto al traspaso, 1973-1976, en dos escalas.'+GR,'From the vote to the transfer, 1973–1976, on two scales.'+GRE)),
 'ley76':dict(u=(H+'ley76-es.svg',H+'ley76-en.svg'),w=1200,h=675,mx=760,
   alt=('Tabla con ocho filas: título, artículos 1, 5, 6 y 24, 15, 16, 19 y 28 de la ley, con lo que dice el texto y lo que no dice o su matiz.','Table of eight rows: title and articles 1, 5, 6 and 24, 15, 16, 19 and 28 of the law, with what the text says and what it does not say or its nuance.'),
   cap=('Qué dice la ley y qué no.'+GR,'What the law says and what it does not.'+GRE)),
 'pago76':dict(u=(H+'pago76-es.svg',H+'pago76-en.svg'),w=1200,h=675,mx=760,
   alt=('Arriba, calendario del 29 de agosto al 31 de diciembre de 1975 con la ley, la oferta formal del 13 de octubre, la gestión de Estados Unidos, la aceptación, el pago, la aprobación del Congreso y el fin de las concesiones. Abajo, cinco barras con la cifra de la compensación según cada fuente, de unos 1.000 a 1.100 millones de dólares.','Above, calendar from 29 August to 31 December 1975 with the law, the formal offer of 13 October, the United States approach, the acceptance, the payment, Congress’s approval and the end of the concessions. Below, five bars with the compensation figure according to each source, from about 1,000 to 1,100 million dollars.'),
   cap=('La oferta y el precio, con las cifras de cada fuente.'+GR,'The offer and the price, with each source’s figures.'+GRE)),
}
KICKER=('Petróleo y poder · Crónica','Oil and Power · Chronicle')
DEK=('El 1 de enero de 1976 el Estado venezolano recibió la industria petrolera en un acto en el pozo Zumaque n.º 1, de Mene Grande. La ley había salido cuatro meses antes, tras un artículo que dividió al Congreso por 104 votos contra 94. Lo que cambió de manos no fue el petróleo, que siempre fue de la Nación, sino el negocio; y el precio, entre mil y 1.100 millones de dólares, depende de quién lo cuente.',
     'On 1 January 1976 the Venezuelan State received the oil industry at a ceremony at the Zumaque No. 1 well, at Mene Grande. The law had come out four months earlier, after an article that divided Congress by 104 votes to 94. What changed hands was not the oil, which had always belonged to the Nation, but the business; and the price, between one billion and 1.1 billion dollars, depends on who tells it.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('El 1 de enero de 1976 el Estado venezolano recibió la operación de la industria petrolera, en un acto en el pozo Zumaque n.º 1, de Mene Grande. La ley es de cuatro meses antes: se publicó el 29 de agosto de 1975. Lo que cambió de manos fue el negocio; el petróleo del subsuelo ya era de la Nación.',
  'On 1 January 1976 the Venezuelan State received the running of the oil industry, at a ceremony at the Zumaque No. 1 well, at Mene Grande. The law is from four months earlier: it was published on 29 August 1975. What changed hands was the business; the oil in the subsoil already belonged to the Nation.'),
 ('El camino empezó en 1971, con una ley de reversión, y siguió en 1974 con proyectos, una Comisión Presidencial y su informe de fines de ese año. El proyecto del Gobierno llegó al Congreso el 11 de marzo de 1975.',
  'The road began in 1971, with a reversion law, and continued in 1974 with bills, a Presidential Commission and its report at the end of that year. The government’s bill reached Congress on 11 March 1975.'),
 ('El artículo 5 fue el más discutido: permite, «en casos especiales», asociar la industria con capital privado bajo control del Estado. Pasó el 9 de julio con 104 votos contra 94, según Caracas Chronicles.',
  'Article 5 was the most debated: it allows, “in special cases,” association of the industry with private capital under State control. It passed on 9 July with 104 votes against 94, according to Caracas Chronicles.'),
 ('La ley limita la indemnización al valor neto contable. Se pagó, según la fuente, entre unos 1.000 y 1.100 millones de dólares, en bonos; las cifras no se concilian y se muestran todas.',
  'The law caps compensation at net book value. According to the source, between about 1,000 and 1,100 million dollars was paid, in bonds; the figures are not reconciled and all are shown.'),
 ('Las antiguas concesionarias siguieron como proveedoras de asistencia técnica y compradoras. El libro guía, de Valente, da la fecha pero omite la ley de 1971, el artículo 5 y el pago; y varias fuentes secundarias traen errores que esta crónica no hereda.',
  'The former concessionaires stayed on as providers of technical assistance and as buyers. The guide book, Valente’s, gives the date but omits the law of 1971, article 5 and the payment; and several secondary sources carry errors that this chronicle does not inherit.'),
]
SEC=A.SEC+B.SEC+Cc.SEC
def _ins(i,n,k): [s for s in SEC if s['id']==i][0]['body'].insert(n,('fig',k))
_ins('pt-zumaque',2,'ban')
_ins('pt-subsuelo',1,'derr')
_ins('pt-camino',99,'camino76')
_ins('pt-ley',1,'ley76')
_ins('pt-precio',99,'pago76')
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Concesión','Concession','Permiso del Estado para explorar y extraer hidrocarburos durante un plazo, a cambio de impuestos y regalías. No transfiere la propiedad del subsuelo, que en Venezuela es de la Nación.','A State permit to explore for and extract hydrocarbons for a term, in exchange for taxes and royalties. It does not transfer ownership of the subsoil, which in Venezuela belongs to the Nation.'),
 ('Reversión','Reversion','Paso al Estado de los bienes de una concesión al terminar esta. La Ley de Bienes Afectos a Reversión, de 1971, regulaba cuáles pasaban.','The passing to the State of the assets of a concession when it ends. The Law on Goods Subject to Reversion, of 1971, regulated which ones passed.'),
 ('Valor neto contable','Net book value','Lo que queda en los libros de un bien después de restar la depreciación. El artículo 15 puso ese tope a la indemnización.','What remains on the books for an asset after subtracting depreciation. Article 15 set that cap on the compensation.'),
 ('Artículo 5','Article 5','La cláusula que permite operar directamente, mediante convenios operativos y, «en casos especiales», mediante asociación con control del Estado y autorización de las Cámaras. Fue la más discutida.','The clause that allows operating directly, through operating agreements and, “in special cases,” through association with State control and authorization of the Chambers. It was the most debated.'),
 ('Gaceta Oficial Extraordinaria','Extraordinary Official Gazette','Edición del boletín oficial que publica leyes y decretos fuera del calendario ordinario. La ley salió en la n.º 1.769; la del Consejo de la Cultura, el mismo día, en la n.º 1.768.','An edition of the official bulletin that publishes laws and decrees outside the ordinary calendar. The law appeared in No. 1,769; that of the Council of Culture, the same day, in No. 1,768.'),
 ('Petróleos de Venezuela (Petroven, PDVSA)','Petróleos de Venezuela (Petroven, PDVSA)','La casa matriz estatal creada por el decreto n.º 1.123 del 30 de agosto de 1975. «Petroven» es el nombre de la prensa y de los documentos de la época; PDVSA, la sigla posterior.','The State holding company created by decree No. 1,123 of 30 August 1975. “Petroven” is the name used by the press and the documents of the time; PDVSA, the later acronym.'),
 ('Asistencia técnica','Technical assistance','Contrato por el que una empresa extranjera presta tecnología o servicios a otra; después de 1976 lo firmaron las antiguas concesionarias. Las fuentes no coinciden en su plazo: dos o cuatro años.','A contract by which a foreign company supplies technology or services to another; after 1976 the former concessionaires signed them. Sources do not agree on their term: two or four years.'),
 ('Bono','Bond','Título de deuda que paga interés. La compensación se pagó, sobre todo, en bonos a cinco años al 6 %, según el Bureau of Mines de 1975.','A debt security that pays interest. The compensation was paid mostly in five-year bonds at 6 percent, according to the Bureau of Mines of 1975.'),
]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«El subsuelo cambió de dueño el 1 de enero de 1976».','Falso: el subsuelo nunca dejó de ser de la Nación. Lo que cambió de manos fue la operación del negocio: plantas, equipos, personal y comercio exterior.','“The subsoil changed owners on 1 January 1976.”','False: the subsoil never ceased to belong to the Nation. What changed hands was the running of the business: plants, equipment, staff and foreign trade.'),
 ('«La ley no usa la palabra nacionalización».','Impreciso: el título habla de reservar, pero el texto la usa en el artículo 6 (base Cuarta) y «nacionalizada» en el 24. La revista SIC dijo en 1976 que no aparecía.','“The law does not use the word nationalization.”','Imprecise: the title speaks of reserving, but the text uses it in article 6 (base Fourth) and “nationalized” in 24. The magazine SIC said in 1976 that it did not appear.'),
 ('«La ley es del 1 de enero de 1976».','Falso: la ley se promulgó el 29 de agosto de 1975. El 1 de enero fue el traspaso.','“The law is of 1 January 1976.”','False: the law was promulgated on 29 August 1975. 1 January was the transfer.'),
 ('«La ley es de julio de 1975».','Falso: el 9 de julio fue la votación del artículo 5; el Congreso sancionó la ley el 21 de agosto. Lo escribe Pratt.','“The law is of July 1975.”','False: 9 July was the vote on article 5; Congress sanctioned the law on 21 August. Pratt writes it.'),
 ('«El decreto de Petroven es una ley».','Falso: es el decreto n.º 1.123 del 30 de agosto de 1975. Un telegrama estadounidense lo llama «ley».','“The Petroven decree is a law.”','False: it is decree No. 1,123 of 30 August 1975. A United States telegram calls it a “law.”'),
 ('«Las petroleras se fueron».','Impreciso: siguieron como proveedoras de asistencia técnica y comercialización, según Valente y los documentos estadounidenses.','“The oil companies left.”','Imprecise: they stayed on as providers of technical assistance and marketing, according to Valente and the United States documents.'),
 ('«Se pagaron 1.030 millones de dólares».','Sin cerrar: según la fuente, entre unos 1.000 y 1.100 millones. La cifra de 1.030 es la de los documentos estadounidenses.','“1,030 million dollars were paid.”','Not closed: depending on the source, between about 1,000 and 1,100 million. The 1,030 figure is that of the United States documents.'),
 ('«Todas las petroleras aceptaron el 28 de octubre».','Sin cerrar: «todas menos dos», según los documentos estadounidenses; «casi todas, con una pequeña excepción», según SIC; un solo participante minoritario, según el Bureau of Mines.','“All the oil companies accepted on 28 October.”','Not closed: “all but two,” according to the United States documents; “almost all, with one small exception,” according to SIC; a single minority participant, according to the Bureau of Mines.'),
 ('«No hubo incidente diplomático con Estados Unidos».','Impreciso: hubo gestiones y un desacuerdo sobre el estándar de compensación, según los telegramas; no hubo ruptura.','“There was no diplomatic incident with the United States.”','Imprecise: there were approaches and a disagreement on the standard of compensation, according to the telegrams; there was no rupture.'),
]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1971','Ley de Bienes Afectos a Reversión (el día de su Gaceta no coincide en dos fuentes). 26 de agosto: ley que reserva el gas natural al Estado (Gaceta n.º 29.594).','1971','Law on Goods Subject to Reversion (two sources disagree on the day of its Gazette). 26 August: law reserving natural gas to the State (Gazette No. 29,594).'),
 ('1973-1974','Diciembre de 1973: Pérez gana la elección. 2 de marzo de 1974: proyecto del MEP. 12 de marzo: toma de posesión y discurso ante el Congreso. 18 de marzo: proyecto de Copei. 22 de marzo: decreto de la Comisión Presidencial de Reversión. Mayo: se instala. Fines de 1974: informe.','1973–1974','December 1973: Pérez wins the election. 2 March 1974: MEP bill. 12 March: inauguration and speech before Congress. 18 March: Copei bill. 22 March: decree of the Presidential Commission on Reversion. May: installed. End of 1974: report.'),
 ('Marzo-mayo de 1975','11 de marzo: proyecto del Gobierno. 2 de abril: Subcomisión Especial. 15 de abril al 8 de mayo: consultas. 7 de mayo: Pérez Alfonzo ante la subcomisión.','March–May 1975','11 March: government bill. 2 April: Special Subcommittee. 15 April to 8 May: consultations. 7 May: Pérez Alfonzo before the subcommittee.'),
 ('Julio-agosto de 1975','9 de julio: voto del artículo 5 (104 a 94, según Caracas Chronicles). 21 de agosto: sanción. 29 de agosto: promulgación, Gaceta n.º 1.769. 30 de agosto: decreto n.º 1.123, Petróleos de Venezuela.','July–August 1975','9 July: vote on article 5 (104 to 94, according to Caracas Chronicles). 21 August: sanction. 29 August: promulgation, Gazette No. 1,769. 30 August: decree No. 1,123, Petróleos de Venezuela.'),
 ('Septiembre-diciembre de 1975','13 de octubre: oferta formal. 19 de octubre: gestión del embajador estadounidense. 28 de octubre: aceptaciones. 19 de noviembre: pago por unos 1.030 millones de dólares (documentos estadounidenses). 16 de diciembre: el Congreso aprueba los acuerdos. 31 de diciembre: se extinguen las concesiones.','September–December 1975','13 October: formal offer. 19 October: the United States ambassador’s approach. 28 October: acceptances. 19 November: payment for about 1,030 million dollars (United States documents). 16 December: Congress approves the agreements. 31 December: the concessions are extinguished.'),
 ('1 de enero de 1976','Traspaso de la industria al Estado; acto en el pozo Zumaque n.º 1, Mene Grande. Primer presidente de Petróleos de Venezuela: general Rafael Alfonzo Ravard.','1 January 1976','Transfer of the industry to the State; ceremony at the Zumaque No. 1 well, Mene Grande. First president of Petróleos de Venezuela: General Rafael Alfonzo Ravard.'),
 ('1976-1986','1976: contratos de asistencia técnica con las antiguas concesionarias (2 o 4 años, según la fuente). Meses después: demanda al Creole por impuestos de 1970 (231 millones de dólares, según Pratt). 1986: arreglo, según Pratt.','1976–1986','1976: technical-assistance contracts with the former concessionaires (2 or 4 years, depending on the source). Months later: suit against Creole for 1970 taxes (231 million dollars, according to Pratt). 1986: settlement, according to Pratt.'),
]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Ley que reserva al Estado la industria y el comercio de los hidrocarburos, Gaceta Oficial Extraordinaria n.º 1.769, 29 de agosto de 1975: texto reproducido por Justia Venezuela. Leído; es la fuente de los artículos 1, 5, 6, 15, 16, 19, 24 y 28.',
 'Foreign Relations of the United States, 1969-1976, vol. E-11, parte 2, history.state.gov: documentos 392, 394 y 395 (telegramas y notas editoriales), en extracto. No abiertos: documentos 380, 384, 385, 386 y 399.',
 'SIC (Caracas), n.º 381, 1976: cronología del proyecto y activos netos de Petróleos de Venezuela (p. 20). En extracto.',
 'Brewer-Carías, Allan R. Régimen jurídico de las nacionalizaciones en Venezuela (Archivo de Derecho Público y Ciencias de la Administración, III, 1981), tomos 03a y 03b: leídos por ventanas (artículos 5 a 27 del proyecto, dictamen del Contralor, recomendaciones de la Comisión, Gacetas 1.770 y 1.784). El capítulo de las indemnizaciones no se leyó completo.',
 'Minerals Yearbook 1975 y 1976, Bureau of Mines de EE. UU.: concesiones terminadas, cifras de la compensación, forma de pago, pozos. Fragmentos de búsqueda; la página completa no se abrió. Sivesind, Erik J., informe al Comité Económico Conjunto del Senado de EE. UU., febrero de 1980: concesionarias, contratos de asistencia técnica, fondo de garantía. Fragmentos de búsqueda.',
 'Pratt, Joseph A. «Exxon and the Rise of Producer Power in Venezuela», en Amelia M. Kiddle (ed.), Energy in the Americas, University of Calgary Press (libro de acceso abierto), pp. 107-113. Leído mediante un resumen automático, no el texto completo; narra desde Exxon. Las cifras que solo da Pratt (965.000 barriles, 231 millones de dólares, 5.000 millones declarados) se marcan como suyas.',
 'Coronel, Gustavo. Memoria publicada por la AAPG: testimonio y opinión de parte (fue gerente intermedio de Shell Venezuela y miembro de la primera junta de Petróleos de Venezuela). Leído mediante un resumen automático. Se cita como voz, no como hecho.',
 'Caracas Chronicles, 2018 (cronología del debate de 1975, de la que salen el voto del artículo 5 y las intervenciones) y 2025; JIAS (Cambridge), que cita el discurso del 1 de enero de 1976, por resultados de búsqueda; La Patilla (Ledezma, 2025; Dobarro; un artículo atribuido a Coronel); Alfonzo Bolívar (2025); Aporrea; Wikipedia; Papel Literario; EFE; Oil & Gas Journal y listas de presidentes de PDVSA para el primer presidente. Usados para orientar o para recoger opiniones, no como prueba.',
 'Guía de lectura, no fuente: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Filadelfia: Wharton School, University of Pennsylvania, 1979. Su texto digitalizado tiene errores de lectura automática; las cifras ilegibles no se usan.',
 'No consultados: el discurso «Salutación del Presidente de la República a la Nación Venezolana con motivo del 1.º de enero de 1976» (Imprenta Nacional); Carlos Andrés Pérez: memorias proscritas; el informe completo de la Comisión Presidencial de Reversión; el Diario de Debates de julio de 1975; el facsímil de las Gacetas 1.769, 1.770 y 1.784; Brewer-Carías, tomo 03b desde la página 900.000 de la extracción; Tugwell (1977).',
 'Las imágenes de esta crónica no son fotografías: son ilustraciones propias, hechas con código o simuladas con inteligencia artificial, que no representan un hecho concreto ni a personas reales. Las gráficas también son propias.']
FUENTES_EN=[
 'Law that reserves to the State the industry and trade of hydrocarbons, Extraordinary Official Gazette No. 1,769, 29 August 1975: text reproduced by Justia Venezuela. Read; it is the source for articles 1, 5, 6, 15, 16, 19, 24 and 28.',
 'Foreign Relations of the United States, 1969–1976, vol. E-11, part 2, history.state.gov: documents 392, 394 and 395 (telegrams and editorial notes), in excerpt. Not opened: documents 380, 384, 385, 386 and 399.',
 'SIC (Caracas), No. 381, 1976: chronology of the bill and net assets of Petróleos de Venezuela (p. 20). In excerpt.',
 'Brewer-Carías, Allan R. Régimen jurídico de las nacionalizaciones en Venezuela (Archivo de Derecho Público y Ciencias de la Administración, III, 1981), volumes 03a and 03b: read by windows (articles 5 to 27 of the bill, the Comptroller’s opinion, the Commission’s recommendations, Gazettes 1,770 and 1,784). The chapter on compensation was not read in full.',
 'Minerals Yearbook 1975 and 1976, US Bureau of Mines: concessions terminated, compensation figures, form of payment, wells. Search excerpts; the full page was not opened. Sivesind, Erik J., report to the Joint Economic Committee of the US Senate, February 1980: concessionaires, technical-assistance contracts, guarantee fund. Search excerpts.',
 'Pratt, Joseph A. “Exxon and the Rise of Producer Power in Venezuela,” in Amelia M. Kiddle (ed.), Energy in the Americas, University of Calgary Press (open-access book), pp. 107–113. Read through an automatic summary, not the full text; narrates from Exxon’s side. The figures that only Pratt gives (965,000 barrels, 231 million dollars, 5,000 million declared) are marked as his.',
 'Coronel, Gustavo. Memoir published by the AAPG: one party’s testimony and opinion (he was a middle manager at Shell Venezuela and a member of the first board of Petróleos de Venezuela). Read through an automatic summary. Cited as a voice, not as a fact.',
 'Caracas Chronicles, 2018 (chronology of the 1975 debate, source of the vote on article 5 and the interventions) and 2025; JIAS (Cambridge), which cites the speech of 1 January 1976, through search results; La Patilla (Ledezma, 2025; Dobarro; an article attributed to Coronel); Alfonzo Bolívar (2025); Aporrea; Wikipedia; Papel Literario; EFE; Oil & Gas Journal and lists of PDVSA presidents for the first president. Used to orient or to gather opinions, not as proof.',
 'Reading guide, not a source: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Philadelphia: Wharton School, University of Pennsylvania, 1979. Its digitized text has automatic-reading errors; illegible figures are not used.',
 'Not consulted: the speech “Salutación del Presidente de la República a la Nación Venezolana con motivo del 1.º de enero de 1976” (National Printing Office); Carlos Andrés Pérez: memorias proscritas; the full report of the Presidential Commission on Reversion; the Diario de Debates of July 1975; the facsimile of Gazettes 1,769, 1,770 and 1,784; Brewer-Carías, volume 03b from offset 900,000 of the extraction; Tugwell (1977).',
 'The images in this chronicle are not photographs: they are our own illustrations, made with code or simulated with artificial intelligence, and do not depict a specific event or real people. The charts are our own as well.']
FICHA={'es':{'titulo':'La toma de la industria petrolera (1976)','sub':'Venezuela · 1971-1976','pie':'Resumen de la crónica; varias cifras y fechas tienen versiones distintas y se señalan en el texto.','filas':[
  ('Acto','1 de enero de 1976, pozo Zumaque n.º 1, Mene Grande (Zulia)'),
  ('Presidente','Carlos Andrés Pérez'),
  ('Ley','29 de agosto de 1975, Gaceta Ext. n.º 1.769; el Congreso la sancionó el 21 de agosto'),
  ('Decreto','30 de agosto de 1975, n.º 1.123: Petróleos de Venezuela, S.A.'),
  ('Artículo 5','Votación del 9 de julio de 1975: 104 a 94 (Caracas Chronicles)'),
  ('Compensación','Hasta el valor neto contable; entre unos 1.000 y 1.100 millones de dólares, según la fuente'),
  ('Forma de pago','Bonos a 5 años al 6 % (Bureau of Mines, 1975)'),
  ('Concesiones','22 terminadas (Bureau of Mines); 14 concesionarias (Senado de EE. UU., 1980)'),
  ('Primer presidente','General Rafael Alfonzo Ravard'),
  ('Preguntas abiertas','El discurso del acto; las memorias de Pérez; la cifra exacta del pago; el plazo para aceptar')]},
 'en':{'titulo':'The taking of the oil industry (1976)','sub':'Venezuela · 1971–1976','pie':'Summary of the chronicle; several figures and dates have different versions and are flagged in the text.','filas':[
  ('Ceremony','1 January 1976, Zumaque No. 1 well, Mene Grande (Zulia)'),
  ('President','Carlos Andrés Pérez'),
  ('Law','29 August 1975, Extraordinary Gazette No. 1,769; Congress sanctioned it on 21 August'),
  ('Decree','30 August 1975, No. 1,123: Petróleos de Venezuela, S.A.'),
  ('Article 5','Vote of 9 July 1975: 104 to 94 (Caracas Chronicles)'),
  ('Compensation','Up to net book value; between about 1,000 and 1,100 million dollars, depending on the source'),
  ('Form of payment','5-year bonds at 6% (Bureau of Mines, 1975)'),
  ('Concessions','22 terminated (Bureau of Mines); 14 concessionaires (US Senate, 1980)'),
  ('First president','General Rafael Alfonzo Ravard'),
  ('Open questions','The speech at the ceremony; Pérez’s memoir; the exact payment figure; the term to accept')]}}
