"""Hojas de gramática para consultar. Las cinco primeras salen de los pisos; las demás cubren los temas de los PDF antiguos."""
from base import *
import unidades, unidades2
TIT={"u01":("lugar","Dónde, a dónde, de dónde"),"u02":("gustar","Gustar, necesitar, sentir"),"u03":("tiempo","Hacía y hice: los dos verbos"),"u04":("concordancia","Género, adjetivos y de quién es"),"u05":("genitivo","No hay, no tengo y los números"),"u06":("instrumental","Con quién, con qué, como qué"),"u07":("prefijos","Entrar, salir, llegar: las piezas"),"u08":("cual","«Que» dentro de la frase: кото'рый")}
def hoja(id,t,idea,tabla,ej,mas,tema=None,piso=None): return dict(id=id,t=t,idea=idea,tabla=tabla,ejemplos=[dict(ru=a,es=b,v="fm"[i%2]) for i,(a,b) in enumerate(ej)],mas=mas,tema=tema,piso=piso)
HOJAS=[]
for u in unidades.UNIDADES:
    p=next(e for e in u['escenas'] if e['tipo']=='patron'); k,t=TIT[u['id']]
    HOJAS.append(hoja(k,t,p['idea'],p['tabla'],[(x['ru'],x['es']) for x in p['ejemplos']],p['mas'],k,u['id']))
HOJAS+=[
hoja("numeros","Los números, por piezas","Solo hay que aprender diez números y dos rebeldes. Los demás se arman con tres colas: -надцать («sobre diez»), -десят («dieces») y -сот («cientos»).",
[["","11 a 19","Decenas"],["1","оди'ннадцать","де'сять"],["2","двена'дцать","два'дцать"],["3","трина'дцать","три'дцать"],["4","четы'рнадцать","со'рок"],["5","пятна'дцать","пятьдеся'т"],["6","шестна'дцать","шестьдеся'т"],["7","семна'дцать","се'мьдесят"],["8","восемна'дцать","во'семьдесят"],["9","девятна'дцать","девяно'сто"]],
[("два'дцать во'семь","28"),("со'рок четы'ре","44"),("пятьдеся'т три","53"),("сто","100")],
["Cientos: сто, две'сти, три'ста, четы'реста, пятьсо'т, шестьсо'т, семьсо'т, восемьсо'т, девятьсо'т. Y 1000, ты'сяча.","Del 11 al 19 la fuerza cae en на: пятна'дцать. Solo 11 y 14 la tienen antes: оди'ннадцать, четы'рнадцать.","La ь va al final hasta el 30 (пятна'дцать, три'дцать) y en medio del 50 al 80 (пятьдеся'т).","Antes de una palabra femenina, 1 es одна' y 2 es две: одна' мину'та, два'дцать две мину'ты. Con neutro, одно'.","Años y autobuses usan la forma de orden, pero solo cambia la última pieza: два'дцать восьмо'й, el 28."]),
hoja("casos","Mapa de los seis casos","El ruso cambia el final de la palabra según su papel en la frase. No hace falta aprenderlos como lista: cada uno contesta a una pregunta. Vuelve aquí cuando quieras ubicarte.",
[["Caso y para qué sirve","сестра'","брат"],["Nominativo: quién hace, lo que gusta","сестра'","брат"],["Genitivo: de quién, no hay, desde","сестры'","бра'та"],["Dativo: a quién, hacia quién","сестре'","бра'ту"],["Acusativo: a quién ves, a dónde","сестру'","бра'та"],["Instrumental: con quién, con qué","сестро'й","бра'том"],["Preposicional: dónde, sobre qué","о сестре'","о бра'те"]],
[("Сестра' спит.","La hermana duerme."),("У меня' нет сестры'.","No tengo hermana."),("Я звоню' сестре'.","Llamo a mi hermana."),("Я ви'жу сестру'.","Veo a mi hermana."),("Я живу' с сестро'й.","Vivo con mi hermana."),("Я ду'маю о сестре'.","Pienso en mi hermana.")],
["Los finales -а y -я se parecen entre sí: -я suele tener la versión «suave» (неде'ля, неде'лю).","Las palabras en -ия hacen -ии: в Росси'и, в Испа'нии.","Algunas palabras extranjeras no cambian nunca: метро', кафе', пальто', ра'дио."]),
hoja("presente","Verbos en presente","Hay dos familias. Casi todo depende de la vocal de en medio: е o и. La forma de «yo» y la de «ellos» son las que conviene fijar; las demás salen de ahí.",
[["","чита'ть (е)","говори'ть (и)"],["я","чита'ю","говорю'"],["ты","чита'ешь","говори'шь"],["он, она'","чита'ет","говори'т"],["мы","чита'ем","говори'м"],["вы","чита'ете","говори'те"],["они'","чита'ют","говоря'т"]],
[("Я мно'го чита'ю.","Leo mucho."),("Ты хорошо' говори'шь.","Hablas bien."),("Они' живу'т ря'дом.","Viven al lado."),("Что ты хо'чешь?","¿Qué quieres?")],
["En muchos verbos en и, la forma «yo» cambia la consonante: ходи'ть, я хожу'; люби'ть, я люблю'; ви'деть, я ви'жу; плати'ть, я плачу'.","Irregulares que usarás a diario: хоте'ть: я хочу', ты хо'чешь, он хо'чет, мы хоти'м, вы хоти'те, они' хотя'т. Мочь: я могу', ты мо'жешь, они' мо'гут.","«Ser» no se dice en presente: Я студе'нт."]),
hoja("movimiento","Ir: идти, ходить, ехать, ездить".replace("идти","идти'").replace("ходить","ходи'ть").replace("ехать","е'хать").replace("ездить","е'здить"),"Hazte dos preguntas. ¿A pie o en transporte? ¿Un viaje concreto, ahora, en una dirección, o algo que se repite o va y vuelve?",
[["","Un viaje, una dirección","Costumbre, ida y vuelta"],["a pie","идти': я иду', ты идёшь","ходи'ть: я хожу', ты хо'дишь"],["en transporte","е'хать: я е'ду, ты е'дешь","е'здить: я е'зжу, ты е'здишь"]],
[("Сейча'с я иду' в магази'н.","Ahora voy a la tienda."),("Ка'ждый день я хожу' в парк.","Cada día voy al parque."),("За'втра мы е'дем в Каза'нь.","Mañana vamos a Kazán."),("Ле'том мы е'здим на мо'ре.","En verano vamos al mar."),("Вчера' я ходи'л в кино'.","Ayer fui al cine (y volví).")],
["Con prefijo cambia el sentido: при- es llegar (он пришёл), у- es irse (он ушёл), вы- es salir (он вы'шел).","пойти' y пое'хать marcan que te pones en camino, y sirven para el futuro: За'втра я пойду' в музе'й.","Pasado de идти': он шёл, она' шла, они' шли."]),
hoja("imperativo","Pedir y mandar","Parte de la forma «ellos», quita el final y añade й después de vocal o и después de consonante. Para «usted» o para varios, suma -те.",
[["Verbo","ellos","tú","usted, ustedes"],["чита'ть","чита'ют","чита'й","чита'йте"],["говори'ть","говоря'т","говори'","говори'те"],["смотре'ть","смо'трят","смотри'","смотри'те"],["дать","дают".replace("дают","даду'т"),"дай","да'йте"]],
[("Скажи'те, пожа'луйста, где метро'?","Dígame, por favor, ¿dónde está el metro?"),("Подожди' мину'ту.","Espera un minuto."),("Не бо'йся!","¡No tengas miedo!"),("Дава'й посмо'трим фильм.","Veamos una película.")],
["Para pedir algo una vez se usa el verbo de resultado: Закро'й дверь. Para prohibir, casi siempre el de acción: Не закрыва'й дверь.","пожа'луйста suaviza cualquier orden.","Дава'й y la forma «nosotros» es «vamos a…»: Дава'й пойдём!"]),
hoja("acusativo","A quién ves: personas y pronombres","Cuando la acción cae sobre alguien o algo, las palabras en -а y -я cambian. Las masculinas solo cambian si son seres vivos.",
[["","Nominativo","Acusativo"],["cosa masculina","фильм","Я смотрю' фильм."],["persona masculina","брат","Я ви'жу бра'та."],["femenina -а","сестра'","Я ви'жу сестру'."],["femenina -я","Та'ня","Я зна'ю Та'ню."],["neutra","письмо'","Я чита'ю письмо'."]],
[("Я тебя' понима'ю.","Te entiendo."),("Ты зна'ешь его' сестру'?","¿Conoces a su hermana?"),("Меня' зову'т Марк.","Me llamo Mark."),("Мы ждём Ива'на.","Esperamos a Iván.")],
["Los pronombres: я, меня'; ты, тебя'; он, его'; она', её; мы, нас; вы, вас; они', их.","Verbos que piden «a mí» (мне) y no меня': звони'ть, помога'ть, говори'ть. Я звоню' тебе'.","Con в y на para decir a dónde vas también es acusativo: в шко'лу."]),
hoja("comparar","Comparar: más, menos, el mejor","Para decir «más grande» el ruso no añade una palabra: cambia el final. Casi siempre es -ее. «Que» es чем, con coma delante.",
[["Palabra","Más…","Ejemplo"],["бы'стрый","быстре'е","По'езд быстре'е, чем авто'бус."],["интере'сный","интере'снее","Кни'га интере'снее, чем фильм."],["большо'й","бо'льше","Мой дом бо'льше."],["ма'ленький","ме'ньше","Э'та ко'мната ме'ньше."],["хоро'ший","лу'чше","Так лу'чше."],["плохо'й","ху'же","Сего'дня пого'да ху'же."]],
[("Сего'дня тепле'е, чем вчера'.","Hoy hace más calor que ayer."),("Мой брат ста'рше меня'.","Mi hermano es mayor que yo."),("Э'то са'мый ста'рый дом в го'роде.","Es el edificio más viejo de la ciudad."),("Говори'те ме'дленнее, пожа'луйста.","Hable más despacio, por favor.")],
["En vez de чем puedes poner lo comparado en genitivo: ста'рше, чем я = ста'рше меня'.","Cambian por dentro y conviene oírlos mucho: доро'же (дорого'й), деше'вле (дешёвый), бли'же (бли'зкий), да'льше (далеко'), гро'мче (гро'мкий), ти'ше (ти'хий), ра'ньше (ра'но), по'зже (по'здно).","«Mucho más»: гора'здо лу'чше, намно'го быстре'е.","«El más»: са'мый, que concuerda: са'мый большо'й, са'мая больша'я, са'мое большо'е."],"comparar"),
hoja("condicion","Si pasa, si pasara: е'сли y бы","Hay dos «si». Uno habla de algo posible: е'сли con futuro en las dos partes. El otro imagina lo que no es: е'сли бы con pasado en las dos partes, aunque hables de hoy.",
[["","Primera parte","Segunda parte"],["posible","Е'сли бу'дет дождь,","я оста'нусь до'ма."],["imaginado","Е'сли бы я знал,","я бы сказа'л."],["deseo","Я бы вы'пил ча'ю.",""],["consejo","На твоём ме'сте я бы подожда'л.",""]],
[("Е'сли ты придёшь, я пригото'влю у'жин.","Si vienes, prepararé la cena."),("Е'сли бы у меня' бы'ло вре'мя, я бы пое'хал с тобо'й.","Si tuviera tiempo, iría contigo."),("Я хоте'л бы ко'фе.","Quisiera un café."),("Что бы ты сде'лал?","¿Qué harías tú?")],
["En español dices «si vienes» en presente. En ruso es futuro: е'сли ты придёшь.","бы nunca cambia y le gusta ir en segundo lugar o detrás del verbo.","El mismo бы sirve para «haría» y «habría hecho»: lo aclara el contexto.","Я хоте'л бы… (ella: Я хоте'ла бы…) es la forma amable de pedir."],"condicion"),
hoja("reflexivos","Verbos con -ся","El -ся del final se parece a nuestro «se», pero va siempre pegado. Tras vocal es -сь. A veces coincide con el español y a veces no.",
[["","учи'ться","занима'ться"],["я","учу'сь","занима'юсь"],["ты","у'чишься","занима'ешься"],["он, она'","у'чится","занима'ется"],["мы","у'чимся","занима'емся"],["вы","у'читесь","занима'етесь"],["они'","у'чатся","занима'ются"]],
[("Я учу'сь в университе'те.","Estudio en la universidad."),("Магази'н открыва'ется в де'вять.","La tienda abre a las nueve."),("Мы познако'мились в Москве'.","Nos conocimos en Moscú."),("Не волну'йся!","¡No te preocupes!")],
["Coinciden con el español: одева'ться (vestirse), мы'ться (lavarse), встреча'ться (encontrarse).","No coinciden: боя'ться (temer), смея'ться (reír), нра'виться (gustar), наде'яться (esperar, tener esperanza), станови'ться (volverse).","Cosas que pasan solas: дверь откры'лась, фильм начался', уро'к ко'нчился.","-тся y -ться suenan igual, como una «tsa»."],"reflexivos"),
]
from partes import P
import partes2, partes3
ORDEN=["numeros","lugar","gustar","tiempo","concordancia","genitivo","presente","acusativo","movimiento","instrumental","prefijos","reflexivos","comparar","cual","condicion","imperativo","casos"]
HOJAS.sort(key=lambda x:ORDEN.index(x['id']))
for x in HOJAS:
    x['partes']=[dict(t=p['t'],idea=p['idea'],ej=[dict(ru=a,es=b,v="fm"[(i+n)%2]) for n,(a,b) in enumerate(p['ej'])],
        items=[dict(tipo='opcion',q=c[0],ops=c[1:],exp='',pat=x['tema'],hab='gramatica',id=f"gr-{x['id']}-{i+1}-{n+1}") for n,c in enumerate(p['chk'])]) for i,p in enumerate(P[x['id']])]
