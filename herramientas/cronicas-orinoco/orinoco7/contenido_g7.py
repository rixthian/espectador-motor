# -*- coding: utf-8 -*-
import os
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/caura/'
SI=' Bibliotecas del Smithsonian, atlas de la comisión de límites de Venezuela (1897), «Sin copyright, Estados Unidos». Recortado.'
SIE=' Smithsonian Libraries, atlas of the Venezuelan boundary commission (1897), “No copyright, United States”. Cropped.'
FIG={
 'bajo':dict(u=H+'mapa-1775-detalle.webp',w=720,h=554,mx=640,
   alt=('Detalle de un mapa antiguo del Bajo Orinoco: el río en curvas anchas, los caños del delta arriba, la Vieja Guayana en el centro y muchos ríos afluentes con nombres escritos a mano.','Detail of an old map of the Lower Orinoco: the river in wide bends, the delta channels at the top, Vieja Guayana in the centre and many tributary rivers with hand-lettered names.'),
   cap=('El Bajo Orinoco en el mapa de América meridional de Juan de la Cruz Cano y Olmedilla, Madrid, 1775. Es la región donde se repartieron las misiones en 1732 y 1734.'+SI,
        'The Lower Orinoco on the map of South America by Juan de la Cruz Cano y Olmedilla, Madrid, 1775. It is the region where the missions were divided in 1732 and 1734.'+SIE)),
 'm1630':dict(u=H+'mapa-1630.webp',w=1426,h=1584,mx=520,
   alt=('Mapa grabado de la Guayana con una cartela arriba a la derecha, un gran lago llamado Parime en el centro y la costa al norte.','Engraved map of Guiana with a cartouche at the top right, a large lake called Parime in the centre and the coast to the north.'),
   cap=('«Guaiana», mapa de Jan de Laet, Leiden, 1630. Así se veía la región antes de las misiones: con el mítico lago Parime en el centro. Reproducido para la comisión de límites en 1897.'+SI,
        '“Guaiana”, map by Jan de Laet, Leiden, 1630. This is how the region looked before the missions: with the mythical Lake Parime in the centre. Reproduced for the boundary commission in 1897.'+SIE)),
 'm1767':dict(u=H+'mapa-1767.webp',w=1426,h=1584,mx=520,
   alt=('Parte de un mapa francés de América del Sur, con las Antillas arriba, la costa de Tierra Firme en amarillo y rojo y el interior amplio y casi vacío.','Part of a French map of South America, with the Antilles at the top, the coast of Tierra Firme in yellow and red and a wide, almost empty interior.'),
   cap=('Parte de un mapa de América de Robert de Vaugondy, publicado por Delamarche, París, hacia 1767. El interior casi vacío es el mundo que los frailes querían ocupar. El mapa muestra las pretensiones de su época, no las fronteras de hoy.'+SI,
        'Part of a map of America by Robert de Vaugondy, published by Delamarche, Paris, around 1767. The almost empty interior is the world the friars wanted to fill. The map shows the claims of its time, not today’s borders.'+SIE)),
 'm1775':dict(u=H+'mapa-1775.webp',w=1441,h=1584,mx=560,
   alt=('Mapa grabado de la parte norte de Sudamérica con el Orinoco cruzando de oeste a este, nombres de misiones y naciones indígenas, y una gran ciudad rotulada Andalucía.','Engraved map of the northern part of South America with the Orinoco crossing from west to east, names of missions and Indigenous nations, and a large region labelled Andalucía.'),
   cap=('Parte del mapa de Cruz Cano y Olmedilla, Madrid, 1775, con nombres de naciones y pueblos del Orinoco. Es un mapa español de la época de Bueno. Para la comisión de 1897 lo presentó Venezuela.'+SI,
        'Part of the map by Cruz Cano y Olmedilla, Madrid, 1775, with names of nations and towns of the Orinoco. It is a Spanish map from the years of Bueno. Venezuela submitted it to the 1897 commission.'+SIE)),
}
KICKER=('El Orinoco de los misioneros · Crónica 7','The Orinoco of the Missionaries · Chronicle 7')
DEK=('Treinta arenacotos salieron del Caura para vivir en una misión franciscana. Según una fuente, solo uno sobrevivió. Esta crónica cuenta quiénes eran los franciscanos de Píritu, cómo llegaron al Caura y qué dejó escrito fray Ramón Bueno, con lo poco que se puede comprobar y lo mucho que falta por leer.',
     'Thirty Arenacotos left the Caura to live in a Franciscan mission. According to one source, only one survived. This chronicle tells who the Píritu Franciscans were, how they reached the Caura and what Fray Ramón Bueno left in writing, with the little that can be checked and the much that is still to be read.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('Los franciscanos observantes de Píritu empezaron su misión en 1656, en el oriente de Venezuela. Más tarde cruzaron el Orinoco y llegaron a la cuenca del Caura.',
  'The observant Franciscans of Píritu began their mission in 1656, in eastern Venezuela. Later they crossed the Orinoco and reached the Caura basin.'),
 ('Capuchinos, franciscanos y jesuitas se repartieron el territorio. Las fuentes dan dos fechas para el reparto: 1732 y 1734. Aquí van las dos.',
  'Capuchins, Franciscans and Jesuits divided the territory. Sources give two dates for the division: 1732 and 1734. Both are here.'),
 ('Fray Ramón Bueno, franciscano, dejó escritos sobre la provincia de Guayana hacia 1800. Se publicaron en 1933 y en 1965.',
  'Fray Ramón Bueno, a Franciscan, left writings on the province of Guayana around 1800. They were published in 1933 and in 1965.'),
 ('Un capítulo de 2008 cita a Bueno sobre treinta arenacotos sacados del Caura, de los que murieron todos menos uno. No pudimos leer el original, y lo decimos.',
  'A chapter cites Bueno on thirty Arenacotos taken out of the Caura, of whom all but one died. We could not read the original, and we say so.')]
SEC=[
 dict(id='fm-treinta',k='treinta',t=('Treinta personas y una sola sobreviviente','Thirty people and a single survivor'),voz=('Parte uno. Treinta personas y una sola sobreviviente.','Part one. Thirty people and a single survivor.'),body=[
  ('p','Pasaron veintiún años desde que los jesuitas fueron expulsados en 1767. Un fraile franciscano, el padre Bueno, sacó del Caura a treinta arenacotos para reducirlos a misión. Murieron todos menos uno.',
        'Twenty-one years passed after the Jesuits were expelled in 1767. A Franciscan friar, Father Bueno, took thirty Arenacotos out of the Caura to reduce them to a mission. All but one died.'),
  ('p','Así lo resume un capítulo de un libro del Instituto de Investigación para el Desarrollo (IRD) de Francia, dedicado a las enfermedades y el despoblamiento del Orinoco Medio. El capítulo remite a Bueno, edición de 1965, página 134. Nosotros solo vimos un extracto en una búsqueda y no hemos leído a Bueno. Una revisión posterior de fuentes añade un matiz: los fragmentos de Bueno que se alcanzan a ver sitúan la entrada en 1788, con unas treinta personas llevadas a Aripao, en el Caura. La frase de que murieron todos menos uno y la causa epidémica vienen de estudios que lo citan, entre ellos Mansutti y un artículo de Antropológica de 1979, no del pasaje de Bueno que pudimos ver.',
        'That is how a chapter of a book by France’s Research Institute for Development (IRD) summarises it, in a volume on disease and depopulation in the Middle Orinoco. The chapter points to Bueno, 1965 edition, page 134. We only saw an extract in a search and have not read Bueno. A later review of sources adds a nuance: the fragments of Bueno that can be seen place the entrada in 1788, with about thirty people taken to Aripao, on the Caura. The statement that all but one died, and the epidemic cause, come from studies that cite him, among them Mansutti and a 1979 article in Antropológica, not from the passage of Bueno we could see.'),
  ('p','Por eso la frase queda atribuida a quien la cita, y no más. Lo que sí se puede decir es de qué trata el capítulo: de cómo las enfermedades acompañaban a los traslados forzosos de población hacia las misiones. El texto no usa la cifra para acusar a nadie, y esta crónica tampoco.',
        'That is why the sentence stays attributed to the one who cites it, and no more. What can be said is what the chapter is about: how disease followed the forced moves of people into missions. The text does not use the figure to accuse anyone, and neither does this chronicle.'),
  ('p','Para entender quién era ese fraile, y por qué había franciscanos en el Caura, hay que volver atrás.',
        'To understand who that friar was, and why there were Franciscans on the Caura, we have to go back.')]),
 dict(id='fm-piritu',k='piritu',t=('De la costa de Píritu al otro lado del Orinoco','From the Píritu coast to the far side of the Orinoco'),voz=('Parte dos. De la costa de Píritu al otro lado del Orinoco.','Part two. From the Píritu coast to the far side of the Orinoco.'),body=[
  ('p','Los franciscanos de Píritu eran frailes observantes. Su misión empezó en 1656, en el oriente de Venezuela, y llegó a cubrir la provincia de Nueva Barcelona hasta el Orinoco. Según un estudio en el Archivo Ibero-Americano, fundaron unos cuarenta y dos pueblos con más de veinte mil indios.',
        'The Píritu Franciscans were observant friars. Their mission began in 1656, in eastern Venezuela, and came to cover the province of Nueva Barcelona as far as the Orinoco. According to a study in the Archivo Ibero-Americano, they founded some forty-two towns with more than twenty thousand Indians.'),
  ('fig','m1630'),
  ('p','Más tarde, dice el mismo estudio, pasaron el gran río y se extendieron por la cuenca del Caura, desde el Cuchivero hasta el actual Brasil. Allí habrían fundado unas treinta y ocho poblaciones. La cifra está en una sola fuente que vimos, y no la pudimos contrastar con otra. La damos como dato de ese autor.',
        'Later, the same study says, they crossed the great river and spread over the Caura basin, from the Cuchivero to present-day Brazil. There they would have founded some thirty-eight settlements. The figure is in a single source we saw, and we could not check it against another. We give it as that author’s figure.'),
  ('p','El oficio sobre el papel tenía nombre propio. Un artículo sobre el régimen de misiones en Venezuela lo anota como «Orinoco y Caura, 1734», junto a la fecha de Píritu, 1656. Esa fecha de 1734 nos lleva al reparto.',
        'On paper the work had its own name. An article on the mission system in Venezuela records it as “Orinoco and Caura, 1734”, next to the Píritu date, 1656. That date of 1734 takes us to the division.')]),
 dict(id='fm-reparto',k='reparto',t=('El reparto del Orinoco: 1732 o 1734','The division of the Orinoco: 1732 or 1734'),voz=('Parte tres. El reparto del Orinoco: 1732 o 1734.','Part three. The division of the Orinoco: 1732 or 1734.'),body=[
  ('p','El Orinoco tenía demasiados interesados. Capuchinos catalanes, franciscanos de Píritu y jesuitas de Santa Fe querían las mismas riberas. Hacía falta un acuerdo.',
        'The Orinoco had too many interested parties. Catalan Capuchins, Píritu Franciscans and Jesuits from Santa Fe wanted the same banks. An agreement was needed.'),
  ('p','Aquí las fuentes dan dos fechas. Un estudio de la Universidad Internacional de Andalucía habla de un reparto en 1732. Según él, los franciscanos observantes recibieron las leguas entre Angostura y la boca del Cuchivero, «con su correspondiente fondo» hasta el Amazonas. Los jesuitas, el resto hasta el nacimiento del Orinoco.',
        'Here the sources give two dates. A study from the International University of Andalusia speaks of a division in 1732. According to it, the observant Franciscans received the leagues between Angostura and the mouth of the Cuchivero, “with its corresponding depth” as far as the Amazon. The Jesuits got the rest up to the source of the Orinoco.'),
  ('fig','bajo'),
  ('p','Otra fuente, un repaso tricentenario del Alto Orinoco publicado por la Universidad Central de Venezuela, habla de la Concordia de Guayana. Se firmó el 20 de marzo de 1734, en Guayana, ante el gobernador Carlos de Sucre, por capuchinos, franciscanos de Píritu y jesuitas, para fijar el territorio de cada orden.',
        'Another source, a tricentennial review of the Upper Orinoco published by the Central University of Venezuela, speaks of the Concordia of Guayana. It was signed on 20 March 1734, in Guayana, before Governor Carlos de Sucre, by Capuchins, Píritu Franciscans and Jesuits, to fix each order’s territory.'),
  ('p','¿Son dos hechos o uno solo con dos fechas? No lo sabemos. Puede ser un reparto de hecho en 1732, firmado después en 1734. O puede ser un error de fecha en una de las fuentes. Mientras no se vea el documento, lo honesto es dar las dos y decir cuál cita cada una.',
        'Are these two events, or one with two dates? We do not know. It could be a de facto division in 1732, signed later in 1734. Or it could be a date error in one of the sources. Until the document is seen, the honest course is to give both and say who cites which.')]),
 dict(id='fm-caura',k='caura',t=('El Caura, entre dos versiones','The Caura, between two versions'),voz=('Parte cuatro. El Caura, entre dos versiones.','Part four. The Caura, between two versions.'),body=[
  ('p','Si el Caura era territorio franciscano, no calza bien con una frase de un estudio de la Universidad de Las Palmas de Gran Canaria. Según su autor, en 1750 los holandeses pasaron las riberas del Esequibo y lograron destruir las misiones capuchinas del Caura y del Cuyuní.',
        'If the Caura was Franciscan territory, it does not fit well with a sentence in a study from the University of Las Palmas de Gran Canaria. According to its author, in 1750 the Dutch crossed the banks of the Essequibo and managed to destroy the Capuchin missions of the Caura and the Cuyuní.'),
  ('fig','m1767'),
  ('p','Esa versión choca con dos cosas. Una, con el reparto, que daba el Caura a los franciscanos. Otra, con lo que contamos en la crónica anterior: el estudio de De Gruyter sobre el Cuyuní afirma que las fuentes holandesas no respaldan la idea de un ataque holandés en 1750. No sabemos cómo conciliar las dos, y no vamos a inventarlo.',
        'That version clashes with two things. One, the division, which gave the Caura to the Franciscans. The other, what we told in the previous chronicle: the De Gruyter study on the Cuyuní says Dutch sources do not support the idea of a Dutch attack in 1750. We do not know how to reconcile the two, and we will not invent it.'),
  ('p','Hay una posibilidad que no podemos probar: que el autor hable del Caura como se llamaba a veces toda una zona, y no del río exacto. Es una hipótesis nuestra y se queda en hipótesis. Lo que queda firme es que tres fuentes distintas ponen en el Caura a franciscanos, capuchinos y holandeses, cada una por su lado.',
        'There is one possibility we cannot prove: that the author uses “Caura” as the name sometimes given to a whole area, and not the exact river. That is our own hypothesis and it stays a hypothesis. What stands firm is that three different sources put Franciscans, Capuchins and Dutchmen on the Caura, each in its own way.'),
  ('p','El Caura era, en suma, un lugar que todos decían suyo.',
        'The Caura was, in short, a place everyone said was theirs.')]),
 dict(id='fm-bueno',k='bueno',t=('Fray Ramón Bueno y sus dos libros','Fray Ramón Bueno and his two books'),voz=('Parte cinco. Fray Ramón Bueno y sus dos libros.','Part five. Fray Ramón Bueno and his two books.'),body=[
  ('p','De Bueno sabemos poco, y lo poco viene de fichas. Una entrada de Wikipedia en español, que no pudimos contrastar con otra fuente, dice que llegó de España en 1785, que sirvió dieciocho años en la provincia de Guayana y que llevó un diario entre 1800 y 1804. Lo pondremos como dato por confirmar.',
        'We know little about Bueno, and the little comes from catalogue entries. A Spanish Wikipedia entry, which we could not check against another source, says he arrived from Spain in 1785, served eighteen years in the province of Guayana and kept a diary between 1800 and 1804. We give it as a fact to be confirmed.'),
  ('fig','m1775'),
  ('p','Lo que sí está en los catálogos son dos ediciones. La primera se titula «Apuntes sobre la Provincia Misionera de Orinoco e indígenas de su territorio, con algunas otras particularidades». Lleva fecha de 1804, la preparó Nicolás E. Navarro y la imprimió la Tipografía Americana de Caracas en 1933, con unas 164 páginas.',
        'What is in the catalogues is two editions. The first is titled “Apuntes sobre la Provincia Misionera de Orinoco e indígenas de su territorio, con algunas otras particularidades”. It is dated 1804, was prepared by Nicolás E. Navarro and printed by the Tipografía Americana of Caracas in 1933, with about 164 pages.'),
  ('p','La segunda es el «Tratado histórico y diario de Fray Ramón Bueno, OFM, sobre la Provincia de Guayana». Está en la edición de Lejarza junto a la «Conversión de Píritu» de Ruiz Blanco, en la Biblioteca de la Academia Nacional de la Historia, Fuentes para la Historia Colonial de Venezuela, volumen 78 (Caracas, 1965). Es la que cita el capítulo del IRD.',
        'The second is the “Tratado histórico y diario de Fray Ramón Bueno, OFM, sobre la Provincia de Guayana”. It is in Lejarza’s edition together with Ruiz Blanco’s “Conversión de Píritu”, in the Biblioteca de la Academia Nacional de la Historia, Fuentes para la Historia Colonial de Venezuela, volume 78 (Caracas, 1965). It is the one the IRD chapter cites.'),
  ('p','Nos queda una pregunta que no podemos cerrar desde aquí: si «Apuntes» y «Tratado» son el mismo texto con dos títulos, o dos obras distintas del mismo autor. Una fuente de segunda mano tampoco lo aclara. Hay que leer las dos ediciones.',
        'One question remains that we cannot close from here: whether the “Apuntes” and the “Tratado” are the same text under two titles, or two different works by the same author. A second-hand source does not settle it either. Both editions have to be read.')]),
 dict(id='fm-falta',k='falta',t=('Lo que falta','What is missing'),voz=('Parte seis. Lo que falta.','Part six. What is missing.'),body=[
  ('p','Esta crónica es más corta que las anteriores, y es a propósito. Sobre los capuchinos había mapas, informes y estudios abiertos. Sobre los franciscanos del Caura y sobre Bueno, lo que hemos podido ver con certeza cabe en pocas líneas.',
        'This chronicle is shorter than the previous ones, and that is deliberate. On the Capuchins there were maps, reports and open studies. On the Franciscans of the Caura and on Bueno, what we have been able to see with certainty fits in a few lines.'),
  ('p','Tenemos un reparto con dos fechas, una cifra de pueblos que viene de una sola fuente, una versión holandesa que choca con el reparto y un episodio de treinta arenacotos, que conocemos por una cita. Con eso se puede escribir una crónica honesta. No se puede escribir una crónica completa.',
        'We have a division with two dates, a figure for towns that comes from a single source, a Dutch version that clashes with the division and an episode of thirty Arenacotos known through a citation. With that one can write an honest chronicle. One cannot write a complete one.'),
  ('p','Lo que sigue es leer a Bueno de primera mano. Cuando se pueda, esta crónica se corregirá o se ampliará, y lo avisaremos.',
        'What comes next is to read Bueno first-hand. When that can be done, this chronicle will be corrected or extended, and we will say so.')]),
]
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Franciscano observante','Observant Franciscan','Fraile de la rama más estricta de la orden de San Francisco. Los de Píritu eran de esta rama.','Friar of the strictest branch of the Order of Saint Francis. The Píritu friars belonged to it.'),
 ('Concordia','Concordia','Acuerdo firmado entre las órdenes para repartirse el territorio. La de Guayana se fecha el 20 de marzo de 1734.','Agreement signed between the orders to divide the territory. The one of Guayana is dated 20 March 1734.'),
 ('Reducir','To reduce (to a mission)','En el lenguaje de la época, reunir a la población indígena en un pueblo de misión. Hoy se estudia con atención a sus costos humanos.','In the language of the period, to gather Indigenous people into a mission town. Today its human costs are studied closely.'),
 ('Diario','Diary','Libro de anotaciones diarias. Bueno llevó uno hacia 1800, según las fichas que vimos.','Book of daily notes. Bueno kept one around 1800, according to the entries we saw.'),
 ('Fuente de segunda mano','Second-hand source','Texto que cita a otro sin que lo hayamos visto nosotros. Lo decimos cada vez que ocurre.','A text that cites another one we have not seen ourselves. We say so every time it happens.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«Los franciscanos solo misionaban en la costa oriental».','Falso: según un estudio del Archivo Ibero-Americano, cruzaron el Orinoco y llegaron a la cuenca del Caura. El número de pueblos allí, unos treinta y ocho, sale de una sola fuente.','“The Franciscans only worked on the eastern coast.”','False: according to a study in the Archivo Ibero-Americano, they crossed the Orinoco and reached the Caura basin. The number of towns there, some thirty-eight, comes from a single source.'),
 ('«El reparto del Orinoco entre las órdenes es de una fecha segura».','Matiz: una fuente da 1732 y otra la Concordia del 20 de marzo de 1734. No sabemos si son dos hechos o uno.','“The division of the Orinoco among the orders has a settled date.”','Nuance: one source gives 1732 and another the Concordia of 20 March 1734. We do not know whether these are two events or one.'),
 ('«Se sabe con certeza qué pasó con los treinta arenacotos».','Matiz: un capítulo del IRD cita a Bueno (1965, p. 134) y dice que murieron todos menos uno. No pudimos leer el original, y el capítulo lo sitúa dentro del tema de las enfermedades.','“What happened to the thirty Arenacotos is known for certain.”','Nuance: an IRD chapter cites Bueno (1965, p. 134) and says all but one died. We could not read the original, and the chapter places it within the topic of disease.'),
 ('«Bueno escribió una sola obra».','Matiz: hay dos ediciones con títulos distintos, de 1933 y de 1965. Falta comprobar si son el mismo texto.','“Bueno wrote a single work.”','Nuance: there are two editions under different titles, from 1933 and 1965. It remains to be checked whether they are the same text.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1656','Empieza la misión franciscana de Píritu, en el oriente de Venezuela.','1656','The Franciscan mission of Píritu begins, in eastern Venezuela.'),
 ('1732','Un estudio de la UNIA sitúa aquí un reparto del territorio entre las órdenes.','1732','A UNIA study places a division of the territory among the orders here.'),
 ('20 de marzo de 1734','Concordia de Guayana ante el gobernador Sucre, según la UCV.','20 March 1734','Concordia of Guayana before Governor Sucre, according to the UCV.'),
 ('1750','Según un estudio de Las Palmas, los holandeses destruyen misiones del Caura y el Cuyuní. Otras fuentes no lo respaldan.','1750','According to a Las Palmas study, the Dutch destroy missions on the Caura and the Cuyuní. Other sources do not support it.'),
 ('1767','Expulsión de los jesuitas.','1767','Expulsion of the Jesuits.'),
 ('Hacia 1788','Veintiún años después, treinta arenacotos salen del Caura con Bueno, según el IRD.','Around 1788','Twenty-one years later, thirty Arenacotos leave the Caura with Bueno, according to the IRD.'),
 ('1800 a 1804','Años del diario de Bueno, según una ficha por confirmar.','1800 to 1804','Years of Bueno’s diary, according to an entry yet to be confirmed.'),
 ('1933','Se imprimen los «Apuntes», edición de Navarro.','1933','The “Apuntes” are printed, edited by Navarro.'),
 ('1965','«Tratado histórico y diario», edición de Lejarza, volumen 78 de las Fuentes.','1965','“Tratado histórico y diario”, Lejarza’s edition, volume 78 of the Fuentes.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 '«Alto Orinoco. Una retrospectiva tricentenaria». Universidad Central de Venezuela (saber.ucv.ve), sobre la Concordia de Guayana de 1734.',
 'Reja, José Ventura, y Fistel, Lutecia J. Estudio sobre la Guayana (Universidad Internacional de Andalucía), sobre el reparto de 1732.',
 'Abaurre y Longas. Artículo sobre las misiones en Venezuela. Archivo Ibero-Americano (revistas.iea.es, artículo 1367), sobre Píritu y el Caura.',
 '«Colonización canaria en la Guayana venezolana en la segunda mitad del siglo XVIII». Universidad de Las Palmas de Gran Canaria (mdc.ulpgc.es).',
 'Artículo sobre el régimen de misiones en Venezuela, Revista Rodlez (UNELLEZ), con la fecha «Orinoco y Caura, 1734».',
 '«Caminos cruzados. Enfermedades y despoblamiento: el Orinoco Medio entre los siglos XVI y XVII». IRD Éditions (books.openedition.org/irdeditions/18962). Visto solo en un extracto de búsqueda.',
 'Bueno, fray Ramón. Apuntes sobre la Provincia Misionera de Orinoco (ed. Nicolás E. Navarro, Tipografía Americana, Caracas, 1933). Datos de catálogo.',
 'Bueno, fray Ramón. Tratado histórico y diario sobre la Provincia de Guayana, en la edición de Lejarza con Ruiz Blanco, Conversión de Píritu. Academia Nacional de la Historia, Fuentes para la Historia Colonial de Venezuela, vol. 78 (Caracas, 1965). Datos de catálogo.',
 'Wikipedia en español, «Música indígena (Venezuela)», para la biografía básica de Bueno. Fuente débil, por confirmar.',
 'Mapas de Jan de Laet (1630), Robert de Vaugondy y Delamarche (hacia 1767) y Cruz Cano y Olmedilla (1775). Bibliotecas del Smithsonian, atlas de la comisión de límites de Venezuela (1897), SIL-39088007383680_0061, _0077 y _0115.']
FUENTES_EN=[
 '“Alto Orinoco. Una retrospectiva tricentenaria”. Central University of Venezuela (saber.ucv.ve), on the Concordia of Guayana of 1734.',
 'Reja, José Ventura, and Fistel, Lutecia J. Study on Guayana (International University of Andalusia), on the 1732 division.',
 'Abaurre y Longas. Article on the missions in Venezuela. Archivo Ibero-Americano (revistas.iea.es, article 1367), on Píritu and the Caura.',
 '“Colonización canaria en la Guayana venezolana en la segunda mitad del siglo XVIII”. University of Las Palmas de Gran Canaria (mdc.ulpgc.es).',
 'Article on the mission system in Venezuela, Revista Rodlez (UNELLEZ), with the date “Orinoco y Caura, 1734”.',
 '“Caminos cruzados. Enfermedades y despoblamiento: el Orinoco Medio entre los siglos XVI y XVII”. IRD Éditions (books.openedition.org/irdeditions/18962). Seen only in a search extract.',
 'Bueno, fray Ramón. Apuntes sobre la Provincia Misionera de Orinoco (ed. Nicolás E. Navarro, Tipografía Americana, Caracas, 1933). Catalogue data.',
 'Bueno, fray Ramón. Tratado histórico y diario sobre la Provincia de Guayana, in Lejarza’s edition with Ruiz Blanco, Conversión de Píritu. Academia Nacional de la Historia, Fuentes para la Historia Colonial de Venezuela, vol. 78 (Caracas, 1965). Catalogue data.',
 'Spanish Wikipedia, “Música indígena (Venezuela)”, for Bueno’s basic biography. Weak source, to be confirmed.',
 'Maps by Jan de Laet (1630), Robert de Vaugondy and Delamarche (around 1767) and Cruz Cano y Olmedilla (1775). Smithsonian Libraries, atlas of the Venezuelan boundary commission (1897), SIL-39088007383680_0061, _0077 and _0115.']
FICHA=dict(
 es=dict(titulo='Franciscanos de Píritu en el Caura',sub='Datos básicos',pie='Las fechas y cifras proceden de las fuentes citadas al final; donde discrepan o no se pudieron contrastar, el texto lo dice.',filas=[
   ('Orden','Franciscanos observantes, misión de Píritu'),('Inicio de la misión','1656, oriente de Venezuela'),
   ('Reparto del Orinoco','1732 (UNIA) o Concordia del 20 de marzo de 1734 (UCV)'),('Zona asignada','De Angostura a la boca del Cuchivero, con fondo hacia el Amazonas'),
   ('Pueblos en el Caura','Unos 38, según una sola fuente'),('Autor central','Fray Ramón Bueno, OFM'),
   ('Ediciones de Bueno','1933 (Navarro) y 1965 (Lejarza)'),('Episodio citado','Treinta arenacotos, hacia 1788, vía IRD'),('Serie','El Orinoco de los misioneros, Crónica 7')]),
 en=dict(titulo='Píritu Franciscans on the Caura',sub='Basic facts',pie='Dates and figures come from the sources listed at the end; where they differ or could not be checked, the text says so.',filas=[
   ('Order','Observant Franciscans, Píritu mission'),('Start of the mission','1656, eastern Venezuela'),
   ('Division of the Orinoco','1732 (UNIA) or Concordia of 20 March 1734 (UCV)'),('Assigned area','From Angostura to the mouth of the Cuchivero, with depth towards the Amazon'),
   ('Towns on the Caura','Some 38, according to a single source'),('Central author','Fray Ramón Bueno, OFM'),
   ('Editions of Bueno','1933 (Navarro) and 1965 (Lejarza)'),('Episode cited','Thirty Arenacotos, around 1788, via IRD'),('Series','The Orinoco of the Missionaries, Chronicle 7')]))
