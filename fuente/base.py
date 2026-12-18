import json,re,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','contenido','')
def ac(o):
    if isinstance(o,str): return re.sub(r"(?<=[аеиоуыэюяАЕИОУЫЭЮЯ])'", "\u0301", o)
    if isinstance(o,list): return [ac(x) for x in o]
    if isinstance(o,dict): return {k:ac(v) for k,v in o.items()}
    return o
def L(v,ru,es): return {"v":v,"ru":ru,"es":es}
def save(n,o):
    with open(OUT+n,'w',encoding='utf-8') as f: json.dump(ac(o),f,ensure_ascii=False,indent=1)

cap1=[
L('n',"Марк живёт в ста'ром до'ме, на четвёртом этаже'.","Mark vive en un edificio viejo, en el cuarto piso."),
L('n',"Он прие'хал из Ме'ксики ме'сяц наза'д.","Llegó de México hace un mes."),
L('n',"По'здний ве'чер. Марк сиди'т на ку'хне и пьёт чай.","Es tarde en la noche. Mark está sentado en la cocina y toma té."),
L('n',"Вдруг он слы'шит шаги' наверху'.","De pronto oye pasos arriba."),
L('m',"Стра'нно. Наверху' никто' не живёт.","Qué raro. Arriba no vive nadie."),
L('n',"Кто'-то идёт из ко'мнаты в коридо'р. Пото'м тишина'.","Alguien va de la habitación al pasillo. Luego, silencio."),
L('n',"И вдруг — звоно'к в дверь.","Y de repente, suena el timbre."),
L('n',"Марк идёт к две'ри и открыва'ет её. Никого' нет.","Mark va hacia la puerta y la abre. No hay nadie."),
L('n',"На полу' лежи'т запи'ска: «Не ходи' в кварти'ру со'рок семь».","En el suelo hay una nota: «No vayas al apartamento 47»."),
L('n',"Марк кладёт запи'ску на стол и ду'мает.","Mark pone la nota en la mesa y piensa."),
L('m',"Кварти'ра со'рок семь? Но в до'ме то'лько со'рок шесть кварти'р!","¿Apartamento 47? ¡Pero en el edificio solo hay 46 apartamentos!"),
L('n',"У'тром он идёт к ба'бушке Ни'не. Она' живёт на пе'рвом этаже'.","Por la mañana va a ver a la abuela Nina. Ella vive en el primer piso."),
L('m',"До'брое у'тро! Ба'бушка Ни'на, кто живёт в кварти'ре со'рок семь?","¡Buenos días! Abuela Nina, ¿quién vive en el apartamento 47?"),
L('f',"Отку'да ты зна'ешь про э'ту кварти'ру?","¿Cómo sabes de ese apartamento?"),
L('m',"Я нашёл запи'ску. Вот она'.","Encontré una nota. Aquí está."),
L('f',"Э'то писа'ла Ве'ра. Но Ве'ра уе'хала из Москвы' в про'шлом году'.","Esto lo escribió Vera. Pero Vera se fue de Moscú el año pasado."),
L('n',"Вдруг Марк получа'ет сообще'ние: «Я сно'ва до'ма. Приходи' ко мне в со'рок седьму'ю».","De pronto Mark recibe un mensaje: «Estoy en casa otra vez. Ven a verme a la 47»."),
L('f',"Она' верну'лась…","Ha vuelto…"),
]
def op(q,ops,exp,pat='lugar',**k): return dict(tipo='opcion',q=q,ops=ops,exp=exp,pat=pat,**k)   # la correcta siempre primera; la app baraja
def esc(ru,q,ops,exp,pat='lugar',v='f',**k): return dict(tipo='escucha',ru=ru,v=v,q=q,ops=ops,exp=exp,pat=pat,**k)
def resp(ru,ops,exp,pat='lugar',v='f',**k): return dict(tipo='responder',ru=ru,v=v,ops=ops,exp=exp,pat=pat,**k)
def dic(ru,es,pat='lugar',v='m',**k): return dict(tipo='dictado',ru=ru,es=es,v=v,pat=pat,**k)
def tex(q,ok,exp,pat='lugar',**k): return dict(tipo='texto',q=q,ok=ok,exp=exp,pat=pat,**k)
def orde(ru,es,alt=None,pat='lugar',**k): return dict(tipo='ordenar',ru=ru,es=es,alt=alt or [],pat=pat,**k)
EVV=["Está en un lugar","Va hacia un lugar","Viene de un lugar"]
def evv(i): return [EVV[i]]+[x for j,x in enumerate(EVV) if j!=i]

practica=[
esc("Я сейча'с на рабо'те.","¿Qué hace esta persona?",evv(0),"на рабо'те: está en el trabajo. La forma en -е responde a где."),
esc("Я иду' с рабо'ты.","¿Y ahora?",evv(2),"с рабо'ты: viene del trabajo. Responde a отку'да.",v='m'),
esc("Я е'ду к сестре'.","¿Y esta?",evv(1),"к сестре': va a ver a su hermana. Con personas, куда' usa к."),
op("Ключ лежи'т … .",["в карма'не","в карма'н","из карма'на"],"лежи'т: ya está ahí. ¿Где? В карма'не."),
op("Марк кладёт ключ … .",["в карма'н","в карма'не","из карма'на"],"кладёт: la llave va hacia el bolsillo. ¿Куда'? В карма'н."),
orde("Марк идёт к ба'бушке Ни'не.","Mark va a ver a la abuela Nina.",["К ба'бушке Ни'не идёт Марк."]),
op("Ве'ра уе'хала … в про'шлом году'.",["из Москвы'","в Москве'","на Москву'"],"уе'хала: se fue de allí. ¿Отку'да? Из Москвы'."),
resp("Где ты был вчера'?",["Я был у дру'га.","Я иду' к дру'гу.","Я от дру'га."],"Где con una persona: у дру'га, en casa de mi amigo."),
resp("Куда' ты идёшь?",["В магази'н.","В магази'не.","Из магази'на."],"Куда' pregunta por el destino: в магази'н."),
resp("Отку'да ты прие'хал?",["Из Ме'ксики.","В Ме'ксике.","В Ме'ксику."],"Отку'да pregunta por el origen: из Ме'ксики."),
dic("Он живёт на четвёртом этаже'.","Vive en el cuarto piso."),
tex("Я живу' в … . (Москва')",["Москве"],"Где? В Москве'. Las palabras en -а pasan a -е."),
orde("Вчера' мы бы'ли у ба'бушки.","Ayer estuvimos en casa de la abuela.",["Мы вчера' бы'ли у ба'бушки.","Мы бы'ли вчера' у ба'бушки.","Мы бы'ли у ба'бушки вчера'.","Вчера' у ба'бушки бы'ли мы.","У ба'бушки мы бы'ли вчера'."]),
tex("Dilo en ruso: voy a casa de mi amigo (a pie).",["Я иду к другу","Иду к другу","Я иду к моему другу","Я иду к своему другу"],"Con personas, куда' es к: Я иду' к дру'гу."),
]
reto=[
esc("Марк сейча'с у врача'.","¿Dónde está Mark?",["En el médico","Va de camino al médico","Acaba de salir del médico"],"у врача': está en el médico.",hab='escucha'),
esc("Ба'бушка е'дет из Каза'ни в Москву'.","¿A dónde va la abuela?",["A Moscú","A Kazán","Ya está en Moscú"],"из Каза'ни es de dónde sale; в Москву', a dónde va.",hab='escucha',v='m'),
esc("Я положи'л запи'ску на стол, а ключ в карма'н.","¿Dónde puso la llave?",["En el bolsillo","En la mesa","En la puerta"],"запи'ску на стол, ключ в карма'н.",hab='escucha',v='m'),
esc("Ве'ра верну'лась от сестры' по'здно ве'чером.","¿De dónde volvió Vera?",["De casa de su hermana","Del trabajo","De otra ciudad"],"от сестры': de casa de su hermana.",hab='escucha'),
dic("Я иду' к дру'гу.","Voy a casa de mi amigo.",hab='escucha'),
dic("Она' живёт на пя'том этаже'.","Ella vive en el quinto piso.",hab='escucha',v='f'),
op("¿Dónde estará esta noche la persona que escribe?",["En tu casa","En casa de su hermano","Fuera de la ciudad"],"ве'чером бу'ду у тебя': por la noche estaré en tu casa.",hab='lectura',texto="Приве'т! Я уже' в го'роде. Сейча'с е'ду к бра'ту, а ве'чером бу'ду у тебя'. Ты до'ма?"),
op("Lees esto en la entrada por la noche. ¿Qué te toca hacer?",["Subir por la escalera","Esperar diez minutos","Llamar al técnico esta noche"],"Лифт не рабо'тает: el ascensor no funciona, y el técnico llega mañana.",hab='lectura',texto="Лифт не рабо'тает. Ма'стер прие'дет за'втра у'тром."),
op("¿Quién tiene la llave?",["El vecino","Nina Petrovna","Quien escribe la nota"],"Ключ у сосе'да: la tiene el vecino.",hab='lectura',texto="Ни'на Петро'вна! Я была' у вас, но вас не' было до'ма. Ключ у сосе'да."),
op("¿De dónde volvían?",["De un concierto","De la cocina","Del trabajo"],"верну'лись с конце'рта. Los eventos van con на y с.",hab='lectura',texto="Мы верну'лись с конце'рта по'здно. Ма'ма уже' спала', а па'па сиде'л на ку'хне."),
op("Вчера' я был … .",["у Ве'ры","к Ве'ре","от Ве'ры"],"был: estuve. Где? У Ве'ры.",hab='gramatica'),
op("Поста'вь ча'йник … .",["на плиту'","на плите'","с плиты'"],"Поста'вь: lo pones. Куда'? На плиту'.",hab='gramatica'),
op("Он прие'хал … неде'лю наза'д.",["из Герма'нии","в Герма'нии","Герма'нию"],"Отку'да? Из Герма'нии.",hab='gramatica'),
op("Шко'ла нахо'дится недалеко' … .",["от до'ма","к до'му","в до'ме"],"недалеко' от: cerca de.",hab='gramatica'),
op("За'втра мы пойдём … .",["к врачу'","у врача'","от врача'"],"пойдём: iremos. Куда'? К врачу'.",hab='gramatica'),
tex("Кни'га лежи'т на … . (стол)",["столе"],"Где? На столе'.",hab='gramatica'),
]
u1={"id":"u01","n":1,"ru":"Где ты был?","es":"Contar dónde estabas, a dónde vas y de dónde vienes",
"puedes":["Decir dónde estás, a dónde vas y de dónde vienes","Entender una historia corta sobre un edificio y sus vecinos","Hablar por teléfono con alguien que no conoces"],
"escenas":[
{"id":"historia","t":"Escucha la historia","tipo":"historia","historia":"cap1"},
{"id":"patron","t":"Nota el patrón","tipo":"patron",
 "intro":"Tres frases de la historia. Fíjate en el final de la palabra del lugar.",
 "ejemplos":[
  {"ru":"Марк сиди'т на ку'хне.","es":"Está en la cocina.","marca":"ку'хне","grupo":0},
  {"ru":"Марк кладёт запи'ску на стол.","es":"La pone en la mesa.","marca":"стол","grupo":1},
  {"ru":"Ве'ра уе'хала из Москвы'.","es":"Se fue de Moscú.","marca":"Москвы'","grupo":2}],
 "pregunta":{"q":"Марк идёт … ба'бушке. ¿Está, va o viene?","ops":["Va: ¿куда'?","Está: ¿где?","Viene: ¿отку'да?"],"exp":"идёт: va hacia ella. Con personas se usa к."},
 "idea":"En español cambias la palabrita: en, a, de. En ruso cambias la palabrita y también el final del lugar. Todo depende de una pregunta: ¿está, va o viene?",
 "tabla":[["","Un lugar","Una persona"],["Está: где?","в Москве', на столе'","у ба'бушки"],["Va: куда'?","в Москву', на стол","к ба'бушке"],["Viene: отку'да?","из Москвы', со стола'","от ба'бушки"]],
 "mas":["Las parejas son fijas: si vas в, vuelves из; si vas на, vuelves с. В магази'н, из магази'на. На рабо'ту, с рабо'ты.","«En casa» y «a casa» tienen palabra propia: Я до'ма (estoy), Я иду' домо'й (voy), Я из до'ма (vengo).","Si algo ya está puesto, es где: кни'га лежи'т на столе'. Si lo estás poniendo, es куда': положи' кни'гу на стол."]},
{"id":"practica","t":"Practica","tipo":"practica","items":practica},
{"id":"dialogo","t":"Llama a Vera","tipo":"dialogo","dialogo":"vera"},
{"id":"usalo","t":"Cuéntalo tú","tipo":"usalo",
 "habla":[{"ru":"Где ты был вчера'?","v":"f","es":"¿Dónde estuviste ayer?","modelo":"Вчера' я был на рабо'те, а ве'чером я был у дру'га.","mes":"Ayer estuve en el trabajo y por la noche en casa de un amigo."},
  {"ru":"Куда' ты пойдёшь за'втра?","v":"f","es":"¿A dónde irás mañana?","modelo":"За'втра я пойду' в магази'н, а пото'м к ба'бушке.","mes":"Mañana iré a la tienda y luego a casa de mi abuela."},
  {"ru":"Отку'да ты?","v":"f","es":"¿De dónde eres?","modelo":"Я из Ме'ксики, но сейча'с я живу' в Москве'.","mes":"Soy de México, pero ahora vivo en Moscú."}],
 "escribe":{"id":"u01-ayer","t":"Cuéntale a Vera tu día de ayer","pide":"Tres o cuatro frases: dónde estuviste, a dónde fuiste y de dónde volviste.","modelo":"Вчера' у'тром я был на рабо'те. Пото'м я пошёл в магази'н. Ве'чером я был у дру'га. Я верну'лся от дру'га по'здно.","mes":"Ayer por la mañana estuve en el trabajo. Luego fui a la tienda. Por la noche estuve en casa de un amigo. Volví de casa de mi amigo tarde."}},
{"id":"reto","t":"Pruébalo con frases nuevas","tipo":"reto","n":8,"items":reto}]}
for e in u1['escenas']:
    for i,x in enumerate(e.get('items',[])): x['id']=f"u01-{e['id']}-{i+1}"
UNIDADES=[u1]
def pq(q,ops,exp): return dict(tipo='opcion',q=q,ops=ops,exp=exp,pat='historia',hab='lectura')
hist=[{"id":"cap1","ru":"Кварти'ра со'рок семь","es":"El apartamento 47, capítulo 1","escena":"puerta","nivel":"A1 a A2","nota":"Misterio en un edificio viejo. Continúa en la próxima unidad.","lineas":cap1,
 "preguntas":[pq("¿Qué encuentra Mark en el suelo?",["Una nota","Una llave","Un teléfono"],"На полу' лежи'т запи'ска."),
 pq("¿Qué tiene de raro el apartamento 47?",["En el edificio no existe ese número","Está en el primer piso","Allí vive la abuela Nina"],"В до'ме то'лько со'рок шесть кварти'р."),
 pq("¿Qué sabe la abuela Nina de Vera?",["Que se fue de Moscú el año pasado","Que vive con Mark","Que nunca salió de casa"],"Ве'ра уе'хала из Москвы' в про'шлом году'.")]},
{"id":"chainik","ru":"Кот по и'мени Ча'йник","es":"Un gato llamado Tetera","escena":"gato","nivel":"A1 a A2","nota":"Una historia corta y completa, para un rato tranquilo.","lineas":[
L('n',"У Ма'ши есть кот. Его' зову'т Ча'йник.","Masha tiene un gato. Se llama Tetera."),
L('n',"Почему' Ча'йник? Потому' что он всегда' сиди'т на плите'.","¿Por qué Tetera? Porque siempre está sentado en la estufa."),
L('n',"Вчера' ве'чером Ча'йник ушёл из до'ма.","Ayer por la noche Tetera se fue de casa."),
L('n',"Ма'ша иска'ла его' везде': под крова'тью, в шкафу', на балко'не.","Masha lo buscó por todas partes: debajo de la cama, en el armario, en el balcón."),
L('n',"Пото'м она' пошла' к сосе'ду.","Después fue a ver al vecino."),
L('f',"Извини'те, вы не ви'дели моего' кота'?","Disculpe, ¿no ha visto a mi gato?"),
L('m',"Кота'? Нет. Но у меня' на плите' стои'т стра'нный ча'йник.","¿Un gato? No. Pero en mi estufa hay una tetera rara."),
L('f',"Он се'рый?","¿Es gris?"),
L('m',"Да. И он то'лько что сказа'л «мя'у».","Sí. Y acaba de decir «miau»."),
L('n',"Тепе'рь Ча'йник живёт в двух кварти'рах и у'жинает два ра'за.","Ahora Tetera vive en dos apartamentos y cena dos veces.")],
 "preguntas":[pq("¿Por qué se llama Tetera?",["Siempre se sienta en la estufa","Es de metal","Le gusta el té"],"он всегда' сиди'т на плите'."),
 pq("¿Dónde estaba el gato?",["En casa del vecino","En el balcón","Debajo de la cama"],"у меня' на плите' стои'т стра'нный ча'йник."),
 pq("¿Cómo termina la historia?",["El gato cena en dos casas","El gato se va a otra ciudad","Masha adopta otro gato"],"живёт в двух кварти'рах и у'жинает два ра'за.")]}]

def o(ru,es,ok=True,nota=''): return dict(ru=ru,es=es,ok=ok,nota=nota)
dial=[{"id":"vera","t":"Llama a Vera","es":"Mark marca el número del mensaje. Tú eliges qué dice.","escena":"telefono","turnos":[
 {"v":"f","ru":"Алло'! Кто э'то?","es":"¿Aló? ¿Quién es?","ops":[o("Э'то Марк, ваш сосе'д.","Soy Mark, su vecino."),o("Я в Марк.","",False,"Para presentarte por teléfono: Э'то Марк.")]},
 {"v":"f","ru":"Марк? Отку'да вы зна'ете мой но'мер?","es":"¿Mark? ¿De dónde sabe mi número?","ops":[o("Вы написа'ли мне сообще'ние.","Usted me escribió un mensaje."),o("От ба'бушки Ни'ны.","De la abuela Nina."),o("К ба'бушке Ни'не.","",False,"Eso es «hacia la abuela Nina». De parte de una persona: от ба'бушки Ни'ны.")]},
 {"v":"f","ru":"Поня'тно. А где вы сейча'с?","es":"Entiendo. ¿Y dónde está ahora?","ops":[o("Я до'ма, на четвёртом этаже'.","Estoy en casa, en el cuarto piso."),o("Я домо'й, на четвёртый эта'ж.","",False,"домо'й es «a casa». Te preguntan где: Я до'ма.")]},
 {"v":"f","ru":"Хорошо'. Приходи'те ко мне, в со'рок седьму'ю.","es":"Bien. Venga a verme, a la 47.","ops":[o("А где э'та кварти'ра? В до'ме её нет!","¿Y dónde está ese apartamento? ¡En el edificio no existe!"),o("Я уже' иду' к вам.","Ya voy para allá."),o("Я уже' иду' у вас.","",False,"у вас es «en su casa». Vas hacia ella: к вам.")]},
 {"v":"f","ru":"Иди'те в подва'л. И не говори'те Ни'не.","es":"Baje al sótano. Y no se lo diga a Nina.","ops":[]}]},
{"id":"cafe","t":"Pide en una cafetería","es":"Entras con frío. La camarera te mira.","escena":"te","turnos":[
 {"v":"f","ru":"Здра'вствуйте! Что вы бу'дете?","es":"¡Hola! ¿Qué va a tomar?","ops":[o("Чай, пожа'луйста.","Un té, por favor."),o("Мо'жно ко'фе с молоко'м?","¿Me pone un café con leche?"),o("Я чай.","",False,"Eso dice «yo soy té». Basta con: Чай, пожа'луйста.")]},
 {"v":"f","ru":"Что'-нибудь ещё?","es":"¿Algo más?","ops":[o("Нет, спаси'бо.","No, gracias."),o("Да, оди'н пирожо'к с карто'шкой.","Sí, un pirozhok de papa."),o("Да, одна' пирожо'к.","",False,"пирожо'к es masculino: оди'н пирожо'к.")]},
 {"v":"f","ru":"Здесь и'ли с собо'й?","es":"¿Para tomar aquí o para llevar?","ops":[o("Здесь, пожа'луйста.","Aquí, por favor."),o("С собо'й.","Para llevar.")]},
 {"v":"f","ru":"Хорошо'. Сади'тесь, я принесу'.","es":"Muy bien. Siéntese, se lo traigo.","ops":[]}]}]


C=[]
def c(tipo,escena=None,pat=None,**k): C.append(dict(id=f"{tipo}-{sum(x['tipo']==tipo for x in C)+1}",tipo=tipo,escena=escena,pat=pat,**k))
def fr(ru,es,nota,esc_=None,pat=None,v='f'): c('frase',esc_,pat,ru=ru,es=es,nota=nota,v=v)
fr("Я то'лько что прие'хал.","Acabo de llegar.","то'лько что es «hace un momento». Una mujer dice прие'хала.","tren","tiempo",'m')
fr("Ничего' стра'шного.","No pasa nada.","Literalmente, «nada terrible». Es lo que contestas cuando alguien te pide perdón.")
fr("Мне всё равно'.","Me da igual.","Con un tono seco puede sonar a desinterés. Para ser amable: как хо'чешь, como quieras.",None,None,'m')
fr("Я сейча'с верну'сь.","Ahora vuelvo.","сейча'с también sirve para «ahora mismo, en un momento», como nuestro «ahora».","puerta","tiempo")
fr("Как тебе' э'тот фильм?","¿Qué te parece esta película?","Cambia la última palabra y sirve para todo: Как тебе' чай? Как тебе' Москва'?","ventana","gustar",'m')
fr("Мне понра'вилась э'та пе'сня.","Me gustó esta canción.","La canción manda: пе'сня es femenina, así que понра'вилась. Con фильм sería понра'вился.",None,"gustar")
fr("Я уже' почти' до'ма.","Ya casi estoy en casa.","Es el mensaje que todos mandan cuando todavía les falta media hora.","metro","lugar",'m')
fr("У меня' нет вре'мени.","No tengo tiempo.","Después de нет la palabra cambia: вре'мя se vuelve вре'мени.","reloj","genitivo")
fr("Что случи'лось?","¿Qué pasó?","Con что el verbo termina en -о, aunque lo que pasó sea algo femenino.",None,"concordancia",'m')
fr("Дава'й за'втра.","Mejor mañana.","дава'й propone algo: Дава'й пото'м, mejor luego. Дава'й посмо'трим, veamos.","telefono")
fr("Я не расслы'шал. Повтори', пожа'луйста.","No oí bien. Repite, por favor.","расслы'шал: lo oíste, pero no lo distinguiste. Una mujer dice расслы'шала. Con desconocidos: повтори'те.",None,None,'m')
fr("Мне на'до поду'мать.","Tengo que pensarlo.","Мне на'до y un infinitivo. Vale para cualquier obligación: Мне на'до спать.","ventana")
fr("Где ты был вчера' ве'чером?","¿Dónde estabas anoche?","A una mujer se le pregunta: Где ты была'? Para «ayer por la noche» basta con вчера' ве'чером.","puerta","lugar")
fr("Хорошо', что ты пришёл.","Qué bueno que viniste.","Se lo dices a un hombre. A una mujer: пришла'. A varios: пришли'.","te","tiempo")
fr("Я иду' к дру'гу.","Voy a casa de un amigo.","La palabra «casa» no aparece. к y la persona ya lo dicen todo.","patio","lugar",'m')
fr("По'здно. Пора' спать.","Es tarde. Es hora de dormir.","пора' y un infinitivo: Пора' идти', es hora de irse.","noche")
def oi(ru,ops,exp,esc_=None,pat=None,v='f'): c('oido',esc_,pat,ru=ru,ops=ops,exp=exp,v=v)
oi("Она' живёт у ба'бушки.",["Vive en casa de su abuela","Va a casa de su abuela","Viene de casa de su abuela"],"у y la persona: en casa de alguien.",None,"lugar",'m')
oi("Мы е'дем в Петербу'рг.",["Vamos a San Petersburgo","Estamos en San Petersburgo","Venimos de San Petersburgo"],"е'дем: vamos en algún transporte.","tren","lugar")
oi("Он уже' ушёл.",["Ya se fue","Ya llegó","Todavía está aquí"],"ушёл: se fue a pie. пришёл habría sido «llegó». Solo cambia el comienzo.","puerta","tiempo")
oi("Мне нра'вятся ста'рые дома'.",["Me gustan los edificios viejos","Vivo en un edificio viejo","Me gusta este edificio"],"нра'вятся, en plural, porque lo que gusta son varios.","patio","gustar",'m')
oi("За'втра бу'дет хо'лодно.",["Mañana hará frío","Ayer hizo frío","Hoy hace frío"],"за'втра es mañana y вчера' es ayer.","patio","tiempo")
oi("В холоди'льнике ничего' нет.",["No hay nada en la nevera","La nevera no funciona","No tengo nevera"],"ничего' нет: no hay nada.","te","lugar",'m')
oi("Я купи'л пять я'блок.",["Compré cinco manzanas","Voy a comprar cinco manzanas","Me comí cinco manzanas"],"купи'л es pasado y terminado. Con пять, я'блоки pasa a я'блок.",None,"genitivo",'m')
oi("Кто там?",["¿Quién es?","¿Qué hay ahí?","¿Dónde estás?"],"Es lo que se pregunta desde dentro cuando tocan a la puerta.","puerta",None)
oi("Я забы'л ключи' до'ма.",["Olvidé las llaves en casa","Perdí las llaves en la calle","Busco las llaves de casa"],"забы'л: olvidé. до'ма: en casa.","puerta","lugar",'m')
oi("Он звони'л тебе' два'жды.",["Te llamó dos veces","Te llamará más tarde","Lo llamaste dos veces"],"тебе': a ti. два'жды: dos veces.","telefono","tiempo")
def tr(es,mal,ru,exp,pat): c('trampa',None,pat,es=es,mal=mal,ru=ru,exp=exp,v='f')
tr("Voy a casa","Я иду в дом","Я иду' домо'й.","в дом es entrar en un edificio. Para ir a tu casa existe una sola palabra: домо'й.","lugar")
tr("Me gusta esta canción","Мне нравится эту песню","Мне нра'вится э'та пе'сня.","Igual que en español, la canción es la que «gusta». Por eso no cambia.","gustar")
tr("Soy estudiante","Я есть студент","Я студе'нт.","En presente, «ser» simplemente no se dice.","concordancia")
tr("Tengo 25 años","У меня есть 25 лет","Мне два'дцать пять лет.","La edad no se tiene. Es «a mí, veinticinco años».","gustar")
tr("Estuve en casa de un amigo","Я был к другу","Я был у дру'га.","к es para ir hacia él. Si ya estabas allí, у.","lugar")
tr("Escucho música","Я слушаю музыка","Я слу'шаю му'зыку.","Lo que recibe la acción cambia: -а pasa a -у.","concordancia")
tr("Llegó a Moscú","Он приехал в Москве","Он прие'хал в Москву'.","Llegar es moverse hacia un lugar. Aunque ya esté allí, el ruso pregunta куда'.","lugar")
tr("Nadie vino","Никто пришёл","Никто' не пришёл.","El ruso siempre pide не, aunque ya haya un «nadie».","tiempo")
tr("¿Qué tiempo hace hoy?","Какой сегодня погода?","Кака'я сего'дня пого'да?","пого'да es femenina, así que кака'я.","concordancia")
def di(t,ls,nota,esc_=None,pat=None): c('dialogo',esc_,pat,t=t,lineas=[L(*x) for x in ls],nota=nota)
di("Esperando en casa",[('f',"Ты где?","¿Dónde estás?"),('m',"Я в метро'.","En el metro."),('f',"Поня'тно. Жду тебя' до'ма.","Ok. Te espero en casa.")],"метро' no cambia nunca: в метро', из метро'.","metro","lugar")
di("Un té",[('f',"Чай и'ли ко'фе?","¿Té o café?"),('m',"Чай, пожа'луйста.","Té, por favor."),('f',"С са'харом?","¿Con azúcar?"),('m',"Без.","Sin.")],"Без, solo, ya es una respuesta completa.","te")
di("Número equivocado",[('m',"Алло', Ма'ша?","¿Hola? ¿Masha?"),('f',"Нет, э'то не Ма'ша.","No, no soy Masha."),('m',"Ой, извини'те. Оши'бся но'мером.","Ay, disculpe. Me equivoqué de número.")],"Una mujer dice оши'блась но'мером.","telefono")
di("Un ruido",[('f',"Ты слы'шал?","¿Oíste eso?"),('m',"Что?","¿Qué?"),('f',"Там кто'-то есть.","Hay alguien ahí."),('m',"Э'то про'сто ко'шка.","Es solo una gata.")],"кто'-то: alguien que no sabes quién es.","noche")
di("¿De dónde eres?",[('f',"Отку'да ты?","¿De dónde eres?"),('m',"Из Ме'ксики. А ты?","De México. ¿Y tú?"),('f',"А я из Каза'ни.","Yo, de Kazán.")],"А ты? devuelve la pregunta sin repetirla.",None,"lugar")
di("¿Qué tal?",[('m',"Как дела'?","¿Cómo estás?"),('f',"Норма'льно. А у тебя'?","Bien. ¿Y tú?"),('m',"То'же норма'льно.","Bien también.")],"норма'льно no es «regular». Es un «bien» de todos los días.","patio")
di("El sábado",[('f',"Пойдём в кино'?","¿Vamos al cine?"),('m',"Сего'дня не могу'. Дава'й в суббо'ту.","Hoy no puedo. Mejor el sábado."),('f',"Договори'лись!","¡Trato hecho!")],"Договори'лись cierra cualquier plan.",None,"tiempo")
def cu(t,es,ru,res,esc_): c('cultura',esc_,None,t=t,es=es,ru=ru,res=res,v='f')
cu("La panelka","пане'лька es el edificio de paneles prefabricados que llena las ciudades rusas. Se levantaron a millones en época soviética, casi idénticos entre sí.","Я живу' в пане'льке.","Vivo en una panelka.","patio")
cu("El podyezd","подъе'зд es el portal con su escalera. Un edificio largo tiene varios, y por eso una dirección puede incluir el número de portal.","Встре'тимся у подъе'зда.","Nos vemos en el portal.","puerta")
cu("Los zapatos se quedan en la puerta","En una casa rusa te descalzas al entrar, y es común que te presten unas та'почки, pantuflas.","Сними' о'бувь, пожа'луйста.","Quítate los zapatos, por favor.","puerta")
cu("Vapor ligero","Al que sale de la banya, o simplemente de la ducha, se le dice esta frase. No tiene traducción exacta: es un deseo de bienestar.","С лёгким па'ром!","Literalmente, «con vapor ligero».","te")
cu("Sentarse antes de viajar","Antes de un viaje largo es tradición que todos se sienten un momento en silencio. Luego se sale.","Прися'дем на доро'жку.","Sentémonos antes del camino.","tren")
cu("Flores en número impar","Los ramos de regalo llevan un número impar de flores. El par se reserva para los funerales.","Я купи'л пять роз.","Compré cinco rosas.",None)
cu("El primer piso está en la calle","En Rusia no hay planta baja: lo que está a nivel de la calle ya es пе'рвый эта'ж.","Магази'н на пе'рвом этаже'.","La tienda está en la planta de la calle.","patio")
def je(ru,es,nota): c('jerga',None,None,ru=ru,es=es,nota=nota,v='m')
je("Жесть!","¡Qué fuerte!","Literalmente, «hojalata». Sirve para algo duro, absurdo o increíble.")
je("Э'то кру'то!","¡Qué genial!","круто'й también describe a una persona que impresiona.")
je("Норм.","Está bien.","Es норма'льно recortado, típico de los chats.")
je("Го игра'ть!","¡Vamos a jugar!","го viene del inglés go. Se oye entre gente joven y jugadores.")
je("Забе'й.","Olvídalo, no le des vueltas.","Solo entre amigos: con desconocidos suena brusco.")
je("Э'то кринж.","Qué vergüenza ajena.","Del inglés cringe. Juvenil y muy de internet.")
def mi(t,esc_,ls): c('micro',esc_,None,t=t,lineas=[L('n',*x) for x in ls])
mi("Лифт","ascensor",[("Но'чью я е'ду в ли'фте оди'н.","De noche voy solo en el ascensor."),("Лифт остана'вливается на пя'том этаже'.","Se detiene en el quinto piso."),("Две'ри открыва'ются. Никого' нет.","Las puertas se abren. No hay nadie."),("И кто'-то говори'т: «Наве'рх, пожа'луйста».","Y alguien dice: «Arriba, por favor».")])
mi("Стена'","gato",[("Мой кот смо'трит на сте'ну.","Mi gato mira la pared."),("Ка'ждый ве'чер, в де'вять часо'в.","Cada noche, a las nueve."),("Вчера' стена' сказа'ла: «Приве'т».","Ayer la pared dijo: «Hola».")])
mi("Ста'рое фо'то","ventana",[("Я нашёл ста'рое фо'то.","Encontré una foto vieja."),("На фо'то — моя' ку'хня.","En la foto está mi cocina."),("Фо'то сде'лали сто лет наза'д.","La tomaron hace cien años."),("А мой дом постро'или в про'шлом году'.","Y mi edificio lo construyeron el año pasado.")])
mi("Звоно'к","telefono",[("Мне звони'т ма'ма.","Me llama mi mamá."),("«Иди' домо'й, у'жин на столе'!»","«¡Ven a casa, la cena está en la mesa!»"),("Но я уже' до'ма.","Pero yo ya estoy en casa."),("И ма'ма сиди'т ря'дом.","Y mi mamá está sentada a mi lado.")])
mi("Следы'","patio",[("У'тром я ви'жу на снегу' следы'.","Por la mañana veo huellas en la nieve."),("Они' иду'т из ле'са к моему' до'му.","Van del bosque a mi casa."),("Но следо'в наза'д нет.","Pero no hay huellas de vuelta.")])
def pa(ru,es,fr_,fes,nota,esc_,pat=None): c('palabra',esc_,pat,ru=ru,es=es,frase=fr_,fes=fes,nota=nota,v='f')
pa("ключ","llave","Ключ лежи'т на столе'.","La llave está en la mesa.","лежи'т: está acostada. Una botella, en cambio, стои'т, está de pie.","puerta","lugar")
pa("снег","nieve","Идёт снег.","Está nevando.","En ruso la nieve «va». La lluvia también: идёт дождь.","patio")
pa("эта'ж","piso, planta","На како'м этаже' ты живёшь?","¿En qué piso vives?","El acento salta al final: эта'ж, этаже'.","ascensor","lugar")
pa("окно'","ventana","В окне' гори'т свет.","Hay luz en la ventana.","гори'т: arde. La luz encendida «arde».","noche","lugar")

