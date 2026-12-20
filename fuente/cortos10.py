"""Segunda temporada: «Тайна маяка» (El secreto del faro). Los capítulos van después de los del tren (campo `pre`)."""
import cortos2, cortos9
from cortos2 import ani, obj, txt
from cortos4 import mueve
from cortos9 import S, A, cap, VOZ, TAM, GORRO
VOZ.update(tigre="m",foca="f"); TAM.update(tigre=1.16,foca=.8); GORRO.update(tigre="marino")
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS10=[]
cortos9.SER=dict(id="faro",base=10,es="El secreto del faro",intro=" Segunda temporada, diez capítulos. Las pistas están a la vista.",ru="Та'йна маяка'",fuera="faronoche",casa="hotel")
P=lambda k,x,y,s=1,*a,**o:obj(k,x,y,s,*a,**o)
PECES=lambda:[P("pez",110+i*105,560,.85,flota=1) for i in range(4)]

cap(1,"La última parada","Коне'чная ста'нция","A2",[
S("anden","oso@400",("n","По'езд прие'хал во Владивосто'к.","El tren llegó a Vladivostok."),("oso","Коне'чная! Все выхо'дят!","¡Última parada! ¡Todos bajan!")),
S("faro","tigre@170",("tigre","Добро' пожа'ловать! Я капита'н Ти'хон.","¡Bienvenidos! Soy el capitán Tijon."),("tigre","Мая'к не рабо'тает уже' неде'лю.","El faro lleva una semana sin funcionar.")),
S("hotel","tigre@400 gato@140:feliz",("tigre","Сего'дня на у'жин ры'ба!","¡Hoy hay pescado de cena!"),("gato","Мне нра'вится э'та гости'ница.","Me gusta este hotel."),mas=[P("pez",270,570,1.1,flota=1)]),
S("hotelnoche","gato@140 tigre@400",("gato","Вы слы'шите? Кто'-то пла'чет.","¿Oyen? Alguien llora."),("tigre","Э'то про'сто ве'тер.","Es solo el viento."))],
"¿Desde cuándo no funciona el faro?",["una semana","un año"],0,"Hace una semana. Apunta ese dato.",
S("cocina","",("tigre","Где моя' ры'ба?!","¡¿Dónde está mi pescado?!"),mas=[A("tigre",270,s=1.3,habla=["@1"],emo="enojo")]))

cap(2,"La cocina vacía","Пуста'я ку'хня","A2",[
S("cocina","tigre@400:enojo",("tigre","Вчера' бы'ло де'сять рыб.","Ayer había diez pescados."),("tigre","А сего'дня — семь!","¡Y hoy hay siete!"),mas=[txt("10",560,"@1.b-.7","@2",t=110,x=150,g=800),txt("7",560,"@2",t=120,x=150,g=800)]),
S("hotel","raton@390 gato@150",("raton","Ты хорошо' спал?","¿Dormiste bien?"),("gato","Я спал всю ночь. Но я о'чень уста'л.","Dormí toda la noche. Pero estoy muy cansado.")),
S("cocina","raton@110 gato@230",("raton","Смотри', окно' откры'то!","¡Mira, la ventana está abierta!"),("gato","Вор вы'шел че'рез окно'.","El ladrón salió por la ventana."),mas=[P("ventanaa",430,540,1)])],
"¿Cuántos pescados faltan?",["tres","siete"],0,"Diez menos siete: faltan tres. Y la ventana, abierta.",
S("cocinanoche","",("n","На сле'дующую ночь ры'ба сно'ва пропа'ла.","A la noche siguiente, volvió a desaparecer pescado."),mas=[P("ventanaa",270,560,1.4)]))

cap(3,"Huellas","Следы'","A2",[
S("faro","raton@110 gato@240",("raton","Следы' на снегу'!","¡Huellas en la nieve!"),("gato","Ма'ленькие ла'пы. Э'то не капита'н.","Patas pequeñas. No es el capitán."),mas=[P("huellas",400,815,.9,seco=1)]),
S("faro","raton@110 gato@240",("raton","Они' иду'т к маяку'…","Van hacia el faro…"),("gato","И обра'тно в гости'ницу.","Y de vuelta al hotel."),mas=[P("huellas",400,790,.8,seco=1),P("huellas",400,828,.8,"@2",r=3.14)]),
S("hotel","gato@140 raton@400",("gato","Зна'чит, вор живёт здесь.","Entonces, el ladrón vive aquí."),("raton","А почему' твоя' шля'па мо'края?","¿Y por qué está mojado tu sombrero?"),("gato","Э'то тума'н.","Es la niebla."),mas=[P("sombrero",270,580,1,"@2",flota=1)])],
"¿A dónde iban las huellas?",["al tren","al faro"],1,"Al faro, y de vuelta al hotel. El ladrón duerme bajo este techo.",
S("faro","",("raton","Э'то ла'пы ко'шки!","¡Son patas de gata!"),mas=[A("raton",150,s=1.35,habla=["@1"]),P("huellas",390,800,1,seco=1)]))

cap(4,"Sonia y la tinta","Со'ня и черни'ла","B1",[
S("hotel","raton@120 gata@400",("raton","Со'ня, где ты была' но'чью?","Sonia, ¿dónde estuviste anoche?"),("gata","Здесь. Я писа'ла но'вый рома'н.","Aquí. Escribía una novela nueva.")),
S("hotel","gata@400 gato@130",("gata","Мои' ла'пы в черни'лах. А следы' чи'стые.","Tengo tinta en las patas. Y las huellas están limpias."),("gato","Она' права'.","Tiene razón."),mas=[P("tinta",270,600,.9,flota=1)]),
S("hotel","gata@400 gato@130",("gato","Вы что'-нибудь слы'шали?","¿Oyó usted algo?"),("gata","Кто'-то ходи'л по коридо'ру. О'чень ме'дленно.","Alguien andaba por el pasillo. Muy despacio."))],
"¿Qué tenía Sonia en las patas?",["pescado","tinta"],1,"Tinta. Y un dato: en ruso, la palabra para gata sirve para cualquier gato.",
S("hotelnoche","",("gata","И он что'-то говори'л. Ти'хо-ти'хо.","Y decía algo. Muy bajito."),mas=[A("gata",270,s=1.3,habla=["@1"])]))

cap(5,"Un testigo","Свиде'тель","B1",[
S("hotel","raton@120 zorra@400",("raton","Али'са, э'то ты!","¡Alisa, fuiste tú!"),("zorra","Я не ем по'сле шести'. Я певи'ца!","Yo no como después de las seis. ¡Soy cantante!")),
S("hotel","liebre@400:feliz gato@130",("liebre","А я тепе'рь рабо'таю здесь!","¡Y yo ahora trabajo aquí!"),("gato","У вас есть ключ от ку'хни?","¿Tiene usted la llave de la cocina?"),("liebre","Есть. Но я ем то'лько морко'вь.","Sí. Pero yo solo como zanahoria."),mas=[P("llave",270,590,.8,"@2.b-.4","@3",flota=1),P("zanahoria",270,590,.9,"@3",flota=1)]),
S("hotelnoche","liebre@270",("liebre","Но'чью я ви'дел во'ра.","Anoche vi al ladrón."),("liebre","Его' глаза' бы'ли закры'ты!","¡Tenía los ojos cerrados!"))],
"¿Qué tenía de raro el ladrón?",["una llave","los ojos cerrados"],1,"Caminaba con los ojos cerrados. Rarísimo.",
S("hotel","",("liebre","И от него' па'хло ры'бой.","Y olía a pescado."),mas=[A("liebre",160,s=1.3,habla=["@1"]),P("pez",400,640,1.1,flota=1)]))

cap(6,"Ojos en el agua","Глаза' в воде'","B1",[
S("faro","gato@130 perro@260",("gato","Ша'рик, куда' веду'т следы'?","Sharik, ¿a dónde llevan las huellas?"),("perro","К мо'рю! Там па'хнет ры'бой!","¡Al mar! ¡Allá huele a pescado!")),
S("faro","raton@120 gato@250",("n","Тума'н был густо'й, как молоко'.","La niebla era espesa como la leche."),("raton","Смотри': ко'сти. Кто'-то здесь у'жинал.","Mira: espinas. Alguien cenó aquí."),mas=[P("raspa",420,800,.8,"@2",r=.2),P("raspa",380,830,.7,"@2+.3",r=-.3)]),
S("faronoche","raton@110:triste gato@240",("raton","Стой! Там глаза'!","¡Quieto! ¡Ahí hay unos ojos!"),("gato","В воде'?","¿En el agua?"),mas=[P("ojosb",400,690,.8,"@1",flota=1)])],
"¿Dónde estaban los ojos?",["en el agua","en el faro"],0,"En el agua, y miraban hacia el hotel.",
S("faronoche","",("n","И сно'ва кто'-то запла'кал.","Y otra vez, alguien se echó a llorar."),mas=[A("gato",130),A("raton",250,emo="triste")]))

cap(7,"La trampa","Лову'шка","B1",[
S("cocina","gato@140 tigre@400",("gato","Сего'дня но'чью мы пойма'ем во'ра.","Esta noche atraparemos al ladrón."),("tigre","Наконе'ц-то!","¡Por fin!")),
S("cocina","gato@140 raton@400",("gato","Пик, насы'пь муки' на пол.","Pik, echa harina en el piso."),("raton","Отли'чно! Бу'дут следы'.","¡Genial! Quedarán huellas."),mas=[P("harina",270,580,1,flota=1),P("polvo",270,822,1.1,"@1.b")]),
S("hotelnoche","gato@140 raton@400",("raton","А е'сли ты уснёшь?","¿Y si te duermes?"),("gato","Я? Никогда'!","¿Yo? ¡Nunca!")),
S("hotelnoche","",("n","Че'рез пять мину'т Ча'йник уже' спал.","Cinco minutos después, Tetera ya dormía."),mas=[ani("gato",300,812,1.1,p="duerme"),A("raton",90)])],
"¿Qué echaron en el piso?",["harina","azúcar"],0,"Harina. Quien pase por ahí va a dejar huellas.",
S("cocinanoche","",("n","В по'лночь дверь откры'лась…","A medianoche se abrió la puerta…"),mas=[P("puerta",270,672,1.35,seco=1),P("polvo",270,826,1.1,seco=1)]))

cap(8,"Medianoche","По'лночь","B1",[
S("oscuro","",("raton","Кто там?","¿Quién anda ahí?"),("n","Никто' не отве'тил.","Nadie contestó."),mas=[P("ojosb",150,700,.8,seco=1)]),
S("cocinanoche","raton@120",("raton","Следы'! Они' иду'т… из на'шей ко'мнаты?","¡Huellas! Salen… ¿de nuestro cuarto?"),mas=[P("polvo",350,820,1.1,seco=1),P("huellas",350,820,1,seco=1)]),
S("hotelnoche","raton@110",("n","Пик уви'дел шля'пу. И усы'.","Pik vio un sombrero. Y unos bigotes."),("raton","Стой! Кто ты?","¡Alto! ¿Quién eres?"),("gato","Пять мину'т…","Cinco minutos…"),mas=[A("gato",400,habla=["@3"],emo="dormido")])],
"¿Quién dice siempre «cinco minutos»?",["Misha","Tetera"],1,"Tetera. Lo dijo en el tren, la primera noche.",
S("hotelnoche","",("raton","Он спит! Спит… и идёт!","¡Está dormido! Duerme… ¡y camina!"),mas=[A("raton",110,habla=["@1"]),A("gato",260,x2=440,m=["@1","@1.b+1"],p2="sienta",emo="dormido")]))

cap(9,"¿A dónde vas?","Куда' ты идёшь?","B1",[
S("faronoche","",("n","Пик пошёл за ним к мо'рю.","Pik lo siguió hasta el mar."),("n","Ча'йник нёс три ры'бы.","Tetera llevaba tres pescados."),mas=[A("gato",170,x2=330,m=["@1","@2.b"],p2="sienta",emo="dormido"),A("raton",60,x2=150,m=["@1","@2.b"],p2="sienta"),P("caja3",420,560,.8,"@2",flota=1)]),
S("faronoche","gato@130:dormido",("n","Он положи'л ры'бу на ка'мень.","Puso el pescado sobre una piedra."),("n","Из воды' вы'лез ма'ленький тюле'нь.","Del agua salió una foquita."),mas=[P("piedra",380,810,1.1,seco=1),P("caja3",380,752,.6,"@1.b-.6","@2"),A("foca",380,790,de="@2")]),
S("faronoche","raton@120 foca@390:triste",("raton","Так э'то ты пла'кал!","¡Así que eras tú quien lloraba!"),("foca","Я потеря'л ма'му. Мая'к не рабо'тает.","Perdí a mi mamá. El faro no funciona."))],
"¿Quién lloraba por las noches?",["la foquita","el viento"],0,"La foquita. Sin la luz del faro, su mamá no la encuentra.",
S("faronoche","",("raton","Ча'йник, просни'сь!","¡Tetera, despierta!"),mas=[A("raton",130,s=1.2,habla=["@1"]),A("gato",370,s=1.1,emo="dormido")]))

cap(10,"La luz del faro","Свет маяка'","B1",[
S("faronoche","gato@390 raton@130",("gato","Где я? Почему' я на мо'ре?","¿Dónde estoy? ¿Qué hago en el mar?"),("raton","Ты вор, Ча'йник. Са'мый до'брый вор в ми'ре.","Eres el ladrón, Tetera. El más bueno del mundo."),("gato","Я слы'шал его' да'же во сне.","Lo oía hasta en sueños.")),
S("faroluz","oso@130:feliz tigre@290",("n","Ми'ша почини'л мая'к.","Misha arregló el faro."),("tigre","Да бу'дет свет!","¡Que se haga la luz!")),
S("faroluz","",("n","Ма'ма уви'дела свет и приплыла'.","La mamá vio la luz y llegó nadando."),("foca","Ма'ма!","¡Mamá!"),mas=[A("foca",170,habla=["@2"],emos=[["@1.b","feliz"]]),ani("foca",330,806,1.25,de="@1.b-.8",emo="feliz")]),
S("hotel","",("tigre","Сего'дня ры'ба для всех!","¡Hoy hay pescado para todos!"),mas=[A("tigre",270,s=1.05,habla=["@1"],emo="feliz"),A("zorra",60,s=.72,emo="feliz"),A("gata",150,s=.72,emo="feliz"),A("perro",390,s=.72,emo="feliz"),A("liebre",480,s=.72,emo="feliz"),P("caja3",270,500,.9,flota=1)])],
"¿Por qué salía Tetera de noche?",["tenía hambre","oía llorar"],1,"Oía llorar. Dormido y todo, estaba resolviendo el caso.",
S("hotelnoche","",("gato","Де'ло закры'то. А тепе'рь… пять мину'т.","Caso cerrado. Y ahora… cinco minutos."),mas=[ani("gato",290,812,1.15,p="duerme")]),ultimo=1)
cortos2.CORTOS2=_antes
