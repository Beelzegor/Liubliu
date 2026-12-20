"""Más tarjetas para Descubrir. Una por línea; campos separados por |. La app evita repetir hasta agotar las no vistas."""
from base import fr,oi,tr,di,cu,je,mi
# ruso | español | nota | escena | voz
FR='''Как ска'жешь.|Como digas.|Para ceder sin discutir. Con tono seco, suena a «tú sabrás».||f
Я ско'ро приду'.|Pronto llego.|ско'ро es «dentro de poco». Para algo inmediato: сейча'с.|puerta|m
Я не про'тив.|No me opongo.|Es un «por mí, bien». Al revés: Я про'тив, estoy en contra.||f
Всё бу'дет хорошо'.|Todo va a salir bien.|La frase de consuelo más usada en ruso.|te|f
Подожди' мину'тку.|Espera un minutito.|мину'тка es el diminutivo de мину'та, y lo hace más amable.|reloj|f
Я тебя' не слы'шу.|No te oigo.|Muy útil en una videollamada que se corta.|telefono|m
У меня' се'ла батаре'я.|Se me acabó la batería.|La batería «se sentó»: сесть es sentarse.|telefono|f
Созвони'мся!|¡Hablamos por teléfono!|Una despedida de todos los días. Promete una llamada sin fijar cuándo.|telefono|m
Я по тебе' скуча'ю.|Te extraño.|скуча'ть solo es «aburrirse». Con по y la persona, es extrañar.|noche|f
Будь здоро'в!|¡Salud!|Cuando alguien estornuda. A una mujer: Будь здоро'ва!||m
Прия'тного аппети'та!|¡Buen provecho!|Se dice a cualquiera que esté comiendo, también a desconocidos.|te|f
О'чень вку'сно!|¡Está muy rico!|Dicho a quien cocinó, abre la puerta a una segunda ración.|te|m
Я нае'лся.|Estoy lleno.|Una mujer dice я нае'лась. Puede que igual te sirvan más.|te|m
Угоща'йся!|¡Sírvete!|Para ofrecer comida a un amigo. A varios: угоща'йтесь.|te|f
Осторо'жно, горячо'!|¡Cuidado, está caliente!|горячо' es para lo que quema al tocarlo. Para el clima: жа'рко.|te|f
Мне жа'рко.|Tengo calor.|«A mí, caluroso». Igual que мне хо'лодно.|ventana|m
На у'лице идёт снег.|Afuera está nevando.|на у'лице es «en la calle» y también «afuera».|ventana|f
Не забу'дь зонт.|No olvides el paraguas.|забу'дь es una orden; не забу'дь, un recordatorio.|puerta|f
Где тут туале'т?|¿Dónde está el baño?|тут es «aquí», más coloquial que здесь.||m
Я заблуди'лся.|Me perdí.|Una mujer dice я заблуди'лась.|patio|m
Помоги'те, пожа'луйста.|Ayúdeme, por favor.|A un amigo: помоги', sin -те.|patio|f
Я здесь пе'рвый раз.|Es mi primera vez aquí.|пе'рвый раз: primera vez. второ'й раз: segunda.|metro|m
Како'й авто'бус идёт в центр?|¿Qué autobús va al centro?|Los autobuses «van a pie» en ruso: идёт.|patio|f
Мы опозда'ли на по'езд.|Perdimos el tren.|опозда'ть es llegar tarde. Al tren se llega tarde «на».|tren|f
Э'то ме'сто за'нято?|¿Está ocupado este asiento?|Si está libre: Нет, свобо'дно.|tren|m
Я выхожу' на сле'дующей.|Me bajo en la próxima.|Falta остано'вке, parada, pero nadie la dice.|metro|f
Осторо'жно, две'ри закрыва'ются.|Cuidado, las puertas se cierran.|La voz del metro de Moscú dice esto en cada estación.|metro|m
Како'й сего'дня день?|¿Qué día es hoy?|Para la fecha: Како'е сего'дня число'?|reloj|f
Уже' так по'здно?|¿Ya es tan tarde?|так refuerza: tan tarde, tan lejos, tan rico.|reloj|f
У нас ещё есть вре'мя.|Todavía tenemos tiempo.|ещё есть: aún queda. Al revés: уже' нет.|reloj|m
Я просну'лся в пять утра'.|Me desperté a las cinco de la mañana.|Una mujer dice я просну'лась.|reloj|m
Не могу' усну'ть.|No puedo dormirme.|усну'ть es quedarse dormido; спать es dormir.|noche|f
Сла'дких снов!|¡Dulces sueños!|Después de Споко'йной но'чи, entre gente cercana.|noche|f
Мне присни'лся стра'нный сон.|Tuve un sueño extraño.|El sueño «se me soñó». Él hace la acción, no tú.|noche|m
Что э'то за звук?|¿Qué es ese sonido?|Что э'то за… pregunta qué clase de cosa es.|noche|f
Не бо'йся, я ря'дом.|No tengas miedo, estoy a tu lado.|ря'дом es «al lado», también en sentido figurado.|noche|m
Закро'й окно', ду'ет.|Cierra la ventana, entra corriente.|ду'ет: sopla. Mucha gente en Rusia evita las corrientes.|ventana|f
Откро'й, э'то я.|Abre, soy yo.|«Soy yo» es «esto yo»: э'то я.|puerta|m
Кто после'дний?|¿Quién es el último?|La pregunta al llegar a una cola. El que contesta va delante de ti.|puerta|f
Мо'жно ка'ртой?|¿Puedo pagar con tarjeta?|Con qué pagas: ка'ртой. En efectivo: нали'чными.||m
Ско'лько с меня'?|¿Cuánto le debo?|Literalmente, «cuánto de mí». Muy común en la caja.||f
Паке'т не ну'жен.|No necesito bolsa.|En la caja te preguntarán: Паке'т ну'жен?||m
Я про'сто смотрю'.|Solo estoy mirando.|Para la vendedora que te ofrece ayuda.||f
Мне нра'вится твоя' ку'ртка.|Me gusta tu chaqueta.|Es ella la que gusta, por eso твоя' ку'ртка no cambia.|patio|f
Тебе' идёт.|Te queda bien.|идти' también es «quedar bien» la ropa o un color.||f
Я переду'мал.|Cambié de opinión.|пере- da la idea de hacer algo de nuevo: volver a pensarlo.||m
Договори'лись!|¡Trato hecho!|También cierra cualquier plan: «quedamos así».|telefono|f
Мне пора'.|Tengo que irme.|пора' es «ya es hora». No hace falta decir de qué.|puerta|m
Бы'ло прия'тно пообща'ться.|Fue un gusto conversar.|Para despedirte de alguien que acabas de conocer.|te|f
Переда'й приве'т ма'ме.|Saluda a tu mamá.|A quien va el saludo: ма'ме, бра'ту, сестре'.|telefono|m
Дава'й на «ты».|Tuteémonos.|Suele proponerlo la persona mayor.|te|f
Я пло'хо говорю' по-ру'сски.|Hablo mal ruso.|Dila una vez y luego sigue hablando. Suele ayudar.||m
Как э'то бу'дет по-ру'сски?|¿Cómo se dice esto en ruso?|Señala la cosa y pregunta. Funciona con todo.||f
Я зна'ю э'то сло'во.|Conozco esta palabra.|знать sirve para saber y para conocer.||m
Я забы'л сло'во.|Se me olvidó la palabra.|Da tiempo para pensar. Una mujer: я забы'ла.||m
Мо'жно ещё раз?|¿Otra vez, por favor?|Corto y amable. Vale para repetir una frase o un té.||f
Что ты име'ешь в виду'?|¿Qué quieres decir?|име'ть в виду' es tener algo en mente.|te|f
Ты прав.|Tienes razón.|A una mujer: ты права'. A usted o a varios: вы пра'вы.||f
Я так не ду'маю.|No creo.|Más suave que decir нет. Muy útil para no estar de acuerdo.||m
Мо'жет быть.|Quizás.|Literalmente, «puede ser». A veces es un «no» educado.||f
Посмо'трим.|Ya veremos.|«Miraremos». Igual de evasivo que en español.|reloj|m
Наконе'ц-то!|¡Por fin!|El -то del final le pone emoción.|puerta|f
Не мо'жет быть!|¡No puede ser!|Para algo increíble, bueno o malo.||f
Я так рад тебя' ви'деть!|¡Qué alegría verte!|Una mujer dice я так ра'да.|patio|m
Поздравля'ю!|¡Felicidades!|Falta «con qué»: Поздравля'ю с днём рожде'ния!|te|f
Мне о'чень жаль.|Lo siento mucho.|Para una mala noticia. Para disculparte: извини'.||f
Не пережива'й.|No te preocupes.|Entre amigos. Algo más tierno que не волну'йся.|te|m
Держи'сь!|¡Ánimo, aguanta!|Literalmente «agárrate». Se dice a quien pasa un mal momento.||f
Уда'чи!|¡Suerte!|Es «de suerte»: falta жела'ю, deseo.||m
Я горжу'сь тобо'й.|Estoy orgulloso de ti.|Orgulloso «con» alguien: тобо'й, ва'ми.||m
Оста'вь меня' в поко'е.|Déjame en paz.|Es fuerte. поко'й es calma, reposo.||f
Мне ску'чно.|Estoy aburrido.|Se escribe con чн y se oye «skúshna».|ventana|m
Я за'нят.|Estoy ocupado.|Una mujer: я занята'. Fíjate en el acento.|telefono|m
Дава'й быстре'е!|¡Date prisa!|дава'й empuja: vamos, anda, dale.|reloj|f
Не спеши'.|No te apures.|Lo contrario de дава'й быстре'е.|reloj|m
Кот опя'ть не спит.|El gato otra vez no duerme.|опя'ть es «otra vez», con algo de queja.|gato|f
Не тро'гай кота'.|No toques al gato.|кот pasa a кота', porque es un ser vivo.|gato|m
Он не куса'ется.|No muerde.|Lo dicen todos los dueños de perros.|patio|f
Лифт сно'ва слома'лся.|El ascensor se volvió a dañar.|сно'ва: de nuevo, sin queja. опя'ть suele llevarla.|ascensor|m
Вам на како'й эта'ж?|¿A qué piso va?|La pregunta del ascensor. Contesta: На пя'тый.|ascensor|f
Я подниму'сь пешко'м.|Subo a pie.|подня'ться: subir. пешко'м: andando.|ascensor|m
Сосе'ди опя'ть шумя'т.|Los vecinos otra vez hacen ruido.|De noche es buen motivo para tocarles la pared.|noche|f
Вы не туда' попа'ли.|Se equivocó de número.|Literalmente «no cayó usted ahí».|telefono|f
Перезвони' мне.|Devuélveme la llamada.|пере- y звони'ть: llamar de vuelta.|telefono|f
Я тебе' напишу'.|Te escribo.|Es futuro: lo haré una vez. La vida entera cabe en un chat.|telefono|m
Скинь а'дрес.|Pásame la dirección.|ски'нуть es «tirar»: en un chat, mandar.|telefono|m
Интерне'т не рабо'тает.|No funciona internet.|рабо'тать también es funcionar.||f
Что ты де'лаешь?|¿Qué haces?|La respuesta más común: Ничего'.|telefono|f
Чем могу' помо'чь?|¿En qué puedo ayudarle?|La oirás en tiendas y hoteles.||f
Дава'й познако'мимся.|Vamos a presentarnos.|Luego viene: Меня' зову'т…|te|m
У меня' мно'го дел.|Tengo muchas cosas que hacer.|дел viene de де'ло, asunto, como en Как дела'?|reloj|f
Сего'дня выходно'й.|Hoy es día libre.|El fin de semana: выходны'е, los días «de salida».|ventana|m
Я живу' оди'н.|Vivo solo.|Una mujer: я живу' одна'.|ventana|m
Я в э'том не уве'рен.|No estoy seguro de eso.|Una mujer: не уве'рена.||m
Э'то не моё де'ло.|No es asunto mío.|Si te preguntan de más: Э'то не твоё де'ло. Suena duro.||f
Всё равно' спаси'бо.|Gracias de todos modos.|Aunque no te hayan podido ayudar.||m
Бы'ло бы здо'рово!|¡Sería genial!|бы convierte «fue» en «sería».||f
Како'й у'жас!|¡Qué horror!|Se usa también en broma, para cosas pequeñas.||f
Где мои' очки'?|¿Dónde están mis lentes?|очки' siempre va en plural, como «gafas».||m
Они' у тебя' на голове'.|Los tienes en la cabeza.|La respuesta a la tarjeta de los lentes.||f
Дай пять!|¡Choca esos cinco!|Literalmente «da cinco». Idéntico a la idea en español.||m
Ещё не ве'чер.|Aún no está todo dicho.|«Todavía no es de noche»: queda tiempo para que cambie algo.|noche|m
Ти'ше, ребёнок спит.|Más bajo, el niño duerme.|ти'ше es la comparación de ти'хо: más bajo.|noche|f
Я вы'ключил свет.|Apagué la luz.|Encender es включи'ть: solo cambia el comienzo.|noche|m
Включи' му'зыку.|Pon música.|Y para bajarla: сде'лай поти'ше.||f
Мне ну'жен твой сове'т.|Necesito tu consejo.|сове'т es masculino: ну'жен. по'мощь pediría нужна'.|te|f
Я уже' привы'к.|Ya me acostumbré.|Una mujer: привы'кла. A qué: к хо'лоду, к шу'му.||m
Здесь краси'во.|Aquí es bonito.|Sin «es» ni «está»: la palabra en -о basta.|ventana|f
Пойдём погуля'ем.|Vamos a dar un paseo.|гуля'ть es pasear sin rumbo, un plan completo en sí.|patio|f
На'до выноси'ть му'сор.|Hay que sacar la basura.|на'до sin decir a quién le toca. Cada casa lo sabe.|puerta|f
Я почти' всё по'нял.|Entendí casi todo.|Una mujer: поняла', con el acento al final.||m'''
# ruso | correcta | falsa | falsa | explicación | escena | voz
OI='''Мы живём на пе'рвом этаже'.|Vivimos en el primer piso|Vamos al primer piso|Vivimos en dos pisos|на этаже': en el piso. Para ir: на эта'ж.|ascensor|f
Он забы'л вы'ключить свет.|Olvidó apagar la luz|Olvidó encender la luz|Apagó la luz|вы- apaga, в- enciende.|noche|m
У неё нет бра'та.|No tiene hermano|Su hermano no está aquí|Tiene un hermano|нет + бра'та: no hay.||f
Я приду', но не сего'дня.|Iré, pero hoy no|Iré hoy sin falta|Fui, pero no hoy|приду' es futuro, una sola vez.|telefono|m
Они' уже' се'ли в по'езд.|Ya subieron al tren|Ya bajaron del tren|Perdieron el tren|сесть в по'езд es subirse al tren.|tren|f
Кни'га лежи'т под крова'тью.|El libro está debajo de la cama|El libro está en la cama|El libro está detrás de la cama|под: debajo.|noche|f
Мне позвони'ла сестра'.|Me llamó mi hermana|Llamé a mi hermana|Mi hermana no llama|мне: a mí. La que llama es сестра'.|telefono|m
Я позвони'л сестре'.|Llamé a mi hermana|Me llamó mi hermana|Mi hermana no llama|сестре': a ella.|telefono|m
Магази'н ещё не откры'лся.|La tienda todavía no abre|La tienda ya cerró|La tienda está abierta|ещё не: todavía no.|reloj|f
Она' бо'льше здесь не рабо'тает.|Ya no trabaja aquí|Trabaja aquí más que antes|Nunca trabajó aquí|бо'льше не: ya no.||m
Вам ну'жно вы'йти на сле'дующей остано'вке.|Tiene que bajar en la próxima parada|Tiene que subir en esta parada|La parada está cerrada|вы'йти: bajar, salir.|metro|f
Я не ел с утра'.|No como desde la mañana|Comí por la mañana|Nunca como por la mañana|с утра': desde la mañana.|te|m
Ему' сто'лько же лет, ско'лько мне.|Tenemos la misma edad|Es mayor que yo|No sé cuántos años tiene|сто'лько же, ско'лько: tantos como.||m
Дава'йте встре'тимся в полови'не седьмо'го.|Nos vemos a las seis y media|Nos vemos a las siete y media|Nos vemos a las siete|«En la mitad de la séptima»: las seis y media.|reloj|f
Без че'тверти пять.|Son las cinco menos cuarto|Son las cinco y cuarto|Son las cuatro y cuarto|без: sin. «Sin un cuarto, cinco».|reloj|f
Я оста'вил су'мку в такси'.|Dejé el bolso en el taxi|Busco un taxi|Perdí el taxi|оста'вить: dejar.||m
Дождь зако'нчился.|Dejó de llover|Empezó a llover|Está lloviendo|зако'нчиться: terminar.|ventana|f
Начина'ется дождь.|Empieza a llover|Dejó de llover|Llovió ayer|начина'ться: empezar.|ventana|m
Он говори'т сли'шком бы'стро.|Habla demasiado rápido|Habla bastante despacio|Habla demasiado alto|сли'шком: demasiado.||f
Мы познако'мились два го'да наза'д.|Nos conocimos hace dos años|Nos veremos en dos años|Vivimos juntos dos años|наза'д: hace.|te|f
Мы уви'димся че'рез два го'да.|Nos veremos dentro de dos años|Nos vimos hace dos años|Nos vemos cada dos años|че'рез: dentro de.||m
Кто'-то стучи'т в дверь.|Alguien llama a la puerta|Alguien abrió la puerta|Alguien cerró la puerta|стуча'ть: golpear, llamar.|puerta|f
Я не хоте'л тебя' оби'деть.|No quería ofenderte|No quería verte|No quiero molestarlo a él|оби'деть: ofender.||m
Переда'й мне соль, пожа'луйста.|Pásame la sal, por favor|Compra sal, por favor|No quiero sal, gracias|переда'ть: pasar de mano en mano.|te|f
Здесь нельзя' кури'ть.|Aquí no se puede fumar|Aquí se puede fumar|Aquí nadie fuma|нельзя': no está permitido.|puerta|m
Мой телефо'н до'ма.|Mi teléfono está en casa|Es el teléfono de casa|Llámame a casa|до'ма: en casa.|telefono|f
Она' пришла' пе'рвой.|Llegó la primera|Llegó una hora tarde|Vino por primera vez|пе'рвой: la primera, «como primera».|puerta|m
Никто' не зна'ет, где он живёт.|Nadie sabe dónde vive|Él no sabe dónde vive|Nadie vive allí|никто' не: nadie. El не es obligatorio.|noche|f
Мне не'чего де'лать.|No tengo nada que hacer|No quiero hacer nada|No hice nada|не'чего: no hay qué.|ventana|m
Я то'же так ду'маю.|Yo también lo creo|Yo no lo creo|Yo pienso demasiado|то'же: también.||f
Извини'те, я не ме'стный.|Disculpe, no soy de aquí|Disculpe, no hay sitio|Disculpe, no lo conozco|ме'стный: del lugar.|patio|m
Он живёт этажо'м вы'ше.|Vive un piso más arriba|Vive un piso más abajo|Vive en el último piso|вы'ше: más arriba. ни'же: más abajo.|ascensor|f
Я слу'шаю тебя' внима'тельно.|Te escucho con atención|No te oigo bien|Escúchame bien|внима'тельно: con atención.|te|m
Де'ти спят?|¿Los niños duermen?|¿Los niños comen?|¿Los niños juegan?|спят: duermen. едя'т: comen.|noche|f
Моро'женое в холоди'льнике.|El helado está en la nevera|La nevera está helada|No queda helado|в холоди'льнике: en la nevera.|te|f
Мы чуть не опозда'ли.|Casi llegamos tarde|Llegamos muy tarde|Llegamos temprano|чуть не: por poco.|tren|m
Говоря'т, за'втра бу'дет снег.|Dicen que mañana nevará|Mañana hablaremos de la nieve|Ayer nevó|говоря'т, sin decir quién: se dice que.|ventana|f
Ты сего'дня пло'хо вы'глядишь.|Hoy tienes mala cara|Hoy ves mal|Hoy te portas mal|вы'глядеть: verse, tener aspecto.||f
Я ищу' рабо'ту.|Busco trabajo|Encontré trabajo|Voy al trabajo|иска'ть: buscar. нашёл: encontré.||m
Я наконе'ц нашёл рабо'ту.|Por fin encontré trabajo|Por fin dejé el trabajo|Sigo buscando trabajo|найти': encontrar.||m
Она' у'чит ру'сский уже' год.|Estudia ruso desde hace un año|Empezará ruso en un año|Estudió ruso el año pasado|Presente y уже' год: aún sigue.||f
Кот вы'пил моё молоко'.|El gato se bebió mi leche|El gato quiere leche|Le di leche al gato|вы'пил: se bebió todo.|gato|m
Мы живём далеко' от це'нтра.|Vivimos lejos del centro|Vivimos en el centro|Vivimos cerca del centro|далеко' от: lejos de.|patio|f
Не на'до меня' ждать.|No hace falta que me esperes|Espérame, por favor|No quiero esperarte|не на'до: no hace falta.|puerta|m
Я бы вы'пил ко'фе.|Me tomaría un café|Me tomé un café|No tomo café|бы: lo haría con gusto.|te|m
Она' похо'жа на ма'му.|Se parece a su mamá|Va a casa de su mamá|Extraña a su mamá|похо'ж на: parecido a.||f
Весь день шёл дождь.|Llovió todo el día|Llueve cada día|Lloverá hoy|весь день: todo el día. ка'ждый день: cada día.|ventana|f
Я сам всё сде'лаю.|Lo haré todo yo mismo|Lo hice todo con él|Hazlo todo tú|сам: yo solo, yo mismo.||m
До'ма нет све'та.|No hay luz en casa|Sveta no está en casa|La luz está encendida|све'та: «de luz». Si faltara Sveta, sería Све'ты нет до'ма.|noche|f
Он ни ра'зу не был в Москве'.|Nunca ha estado en Moscú|Estuvo una vez en Moscú|Vive en Moscú|ни ра'зу: ni una vez.|tren|m'''
# español | mal | bien | explicación | patrón
TR='''Espero el autobús|Я жду для автобуса|Я жду авто'бус.|ждать no lleva preposición: esperas algo, directo.|concordancia
Vamos en tren|Мы едем в поезде|Мы е'дем на по'езде.|El medio de transporte va con на. «в по'езде» existe, pero dice dónde estás, no cómo viajas.|lugar
Me llamo Juan|Моё имя есть Хуан|Меня' зову'т Хуа'н.|Se dice «me llaman Juan». Моё и'мя suena a formulario.|concordancia
Estoy en el trabajo|Я в работе|Я на рабо'те.|рабо'та va con на. Igual que на по'чте y на вокза'ле.|lugar
Ayudo a mi hermana|Я помогаю сестру|Я помога'ю сестре'.|помога'ть es «dar ayuda a»: сестре', como con дать.|gustar
Llamo a mi amigo|Я звоню друга|Я звоню' дру'гу.|звони'ть pide «a quién»: дру'гу.|gustar
Muchos amigos|много друзья|мно'го друзе'й|Después de мно'го va la forma de «no hay»: друзе'й.|genitivo
Dos hermanas|две сестёр|две сестры'|Con 2, 3 y 4 la palabra va como «de la hermana»: сестры'.|genitivo
Cinco minutos|пять минуты|пять мину'т|Desde 5, la forma de «muchos»: мину'т. Con 2, 3 y 4: мину'ты.|genitivo
Estoy casado con Ana|Я женат с Аной|Я жена'т на А'не.|Un hombre está casado «sobre» alguien: на А'не. Una mujer dice за'мужем за Ива'ном.|concordancia
Él tiene un carro|Он имеет машину|У него' есть маши'на.|име'ть suena a documento. Para tener: у него' есть.|gustar
Estudio ruso|Я учусь русский|Я учу' ру'сский.|учи'ть algo; учи'ться es ser estudiante en algún sitio.|concordancia
Estudio en la universidad|Я учу в университете|Я учу'сь в университе'те.|Sin materia, hace falta -сь: учу'сь. учу' solo sería «enseño».|lugar
No lo sé|Я не знаю это|Я не зна'ю.|Ese «lo» no se traduce: basta Я не зна'ю.|tiempo
Mañana trabajaré|Завтра я буду поработать|За'втра я бу'ду рабо'тать.|бу'ду va siempre con el verbo «de proceso»: рабо'тать.|tiempo
Hace frío|Это холодно|Хо'лодно.|El clima no necesita э'то ni verbo.|gustar
Me duele la cabeza|Мне болит моя голова|У меня' боли'т голова'.|Se dice «en mí duele la cabeza», sin «mi».|gustar
Voy a pie al trabajo cada día|Каждый день я иду на работу пешком|Ка'ждый день я хожу' на рабо'ту пешко'м.|Costumbre: хожу'. иду' es ahora mismo.|tiempo
Gracias por la ayuda|Спасибо для помощи|Спаси'бо за по'мощь.|Se agradece con за.|concordancia
Juego al fútbol|Я играю футбол|Я игра'ю в футбо'л.|Deportes y juegos con в. Instrumentos con на: игра'ю на гита'ре.|lugar
Toco la guitarra|Я играю в гитару|Я игра'ю на гита'ре.|Instrumentos con на. в гита'ру sería jugar a algo.|lugar
Pienso en ti|Я думаю в тебе|Я ду'маю о тебе'.|Pensar y hablar «sobre»: о тебе'.|lugar
Estoy enamorado de ella|Я влюблён от неё|Я влюблён в неё.|Te enamoras «hacia dentro»: в неё.|lugar
Depende de ti|Это зависит на тебя|Э'то зави'сит от тебя'.|зави'сеть от, como nuestro «de».|genitivo
Le tengo miedo a la oscuridad|Я боюсь темноту|Я бою'сь темноты'.|боя'ться pide la forma de «no hay»: темноты'.|genitivo
Hablo español|Я говорю испанский|Я говорю' по-испа'нски.|Idiomas con говори'ть: по-испа'нски, по-ру'сски.|concordancia
Entra en la habitación|Он входит комнату|Он вхо'дит в ко'мнату.|La pieza в- no sustituye a la preposición: van las dos.|prefijos
Salimos de casa|Мы вышли от дома|Мы вы'шли из до'ма.|De dentro de un lugar: из. от es desde al lado de algo o alguien.|prefijos
Té con limón|чай с лимон|чай с лимо'ном|с cambia el final: лимо'ном.|instrumental
Escríbeme|Пиши меня|Напиши' мне.|A mí: мне. Y para una sola vez, напиши'.|gustar
El libro es interesante|Книга интересный|Кни'га интере'сная.|кни'га es femenina, y la palabra que la describe también.|concordancia
Mi papá es alto|Моя папа высокая|Мой па'па высо'кий.|па'па acaba en -а, pero es hombre: мой, высо'кий.|concordancia
El café está caliente|Кофе горячая|Ко'фе горя'чий.|ко'фе es masculino, aunque acabe en -е. Y no cambia nunca.|concordancia
No tengo hambre|Я не голод|Я не хочу' есть.|Lo natural es «no quiero comer». Existe я не голо'ден.|gustar
Quiero agua|Я хочу вода|Я хочу' воды'.|Un poco de algo: воды'. Como «de agua».|genitivo'''
# título | nota | escena | f:ruso=español ; m:...
DI='''En la farmacia|от ка'шля es «contra la tos»: con от va la enfermedad.||f:Что вас беспоко'ит?=¿Qué le molesta?;m:У меня' ка'шель.=Tengo tos.;f:Давно'?=¿Desde hace mucho?;m:Три дня.=Tres días.;f:Вот, от ка'шля.=Aquí tiene, para la tos.
El gato y la cama|слезь es «bájate». El gato entiende, pero no está de acuerdo.|gato|f:Кот опя'ть на крова'ти!=¡El gato otra vez en la cama!;m:Скажи' ему', что нельзя'.=Dile que no se puede.;f:Я говори'ла.=Se lo dije.;m:И что он?=¿Y él qué?;f:Спит.=Duerme.
Dieta|с понеде'льника: desde el lunes. Así empiezan todas las dietas.|te|m:Хо'чешь торт?=¿Quieres torta?;f:Нет, я на дие'те.=No, estoy a dieta.;m:Он шокола'дный.=Es de chocolate.;f:Дие'та с понеде'льника.=La dieta es desde el lunes.
Cinco minutos más|ещё пять мину'т es una medida de tiempo muy flexible.|reloj|f:Встава'й, уже' во'семь!=¡Levántate, ya son las ocho!;m:Ещё пять мину'т.=Cinco minutos más.;f:Ты э'то сказа'л в семь.=Eso dijiste a las siete.
Perdido|пря'мо y нале'во: con esas dos ya puedes seguir a alguien.|patio|m:Извини'те, где метро'?=Disculpe, ¿dónde está el metro?;f:Иди'те пря'мо, пото'м нале'во.=Siga recto y luego a la izquierda.;m:Далеко'?=¿Está lejos?;f:Нет, пять мину'т.=No, cinco minutos.
Wifi|паро'ль es la contraseña. Suele preguntarse antes que el menú.|te|m:Како'й у вас паро'ль от вайфа'я?=¿Cuál es la clave del wifi?;f:«Снача'ла ко'фе».=«Primero café».;m:Хорошо', оди'н ко'фе.=Bueno, un café.;f:Нет, э'то паро'ль.=No, esa es la clave.
El suéter de la abuela|На'до надева'ть: hay que ponérselo. Con una abuela no se negocia.|puerta|f:Наде'нь ша'пку!=¡Ponte el gorro!;m:Ба'бушка, на у'лице ию'ль.=Abuela, afuera es julio.;f:А ве'чером?=¿Y por la noche?;m:То'же ию'ль.=También julio.
Entrevista|у нас: «con nosotros», y también «en nuestra casa».||f:Почему' вы хоти'те рабо'тать у нас?=¿Por qué quiere trabajar con nosotros?;m:Мне ну'жно что'-то есть.=Necesito comer algo.;f:Че'стный отве'т.=Respuesta honesta.
El ascensor|вниз es hacia abajo; наве'рх, hacia arriba.|ascensor|m:Вы вниз?=¿Baja?;f:Нет, наве'рх.=No, subo.;m:Тогда' я подожду'.=Entonces espero.;f:Лифт оди'н. Заходи'те.=Solo hay un ascensor. Entre.
Ruido a medianoche|показа'лось: me lo pareció. La palabra preferida de las películas de miedo.|noche|f:Ты э'то слы'шал?=¿Oíste eso?;m:Нет. Что?=No. ¿Qué?;f:Шаги'.=Pasos.;m:Тебе' показа'лось. Мы здесь одни'.=Te lo pareció. Estamos solos aquí.
En la cola|Я за ва'ми: voy detrás de usted. Con eso ya tienes tu lugar.||m:Кто после'дний?=¿Quién es el último?;f:Я.=Yo.;m:Я за ва'ми.=Voy detrás de usted.
Cumpleaños|Ско'лько тебе' испо'лнилось?: cuántos cumpliste.|te|m:С днём рожде'ния!=¡Feliz cumpleaños!;f:Спаси'бо! Ты по'мнишь?=¡Gracias! ¿Te acordaste?;m:Мне телефо'н сказа'л.=Me lo dijo el teléfono.
Llamada equivocada|Кому' вы звони'те? es «¿a quién llama?».|telefono|f:Алло', э'то такси'?=¿Hola, es el taxi?;m:Нет, э'то кварти'ра.=No, es un apartamento.;f:А маши'на у вас есть?=¿Y tiene carro?;m:Есть…=Sí…;f:Тогда' жду.=Entonces espero.
El tiempo|плохо'й пого'ды не быва'ет es un dicho: el mal tiempo no existe, solo la mala ropa.|ventana|f:Кака'я сего'дня пого'да?=¿Qué tiempo hace hoy?;m:Ми'нус два'дцать.=Veinte bajo cero.;f:О, тепло'!=¡Oh, hace calorcito!
Lección de ruso|потому' что' потому': porque sí.||m:Почему' здесь э'та бу'ква?=¿Por qué va aquí esta letra?;f:Э'то пра'вило.=Es una regla.;m:А здесь почему' нет?=¿Y aquí por qué no?;f:Э'то исключе'ние.=Es una excepción.
Restaurante|счёт es la cuenta. Se pide con мо'жно.|te|m:Мо'жно счёт?=¿La cuenta, por favor?;f:Да, коне'чно. Вме'сте и'ли отде'льно?=Sí, claro. ¿Juntos o separado?;m:Отде'льно.=Separado.
El vecino nuevo|над ва'ми: encima de ustedes.|puerta|m:Здра'вствуйте, я ваш но'вый сосе'д.=Buenas, soy su nuevo vecino.;f:О'чень прия'тно. Из како'й кварти'ры?=Mucho gusto. ¿De qué apartamento?;m:Из ва'шей.=Del suyo.
¿Vienes?|Я уже' в пути': estoy en camino. A veces es verdad.|telefono|f:Ты где?=¿Dónde estás?;m:Я уже' в пути'!=¡Ya voy en camino!;f:Я звоню' на дома'шний.=Te llamo al fijo.
Libro|Чем ко'нчилось? pregunta cómo acabó.||m:Ты дочита'ла кни'гу?=¿Terminaste el libro?;f:Да.=Sí.;m:И чем всё ко'нчилось?=¿Y cómo acabó todo?;f:После'дней страни'цы нет.=Falta la última página.
Vacaciones|на мо'ре sirve para «al mar» y para «en el mar».|tren|f:Куда' ты пое'дешь ле'том?=¿A dónde irás en verano?;m:На мо'ре. А ты?=Al mar. ¿Y tú?;f:На дива'н.=Al sofá.
Plantas|поли'ть es regar.|ventana|f:Ты поли'л цветы'?=¿Regaste las flores?;m:Да, ка'ждый день.=Sí, todos los días.;f:Они' пла'стиковые.=Son de plástico.
En el tren|ве'рхняя y ни'жняя: la litera de arriba y la de abajo.|tren|f:У вас ве'рхнее ме'сто?=¿Tiene la litera de arriba?;m:Да.=Sí.;f:Дава'йте поменя'емся?=¿Cambiamos?;m:Дава'йте. Я бою'сь высоты'.=Dale. Me dan miedo las alturas.'''
# título | texto | ruso | español | escena
CU='''El 1 de septiembre|Es el День зна'ний, el primer día de escuela en todo el país. Los niños van con flores para la maestra.|С Днём зна'ний!|¡Feliz Día del Conocimiento!|patio
Año Nuevo antes que Navidad|La gran fiesta es la noche del 31: árbol, regalos y cena son de Año Nuevo. La Navidad ortodoxa llega después, el 7 de enero.|С Но'вым го'дом!|¡Feliz Año Nuevo!|noche
Ensalada olivier|La «ensalada rusa» existe, pero allí se llama оливье' y es casi obligatoria en la mesa de Año Nuevo.|Где оливье'?|¿Dónde está la olivier?|te
El año nuevo viejo|El 13 de enero por la noche muchos celebran el Año Nuevo otra vez, según el calendario antiguo.|Со Ста'рым Но'вым го'дом!|¡Feliz Viejo Año Nuevo!|reloj
El abuelo Frío|Los regalos los trae Дед Моро'з, el Abuelo Helada, y viene con su nieta Снегу'рочка.|Дед Моро'з придёт?|¿Vendrá Ded Moroz?|noche
Sonreír a desconocidos|En la calle se sonríe poco, y no es antipatía: la sonrisa suele reservarse para cuando hay un motivo.|Почему' ты улыба'ешься?|¿Por qué sonríes?|metro
El silbido y el dinero|Superstición: si silbas dentro de casa, te quedas sin dinero.|Не свисти' в до'ме!|¡No silbes en casa!|puerta
Mirarse al espejo|Si olvidas algo y vuelves a casa, trae mala suerte. Se arregla mirándose en el espejo antes de salir.|Посмотри' в зе'ркало!|¡Mírate en el espejo!|puerta
Escupir tres veces|Para no atraer la mala suerte, se escupe tres veces por encima del hombro izquierdo, de mentira, y se toca madera.|Тьфу-тьфу-тьфу!|¡Toco madera!|
El metro de Moscú|Muchas estaciones parecen palacios, con mosaicos, estatuas y lámparas. En la estación Пло'щадь Револю'ции la gente frota el hocico de un perro de bronce para tener suerte.|Встре'тимся в це'нтре за'ла.|Nos vemos en el centro del andén.|metro
Los puentes que se abren|En San Petersburgo, en las noches de verano, los puentes del Nevá se levantan para dejar pasar barcos. Si te pilla del otro lado, esperas.|Мосты' уже' развели'.|Ya levantaron los puentes.|noche
Noches blancas|A finales de junio, en San Petersburgo casi no oscurece. Son las бе'лые но'чи.|Но'чью светло', как днём.|De noche hay tanta luz como de día.|ventana
El lago Baikal|El Baikal es el lago más profundo del mundo. En invierno su hielo es tan claro que se ve el fondo cerca de la orilla.|Байка'л о'чень глубо'кий.|El Baikal es muy profundo.|ventana
Once husos horarios|Cuando en Kaliningrado la gente desayuna, en Kamchatka ya cae la tarde. Es el mismo país.|Кото'рый час в Москве'?|¿Qué hora es en Moscú?|reloj
Pelmeni|Пельме'ни: bolsitas de masa rellenas de carne. Hechos en casa, son un trabajo de toda la familia; del congelador, la cena de cualquier estudiante.|Я сварю' пельме'ни.|Voy a hervir pelmeni.|te
El borsch|Борщ es una sopa de remolacha de origen ucraniano que se cocina en toda la región. Cada familia tiene su receta.|Борщ со смета'ной?|¿Borsch con crema agria?|te
Trigo sarraceno|La гре'чка acompaña casi todo. Cuando hay rumores de crisis, es lo primero que desaparece de las tiendas.|Гре'чка ко'нчилась.|Se acabó el trigo sarraceno.|te
Maslenitsa|Una semana de panqueques para despedir el invierno. El último día se quema un muñeco de paja.|Испечём блины'!|¡Hagamos bliny!|te
El 8 de marzo|Es festivo y se regalan flores a madres, hermanas, colegas y maestras. Ese día las mimosas están por todas partes.|С Восьмы'м ма'рта!|¡Feliz 8 de marzo!|patio
Cheburashka|Un animalito de orejas enormes que llegó en una caja de naranjas. Es uno de los personajes más queridos de la infancia soviética.|Кто тако'й Чебура'шка?|¿Quién es Cheburashka?|
El domovói|En los cuentos, cada casa tiene su домово'й, un espíritu que la cuida. Si se enfada, esconde las cosas.|Э'то домово'й спря'тал ключи'.|El domovói escondió las llaves.|noche
Baba Yagá|Vive en el bosque, en una cabaña con patas de gallina, y vuela en un mortero. A veces se come al héroe y a veces lo ayuda.|Ба'ба-яга' живёт в лесу'.|Baba Yagá vive en el bosque.|noche
Diminutivos|Cada nombre tiene muchas versiones: Мари'я es Ма'ша para los amigos y Ма'шенька para la abuela.|Мо'жно про'сто Ма'ша.|Puedes decirme Masha.|te
Ё sin puntos|En libros y letreros la ё se escribe casi siempre е. Tú tienes que saber que еще se lee ещё.|Где то'чки над ё?|¿Dónde están los puntos sobre la ё?|
Cursiva traicionera|Escrita a mano, la т parece una m y la д parece una g. Por eso лиши'шь parece una fila de olas.|Я не понима'ю ваш по'черк.|No entiendo su letra.|
Sin «la» ni «un»|El ruso no tiene artículos. кот es «un gato», «el gato» y «gato». El contexto y el orden lo aclaran.|На столе' кот.|En la mesa hay un gato.|gato
Regalar un reloj|Superstición: no se regalan relojes ni cuchillos. Si pasa, el otro te paga una moneda y ya es una compra.|Дай мне моне'тку.|Dame una monedita.|reloj
La última parada|El metro de Moscú cierra hacia la una de la madrugada. Perder el último tren es un clásico.|Метро' уже' закры'то.|El metro ya cerró.|metro
Gatos que entran primero|Al estrenar casa, es tradición que el gato entre antes que nadie. Donde se acuesta, buen sitio para la cama.|Пе'рвым вхо'дит кот.|El gato entra primero.|gato
Sushki|Las су'шки son rosquillas secas y duras para mojar en el té. Antes se vendían ensartadas en un cordel.|Чай с су'шками.|Té con sushki.|te'''
# ruso | español | nota
JE='''Го!|¡Vamos!|Del inglés go, recortado de todo. Vale como respuesta completa.
Чё?|¿Qué?|Es что dicho deprisa. Entre amigos; en una entrevista, no.
Ща.|Ahora voy.|Es сейча'с recortado al máximo. No siempre significa ahora.
Спс.|Gracias.|спаси'бо sin vocales, solo en chats. Se lee спаси'бо.
Оке'й.|Ok.|Igual que en todas partes. Más corto todavía: ок.
Кла'ссно!|¡Genial!|Viene de класс. Vale para casi cualquier edad.
Отста'нь!|¡Déjame!|Para quien insiste demasiado. Con cariño o sin él.
Прико'льно.|Qué curioso, qué divertido.|De прико'л, broma. Informal y muy frecuente.
Обло'м.|Qué chasco.|Cuando un plan se cae en el último momento.
Ору'!|¡Me muero de risa!|Literalmente «grito». Se escribe cuando algo da mucha risa.
Чува'к.|Compadre, viejo.|Como «dude». Suena un poco a película doblada.
Лох.|Tonto, ingenuo.|Es un insulto, aunque leve. Mejor entenderlo que usarlo.
Халя'ва.|Algo gratis.|Lo que se consigue sin pagar ni esforzarse. на халя'ву: sin pagar.
Тусо'вка.|Fiesta, reunión.|También el grupo de gente con el que andas.
Ба'бки.|Dinero, plata.|También significa «ancianas». El contexto ayuda.
Вали' отсю'да.|Lárgate de aquí.|Brusco. Lo oirás en películas.
Ты го'нишь?|¿Me estás tomando el pelo?|гнать es «empujar, correr» y, en jerga, decir disparates.
Тупи'ть.|Estar espeso.|я туплю': hoy no me funciona la cabeza.
Зашква'р.|Qué vergüenza, qué bajo.|Algo que queda fatal. Muy de internet.
Хайп.|Moda, revuelo.|Del inglés hype.
Лайк.|Un «me gusta».|поста'вить лайк es «poner» un me gusta.
Ку!|¡Hola!|Saludo de chat, muy corto y juvenil.
Не пари'сь.|No te agobies.|па'риться es sudar en la banya, y también agobiarse.
Кайф!|¡Qué gustazo!|Para un placer sencillo: una ducha, un café, el silencio.'''
# título | escena | ruso=español ; ...
MI='''Часы'|reloj|Мои' часы' останови'лись в три часа'.=Mi reloj se detuvo a las tres.;Я купи'л но'вые.=Compré otro.;Они' то'же пока'зывают три.=También marca las tres.;И на у'лице всё ещё темно'.=Y afuera sigue oscuro.
Ня'ня|noche|Ня'ня звони'т роди'телям.=La niñera llama a los padres.;«Мо'жно убра'ть кло'уна из де'тской?»=«¿Puedo quitar el payaso del cuarto de los niños?»;«У нас нет кло'уна».=«No tenemos ningún payaso».
Ку'кла|ventana|До'чка говори'т с ку'клой.=Mi hija habla con una muñeca.;Я спра'шиваю: «Что она' говори'т?»=Le pregunto: «¿Qué dice ella?»;«Она' говори'т, что ты не спишь но'чью».=«Dice que tú no duermes por la noche».
Письмо'|puerta|Я получи'л письмо' от себя'.=Recibí una carta de mí mismo.;Там бы'ло одно' сло'во.=Había una sola palabra.;«Беги'».=«Corre».
Зе'ркало|te|Я улыба'юсь в зе'ркало.=Sonrío ante el espejo.;Он улыба'ется то'же.=Él también sonríe.;Но он на'чал пе'рвым.=Pero empezó él.
Го'лос|telefono|Но'чью меня' позвала' ма'ма.=Por la noche me llamó mi mamá.;Я встал и пошёл на ку'хню.=Me levanté y fui a la cocina.;Из спа'льни ма'ма сказа'ла: «Не ходи'. Я то'же э'то слы'шала».=Desde su cuarto mi mamá dijo: «No vayas. Yo también lo oí».
Фотогра'фия|noche|Я живу' оди'н.=Vivo solo.;У'тром я откры'л телефо'н.=Por la mañana abrí el teléfono.;Там бы'ло но'вое фо'то.=Había una foto nueva.;На фо'то я спал.=En la foto yo dormía.
Девя'тый эта'ж|ascensor|В на'шем до'ме во'семь этаже'й.=Nuestro edificio tiene ocho pisos.;Сего'дня в ли'фте появи'лась но'вая кно'пка.=Hoy apareció un botón nuevo en el ascensor.;Я нажа'л.=Lo apreté.
Кот|gato|Мой кот не лю'бит го'стя.=A mi gato no le gusta el invitado.;Он смо'трит на него' и шипи'т.=Lo mira y le bufa.;То'лько я го'стя не ви'жу.=Solo que yo no veo a ningún invitado.
Ста'нция|metro|По'езд останови'лся на ста'нции, кото'рой нет на ка'рте.=El tren paró en una estación que no está en el mapa.;Лю'ди мо'лча вы'шли.=La gente bajó en silencio.;Я оста'лся.=Yo me quedé.;Две'ри не закры'лись.=Las puertas no se cerraron.
Снегови'к|patio|Де'ти сде'лали снеговика'.=Los niños hicieron un muñeco de nieve.;Ве'чером он стоя'л у забо'ра.=Por la tarde estaba junto a la cerca.;У'тром он стоя'л у две'ри.=Por la mañana estaba junto a la puerta.
Дневни'к|noche|Я чита'ю свой ста'рый дневни'к.=Leo mi viejo diario.;После'дняя страни'ца — за'втра.=La última página es mañana.;Там то'лько то'чка.=Allí solo hay un punto.
До'брая исто'рия|te|Ста'рый сосе'д ка'ждый день покупа'ет два ко'фе.=Un vecino mayor compra cada día dos cafés.;Оди'н он пьёт сам.=Uno se lo toma él.;Второ'й ста'вит на скаме'йку, где ра'ньше сиде'ла жена'.=El otro lo pone en el banco donde antes se sentaba su esposa.;Сего'дня там стоя'л тре'тий — от меня'.=Hoy había un tercero: el mío.
Соба'ка ждёт|tren|Соба'ка ка'ждый ве'чер ждёт на вокза'ле.=Una perra espera cada tarde en la estación.;Она' ждёт не хозя'ина.=No espera a su dueño.;Она' ждёт по'езд. Ей нра'вятся поезда'.=Espera el tren. Le gustan los trenes.
Запи'ска|puerta|На две'ри запи'ска: «Не открыва'й ему'».=En la puerta hay una nota: «No le abras».;По'черк мой.=La letra es mía.;В дверь стуча'т.=Llaman a la puerta.
Ра'дио|noche|Ра'дио говори'т: «До'брой но'чи, Анто'н».=La radio dice: «Buenas noches, Antón».;Я выключа'ю ра'дио.=Apago la radio.;«Я сказа'л, до'брой но'чи».=«He dicho buenas noches».
Библиоте'ка|te|В библиоте'ке я нашёл кни'гу о себе'.=En la biblioteca encontré un libro sobre mí.;Её уже' кто'-то чита'л.=Alguien ya lo había leído.;На поля'х бы'ло напи'сано: «Ску'чно».=En los márgenes decía: «Aburrido».
Такси'|reloj|«Куда' е'дем?» — спра'шивает води'тель.=«¿A dónde vamos?», pregunta el conductor.;«Домо'й», — говорю' я.=«A casa», digo.;Он кива'ет и не спра'шивает а'дрес.=Asiente y no pregunta la dirección.'''
def mas():
    for l in FR.split('\n'):
        a,b,n,e,v=l.split('|'); fr(a,b,n,e or None,None,v)
    for l in OI.split('\n'):
        a,c1,c2,c3,x,e,v=l.split('|'); oi(a,[c1,c2,c3],x,e or None,None,v)
    for l in TR.split('\n'):
        es,mal,ru,x,p=l.split('|'); tr(es,mal,ru,x,p)
    for l in DI.split('\n'):
        t,n,e,ls=l.split('|'); di(t,[(s[0],*s[2:].split('=')) for s in ls.split(';')],n,e or None)
    for l in CU.split('\n'):
        t,es,ru,r,e=l.split('|'); cu(t,es,ru,r,e or None)
    for l in JE.split('\n'): je(*l.split('|'))
    for l in MI.split('\n'):
        t,e,ls=l.split('|'); mi(t,e,[tuple(x.split('=')) for x in ls.split(';')])
