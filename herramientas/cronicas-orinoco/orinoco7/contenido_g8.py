# -*- coding: utf-8 -*-
import os
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/limites/'
SI=' Bibliotecas del Smithsonian, atlas de la comisión de límites de Venezuela (1897), «Sin copyright, Estados Unidos». Recortado.'
SIE=' Smithsonian Libraries, atlas of the Venezuelan boundary commission (1897), “No copyright, United States”. Cropped.'
FIG={
 'bajo':dict(u=H+'mapa-gumilla-1741-detalle.webp',w=1384,h=1014,mx=700,
   alt=('Mapa grabado con el título «Mapa de la Provincia y Missiones de la Compañía de Jhs del Nuevo Reyno de Granada». Muestra el Orinoco y sus afluentes, con pequeñas cruces y rótulos en las misiones.','Engraved map titled “Map of the Province and Missions of the Society of Jesus of the New Kingdom of Granada”. It shows the Orinoco and its tributaries, with small crosses and labels at the missions.'),
   cap=('Detalle del mapa de las misiones jesuitas del Orinoco, publicado por el padre José Gumilla en Madrid, 1741. Es el mapa que tenían a la vista los comisarios de la expedición, trece años antes de zarpar.'+SI,
        'Detail of the map of the Jesuit missions of the Orinoco, published by Father José Gumilla in Madrid, 1741. It is the kind of map the expedition commissioners had before them, thirteen years before they sailed.'+SIE)),
 'danville':dict(u=H+'mapa-danville-1748.webp',w=1441,h=1584,mx=520,
   alt=('Parte de un mapa francés de América del Sur con las costas del Caribe arriba, un recuadro de líneas de colores en la Guayana y un interior casi sin nombres.','Part of a French map of South America with the Caribbean coasts at the top, a box of coloured lines in Guiana and an interior almost without names.'),
   cap=('Parte del mapa de América del Sur de J. B. d’Anville, París, 1748. Es la geografía de la época: la costa se conocía, el interior casi no. Muestra las pretensiones de su tiempo, no las fronteras de hoy.'+SI,
        'Part of the map of South America by J. B. d’Anville, Paris, 1748. It is the geography of the time: the coast was known, the interior barely. It shows the claims of its day, not today’s borders.'+SIE)),
 'hartsinck':dict(u=H+'mapa-hartsinck-1770.webp',w=1441,h=1584,mx=560,
   alt=('Mapa holandés titulado «Caart van Guiana» con la costa dibujada con detalle, una brújula arriba a la derecha y el interior casi vacío.','Dutch map titled “Caart van Guiana” with the coast drawn in detail, a compass at the top right and the interior almost empty.'),
   cap=('«Caart van Guiana», de J. J. Hartsinck, Ámsterdam, 1770. La misma región vista desde el lado holandés, nueve años después de que se disolviera la expedición. Muestra las pretensiones de su época.'+SI,
        '“Caart van Guiana”, by J. J. Hartsinck, Amsterdam, 1770. The same region seen from the Dutch side, nine years after the expedition was dissolved. It shows the claims of its time.'+SIE)),
}
KICKER=('El Orinoco de los misioneros · Crónica 8','The Orinoco of the Missionaries · Chronicle 8')
DEK=('Murió a los veintisiete años, en una misión capuchina del Caroní, y lo enterraron bajo un naranjo. Era el botánico sueco que Linneo envió a la Expedición de Límites. Esta crónica cuenta qué fue esa expedición, quiénes murieron en ella, qué logró y por qué todavía se discute su balance.',
     'He died at twenty-seven, in a Capuchin mission on the Caroní, and was buried under an orange tree. He was the Swedish botanist Linnaeus sent to the Boundary Expedition. This chronicle tells what that expedition was, who died in it, what it achieved and why its record is still debated.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('El Tratado de Madrid (1750) repartió entre España y Portugal el sur del continente. Para marcar la frontera en el norte, España envió al Orinoco una expedición dirigida por José de Iturriaga.',
  'The Treaty of Madrid (1750) divided the south of the continent between Spain and Portugal. To mark the border in the north, Spain sent an expedition to the Orinoco led by José de Iturriaga.'),
 ('Zarpó de Cumaná en 1754 y llegó a Santo Tomé en 1755 con la mitad del convoy perdida. Las fiebres mataron a varios comisarios, y entre ellos al botánico sueco Pehr Löfling, en 1756.',
  'It sailed from Cumaná in 1754 and reached Santo Tomé in 1755 with half the convoy lost. Fevers killed several commissioners, among them the Swedish botanist Pehr Löfling, in 1756.'),
 ('La frontera nunca se marcó. Pero los historiadores no coinciden en el balance: uno habla de frustración, otro de logros, otro de una cooperación inesperada con los pueblos indígenas del Alto Orinoco.',
  'The border was never marked. But historians do not agree on the balance: one speaks of frustration, another of achievements, another of an unexpected cooperation with the Indigenous peoples of the Upper Orinoco.'),
 ('En 1761 el Tratado del Prado anuló el de 1750 y la expedición se disolvió.',
  'In 1761 the Treaty of El Pardo annulled the 1750 treaty and the expedition was dissolved.')]
SEC=[
 dict(id='fm-naranjo',k='naranjo',t=('Un botánico bajo un naranjo','A botanist under an orange tree'),voz=('Parte uno. Un botánico bajo un naranjo.','Part one. A botanist under an orange tree.'),body=[
  ('p','El 22 de febrero de 1756 murió en el Orinoco un joven sueco llamado Pehr Löfling. Tenía veintisiete años. Murió en la misión de San Antonio del Caroní, y según un artículo de la Sociedad Linneana de Suecia lo enterraron bajo un naranjo.',
        'On 22 February 1756 a young Swede named Pehr Löfling died on the Orinoco. He was twenty-seven. He died at the mission of San Antonio del Caroní, and according to an article by the Swedish Linnaean Society he was buried under an orange tree.'),
  ('p','Löfling había estudiado en Uppsala con Carlos Linneo. Cuando el embajador de España pidió a Linneo un botánico para las colonias, el maestro nombró de inmediato a Löfling. Llegó a España en 1751 para aprender el idioma, y en febrero de 1754 se embarcó hacia Sudamérica.',
        'Löfling had studied at Uppsala under Carl Linnaeus. When the Spanish ambassador asked Linnaeus for a botanist for the colonies, the master at once named Löfling. He reached Spain in 1751 to learn the language, and in February 1754 he embarked for South America.'),
  ('p','Linneo recibió la noticia de su muerte con un dolor que dejó por escrito. Para él, Löfling era el mejor y el más amado de sus discípulos. Los manuscritos del joven se conservaron gracias a sus dos ayudantes, y Linneo los publicó en Estocolmo en 1758, con el título «Iter hispanicum».',
        'Linnaeus received the news of his death with a grief he put in writing. To him, Löfling was the best and most beloved of his disciples. The young man’s manuscripts were preserved by his two assistants, and Linnaeus published them in Stockholm in 1758, under the title “Iter hispanicum”.'),
  ('p','¿Qué hacía un botánico sueco en una misión capuchina del Caroní? Había llegado con una expedición que ya conocemos: la de Límites. Para contarla hay que volver a 1750.',
        'What was a Swedish botanist doing at a Capuchin mission on the Caroní? He had come with an expedition we are about to meet: the Boundary Expedition. To tell it we must go back to 1750.')]),
 dict(id='fm-tratado',k='tratado',t=('El Tratado de Madrid y la expedición del norte','The Treaty of Madrid and the northern expedition'),voz=('Parte dos. El Tratado de Madrid y la expedición del norte.','Part two. The Treaty of Madrid and the northern expedition.'),body=[
  ('p','El 13 de enero de 1750, España y Portugal firmaron en Madrid un tratado de límites. Según un estudio publicado en Quito, su idea central era repartir Sudamérica en áreas de influencia: el Amazonas para Portugal y el Río de la Plata para España.',
        'On 13 January 1750, Spain and Portugal signed a boundary treaty in Madrid. According to a study published in Quito, its central idea was to divide South America into areas of influence: the Amazon for Portugal and the River Plate for Spain.'),
  ('p','Había que marcar la línea sobre el terreno. Se organizaron dos expediciones, una del sur, que acabó en la guerra guaranítica, y una del norte, para las cuencas del Orinoco y el Amazonas. La del norte quedó a cargo de José de Iturriaga.',
        'The line had to be marked on the ground. Two expeditions were organised, one in the south, which ended in the Guaraní War, and one in the north, for the Orinoco and Amazon basins. The northern one was put under José de Iturriaga.'),
  ('fig','bajo'),
  ('p','Iturriaga nació en Azpeitia, en 1699, y murió en Pampatar en 1767. Había sido director de la Real Compañía Guipuzcoana de Caracas, y por esa experiencia lo nombraron comisario. Con él iba un grupo de especialistas: comisarios, cosmógrafos, un astrónomo jesuita, médicos botánicos, dibujantes y el propio Löfling.',
        'Iturriaga was born in Azpeitia, in 1699, and died at Pampatar in 1767. He had been director of the Royal Guipuzcoan Company of Caracas, and that experience got him the post of commissioner. With him went a group of specialists: commissioners, cosmographers, a Jesuit astronomer, physician-botanists, draughtsmen and Löfling himself.'),
  ('p','Un historiador venezolano, Miguel Ángel Perera, la llama la primera empresa científica del siglo XVIII completamente española en su origen y organización. Es un dato que conviene tener presente: no era una aventura privada, era una operación del Estado.',
        'A Venezuelan historian, Miguel Ángel Perera, calls it the first entirely Spanish scientific enterprise of the eighteenth century in its origin and organisation. It is worth keeping in mind: it was not a private adventure, it was an operation of the state.')]),
 dict(id='fm-viaje',k='viaje',t=('Un convoy que llega a la mitad','A convoy that arrives half-lost'),voz=('Parte tres. Un convoy que llega a la mitad.','Part three. A convoy that arrives half-lost.'),body=[
  ('p','La expedición zarpó de Cumaná el 6 de agosto de 1754, con quince embarcaciones: una balandra, dos goletas y doce lanchas. Iturriaga salió de Cumaná hacia Trinidad el 22 de abril de 1755. Él y Solano llegaron a Santo Tomé el 22 de junio de 1755, con la mitad del convoy perdida.',
        'The expedition sailed from Cumaná on 6 August 1754, with fifteen vessels: one sloop, two schooners and twelve launches. Iturriaga left Cumaná for Trinidad on 22 April 1755. He and Solano reached Santo Tomé on 22 June 1755, with half the convoy lost.'),
  ('p','Fue el principio de un ciclo de muertes. Según Perera, el astrónomo jesuita Francisco Javier Haller murió de fiebres en junio de 1755. Juan Sánchez Galán, cosmógrafo, murió de fiebres en Atures en noviembre de 1755. Antonio de Urrutia y Francisco Guillén murieron de fiebres en la misión capuchina del Caroní, en fechas que el artículo no precisa.',
        'It was the start of a cycle of deaths. According to Perera, the Jesuit astronomer Francisco Javier Haller died of fevers in June 1755. Juan Sánchez Galán, cosmographer, died of fevers at Atures in November 1755. Antonio de Urrutia and Francisco Guillén died of fevers at the Capuchin mission on the Caroní, on dates the article does not give.'),
  ('p','Löfling murió en febrero de 1756. Su itinerario, según el artículo sueco, pasó por Barcelona y las misiones franciscanas de Píritu, de las que hablamos en la crónica anterior. En abril de 1755 subió al Orinoco hasta Moitaco, y de allí bajó al Caroní. Allí murió.',
        'Löfling died in February 1756. His route, according to the Swedish article, went through Barcelona and the Franciscan missions of Píritu, which we covered in the previous chronicle. In April 1755 he went up the Orinoco to Moitaco, and from there down to the Caroní. There he died.'),
  ('p','San Antonio del Caroní es una misión de los capuchinos catalanes. En la Crónica 6 vimos que Taricura la destruyó en 1735, de modo que veinte años después ya estaba otra vez en pie. Ninguna fuente que vimos une las dos historias; las junta el calendario, no los documentos.',
        'San Antonio del Caroní is a mission of the Catalan Capuchins. In Chronicle 6 we saw that Taricura destroyed it in 1735, so twenty years later it was standing again. No source we saw links the two stories; the calendar joins them, not the documents.')]),
 dict(id='fm-raudales',k='raudales',t=('Los raudales y la paz de Solano','The rapids and Solano’s peace'),voz=('Parte cuatro. Los raudales y la paz de Solano.','Part four. The rapids and Solano’s peace.'),body=[
  ('p','Mientras algunos morían en la costa, José Solano subía. Según un estudio del antropólogo John Frechione, Solano llegó a la misión jesuita de Atures en febrero de 1756. Los jesuitas de Atures y Carichana le advirtieron que los raudales eran peligrosos y que los indios eran guerreros.',
        'While some died on the coast, José Solano went upriver. According to a study by the anthropologist John Frechione, Solano reached the Jesuit mission of Atures in February 1756. The Jesuits at Atures and Carichana warned him that the rapids were dangerous and that the Indians were warlike.'),
  ('p','Los indios de Atures no querían cruzar los raudales con un europeo. Solano los convenció con el pretexto de una cacería. Unos doscientos indígenas pasaron con él el raudal en tres días y medio, y llegaron arriba el 28 de marzo de 1756. Perera da la misma fecha para el paso.',
        'The Atures Indians would not cross the rapids with a European. Solano persuaded them with the pretext of a hunt. About two hundred Indigenous people crossed the rapids with him in three and a half days, and reached the top on 28 March 1756. Perera gives the same date for the crossing.'),
  ('fig','danville'),
  ('p','En 1758 fundó San Fernando de Atabapo. Frechione cuenta que, en Maracoa, Solano hizo la paz con los guaypunavis de su jefe Cruzero, y que lo nombró gobernador del nuevo pueblo. Según el autor, a Cruzero lo movían más las amenazas de otros grupos que el miedo a los españoles. En mayo de 1758, Cruzero fue hecho vasallo.',
        'In 1758 he founded San Fernando de Atabapo. Frechione tells that, at Maracoa, Solano made peace with the Guaypunavis of their chief Cruzero, and named him governor of the new town. According to the author, Cruzero was driven more by threats from other groups than by fear of the Spaniards. In May 1758, Cruzero was made a vassal.'),
  ('p','La tesis de Frechione es que en el Alto Orinoco y el Río Negro las relaciones con los pueblos indígenas fueron pacíficas y de cooperación, a diferencia de las hostiles del Orinoco Medio y Bajo. Lo explica por el interés español en ganar aliados, el caos de las rivalidades europeas, el deseo de paz de los indígenas frente a los esclavistas y la diplomacia de Solano, que entraba a los pueblos con grupos pequeños.',
        'Frechione’s thesis is that in the Upper Orinoco and the Río Negro relations with Indigenous peoples were peaceful and cooperative, unlike the hostile ones of the Middle and Lower Orinoco. He explains it by Spain’s interest in winning allies, the chaos of European rivalries, the Indigenous wish for peace against slavers, and Solano’s diplomacy, which entered villages with small groups.')]),
 dict(id='fm-otra',k='otra',t=('La otra cara: los caribes del Caura','The other side: the Caribs of the Caura'),voz=('Parte cinco. La otra cara: los caribes del Caura.','Part five. The other side: the Caribs of the Caura.'),body=[
  ('p','La misma fuente trae una cara menos amable, y no se la puede dejar fuera. Frechione anota que en octubre de 1758 una fuerza española marchó contra los caribes del Alto Caura y, según se informa, tomó unos ochocientos prisioneros. Es el mismo Caura de la crónica anterior.',
        'The same source carries a less kind face, and it cannot be left out. Frechione notes that in October 1758 a Spanish force marched against the Caribs of the Upper Caura and, it is reported, took about eight hundred prisoners. It is the same Caura as in the previous chronicle.'),
  ('p','Un artículo de la Revista de Indias, del CSIC, resume el mismo período de otro modo. Dice que los años de Iturriaga en el Orinoco se dedicaron a estabilizar la conquista y a reducir de una vez a los caribes rebeldes. Y añade que, frente a esa ofensiva, buena parte de los caribes del Orinoco Medio se desplazaron hacia los ríos Branco y Esequibo.',
        'An article in the Revista de Indias, from the CSIC, sums up the same period differently. It says Iturriaga’s years on the Orinoco were spent stabilising the conquest and reducing the rebel Caribs once and for all. And it adds that, facing that offensive, a good part of the Caribs of the Middle Orinoco moved towards the Branco and Essequibo rivers.'),
  ('p','Son dos lecturas del mismo mundo. En la del Alto Orinoco, la expedición negocia. En la del Orinoco Medio, la expedición reduce y empuja. No se contradicen del todo: son regiones distintas, con pueblos distintos y comisarios distintos. Pero juntas muestran que no se puede resumir la expedición con una sola palabra.',
        'They are two readings of the same world. In the Upper Orinoco one, the expedition negotiates. In the Middle Orinoco one, the expedition reduces and pushes. They do not wholly contradict each other: these are different regions, with different peoples and different commissioners. But together they show the expedition cannot be summed up in a single word.'),
  ('p','Tampoco tenemos aquí las voces de los caribes, y es una ausencia que hay que decir. Todo lo que sabemos del octubre de 1758 viene de informes españoles, leídos hoy por historiadores.',
        'Nor do we have the voices of the Caribs here, and that absence has to be stated. Everything we know of October 1758 comes from Spanish reports, read today by historians.')]),
 dict(id='fm-balance',k='balance',t=('El balance: fracaso, logro o las dos cosas','The balance: failure, achievement or both'),voz=('Parte seis. El balance: fracaso, logro o las dos cosas.','Part six. The balance: failure, achievement or both.'),body=[
  ('fig','hartsinck'),
  ('p','La frontera con Portugal nunca se marcó. Los portugueses llegaron a Mariua, en el Río Negro, y los comisarios españoles tardaron en encontrarse con ellos. Carlos III subió al trono el 9 de diciembre de 1759, denunció el Tratado de Madrid y paralizó la expedición. El 12 de febrero de 1761, el Tratado del Prado anuló el de 1750.',
        'The border with Portugal was never marked. The Portuguese reached Mariua, on the Río Negro, and the Spanish commissioners were slow to meet them. Charles III came to the throne on 9 December 1759, denounced the Treaty of Madrid and halted the expedition. On 12 February 1761, the Treaty of El Pardo annulled the 1750 one.'),
  ('p','El historiador Aureo Yépez Castillo escribió en 1982 que la expedición pudo llamarse, en vez de «de Límites», de «Exploración y Frustración»: de exploración porque exploró, de frustración porque no fijó ningún límite. Es un balance duro, y tiene su razón.',
        'The historian Aureo Yépez Castillo wrote in 1982 that the expedition could have been called, instead of “of Boundaries”, one of “Exploration and Frustration”: of exploration because it explored, of frustration because it fixed no boundary. It is a hard verdict, and it has its reason.'),
  ('p','Perera, en cambio, habla de logros. Sostiene que la expedición cambió la valoración estratégica de la Guayana española, empezó una modernización colonial tardía, ayudó a preservar parte de la integridad territorial frente a las pretensiones portuguesas y frenó el tráfico de esclavos indígenas hacia el Amazonas. Reconoce, eso sí, omisiones, infortunios y choques personales.',
        'Perera, on the other hand, speaks of achievements. He argues that the expedition changed the strategic valuation of Spanish Guayana, began a late colonial modernisation, helped preserve part of the territorial integrity against Portuguese claims and stopped the traffic in Indigenous slaves towards the Amazon. He does admit omissions, misfortunes and personal clashes.'),
  ('p','Y para los jesuitas fue el principio del fin. El resumen de un estudio del jesuita José del Rey Fajardo habla del retiro de los jesuitas de las zonas fronterizas con Brasil, a petición del ministro Pombal, y de un enfrentamiento entre jesuitas y capuchinos que terminó con su presencia allí y con su expulsión. No pudimos abrir el texto completo, así que damos solo lo que dice el resumen.',
        'And for the Jesuits it was the beginning of the end. The abstract of a study by the Jesuit José del Rey Fajardo speaks of the withdrawal of the Jesuits from the zones bordering Brazil, at the request of the minister Pombal, and of a confrontation between Jesuits and Capuchins that ended their presence there and their final expulsion. We could not open the full text, so we give only what the abstract says.'),
  ('p','Tres historiadores, tres balances. Quizá la expedición fue las tres cosas: frustración para la frontera, logro para el Estado y una enorme carga humana para los pueblos y para sus propios hombres, muchos de los cuales no volvieron.',
        'Three historians, three verdicts. Perhaps the expedition was all three: frustration for the border, achievement for the state and an enormous human burden for the peoples and for its own men, many of whom did not return.')]),
]
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Comisario','Commissioner','Funcionario encargado de fijar la frontera. Iturriaga fue el primero de los comisarios españoles.','Official charged with fixing the border. Iturriaga was the first of the Spanish commissioners.'),
 ('Raudal','Rapids','Tramo del río con rocas y desniveles, difícil de navegar. Los de Atures y Maipures frenaban el paso hacia el Alto Orinoco.','Stretch of river with rocks and drops, hard to navigate. The Atures and Maipures rapids blocked the way to the Upper Orinoco.'),
 ('Cosmógrafo','Cosmographer','Especialista que mide posiciones y dibuja mapas. La expedición llevó varios.','Specialist who measures positions and draws maps. The expedition carried several.'),
 ('Tratado del Prado','Treaty of El Pardo','Acuerdo de 1761 que anuló el Tratado de Madrid de 1750.','Agreement of 1761 that annulled the Treaty of Madrid of 1750.'),
 ('Iter hispanicum','Iter hispanicum','Obra póstuma de Löfling con sus notas de España y Venezuela, publicada por Linneo en 1758.','Posthumous work by Löfling with his notes from Spain and Venezuela, published by Linnaeus in 1758.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«La Expedición de Límites fijó la frontera con Portugal».','Falso: la demarcación nunca se llevó a cabo. En 1761 el Tratado del Prado anuló el de 1750.','“The Boundary Expedition fixed the border with Portugal.”','False: the demarcation was never carried out. In 1761 the Treaty of El Pardo annulled the 1750 one.'),
 ('«Löfling murió en una misión jesuita».','Falso: murió el 22 de febrero de 1756 en la misión de San Antonio del Caroní, que era capuchina. Iba con la expedición, y un jesuita, Haller, murió antes de fiebres.','“Löfling died at a Jesuit mission.”','False: he died on 22 February 1756 at the mission of San Antonio del Caroní, which was Capuchin. He went with the expedition, and a Jesuit, Haller, had died earlier of fevers.'),
 ('«Los historiadores están de acuerdo en el balance de la expedición».','Falso: Yépez habla de frustración, Perera de logros y Frechione de cooperación en el Alto Orinoco. Cada uno mira una cosa distinta.','“Historians agree on the expedition’s record.”','False: Yépez speaks of frustration, Perera of achievements and Frechione of cooperation in the Upper Orinoco. Each looks at something different.'),
 ('«Con los pueblos indígenas todo fue paz».','Matiz: según Frechione, en el Alto Orinoco hubo cooperación. Pero él mismo anota una fuerza contra los caribes del Alto Caura en 1758, con unos 800 prisioneros según los informes, y otro estudio habla de caribes desplazados hacia el Branco y el Esequibo.','“It was all peace with the Indigenous peoples.”','Nuance: according to Frechione, there was cooperation in the Upper Orinoco. But he himself notes a force against the Caribs of the Upper Caura in 1758, with about 800 prisoners according to reports, and another study speaks of Caribs displaced towards the Branco and Essequibo.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('13 de enero de 1750','España y Portugal firman el Tratado de Madrid.','13 January 1750','Spain and Portugal sign the Treaty of Madrid.'),
 ('6 de agosto de 1754','La expedición zarpa de Cumaná con quince embarcaciones.','6 August 1754','The expedition sails from Cumaná with fifteen vessels.'),
 ('22 de junio de 1755','Iturriaga y Solano llegan a Santo Tomé con la mitad del convoy perdida.','22 June 1755','Iturriaga and Solano reach Santo Tomé with half the convoy lost.'),
 ('22 de febrero de 1756','Muere Pehr Löfling en San Antonio del Caroní.','22 February 1756','Pehr Löfling dies at San Antonio del Caroní.'),
 ('28 de marzo de 1756','Solano pasa los raudales de Atures con unos 200 indígenas.','28 March 1756','Solano passes the Atures rapids with about 200 Indigenous people.'),
 ('1758','Se fundan Maipures, San Fernando de Atabapo y Santa Bárbara. En octubre, fuerza contra los caribes del Alto Caura.','1758','Maipures, San Fernando de Atabapo and Santa Bárbara are founded. In October, a force against the Caribs of the Upper Caura.'),
 ('9 de diciembre de 1759','Carlos III sube al trono y denuncia el Tratado de Madrid.','9 December 1759','Charles III takes the throne and denounces the Treaty of Madrid.'),
 ('12 de febrero de 1761','El Tratado del Prado anula el de 1750; la expedición se disuelve.','12 February 1761','The Treaty of El Pardo annuls the 1750 one; the expedition is dissolved.'),
 ('1767','Expulsión de los jesuitas.','1767','Expulsion of the Jesuits.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Perera, Miguel Ángel. «La expedición de límites de 1750 en la Guayana española: los logros de una tarea que nunca comenzó». Dialnet (dialnet.unirioja.es, artículo 5764614).',
 'Yépez Castillo, Aureo. «Guayana en función del Tratado de Límites de 1750 y de la Expedición Iturriaga». Boletín de la Academia Nacional de la Historia, Caracas, 1982, vol. 65, n.º 258.',
 'Frechione, John. «From Conflict to Cooperation: Spanish-Amerindian Relations on the Orinoco River, 1531-1760». Antropológica, Caracas, 1999, n.º 90.',
 'Medina Rubio, Eduardo. «Pehr Loefling, un botánico que viajó por Cumaná y la Guayana (1754-1756)». Universidad Central de Venezuela (rilzea.cialc.unam.mx).',
 '«Don Pedro, saknad i paradiset» (2006). Svenska Linnésällskapets årsskrift, Universidad de Lund (lup.lub.lu.se), resumen.',
 'Pehr Löfling. Wikipedia (en inglés), para datos biográficos básicos.',
 'Lucena Giraldo, Manuel. Estudio sobre las expediciones de límites. Universidad Andina Simón Bolívar, Quito (repositorio.uasb.edu.ec).',
 'Revista de Indias (CSIC), artículo 1119, sobre los caribes del Orinoco Medio y la expedición de Iturriaga.',
 'Del Rey Fajardo, José, S.J. «El Tratado de Límites de 1750 y el ocaso de la acción jesuítica en la Orinoquia». IHS. Antiguos jesuitas en Iberoamérica, 2014. Solo el resumen.',
 'José Iturriaga y Aguirre. Biografías y Vidas (biografiasyvidas.com).',
 'Mapas de Gumilla (1741), d’Anville (1748) y Hartsinck (1770). Bibliotecas del Smithsonian, atlas de la comisión de límites de Venezuela (1897), SIL-39088007383680_0127, _0095 y _0123.']
FUENTES_EN=[
 'Perera, Miguel Ángel. “La expedición de límites de 1750 en la Guayana española: los logros de una tarea que nunca comenzó”. Dialnet (dialnet.unirioja.es, article 5764614).',
 'Yépez Castillo, Aureo. “Guayana en función del Tratado de Límites de 1750 y de la Expedición Iturriaga”. Boletín de la Academia Nacional de la Historia, Caracas, 1982, vol. 65, no. 258.',
 'Frechione, John. “From Conflict to Cooperation: Spanish-Amerindian Relations on the Orinoco River, 1531-1760”. Antropológica, Caracas, 1999, no. 90.',
 'Medina Rubio, Eduardo. “Pehr Loefling, un botánico que viajó por Cumaná y la Guayana (1754-1756)”. Central University of Venezuela (rilzea.cialc.unam.mx).',
 '“Don Pedro, saknad i paradiset” (2006). Svenska Linnésällskapets årsskrift, Lund University (lup.lub.lu.se), abstract.',
 'Pehr Löfling. Wikipedia (English), for basic biographical data.',
 'Lucena Giraldo, Manuel. Study on the boundary expeditions. Universidad Andina Simón Bolívar, Quito (repositorio.uasb.edu.ec).',
 'Revista de Indias (CSIC), article 1119, on the Caribs of the Middle Orinoco and Iturriaga’s expedition.',
 'Del Rey Fajardo, José, S.J. “El Tratado de Límites de 1750 y el ocaso de la acción jesuítica en la Orinoquia”. IHS. Antiguos jesuitas en Iberoamérica, 2014. Abstract only.',
 'José Iturriaga y Aguirre. Biografías y Vidas (biografiasyvidas.com).',
 'Maps by Gumilla (1741), d’Anville (1748) and Hartsinck (1770). Smithsonian Libraries, atlas of the Venezuelan boundary commission (1897), SIL-39088007383680_0127, _0095 and _0123.']
FICHA=dict(
 es=dict(titulo='Expedición de Límites del Orinoco',sub='Datos básicos',pie='Las fechas y cifras proceden de las fuentes citadas al final; donde discrepan o no se pudieron contrastar, el texto lo dice.',filas=[
   ('Tratado que la motivó','Tratado de Madrid, 13 de enero de 1750'),('Jefe','José de Iturriaga (nacido en Azpeitia, 1699; muerto en Pampatar, 1767)'),
   ('Salida','Cumaná, 6 de agosto de 1754'),('Llegada a Santo Tomé','22 de junio de 1755, con la mitad del convoy perdida'),
   ('Botánico','Pehr Löfling, discípulo de Linneo (1729-1756)'),('Paso de los raudales de Atures','28 de marzo de 1756, con Solano'),
   ('Fin','Tratado del Prado, 12 de febrero de 1761'),('Resultado de la demarcación','Nunca se llevó a cabo'),('Serie','El Orinoco de los misioneros, Crónica 8')]),
 en=dict(titulo='Orinoco Boundary Expedition',sub='Basic facts',pie='Dates and figures come from the sources listed at the end; where they differ or could not be checked, the text says so.',filas=[
   ('Treaty behind it','Treaty of Madrid, 13 January 1750'),('Leader','José de Iturriaga (nacido en Azpeitia, 1699; muerto en Pampatar, 1767)'),
   ('Departure','Cumaná, 6 August 1754'),('Arrival at Santo Tomé','22 June 1755, with half the convoy lost'),
   ('Botanist','Pehr Löfling, disciple of Linnaeus (1729-1756)'),('Passage of the Atures rapids','28 March 1756, with Solano'),
   ('End','Treaty of El Pardo, 12 February 1761'),('Result of the demarcation','Never carried out'),('Series','The Orinoco of the Missionaries, Chronicle 8')]))
