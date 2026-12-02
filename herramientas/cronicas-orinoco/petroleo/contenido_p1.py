# -*- coding: utf-8 -*-
import os
HASH=os.environ.get('HASH','HASH')
H='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/petroleo/'
IA=' Ilustración simulada, generada con IA para esta crónica. © El Espectador de historias.'
IAE=' Simulated illustration, AI-generated for this chronicle. © El Espectador de historias.'
FIG={
 'zum':dict(u=H+'zumaque-1914.webp',w=1536,h=864,mx=520,
   alt=('Fotografía simulada en sepia de una torre de perforación de madera junto a una casa de máquinas, con obreros de sombrero blanco.','Simulated sepia photograph of a wooden drilling derrick beside an engine house, with workmen in white hats.'),
   cap=('Una torre de perforación de 1914, como las del campo de Mene Grande.'+IA,'A drilling derrick of 1914, like those at the Mene Grande field.'+IAE)),
 'red':dict(u=H+'redaccion-1936.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en blanco y negro de una máquina de escribir antigua entre pilas de papeles y un tintero, junto a una ventana.','Simulated black-and-white photograph of an old typewriter among stacks of paper and an inkwell, beside a window.'),
   cap=('Una mesa de redacción de los años treinta. Así se escribían los editoriales de la época.'+IA,'A newsroom desk of the 1930s. This is how editorials of the time were written.'+IAE)),
 'ban':dict(u=H+'bandera-1976.webp',w=1536,h=864,mx=700,
   alt=('Fotografía simulada en color de una multitud con los brazos alzados ante un pozo petrolero en el que ondea una bandera tricolor.','Simulated colour photograph of a crowd with raised arms before an oil well on which a tricolour flag waves.'),
   cap=('El 1.º de enero de 1976: la multitud, el pozo y la bandera. Escena reconstruida a partir de los relatos de la época.'+IA,'1 January 1976: the crowd, the well and the flag. A scene reconstructed from accounts of the time.'+IAE)),
}
KICKER=('Petróleo y poder · Crónica','Oil and Power · Chronicle')
DEK=('El 14 de julio de 1936, un editorial pidió que Venezuela dejara de gastar su petróleo y empezara a sembrarlo. Cuarenta años después, el Estado izó la bandera sobre un pozo y se quedó con la industria. Esta crónica cuenta lo que ocurrió entre las dos fechas: una ley, un reparto, un golpe doce días tarde, un viaje a Bagdad y una frase que todavía no sabemos a quién pertenece.',
     'On 14 July 1936, an editorial asked Venezuela to stop spending its oil and start sowing it. Forty years later, the State raised the flag over a well and took the industry. This chronicle tells what happened between the two dates: a law, a split of profits, a coup twelve days late, a journey to Baghdad, and a phrase whose owner we still cannot name.')
MIN_T=('En un minuto','In one minute')
MINUTO=[
 ('El 14 de julio de 1936, Arturo Uslar Pietri publicó en el diario Ahora el editorial «Sembrar el petróleo». Dos días después se promulgó la Ley del Trabajo de 1936, la segunda del país.',
  'On 14 July 1936, Arturo Uslar Pietri published the editorial “Sowing the Oil” in the newspaper Ahora. Two days later the Labour Law of 1936, the country’s second, was enacted.'),
 ('Entre 1943 y 1948 se construyó el reparto «mitad y mitad». La reforma final se sancionó el 12 de noviembre de 1948. Doce días después, un golpe derribó al presidente Gallegos.',
  'Between 1943 and 1948 the “fifty-fifty” split was built. The final reform was passed on 12 November 1948. Twelve days later a coup toppled President Gallegos.'),
 ('Del 10 al 14 de septiembre de 1960, cinco delegados se reunieron en Bagdad y fundaron la OPEP. Venezuela era uno de ellos.',
  'From 10 to 14 September 1960, five delegates met in Baghdad and founded OPEC. Venezuela was one of them.'),
 ('El 1.º de enero de 1975 el Estado tomó el hierro, y el 1.º de enero de 1976, el petróleo. La autoría de la frase de 1936 sigue sin resolverse.',
  'On 1 January 1975 the State took iron ore, and on 1 January 1976, oil. The authorship of the 1936 phrase remains unresolved.')]
SEC=[
 dict(id='pt-gancho',k='gancho',t=('El 1.º de enero de 1976','1 January 1976'),voz=('Parte uno. El primero de enero de 1976.','Part one. The first of January, 1976.'),body=[
  ('p','Venezuela amaneció con la resaca de Noche Vieja y, aun así, la gente salió temprano. Había un acto que nadie quería perderse. El presidente Carlos Andrés Pérez, en el punto más alto de su popularidad, iba a izar la bandera nacional sobre un pozo petrolero.',
       'Venezuela woke up with the hangover of New Year’s Eve and, even so, people went out early. There was an event no one wanted to miss. President Carlos Andrés Pérez, at the height of his popularity, was going to raise the national flag over an oil well.'),
  ('p','No era un pozo cualquiera. Era el Zumaque I, el que en 1914 había mostrado que bajo el Zulia había petróleo de verdad. Según el relato que recoge un estudio de la Universidad Metropolitana, parecía que toda Cabimas se hubiera reunido allí. La multitud estalló en aplausos cuando él llegó. Hubo lágrimas. Los chimbángeles empezaron a repicar y la fiesta se extendió por todas partes.',
       'It was no ordinary well. It was Zumaque I, the one that in 1914 had shown that beneath Zulia there was real oil. According to the account gathered in a study by the Universidad Metropolitana, it seemed that all of Cabimas had gathered there. The crowd burst into applause when he arrived. There were tears. The chimbángeles drums began to sound and the celebration spread everywhere.'),
  ('p','Ese día la industria petrolera dejó de pertenecer a las compañías extranjeras y pasó al Estado.',
       'On that day the oil industry ceased to belong to the foreign companies and passed to the State.'),
  ('p','Cuarenta años antes, en julio de 1936, alguien había escrito una frase que parecía pedir lo contrario de una fiesta: que el país dejara de gastar el petróleo y empezara a sembrarlo. Esa frase se volvió el lema de la economía venezolana. La repitieron los presidentes, los maestros y los columnistas, y la repite hoy cualquiera que hable del precio del barril.',
       'Forty years earlier, in July 1936, someone had written a phrase that seemed to ask for the opposite of a celebration: that the country stop spending its oil and start sowing it. That phrase became the motto of the Venezuelan economy. Presidents, teachers and columnists repeated it, and anyone who talks about the price of a barrel repeats it today.'),
  ('p','Esta crónica cuenta lo que pasó entre una fecha y la otra: cuatro decisiones, un viaje a Bagdad, un golpe de Estado doce días después de una reforma y un pozo que casi no produce nada. Y deja abierta una pregunta que no pudimos cerrar: ¿de quién es la frase?',
       'This chronicle tells what happened between the two dates: four decisions, a journey to Baghdad, a coup twelve days after a reform, and a well that barely produces anything. And it leaves open a question we could not close: whose phrase is it?')]),
 dict(id='pt-pais',k='pais',t=('Un país que cambió de piel','A country that changed its skin'),voz=('Parte dos. Un país que cambió de piel.','Part two. A country that changed its skin.'),body=[
  ('p','Para entender 1936 hay que mirar el país de 1914. Aquel año, la agricultura pesaba cerca del 58 % de la economía. Veinte años después, apenas el 13 %. El petróleo hizo el camino inverso: 1,6 % en 1920, 8,4 % en 1924 y 34 % en 1934, según las cifras que reúne el IESA.',
       'To understand 1936 one must look at the country of 1914. That year, agriculture accounted for about 58% of the economy. Twenty years later, barely 13%. Oil made the opposite journey: 1.6% in 1920, 8.4% in 1924 and 34% in 1934, according to the figures gathered by IESA.'),
  ('p','El pozo Zumaque I tuvo mucho que ver. La perforación empezó el 12 de enero de 1914, llegó a 135 metros y entró en producción el 31 de julio de ese año, con unos 250 barriles diarios de un crudo pesado. Un diccionario de historia venezolana hace una aclaración que conviene retener: no fue el primer pozo productor del país. Fue el que dio el impulso comercial a las concesionarias extranjeras.',
       'The Zumaque I well had a great deal to do with it. Drilling began on 12 January 1914, reached 135 metres and went into production on 31 July that year, at about 250 barrels a day of heavy crude. A dictionary of Venezuelan history makes a clarification worth keeping: it was not the country’s first producing well. It was the one that gave commercial impetus to the foreign concessionaires.'),
  ('p','La riqueza llegó rápido y sin plan. Y alguien empezó a preguntarse qué pasaría el día en que se acabara.',
       'The wealth arrived fast and without a plan. And someone began to ask what would happen on the day it ran out.')]),
 dict(id='pt-frase',k='frase',t=('Una frase y dos padres','One phrase, two fathers'),voz=('Parte tres. Una frase y dos padres.','Part three. One phrase, two fathers.'),body=[
  ('p','El martes 14 de julio de 1936, el diario Ahora publicó en su primera página un editorial de Arturo Uslar Pietri con un título que se volvería célebre: «Sembrar el petróleo». Quien lo reprodujo años después afirma que era la primera vez que en Venezuela se planteaba algo así. Esa afirmación viene de la propia reproducción, y no la tomamos como prueba.',
       'On Tuesday 14 July 1936, the newspaper Ahora published on its front page an editorial by Arturo Uslar Pietri with a title that would become famous: “Sowing the Oil.” The person who reproduced it years later states that it was the first time such a thing had been proposed in Venezuela. That claim comes from the reproduction itself, and we do not take it as proof.'),
  ('p','El texto parte de un número. En un presupuesto de 180 millones, las minas aportaban 58, casi la tercera parte. Uslar llama a eso «economía destructiva»: la que sacrifica el futuro al presente, la de la cigarra y no la de la hormiga. Teme un país convertido, escribe, en «un inmenso parásito del petróleo». Y propone lo contrario: usar la riqueza que se agota para crear una agricultura y una industria que no dependan de ella. Eso sería, dice, la verdadera acta de independencia.',
       'The text starts from a number. In a budget of 180 million, mining contributed 58, almost a third. Uslar calls this a “destructive economy”: one that sacrifices the future to the present, that of the grasshopper and not the ant. He fears a country turned, he writes, into “an immense parasite of oil.” And he proposes the opposite: to use the wealth that is running out to create an agriculture and an industry that do not depend on it. That would be, he says, the true declaration of independence.'),
  ('fig','red'),
  ('p','El editorial termina con la divisa que todos recuerdan. Pero la pregunta por sus padres sigue viva. Hay quien rastrea la idea hasta Alberto Adriani, el economista de Labor venezolanista, que ya hablaba de convertir la renta minera en producción. No hemos encontrado todavía el pasaje exacto en que aparezca la expresión. Lo único que podemos afirmar es esto: Uslar dio a la idea su forma pública y su fórmula, y la fórmula tuvo suerte.',
       'The editorial ends with the motto everyone remembers. But the question of its parentage remains alive. Some trace the idea back to Alberto Adriani, the economist of Labor venezolanista, who already spoke of turning mining revenue into production. We have not yet found the exact passage in which the expression appears. All we can say is this: Uslar gave the idea its public form and its formula, and the formula was lucky.'),
  ('p','En 1954, Rómulo Betancourt llamó «la siembra del petróleo» a su gobierno de 1945 a 1948, y casi todos los gobiernos posteriores se apropiaron del lema. Cuando una frase se repite durante décadas deja de ser un argumento y se vuelve un reflejo. Conviene saber de quién es, y qué decía de verdad, antes de saber qué nos manda hacer.',
       'In 1954, Rómulo Betancourt called his government of 1945 to 1948 “the sowing of oil,” and almost all later governments adopted the motto. When a phrase is repeated for decades it stops being an argument and becomes a reflex. It is worth knowing whose it is, and what it really said, before knowing what it commands us to do.')]),
 dict(id='pt-ley',k='ley',t=('Dos días después: la ley que nadie retiró','Two days later: the law no one withdrew'),voz=('Parte cuatro. Dos días después.','Part four. Two days later.'),body=[
  ('p','El 16 de julio de 1936 se promulgó la Ley del Trabajo, publicada en la Gaceta Oficial n.º 5.152 Extraordinario. Era la segunda ley laboral del país, después de una de 1928, dictada bajo Gómez y de efecto muy limitado, y el petróleo ya era el mayor empleador.',
       'On 16 July 1936 the Labour Law was enacted, published in Official Gazette No. 5,152 Extraordinary. It was the country’s second labour law, after a largely formal one of 1928 under Gómez, and oil was already the largest employer.'),
  ('p','Se dice a veces que esa ley fue retirada. No fue así. Fue derogada y reformada varias veces: el 4 de mayo de 1945, el 3 de noviembre de 1947 (una fuente da el 13), el 11 de julio de 1966, el 4 de junio de 1974, el 25 de abril y el 5 de mayo de 1975, y el 12 de julio de 1983.',
       'It is sometimes said that this law was withdrawn. It was not. It was repealed and reformed several times: on 4 May 1945, 3 November 1947 (one source gives the 13th), 11 July 1966, 4 June 1974, 25 April and 5 May 1975, and 12 July 1983.'),
  ('p','Los trabajadores no esperaron a que las leyes llegaran. El 14 de diciembre de 1936 (algunos dicen que el 11) empezó una huelga petrolera. La terminó un decreto del presidente López Contreras el 22 de enero de 1937. En medio, entre el 26 de diciembre y el 7 de enero, se reunió el primer congreso de la confederación sindical.',
       'The workers did not wait for the laws to arrive. On 14 December 1936 (some say the 11th) an oil strike began. A decree by President López Contreras ended it on 22 January 1937. In between, from 26 December to 7 January, the first congress of the trade-union confederation met.'),
  ('p','Mientras unos escribían sobre sembrar la riqueza, otros ya reclamaban su parte del trabajo que la sacaba.',
       'While some wrote about sowing the wealth, others were already claiming their share of the labour that extracted it.')]),
 dict(id='pt-mitad',k='mitad',t=('Mitad y mitad, y doce días','Fifty-fifty, and twelve days'),voz=('Parte cinco. Mitad y mitad, y doce días.','Part five. Fifty-fifty, and twelve days.'),body=[
  ('p','Si hay una idea que explica cómo Venezuela cambió su relación con las compañías, es esta: lo que gana la empresa, lo gana también el Estado. Se llamó el 50-50, y su historia es más larga que su fecha más famosa.',
       'If one idea explains how Venezuela changed its relationship with the companies, it is this: what the company earns, the State earns too. It was called the 50-50, and its history is longer than its most famous date.'),
  ('p','La Ley de Hidrocarburos de 1943 ya contemplaba el principio. El 31 de diciembre de 1945, la Junta que había derrocado a Medina Angarita decidió aplicarlo con un decreto de impuesto extraordinario, para corregir una diferencia de 43 a 57 que en 1944 favorecía a las compañías. Y en 1948, con Rómulo Gallegos en la presidencia y Juan Pablo Pérez Alfonzo como ministro de Fomento, una reforma parcial de la Ley de Impuesto sobre la Renta añadió un artículo, el 31, sobre un «impuesto adicional»: en ningún caso la industria podría ganar más que el Estado.',
       'The Hydrocarbons Law of 1943 already contemplated the principle. On 31 December 1945, the Junta that had overthrown Medina Angarita decided to apply it through an extraordinary tax decree, to correct a gap of 43 to 57 that in 1944 favoured the companies. And in 1948, with Rómulo Gallegos as president and Juan Pablo Pérez Alfonzo as minister of Development, a partial reform of the Income Tax Law added an article, number 31, on an “additional tax”: in no case could the industry earn more than the State.'),
  ('p','Esa reforma se sancionó el 12 de noviembre de 1948. El 24 de noviembre, doce días después, un golpe militar derrocó a Gallegos.',
       'That reform was passed on 12 November 1948. On 24 November, twelve days later, a military coup overthrew Gallegos.'),
  ('p','Los hombres que cerraron el reparto fueron derribados antes de ver su resultado. La fórmula, sin embargo, sobrevivió al gobierno que la selló.',
       'The men who closed the split were brought down before seeing its result. The formula, however, outlived the government that sealed it.'),
  ('p','Otro detalle explica por qué las compañías no se opusieron con más fuerza. Según el diccionario de la Fundación Polar, la ley tributaria de Estados Unidos permitía a una petrolera descontar lo que pagaba en impuestos en otro país. Pagar más aquí le costaba menos allá. Venezuela, además, hizo gestiones ante los países del Oriente Medio para que adoptaran el mismo esquema, y Arabia Saudita fue la primera, con Aramco.',
       'Another detail explains why the companies did not resist harder. According to the Polar Foundation dictionary, United States tax law allowed an oil company to deduct what it paid in taxes in another country. Paying more here cost it less there. Venezuela, moreover, lobbied the Middle Eastern countries to adopt the same scheme, and Saudi Arabia was the first, with Aramco.'),
  ('p','¿Quién inventó el 50-50? La respuesta cambia según la etapa. El principio estaba en la ley de 1943, el decreto de 1945 lo aplicó y la reforma de 1948 lo consolidó, con Pérez Alfonzo como pieza central. Para decidir cuánto de la forma final fue suyo nos faltan los debates de 1948.',
       'Who invented the 50-50? The answer changes with the stage. The principle was in the law of 1943, the decree of 1945 applied it and the reform of 1948 consolidated it, with Pérez Alfonzo as a central figure. To decide how much of the final form was his, we still lack the debates of 1948.')]),
 dict(id='pt-bagdad',k='bagdad',t=('Cinco hombres en Bagdad','Five men in Baghdad'),voz=('Parte seis. Cinco hombres en Bagdad.','Part six. Five men in Baghdad.'),body=[
  ('p','En agosto de 1960, Standard Oil de Nueva Jersey anunció otra rebaja del precio que pagaba por el crudo del Oriente Medio. Según una síntesis académica, fue de catorce centavos por barril, cerca de un 7 % menos de ingresos para los países productores. No consultó a ningún gobierno. Las demás compañías la siguieron.',
       'In August 1960, Standard Oil of New Jersey announced another cut in the price it paid for Middle Eastern crude. According to an academic summary, it was fourteen cents a barrel, about 7% less revenue for the producing countries. It consulted no government. The other companies followed.'),
  ('p','Ya había pasado una vez. En abril de 1959, durante el Primer Congreso Árabe del Petróleo, en El Cairo, el venezolano Pérez Alfonzo y el saudita Abdullah al-Tariki habían conversado en el club de yates de Maadi y acordado que los gobiernos debían ser consultados antes de cada cambio de precio. Las compañías ignoraron ese pacto de caballeros.',
       'It had happened before. In April 1959, during the First Arab Petroleum Congress in Cairo, the Venezuelan Pérez Alfonzo and the Saudi Abdullah al-Tariki had talked at the Maadi yacht club and agreed that governments should be consulted before any price change. The companies ignored that gentlemen’s agreement.'),
  ('p','Esta vez no se quedaron en palabras. Entre el 10 y el 14 de septiembre de 1960, en el salón Al-Shaab de Bagdad, se reunieron cinco delegaciones: Fuad Rouhani por Irán, Tala’at al-Shaibani por Irak, Ahmed Sayed Omar por Kuwait, Abdullah al-Tariki por Arabia Saudita y Juan Pablo Pérez Alfonzo, ministro de Minas e Hidrocarburos, por Venezuela.',
       'This time they did not stop at words. From 10 to 14 September 1960, in the Al-Shaab hall in Baghdad, five delegations met: Fuad Rouhani for Iran, Tala’at al-Shaibani for Iraq, Ahmed Sayed Omar for Kuwait, Abdullah al-Tariki for Saudi Arabia, and Juan Pablo Pérez Alfonzo, minister of Mines and Hydrocarbons, for Venezuela.'),
  ('p','El convenio que creó la OPEP lleva fecha del 14 de septiembre de 1960 y está registrado en la Serie de Tratados de las Naciones Unidas. Entre sus motivos figura que los países miembros ya no podían seguir indiferentes ante la forma en que las compañías modificaban los precios. Entró en vigor el 1.º de octubre de 1960, y Venezuela notificó su aprobación el 30 de septiembre.',
       'The agreement that created OPEC is dated 14 September 1960 and is registered in the United Nations Treaty Series. Among its grounds is that the member countries could no longer remain indifferent to the way the companies changed prices. It came into force on 1 October 1960, and Venezuela notified its approval on 30 September.'),
  ('p','Pérez Alfonzo dijo al terminar, según el libro de la propia OPEP por sus sesenta años: «Ahora estamos unidos». Años después, su visión del petróleo se volvió más amarga: lo llamó, según una reseña de 2020, un excremento del diablo, por la corrupción que traía. Murió en Washington el 3 de septiembre de 1979.',
       'Pérez Alfonzo said when it ended, according to OPEC’s own sixtieth-anniversary book: “We are now united.” Years later his view of oil turned bitter: he called it, according to a 2020 review, the devil’s excrement, for the corruption it brought. He died in Washington on 3 September 1979.')]),
 dict(id='pt-subsuelo',k='subsuelo',t=('El día que el subsuelo cambió de dueño','The day the subsoil changed hands'),voz=('Parte siete. El día que el subsuelo cambió de dueño.','Part seven. The day the subsoil changed hands.'),body=[
  ('p','Treinta y nueve años después del editorial, el Congreso aprobó la ley que cerraba el círculo. El 21 de agosto de 1975 dio el sí. El 29 de agosto salió en la Gaceta Oficial Extraordinaria n.º 1.769 la Ley Orgánica que Reserva al Estado la Industria y el Comercio de los Hidrocarburos, con 28 artículos.',
       'Thirty-nine years after the editorial, Congress approved the law that closed the circle. On 21 August 1975 it said yes. On 29 August the Organic Law Reserving to the State the Industry and Trade of Hydrocarbons, with 28 articles, appeared in Extraordinary Official Gazette No. 1,769.'),
  ('p','Al día siguiente, el decreto n.º 1.123 creó Petróleos de Venezuela. Las veintidós concesiones terminaron el 31 de diciembre de 1975. La compensación a las compañías fue de cerca de mil millones de dólares. El artículo 5 dejó abierta una puerta: los contratos de asociación con privados.',
       'The next day, decree No. 1,123 created Petróleos de Venezuela. The twenty-two concessions ended on 31 December 1975. Compensation to the companies was close to one billion dollars. Article 5 left a door open: association contracts with private firms.'),
  ('p','Un año antes ya había ocurrido lo mismo con el hierro. El decreto n.º 580, del 26 de noviembre de 1974, nacionalizó el mineral con efecto desde el 1.º de enero de 1975, y ese día se izó la bandera sobre el Cerro Bolívar. Las convenciones se publicaron en la Gaceta n.º 1.717 Extraordinario el 18 de enero de 1975. Lo que pasó al Estado fue el mineral de hierro, no la siderurgia, aunque a veces se escribe «acero».',
       'A year earlier the same had happened with iron. Decree No. 580, of 26 November 1974, nationalised the ore with effect from 1 January 1975, and that day the flag was raised over Cerro Bolívar. The conventions were published in Extraordinary Gazette No. 1,717 on 18 January 1975. What passed to the State was iron ore, not the steel industry, although “steel” is sometimes written.'),
  ('fig','ban'),
  ('p','Y llegó el 1.º de enero de 1976. En su discurso, Pérez dijo que la bandera sobre el pozo simbolizaba la nacionalización, como la había izado sobre el Cerro Bolívar con el hierro. Dijo también que el petróleo serviría, por fin, para poner término a las desigualdades que su explotación había creado.',
       'Then came 1 January 1976. In his speech, Pérez said that the flag over the well symbolised nationalisation, as he had raised it over Cerro Bolívar with the iron. He also said that oil would at last serve to end the inequalities its exploitation had created.'),
  ('p','Hay un detalle que no cuadra. El discurso oficial dice que fue pronunciado en Cabimas, y el diccionario de la Fundación Polar sitúa el pozo Zumaque I en el campo de Mene Grande. Dejamos las dos versiones tal como están.',
       'One detail does not add up. The official speech says it was delivered in Cabimas, while the Polar Foundation dictionary places the Zumaque I well in the Mene Grande field. We leave both versions as they stand.'),
  ('p','Y queda una ironía. Según un recuento de 2021, el Zumaque I produce todavía unos 20 barriles diarios. Es lo que queda del pozo sobre el que se izó la bandera de la nacionalización. En 1936 se pedía sembrar el petróleo y en 1976 se celebraba tenerlo. Cuánto de aquella siembra se hizo sigue siendo un debate abierto, y esta crónica no pretende cerrarlo.',
       'And an irony remains. According to a 2021 count, Zumaque I still produces about 20 barrels a day. That is what is left of the well over which the flag of nationalisation was raised. In 1936 people asked to sow the oil and in 1976 they celebrated owning it. How much of that sowing was done remains an open debate, and this chronicle does not claim to close it.')]),
]
PAL_T=('Palabras que conviene saber','Words worth knowing')
PALABRAS=[
 ('Concesión','Concession','Permiso del Estado a una compañía para explorar y explotar petróleo en una zona, a cambio de impuestos y regalías.','Permit from the State to a company to explore and exploit oil in an area, in exchange for taxes and royalties.'),
 ('50-50 (fifty-fifty)','50-50 (fifty-fifty)','Principio según el cual el Estado no debía recibir menos de la mitad de las ganancias de la industria, sumando impuestos y regalías.','Principle by which the State should receive no less than half of the industry’s profits, adding taxes and royalties.'),
 ('Economía destructiva','Destructive economy','Expresión de Uslar Pietri para la que consume una riqueza sin renovarla, como la minera.','Uslar Pietri’s expression for an economy that consumes wealth without renewing it, such as mining.'),
 ('OPEP','OPEC','Organización de Países Exportadores de Petróleo, fundada en Bagdad el 14 de septiembre de 1960.','Organization of the Petroleum Exporting Countries, founded in Baghdad on 14 September 1960.')]
MIT_T=('Mitos y verdades','Myths and facts')
MITOS=[
 ('«La Ley del Trabajo de 1936 fue retirada».','Falso: fue reformada y derogada en varias ocasiones, entre 1945 y 1983.','“The Labour Law of 1936 was withdrawn.”','False: it was reformed and repealed several times, between 1945 and 1983.'),
 ('«El 50-50 se aprobó en 1949».','Falso: la reforma del impuesto sobre la renta se sancionó el 12 de noviembre de 1948.','“The 50-50 was passed in 1949.”','False: the income tax reform was passed on 12 November 1948.'),
 ('«En 1975 se nacionalizó el acero».','Falso: se nacionalizó el mineral de hierro, el 1.º de enero de 1975.','“Steel was nationalised in 1975.”','False: iron ore was nationalised, on 1 January 1975.'),
 ('«La frase “sembrar el petróleo” es de Uslar Pietri y de nadie más».','Matizado: él la publicó en 1936, pero hay quien rastrea la idea hasta Alberto Adriani. El pasaje exacto no se ha encontrado.','“The phrase ‘sowing the oil’ is Uslar Pietri’s and no one else’s.”','Nuanced: he published it in 1936, but some trace the idea to Alberto Adriani. The exact passage has not been found.')]
LIN_T=('Línea de tiempo','Timeline')
LINEA=[
 ('1914','El pozo Zumaque I entra en producción el 31 de julio.','1914','The Zumaque I well goes into production on 31 July.'),
 ('1936','14 de julio: editorial «Sembrar el petróleo». 16 de julio: Ley del Trabajo. 14 de diciembre: huelga petrolera.','1936','14 July: editorial “Sowing the Oil.” 16 July: Labour Law. 14 December: oil strike.'),
 ('1943','Ley de Hidrocarburos, 13 de marzo.','1943','Hydrocarbons Law, 13 March.'),
 ('1945','Decreto de la Junta del 31 de diciembre aplica el 50-50.','1945','Junta decree of 31 December applies the 50-50.'),
 ('1948','12 de noviembre: reforma del impuesto sobre la renta. 24 de noviembre: golpe contra Gallegos.','1948','12 November: income tax reform. 24 November: coup against Gallegos.'),
 ('1959','Abril: Primer Congreso Árabe del Petróleo, El Cairo.','1959','April: First Arab Petroleum Congress, Cairo.'),
 ('1960','10 al 14 de septiembre: Conferencia de Bagdad y fundación de la OPEP.','1960','10 to 14 September: Baghdad Conference and founding of OPEC.'),
 ('1974','26 de noviembre: decreto n.º 580 sobre el hierro.','1974','26 November: decree No. 580 on iron ore.'),
 ('1975','1.º de enero: el Estado toma el hierro. 29 de agosto: ley de nacionalización petrolera. 30 de agosto: decreto de PDVSA.','1975','1 January: the State takes iron ore. 29 August: oil nationalisation law. 30 August: PDVSA decree.'),
 ('1976','1.º de enero: acto de nacionalización en el pozo Zumaque I.','1976','1 January: nationalisation ceremony at the Zumaque I well.')]
FUE_T=('Fuentes','Sources')
FUENTES=[
 'Uslar Pietri, Arturo. «Sembrar el petróleo». Ahora, Caracas, 14 de julio de 1936. Consultada una reproducción de la Universidad de Los Andes; no se vio el ejemplar original del periódico.',
 'Gaceta Oficial n.º 5.152 Extraordinario, 16 de julio de 1936 (Ley del Trabajo); n.º 1.769 Extraordinario, 29 de agosto de 1975 (ley de reserva de los hidrocarburos); n.º 1.717 Extraordinario, 18 de enero de 1975 (hierro). Citadas por sus referencias; no se consultó el texto original de cada Gaceta.',
 'Convenio de creación de la OPEP, Bagdad, 14 de septiembre de 1960. Naciones Unidas, Treaty Series, vol. 443, n.º 6363. Consultado.',
 'OPEP. OPEC: 60 years and beyond (2020); discurso institucional sobre El Cairo, 2019. Consultados.',
 'Pérez, Carlos Andrés. Discurso del 1.º de enero de 1976, publicado en Comercio Exterior (Bancomext). Consultado.',
 'Fundación Empresas Polar. Diccionario de Historia de Venezuela, entradas «Fifty-Fifty» y «Zumaque 1». Consultadas.',
 'IESA. «Venezuela: a un siglo de Zumaque I» (2014). Universidad Metropolitana. La nación petrolera: Venezuela, 1914-2014. González Cruz, Diego J. Barriles de papel n.º 208 (CEDICE, 2021). Salazar Zaíd, Iván J. «El Zumaque N.º 1», Perspectivas n.º 10 (2017).',
 'Oficina del Historiador de Estados Unidos. Foreign Relations of the United States 1958-1960, vol. IV, doc. 314. Sorkhabi, Rasoul. «OPEC at 60», AAPG Explorer (2020). EBSCO Research Starters, «First OPEC Meeting».',
 'Guía de lectura, no fuente: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Filadelfia: Wharton School, University of Pennsylvania, 1979.',
 'No consultados: el original de la Gaceta de 1936, el pasaje de Alberto Adriani sobre la frase, los decretos 580 y 1.123 en su texto completo y los debates de 1948.',
 'Las ilustraciones de esta crónica son simuladas, generadas con IA, y no son fotografías de archivo.']
FUENTES_EN=[
 'Uslar Pietri, Arturo. “Sembrar el petróleo.” Ahora, Caracas, 14 July 1936. A reproduction by the Universidad de Los Andes was consulted; the original newspaper copy was not seen.',
 'Official Gazette No. 5,152 Extraordinary, 16 July 1936 (Labour Law); No. 1,769 Extraordinary, 29 August 1975 (hydrocarbons reservation law); No. 1,717 Extraordinary, 18 January 1975 (iron ore). Cited by their references; the original text of each Gazette was not consulted.',
 'Agreement creating OPEC, Baghdad, 14 September 1960. United Nations, Treaty Series, vol. 443, No. 6363. Consulted.',
 'OPEC. OPEC: 60 years and beyond (2020); institutional speech on Cairo, 2019. Consulted.',
 'Pérez, Carlos Andrés. Speech of 1 January 1976, published in Comercio Exterior (Bancomext). Consulted.',
 'Fundación Empresas Polar. Diccionario de Historia de Venezuela, entries “Fifty-Fifty” and “Zumaque 1.” Consulted.',
 'IESA. “Venezuela: a un siglo de Zumaque I” (2014). Universidad Metropolitana. La nación petrolera: Venezuela, 1914-2014. González Cruz, Diego J. Barriles de papel No. 208 (CEDICE, 2021). Salazar Zaíd, Iván J. “El Zumaque N.º 1,” Perspectivas No. 10 (2017).',
 'Office of the Historian of the United States. Foreign Relations of the United States 1958-1960, vol. IV, doc. 314. Sorkhabi, Rasoul. “OPEC at 60,” AAPG Explorer (2020). EBSCO Research Starters, “First OPEC Meeting.”',
 'Reading guide, not a source: Valente, Cecilia M. The Political, Economic, and Labor Climate in Venezuela. Philadelphia: Wharton School, University of Pennsylvania, 1979.',
 'Not consulted: the original 1936 Gazette, Alberto Adriani’s passage on the phrase, decrees 580 and 1,123 in full text, and the 1948 debates.',
 'The illustrations in this chronicle are simulated, AI-generated, and are not archival photographs.']
FICHA={'es':{'titulo':'Sembrar el petróleo','sub':'Venezuela · 1936 a 1976','pie':'Resumen de la crónica; no se contrastó con documento de archivo.','filas':[
  ('Periodo','14 de julio de 1936 al 1.º de enero de 1976'),
  ('Frase','«Sembrar el petróleo», Arturo Uslar Pietri, diario Ahora, 1936'),
  ('Ley clave','Ley Orgánica que Reserva al Estado la Industria y el Comercio de los Hidrocarburos, 29 de agosto de 1975'),
  ('Reparto','50-50: ley de 1943, decreto de 1945, reforma del 12 de noviembre de 1948'),
  ('Fundación de la OPEP','Bagdad, 10 al 14 de septiembre de 1960'),
  ('Acto final','Pozo Zumaque I, 1.º de enero de 1976'),
  ('Pregunta abierta','¿De quién es la frase? Adriani o Uslar'),
  ('Documento de archivo','No consultado')]},
 'en':{'titulo':'Sowing the Oil','sub':'Venezuela · 1936 to 1976','pie':'Summary of the chronicle; not checked against an archive document.','filas':[
  ('Period','14 July 1936 to 1 January 1976'),
  ('Phrase','“Sowing the oil,” Arturo Uslar Pietri, newspaper Ahora, 1936'),
  ('Key law','Organic Law Reserving to the State the Industry and Trade of Hydrocarbons, 29 August 1975'),
  ('The split','50-50: law of 1943, decree of 1945, reform of 12 November 1948'),
  ('Founding of OPEC','Baghdad, 10 to 14 September 1960'),
  ('Final act','Zumaque I well, 1 January 1976'),
  ('Open question','Whose phrase is it? Adriani or Uslar'),
  ('Archive document','Not consulted')]}}
