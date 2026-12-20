"""Segunda tanda del estudio: frases de la calle (g="calle") y curiosidades (g="curioso")."""
from cortos2 import corto, E, tira, txt, ani, obj, carta, reto, tacha, CORTOS2
import cortos2
cortos2.CORTOS2=CORTOS3=[]
def piezas(l,y,de=None,a=None,**o): return cortos2.piezas(l,y,de,a,**o)
def T(tx,de=None,a=None,s=None,**k): return tira(tx,de,a,s,t=k.pop("t",76),**k)
TT=lambda a:txt("Te toca",190,a=a,t=84,g=800)
def nuevo(g,*a,**k): corto(*a,**k); CORTOS3[-1]["g"]=g
def calle(*a,ir="#hablar"): nuevo("calle",*a,ir=ir)
def curioso(*a,ir=None): nuevo("curioso",*a,ir=ir)

calle("davai","La palabra que lo hace todo","Дава́й!","imperativo","A1",[
("a1","e","Si solo aprendes una palabra de la calle, que sea esta.",.3),("a2","f","Дава'й!",.4),("a3","e","Sirve para casi todo.",.6),
("b1","e","Te proponen algo, y dices que sí.",.25),("b2","m","Пойдём в кафе'?",.3),("b3","f","Дава'й!",.3),("b4","e","Dale.",.7),
("c1","e","O el plan lo propones tú.",.25),("c2","f","Дава'й посмо'трим фильм.",.3),("c3","e","Veamos una película.",.7),
("d1","e","Y hasta sirve para despedirte.",.25),("d2","m","Ну, дава'й, пока'!",.3),("d3","e","Bueno, dale, chao.",.7),
("e1","e","Te toca. Un amigo te invita, y tú quieres ir.",.2),("e2","m","Пойдём в парк?",2.8),("e3","f","Дава'й!",.3),("e4","e","Dale. Y al parque.",.6),
("f1","e","Una palabra. Media conversación.",1.5)],[
E("a1","calle",ani("gato",270,s=1.25,habla=["a2"],emos=[["a2","feliz"]]),T("[Дава'й!:v]","a2",s="¡dale!",t=100)),
E("b1","calle",T("Пойдём в кафе'?","b2","b3",s="¿vamos a un café?"),T("[Дава'й!:v]","b3",s="¡dale!"),ani("perro",140,s=1,habla=["b2"]),ani("gata",400,s=1,habla=["b3"],emos=[["b3","feliz"]]),obj("cafe",270,560,1,"b2+.5",flota=1)),
E("c1","cuarto2",T("[Дава'й:v] посмо'трим фильм","c2",s="veamos una película"),obj("tele",270,500,1.25,"c2+.6"),ani("gata",160,s=.95,habla=["c2"]),ani("gato",390,s=.95,emos=[["c3","feliz"]])),
E("d1","parque",T("Ну, [дава'й:v], пока'!","d2",s="bueno, dale, chao"),ani("gato",150,s=1),ani("perro",380,s=1.05,habla=["d2"],saluda=1)),
E("e1","calle",TT("e2"),T("Пойдём в парк?","e2","e3",s="¿vamos al parque?"),T("[Дава'й!:v]","e3",s="¡dale!"),reto([["Дава'й!","","v"],["Пока'!","","t"]],0,"e2.b","e3",y=345,de="e2"),ani("perro",390,s=1,habla=["e2"]),ani("gato",150,s=1,habla=["e3"],emos=[["e3","feliz"]])),
E("f1","parque",T("[Дава'й!:v]",s="dale · vamos · bueno, chao",t=90),ani("gato",-70,s=1,x2=300,m=["f1","f1.b"],emo="feliz"),ani("perro",-220,s=1,x2=130,m=["f1","f1.b"]))],ir="#tema/imperativo")

curioso("gatosmuseo","El museo que contrató gatos","Эрмита́ж","lugar","A1",[
("a1","e","En San Petersburgo hay un museo enorme, y tiene gatos trabajando.",.25),("a2","f","Эрмита'ж.",.35),("a3","e","El Hermitage.",.6),
("b1","e","En mil setecientos cuarenta y cinco, el palacio estaba lleno de ratones.",.3),("b2","e","La emperatriz Isabel mandó a buscar gatos a la ciudad de Kazán. Los más grandes, y los mejores cazadores.",.3),
("b3","f","Кот ло'вит мыше'й.",.3),("b4","e","El gato caza ratones.",.7),
("c1","e","Los gatos siguen ahí, en los sótanos y en los patios.",.25),("c2","f","Коты' живу'т в музе'е.",.3),("c3","e","Los gatos viven en el museo.",.4),
("c4","f","Коты' рабо'тают в музе'е.",.3),("c5","e","Los gatos trabajan en el museo.",.7),
("d1","e","Te toca. El gato ya está en el museo. ¿Cuál es?",2.8),("d2","f","Кот в музе'е.",.3),("d3","e","Ya está ahí, así que termina en e.",.6),
("e1","e","Yo también acepto trabajo. Pero no antes de las once.",1.6)],[
E("a1","invierno",T("Эрмита'ж","a2",s="Hermitage, en San Petersburgo"),obj("palacio",270,640,1.35,seco=1),ani("gato",270,812,.75,emos=[["a3","feliz"]],seco=1)),
E("b1","palacio",txt("1745",230,a="b3",t=120,g=800),ani("raton",90,s=.6,a="b2+4"),ani("raton",270,s=.6,a="b2+4.2"),ani("raton",450,s=.6,a="b2+4.4"),obj("corona",270,420,1.5,"b2",a="b3",flota=1),
 T("Кот ло'вит [мыше'й:v]","b3",s="el gato caza ratones"),ani("raton",150,s=.6,x2=620,m=["b3","b4.b"],de="b3",seco=1),ani("gato",-90,s=1.05,x2=420,m=["b3","b4.b"],de="b3",seco=1)),
E("c1","palacio",T("Коты' [живу'т:v] в музе'[е:t]","c2","c4",s="los gatos viven en el museo"),T("Коты' [рабо'тают:v] в музе'[е:t]","c4",s="los gatos trabajan en el museo"),ani("gato",110,s=.9,habla=["c2"]),ani("gata",270,s=.95,emo="feliz"),ani("gato",430,s=.85,emos=[["c4","enojo"]])),
E("d1","palacio",TT("d2"),T("Кот в музе'[е:t]","d2",s="el gato está en el museo"),reto([["в музе'й","","v"],["в музе'е","","t"]],1,"d1.b","d2",y=345),ani("gato",270,s=1.2,habla=["d2"])),
E("e1","noche",txt("11:00",240,t=110,g=800),ani("gato",270,812,1.45,p="duerme"))])

calle("danet","¿Dijo que sí o que no?","Да нет, наве́рное","presente","A2",[
("a1","e","Un ruso puede decir sí, no y quizás, en una sola frase.",.3),("a2","f","Да нет, наве'рное.",.35),("a3","e","Sí, no, probablemente. ¿Entonces qué dijo?",.7),
("b1","e","Dijo que no. El sí del principio no es un sí. Es como nuestro pues.",.3),("b2","f","Да нет.",.3),("b3","e","Pues no.",.5),
("b4","e","Y la última palabra lo suaviza.",.25),("b5","f","Наве'рное.",.3),("b6","e","Probablemente.",.6),
("c1","e","Todo junto: pues no, creo que no.",.25),("c2","f","Да нет, наве'рное.",.7),
("d1","e","Te toca. Invitas al oso a nadar, y responde esto. ¿Va, o no va?",.2),("d2","m","Да нет, наве'рное.",2.8),("d3","e","No va. Pero te lo dice con cariño.",.6),
("e1","e","La que manda es la del medio.",1.5)],[
E("a1","cuarto2",piezas([["Да","sí","t","a2"],["нет","no","r","a2+.25"],["наве'рное","quizás","v","a2+.6"]],230,"a2",t=56),ani("perro",390,s=1,habla=["a2"]),ani("gato",150,s=1.05,emos=[["a3","triste"]]),obj("duda",150,500,1,"a3")),
E("b1","liso",txt("= [NO:r]",250,"b1+.1","b2",t=130,g=800),T("[Да нет:r]","b2","b4",s="pues no · qué va",t=90),T("[Наве'рное:v]","b5",s="probablemente",t=84),ani("gato",270,s=1.15,habla=["b2","b5"])),
E("c1","bosque",piezas([["Да","pues","n","c1+1.1"],["нет","no","x","c1+1.5"],["наве'рное","creo","v","c1+1.9"]],250,"c1+1",t=56),ani("perro",270,s=1.2,habla=["c2"])),
E("d1","playa",TT("d2"),T("Да нет, наве'рное","d2"),reto([["va","","t"],["no va","","v"]],1,"d2.b","d3",y=345,de="d2"),ani("gato",140,s=.95,emos=[["d3","triste"]]),ani("oso",390,s=1.15,habla=["d2"])),
E("e1","playa",T("Да [нет:v], наве'рное",s="manda la del medio"),ani("oso",390,s=1.15,saluda=1,emo="feliz"),ani("gato",140,s=.95))])

curioso("flores","Nunca regales doce rosas","три ро́зы · пять роз","genitivo","A1",[
("a1","e","Nunca le regales doce rosas a una rusa.",.35),("a2","e","En Rusia, los ramos pares son para los funerales. Para una fiesta, siempre impar.",.7),
("b1","f","Одна' ро'за.",.5),("b2","f","Три ро'зы.",.5),("b3","f","Пять роз.",.5),("b4","e","Una, tres, cinco. ¿Viste? La palabra cambió cada vez.",.7),
("c1","e","Con uno, normal. Con dos, tres y cuatro, un final. Y de cinco a veinte, se queda sin nada.",.7),
("d1","e","Te toca. Vas a un cumpleaños. ¿Cuál ramo llevas?",2.8),("d2","f","Семь роз.",.3),("d3","e","Siete, impar. El otro lleva seis.",.6),
("e1","f","С днём рожде'ния!",.3),("e2","e","Feliz cumpleaños. Con flores impares.",1.5)],[
E("a1","vino",txt("12",250,a="a2+3.3",t=150,g=800),*[obj("rosa",78+i%6*77,400+i//6*110,.7,a="a2+3.3") for i in range(12)],tacha(270,430,"a1+1.6",330,a="a2+3.3"),txt("¡impar!",230,"a2+4",t=96,g=800),*[obj("rosa",160+i*110,430,1.1,"a2+4") for i in range(3)],ani("gata",270,s=1,emo="triste",emos=[["a2+4","feliz"]])),
E("b1","liso",T("одна' ро'з[а:v]","b1","b2",s="una rosa"),T("три ро'з[ы:t]","b2","b3",s="tres rosas"),T("пять роз[ ·:r]","b3",s="cinco rosas"),obj("rosa",270,460,1.2),*[obj("rosa",270+d*90,460,1.1,"b2") for d in (-1,1)],*[obj("rosa",270+d*90,460,1,"b3") for d in (-2,2)],ani("gata",270,s=1,habla=["b1","b2","b3"])),
E("c1","bosque",carta(100,320,"v",[["1",74,-30],["ро'за",46,50]],"c1",w=158,h=210),carta(270,320,"t",[["2 – 4",60,-30],["ро'зы",46,50]],"c1+1.6",w=158,h=210),carta(440,320,"r",[["5 – 20",50,-30],["роз",46,50]],"c1+4.2",w=158,h=210),ani("gato",270,s=1.05)),
E("d1","cuarto2",TT("d2"),T("семь роз","d2",s="siete rosas"),reto([["шесть роз","6","v"],["семь роз","7","t"]],1,"d1.b","d2",y=345,t=38),ani("gato",160,s=1.05),*[obj("rosa",330+i*28,690-(i%2)*26,.62,"d2",r=(i-3)*.1) for i in range(7)]),
E("e1","cuarto2",T("С днём рожде'ния!","e1",s="¡feliz cumpleaños!"),ani("gato",140,s=.95,habla=["e1"]),ani("gata",400,s=1.05,emo="feliz"),*[obj("rosa",214+i*28,690-(i%2)*26,.62,r=(i-3)*.1) for i in range(7)])])

calle("normal","¿Cómo estás? Normal","Норма́льно","gustar","A1",[
("a1","e","Le preguntas a un ruso cómo está, y responde esto.",.2),("a2","m","Норма'льно.",.4),("a3","e","Normal. Y no, no está triste. Quiere decir que todo va bien.",.7),
("b1","e","Es un escalón de esta escalera. Arriba:",.2),("b2","f","Отли'чно!",.2),("b3","e","Excelente.",.4),("b4","f","Хорошо'.",.2),("b5","e","Bien.",.4),("b6","f","Норма'льно.",.2),("b7","e","Todo en orden.",.4),("b8","f","Так себе'.",.2),("b9","e","Más o menos.",.7),
("c1","e","La pregunta completa, entre amigos:",.2),("c2","f","Как дела'?",.3),("c3","m","Норма'льно. А у тебя'?",.3),("c4","e","Normal. ¿Y tú?",.7),
("d1","e","Te toca. El gato encontró una caja gigante. ¿Cómo está?",2.8),("d2","f","Отли'чно!",.3),("d3","e","Excelente. No hay nada mejor que una caja.",.6),
("e1","e","Si un ruso te dice normal, alégrate. Todo va bien.",1.5)],[
E("a1","calle",T("[Норма'льно:v]","a2",s="normal · todo bien",t=88),ani("oso",380,s=1.2,habla=["a2"]),ani("gato",140,s=1,emos=[["a2","triste"],["a3+2","feliz"]])),
E("b1","liso",*[carta(150+i*80,280+i*95,c,[[w,40,12]],k,w=270,h=80) for i,(w,c,k) in enumerate([("отли'чно","t","b2"),("хорошо'","#c9e88f","b4"),("норма'льно","v","b6"),("так себе'","r","b8")])],ani("gato",110,s=.95,habla=["b2","b4","b6","b8"],emos=[["b2","feliz"],["b6",""],["b8","triste"]])),
E("c1","parque",T("Как дела'?","c2","c3",s="¿cómo te va?",t=88),T("[Норма'льно.:v] А у тебя'?","c3",s="normal. ¿y tú?"),ani("gata",140,s=1,habla=["c2"]),ani("perro",390,s=1.05,habla=["c3"])),
E("d1","cuarto2",TT("d2"),T("[Отли'чно!:t]","d2",s="¡excelente!",t=88),reto([["Так себе'","","r"],["Отли'чно!","","t"]],1,"d1.b","d2",y=345),ani("gato",270,s=1.5,p="caja",habla=["d2"],emos=[["d2","feliz"]])),
E("e1","calle",T("[Норма'льно:v]",s="todo bien",t=88),ani("oso",380,s=1.2,emo="feliz",saluda=1),ani("gato",140,s=1,emo="feliz"))])

calle("blin","¡Panqueque!","Блин!","instrumental","A2",[
("a1","e","Se te cae el café. Y un ruso grita:",.25),("a2","m","Блин!",.35),("a3","e","¿Qué gritó? Panqueque.",.7),
("b1","e","En serio. Es esa tortilla fina y redonda que se come con crema.",.3),("b2","f","Я люблю' блины'.",.3),("b3","e","Me encantan los panqueques.",.7),
("c1","e","Pero empieza igual que una grosería, y se usa en su lugar. Como nuestro: ¡miércoles!",.3),("c2","m","Блин, я забы'л ключи'!",.3),("c3","e","¡Miércoles, olvidé las llaves!",.7),
("d1","e","Te toca. ¿Tiene hambre, o se está quejando?",.2),("d2","m","Блин, опя'ть дождь!",2.8),("d3","e","Se queja. Dice: otra vez lluvia.",.6),
("e1","e","Es suave, pero no se la digas a tu jefe. A la abuela, pídele los de verdad.",1.6)],[
E("a1","cocina",ani("perro",200,s=1.15,habla=["a2"],emos=[["a2","enojo"]]),obj("cafe",390,600,1,a="a2-.1",flota=1),obj("cafe",390,790,1,"a2-.1",r=1.7,seco=1),T("[Блин!:v]","a2",t=110),obj("blin",270,470,1.3,"a3+1")),
E("b1","cocina",T("Я люблю' [блины':v]","b2",s="me encantan los panqueques"),obj("blin",390,700,1.5),txt("блин",230,"b1+.5","b2",t=100,g=800),ani("gata",170,s=1.1,habla=["b2"],emos=[["b2","feliz"]])),
E("c1","calle",txt("¡miércoles!",230,"c1+4.2","c2",t=84,g=800),T("[Блин:v], я забы'л ключи'!","c2",s="¡miércoles, olvidé las llaves!"),obj("casa",400,680,2,seco=1),ani("perro",160,s=1.1,habla=["c2"],emos=[["c2","triste"]],seco=1),obj("llave",270,480,1.1,"c2+1.1",flota=1)),
E("d1","lluvia",TT("d2"),T("[Блин:v], опя'ть дождь!","d2"),reto([["hambre","","v"],["queja","","t"]],1,"d2.b","d3",y=345,de="d2"),ani("oso",270,s=1.2,habla=["d2"],emo="triste")),
E("e1","cocina",txt("Вку'сно!",230,"e1+3.2",t=96,g=800),obj("blin",390,700,1.5),ani("gato",170,s=1.15,emo="feliz"))],ir="#hablar")

curioso("cohete","Lo que dijo Gagarin al despegar","Пое́хали!","movimiento","A2",[
("a1","e","Doce de abril de mil novecientos sesenta y uno. Por primera vez, una persona va a salir al espacio.",.3),("a2","e","El cohete despega, y Yuri Gagarin dice una sola palabra.",.3),("a3","m","Пое'хали!",.4),("a4","e","¡Vámonos! Como quien sale en carro para la playa.",.7),
("b1","e","Hoy lo dice todo el mundo. Al arrancar el carro, o al empezar cualquier cosa.",.3),("b2","f","Ну, пое'хали!",.3),("b3","e","Bueno, ¡vámonos!",.7),
("c1","e","Pero si van a pie, cambia.",.25),("c2","f","Пошли'!",.3),("c3","e","¡Vamos! Caminando.",.7),
("d1","e","Te toca. Todos subieron al autobús. ¿Qué gritas?",2.8),("d2","f","Пое'хали!",.3),("d3","e","Con ruedas. O con cohete.",.6),
("e1","e","Próxima misión: la luna. Dicen que hay ratones.",1.6)],[
E("a1","espacio",txt("12 · IV · 1961",230,a="a2+.4",t=72,g=800),dict(q="obj",k="cohete",x=270,y=620,s=1.5,x2=270,y2=-260,m=["a3-.5","a4+2.2"],seco=1),T("[Пое'хали!:v]","a3",s="¡vámonos!",t=92),ani("gato",90,s=.7),ani("raton",450,s=.65),obj("tierra",270,560,1.2,"a4+1.9")),
E("b1","carretera",T("Ну, [пое'хали!:v]","b2",s="bueno, ¡vámonos!"),obj("bus",270,772,1.6,seco=1)),
E("c1","parque",T("[Пошли'!:t]","c2",s="¡vamos! (a pie)",t=92),ani("gata",-60,s=1,x2=400,m=["c1","c3.b"]),ani("perro",-210,s=1,x2=200,m=["c1","c3.b"])),
E("d1","carretera",TT("d2"),T("[Пое'хали!:v]","d2",s="¡vámonos!",t=92),reto([["Пошли'!","a pie","t"],["Пое'хали!","sobre ruedas","v"]],1,"d1.b","d2",y=345,t=40),obj("bus",270,772,1.5,seco=1)),
E("e1","espacio",dict(q="obj",k="cohete",x=270,y=600,s=1.3,x2=440,y2=330,m=["e1","e1.b+1"],seco=1),ani("raton",270,s=.9,saluda=1,emo="feliz"))])

calle("mozhno","Pide lo que sea con una palabra","Мо́жно?","imperativo","A1",[
("a1","e","Una sola palabra para pedir casi cualquier cosa.",.25),("a2","f","Мо'жно?",.3),("a3","e","¿Puedo? ¿Se puede?",.7),
("b1","e","Quieres sentarte. Señalas la silla.",.2),("b2","f","Мо'жно?",.5),("b3","e","Quieres un café.",.2),("b4","f","Мо'жно ко'фе?",.5),("b5","e","Quieres la cuenta.",.2),("b6","f","Мо'жно счёт?",.7),
("c1","e","Y te contestan una de estas dos.",.25),("c2","m","Мо'жно.",.3),("c3","e","Se puede.",.4),("c4","m","Нельзя'!",.3),("c5","e","Prohibido. Esta también la verás en los carteles.",.7),
("d1","e","Te toca. El gato pide pescado. ¿Le dan?",.2),("d2","f","Мо'жно ры'бу?",.3),("d3","m","Нельзя'!",2.8),("d4","e","No se puede. Ese pescado tiene dueño.",.6),
("e1","e","Primero la pregunta. Después, la pata.",1.5)],[
E("a1","cuarto",T("[Мо'жно?:v]","a2",s="¿puedo? · ¿se puede?",t=96),ani("gato",270,s=1.25,habla=["a2"])),
E("b1","cocina",T("[Мо'жно?:v]","b2","b3",s="¿puedo?"),T("[Мо'жно:v] ко'фе?","b4","b5",s="¿me da un café?"),T("[Мо'жно:v] счёт?","b6",s="¿me da la cuenta?"),obj("silla",400,730,1.3,a="b3"),obj("cafe",400,700,1.25,"b3","b5",flota=1),obj("cuenta",400,690,1.3,"b5",flota=1),ani("gato",170,s=1.1,habla=["b2","b4","b6"])),
E("c1","liso",T("[Мо'жно:t]","c2","c4",s="se puede",t=92),T("[Нельзя'!:r]","c4",s="no se puede",t=92),ani("oso",270,s=1.25,habla=["c2","c4"],emos=[["c2","feliz"],["c4","enojo"]]),obj("prohibido",270,440,1.2,"c5")),
E("d1","cocina",TT("d2"),T("Мо'жно ры'бу?","d2","d3",s="¿puedo (comer) pescado?"),T("[Нельзя'!:r]","d3"),reto([["sí","","t"],["no","","v"]],1,"d3.b","d4",y=345,de="d3"),ani("gato",130,s=.95,habla=["d2"],emos=[["d4","triste"]]),ani("oso",410,s=1.1,habla=["d3"]),obj("pez",270,580,1,flota=1)),
E("e1","cocina",T("[Мо'жно?:v]",s="¿puedo?",t=96),ani("gato",180,s=1.15,emo="feliz"),obj("pez",400,740,1.2))],ir="#tema/imperativo")

curioso("azules","El color que tú no ves","си́ний · голубо́й","concordancia","A2",[
("a1","e","¿De qué color son estos dos? Azules, dirás. Un ruso ve dos colores distintos.",.35),
("a2","f","Си'ний.",.25),("a3","e","Azul oscuro, como el mar.",.45),("a4","f","Голубо'й.",.25),("a5","e","Celeste, como el cielo.",.6),
("b1","e","Para ellos no son dos tonos. Son dos colores, como para ti el rojo y el rosado. Hasta en el arcoíris van por separado.",.7),
("c1","f","Си'нее мо'ре.",.3),("c2","e","Mar azul.",.45),("c3","f","Голубо'е не'бо.",.3),("c4","e","Cielo celeste.",.7),
("d1","e","Te toca. Una casa del color del cielo. ¿Cuál es?",2.8),("d2","f","Голубо'й дом.",.3),("d3","e","Celeste. Casa es masculino, así que termina así.",.6),
("e1","e","Mis ojos son amarillos. Gracias por preguntar.",1.6)],[
E("a1","vino",carta(144,350,"#2446b8",[[" ",20,0]],"a1+.1",w=210,h=230),carta(396,350,"#7cc4f2",[[" ",20,0]],"a1+.4",w=210,h=230),T("[си'ний:b]","a2","a4",s="azul oscuro"),T("[голубо'й:b]","a4",s="celeste"),txt("си'ний",380,"a2",t=50,x=144,g=800),txt("голубо'й",380,"a4",t=44,x=396,g=800),ani("gato",270,s=1.15)),
E("b1","campo",obj("arco",270,520,1.5,"b1+4.4"),carta(144,300,"#e0385f",[["rojo",40,12]],"b1+2.6",a="b1+4.4",w=190,h=120),carta(396,300,"#f4a3b7",[["rosado",40,12]],"b1+3.2",a="b1+4.4",w=190,h=120),ani("gato",270,s=1)),
E("c1","playa",T("[си'нее:b] мо'ре","c1","c3",s="mar azul"),T("[голубо'е:b] не'бо","c3",s="cielo celeste"),ani("gata",270,s=1.15,habla=["c1","c3"])),
E("d1","campo",TT("d2"),T("[голубо'й:b] дом","d2",s="casa celeste"),reto([["си'ний","","#5f82ee"],["голубо'й","","#9ad5f8"]],1,"d1.b","d2",y=345,t=40),obj("casaceleste",370,690,2.1),ani("gato",130,s=.95)),
E("e1","noche",ani("gato",270,812,1.9))])

calle("privet","Hola no es para todos","Приве́т · Здра́вствуйте","imperativo","A1",[
("a1","e","Le dices esto a tu jefe, y se hace un silencio.",.2),("a2","f","Приве'т!",.5),("a3","e","Es hola, pero de amigos.",.6),
("b1","e","Con jefes, desconocidos y abuelas ajenas, se usa la larga.",.25),("b2","f","Здра'вствуйте!",.35),("b3","e","Parece imposible, pero hay truco: esta letra no suena.",.4),("b4","f","Здра'вствуйте!",.7),
("c1","e","Al irte pasa lo mismo. Con amigos:",.2),("c2","f","Пока'!",.45),("c3","e","Y con los demás:",.2),("c4","f","До свида'ния!",.7),
("d1","e","Te toca. Entras a una farmacia. ¿Qué dices?",2.8),("d2","f","Здра'вствуйте!",.3),("d3","e","Muy bien. La farmacéutica no es tu prima.",.6),
("e1","e","¿Dudas? Usa la larga. Nadie se ofende por un poco de respeto.",1.6)],[
E("a1","cuarto2",T("[Приве'т!:v]","a2",s="¡hola! (a un amigo)",t=92),ani("gato",140,s=.95,habla=["a2"],saluda=1),ani("oso",390,s=1.25,emo="",emos=[["a2.b","enojo"]])),
E("b1","liso",T("[Здра'вствуйте!:t]","b2","b3",s="hola (con respeto)"),piezas([["здра'","","n"],["в","muda","x"],["ствуйте","","n"]],260,"b3",t=58,sep=4),ani("gato",270,s=1.15,habla=["b2","b4"])),
E("c1","calle",T("[Пока'!:v]","c2","c3",s="chao",t=92),T("[До свида'ния!:t]","c4",s="hasta luego (con respeto)"),ani("perro",390,s=1,a="c3"),ani("oso",390,s=1.2,de="c3"),ani("gato",140,s=1,habla=["c2","c4"],saluda=1)),
E("d1","cuarto2",TT("d2"),T("[Здра'вствуйте!:t]","d2"),reto([["Приве'т!","","v"],["Здра'вствуйте!","","t"]],1,"d1.b","d2",y=345,t=40),obj("cruz",440,560,.9),ani("gato",140,s=1,habla=["d2"]),ani("gata",390,s=1,emos=[["d2","feliz"]])),
E("e1","noche",carta(144,310,"v",[["Приве'т",44,-6],["amigos",30,46]],"e1",w=236,h=200,r=-.03),carta(396,310,"t",[["Здра'вствуйте",30,-6],["los demás",30,46]],"e1+.6",w=236,h=200,r=.03),ani("gato",270,s=1.15,emo="feliz"))])

curioso("maletas","Antes de viajar, siéntate","Прися́дем на доро́жку","movimiento","A2",[
("a1","e","Maletas listas, taxi abajo. Y los rusos, se sientan.",.25),("a2","f","Прися'дем на доро'жку.",.3),("a3","e","Sentémonos, para el camino.",.6),
("b1","e","Es una costumbre vieja. Antes de un viaje largo, todos se sientan un momento, callados.",2),("b2","e","Dicen que da suerte. Y de paso, te acuerdas de lo que falta.",.25),("b3","f","Где па'спорт?",.3),("b4","e","¿Dónde está el pasaporte?",.7),
("c1","e","Y al que se va, se le dice:",.2),("c2","f","Счастли'вого пути'!",.3),("c3","e","¡Buen viaje!",.7),
("d1","e","Te toca. Tu amiga sale para el aeropuerto. ¿Qué le dices?",2.8),("d2","f","Счастли'вого пути'!",.3),("d3","e","Buen viaje. La otra es feliz cumpleaños.",.6),
("e1","e","Un minuto sentado. En eso, soy profesional.",1.6)],[
E("a1","cuarto",T("[Прися'дем:v] на доро'жку","a2",s="sentémonos para el camino"),obj("maleta",420,750,1.15,seco=1),ani("gato",-70,s=1,x2=180,m=["a1","a1.b"]),),
E("b1","cuarto",txt("…",300,"b1.b-.3","b2",t=150,g=800),T("Где [па'спорт:v]?","b3",s="¿dónde está el pasaporte?"),ani("gato",110,s=.9,habla=["b3"],emos=[["b3","triste"]]),ani("gata",265,s=.9),obj("maleta",420,750,1.15,seco=1),obj("pasaporte",420,530,1.1,"b4",flota=1)),
E("c1","via",T("[Счастли'вого пути'!:t]","c2",s="¡buen viaje!"),obj("tren",320,772,1.05,seco=1)),
E("d1","calle",TT("d2"),T("[Счастли'вого пути'!:t]","d2",s="¡buen viaje!"),reto([["Счастли'вого пути'!","","t"],["С днём рожде'ния!","","v"]],0,"d1.b","d2",y=345,t=34),ani("gato",130,s=.95,habla=["d2"],emos=[["d2","feliz"]]),ani("gata",310,s=.95),obj("maleta",450,756,1)),
E("e1","noche",ani("gato",230,812,1.35,emo="feliz"),obj("maleta",430,756,1.15))])

calle("nichego","Nada, no pasa nada, nada mal","Ничего́","genitivo","A2",[
("a1","e","Esta palabra se escribe de una forma, y se dice de otra.",.25),("a2","f","Ничего'.",.35),("a3","e","Esta letra casi siempre suena a ge. Aquí, suena a uve, como en vino ruso.",.7),
("b1","e","Quiere decir: nada.",.2),("b2","f","Я ничего' не зна'ю.",.3),("b3","e","No sé nada. Con doble negación, igual que en español.",.7),
("c1","e","Pero si alguien te pisa y se disculpa:",.2),("c2","m","Извини'те!",.25),("c3","f","Ничего'.",.3),("c4","e","No pasa nada.",.6),
("c5","e","Y si preguntas qué tal la película:",.2),("c6","f","Ничего'!",.3),("c7","e","Nada mal.",.7),
("d1","e","Te toca. Rompes una taza, y tu amiga te dice esto. ¿Qué es?",.2),("d2","f","Ничего'!",2.8),("d3","e","No pasa nada. Por esta vez.",.6),
("e1","e","Tres frases, por el precio de nada.",1.5)],[
E("a1","vino",T("ниче[г:v]о'","a2",t=96),txt("[г:v]  →  [в:t]",390,"a3+2.6",t=110),ani("gato",270,s=1.15,habla=["a2"])),
E("b1","liso",T("Я [ничего':v] не зна'ю","b2",s="no sé nada"),ani("gato",270,s=1.25,habla=["b2"],emos=[["b2","triste"]]),obj("duda",130,560,.8,"b2"),obj("duda",410,560,.8,"b2+.4")),
E("c1","calle",T("Извини'те!","c2","c3",s="¡disculpe!"),T("[Ничего':v]","c3",s="no pasa nada",t=90),ani("oso",370,s=1.2,habla=["c2"],emo="triste",emos=[["c4","feliz"]]),ani("gato",150,s=.95,habla=["c3"],emos=[["c1","enojo"],["c3","feliz"]])),
E("c5","cuarto2",T("[Ничего'!:t]","c6",s="nada mal",t=90),obj("tele",270,480,1.25,seco=1),ani("gata",160,s=.95,habla=["c6"],emos=[["c6","feliz"]]),ani("perro",390,s=.95)),
E("d1","cocina",TT("d2"),T("[Ничего'!:v]","d2"),reto([["no sé nada","","t"],["no pasa nada","","v"]],1,"d2.b","d3",y=345,de="d2",t=36),obj("cafe",270,790,.9,r=1.7,seco=1),ani("gato",130,s=.95,emo="triste",emos=[["d3","feliz"]]),ani("gata",410,s=1,habla=["d2"])),
E("e1","noche",T("[Ничего':v]",s="nada · no pasa nada · nada mal",t=92),ani("gato",270,s=1.25,emo="feliz"))])

curioso("semana","La semana está numerada","вто́рник, четве́рг…","genitivo","A1",[
("a1","e","Los días en ruso llevan un número escondido. Y nadie te lo avisa.",.35),
("a2","f","Вто'рник.",.2),("a3","e","Martes. Viene de segundo.",.5),("a4","f","Четве'рг.",.2),("a5","e","Jueves. De cuarto.",.5),("a6","f","Пя'тница.",.2),("a7","e","Viernes. De quinto.",.7),
("b1","e","En el medio está el medio.",.2),("b2","f","Среда'.",.25),("b3","e","Miércoles.",.6),
("b4","e","Y la semana arranca el lunes.",.2),("b5","f","Понеде'льник.",.7),
("c1","e","El sábado casi suena a sábado.",.2),("c2","f","Суббо'та.",.5),("c3","e","Y el domingo se llama como la resurrección.",.2),("c4","f","Воскресе'нье.",.7),
("d1","e","Te toca. ¿Qué día es?",.2),("d2","f","Четве'рг.",2.8),("d3","e","El cuarto: jueves.",.6),
("e1","e","Segundo, medio, cuarto, quinto. Y después, siesta.",1.6)],[
E("a1","vino",txt("1 2 3 4 5 6 7",240,a="a2",t=70,g=800),T("[вто'р:v]ник","a2","a4",s="martes"),T("[четве'р:v]г","a4","a6",s="jueves"),T("[пя'т:v]ница","a6",s="viernes"),carta(100,390,"v",[["2",90,-10],["вто'р-",34,56]],"a3",w=158,h=200),carta(270,390,"t",[["4",90,-10],["четве'р-",34,56]],"a5",w=158,h=200),carta(440,390,"r",[["5",90,-10],["пят-",34,56]],"a7",w=158,h=200),ani("gato",270,s=1.05)),
E("b1","bosque",T("[сред:v]а'","b2","b4",s="miércoles: el medio"),T("понеде'льник","b5",s="lunes"),piezas([["пн","1","n"],["вт","2","n"],["ср","3","v"],["чт","4","n"],["пт","5","n"],["сб","6","n"],["вс","7","n"]],400,t=44,sep=6),ani("gato",270,s=1.05,habla=["b2","b5"])),
E("c1","noche",T("суббо'та","c2","c3",s="sábado"),T("воскресе'нье","c4",s="domingo"),ani("gata",400,s=.95,p="duerme"),ani("gato",140,s=.95,habla=["c2","c4"])),
E("d1","liso",TT("d2"),T("[четве'р:v]г","d3",s="jueves: el cuarto"),reto([["martes","2","b"],["jueves","4","v"],["viernes","5","t"]],1,"d2.b","d3",y=345,de="d2",t=34),ani("gato",270,s=1.15)),
E("e1","noche",txt("Zzz",230,"e1+3",t=110,g=800),ani("gato",270,812,1.45,p="duerme"))],ir="#numeros")

calle("koroche","Lo que no sale en los libros","ну, коро́че, ти́па","presente","A2",[
("a1","e","Nadie habla como en los libros. Los rusos también se llenan de muletillas.",.6),
("b1","f","Ну…",.2),("b2","e","Bueno, pues.",.45),("b3","f","Коро'че…",.2),("b4","e","En resumen. Aunque después no resuma nada.",.45),("b5","f","Ти'па…",.2),("b6","e","Tipo, como que.",.45),("b7","f","Вот.",.2),("b8","e","Eso. Ya está.",.7),
("c1","e","Escúchalas todas juntas.",.25),("c2","m","Ну, коро'че, я ти'па уста'л. Вот.",.4),("c3","e","Quítalas, y queda la frase de verdad.",.25),("c4","m","Я уста'л.",.3),("c5","e","Estoy cansado.",.7),
("d1","e","Te toca. ¿Qué te está diciendo ella?",.2),("d2","f","Ну, коро'че, я ти'па до'ма.",2.8),("d3","e","Que está en casa. Lo demás es relleno.",.6),
("e1","e","Cuando las oigas, no las traduzcas. Respira.",1.6)],[
E("a1","cuarto",obj("libro",270,470,1.3,flota=1),tacha(270,470,"a1+1.2",150),ani("gato",270,s=1.1)),
E("b1","liso",T("[Ну…:v]","b1","b3",s="bueno, pues…",t=92),T("[Коро'че…:v]","b3","b5",s="en resumen…",t=92),T("[Ти'па…:v]","b5","b7",s="tipo, como que…",t=92),T("[Вот.:v]","b7",s="eso, ya está",t=92),ani("perro",270,s=1.25,habla=["b1","b3","b5","b7"])),
E("c1","cuarto2",T("[Ну, коро'че,:g] я [ти'па:g] уста'л. [Вот.:g]","c2","c4"),T("Я [уста'л:v]","c4",s="estoy cansado",t=90),ani("perro",270,s=1.2,habla=["c2","c4"],a="c5"),ani("perro",270,s=1.3,p="duerme",de="c5")),
E("d1","bosque",TT("d2"),T("Ну, коро'че, я ти'па до'ма","d2","d3"),T("[Ну, коро'че,:g] я [ти'па:g] до'ма","d3"),reto([["está en casa","","v"],["está cansada","","t"]],0,"d2.b","d3",y=345,de="d2",t=34),obj("telefono",430,700,1.2),ani("gata",190,s=1.15,habla=["d2"])),
E("e1","parque",ani("gato",270,s=1.25,emo="feliz"))])

curioso("pantuflas","Deja los zapatos en la puerta","та́почки","imperativo","A2",[
("a1","e","Entras a una casa rusa, y todos te miran los pies.",.3),("a2","e","Los zapatos se quedan en la puerta.",.25),("a3","f","Сними'те, пожа'луйста, о'бувь.",.3),("a4","e","Quítese los zapatos, por favor.",.7),
("b1","e","Y a cambio te prestan esto.",.2),("b2","f","Та'почки!",.3),("b3","e","Pantuflas. Muchas casas tienen varias, solo para las visitas.",.3),("b4","f","Вот ва'ши та'почки.",.3),("b5","e","Aquí están sus pantuflas.",.7),
("c1","e","Dos palabras para la puerta.",.2),("c2","f","Сними'те.",.2),("c3","e","Quítese.",.45),("c4","f","Наде'ньте.",.2),("c5","e","Póngase.",.7),
("d1","e","Te toca. ¿Te las pones, o te las quitas?",.2),("d2","f","Наде'ньте та'почки!",2.8),("d3","e","Te las pones. El piso está frío.",.6),
("e1","e","Yo las traigo puestas de nacimiento.",1.6)],[
E("a1","cuarto2",T("[Сними'те:v] о'бувь","a3",s="quítese los zapatos"),ani("oso",390,s=1.2,habla=["a3"],seco=1),ani("gato",130,s=.95),obj("botas",250,780,.95,seco=1),tacha(250,780,"a2+.8",110)),
E("b1","cuarto2",T("[та'почки:t]","b2","b4",s="pantuflas",t=92),T("Вот ва'ши [та'почки:t]","b4",s="aquí están sus pantuflas"),obj("pantuflas",270,470,1.8,"b2",flota=1),ani("oso",390,s=1.2,habla=["b2","b4"],emo="feliz",seco=1),ani("gato",130,s=.95,seco=1)),
E("c1","liso",T("[Сними'те:v]","c2","c4",s="quítese",t=90),T("[Наде'ньте:t]","c4",s="póngase",t=90),obj("botas",150,450,1.5,"c2"),tacha(150,450,"c2+.5",150),obj("pantuflas",390,450,1.5,"c4"),ani("gata",270,s=1.05,habla=["c2","c4"])),
E("d1","cuarto2",TT("d2"),T("[Наде'ньте:t] та'почки!","d2"),reto([["me las pongo","","t"],["me las quito","","v"]],0,"d2.b","d3",y=345,de="d2",t=32),ani("oso",400,s=1.15,habla=["d2"]),ani("gato",140,s=.95),obj("pantuflas",262,786,.8,seco=1)),
E("e1","cuarto2",ani("gato",270,s=1.5,emo="feliz"),txt("Та'почки",230,t=92,g=800))],ir="#tema/imperativo")

calle("perdon","¿Cómo llamo a esa persona?","Извини́те!","imperativo","A2",[
("a1","e","En la calle, los rusos casi no usan señor ni señora. ¿Entonces cómo llamas a alguien?",.35),
("a2","f","Де'вушка!",.25),("a3","e","Muchacha. Vale para casi cualquier mujer que no sea mayor.",.5),("a4","f","Молодо'й челове'к!",.25),("a5","e","Joven. Igual que en español.",.7),
("b1","e","Si no te quieres arriesgar, empieza así.",.2),("b2","f","Извини'те!",.25),("b3","e","Disculpe. Vale para todo el mundo.",.4),("b4","f","Извини'те, где метро'?",.3),("b5","e","Disculpe, ¿dónde está el metro?",.7),
("d1","e","Te toca. Está de espaldas, y no sabes quién es. ¿Con cuál empiezas?",2.8),("d2","f","Извини'те!",.3),("d3","e","La segura. Resultó ser un oso.",.6),
("e1","e","Y después, la pregunta más útil del mundo.",.2),("e2","f","Где туале'т?",.3),("e3","e","¿Dónde está el baño?",1.6)],[
E("a1","calle",T("[Де'вушка!:v]","a2","a4",s="¡muchacha!",t=88),T("[Молодо'й челове'к!:t]","a4",s="¡joven!"),ani("gata",400,s=1,a="a4"),ani("perro",400,s=1.05,de="a4"),ani("gato",140,s=1,habla=["a2","a4"],saluda=1)),
E("b1","calle",T("[Извини'те!:v]","b2","b4",s="¡disculpe!",t=88),T("[Извини'те:v], где метро'?","b4",s="disculpe, ¿dónde está el metro?"),obj("metro",410,640,1.3,"b4+1",seco=0),ani("gato",170,s=1.1,habla=["b2","b4"])),
E("d1","parque",TT("d2"),T("[Извини'те!:v]","d2",s="¡disculpe!",t=88),reto([["Де'вушка!","","t"],["Извини'те!","","v"]],1,"d1.b","d2",y=345,t=38),obj("espalda",390,806,1.25,a="d3",seco=1),ani("oso",390,s=1.25,de="d3",seco=1,emo="feliz"),ani("gato",130,s=.95,habla=["d2"])),
E("e1","calle",T("Где [туале'т:v]?","e2",s="¿dónde está el baño?",t=84),ani("gato",270,s=1.25,habla=["e2"],emos=[["e2","triste"]]))])

curioso("sonidos","Los animales hablan ruso","гав, ква, мя́у","presente","A1",[
("a1","e","Los animales en Rusia también hablan ruso. El perro:",.2),("a2","m","Гав-гав!",.6),("a3","e","La rana:",.2),("a4","f","Ква-ква!",.6),("a5","e","El gallo:",.2),("a6","f","Кукареку'!",.6),("a7","e","El ratón:",.2),("a8","f","Пи-пи-пи!",.7),
("b1","e","Y yo, por suerte, casi igual.",.2),("b2","f","Мя'у!",.7),
("c1","f","Соба'ка ла'ет.",.25),("c2","e","El perro ladra.",.45),("c3","f","Кот мяу'кает.",.25),("c4","e","El gato maúlla.",.7),
("d1","e","Te toca. ¿Quién es?",.2),("d2","f","Кукареку'!",2.8),("d3","e","El gallo. Seguro que son las cinco de la mañana.",.6),
("e1","e","Lo mío se entiende en cualquier idioma.",1.6)],[
E("a1","campo",T("[Гав-гав!:v]","a2","a3",s="guau, guau",t=88),T("[Ква-ква!:v]","a4","a5",s="croac, croac",t=88),T("[Кукареку'!:v]","a6","a7",s="quiquiriquí",t=88),T("[Пи-пи-пи!:v]","a8",s="iii, iii",t=88),ani("perro",270,s=1.35,a="a3",habla=["a2"]),obj("rana",270,730,1.9,"a3","a5"),obj("gallo",270,700,1.7,"a5","a7"),ani("raton",270,s=1.3,de="a7",habla=["a8"])),
E("b1","cuarto",T("[Мя'у!:v]","b2",s="miau",t=100),ani("gato",270,s=1.45,habla=["b2"])),
E("c1","parque",T("Соба'ка [ла'ет:v]","c1","c3",s="el perro ladra"),T("Кот [мяу'кает:v]","c3",s="el gato maúlla"),ani("perro",390,s=1.1,habla=["c1"]),ani("gato",150,s=1.05,habla=["c3"])),
E("d1","campo",TT("d2"),T("Кукареку'!","d2",t=88),reto([["rana","","t"],["gallo","","v"],["ratón","","b"]],1,"d2.b","d3",y=345,de="d2",t=38),obj("gallo",270,700,1.6,"d3"),obj("duda",270,690,1.3,a="d3")),
E("e1","noche",ani("gato",270,s=1.5,emo="feliz"),txt("Мя'у",230,t=100,g=800))])
cortos2.CORTOS2=CORTOS2
