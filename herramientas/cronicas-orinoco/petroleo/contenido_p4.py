# -*- coding: utf-8 -*-
# V-07 «Entre dos golpes» · contenido bilingüe
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p4_a as A, p4_b as B
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/petroleo/'
IA=' Ilustración simulada, generada con IA. © El Espectador de historias.'
IAE=' Simulated illustration, AI-generated. © El Espectador de historias.'
GR=' Gráfica propia, hecha con las cifras citadas en el texto. © El Espectador de historias.'
GRE=' Own chart, made with the figures cited in the text. © El Espectador de historias.'
TITLE=('Entre dos golpes: el primer voto de todos y el fin del trienio (1945-1948)','Between Two Coups: The First Vote for Everyone and the End of the Trienio (1945–1948)')
FIG={
 'zum':dict(u=H+'despacho-1921.webp',w=1536,h=864,mx=520,
   alt=('Fotografía simulada en sepia de cinco hombres con bata blanca alrededor de una mesa con planos y papeles, frente a un gran mapa en la pared.','Simulated sepia photograph of five men in white coats around a table of plans and papers, facing a large map on the wall.'),
   cap=('Una sala de reuniones con un mapa. Escena imaginada: no representa a personas reales ni un hecho de esta crónica.'+IA,'A meeting room with a map. An imagined scene: it does not depict real people or an event of this chronicle.'+IAE)),
 'redaccion':dict(u=H+'redaccion-1936.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en blanco y negro de una máquina de escribir antigua con una hoja puesta, entre dos pilas de papeles y un tintero, junto a una ventana.','Simulated black-and-white photograph of an old typewriter with a sheet in it, between two stacks of papers and an inkwell, beside a window.'),
   cap=('Una máquina de escribir y pilas de papeles. Escena imaginada: no representa un lugar real.'+IA,'A typewriter and stacks of papers. An imagined scene: it does not depict a real place.'+IAE)),
 'zumaque':dict(u=H+'zumaque-1914.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en sepia de una torre de perforación de madera junto a una casa de máquinas, con obreros de sombrero blanco.','Simulated sepia photograph of a wooden drilling derrick beside an engine house, with workmen in white hats.'),
   cap=('Una torre de perforación de madera, de las primeras décadas de la industria. Imagen ilustrativa del tema; no es de 1948.'+IA,'A wooden drilling derrick, from the industry’s first decades. An illustration of the topic; it is not from 1948.'+IAE)),
 'trienio':dict(u=(H+'trienio-es.svg',H+'trienio-en.svg'),w=1200,h=675,mx=760,
   alt=('Línea de tiempo de octubre de 1945 a noviembre de 1948 con el golpe, la Junta, el Estatuto Electoral, la Constituyente, la Constitución, la elección de Gallegos, su toma de posesión y los días de noviembre de 1948.','Timeline from October 1945 to November 1948 with the coup, the Junta, the Electoral Statute, the Constituent Assembly, the Constitution, Gallegos’s election, his inauguration and the days of November 1948.'),
   cap=('Los tres años entre un golpe y otro, con las fechas que usa esta crónica.'+GR,'The three years between one coup and the other, with the dates this chronicle uses.'+GRE)),
 'votos46':dict(u=(H+'votos46-es.svg',H+'votos46-en.svg'),w=1200,h=675,mx=760,
   alt=('Barras horizontales con el porcentaje de votos de AD, COPEI, URD y PCV en 1946 según dos cuentas, y sus bancas: 137, 19, 2 y 2.','Horizontal bars with the share of votes of AD, COPEI, URD and PCV in 1946 according to two counts, and their seats: 137, 19, 2 and 2.'),
   cap=('La Constituyente de 1946: las bancas coinciden; los porcentajes, no.'+GR,'The Constituent Assembly of 1946: the seats agree; the percentages do not.'+GRE)),
 'presid47':dict(u=(H+'presid47-es.svg',H+'presid47-en.svg'),w=1200,h=675,mx=760,
   alt=('Tres barras: Gallegos 871.752 votos (74,35 %), Caldera 262.204 (22,36 %) y Machado 38.587 (3,29 %).','Three bars: Gallegos 871,752 votes (74.35%), Caldera 262,204 (22.36%) and Machado 38,587 (3.29%).'),
   cap=('La elección presidencial del 14 de diciembre de 1947.'+GR,'The presidential election of 14 December 1947.'+GRE)),
 'dudas':dict(u=(H+'dudas-es.svg',H+'dudas-en.svg'),w=1200,h=675,mx=760,
   alt=('Tabla con ocho datos en los que las fuentes no coinciden, con una versión y otra para cada uno.','Table of eight points on which the sources disagree, with one version and another for each.'),
   cap=('Ocho datos que no cuadran entre sí.'+GR,'Eight points that do not agree with each other.'+GRE)),
}
KICKER=('Petróleo y poder · Crónica','Oil and Power · Chronicle')
DEK=('Entre un golpe y otro pasaron tres años, un mes y seis días. En ese lapso hubo un decreto que dio voto a todos los mayores de dieciocho años, una asamblea, una constitución y una elección presidencial que ganó un novelista con tres cuartas partes de los votos. Once meses después, un telegrama de las cuatro de la madrugada registraba un ultimátum del Ejército. Esta crónica sigue los papeles de la época, pone las versiones una al lado de otra y marca lo que no pudimos verificar.',
     'Between one coup and the other, three years, one month and six days went by. In that time there was a decree that gave the vote to everyone over eighteen, an assembly, a constitution and a presidential election won by a novelist with three quarters of the votes. Eleven months later, a telegram sent at four in the morning recorded an ultimatum from the Army. This chronicle follows the papers of the time, sets the versions side by side and marks what we could not verify.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('El golpe del 18 de octubre de 1945 llevó a una Junta de siete miembros. El decreto 216, del 15 de marzo de 1946, dio el voto a todos los venezolanos mayores de dieciocho años, mujeres incluidas, sin pedirles que supieran leer, y excluyó a los militares en servicio.',
  'The coup of 18 October 1945 led to a seven-member Junta. Decree 216, of 15 March 1946, gave the vote to all Venezuelans over eighteen, women included, without requiring them to read, and excluded military personnel on active duty.'),
 ('En la Constituyente del 27 de octubre de 1946, AD ganó 137 de las 160 bancas; los porcentajes de votos varían según la fuente. La Constitución es del 5 de julio de 1947. Gallegos ganó el 14 de diciembre con 871.752 votos (74,35 %) y tomó posesión el 15 de febrero de 1948.',
  'In the Constituent Assembly election of 27 October 1946, AD won 137 of the 160 seats; the vote percentages vary by source. The Constitution is dated 5 July 1947. Gallegos won on 14 December with 871,752 votes (74.35%) and took office on 15 February 1948.'),
 ('Fue derrocado el 24 de noviembre de 1948. Hay tres explicaciones: el control civil del Ejército, una mano extranjera y el miedo a las milicias y a la huelga general. La Embajada de Estados Unidos no halló participación extranjera. Sobre la huelga hay dos versiones que no se concilian.',
  'He was overthrown on 24 November 1948. There are three explanations: civilian control of the Army, a foreign hand and fear of militias and a general strike. The United States Embassy found no foreign involvement. On the strike there are two versions that cannot be reconciled.'),
 ('El libro guía se equivoca en tres puntos: AD nació en 1941, no en el trienio; la medida «mitad y mitad» es del 12 de noviembre de 1948, no de 1949; y no hallamos que la CTV se disolviera en 1949. Esta crónica no cierra la fecha de esa disolución.',
  'The guide book is wrong on three points: AD was born in 1941, not during the trienio; the “fifty-fifty” measure dates from 12 November 1948, not 1949; and we found no evidence that the CTV was dissolved in 1949. This chronicle does not close the date of that dissolution.')]
SEC=A.SEC+B.SEC
def _ins(i,n,k): [s for s in SEC if s['id']==i][0]['body'].insert(n,('fig',k))
_ins('pt-medianoche',4,'trienio')
_ins('pt-constituyente',2,'votos46')
_ins('pt-novelista',2,'presid47')
_ins('pt-petroleo',1,'zumaque')
_ins('pt-veinticuatro',2,'redaccion')
_ins('pt-entre-dos',1,'dudas')
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Trienio','Trienio','Los tres años de la Junta Revolucionaria y del gobierno de Gallegos, de octubre de 1945 a noviembre de 1948. En la bibliografía se llama también «trienio adeco».','The three years of the Revolutionary Junta and Gallegos’s government, from October 1945 to November 1948. In the literature it is also called the “trienio adeco.”'),
 ('Junta Revolucionaria de Gobierno','Revolutionary Government Junta','El gobierno provisional que presidió Rómulo Betancourt tras el golpe del 18 de octubre de 1945. Tuvo siete miembros, dos de ellos militares.','The provisional government presided over by Rómulo Betancourt after the coup of 18 October 1945. It had seven members, two of them military.'),
 ('Asamblea Nacional Constituyente','National Constituent Assembly','Cuerpo elegido el 27 de octubre de 1946 para redactar una constitución. Tenía 160 diputados y aprobó la de 1947.','Body elected on 27 October 1946 to draft a constitution. It had 160 deputies and approved that of 1947.'),
 ('Sufragio universal, directo y secreto','Universal, direct and secret suffrage','Voto de todos los adultos que la ley reconoce, sin intermediarios y sin que se sepa por quién votó cada uno. En 1946 se extendió a los mayores de dieciocho años, mujeres incluidas.','The vote of all adults the law recognizes, without intermediaries and without anyone knowing how each person voted. In 1946 it was extended to those over eighteen, women included.'),
 ('Ultimátum','Ultimatum','Exigencia final con un plazo, que anuncia consecuencias si no se cumple. El del Ejército a Gallegos, según un telegrama, vencía el 23 de noviembre de 1948.','A final demand with a deadline, announcing consequences if it is not met. The Army’s to Gallegos, according to a telegram, expired on 23 November 1948.'),
 ('FRUS','FRUS','Foreign Relations of the United States: la colección oficial, publicada por el Departamento de Estado, de telegramas y documentos diplomáticos. Es nuestra fuente principal sobre noviembre de 1948 y debe leerse como la mirada de una embajada extranjera.','Foreign Relations of the United States: the official collection, published by the State Department, of diplomatic telegrams and documents. It is our main source on November 1948 and must be read as the view of a foreign embassy.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«Acción Democrática se fundó durante el trienio».','Falso: se fundó el 13 de septiembre de 1941, tras la legalización de los partidos bajo Medina Angarita. El libro guía la presenta como fundada en el trienio. Lo que nació en el trienio fue su gobierno, no el partido.','“Acción Democrática was founded during the trienio.”','False: it was founded on 13 September 1941, after the legalization of parties under Medina Angarita. The guide book presents it as founded in the trienio. What was born in the trienio was its government, not the party.'),
 ('«Gallegos fue el primer presidente elegido libremente».','Matiz: fue la primera elección presidencial por voto directo, universal y secreto. «Libremente» es una valoración que cada autor hace por su cuenta; no la damos como hecho.','“Gallegos was the first freely elected president.”','Nuance: it was the first presidential election by direct, universal and secret vote. “Freely” is a judgment each author makes on their own; we do not state it as fact.'),
 ('«El voto de las mujeres empezó con la Constitución de 1947».','Matiz: el Estatuto Electoral del 15 de marzo de 1946 ya lo estableció, sin distinción de sexo, para elegir la Constituyente; la Constitución lo recogió después. Una reforma municipal de 1945 sería anterior, pero no pudimos comprobarla.','“Women’s suffrage began with the Constitution of 1947.”','Nuance: the Electoral Statute of 15 March 1946 had already established it, without distinction of sex, for electing the Constituent Assembly; the Constitution picked it up afterward. A municipal reform of 1945 would be earlier, but we could not check it.'),
 ('«Estados Unidos organizó el golpe de 1948».','Sin demostrar: Gallegos insinuó el 9 de diciembre que el agregado militar actuó como consejero; el Departamento de Estado dio otra explicación y el análisis de la Embajada no halló participación extranjera. No hallamos un documento que lo sostenga ni uno que lo descarte del todo.','“The United States organized the 1948 coup.”','Unproven: Gallegos hinted on 9 December that the military attaché acted as counselor; the State Department gave another explanation and the Embassy’s analysis found no foreign involvement. We found no document that supports it and none that rules it out entirely.'),
 ('«La CTV fue disuelta en 1949».','Sin cerrar: lo dice el libro guía, pero las fuentes que leímos apuntan a 1950 y no hallamos el decreto. Tampoco coincide el número del congreso de 1947: «tercero» en el libro, «II» en un artículo.','“The CTV was dissolved in 1949.”','Not closed: the guide book says so, but the sources we read point to 1950 and we did not find the decree. The number of the 1947 congress does not match either: “third” in the book, “II” in an article.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1941','13 de septiembre: se funda Acción Democrática.','1941','13 September: Acción Democrática is founded.'),
 ('1945','18 de octubre: golpe y Junta Revolucionaria de Gobierno. 21 de octubre: Delgado Chalbaud, ministro de la Defensa. 17 de noviembre: se nombra la comisión de juristas.','1945','18 October: coup and Revolutionary Government Junta. 21 October: Delgado Chalbaud, minister of defense. 17 November: the commission of jurists is appointed.'),
 ('1946','13 de enero: COPEI se reorganiza. 15 de marzo: decreto 216, Estatuto Electoral. 27 de octubre: elección de la Constituyente (137 de 160 bancas para AD).','1946','13 January: COPEI reorganizes. 15 March: decree 216, Electoral Statute. 27 October: election of the Constituent Assembly (137 of 160 seats for AD).'),
 ('1947','5 de julio: Constitución. 14 de diciembre: elección presidencial; Gallegos, 871.752 votos.','1947','5 July: Constitution. 14 December: presidential election; Gallegos, 871,752 votes.'),
 ('1948','15 de febrero: Gallegos toma posesión. 12 de noviembre: medida «mitad y mitad». 17 de noviembre: el Ejército presenta sus exigencias. 23 de noviembre: telegrama de las cuatro de la madrugada con el ultimátum. 24 de noviembre: golpe y junta de tres. 25 de noviembre: acta de la Junta Militar. 3 de diciembre: circular del Departamento de Estado. 9 y 10 de diciembre: acusación de Gallegos y respuesta del Departamento.','1948','15 February: Gallegos takes office. 12 November: “fifty-fifty” measure. 17 November: the Army presents its demands. 23 November: four-in-the-morning telegram with the ultimatum. 24 November: coup and junta of three. 25 November: act of the Military Junta. 3 December: State Department circular. 9 and 10 December: Gallegos’s accusation and the Department’s reply.'),
 ('1949','3 de enero: Gallegos dice haber recibido una explicación satisfactoria del Departamento de Estado.','1949','3 January: Gallegos says he received a satisfactory explanation from the State Department.'),
 ('1950','13 de mayo: decreto que disuelve el Partido Comunista, según un resumen de prensa. 13 de noviembre: muere Delgado Chalbaud.','1950','13 May: decree dissolving the Communist Party, according to a press summary. 13 November: Delgado Chalbaud dies.'),
 ('1952-1958','En 1952, según fuentes secundarias, se desconocen los resultados de las elecciones y Pérez Jiménez gobierna hasta el 23 de enero de 1958.','1952–1958','In 1952, according to secondary sources, the election results are disregarded and Pérez Jiménez governs until 23 January 1958.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Foreign Relations of the United States, 1948, vol. IX (The Western Hemisphere), history.state.gov: documento 103 (telegrama de Donnelly, Caracas, 23 de noviembre de 1948, 4 a. m.), 105 (acta de la Junta Militar, 25 de noviembre), 109 (circular de Lovett, 3 de diciembre), 117 (circular, 13 de diciembre; declaración de Gallegos y comunicado del 10 de diciembre) y 123 (circular, 4 de enero de 1949). Consultados en el sitio. Fuente oficial, pero es la mirada de una embajada extranjera.',
 'Foreign Relations of the United States, 1945, vol. IX: telegrama sobre la composición de la Junta (octubre de 1945) y nota del 21 de octubre sobre el decreto electoral. Vistos en extracto. FRUS 1951, vol. II: extracto sobre la ilegalización de AD y las federaciones sindicales; el volumen completo no se pudo abrir.',
 'López Maya, Margarita. «Las elecciones de 1946 y 1947», Boletín de la Academia Nacional de la Historia, n.º 278, 1987. Cifras del Consejo Supremo Electoral para la Constituyente y 1947, artículos del Estatuto de 1946 y de la Constitución de 1947. Consultado; es nuestra fuente principal para las cifras.',
 'Academia de Ciencias Políticas y Sociales (Caracas): exposiciones sobre el Estatuto Electoral de 1946 y sobre los derechos políticos de la mujer venezolana. Fecha y número del decreto (15 de marzo de 1946, decreto 216), comisión de juristas del 17 de noviembre de 1945, artículo 2. Consultadas.',
 'Rodríguez, artículo en el Boletín de la Academia Nacional de la Historia, n.º 328, 1999: ultimátum en cinco puntos, escena del 24 de noviembre, milicias y huelga. Su autor fue secretario de un dirigente de AD; se cita como testimonio de parte.',
 'Time, «Venezuela: The Old Army Game» (1948): la noche del 24 de noviembre y la junta de tres; Time, «Venezuela: Revolt» (1945): los combates del 18 y el 19 de octubre. Consultados.',
 'Nohlen, Dieter. Elections in the Americas (Oxford, 2005): tablas de la Constituyente de 1946 y de la elección de 1947. Libro no abierto: cifras vistas a través de una tabla secundaria que lo cita. Un periódico regional (cifra de Machado y proclamación del 6 de enero de 1948).',
 'Iberoamericana (artículo sobre el congreso sindical de 1947 y la CTV), una tesis y un artículo de historia sobre la fundación de AD, y el Boletín de la Academia Nacional de la Historia de 2008 (1941, fundación de AD). Un artículo en SciELO sobre las elecciones «de tercer grado». Consultados.',
 'Un resumen de prensa de 1950 sobre la Junta Militar, el ministro del Trabajo y el decreto del 13 de mayo contra el Partido Comunista. Visto; no es documento oficial y la fecha debe comprobarse en la Gaceta.',
 'Enciclopedias digitales (artículos sobre el golpe de 1945, el de 1948, la Constituyente, la Constitución de 1947 y el voto femenino), La Patilla, Caracas Chronicles, Aporrea y un diario universitario andino: usados solo para orientar y nunca como prueba de un hecho. Lo que de ellos tomamos va marcado como secundario en el texto.',
 'Guía de lectura, no fuente: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Filadelfia: Wharton School, University of Pennsylvania, 1979.',
 'No consultados: el Acta Constitutiva del 24 de noviembre de 1948 tal como la publicó el Gobierno; el texto del decreto 216 (Recopilación de Leyes y Decretos, t. LXIX-LXX) y de la Constitución de 1947 (Mariñas Otero); la Gaceta Oficial 22.507; Betancourt, «Venezuela: política y petróleo»; Consalvi, Godio y las memorias de otros actores; el decreto que disolvió a la CTV; la fecha de la ilegalización de AD; los documentos de la CIA sobre el trabajo en el Zulia.',
 'Las ilustraciones fotográficas de esta crónica son simuladas, generadas con IA, y no son fotografías de archivo ni representan un hecho concreto. Las gráficas son propias.']
FUENTES_EN=[
 'Foreign Relations of the United States, 1948, vol. IX (The Western Hemisphere), history.state.gov: document 103 (Donnelly telegram, Caracas, 23 November 1948, 4 a.m.), 105 (act of the Military Junta, 25 November), 109 (Lovett circular, 3 December), 117 (circular, 13 December; Gallegos’s statement and the 10 December press release) and 123 (circular, 4 January 1949). Consulted on the site. An official source, but it is the view of a foreign embassy.',
 'Foreign Relations of the United States, 1945, vol. IX: telegram on the composition of the Junta (October 1945) and note of 21 October on the electoral decree. Seen in extract. FRUS 1951, vol. II: extract on the outlawing of AD and the union federations; the full volume could not be opened.',
 'López Maya, Margarita. “Las elecciones de 1946 y 1947,” Boletín de la Academia Nacional de la Historia, no. 278, 1987. Figures from the Supreme Electoral Council for the Constituent Assembly and 1947, articles of the 1946 Statute and of the 1947 Constitution. Consulted; it is our main source for the figures.',
 'Academy of Political and Social Sciences (Caracas): presentations on the Electoral Statute of 1946 and on the political rights of Venezuelan women. Date and number of the decree (15 March 1946, decree 216), commission of jurists of 17 November 1945, article 2. Consulted.',
 'Rodríguez, article in the Boletín de la Academia Nacional de la Historia, no. 328, 1999: ultimatum in five points, scene of 24 November, militias and strike. Its author was the secretary of an AD leader; it is cited as a party’s testimony.',
 'Time, “Venezuela: The Old Army Game” (1948): the night of 24 November and the junta of three; Time, “Venezuela: Revolt” (1945): the fighting of 18 and 19 October. Consulted.',
 'Nohlen, Dieter. Elections in the Americas (Oxford, 2005): tables for the 1946 Constituent Assembly and the 1947 election. Book not opened: figures seen through a secondary table that cites it. A regional newspaper (Machado’s figure and the proclamation of 6 January 1948).',
 'Iberoamericana (article on the 1947 union congress and the CTV), a thesis and a history article on the founding of AD, and the Boletín de la Academia Nacional de la Historia of 2008 (1941, founding of AD). A SciELO article on “third-degree” elections. Consulted.',
 'A 1950 press summary on the Military Junta, the Minister of Labor and the decree of 13 May against the Communist Party. Seen; it is not an official document and the date must be checked in the Gazette.',
 'Digital encyclopedias (articles on the 1945 coup, the 1948 one, the Constituent Assembly, the 1947 Constitution and women’s suffrage), La Patilla, Caracas Chronicles, Aporrea and an Andean university daily: used only for orientation and never as proof of a fact. What we took from them is marked as secondary in the text.',
 'Reading guide, not a source: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Philadelphia: Wharton School, University of Pennsylvania, 1979.',
 'Not consulted: the Constitutive Act of 24 November 1948 as the Government published it; the text of decree 216 (Recopilación de Leyes y Decretos, vol. LXIX-LXX) and of the 1947 Constitution (Mariñas Otero); Official Gazette 22,507; Betancourt, “Venezuela: política y petróleo”; Consalvi, Godio and the memoirs of other actors; the decree that dissolved the CTV; the date on which AD was outlawed; the CIA documents on labor in Zulia.',
 'The photographic illustrations in this chronicle are simulated, AI-generated, and are neither archival photographs nor depictions of a specific event. The charts are our own.']
FICHA={'es':{'titulo':'El trienio (1945-1948)','sub':'Venezuela · de un golpe a otro','pie':'Resumen de la crónica; varias fechas y cifras tienen versiones distintas y se señalan en el texto.','filas':[
  ('Inicio','18 de octubre de 1945: golpe y Junta Revolucionaria de Gobierno (Betancourt, presidente)'),
  ('Estatuto Electoral','15 de marzo de 1946, decreto 216: voto de los mayores de 18 años, mujeres incluidas; excluye a los militares en servicio'),
  ('Constituyente','27 de octubre de 1946: AD, 137 de 160 bancas'),
  ('Constitución','5 de julio de 1947'),
  ('Elección presidencial','14 de diciembre de 1947: Gallegos, 871.752 votos (74,35 %)'),
  ('Gobierno de Gallegos','15 de febrero al 24 de noviembre de 1948'),
  ('Fin','24 de noviembre de 1948: golpe; junta de Delgado Chalbaud, Pérez Jiménez y Llovera Páez'),
  ('Tres explicaciones','Control civil del Ejército; mano extranjera; miedo a las milicias y a la huelga'),
  ('Preguntas abiertas','Fecha de disolución de la CTV y de la ilegalización de AD; la huelga general de noviembre de 1948')]},
 'en':{'titulo':'The Trienio (1945–1948)','sub':'Venezuela · from one coup to another','pie':'Summary of the chronicle; several dates and figures have different versions and are flagged in the text.','filas':[
  ('Start','18 October 1945: coup and Revolutionary Government Junta (Betancourt, president)'),
  ('Electoral Statute','15 March 1946, decree 216: vote for those over 18, women included; excludes military on active duty'),
  ('Constituent Assembly','27 October 1946: AD, 137 of 160 seats'),
  ('Constitution','5 July 1947'),
  ('Presidential election','14 December 1947: Gallegos, 871,752 votes (74.35%)'),
  ('Gallegos’s government','15 February to 24 November 1948'),
  ('End','24 November 1948: coup; junta of Delgado Chalbaud, Pérez Jiménez and Llovera Páez'),
  ('Three explanations','Civilian control of the Army; foreign hand; fear of militias and a strike'),
  ('Open questions','Date of the CTV’s dissolution and of AD’s outlawing; the general strike of November 1948')]}}
