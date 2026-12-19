"""Ejercicios sueltos, pronunciación y tarjetas de los pisos 6 a 8."""
from base import *
from banco import add,PRON,par,fr_
H='gramatica'
# ---- instrumental ---- género | base | instrumental | genitivo/otra | español
for i,l in enumerate("""m|брат|бра'том|бра'та|mi hermano
f|сестра'|сестро'й|сестру'|mi hermana
m|друг|дру'гом|дру'га|mi amigo
f|подру'га|подру'гой|подру'гу|mi amiga
m|сосе'д|сосе'дом|сосе'да|el vecino
f|ма'ма|ма'мой|ма'му|mi mamá
m|врач|врачо'м|врача'|el médico
p|друзья'|друзья'ми|друзе'й|los amigos
p|роди'тели|роди'телями|роди'телей|mis padres
p|де'ти|детьми'|дете'й|los niños""".split('\n')):
    k,b,n,o_,es=l.split('|')
    add('instrumental',op(["Вчера' я гуля'л с … .","Я хочу' поговори'ть с … .","Кто там разгова'ривает с … ?"][i%3],[n,b,o_],f"с + compañía: с {n}.",hab=H))
    ot={"mi hermano":"mi amigo","mi amigo":"mi hermano"}.get(es,"mi hermano")
    add('instrumental',esc([f"Я живу' с {n}.",f"Я был в кино' с {n}.",f"Я иду' в го'сти с {n}."][i%3],"¿Con quién?",[f"Con {es}",f"Con {ot}","Solo"],f"с {n}.",v='mm'[i%2],hab='escucha'))
for i,l in enumerate("""ру'чкой|ру'чка|Он пи'шет письмо'
карандашо'м|каранда'ш|Де'вочка рису'ет дом
ножо'м|нож|Осторо'жно, он ре'жет мя'со
ло'жкой|ло'жка|Суп едя'т
ви'лкой|ви'лка|Сала'т едя'т
ключо'м|ключ|Она' открыва'ет дверь""".split('\n')):
    n,b,s=l.split('|'); add('instrumental',op(f"{s} … .",[n,"с "+n,b],f"Herramienta: {n}, sin с.",hab=H))
for i,l in enumerate("""врачо'м|врач|врача'
учи'телем|учи'тель|учи'теля
инжене'ром|инжене'р|инжене'ра
по'варом|по'вар|по'вара
журнали'стом|журнали'ст|журнали'ста
космона'втом|космона'вт|космона'вта""".split('\n')):
    n,b,g=l.split('|'); add('instrumental',op(["Он рабо'тает … .","Мой сын хо'чет стать … .","Ра'ньше мой дя'дя был … ."][i%3],[n,b,g],f"«De» o «como»: {n}.",hab=H))
for i,l in enumerate("""под|столо'м|стол|стола'|Кот спит
за|до'мом|дом|до'ма|Маши'на стои'т
над|мо'рем|мо'ре|мо'ря|Самолёт лети'т
пе'ред|теа'тром|теа'тр|теа'тра|Я жду тебя'
ря'дом с|па'рком|парк|па'рка|Мы живём
ме'жду|дома'ми|дома'|домо'в|Де'ти игра'ют""".split('\n')):
    p,n,b,g,s=l.split('|'); add('instrumental',op(f"{s} {p} … .",[n,b,g],f"{p} pide {n}.",hab=H))
for ru,q,ops,e in [("Ключ лежи'т под ча'шкой.","¿Dónde está la llave?",["Debajo de la taza","Al lado de la taza","Dentro de la taza"],"под: debajo."),
("Остано'вка за магази'ном.","¿Dónde está la parada?",["Detrás de la tienda","Delante de la tienda","Dentro de la tienda"],"за: detrás."),
("Мы сиде'ли ме'жду А'нной и Ива'ном.","¿Dónde estaban sentados?",["Entre Anna e Iván","Detrás de Anna","Lejos de Iván"],"ме'жду: entre.")]: add('instrumental',esc(ru,q,ops,e,hab='escucha'))
# ---- prefijos ----
for s,ops,e in [
("Я … из до'ма и забы'л зонт.",["вы'шел","вошёл","дошёл"],"из: вы'шел."),
("Ма'ма … в ко'мнату и включи'ла свет.",["вошла'","вы'шла","отошла'"],"Hacia adentro: вошла'."),
("Его' нет до'ма, он уже' … .",["ушёл","пришёл","вошёл"],"Ya no está: ушёл."),
("Мы наконе'ц … до мо'ря!",["дое'хали","вы'ехали","уе'хали"],"до: дое'хали."),
("… ко мне, я тебе' что'-то покажу'.",["Подойди'","Вы'йди","Уйди'"],"ко мне: acércate, подойди'."),
("Де'ти, нельзя' … доро'гу здесь!",["переходи'ть","выходи'ть","приходи'ть"],"Cruzar: переходи'ть."),
("По доро'ге домо'й я … в апте'ку.",["зашла'","дошла'","перешла'"],"Parada breve: зашла'."),
("В про'шлом году' они' … в но'вый дом.",["перее'хали","вы'ехали","дое'хали"],"Mudarse: перее'хать."),
("Авто'бус … к остано'вке.",["подъе'хал","вы'ехал","въе'хал"],"к: подъе'хал."),
("Го'сти … по'здно, и мы сра'зу се'ли у'жинать.",["пришли'","ушли'","вы'шли"],"Llegaron: пришли'."),
("Пти'ца … в окно', и мы её до'лго лови'ли.",["влете'ла","вы'летела","улете'ла"],"в- hacia adentro: влете'ла."),
("Обы'чно он … с рабо'ты в шесть.",["прихо'дит","придёт","пришёл"],"Costumbre: прихо'дит."),
("За'втра я … к тебе' в пять.",["приду'","прихожу'","пришёл"],"Mañana, una vez: приду'."),
("Ка'ждое ле'то к нам … ба'бушка.",["приезжа'ет","прие'дет","прие'хала"],"Cada verano: приезжа'ет."),
("Она' … из кабине'та и закры'ла дверь.",["вы'шла","вошла'","подошла'"],"из: вы'шла."),
("Как … до аэропо'рта на метро'?",["дое'хать","вы'ехать","въе'хать"],"до, en transporte: дое'хать."),
("Не … к соба'ке, она' злая.".replace("злая","зла'я"),["подходи'","приходи'","выходи'"],"к: acercarse, подходи'."),
("Мы вы'шли … .",["из авто'буса","в авто'бус","к авто'бусу"],"вы'йти из."),
("Он вошёл … .",["в класс","из кла'сса","до кла'сса"],"войти' в."),
("Я подошёл … .",["к двери'","в дверь","из две'ри"],"подойти' к.")]: add('prefijos',op(s,[x.replace("к двери'","к две'ри") for x in ops],e,hab=H))
for ru,q,ops,e,v in [
("Ко'ля вы'шел, но ско'ро вернётся.","¿Qué pasa con Kolia?",["Salió un momento","Acaba de llegar","Se mudó"],"вы'шел, но ско'ро вернётся.",'f'),
("Мы прие'хали ра'ньше всех.","¿Qué dice?",["Fueron los primeros en llegar","Se fueron antes que nadie","Llegaron tarde"],"прие'хали: llegamos.",'m'),
("Заходи' к нам по'сле у'жина!","¿Qué propone?",["Que pases por su casa","Que salgas a la calle","Que te vayas ya"],"заходи' к нам.",'f'),
("По'езд отхо'дит че'рез две мину'ты.","¿Qué pasa en dos minutos?",["Sale el tren","Llega el tren","Cierra la estación"],"отхо'дит: sale, se aparta del andén.",'m'),
("Я не дошёл до конца' кни'ги.","¿Qué pasó con el libro?",["No lo terminó","Lo leyó dos veces","Lo perdió"],"дойти' до конца': llegar al final.",'m'),
("Сосе'ди уе'хали на да'чу.","¿Dónde están los vecinos?",["En la casa de campo","En su casa","En el trabajo"],"уе'хали на да'чу.",'f'),
("Сейча'с перейдём у'лицу и бу'дем до'ма.","¿Qué falta para llegar?",["Cruzar la calle","Tomar el autobús","Entrar en la tienda"],"перейдём у'лицу.",'f'),
("Кто'-то подошёл к окну'.","¿Qué oíste?",["Alguien se acercó a la ventana","Alguien abrió la ventana","Alguien saltó por la ventana"],"подошёл к окну'.",'m')]: add('prefijos',esc(ru,q,ops,e,v=v,hab='escucha'))
# ---- cual ----
for s,ops,e in [
("Где кни'га, … лежа'ла здесь?",["кото'рая","кото'рую","кото'рый"],"Ella estaba: кото'рая."),
("Вот фотогра'фия, … я нашёл.",["кото'рую","кото'рая","кото'рой"],"La encontré: кото'рую."),
("Э'то мой сосе'д, … игра'ет на гита'ре.",["кото'рый","кото'рого","кото'рому"],"Él toca: кото'рый."),
("Я ви'дел актёра, … ты лю'бишь.",["кото'рого","кото'рый","кото'рому"],"Lo quieres a él: кото'рого."),
("Кафе', … откры'лось вчера', уже' закры'то.",["кото'рое","кото'рый","кото'рая"],"кафе' es neutro: кото'рое."),
("Студе'нты, … у'чатся здесь, живу'т ря'дом.",["кото'рые","кото'рых","кото'рый"],"Varios: кото'рые."),
("Дом, в … мы жи'ли, уже' не стои'т.",["кото'ром","кото'рый","кото'рого"],"в до'ме, в кото'ром."),
("Кварти'ра, в … они' живу'т, о'чень до'рого сто'ит.",["кото'рой","кото'рая","кото'рую"],"в кварти'ре, в кото'рой."),
("Подру'га, с … я рабо'таю, из Испа'нии.",["кото'рой","кото'рая","кото'рую"],"с подру'гой, с кото'рой."),
("Друг, … я звони'л, не отве'тил.",["кото'рому","кото'рого","кото'рый"],"Llamar a alguien: кото'рому."),
("Учи'тель, о … я расска'зывал, уе'хал.",["кото'ром","кото'рому","кото'рый"],"о учи'теле, о кото'ром."),
("Я не зна'ю, … он сказа'л пра'вду.",["что","кото'рый","кото'рое"],"Es un hecho: что."),
("Я хочу', … все пришли' во'время.",["что'бы","что","кото'рые"],"Querer que otro haga: что'бы."),
("Сего'дня … , чем вчера'.",["холодне'е","холо'дный","хо'лодно"],"Comparar: холодне'е."),
("Мой чемода'н … твоего'.",["тяжеле'е","тяжёлый","тяжело'"],"Comparar sin чем: тяжеле'е твоего'."),
("Э'тот чай … , чем тот.",["вкусне'е","вку'сный","вку'сно"],"Comparar: вкусне'е."),
("Ле'том дни … , чем зимо'й.",["длинне'е","дли'нные","дли'нный"],"Comparar: длинне'е."),
("Говори'те, пожа'луйста, … .",["гро'мче","гро'мкий","гро'мкая"],"Más alto: гро'мче."),
("Э'то … краси'вый го'род в стране'.",["са'мый","са'мая","са'мое"],"го'род: са'мый.")]: add('cual',op(s,ops,e,hab=H))
for ru,q,ops,e,v in [
("Э'то врач, кото'рый мне помо'г.","¿Quién es?",["El médico que lo ayudó","El médico al que ayudó","Su hermano"],"кото'рый мне помо'г: él me ayudó.",'m'),
("Я потеря'л кни'гу, кото'рую ты мне дал.","¿Qué perdió?",["El libro que le dieron","El libro que regaló","Las llaves"],"кни'гу, кото'рую ты мне дал.",'f'),
("Мой брат вы'ше, но я сильне'е.","¿Quién es más alto?",["El hermano","Él","Son iguales"],"вы'ше: más alto.",'m'),
("Кафе', в кото'ром мы обе'дали, закры'ли.","¿Qué cerraron?",["El café donde comieron","La tienda","El restaurante de enfrente"],"кафе', в кото'ром мы обе'дали.",'f'),
("Приезжа'й ра'ньше, чем в про'шлый раз.","¿Qué le pide?",["Que llegue más temprano","Que llegue más tarde","Que no venga"],"ра'ньше, чем: más temprano que.",'f'),
("Э'то са'мая коро'ткая доро'га.","¿Cómo es este camino?",["El más corto","El más largo","El más bonito"],"са'мая коро'ткая.",'m')]:
    if ru.startswith("Я потеря'л"): v='m'
    add('cual',esc(ru,q,ops,e,v=v,hab='escucha'))
# ================= Pronunciación =================
PRON+=[
{"id":"r","t":"La р y la рь","idea":"La р rusa es nuestra «r» de «perro», algo más corta, también al principio y al final. La рь es otra cosa: una «r» suave de «pero» con la lengua subida, casi «ry».","truco":"Para рь di «ri» y quita la «i» justo antes de que suene.","pares":[par("рад","ряд","contento","fila"),par("рис","рысь","arroz","lince"),par("у'гол","у'голь","rincón","carbón")],"frases":[fr_("Я рад!","¡Me alegro!",'m'),fr_("Дверь откры'та.","La puerta está abierta."),fr_("Тепе'рь говори' ти'ше.","Ahora habla más bajo."),fr_("Три'дцать три рубля'.","Treinta y tres rublos.",'m')]},
{"id":"grupos","t":"Muchas consonantes juntas","idea":"El ruso junta consonantes sin poner una vocal en medio. Nuestro instinto es meter una «e»: «eskola». En varias palabras, además, una consonante no se dice: здра'вствуйте suena «zdrástvuite».","truco":"Alarga la primera consonante y salta a la siguiente: сссто, шшшко'ла.","pares":[],"frases":[fr_("Здра'вствуйте!","¡Hola! (formal)"),fr_("Что случи'лось?","¿Qué pasó?"),fr_("Я встре'тил дру'га.","Me encontré con un amigo.",'m'),fr_("По'здно, со'лнца уже' нет.","Es tarde, ya no hay sol."),fr_("Взро'слый биле'т, пожа'луйста.","Un boleto de adulto, por favor.")]}]
PRON[-2]["pares"].pop()
# ================= Tarjetas =================
def nuevas2():
    for x in [
    ("Со мной всё в поря'дке.","Estoy bien, no me pasa nada.","Literalmente, «conmigo todo en orden». Para preguntar: С тобо'й всё в поря'дке?",None,"instrumental",'m'),
    ("С удово'льствием!","¡Con mucho gusto!","Para aceptar una invitación. Es con с, como casi todo lo que va «con».","te","instrumental",'f'),
    ("Я за рулём.","Estoy conduciendo.","Literalmente, «detrás del volante». También explica por qué no bebes.",None,"instrumental",'m'),
    ("Ты с на'ми?","¿Vienes con nosotros?","Sin verbo: с на'ми ya lo dice todo.","patio","instrumental",'f'),
    ("Проходи'те, пожа'луйста.","Pase, por favor.","Lo oirás en una puerta, en el autobús y en la consulta del médico.","puerta","prefijos",'f'),
    ("Я уже' выхожу'.","Ya salgo.","Como en español, se dice a menudo antes de ponerse los zapatos.","puerta","prefijos",'m'),
    ("Заходи', не стесня'йся.","Entra, no tengas vergüenza.","заходи' es más casero que входи'.","puerta","prefijos",'f'),
    ("Мы прие'хали!","¡Llegamos!","También se dice en broma cuando algo acaba mal: «pues hasta aquí llegamos».","tren","prefijos",'f'),
    ("Чем ра'ньше, тем лу'чше.","Cuanto antes, mejor.","чем… тем… funciona con cualquier par: чем бо'льше, тем лу'чше.","reloj","cual",'f'),
    ("Лу'чше по'здно, чем никогда'.","Más vale tarde que nunca.","El mismo refrán y la misma estructura: лу'чше…, чем…","reloj","cual",'m'),
    ("Я хоте'л бы уточни'ть.","Quisiera aclarar una cosa.","Muy útil en un hotel o una oficina. Una mujer dice: я хоте'ла бы.","telefono","condicion",'m'),
    ("Если что, звони'.".replace("Если","Е'сли"),"Cualquier cosa, llama.","е'сли что es «si pasa algo», recortado.","telefono","condicion",'f'),
    ("Мне ка'жется, я тебя' зна'ю.","Me parece que te conozco.","мне ка'жется suaviza cualquier opinión.","metro",None,'f'),
    ("Наде'юсь, у тебя' всё хорошо'.","Espero que estés bien.","Sirve para empezar un mensaje a alguien que hace tiempo no ves.","telefono",None,'f'),
    ("Не за что.".replace("Не за","Не' за"),"De nada.","Más informal que пожа'луйста.",None,None,'m'),
    ("Как пройти' к вы'ходу?","¿Por dónde se sale?","вы'ход es la palabra que más te conviene reconocer en el metro.","metro","prefijos",'m')]: fr(x[0],x[1],x[2],x[3],x[4],x[5])
    for x in [
    ("Встре'тимся у вхо'да в парк.",["Nos vemos en la entrada del parque","Nos vimos a la salida del parque","Entremos en el parque"],"вход: entrada. встре'тимся: nos veremos.","patio","prefijos"),
    ("Он ушёл, не попроща'вшись.",["Se fue sin despedirse","Llegó sin avisar","Se fue a despedirse"],"ушёл: se fue. Lo demás es «sin haberse despedido».","puerta","prefijos"),
    ("Кто э'тот челове'к, с кото'рым ты говори'ла?",["¿Quién es la persona con la que hablabas?","¿De qué hablabas con él?","¿Quién te habló de esa persona?"],"с кото'рым: con el que.","patio","cual"),
    ("Сего'дня намно'го тепле'е.",["Hoy hace mucho más calor","Hoy hace un poco de frío","Hoy hace igual que ayer"],"намно'го + comparación: mucho más.","ventana","cual"),
    ("Я бы на твоём ме'сте подожда'л.",["Yo en tu lugar esperaría","Te esperé en tu lugar","Espérame en tu sitio"],"бы: es un consejo, no algo que pasó.","reloj","condicion"),
    ("Сади'сь ме'жду на'ми.",["Siéntate entre nosotros","Siéntate delante","Siéntate lejos"],"ме'жду на'ми: entre nosotros.","te","instrumental"),
    ("Магази'н закрыва'ется че'рез де'сять мину'т.",["La tienda cierra en diez minutos","La tienda abre en diez minutos","La tienda cerró hace diez minutos"],"закрыва'ется: se cierra. че'рез: dentro de.","reloj",None),
    ("Я почти' дошёл.",["Ya casi llego","Ya llegué","Me perdí"],"почти': casi. дошёл: llegué hasta.","noche","prefijos")]: oi(*x)
    for x in [
    ("Trabajo de médico.","Я рабо'таю врач.","Я рабо'таю врачо'м.","Trabajar «de» algo cambia el final: врачо'м.","instrumental"),
    ("Escribo con un lápiz.","Я пишу' с карандашо'м.","Я пишу' карандашо'м.","Con una herramienta no se pone с. Con с, el lápiz sería tu acompañante.","instrumental"),
    ("Soy mayor que mi hermano.","Я бо'льше ста'рый, чем брат.","Я ста'рше, чем брат.","«Más viejo» es una sola palabra: ста'рше.","cual"),
    ("La chica que vive aquí.","Де'вушка, что живёт здесь.","Де'вушка, кото'рая живёт здесь.","Se llega a oír con что en canciones y cuentos, pero lo normal es кото'рая.","cual"),
    ("Si vienes, cocino.","Е'сли ты прихо'дишь, я гото'влю.","Е'сли ты придёшь, я пригото'влю.","Para algo futuro, el ruso pone futuro en las dos partes.","condicion"),
    ("Quiero que vengas.","Я хочу', что ты придёшь.","Я хочу', что'бы ты пришёл.","Querer que otro haga algo: что'бы y pasado. A una chica: что'бы ты пришла'.","condicion")]: tr(*x)
    di("En la entrada",[('f',"Мо'жно войти'?","¿Se puede?"),('m',"Да, заходи'те!","¡Sí, pase!"),('f',"Я на мину'ту.","Es solo un minuto."),('m',"Чай вы'пить успе'ете.","Le da tiempo a un té.")],"успе'ть es «llegar a tiempo de hacer algo».","puerta","prefijos")
    di("¿Cuál?",[('m',"Дай мне кни'гу.","Dame el libro."),('f',"Каку'ю?","¿Cuál?"),('m',"Ту, кото'рая на окне'.","El que está en la ventana."),('f',"На окне' спит ко'шка.","En la ventana duerme la gata."),('m',"Под ко'шкой.","Debajo de la gata.")],"ту va como la cosa que pides; кото'рая, como la que está.","gato","cual")
    di("En el taxi",[('m',"Куда' е'дем?","¿A dónde vamos?"),('f',"В аэропо'рт. Мы успе'ем к шести'?","Al aeropuerto. ¿Llegamos para las seis?"),('m',"Е'сли не бу'дет про'бок.","Si no hay tráfico."),('f',"А они' бу'дут?","¿Y lo habrá?"),('m',"Э'то Москва'.","Esto es Moscú.")],"про'бки son «corchos» y también atascos.","reloj","condicion")
    di("Cambio de planes",[('f',"Ты где?","¿Dónde estás?"),('m',"Я уже' вы'шел.","Ya salí."),('f',"Из до'ма?","¿De casa?"),('m',"Из ду'ша.","De la ducha.")],"вы'йти из vale para cualquier sitio del que sales.","telefono","prefijos")
    cu("Мы с А'нной","Al hablar de dos personas, el ruso dice «nosotros con Anna» aunque sean solo dos: мы с А'нной es «Anna y yo».","Мы с А'нной идём в кино'.","Anna y yo vamos al cine.","te")
    cu("El tren que dura días","El Transiberiano cruza casi todo el país, de Moscú a Vladivostok, en cerca de una semana. En los vagones se comparte comida y conversación con quien toque al lado.","Мы е'дем уже' три дня.","Llevamos tres días de viaje.","tren")
    cu("La noche polar","En Múrmansk, en pleno invierno, el sol no sale durante semanas. Y en verano hay noches en que no se pone.","Зимо'й здесь нет со'лнца.","En invierno aquí no hay sol.","noche")
    cu("La marshrutka","маршру'тка es una furgoneta que hace de autobús. En muchas ciudades se avisa en voz alta dónde quieres bajar.","Останови'те здесь, пожа'луйста!","¡Pare aquí, por favor!","patio")
    cu("Brindar","На здоро'вье! no es el brindis ruso típico, aunque en las películas lo parezca: se contesta cuando te dan las gracias por la comida. Al brindar se suele decir за y por qué.","За встре'чу!","¡Por el encuentro!","te")
    je("Погна'ли!","¡Vámonos!","Para arrancar con ganas. Más callejero que пойдём.")
    je("Да ла'дно!","¡No me digas!","Según el tono: sorpresa, incredulidad o «bah, no importa».")
    je("Я на мели'.","Estoy sin un peso.","мель es un banco de arena: te quedaste encallado.")
    je("Э'то база'.".replace("база'","ба'за"),"Es una verdad básica.","Del habla de internet: algo en lo que hay que estar de acuerdo.")
    je("Я тебя' услы'шал.","Entendido.","Literalmente «te oí». En una discusión puede sonar frío.")
    mi("Ключ","puerta",[("Я нашёл ключ, кото'рый не откры'л ни одну' дверь.","Encontré una llave que no abría ninguna puerta."),("Я носи'л его' с собо'й мно'го лет.","La llevé conmigo muchos años."),("Вчера' я перее'хал в но'вый дом.","Ayer me mudé a una casa nueva."),("Ключ подошёл.","La llave encajó.")])
    mi("Сосе'д све'рху","noche",[("Ка'ждую ночь сосе'д све'рху хо'дит по ко'мнате.","Cada noche el vecino de arriba camina por la habitación."),("Сего'дня я подня'лся к нему'.","Hoy subí a verlo."),("На две'ри бы'ло напи'сано: «Я живу' вни'зу'».".replace("вни'зу'","внизу'"),"En la puerta decía: «Yo vivo abajo».")])
    mi("Друг","tren",[("В по'езде я познако'мился с челове'ком, кото'рый знал моё и'мя.","En el tren conocí a un hombre que sabía mi nombre."),("Он вы'шел ра'ньше меня'.","Se bajó antes que yo."),("На его' ме'сте лежа'ла моя' фотогра'фия.","En su asiento había una foto mía."),("На ней я был ста'рше.","En ella yo era mayor.")])
    mi("Де'рево","ventana",[("За на'шим окно'м стоя'ло де'рево.","Detrás de nuestra ventana había un árbol."),("Ка'ждый год оно' бы'ло бли'же.","Cada año estaba más cerca."),("Сего'дня у'тром кто'-то постуча'л в окно'.","Esta mañana alguien llamó a la ventana.")])
