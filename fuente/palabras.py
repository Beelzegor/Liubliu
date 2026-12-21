"""Vocabulario: palabra|significado|ejemplo con [hueco]|traducción. En orden de aparición."""
from base import *
V='''день|día|Э'то был хоро'ший [день].|Fue un buen día.
неде'ля|semana|Я был там одну' [неде'лю].|Estuve allí una semana.
сего'дня|hoy|[Сего'дня] я до'ма.|Hoy estoy en casa.
за'втра|mañana|[За'втра] я рабо'таю.|Mañana trabajo.
у'тро|la mañana|До'брое [у'тро]!|¡Buenos días!
ве'чер|la tarde-noche|До'брый [ве'чер]!|¡Buenas noches!
ночь|noche|Споко'йной [но'чи]!|¡Que descanses!
час|hora|Я жду уже' [час].|Espero desde hace una hora.
мину'та|minuto|Одну' [мину'ту], пожа'луйста.|Un minuto, por favor.
пото'м|después|Снача'ла чай, [пото'м] рабо'та.|Primero té, después trabajo.
снача'ла|primero, al principio|[Снача'ла] бы'ло тру'дно.|Al principio fue difícil.
ча'сто|a menudo|Я [ча'сто] смотрю' ви'део.|Veo videos a menudo.
иногда'|a veces|[Иногда'] мне ску'чно.|A veces me aburro.
всегда'|siempre|Он [всегда'] опа'здывает.|Él siempre llega tarde.
никогда'|nunca|Я [никогда'] не был в Росси'и.|Nunca he estado en Rusia.
дом|casa, edificio|Наш [дом] о'чень ста'рый.|Nuestro edificio es muy viejo.
кварти'ра|apartamento|У них больша'я [кварти'ра].|Tienen un apartamento grande.
ко'мната|habitación|Моя' [ко'мната] ма'ленькая.|Mi habitación es pequeña.
ку'хня|cocina|Мы сиди'м на [ку'хне].|Estamos en la cocina.
дверь|puerta|Закро'й [дверь], пожа'луйста.|Cierra la puerta, por favor.
окно'|ventana|Откро'й [окно'], здесь жа'рко.|Abre la ventana, aquí hace calor.
стол|mesa|Телефо'н лежи'т на [столе'].|El teléfono está en la mesa.
стул|silla|Э'тот [стул] сло'ман.|Esta silla está rota.
крова'ть|cama|Кот спит под [крова'тью].|El gato duerme debajo de la cama.
шкаф|armario|Твоя' ку'ртка в [шкафу'].|Tu chaqueta está en el armario.
ключ|llave|Где мой [ключ]?|¿Dónde está mi llave?
сосе'д|vecino|Наш [сосе'д] игра'ет на гита'ре.|Nuestro vecino toca la guitarra.
у'лица|calle|На [у'лице] хо'лодно.|En la calle hace frío.
го'род|ciudad|Я не зна'ю э'тот [го'род].|No conozco esta ciudad.
магази'н|tienda|[Магази'н] уже' закры'т.|La tienda ya está cerrada.
ры'нок|mercado|Мы покупа'ем о'вощи на [ры'нке].|Compramos verduras en el mercado.
шко'ла|escuela|Де'ти иду'т в [шко'лу].|Los niños van a la escuela.
больни'ца|hospital|Он рабо'тает в [больни'це].|Él trabaja en un hospital.
апте'ка|farmacia|Где здесь [апте'ка]?|¿Dónde hay una farmacia aquí?
вокза'л|estación de tren|Встре'тимся на [вокза'ле].|Nos vemos en la estación.
остано'вка|parada|Авто'бус стои'т на [остано'вке].|El autobús está en la parada.
центр|centro|Я живу' в [це'нтре] го'рода.|Vivo en el centro de la ciudad.
лес|bosque|В [лесу'] мно'го грибо'в.|En el bosque hay muchas setas.
мо'ре|mar|Ле'том мы е'здим на [мо'ре].|En verano vamos al mar.
река'|río|Го'род стои'т на [реке'].|La ciudad está a orillas de un río.
хлеб|pan|Купи' [хлеб], пожа'луйста.|Compra pan, por favor.
вода'|agua|Мо'жно стака'н [воды']?|¿Me da un vaso de agua?
молоко'|leche|Я пью ко'фе с [молоко'м].|Tomo café con leche.
сыр|queso|Я люблю' бутербро'ды с [сы'ром].|Me gustan los sándwiches de queso.
мя'со|carne|Она' не ест [мя'со].|Ella no come carne.
ры'ба|pescado|Сего'дня на у'жин [ры'ба].|Hoy hay pescado para cenar.
яйцо'|huevo|На за'втрак я ем [я'йца].|Desayuno huevos.
карто'шка|papa|Я гото'влю [карто'шку].|Estoy cocinando papas.
я'блоко|manzana|Э'то [я'блоко] о'чень сла'дкое.|Esta manzana es muy dulce.
суп|sopa|[Суп] ещё горя'чий.|La sopa todavía está caliente.
за'втрак|desayuno|Что на [за'втрак]?|¿Qué hay de desayuno?
обе'д|almuerzo|По'сле [обе'да] я гуля'ю.|Después del almuerzo paseo.
у'жин|cena|[У'жин] гото'в!|¡La cena está lista!
еда'|comida|В холоди'льнике нет [еды'].|En la nevera no hay comida.
вку'сный|rico, sabroso|Како'й [вку'сный] пиро'г!|¡Qué pastel tan rico!
голо'дный|hambriento|Я о'чень [голо'дный].|Tengo mucha hambre.
есть|comer|Я хочу' [есть].|Quiero comer.
пить|beber|Что ты бу'дешь [пить]?|¿Qué vas a beber?
гото'вить|cocinar, preparar|Он лю'бит [гото'вить].|A él le encanta cocinar.
плати'ть|pagar|Мо'жно [плати'ть] ка'ртой?|¿Se puede pagar con tarjeta?
де'ньги|dinero|У меня' нет [де'нег].|No tengo dinero.
дорого'й|caro; querido|Э'то сли'шком [дорого'й] телефо'н.|Es un teléfono demasiado caro.
дешёвый|barato|Здесь [дешёвые] биле'ты.|Aquí hay boletos baratos.
семья'|familia|У нас больша'я [семья'].|Tenemos una familia grande.
роди'тели|padres|Мои' [роди'тели] живу'т в дере'вне.|Mis padres viven en un pueblo.
брат|hermano|Мой [брат] ста'рше меня'.|Mi hermano es mayor que yo.
сестра'|hermana|Я звоню' [сестре'].|Llamo a mi hermana.
муж|marido|Её [муж] врач.|Su marido es médico.
жена'|esposa|Он ждёт [жену'].|Espera a su esposa.
ребёнок|niño, hijo|[Ребёнок] уже' спит.|El niño ya duerme.
де'ти|niños, hijos|[Де'ти] игра'ют во дворе'.|Los niños juegan en el patio.
друг|amigo|Мой лу'чший [друг] живёт в Каза'ни.|Mi mejor amigo vive en Kazán.
подру'га|amiga|Она' идёт в кино' с [подру'гой].|Va al cine con una amiga.
челове'к|persona|Он хоро'ший [челове'к].|Es una buena persona.
лю'ди|gente|Здесь живу'т ра'зные [лю'ди].|Aquí vive gente distinta.
и'мя|nombre|Како'е краси'вое [и'мя]!|¡Qué nombre tan bonito!
возраст|edad|В моём [во'зрасте] э'то норма'льно.|A mi edad eso es normal.
рабо'та|trabajo|Я иду' на [рабо'ту].|Voy al trabajo.
рабо'тать|trabajar|Где ты [рабо'таешь]?|¿Dónde trabajas?
учи'ться|estudiar (en un lugar)|Она' [у'чится] в университе'те.|Ella estudia en la universidad.
учи'ть|aprender, estudiar algo|Я [учу'] ру'сский язы'к.|Estudio ruso.
язы'к|idioma; lengua|Ско'лько [языко'в] ты зна'ешь?|¿Cuántos idiomas sabes?
сло'во|palabra|Я забы'л э'то [сло'во].|Olvidé esa palabra.
вопро'с|pregunta|Мо'жно [вопро'с]?|¿Puedo hacer una pregunta?
отве'т|respuesta|Я не зна'ю [отве'т].|No sé la respuesta.
оши'бка|error|Здесь есть [оши'бка].|Aquí hay un error.
кни'га|libro|О чём э'та [кни'га]?|¿De qué trata este libro?
письмо'|carta|Я получи'л [письмо'].|Recibí una carta.
уро'к|clase, lección|[Уро'к] начина'ется в де'вять.|La clase empieza a las nueve.
экза'мен|examen|Я сдал [экза'мен]!|¡Aprobé el examen!
но'вый|nuevo|У меня' [но'вый] телефо'н.|Tengo un teléfono nuevo.
ста'рый|viejo|Э'то о'чень [ста'рая] фотогра'фия.|Es una foto muy vieja.
большо'й|grande|У него' [больша'я] соба'ка.|Tiene un perro grande.
ма'ленький|pequeño|Мы живём в [ма'леньком] го'роде.|Vivimos en una ciudad pequeña.
хоро'ший|bueno|Э'то [хоро'шая] иде'я.|Es una buena idea.
плохо'й|malo|Сего'дня [плоха'я] пого'да.|Hoy hace mal tiempo.
краси'вый|bonito|Како'й [краси'вый] вид!|¡Qué vista tan bonita!
интере'сный|interesante|Фильм был [интере'сный].|La película fue interesante.
ску'чный|aburrido|Э'то [ску'чная] игра'.|Es un juego aburrido.
тру'дный|difícil|Э'то [тру'дный] вопро'с.|Es una pregunta difícil.
лёгкий|fácil; ligero|Тест был [лёгкий].|La prueba fue fácil.
бы'стро|rápido|Ты говори'шь сли'шком [бы'стро].|Hablas demasiado rápido.
ме'дленно|despacio|Говори'те [ме'дленно], пожа'луйста.|Hable despacio, por favor.
гро'мко|en voz alta|Му'зыка игра'ет [гро'мко].|La música suena fuerte.
ти'хо|en silencio, bajito|Но'чью здесь [ти'хо].|De noche aquí hay silencio.
далеко'|lejos|Э'то [далеко'] отсю'да?|¿Está lejos de aquí?
бли'зко|cerca|Метро' совсе'м [бли'зко].|El metro está muy cerca.
ря'дом|al lado|Я живу' [ря'дом].|Vivo al lado.
сле'ва|a la izquierda|Апте'ка [сле'ва].|La farmacia está a la izquierda.
спра'ва|a la derecha|Банк [спра'ва] от вхо'да.|El banco está a la derecha de la entrada.
пря'мо|recto|Иди'те [пря'мо].|Siga recto.
здесь|aquí|Я живу' [здесь] год.|Vivo aquí desde hace un año.
там|allí|[Там] кто'-то есть.|Hay alguien allí.
наве'рх|hacia arriba|Лифт е'дет [наве'рх].|El ascensor sube.
маши'на|carro|Он купи'л [маши'ну].|Se compró un carro.
по'езд|tren|[По'езд] опа'здывает.|El tren viene con retraso.
самолёт|avión|[Самолёт] лети'т в Москву'.|El avión vuela a Moscú.
биле'т|boleto|Ско'лько сто'ит [биле'т]?|¿Cuánto cuesta el boleto?
идти'|ir (a pie, ahora)|Куда' ты [идёшь]?|¿A dónde vas?
ходи'ть|ir (a pie, por costumbre)|Я [хожу'] в спортза'л.|Voy al gimnasio.
е'хать|ir (en transporte, ahora)|Мы [е'дем] домо'й.|Vamos a casa.
е'здить|ir (en transporte, por costumbre)|Я [е'зжу'] на рабо'ту на метро'.|Voy al trabajo en metro.
прийти'|llegar (a pie)|Он [пришёл] по'здно.|Llegó tarde.
прие'хать|llegar (en transporte)|Когда' ты [прие'дешь]?|¿Cuándo llegas?
уйти'|irse (a pie)|Мне на'до [уйти'].|Tengo que irme.
верну'ться|volver|Я [верну'сь] че'рез час.|Vuelvo en una hora.
ждать|esperar|Я [жду] авто'бус.|Espero el autobús.
иска'ть|buscar|Что ты [и'щешь]?|¿Qué buscas?
найти'|encontrar|Я не могу' [найти'] ключи'.|No puedo encontrar las llaves.
потеря'ть|perder|Я [потеря'л] телефо'н.|Perdí el teléfono.
забы'ть|olvidar|Не [забу'дь] зонт!|¡No olvides el paraguas!
по'мнить|recordar|Я не [по'мню] его' и'мя.|No recuerdo su nombre.
знать|saber, conocer|Я не [зна'ю].|No sé.
понима'ть|entender|Ты меня' [понима'ешь]?|¿Me entiendes?
ду'мать|pensar|О чём ты [ду'маешь]?|¿En qué piensas?
говори'ть|hablar|Вы [говори'те] по-испа'нски?|¿Habla español?
сказа'ть|decir|Что он [сказа'л]?|¿Qué dijo?
спроси'ть|preguntar|Мо'жно [спроси'ть]?|¿Puedo preguntar?
слу'шать|escuchar|Я [слу'шаю] му'зыку.|Escucho música.
слы'шать|oír|Я тебя' не [слы'шу].|No te oigo.
смотре'ть|mirar, ver|Мы [смо'трим] фильм.|Vemos una película.
ви'деть|ver|Я тебя' [ви'жу]!|¡Te veo!
чита'ть|leer|Она' мно'го [чита'ет].|Ella lee mucho.
писа'ть|escribir|Он [пи'шет] сообще'ние.|Escribe un mensaje.
де'лать|hacer|Что ты [де'лаешь]?|¿Qué haces?
жить|vivir|Где вы [живёте]?|¿Dónde vive?
спать|dormir|Я хочу' [спать].|Tengo sueño.
встава'ть|levantarse|Я [встаю'] в семь.|Me levanto a las siete.
гуля'ть|pasear|Мы [гуля'ем] в па'рке.|Paseamos por el parque.
игра'ть|jugar; tocar|Он [игра'ет] в ша'хматы.|Juega al ajedrez.
отдыха'ть|descansar|В воскресе'нье я [отдыха'ю].|El domingo descanso.
помога'ть|ayudar|Он [помога'ет] ма'ме.|Ayuda a su mamá.
помо'чь|ayudar (una vez)|Вам [помо'чь]?|¿Le ayudo?
хоте'ть|querer|Что ты [хо'чешь]?|¿Qué quieres?
мочь|poder|Я не [могу'] сего'дня.|Hoy no puedo.
люби'ть|amar, gustar mucho|Я [люблю'] тебя'.|Te quiero.
нача'ть|empezar|Дава'й [начнём]!|¡Empecemos!
зако'нчить|terminar|Я [зако'нчил] рабо'ту.|Terminé el trabajo.
откры'ть|abrir|[Откро'й] дверь!|¡Abre la puerta!
закры'ть|cerrar|Магази'н [закры'ли].|Cerraron la tienda.
купи'ть|comprar|Мне на'до [купи'ть] пода'рок.|Tengo que comprar un regalo.
дать|dar|[Дай] мне, пожа'луйста, ру'чку.|Dame un bolígrafo, por favor.
взять|tomar, agarrar|[Возьми'] зонт.|Llévate un paraguas.
звони'ть|llamar por teléfono|Она' [звони'т] ма'ме.|Llama a su mamá.
пока'зывать|mostrar|Он [пока'зывает] фотогра'фии.|Enseña fotos.
боя'ться|tener miedo|Я [бою'сь] темноты'.|Le tengo miedo a la oscuridad.
смея'ться|reírse|Почему' ты [смеёшься]?|¿Por qué te ríes?
пого'да|clima|Кака'я за'втра [пого'да]?|¿Qué tiempo hará mañana?
дождь|lluvia|Идёт [дождь].|Está lloviendo.
снег|nieve|Де'ти игра'ют в [снегу'].|Los niños juegan en la nieve.
со'лнце|sol|Сего'дня есть [со'лнце].|Hoy hay sol.
ве'тер|viento|На у'лице си'льный [ве'тер].|Afuera hay viento fuerte.
хо'лодно|hace frío|Мне [хо'лодно].|Tengo frío.
жа'рко|hace calor|В ко'мнате [жа'рко].|En la habitación hace calor.
зима'|invierno|[Зима'] здесь дли'нная.|El invierno aquí es largo.
ле'то|verano|Я люблю' [ле'то].|Me encanta el verano.
о'сень|otoño|Ско'ро [о'сень].|Pronto será otoño.
весна'|primavera|[Весна'] начина'ется в ма'рте.|La primavera empieza en marzo.
год|año|Я живу' здесь оди'н [год].|Vivo aquí desde hace un año.
ме'сяц|mes|Он вернётся че'рез [ме'сяц].|Volverá en un mes.
понеде'льник|lunes|В [понеде'льник] я рабо'таю.|El lunes trabajo.
суббо'та|sábado|В [суббо'ту] мы гуля'ем.|El sábado paseamos.
воскресе'нье|domingo|[Воскресе'нье] — мой люби'мый день.|El domingo es mi día favorito.
голова'|cabeza|У меня' боли'т [голова'].|Me duele la cabeza.
рука'|mano, brazo|Он слома'л [ру'ку].|Se rompió el brazo.
нога'|pierna, pie|У меня' боля'т [но'ги].|Me duelen las piernas.
глаз|ojo|У неё зелёные [глаза'].|Tiene los ojos verdes.
во'лосы|pelo|У него' тёмные [во'лосы].|Tiene el pelo oscuro.
врач|médico|Мне ну'жен [врач].|Necesito un médico.
боле'ть|estar enfermo; doler|Он [боле'ет] уже' неде'лю.|Lleva una semana enfermo.
здоро'вый|sano|Будь [здоро'в]!|¡Salud! (al estornudar)
уста'ть|cansarse|Я о'чень [уста'л].|Estoy muy cansado.
оде'жда|ropa|Здесь продаю'т [оде'жду].|Aquí venden ropa.
ку'ртка|chaqueta|Наде'нь [ку'ртку], хо'лодно!|¡Ponte la chaqueta, hace frío!
ша'пка|gorro|Где моя' [ша'пка]?|¿Dónde está mi gorro?
о'бувь|calzado|Сними' [о'бувь].|Quítate los zapatos.
су'мка|bolso|Что у тебя' в [су'мке]?|¿Qué tienes en el bolso?
чёрный|negro|Я пью [чёрный] чай.|Tomo té negro.
бе'лый|blanco|[Бе'лый] снег лежи'т на кры'ше.|Hay nieve blanca en el tejado.
кра'сный|rojo|У неё [кра'сная] ша'пка.|Tiene un gorro rojo.
си'ний|azul oscuro|Он лю'бит [си'ний] цвет.|Le gusta el color azul.
зелёный|verde|Сте'ны [зелёные].|Las paredes son verdes.
телефо'н|teléfono|Мой [телефо'н] разряди'лся.|Mi teléfono se descargó.
сообще'ние|mensaje|Ты ви'дел моё [сообще'ние]?|¿Viste mi mensaje?
игра'|juego|Э'то но'вая [игра'].|Es un juego nuevo.
но'вость|noticia|У меня' хоро'шая [но'вость]!|¡Tengo una buena noticia!
пе'сня|canción|Я зна'ю э'ту [пе'сню].|Conozco esta canción.
пода'рок|regalo|Спаси'бо за [пода'рок]!|¡Gracias por el regalo!
пра'здник|fiesta|Сего'дня [пра'здник].|Hoy es fiesta.
день рожде'ния|cumpleaños|С [днём рожде'ния]!|¡Feliz cumpleaños!
мо'жет быть|quizás|[Мо'жет быть], за'втра.|Quizás mañana.
коне'чно|claro|[Коне'чно], приходи'!|¡Claro, ven!
пра'вда|verdad|Э'то [пра'вда]?|¿Es verdad?
почему'|por qué|[Почему'] ты молчи'шь?|¿Por qué callas?
потому' что|porque|Я до'ма, [потому' что] идёт дождь.|Estoy en casa porque llueve.
поэ'тому|por eso|Я уста'л, [поэ'тому] иду' спать.|Estoy cansado, por eso me voy a dormir.
е'сли|si (condición)|[Е'сли] хо'чешь, пойдём.|Si quieres, vamos.
когда'|cuándo; cuando|[Когда'] ты свобо'ден?|¿Cuándo estás libre?
чтобы|para (que)|Я позвони'л, [что'бы] спроси'ть.|Llamé para preguntar.
то'же|también|Я [то'же] хочу'.|Yo también quiero.
то'лько|solo|У меня' [то'лько] сто рубле'й.|Solo tengo cien rublos.
ещё|todavía; más|Он [ещё] спит.|Todavía duerme.
уже'|ya|[Уже'] по'здно.|Ya es tarde.
о'чень|muy|Э'то [о'чень] вку'сно.|Está muy rico.
сли'шком|demasiado|Здесь [сли'шком] гро'мко.|Aquí hay demasiado ruido.
немно'го|un poco|Я [немно'го] говорю' по-ру'сски.|Hablo un poco de ruso.
мно'го|mucho|У нас [мно'го] рабо'ты.|Tenemos mucho trabajo.
ма'ло|poco|У нас [ма'ло] вре'мени.|Tenemos poco tiempo.
вме'сте|juntos|Пойдём [вме'сте]!|¡Vamos juntos!
друго'й|otro|Мо'жно [другу'ю] ча'шку?|¿Me da otra taza?
ка'ждый|cada|Я гуля'ю [ка'ждый] день.|Paseo cada día.
весь|todo|Я рабо'тал [весь] день.|Trabajé todo el día.
сам|uno mismo, solo|Я сде'лал э'то [сам].|Lo hice yo mismo.
опя'ть|otra vez|[Опя'ть] э'тот шум!|¡Otra vez ese ruido!
вдруг|de pronto|[Вдруг] ста'ло темно'.|De pronto se puso oscuro.
темно'|está oscuro|В подва'ле [темно'].|En el sótano está oscuro.
стра'шно|da miedo|Мне не [стра'шно].|No tengo miedo.
шум|ruido|Ты слы'шал [шум]?|¿Oíste el ruido?
ле'стница|escalera|Он стои'т на [ле'стнице].|Está en la escalera.
подва'л|sótano|Не ходи' в [подва'л].|No vayas al sótano.
та'йна|secreto|Э'то больша'я [та'йна].|Es un gran secreto.'''
PAL=[]
from palabras2 import V2
from palabras3 import V3
from palabras4 import V4A,V4B
from palabras5 import V5
from palabras6 import V6
# útiles para la historia, pero fuera del nivel básico: se repasan y no cuentan para medir A2
EXTRA={"подва'л","та'йна","мая'к","води'тель","вме'сто","меню'","немно'го","о'фис","па'рень","посу'да","ску'чный","туале'т","холоди'льник","шум","гря'зный","стра'нный"}
for i,l in enumerate((V+'\n'+V2+'\n'+V3+'\n'+V4A+'\n'+V4B+'\n'+V5+'\n'+V6).split('\n')):
    ru,es,ej,tr=l.split('|')
    if ru=='возраст': ru="во'зраст"
    if ru=='чтобы': ru="что'бы"
    if ru=="пока'зывать": ru="пока'зывать"
    ej=ej.replace("е'зжу'","е'зжу")
    m=re.search(r'\[(.+?)\]',ej); assert m,l
    PAL.append({"id":f"p{i+1}","ru":ru,"es":es,"frase":ej.replace('[','').replace(']',''),"hueco":m.group(1),"fes":tr,"v":"mf"[i%2],**({"x":1} if ru in EXTRA else {})})
assert len({p['ru'] for p in PAL})==len(PAL)
