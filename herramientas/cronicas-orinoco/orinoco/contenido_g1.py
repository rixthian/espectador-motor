# -*- coding: utf-8 -*-
# Crónica 1 · El Orinoco de los misioneros · Gumilla. Texto bilingüe (es, en).
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@6775357fcd76379c1089866379c40d5344c258ec/imagenes/gumilla/'
FIG={
 'mapa':dict(u=H+'mapa-1741.webp',w=1280,h=921,mx=760,
   alt=('Mapa antiguo grabado con el Orinoco, el Mar del Norte, las misiones de la Compañía de Jesús, un cartel con el título y el sello IHS.','Old engraved map showing the Orinoco, the Mar del Norte, the Jesuit missions, a title cartouche and the IHS seal.'),
   cap=('«Mapa de la provincia y misiones de la Compañía de Jesús del Nuevo Reino de Granada», lámina del primer tomo de El Orinoco ilustrado. Reproducción de la Biblioteca Nacional de Francia, vía Wikimedia Commons. Dominio público.',
        '“Map of the province and missions of the Society of Jesus of the New Kingdom of Granada,” plate from the first volume of El Orinoco ilustrado. Reproduction from the Bibliothèque nationale de France, via Wikimedia Commons. Public domain.')),
 'raudal':dict(u=H+'raudal.webp',w=1280,h=720,mx=760,
   alt=('Agua blanca entre rocas oscuras en unos raudales con selva a ambos lados.','White water between dark rocks in rapids with forest on both banks.'),
   cap=('Raudales del Orinoco. Ilustración creada con IA, sin ser una foto de un lugar concreto. © El Espectador de historias.','Rapids on the Orinoco. AI-created illustration, not a photograph of a specific place. © El Espectador de historias.')),
 'canoa':dict(u=H+'canoa.webp',w=1280,h=720,mx=340,
   alt=('Óleo imaginado: un misionero jesuita y remeros indígenas en una canoa sobre un río al amanecer.','Imagined oil painting: a Jesuit missionary and Indigenous paddlers in a canoe on a river at dawn.'),
   cap=('Escena imaginada al estilo de un óleo del siglo XVIII. No es un retrato de Gumilla. Ilustración creada con IA. © El Espectador de historias.','Scene imagined in the style of an eighteenth-century oil painting. Not a portrait of Gumilla. AI-created illustration. © El Espectador de historias.')),
}
KICKER=('El Orinoco de los misioneros · Crónica 1','The Orinoco of the Missionaries · Chronicle 1')
DEK=('Un jesuita valenciano pasó treinta años entre los ríos de los Llanos y escribió, lejos de ellos, el libro que Europa leyó para conocer el Orinoco. Detrás de las maravillas había un plan político, un mito de mapas y una petición de familias canarias.',
     'A Jesuit from Valencia spent thirty years among the rivers of the Llanos and wrote, far from them, the book Europe read to know the Orinoco. Behind the wonders lay a political plan, a myth of maps and a request for Canarian families.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('José Gumilla nació en Cárcer, cerca de Valencia, en 1686. A los diecinueve años cruzó el Atlántico hacia el Nuevo Reino de Granada y acabó entre los ríos Casanare, Meta y Orinoco.',
  'José Gumilla was born in Cárcer, near Valencia, in 1686. At nineteen he crossed the Atlantic to the New Kingdom of Granada and ended up among the Casanare, Meta and Orinoco rivers.'),
 ('En 1738 viajó a Europa como procurador de su provincia. Allí, tras unas preguntas de una duquesa, escribió El Orinoco ilustrado, impreso en Madrid en 1741 y ampliado en 1745 con el añadido «y defendido».',
  'In 1738 he travelled to Europe as his province’s procurator. There, after questions from a duchess, he wrote El Orinoco ilustrado, printed in Madrid in 1741 and expanded in 1745 with the added words “y defendido.”'),
 ('El libro describe el río, sus plantas, sus animales y sus pueblos. Pero también defendía Guayana y proponía poblarla, incluso con familias de Canarias.',
  'The book describes the river, its plants, its animals and its peoples. But it also defended Guayana and proposed settling it, even with families from the Canary Islands.'),
 ('Murió en los Llanos en 1750, el año del Tratado de Límites que usó su obra. Su libro quedó con una pregunta sin respuesta: si el Orinoco se comunicaba con el Amazonas.',
  'He died in the Llanos in 1750, the year of the Boundary Treaty that used his work. His book was left with an unanswered question: whether the Orinoco connected with the Amazon.')]

SEC=[
 dict(id='fm-origen',k='origen',t=('Un valenciano en la otra orilla del mundo','A man from Valencia on the other side of the world'),voz=('Parte uno. Un valenciano en la otra orilla del mundo.','Part one. A man from Valencia on the other side of the world.'),body=[
  ('p','José Gumilla nació el 3 de mayo de 1686 en Cárcer, un pueblo de la provincia de Valencia. Entró de novicio en la Compañía de Jesús en 1702 y en 1705, con diecinueve años, formó parte de una expedición de misioneros que cruzó el Atlántico hacia el Nuevo Reino de Granada. Aquel reino, que hoy es Colombia con sus vecinos, era para la Corona un territorio de frontera, lleno de ríos que casi nadie había recorrido.',
        'José Gumilla was born on 3 May 1686 in Cárcer, a village in the province of Valencia. He entered the Society of Jesus as a novice in 1702, and in 1705, aged nineteen, he joined a missionary expedition that crossed the Atlantic to the New Kingdom of Granada. That kingdom, today Colombia and its neighbours, was a frontier territory for the Crown, full of rivers almost nobody had travelled.'),
  ('p','En 1714 lo encontramos en Tunja. Poco después, a los veintinueve años, lo destinaron a la Orinoquía, donde pasaría veintitrés. Su trabajo era el de todos los jesuitas de misión: aprender lenguas de oído, reunir en una aldea a gentes que vivían dispersas, levantar una capilla y sostenerla contra el hambre, la fiebre y la desconfianza. Recorrió los ríos Casanare, Meta, Apure y Orinoco.',
        'In 1714 we find him in Tunja. Soon after, aged twenty-nine, he was posted to the Orinoquía, where he would spend twenty-three years. His work was that of every mission Jesuit: learning languages by ear, gathering scattered people into a village, raising a chapel and keeping it going against hunger, fever and mistrust. He travelled the Casanare, Meta, Apure and Orinoco rivers.'),
  ('p','Con los años subió en la orden. Fue superior de las misiones del Orinoco, el Meta y el Casanare, y rector del colegio de Cartagena. En 1738 lo enviaron a Europa como procurador de su provincia, es decir, como el hombre que debía pedir en Madrid y en Roma lo que sus misiones no podían fabricar: gente, dinero y respaldo. De ese viaje salió el libro.',
        'Over the years he rose in the order. He was superior of the Orinoco, Meta and Casanare missions, and rector of the college of Cartagena. In 1738 he was sent to Europe as his province’s procurator, that is, as the man who had to ask in Madrid and Rome for what his missions could not make themselves: people, money and backing. The book came out of that journey.')]),
 dict(id='fm-libro',k='libro',t=('Escribir un río desde Europa','Writing a river from Europe'),voz=('Parte dos. Escribir un río desde Europa.','Part two. Writing a river from Europe.'),body=[
  ('p','Hay una paradoja que hace interesante este libro. El Orinoco ilustrado no se escribió a orillas del Orinoco. Se escribió en Europa, con la selva en la memoria. Una carta suya desde Roma muestra que la obra empezó como respuesta a las preguntas de la duquesa de Gandía y Béjar, una dama curiosa que quería saber cómo era aquel mundo.',
        'There is a paradox that makes this book interesting. El Orinoco ilustrado was not written on the banks of the Orinoco. It was written in Europe, with the jungle in memory. A letter of his from Rome shows the work began as an answer to the questions of the Duchess of Gandía and Béjar, a curious lady who wanted to know what that world was like.'),
  ('p','Se publicó en Madrid en 1741, en la imprenta de Manuel Fernández, con la ayuda de José Cassani, otro jesuita. Fue una obra grande: seiscientas treinta y nueve páginas en cuarto. Cuatro años después salió una edición ampliada, en dos tomos, un tercio más larga que la primera. Su título había ganado dos palabras: «y defendido».',
        'It was published in Madrid in 1741, at the press of Manuel Fernández, with the help of José Cassani, another Jesuit. It was a large work: six hundred and thirty-nine pages in quarto. Four years later an expanded edition appeared, in two volumes, a third longer than the first. Its title had gained two words: “y defendido.”'),
  ('p','¿Defendido de quién? De dos frentes. Gumilla amplió el libro para responder a sus críticos. Y, según el historiador Demetrio Ramos Pérez, la palabra apunta también a otra defensa: la de Guayana, que había que asegurar frente a las potencias rivales. Un título de dos filos, como casi todo en este libro.',
        'Defended from whom? From two fronts. Gumilla expanded the book to answer his critics. And, according to the historian Demetrio Ramos Pérez, the word also points to another defence: that of Guayana, which had to be secured against rival powers. A two-edged title, like almost everything in this book.')]),
 dict(id='fm-contenido',k='contenido',t=('Qué hay dentro','What is inside'),voz=('Parte tres. Qué hay dentro.','Part three. What is inside.'),body=[
  ('p','La obra se declara «historia natural, civil y geográfica». Son tres libros en uno. El índice del primer tomo lo muestra: primero el río, con su caudal, su profundidad y sus raudales; luego el clima y los frutos de sus orillas; y después, nación por nación, los pueblos que vivían allí, con sus costumbres y sus genios.',
        'The work declares itself a “natural, civil and geographical history.” Three books in one. The index of the first volume shows it: first the river, with its flow, its depth and its rapids; then the climate and the fruits of its banks; and after that, nation by nation, the peoples who lived there, with their customs and their temperaments.'),
  ('fig','mapa'),
  ('p','Entre medio hay plantas, peces, serpientes, venenos y remedios. Gumilla cuenta con placer lo asombroso. La estudiosa Margaret Ewalt ha visto en esa mezcla de maravilla y razón una forma de Ilustración católica: no la que se enfrenta a la fe, sino la que usa el asombro ante la naturaleza para conducir al lector hacia Dios y, de paso, hacia las misiones.',
        'In between there are plants, fish, snakes, poisons and remedies. Gumilla recounts the astonishing with pleasure. The scholar Margaret Ewalt has seen in that mix of wonder and reason a form of Catholic Enlightenment: not the kind that confronts faith, but the kind that uses amazement at nature to lead the reader toward God and, along the way, toward the missions.'),
  ('p','Él mismo da la clave en el prólogo con una imagen que no se olvida: quisiera hallar un colirio para quienes apenas ven aunque abran los ojos. Ilustrar, para Gumilla, era sacar a la luz algo que estaba a oscuras. De ahí el título.',
        'He himself gives the key in the preface with an image that is not forgotten: he wished to find an eye-salve for those who barely see though they open their eyes. To illustrate, for Gumilla, was to bring into the light something that lay in the dark. Hence the title.')]),
 dict(id='fm-plan',k='plan',t=('Un libro con un plan escondido','A book with a hidden plan'),voz=('Parte cuatro. Un libro con un plan escondido.','Part four. A book with a hidden plan.'),body=[
  ('p','Si solo fuera un catálogo de maravillas, el libro no habría pesado tanto. Pesó porque también era un proyecto. Según Ramos Pérez, que le dedicó un estudio, Gumilla defendía para Guayana un plan de inmigración y de libre comercio. Quería llamar la atención de quienes gobernaban sobre aquel mundo y ofrecerles un paisaje que esperaba una política a su altura.',
        'If it had only been a catalogue of wonders, the book would not have weighed so much. It weighed because it was also a project. According to Ramos Pérez, who devoted a study to it, Gumilla defended for Guayana a plan of immigration and free trade. He wanted to draw the attention of those who governed to that world and offer them a landscape that awaited a policy worthy of it.'),
  ('fig','canoa'),
  ('p','Otras fuentes lo confirman. Ya en 1732 Gumilla había dibujado un croquis de la zona del Caroní y había escrito al gobernador de Trinidad. Pedía un pequeño fuerte para reforzar el de Santo Tomé de Guayana y pedía también el envío de familias de Canarias para poblar el lugar. En 1736 una Real Cédula concedió a la misión de Guayana veinticinco familias canarias como escolta y protección de los misioneros.',
        'Other sources confirm it. As early as 1732 Gumilla had drawn a sketch of the Caroní area and written to the governor of Trinidad. He asked for a small fort to reinforce the one at Santo Tomé de Guayana, and he also asked for families from the Canary Islands to be sent to settle the place. In 1736 a royal decree granted the Guayana mission twenty-five Canarian families as escort and protection for the missionaries.'),
  ('p','El plan era audaz y chocaba con la idea de las misiones como reductos aislados. El grupo misionero, con Cassani, Román y el propio Gumilla a la cabeza, proponía instalar pobladores en el área Orinoco-Guayana. Y hay una ironía: Gumilla no previó que su obra sería tomada tan en serio. Un historiador sostiene que la Corona respondió a Gumilla y a Román firmando el Tratado de Límites con Portugal, en 1750, el año en que Gumilla murió.',
        'The plan was bold and clashed with the idea of missions as isolated enclaves. The missionary group, with Cassani, Román and Gumilla himself at its head, proposed installing settlers in the Orinoco-Guayana area. And there is an irony: Gumilla did not foresee that his work would be taken so seriously. One historian holds that the Crown answered Gumilla and Román by signing the Boundary Treaty with Portugal, in 1750, the year Gumilla died.')]),
 dict(id='fm-mito',k='mito',t=('El mito del río que unía dos ríos','The myth of the river that joined two rivers'),voz=('Parte cinco. El mito del río que unía dos ríos.','Part five. The myth of the river that joined two rivers.'),body=[
  ('p','En la segunda edición, Gumilla añadió un tema que venía de lejos: la supuesta comunicación entre el Orinoco y el Amazonas. Durante décadas esa idea viajó de mapa en mapa, desde el viaje de Pedro Texeira por el Marañón hasta cartógrafos como Nicolás Sanson. La Condamine, al volver de medir el grado del meridiano, la presentó como un hecho. Ramos Pérez la ve como fruto de nociones confusas de cronistas y de fantasía de cartógrafos.',
        'In the second edition, Gumilla added a theme that came from far back: the supposed connection between the Orinoco and the Amazon. For decades the idea travelled from map to map, from Pedro Texeira’s journey along the Marañón to cartographers like Nicolas Sanson. La Condamine, on his return from measuring the degree of the meridian, presented it as fact. Ramos Pérez sees it as the fruit of confused notions among chroniclers and the fantasy of mapmakers.'),
  ('fig','raudal'),
  ('p','La ironía llegó después. El jesuita Manuel Román halló la conexión real. Pero Gumilla lo supo en 1743, ya de regreso en Nueva Granada, demasiado tarde para la edición de 1745. Su libro quedó con la pregunta y sin la respuesta, y otro jesuita, Antonio Caulín, la daría después. Eso es otra crónica de esta serie.',
        'The irony came later. The Jesuit Manuel Román found the real connection. But Gumilla learned of it in 1743, back in New Granada, too late for the 1745 edition. His book was left with the question and without the answer, and another Jesuit, Antonio Caulín, would give it later. That is another chronicle in this series.')]),
 dict(id='fm-salvaje',k='salvaje',t=('El peso de una palabra','The weight of a word'),voz=('Parte seis. El peso de una palabra.','Part six. The weight of a word.'),body=[
  ('p','Conviene no idealizarlo. Gumilla es un hombre de su siglo y de su orden. En su libro, los pueblos del Orinoco aparecen como almas por ganar. Investigadores como Carlos Del Cairo han mostrado cómo el texto construye al «salvaje» con una retórica colonial: describir, clasificar y, al hacerlo, justificar la misión.',
        'It is wise not to idealise him. Gumilla is a man of his century and of his order. In his book, the peoples of the Orinoco appear as souls to be won. Researchers such as Carlos Del Cairo have shown how the text builds the “savage” with a colonial rhetoric: describing, classifying and, in doing so, justifying the mission.'),
  ('p','Pero hay otra cosa. Gumilla registra nombres de naciones, usos, alimentos, lenguas y rutas con un detalle que los archivos oficiales casi nunca tuvieron. Gran parte de lo que hoy sabemos de esos pueblos, en esos años, lo sabemos porque él se tomó la molestia de escribirlo. Las dos cosas son verdad a la vez, y un buen lector las sostiene juntas.',
        'But there is something else. Gumilla records names of nations, customs, foods, languages and routes in a detail the official archives almost never had. Much of what we know today about those peoples, in those years, we know because he took the trouble to write it down. Both things are true at once, and a good reader holds them together.')]),
 dict(id='fm-europa',k='europa',t=('Lo que Europa hizo con el libro','What Europe did with the book'),voz=('Parte siete. Lo que Europa hizo con el libro.','Part seven. What Europe did with the book.'),body=[
  ('p','El libro viajó rápido. Marc Antoine Eidous lo tradujo al francés como Histoire naturelle civile et géographique de l’Orénoque, en Aviñón, en 1758, en tres volúmenes. Lo leyeron en España, Francia y los Países Bajos, y cada lector sacó algo distinto: curiosidades de historia natural para unos, argumentos sobre la naturaleza de América para otros.',
        'The book travelled fast. Marc Antoine Eidous translated it into French as Histoire naturelle civile et géographique de l’Orénoque, in Avignon, in 1758, in three volumes. It was read in Spain, France and the Low Countries, and each reader took something different: natural-history curiosities for some, arguments about the nature of America for others.'),
  ('p','Cuando Humboldt remontó el Orinoco, a comienzos del siglo XIX, llevaba a Gumilla en la memoria. Y fue exacto con él: anotó que ninguno de los misioneros que habían descrito el río antes que él, ni Gumilla, ni Gilij, ni Caulín, había pasado el raudal de Maipures. También dejó una pequeña lección de cómo se hacía un mapa en la América misional. Los nombres de Atures y Maipures no eran los de los saltos, sino los de las primeras naciones que los misioneros reunieron en las aldeas cercanas. Cada nombre nuevo era un pueblo reunido, o reducido, según cómo se mire.',
        'When Humboldt travelled up the Orinoco, in the early nineteenth century, he carried Gumilla in his memory. And he was exact about him: he noted that none of the missionaries who had described the river before him, neither Gumilla, nor Gilij, nor Caulín, had passed the Maypures rapids. He also left a small lesson in how a map was made in missionary America. The names Atures and Maipures were not those of the falls but of the first nations the missionaries gathered in the nearby villages. Each new name was a people gathered, or reduced, depending on how you look at it.')]),
 dict(id='fm-queda',k='queda',t=('Lo que queda','What remains'),voz=('Parte ocho. Lo que queda.','Part eight. What remains.'),body=[
  ('p','Gumilla murió en los Llanos el 16 de julio de 1750, cinco años después de la edición ampliada. No vivió la expulsión de los jesuitas de los dominios españoles, en 1767, que dispersó a sus compañeros y cortó las misiones que él había ayudado a levantar. Su libro, en cambio, sobrevivió, y durante mucho tiempo fue la puerta por la que Europa entró al Orinoco.',
        'Gumilla died in the Llanos on 16 July 1750, five years after the expanded edition. He did not live to see the expulsion of the Jesuits from the Spanish dominions in 1767, which scattered his companions and cut off the missions he had helped to raise. His book, by contrast, survived, and for a long time it was the door through which Europe entered the Orinoco.'),
  ('p','Esa es quizá su paradoja final. El hombre que quiso defender un río con un libro se volvió, sin proponérselo, el cartógrafo de un mundo que su propia orden iba a perder. Y empezó pidiendo a Canarias unas familias.',
        'That is perhaps his final paradox. The man who wanted to defend a river with a book became, without intending it, the cartographer of a world his own order was about to lose. And he began by asking the Canary Islands for a few families.')]),
]
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Procurador','Procurator','Jesuita encargado de representar a su provincia ante la Corte y Roma: pide recursos y defiende sus intereses.','A Jesuit charged with representing his province before the Court and Rome: he asks for resources and defends its interests.'),
 ('Reducción','Reduction','Aldea de misión donde se reunía a pueblos dispersos para evangelizarlos y organizarlos.','A mission village where scattered peoples were gathered to be evangelised and organised.'),
 ('Raudal','Rapids','Tramo de un río donde el agua corre veloz y turbulenta entre rocas.','A stretch of river where the water runs fast and turbulent between rocks.'),
 ('Orinoquía','Orinoquía','Región de los Llanos y el curso del Orinoco.','The region of the Llanos and the Orinoco’s course.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«Gumilla escribió el libro en el Orinoco».','Falso: lo redactó en Europa, durante su viaje como procurador, y lo publicó en Madrid.','“Gumilla wrote the book on the Orinoco.”','False: he wrote it in Europe, during his journey as procurator, and published it in Madrid.'),
 ('«Gumilla remontó todo el Orinoco».','No: según Humboldt, ni él ni Gilij ni Caulín pasaron el raudal de Maipures.','“Gumilla travelled up the whole Orinoco.”','No: according to Humboldt, neither he nor Gilij nor Caulín passed the Maypures rapids.'),
 ('«“Defendido” solo responde a las críticas».','Incompleto: según Ramos Pérez, también habla de defender Guayana de otras potencias.','“‘Defendido’ only answers the critics.”','Incomplete: according to Ramos Pérez, it also speaks of defending Guayana from other powers.'),
 ('«Es un libro de curiosidades sin ciencia».','Matizable: autores recientes lo leen como ejemplo de Ilustración católica, con observación y asombro mezclados.','“It is a book of curiosities without science.”','Debatable: recent authors read it as an example of Catholic Enlightenment, mixing observation and wonder.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1686','Nace el 3 de mayo en Cárcer (Valencia).','1686','Born on 3 May in Cárcer (Valencia).'),
 ('1702','Entra de novicio en la Compañía de Jesús.','1702','Enters the Society of Jesus as a novice.'),
 ('1705','Viaja al Nuevo Reino de Granada.','1705','Travels to the New Kingdom of Granada.'),
 ('1714','Trabaja en Tunja.','1714','Works in Tunja.'),
 ('hacia 1715','A los 29 años pasa a la Orinoquía, donde estará 23.','c. 1715','Aged 29 he moves to the Orinoquía, where he will stay 23 years.'),
 ('1732','Dibuja un croquis del Caroní y pide un fuerte y familias de Canarias.','1732','Draws a sketch of the Caroní and asks for a fort and families from the Canary Islands.'),
 ('1736','Real Cédula: 25 familias canarias para la misión de Guayana.','1736','Royal decree: 25 Canarian families for the Guayana mission.'),
 ('1738','Viaja a Europa como procurador (hasta 1743).','1738','Travels to Europe as procurator (until 1743).'),
 ('1741','Primera edición de El Orinoco ilustrado, en Madrid.','1741','First edition of El Orinoco ilustrado, in Madrid.'),
 ('1743','Regresa a Nueva Granada y sabe de la conexión hallada por Román.','1743','Returns to New Granada and learns of the connection found by Román.'),
 ('1745','Edición ampliada: «y defendido».','1745','Expanded edition: “y defendido.”'),
 ('1750','Muere en los Llanos, el 16 de julio. Tratado de Límites.','1750','Dies in the Llanos on 16 July. Boundary Treaty.'),
 ('1758','Traducción francesa de Eidous, en Aviñón.','1758','French translation by Eidous, in Avignon.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Cervantes Virtual. Biografía de José Gumilla, en la edición del tomo II de la Historia natural, civil y geográfica de las naciones situadas en las riberas del río Orinoco.',
 'Wikipedia en español. «Joseph Gumilla» (fechas de nacimiento, cargos y muerte).',
 'Castro Roldán, Andrés. «El Orinoco ilustrado en la Europa dieciochesca». Fronteras de la Historia, vol. 16, n.º 1 (2011).',
 'Del Cairo, Carlos, y Esteban Rozo. «El salvaje y la retórica colonial en El Orinoco ilustrado». Fronteras de la Historia, n.º 11 (2006).',
 'Ewalt, Margaret. Peripheral Wonders: Nature, Knowledge, and Enlightenment in the Eighteenth-Century Orinoco. Bucknell University Press, 2008.',
 'Ramos Pérez, Demetrio. «Un plan de inmigración y libre comercio defendido por Gumilla para Guayana en 1739». Anuario de Estudios Americanos, XV (1958).',
 'Donís Ríos, Manuel Alberto. «José Gumilla, S. J.: impulsor del cambio cartográfico ocurrido en Guayana a partir de 1731». Boletín de la Academia Nacional de la Historia, vol. 69, n.º 273 (1986).',
 'Yépez Castillo, Aureo. «Guayana en función del Tratado de Límites de 1750 y de la expedición Iturriaga». Boletín de la Academia Nacional de la Historia, vol. 65, n.º 258 (1982).',
 'Universidad de Las Palmas de Gran Canaria. Estudio sobre la colonización canaria en la Guayana venezolana en el siglo XVIII.',
 'Humboldt, Alexander von. Viaje a las regiones equinocciales del Nuevo Continente, cap. XX.',
 'Índice del tomo I de la Historia natural de Gumilla, en biblioteca-antologica.org.',
 'Lemmo, Angelina. Historiografía colonial de Venezuela (usada como guía de lectura; las afirmaciones sobre Ramos Pérez se contrastaron con las fuentes anteriores).']
FUENTES_EN=[
 'Cervantes Virtual. Biography of José Gumilla, in the edition of volume II of the Historia natural, civil y geográfica de las naciones situadas en las riberas del río Orinoco.',
 'Spanish Wikipedia. “Joseph Gumilla” (birth dates, offices and death).',
 'Castro Roldán, Andrés. “El Orinoco ilustrado en la Europa dieciochesca.” Fronteras de la Historia, vol. 16, no. 1 (2011).',
 'Del Cairo, Carlos, and Esteban Rozo. “El salvaje y la retórica colonial en El Orinoco ilustrado.” Fronteras de la Historia, no. 11 (2006).',
 'Ewalt, Margaret. Peripheral Wonders: Nature, Knowledge, and Enlightenment in the Eighteenth-Century Orinoco. Bucknell University Press, 2008.',
 'Ramos Pérez, Demetrio. “Un plan de inmigración y libre comercio defendido por Gumilla para Guayana en 1739.” Anuario de Estudios Americanos, XV (1958).',
 'Donís Ríos, Manuel Alberto. “José Gumilla, S. J.: impulsor del cambio cartográfico ocurrido en Guayana a partir de 1731.” Boletín de la Academia Nacional de la Historia, vol. 69, no. 273 (1986).',
 'Yépez Castillo, Aureo. “Guayana en función del Tratado de Límites de 1750 y de la expedición Iturriaga.” Boletín de la Academia Nacional de la Historia, vol. 65, no. 258 (1982).',
 'University of Las Palmas de Gran Canaria. Study on Canarian colonisation in Venezuelan Guayana in the eighteenth century.',
 'Humboldt, Alexander von. Personal Narrative of Travels to the Equinoctial Regions of the New Continent, ch. XX.',
 'Index of volume I of Gumilla’s Historia natural, at biblioteca-antologica.org.',
 'Lemmo, Angelina. Historiografía colonial de Venezuela (used as a reading guide; claims about Ramos Pérez were checked against the sources above).']
FICHA=dict(
 es=dict(titulo='José Gumilla',sub='Datos básicos',pie='Las fechas de nacimiento varían según la fuente; aquí se sigue el 3 de mayo de 1686.',filas=[
   ('Nacimiento','3 de mayo de 1686, Cárcer (Valencia)'),('Fallecimiento','16 de julio de 1750, Los Llanos'),('Orden','Compañía de Jesús'),
   ('Cargos','Superior de misiones; rector del colegio de Cartagena; procurador en Madrid y Roma (1738-1743)'),
   ('Obra principal','El Orinoco ilustrado (Madrid, 1741); edición ampliada «y defendido» (1745)'),
   ('Años en la Orinoquía','Unos 23'),('Serie','El Orinoco de los misioneros, Crónica 1')]),
 en=dict(titulo='José Gumilla',sub='Basic facts',pie='Birth dates vary by source; the 3 May 1686 date is followed here.',filas=[
   ('Born','3 May 1686, Cárcer (Valencia)'),('Died','16 July 1750, the Llanos'),('Order','Society of Jesus'),
   ('Offices','Superior of missions; rector of the college of Cartagena; procurator in Madrid and Rome (1738-1743)'),
   ('Main work','El Orinoco ilustrado (Madrid, 1741); expanded edition “y defendido” (1745)'),
   ('Years in the Orinoquía','About 23'),('Series','The Orinoco of the Missionaries, Chronicle 1')]))
