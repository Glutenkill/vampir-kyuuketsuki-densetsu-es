import json, sys
BASE = '/home/claude/vampir_src/repo_ref/work/translation'

B = {}
B['000'] = """, mi señor...
Mi amo y señor... Sus órdenes...
Mi cuerpo es mi sustento, y las articulaciones me duelen.
¿Ya me hago viejo...? Me saca de quicio.
Siempre te obedeceré, amo...
Parece que no pegué ojo. Estoy hecho polvo...
No me digas que he estado sonámbulo...
¿Qué demonios estás haciendo?
¡Eh, eh, tranquilo! Buenas tardes, digo.
Preparando el espectáculo de calle de hoy. Je, je...
Soy Jeremy. Montar espectáculos es mi trabajo.
Y que los polis me chillen también.
Parece que hacer trucos en la calle no está permitido.
¡Bah, que se vayan al diablo! ¡Mira mi número y ríete!
Qué tipo más raro...
¡Eh, eh! ¿«Tipo raro» y ya está?
Ven a mirar más tarde también, ¿vale?
¡Verás un número de lanzamiento de cuchillos lleno de emoción!
¡Nada, nada! Te he dicho que sigo montando.
Oye,
, ¡mi buen señor!
Mientras estés en Londres, no te pierdas
mi número, ¡o te arrepentirás!
¡Y las propinas siempre son bienvenidas!
¡Hola,
!
¡Nos seguimos encontrando! ¿No es esto
lo que llaman un encuentro del destino, eh?
Ah, olvídalo, no contestes. Hasta yo creo
que ese chiste fue siniestro. ¡Perdón, perdón, ja, ja!
Oye. Tienes cara de agotado, amigo.
Yo también. Hoy lo dejo.
Ven a la calle principal de día para mi número.
Así que eres artista callejero...
Así es. Bueno, me voy a casa. Nos vemos.
¿Quieres verme en toda mi gloria? ¡Ven de día!
Sígueme cuanto quieras, no tengo escondite secreto.
Soy yo, Jeremy, ¿lo ves?
Buena noche, ¿eh? Apetece ponerse melancólico.
Je, supongo que no es mi estilo, ¿verdad?
Buena noche, ¿eh? ¿Va todo bien?
Oye, tienes algo en la cabeza, ¿verdad?
<Algo así...>
<Ocúpate de tus asuntos>
Ya lo sabía. Mira, conozco a todo tipo de gente,
así que me doy cuenta, ¿sabes?
Así que hasta alguien como tú tiene preocupaciones, eh.
Ah, ¿sí? Entonces esa cara seria
debe de ser la que te dio la naturaleza.
Una buena carcajada ayuda de vez en cuando, ¿eh?
¿Preocuparte por un desconocido? Qué tipo más raro.
¿Pero no es normal? ¡Preocuparse no cuesta
un penique, después de todo! Je, je, je...
¡Pasen y vean! Damas, caballeros, niños y niñas,
¡vengan a ver! Yo, Jeremy, les traigo
un espectáculo callejero lleno de emoción y risas.
Si les gusta, dejen una propina de corazón
en la lata de aquí, ¡con un tintineo!
O el crujido de un billete, ¡también vale!
(Hmm, bastante ágil. Como sirviente,
podría resultar útil...)
¡Oh! ¿A quién veo? ¡El señor de antes!
¡Viniste a verme en toda mi gloria!
¡Ooh! Vale, hoy me lo voy a dar todo.
Ja, ja, ¿te gusta tanto mi número?
¡Pues mira estos palos ardientes!
Contempla al mejor malabarista de Londres, Jeremy,
¡que los lanza como le da la gana!
¡Oh,
!
¿Otra vez por aquí?
¿Te gusta un espectáculo, eh? Debes de tener tiempo de sobra.
Bueno, da igual. Los clientes siempre son bienvenidos.
Oye.
Digas lo que digas, vienes mucho por aquí.
Me han dicho que has estado recorriendo toda la ciudad.
<Es parte de mi trabajo>
<No preguntes>
¡Oh, un detective o algo así? Qué elegante.
A diferencia de mí, tú eres el cerebrito, ja, ja.""".split('\n')

B['001'] = """Perdona... Pero mejor evita
cualquier cosa peligrosa, ¿eh? Hazme caso.
Oye, ¿qué tal?
Verte entre la multitud se está
volviendo habitual. Je, je.
Yo, de momento, solo soy un artista de tres al cuarto.
Pero algún día quiero triunfar de verdad.
Oh... ¿Puedo hacer algo por ti?
Fuera del trabajo, solo soy un chico normal con sueños.
Hago mi número en la plaza de la calle principal.
Soy bastante bueno, si lo digo yo. ¡Ven a verlo!
Ah, eres tú. Ven a la calle principal.
En casa solo como y duermo, ¿sabes?
Oh,
, ¡mi buen señor!
¿Qué pasa? En casa no hago mi número, ¿sabes?
, mi buen señor.
¿Necesitas algo? Porque yo no necesito nada.
.
¿Quieres pasar? Quédate y charlemos un rato.
No es que tenga nada. ¡Estoy sin blanca!
, eres tú.
Seguro que te gusta visitar casas ajenas, ¿eh?
Bueno, da igual. Yo soy soltero.
A veces se hace solitario, ¿sabes? Gracias.
¡Vaya, hola! Hacía tiempo que no te veía, amigo.
Buenas tardes. ...¿Y tú eres?
Soy Jeremy, malabarista.
Alegrar las calles grises con mi número, ese es mi trabajo.
Ja, ja, ja, eres todo un personaje...
¡Así es, hacer reír a la gente es mi misión!
Lo haré, si tengo tiempo.
Ven a la calle principal.
¡Siempre te estaré esperando!
...¿O resulta raro viniendo de un tipo?
Mientras estés en Londres, no te pierdas
mi número, ¡o te arrepentirás!
¡Y las propinas siempre son bienvenidas!
Ya veo. Así que eres artista callejero. Qué divertido.
¿Qué pasa, amigo, te has enamorado de mí o qué?
¿Me has estado siguiendo? Ja, ja, era broma.
¡Demuéstralo con una propina mañana, de día!
!
¿Qué tal va? Pásate de vez en cuando, ¿eh?
<Sí, la verdad...>
<No, la verdad es que no>
Bueno, no es asunto mío.
Gracias. Qué amable preocuparte por mí.
Oye, no hay de qué. ¡Preocuparse no cuesta
un penique, después de todo! Je, je, je...
(Este joven vive con un sueño...
Si yo también tuviera esperanza en vez de batallas...)
¡Oh! ¿A quién veo? ¡Pero si
¡Viniste a verme en toda mi gloria!
¡Me conmueves! Vale, hoy me lo voy a dar todo.
¡Has vuelto!
Oye,
...¿O es que tu nombre suena demasiado cercano?
<Es mi trabajo>
<...>
A diferencia de mí, tú eres el cerebrito, ja, ja.
Ups... perdón. Supongo que no debí
preguntar, ¿verdad? No preguntaré más. Lo siento.
Pero algún día me encantaría triunfar.
Ah, eres tú. Yaaawn, qué sueño...
¿Quieres hablar? Ven a la plaza de la calle principal.
Oh,
No es que tenga nada. ¡Estoy sin blanca!
! ¡Mira quién es!
Me alegra que hayas venido.
Eres bienvenido cuando quieras, así que no seas tímido.
Vaya, eres tú. Yaaawn
...
¿Qué pasa, a estas horas de la noche?
Jeremy, por favor. Necesito tu ayuda.
Hay algo que debo hacer
¿Qué es lo que necesitas, en todo caso?
¡Waaah! ¿Qué haces? ¡Para! ¡Noooo!
Te lo compensaré, Jeremy
, mi amo... ¿Qué debo hacer?""".split('\n')

B['002'] = """Vamos, dime lo que necesites.
Yaaawn... Qué sueño.
Anoche soñé que me metía en una pelea enorme.
Era tan fuerte que parecía que no era humano.
Amo, mándame como quieras...
No sé por qué, pero últimamente me siento torpe.
¿Un mendigo enfermo? Eso no tiene gracia.
Perdone, buen caballero.
Soy Wally, un pobre mendigo desgraciado.
Por favor, algo de ayuda.
...Toma esto.
¿Es que no trabajas?
Je, je, je, muchas gracias, señor.
Oh, sí que trabajo. Este es mi trabajo.
Sacarle dinero a la gente cuesta más de lo que parece.
Bueno, lo mismo la próxima vez. Je, je.
¿No me das algo?
Vaya, señor. Buenos días.
Yo también voy de camino al trabajo.
Usted también lo tiene difícil cada día, señor.
¡Señor, señor, señor! Buenos días.
Hoy los dos estamos sanos y fuertes. Qué suerte.
La salud es lo que más importa a una persona.
¿Volviendo del trabajo, buen señor?
Soy un pobre mendigo sin cama para esta noche.
Así que también hay mendigos en Londres.
No es mucho, pero quédeselo.
Je, je, je, muchas gracias.
Hay mendigos en todas las ciudades, señor.
Eso sí, yo soy casi el único mendigo profesional.
¿Tienes algo para mí?
Oiga, señor.
Soy yo, Wally, el mendigo profesional.
Hoy también ha trabajado duro, ¿eh?
Yo estoy a punto de cerrar mi puesto.
Pero si da ahora, lo acepto.
Buenas tardes, señor.
Siempre le veo ocupado. Yo también lo estaba.
Trabajé hasta quedar agotado.
Soñaba con viajar con lo que ganaba.
Quería conocer tierras que nunca había visto.
Pero ahora solo soy un mendigo.
Vaya, buenos días, señor.
Hoy no tengo nada para comer, ya ve.
Y, para colmo, tampoco tengo dónde dormir.
Me vendría muy bien algo de caridad.
Un mendigo, ¿eh? Muy bien.
Tome. No es mucho, pero llévelo.
Gracias, buen señor.
No se olvide de mí, ¿eh? Me llamo Wally.
Siempre estoy aquí mismo.
Vaya, señor, nos volvemos a ver.
Este sitio es mi lugar de trabajo, ya ve.
Mucha gente que pasa, y tiendas también.
Usted otra vez... Muy bien.
Gracias, como siempre, buen señor.
No se olvide de mí la próxima vez, ¿eh?
La caridad es bienvenida las veces que sea en un día.
Buenas tardes, señor.
Ya que ha pasado por aquí, ¿eh?
¿Podría darme algo, por favor?
Trabajar siempre en el mismo sitio aburre.
La gente del circo y de las compañías lo tiene bien.
Pueden ir a todo tipo de lugares.
Oiga, ¿no cree usted lo mismo, señor?
¡Oh, nos volvemos a ver hoy! ¿Cómo está, señor?
Yo también estoy bien. Mire, he reunido bastante.
La próxima buena cosecha, las bebidas corren de mi cuenta.
Ah, me encantaría irme a algún lugar lejano.
De verdad me gustaría viajar...
Oh, vaya, que vengas a un sitio como este.
Aquí es donde duermo. Mi dulce hogar.
Dicho esto, sigo siendo un mendigo, ¿sabes?
¿Me das algo, por favor?
Pedir limosna aquí podría ser mala idea.
Se armaría un lío por ella, ya ve.
Bueno, bueno, señor, gracias por la visita a casa.
Aquí está muy apretado, así que quedemos en la oficina.
...¿Suena elegante, dicho así?
Oh, señor. Bienvenido.""".split('\n')

B['003'] = """¿Quieres subir? No es que haya techo.
Bueno, pásate cuando quieras.
No es que tenga otra cosa que hacer.
Pobre hombre. Por favor, toma esto.
¿Pero no trabajas en absoluto?
Extiende la manta, siéntate junto a la calle... listo.
Vale, abierto. ¡Una moneda, por favor!
Así que también hay mendigos en Londres.
No es mucho, pero por favor tómelo.
Aquí tiene, no es mucho, pero tómelo.
Oh, eres tú... Muy bien.
¿Te has encariñado conmigo, eh?
Tú otra vez... Oh, muy bien.
Aquí tiene, no es mucho.
Ah, me encantaría irme a algún lugar lejano.
¿No sería bonito viajar, eh?
Dame algo, por favor, ¿quieres?
Bueno, bueno, señor, ¿una visita a casa, eh?
Ojo, aquí no hay nada que ofrecerle.
Oiga, señor. ¿Necesita algo?
Lo que significa que ha venido a darme algo, ¿eh?
Incluso un hombre así puede resultar de alguna utilidad.
Wally, lo siento.
Debo pedirte prestada tu fuerza
¿Qué...
.
Me pregunto si de verdad servirá de algo
Tus órdenes...
...
Ese asesino del que habla la gente por aquí,
Jack el Destripador... ¿Has oído hablar de él?
Je, je, je.
Verás, yo sé quién es realmente el Destripador.
Oye, tú también querrías saberlo, ¿verdad?
Quién es realmente Jack el Destripador...
Soy corredor de información, ¿sabes?
Y la buena información vale buen dinero.
Oh, eres tú.
¿Has oído algo interesante?
Mira, confía en lo que te digo.
Oye, este no es sitio para hablar.
Dejémoslo para otra ocasión.
Ah, eres tú.
Bueno, si quieres hablar, hagámoslo en el pub.
Charlar de pie en un sitio como este
nos hace destacar como un pulgar dolorido...
Si quieres oír toda la historia,
pásate por el pub.
Este es mi escondite secreto número 1.
Prefiero no llamar la atención, ¿sabes?
así que haz el favor de largarte.
Perdona, pero prefiero que no vengas
aquí a buscarme tanto.
Si quieres hablar, hagámoslo en el pub.
Bueno, pasa.
Estoy a punto de despedirme de este tugurio
y mudarme a un nuevo escondite.
Así que has venido a visitar a un hombre en su casa.
Espero que al menos hayas traído un regalito.
No te miento, ¿sabes?
De verdad sé dónde se esconde Jack,
¡lo juro!
A ti te interesa Jack, ¿verdad?
¿Ese asesino, Jack el Destripador?
¿De verdad sabes algo?
Claro que sí.
(Algo en él huele a chamuscado...)
Vaya, eres insistente, ¿eh?
¿Otra vez preguntando por Jack hoy?
Bueno, como me dedico al negocio de la información,
mientras me paguen, quizá
te diga lo que sé.
¿Dinero, eh?
Puedo darte todo el que quieras.
Oho. Hablas como un hombre rico.
Qué generoso eres.
Vale, reúne 900 libras.
Entonces te lo diré.
Bien, has traído el dinero.
Muy bien, te lo diré.""".split('\n')

B['004'] = """Bueno, por 900 libras
te daré información que vale cada penique.
Hay una casa de juego debajo del pub.
Ve allí primero.
Di solo dos palabras al crupier:
«Rosa Negra»,
y te dejará entrar.
Ve a la casa de juego de abajo.
Luego echa un vistazo a todo tipo de cosas
con tus propios ojos.
¡Buena suerte!
No lo olvides: «Rosa Negra».
Tu sangre... La tomaré para mí.
¡¿Q-quién anda ahí?!
¡¿Qué demonios estás haciendo?!
A partir de hoy, trabajarás como mi sirviente.
¡¡Gyaaahiiieeeeeee!!
Incluso gente como tú
servirá bastante bien de sirviente.
Oye, hay un nombre del que todo el pueblo susurra.
¡Bienvenido a mi escondite secreto
número 1!
O eso es lo que parece, en todo caso.
¿De verdad conoces a ese Jack?
(Esto parece un poco sospechoso...)
Te traeré todo el dinero que haga falta.
Tu sangre... La tomaré.
A partir de hoy, me gustaría que
me ayudaras con mi trabajo, por favor.
Alguien como tú, creo,
que dedique su tiempo a ayudarme
podría beneficiar más a todos.
Concédeme tu sabiduría, mi señor...
Ahora, mándame como quieras...
Me duele el cuerpo y no me explico por qué.
Difícilmente me habré caído de la cama...
Por favor, dame tus órdenes...
¿Qué me habrá pasado...?
El cansancio empeora cada vez que duermo...
Ah, ¿y usted quién es?
Perdone, estaba leyendo...
No, no se preocupe.
Acabo de mudarme aquí y he venido a saludar.
.
Encantado de conocerle.
Qué cortés. Soy Matthew, maestro.
Educo a mis alumnos para que sean hombres modernos de bien.
Me enorgullezco de mi trabajo.
(Para mí, los humanos
son todos iguales, eso sí.)
¿No tiene trabajo al que ir?
Buenos días, eh...
Perdone. Estaba absorto en mis pensamientos...
Lo siento, le he molestado.
Me retiro.
¡Vaya! Qué agradable sorpresa.
Me alegra verle con buena cara.
Mis días también han sido buenos, gracias.
Pensando en aprender, guiando a mis alumnos hacia la verdad.
Es una buena vida.
Buenas tardes.
¿Hm? Ah... Buenas tardes.
Perdone, estaba leyendo un libro...
Ah, mis disculpas.
Entonces, ¿qué está leyendo?
Un texto especializado. Un libro de ciencia.
¡Una época de progreso técnico, ideal para estudiar!
Me molesta incluso el tiempo que paso caminando.
...No parece muy interesado.
Tengo prisa, así que me marcho.
Ah, buenas tardes... ¿Quién es usted otra vez?
Buenas tardes... Eh, ¿señor...?
Perdone, estaba absorto en mi lectura...
No, de verdad, mis disculpas. Hablemos en otro momento.
Murmura, murmura... La ciencia es realmente maravillosa.
Podría leer en casa con calma...
Ah,
! Buenas tardes.
Me he asegurado de recordar su nombre.
<¿Hoy no lee un libro?>""".split('\n')

ok = True
for k, lines in B.items():
    path = f'{BASE}/en/done/M1_C_M1_STC_{k}.en.json'
    path = path.replace('M1_C_M1_STC', 'M2_C_M2_STC')
    en = json.load(open(path, encoding='utf-8'))
    if len(lines) != len(en):
        print('MISMATCH', k, len(lines), len(en)); ok = False
        continue
    out = [{'id': e['id'], 'es': s} for e, s in zip(en, lines)]
    json.dump(out, open(f'{BASE}/es/done/M2_C_M2_STC_{k}.es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', k, len(out))
sys.exit(0 if ok else 1)
