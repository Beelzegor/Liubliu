"""Cuarta tanda: jerga gamer (g="gamer")."""
import cortos2
from cortos2 import corto, E, txt, ani, obj, carta, reto, tacha
from cortos3 import T, TT, piezas
from cortos4 import mueve
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS5=[]
def gamer(*a,ir=None): corto(*a,ir=ir); CORTOS5[-1]["g"]="gamer"
def jug(k,x,**o): return ani(k,x,cascos=1,**o)   # jugador con audífonos
def vida(de=None,a=None,v=1,v2=None,m=None,y=300,**o): return dict(q="vida",y=y,v=v,**({"de":de} if de else {}),**({"a":a} if a else {}),**({"v2":v2,"m":m} if m else {}),**o)

gamer("go","Dos letras y ya estás jugando","Го!","imperativo","A1",[
("a1","e","Te llega un mensaje de dos letras.",.2),("a2","m","Го!",.35),("a3","e","Viene del inglés, y quiere decir: ¡dale, vamos!",.7),
("b1","e","Sirve solo, o con algo detrás.",.2),("b2","m","Го игра'ть!",.3),("b3","e","¡Vamos a jugar!",.45),("b4","m","Го в ка'тку?",.3),("b5","e","¿Echamos una partida?",.7),
("c1","e","Esa palabra, partida, la vas a oír mil veces.",.2),("c2","f","Ка'тка.",.35),("c3","e","Un partido, una ronda completa.",.7),
("d1","e","Te toca. Quieres jugar ya. ¿Qué escribes?",2.8),("d2","m","Го!",.3),("d3","e","Dos letras. La otra es para despedirse.",.6),
("e1","e","Es de jugar con amigos. A tu jefe, no le escribas esto.",1.6)],[
E("a1","setup",T("[Го!:v]","a2",s="¡dale! ¡vamos!",t=110),jug("gato",160,s=1.05),obj("telefono",400,560,1.3,flota=1),obj("monitor",400,740,1.2,seco=1)),
E("b1","pixel",T("[Го:v] игра'ть!","b2","b4",s="¡vamos a jugar!"),T("[Го:v] в ка'тку?","b4",s="¿echamos una partida?"),jug("perro",150,s=1.05,habla=["b2","b4"]),jug("gata",390,s=1.05,emos=[["b4","feliz"]]),obj("mando",270,560,1.1,flota=1)),
E("c1","setup",T("[ка'тка:t]","c2",s="partida",t=96),jug("gata",160,s=1.05,habla=["c2"]),obj("monitor",400,740,1.2,seco=1),obj("mando",270,540,1,"c2",flota=1)),
E("d1","pixel",TT("d2"),T("[Го!:v]","d2",s="¡dale!",t=110),reto([["Пока'!","","t"],["Го!","","v"]],1,"d1.b","d2",y=345),jug("gato",270,s=1.2,emos=[["d2","feliz"]])),
E("e1","setup",jug("gato",160,s=1.1,emo="feliz"),obj("monitor",400,740,1.2,seco=1))],ir="#tema/imperativo")

gamer("verbogamer","La fábrica de verbos gamer","хи́лить, кра́фтить, лу́тать","presente","A2",[
("a1","e","¿Sabes inglés de videojuegos? Entonces ya sabes verbos rusos.",.35),
("a2","e","Toma curar, en inglés. Ponle un final ruso.",.3),("a3","f","Хи'лить.",.35),("a4","e","Curar a alguien del equipo.",.7),
("b1","e","Y así, todos.",.2),("b2","f","Кра'фтить.",.25),("b3","e","Fabricar cosas.",.4),("b4","f","Фа'рмить.",.25),("b5","e","Repetir y repetir, para juntar recursos.",.4),("b6","f","Лу'тать.",.25),("b7","e","Recoger el botín.",.7),
("c1","e","Y se conjugan como cualquier verbo ruso.",.2),("c2","f","Я хи'лю. Ты хи'лишь. Он хи'лит.",.4),("c3","e","Yo curo, tú curas, él cura.",.7),
("d1","e","Te toca. Abriste un cofre lleno de cosas. ¿Qué estás haciendo?",2.8),("d2","m","Я лу'таю!",.3),("d3","e","Recojo el botín.",.6),
("e1","e","Yo farmeo siestas desde que nací.",1.6)],[
E("a1","pixel",txt("heal",230,"a2+.3","a3",t=110,g=800),T("[хил:v][ить:t]","a3",s="curar",t=100),vida("a3",None,.2,.95,["a3","a4.b"],y=390),jug("gata",400,s=1.05,habla=["a3"]),jug("perro",150,s=1.05,emo="triste",emos=[["a4","feliz"]]),obj("pocion",270,560,1.1,"a2")),
E("b1","cueva",T("[крафт:v][ить:t]","b2","b4",s="fabricar",t=90),T("[фарм:v][ить:t]","b4","b6",s="juntar recursos",t=90),T("[лут:v][ать:t]","b6",s="recoger el botín",t=90),jug("perro",150,s=1.05,habla=["b2","b4","b6"]),obj("espada",400,640,1.5,"b2","b4"),*[obj("gema",330+i%3*62,760-i//3*64,.8,f"b4+{i*.28:.2f}","b6") for i in range(6)],obj("cofre",400,730,1.4,"b6")),
E("c1","liso",carta(270,330,"t",[["я хи'лю",44,-58],["ты хи'лишь",44,2],["он хи'лит",44,62]],"c2",w=330,h=220),jug("gata",270,s=1.1,habla=["c2"])),
E("d1","cueva",TT("d2"),T("Я [лу'таю!:v]","d2",s="¡recojo el botín!",t=88),reto([["лу'таю","","v"],["хи'лю","","t"]],0,"d1.b","d2",y=345),jug("perro",150,s=1.05,habla=["d2"],emos=[["d2.b","feliz"]]),obj("cofre",400,730,1.4)),
E("e1","noche",ani("gato",270,812,1.45,p="duerme"),txt("+1 Zzz",230,t=100,g=800))])

gamer("izi","Fácil, y con educación","и́зи · ГГ","comparar","A1",[
("a1","e","Ganaste sin sudar. ¿Qué dices?",.2),("a2","m","И'зи!",.35),("a3","e","¡Fácil! Inglés, con sombrero ruso.",.7),
("b1","e","La palabra de los libros es esta.",.2),("b2","f","Легко'.",.35),("b3","e","Fácil. Y lo contrario:",.2),("b4","f","Сло'жно.",.35),("b5","e","Difícil.",.7),
("c1","e","Al terminar la partida, el saludo del que sabe jugar.",.2),("c2","m","Гэ-гэ'!",.35),("c3","e","Buena partida. Se escribe con dos letras, iguales.",.7),
("d1","e","Te toca. Perdiste, pero fue una partida hermosa. ¿Qué escribes?",2.8),("d2","m","Гэ-гэ'!",.3),("d3","e","Buena partida. Decir fácil después de perder, no queda bien.",.6),
("e1","e","Ganar es fácil. Ganar con clase, es de gato.",1.6)],[
E("a1","pixel",T("[И'зи!:v]","a2",s="¡fácil!",t=110),jug("perro",270,s=1.2,habla=["a2"],emo="feliz"),obj("trofeo",420,740,1)),
E("b1","liso",T("[легко':t]","b2","b4",s="fácil",t=96),T("[сло'жно:r]","b4",s="difícil",t=92),jug("gata",270,s=1.15,habla=["b2","b4"],emos=[["b2","feliz"],["b4","triste"]])),
E("c1","setup",T("[ГГ:v]","c2",s="buena partida · se lee: гэ-гэ",t=120),jug("oso",150,s=1.1,habla=["c2"]),obj("monitor",400,740,1.2,seco=1)),
E("d1","pixel",TT("d2"),T("[ГГ!:v]","d2",s="¡buena partida!",t=110),reto([["и'зи","","t"],["ГГ","","v"]],1,"d1.b","d2",y=345),jug("gato",150,s=1.05,emo="triste",emos=[["d2","feliz"]]),jug("perro",390,s=1.05,emo="feliz"),obj("trofeo",270,600,.8,flota=1)),
E("e1","noche",jug("gato",230,s=1.3,emo="feliz"),obj("trofeo",430,750,1.1))],ir="#hablar")

gamer("rata","La rata del rincón","кры́са · в углу́","lugar","A2",[
("a1","e","Llevas dos minutos buscando al último enemigo. Está agachado en una esquina.",.25),("a2","f","Кры'са!",.35),("a3","e","¡Rata! Así se le grita al que se esconde y espera.",.7),
("b1","e","¿Dónde está la rata?",.2),("b2","f","Он сиди'т в углу'.",.35),("b3","e","Está sentado en el rincón.",.5),("b4","e","Ojo. Rincón tiene un final especial, con la fuerza atrás.",.2),("b5","f","У'гол. В углу'.",.7),
("c1","e","Pasa lo mismo con bosque.",.2),("c2","f","Лес. В лесу'.",.5),("c3","e","En el bosque.",.7),
("d1","e","Te toca. ¿Dónde está el enemigo?",.2),("d2","m","Он в углу'!",2.8),("d3","e","En el rincón. Como siempre.",.6),
("e1","e","Yo lo llamo cazar con paciencia.",1.6)],[
E("a1","cueva",T("[Кры'са!:r]","a2",s="¡rata! (el que se esconde)",t=100),jug("raton",440,s=.75),jug("gato",-70,s=1,x2=200,m=["a1","a1.b"],emos=[["a2","enojo"]])),
E("b1","cueva",T("Он сиди'т в [углу':v]","b2","b5",s="está sentado en el rincón"),T("у'гол  →  в угл[у':v]","b5",s="rincón → en el rincón"),jug("raton",440,s=.8,emo="feliz"),jug("gata",140,s=1.05,habla=["b2","b5"]),dict(q="flecha",x1=200,y1=560,x2=420,y2=620,alto=50,c="v",de="b2+.4",a="b5")),
E("c1","parque",T("лес  →  в лес[у':v]","c2",s="bosque → en el bosque"),ani("oso",270,s=1.2)),
E("d1","pixel",TT("d2"),T("Он в углу'!","d2",t=88),reto([["en el bosque","","t"],["en el rincón","","v"]],1,"d2.b","d3",y=345,de="d2",t=34),jug("perro",140,s=1.05,habla=["d2"]),jug("raton",440,s=.8)),
E("e1","cuarto",ani("gato",270,s=1.45,p="caja",mira=1))])

gamer("cangrejo","¿Por qué me dicen cangrejo?","рак · нуб","concordancia","A2",[
("a1","e","Fallas tres tiros seguidos, y alguien te dice cangrejo.",.25),("a2","m","Ты рак!",.35),("a3","e","En los juegos, es el que juega fatal. Hoy suena a veterano, de partidas antiguas.",.7),
("b1","e","El más común viene del inglés.",.2),("b2","f","Нуб.",.35),("b3","e","Novato. Y la palabra normal, sin burla:",.2),("b4","f","Новичо'к.",.35),("b5","e","Principiante. Viene de nuevo.",.7),
("c1","e","¿Y tú qué contestas? Con dignidad:",.2),("c2","f","Я ещё учу'сь!",.35),("c3","e","¡Todavía estoy aprendiendo!",.7),
("d1","e","Te toca. ¿Cuál es la palabra sin burla?",2.8),("d2","f","Новичо'к.",.3),("d3","e","Principiante. Todos empezamos ahí.",.6),
("e1","e","Hasta el mejor jugador fue, un día, un cangrejo.",1.6)],[
E("a1","pixel",T("Ты [рак!:r]","a2",s="¡eres un cangrejo! (juegas fatal)",t=100),jug("perro",150,s=1.05,habla=["a2"]),obj("cangrejo",400,745,1.3,"a1+2"),jug("gato",400,s=1,a="a1+2")),
E("b1","liso",T("[нуб:r]","b2","b4",s="novato (con burla)",t=100),T("[нов:v]ичо'к","b4",s="principiante",t=90),piezas([["но'вый","nuevo","v","b5"],["→","","n"],["новичо'к","principiante","n","b5+.8"]],420,"b5",t=40),jug("gata",270,s=1.05,habla=["b2","b4"])),
E("c1","setup",T("Я ещё [учу'сь!:v]","c2",s="¡todavía estoy aprendiendo!"),jug("gato",160,s=1.1,habla=["c2"],emos=[["c3","feliz"]]),obj("monitor",400,740,1.2,seco=1)),
E("d1","pixel",TT("d2"),T("[новичо'к:v]","d2",s="principiante",t=90),reto([["нуб","","r"],["новичо'к","","v"]],1,"d1.b","d2",y=345,t=38),obj("cangrejo",270,735,1.5)),
E("e1","pixel",obj("cangrejo",190,745,1.2),obj("trofeo",390,740,1.2))],ir="#tema/reflexivos")

gamer("carga","El que carga con todo","Тащи́!","presente","B1",[
("a1","e","Quedas tú solo contra cinco. Todo el equipo te grita:",.2),("a2","m","Тащи'!",.35),("a3","e","¡Arrastra! O sea: carga con el equipo.",.7),
("b1","e","El verbo de siempre es arrastrar. Una maleta, por ejemplo.",.2),("b2","f","Он та'щит чемода'н.",.35),("b3","e","Arrastra una maleta.",.5),("b4","e","Y en la partida:",.2),("b5","f","Он та'щит!",.35),("b6","e","¡Está cargando con todos!",.7),
("c1","e","La fuerza salta. En yo, va al final. En los demás, al principio.",.25),("c2","f","Я тащу'. Ты та'щишь. Он та'щит.",.7),
("d1","e","Te toca. Eres el héroe. ¿Cómo dices: yo cargo?",2.8),("d2","m","Я тащу'!",.3),("d3","e","Fuerza al final. Como los héroes.",.6),
("e1","e","A mí me cargan. Literalmente. Del sofá a la cama.",1.6)],[
E("a1","pixel",T("[Тащи'!:v]","a2",s="¡carga con el equipo!",t=110),vida("a1","a2",.15,y=300),jug("gato",140,s=1.15,emos=[["a2","enojo"]]),*[obj("fantasma",300+i%3*85,640+i//3*95,.75,f"a1+{.3+i*.2:.1f}",flota=1) for i in range(5)]),
E("b1","calle",T("Он [та'щит:v] чемода'н","b2",s="arrastra una maleta"),ani("perro",-60,s=1.1,x2=330,m=["b1","b3.b"]),mueve("maleta",-210,756,180,756,["b1","b3.b"],1,seco=1)),
E("b4","pixel",T("Он [та'щит!:v]","b5",s="¡carga con todos!",t=90),jug("perro",390,s=1.2,emo="enojo"),jug("gata",80,s=.75),jug("gato",215,s=.75,p="sienta"),obj("trofeo",390,520,.8,"b6")),
E("c1","liso",carta(270,340,"v",[["я тащу'",44,-58],["ты та'щишь",44,2],["он та'щит",44,62]],"c2",w=330,h=220),jug("perro",270,s=1.1,habla=["c2"])),
E("d1","pixel",TT("d2"),T("Я [тащу'!:v]","d2",s="¡yo cargo!",t=96),reto([["та'щу","","t"],["тащу'","","v"]],1,"d1.b","d2",y=345),jug("gato",270,s=1.25,habla=["d2"],emos=[["d1","enojo"],["d2.b","feliz"]])),
E("e1","cuarto2",ani("gato",270,812,1.45,p="duerme"))])

gamer("detras","¡Detrás de ti!","сза́ди, сле́ва, спра́ва","lugar","A1",[
("a1","e","Esta palabra te salva la vida. En el juego, y en la calle.",.25),("a2","f","Сза'ди!",.4),("a3","e","¡Detrás!",.7),
("b1","e","Las otras tres:",.2),("b2","f","Сле'ва!",.3),("b3","e","¡A la izquierda!",.45),("b4","f","Спра'ва!",.3),("b5","e","¡A la derecha!",.45),("b6","f","Впереди'!",.3),("b7","e","¡Adelante, enfrente!",.7),
("c1","e","Y para avisar de cualquier peligro:",.2),("c2","m","Осторо'жно!",.35),("c3","e","¡Cuidado!",.7),
("d1","e","Te toca. ¿De dónde viene?",.2),("d2","m","Спра'ва!",2.5),("d3","e","De la derecha.",.5),("d4","e","¿Y ahora?",.2),("d5","m","Сза'ди!",2.5),("d6","e","Detrás. Demasiado tarde.",.6),
("e1","e","Nadie sorprende a un gato. Bueno, casi nadie.",1.6)],[
E("a1","cueva",T("[Сза'ди!:r]","a2",s="¡detrás!",t=104),jug("gato",330,s=1.2,mira=1,emos=[["a3","triste"]]),obj("fantasma",110,640,1.1,"a1+1.5",flota=1)),
E("b1","pixel",T("[Сле'ва!:v]","b2","b4",s="¡a la izquierda!",t=96),T("[Спра'ва!:t]","b4","b6",s="¡a la derecha!",t=96),T("[Впереди'!:b]","b6",s="¡enfrente!",t=92),jug("gata",270,s=1.1,habla=["b2","b4","b6"]),obj("fantasma",75,620,1,"b2","b4",flota=1),obj("fantasma",465,620,1,"b4","b6",flota=1),obj("fantasma",270,470,1,"b6",flota=1)),
E("c1","cueva",T("[Осторо'жно!:r]","c2",s="¡cuidado!"),jug("perro",270,s=1.2,habla=["c2"],emo="triste"),obj("fuego",90,730,1.2),obj("fuego",450,730,1.2)),
E("d1","pixel",TT("d2"),T("Спра'ва!","d2",t=92),reto([["izquierda","←","v"],["derecha","→","t"]],1,"d2.b","d3",y=345,de="d2",t=36),jug("gato",270,s=1.1),obj("fantasma",465,640,1,"d3",flota=1)),
E("d4","cueva",txt("Otra más",190,a="d5",t=84,g=800),T("Сза'ди!","d5",t=92),reto([["enfrente","","b"],["detrás","","r"]],1,"d5.b","d6",y=345,de="d5",t=36),jug("gato",320,s=1.1,emos=[["d6","triste"]]),obj("fantasma",110,650,1.1,"d6",flota=1)),
E("e1","noche",jug("gato",330,s=1.2,emo="feliz"),obj("fantasma",110,640,1,"e1+1.8",flota=1))])

gamer("ayuda","Órdenes para tu equipo","Прикро́й! Жди!","imperativo","A2",[
("a1","e","Sin equipo no hay victoria. Aprende a pedir.",.25),("a2","f","Помоги'!",.35),("a3","e","¡Ayúdame!",.7),
("b1","f","Прикро'й меня'!",.3),("b2","e","¡Cúbreme!",.5),("b3","f","Жди!",.3),("b4","e","¡Espera!",.5),("b5","f","Бежи'м!",.3),("b6","e","¡Corramos!",.7),
("c1","e","Si es a todo el grupo, pégale te al final.",.25),("c2","f","Помоги'те!",.35),("c3","e","¡Ayúdenme! Esta también sirve en una emergencia de verdad.",.7),
("d1","e","Te toca. Tu compañero quiere entrar solo. ¿Cómo lo frenas?",2.8),("d2","f","Жди!",.3),("d3","e","¡Espera! La otra es: corramos.",.6),
("e1","e","Pedir ayuda no es perder. Es cooperativo.",1.6)],[
E("a1","cueva",T("[Помоги'!:v]","a2",s="¡ayúdame!",t=96),vida("a1",None,.7,.15,["a1","a2.b"],y=330),jug("gata",270,s=1.2,habla=["a2"],emos=[["a2","triste"]]),obj("fantasma",90,630,.9,"a1+.8",flota=1),obj("fantasma",450,630,.9,"a1+1.2",flota=1)),
E("b1","pixel",T("[Прикро'й:v] меня'!","b1","b3",s="¡cúbreme!"),T("[Жди!:r]","b3","b5",s="¡espera!",t=104),T("[Бежи'м!:t]","b5",s="¡corramos!",t=96),obj("escudo",400,560,1.2,"b1","b3"),jug("gata",150,s=1.05,a="b5",habla=["b1","b3"]),jug("perro",400,s=1.05,a="b5"),jug("gata",150,s=1.05,x2=640,m=["b5","b6.b"],de="b5",seco=1),jug("perro",400,s=1.05,x2=880,m=["b5","b6.b"],de="b5",seco=1)),
E("c1","liso",T("помоги'[те!:v]","c2",s="¡ayúdenme! · ¡ayúdeme!",t=92),jug("gata",270,s=1.2,habla=["c2"])),
E("d1","cueva",TT("d2"),T("[Жди!:r]","d2",s="¡espera!",t=104),reto([["Бежи'м!","","t"],["Жди!","","r"]],1,"d1.b","d2",y=345),jug("gata",130,s=1.05,habla=["d2"]),jug("perro",330,s=1.05),obj("fuego",470,740,1.1)),
E("e1","pixel",jug("gato",110,s=.9,emo="feliz"),jug("gata",270,s=.95,emo="feliz"),jug("perro",430,s=.95,emo="feliz"))])

gamer("excusas","Excusas para cuando pierdes","У меня́ лага́ет!","gustar","A2",[
("a1","e","Perdiste. Pero no fue culpa tuya. Nunca es culpa tuya.",.25),("a2","m","У меня' лага'ет!",.35),("a3","e","¡Tengo lag! Se me traba.",.7),
("b1","e","Otra clásica.",.2),("b2","f","У меня' мы'шка слома'лась!",.35),("b3","e","¡Se me rompió el ratón! La misma palabra para el de la mesa, y el del queso.",.7),
("c1","e","Y la definitiva.",.2),("c2","m","Он чи'тер!",.35),("c3","e","¡Es un tramposo!",.5),("c4","e","Fíjate en el truco: en mí pasa algo. No lo hice yo.",.25),("c5","f","У меня'…",.7),
("d1","e","Te toca. La pantalla se congela. ¿Qué gritas?",2.8),("d2","m","У меня' лага'ет!",.3),("d3","e","Se me traba. Y quizás hasta es verdad.",.6),
("e1","e","A mí no se me rompió el ratón. Se me escapó.",1.7)],[
E("a1","setup",T("У меня' [лага'ет!:v]","a2",s="¡se me traba! ¡tengo lag!"),jug("perro",160,s=1.1,emo="triste",habla=["a2"]),obj("monitor",400,740,1.2,seco=1),txt("DERROTA",230,a="a2",t=88,g=800)),
E("b1","setup",T("У меня' [мы'шка:v] слома'лась!","b2",s="¡se me rompió el ratón!"),jug("gata",140,s=1.05,habla=["b2"],emos=[["b2","triste"]]),obj("raton",300,770,1.1,"b2"),ani("raton",440,s=.85,de="b3+2.2")),
E("c1","pixel",T("Он [чи'тер!:r]","c2","c5",s="¡es un tramposo!",t=96),T("[У меня':v]…","c5",s="en mí, a mí me pasa…",t=96),jug("perro",140,s=1.05,habla=["c2"],emos=[["c2","enojo"]]),jug("oso",400,s=1.2,emo="feliz")),
E("d1","setup",TT("d2"),T("У меня' [лага'ет!:v]","d2",s="¡se me traba!"),reto([["Он чи'тер!","","r"],["Лага'ет!","","v"]],1,"d1.b","d2",y=345,t=38),jug("perro",160,s=1.1,habla=["d2"]),obj("monitor",400,740,1.2,seco=1)),
E("e1","noche",ani("raton",90,812,.8,x2=640,m=["e1+1.5","e1.b+1"],seco=1),ani("gato",270,s=1.25,mira=1,a="e1.b+.4"),ani("gato",-60,s=1.1,x2=400,m=["e1.b+.4","e1.b+2"],de="e1.b+.4",seco=1))])

gamer("imba","De injusto a genial","и́мба","concordancia","A2",[
("a1","e","Un arma demasiado fuerte. Nadie puede contra ella.",.2),("a2","m","Э'то и'мба!",.35),("a3","e","Viene de desequilibrado, en inglés. Es lo que está roto, de tan bueno.",.7),
("b1","e","Pero se escapó de los juegos. Hoy, cualquier cosa genial lo es.",.2),("b2","f","Э'тот борщ — и'мба!",.35),("b3","e","Esta sopa es una locura.",.5),("b4","f","Э'та пе'сня — и'мба!",.35),("b5","e","Esta canción es una locura.",.7),
("c1","e","¿Viste el cambio? Con sopa, masculino. Con canción, femenino.",.25),("c2","f","Э'тот. Э'та.",.7),
("d1","e","Te toca. Este pescado es una locura. Pescado es femenino.",2.8),("d2","f","Э'та ры'ба — и'мба!",.3),("d3","e","Femenino. Y delicioso.",.6),
("e1","e","El gato siempre estuvo roto. Nueve vidas, y sin parche.",1.6)],[
E("a1","cueva",T("Э'то [и'мба!:v]","a2",s="¡está roto! (demasiado fuerte)",t=92),jug("perro",160,s=1.1,habla=["a2"]),obj("espada",390,600,2,flota=1)),
E("b1","cocina",T("[Э'тот:b] борщ — и'мба!","b2","b4",s="esta sopa es una locura"),T("[Э'та:v] пе'сня — и'мба!","b4",s="esta canción es una locura"),obj("borsch",400,730,1.4,a="b4"),txt("♪ ♫",560,"b4",x=400,t=110,g=800),ani("gata",170,s=1.1,habla=["b2","b4"],emos=[["b3","feliz"]])),
E("c1","liso",carta(144,330,"b",[["э'тот",56,-6],["él",32,50]],"c1+1",h=200),carta(396,330,"v",[["э'та",56,-6],["ella",32,50]],"c1+2.4",h=200),ani("gata",270,s=1.1,habla=["c2"])),
E("d1","cocina",TT("d2"),T("[Э'та:v] ры'ба — и'мба!","d2",s="este pescado es una locura"),reto([["э'тот","","b"],["э'та","","v"]],1,"d1.b","d2",y=345),ani("gato",170,s=1.1,emos=[["d2","feliz"]]),obj("pez",400,700,1.3,flota=1)),
E("e1","pixel",jug("gato",270,s=1.3,emo="feliz"),txt("♥ × 9",250,t=110,g=800))])

gamer("arde","Cuando te arde la partida","бомби́т","gustar","B1",[
("a1","e","Pierdes cinco seguidas. Se te sube la sangre. En ruso:",.2),("a2","m","У меня' бомби'т!",.35),("a3","e","Me está bombardeando por dentro. O sea: estoy que exploto.",.7),
("b1","e","Y si el que arde es otro:",.2),("b2","f","У него' подгора'ет.",.35),("b3","e","Se le está quemando. Es un verbo de cocina.",.7),
("c1","e","¿Qué se le dice a alguien así?",.2),("c2","f","Споко'йно!",.35),("c3","e","Tranquilo.",.45),("c4","f","Э'то про'сто игра'.",.35),("c5","e","Es solo un juego. Dilo, y corre.",.7),
("d1","e","Te toca. El oso tiró el control. ¿Qué le dices?",2.8),("d2","f","Споко'йно!",.3),("d3","e","Tranquilo. La otra, es echarle gasolina.",.6),
("e1","e","Si te arde, descansa. La partida siempre vuelve.",1.6)],[
E("a1","setup",T("У меня' [бомби'т!:r]","a2",s="¡estoy que exploto!"),jug("oso",160,s=1.15,habla=["a2"],emo="enojo"),obj("fuego",160,500,1,"a2"),obj("monitor",400,740,1.2,seco=1)),
E("b1","cocina",T("У него' [подгора'ет:r]","b2",s="se le está quemando"),obj("blin",270,760,1),obj("fuego",270,690,1,"b2"),ani("gata",420,s=.95,habla=["b2"]),ani("oso",110,s=1,emo="enojo")),
E("c1","parque",T("[Споко'йно!:t]","c2","c4",s="¡tranquilo!"),T("Э'то про'сто [игра':v]","c4",s="es solo un juego"),ani("gata",140,s=1.05,habla=["c2","c4"]),ani("oso",400,s=1.2,emo="enojo")),
E("d1","setup",TT("d2"),T("[Споко'йно!:t]","d2",s="¡tranquilo!"),reto([["И'зи!","","v"],["Споко'йно!","","t"]],1,"d1.b","d2",y=345,t=38),jug("gato",110,s=.95,habla=["d2"]),jug("oso",290,s=1.15,emo="enojo",emos=[["d3","feliz"]]),obj("mando",440,790,.9,r=.6)),
E("e1","noche",ani("oso",270,812,1.5,p="duerme"),txt("Zzz",230,t=110,g=800))],ir="#hablar")

gamer("ganamos","Ganamos, perdimos","вы́играли · проигра́ли","prefijos","A2",[
("a1","e","Del verbo jugar, salen el cielo y el infierno.",.25),("a2","f","Мы игра'ли.",.35),("a3","e","Jugábamos.",.6),
("b1","e","Con esta cabeza:",.2),("b2","f","Мы вы'играли!",.35),("b3","e","¡Ganamos!",.5),("b4","e","Y con esta otra:",.2),("b5","f","Мы проигра'ли.",.35),("b6","e","Perdimos.",.7),
("c1","e","En la jerga, perder es vaciar por el desagüe.",.2),("c2","m","Мы сли'ли ка'тку.",.35),("c3","e","Tiramos la partida.",.7),
("d1","e","Te toca. ¿Cómo terminó?",.2),("d2","m","Мы вы'играли!",2.8),("d3","e","Ganaron. La fuerza se va a la primera sílaba, de la emoción.",.6),
("e1","e","Jugar, ganar, perder. Un solo verbo, con distinto sombrero.",1.6)],[
E("a1","setup",T("Мы [игра'ли:g]","a2",s="jugábamos",t=88),jug("gata",100,s=.9,habla=["a2"]),jug("perro",250,s=.9),obj("monitor",420,740,1.1,seco=1)),
E("b1","pixel",T("Мы [вы':t]играли!","b2","b5",s="¡ganamos!",t=86),T("Мы [про:r]игра'ли","b5",s="perdimos",t=86),jug("gata",150,s=1.05,habla=["b2","b5"],emos=[["b2","feliz"],["b5","triste"]]),jug("perro",390,s=1.05,emos=[["b2","feliz"],["b5","triste"]]),obj("trofeo",270,560,1,"b3","b5",flota=1)),
E("c1","setup",T("Мы [сли'ли:r] ка'тку","c2",s="tiramos la partida"),jug("perro",160,s=1.1,habla=["c2"],emo="triste"),obj("monitor",400,740,1.2,seco=1),obj("gota",270,560,.7,"c1+1.5",flota=1)),
E("d1","pixel",TT("d2"),T("Мы [вы':t]играли!","d2",t=86),reto([["perdieron","","r"],["ganaron","","t"]],1,"d2.b","d3",y=345,de="d2",t=36),jug("perro",270,s=1.15,habla=["d2"],emos=[["d3","feliz"]]),obj("trofeo",430,740,1,"d3")),
E("e1","liso",carta(144,320,"t",[["вы'-",70,0],["ganar",32,52]],"e1+.8",h=200),carta(396,320,"r",[["про-",70,0],["perder",32,52]],"e1+1.4",h=200),jug("gato",270,s=1.15))])

gamer("vuelvo","Mi mamá me llama a comer","Я отошёл. Я верну́лся.","prefijos","B1",[
("a1","e","Plena final, y desde la cocina se oye una voz.",.25),("a2","f","Ма'ма зовёт есть!",.35),("a3","e","Mamá llama a comer. El jefe final verdadero.",.7),
("b1","e","Avisa a tu equipo antes de soltar el teclado.",.2),("b2","m","Я отойду' на мину'ту.",.35),("b3","e","Me alejo un minuto.",.5),("b4","e","Y en el chat, los demás escriben:",.2),("b5","f","Он отошёл.",.35),("b6","e","Se alejó un momento.",.7),
("c1","e","Cuando regresas, con la boca llena:",.2),("c2","m","Я верну'лся!",.35),("c3","e","¡Volví!",.5),("c4","e","Si eres mujer:",.2),("c5","f","Я верну'лась!",.7),
("d1","e","Te toca. Terminaste de comer. ¿Qué escribe la gata?",2.8),("d2","f","Я верну'лась!",.3),("d3","e","Ella volvió. Y trajo pescado.",.6),
("e1","e","Ninguna partida vale más que la comida. Palabra de gato.",1.6)],[
E("a1","setup",T("[Ма'ма:v] зовёт есть!","a2",s="¡mamá llama a comer!"),jug("gato",160,s=1.1,emos=[["a2","triste"]]),obj("monitor",400,740,1.2,seco=1),obj("borsch",270,500,.9,"a3",flota=1)),
E("b1","pixel",T("Я [отойду':v] на мину'ту","b2","b5",s="me alejo un minuto"),T("Он [отошёл:r]","b5",s="se alejó un momento",t=88),jug("perro",270,s=1.1,x2=620,m=["b3","b5"],habla=["b2"],seco=1),jug("gata",120,s=1,habla=["b5"]),txt("AFK",470,"b5",t=110,g=800)),
E("c1","setup",T("Я верну'л[ся:t]!","c2","c4",s="¡volví! (él)",t=84),T("Я верну'л[ась:v]!","c5",s="¡volví! (ella)",t=84),jug("perro",160,s=1.1,habla=["c2"],a="c4",emo="feliz"),jug("gata",160,s=1.1,habla=["c5"],de="c4",emo="feliz"),obj("monitor",400,740,1.2,seco=1)),
E("d1","setup",TT("d2"),T("Я верну'л[ась:v]!","d2",s="¡volví! (ella)",t=84),reto([["верну'лся","","t"],["верну'лась","","v"]],1,"d1.b","d2",y=345,t=36),jug("gata",160,s=1.1,habla=["d2"],emos=[["d2.b","feliz"]]),obj("pez",400,600,1,"d3",flota=1)),
E("e1","cocina",ani("gato",170,s=1.2,emo="feliz"),obj("borsch",400,740,1.4))])

gamer("ultima","La mentira más grande del mundo","После́дняя ка́тка!","genitivo","A2",[
("a1","e","Dos de la mañana. Alguien dice la mentira más grande del mundo.",.25),("a2","m","После'дняя ка'тка, и спать!",.35),("a3","e","La última partida, y a dormir.",.7),
("b1","e","Media hora después:",.2),("b2","m","Ещё одна'!",.35),("b3","e","Una más.",.5),("b4","e","Otra media hora:",.2),("b5","m","Ну, ещё ра'зик!",.35),("b6","e","Anda, otra vececita.",.7),
("c1","e","Esta palabra es oro. Sirve para pedir más de lo que sea.",.2),("c2","f","Ещё!",.3),("c3","e","¡Más!",.4),("c4","f","Ещё ры'бы!",.3),("c5","e","¡Más pescado!",.7),
("d1","e","Te toca. Quieres jugar otra. ¿Qué dices?",2.8),("d2","m","Ещё одна'!",.3),("d3","e","Una más. Son las cuatro.",.6),
("e1","e","Última vez que lo digo: a dormir.",1.8)],[
E("a1","setup",txt("02:00",230,a="a2",t=120,g=800),T("[После'дняя:v] ка'тка!","a2",s="¡la última partida, y a dormir!"),jug("perro",160,s=1.1,habla=["a2"]),obj("monitor",400,740,1.2,seco=1)),
E("b1","setup",txt("02:30",230,a="b2",t=120,g=800),T("[Ещё:v] одна'!","b2","b4",s="¡una más!",t=88),txt("03:00",230,"b4","b5",t=120,g=800),T("Ну, [ещё:v] ра'зик!","b5",s="anda, otra vececita"),jug("perro",160,s=1.1,habla=["b2","b5"]),obj("monitor",400,740,1.2,seco=1)),
E("c1","cocina",T("[Ещё!:v]","c2","c4",s="¡más!",t=110),T("[Ещё:v] ры'бы!","c4",s="¡más pescado!",t=88),ani("gato",170,s=1.2,habla=["c2","c4"]),obj("pez",400,700,1,"c4",flota=1),obj("pez",400,620,1,"c4+.4",flota=1),obj("pez",400,540,1,"c4+.8",flota=1)),
E("d1","setup",TT("d2"),T("[Ещё:v] одна'!","d2",s="¡una más!",t=88),reto([["Ещё одна'!","","v"],["ГГ, пока'!","","t"]],0,"d1.b","d2",y=345,t=36),jug("perro",160,s=1.1,habla=["d2"]),obj("monitor",400,740,1.2,seco=1)),
E("e1","noche",ani("perro",400,812,.95,p="duerme"),ani("gato",140,812,.95,p="duerme"),txt("04:00",230,t=110,g=800))],ir="#hablar")
cortos2.CORTOS2=_antes
