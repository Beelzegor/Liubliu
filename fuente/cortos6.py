"""Quinta tanda: juegos de pelea, MOBA, shooters y mundos de bloques."""
import cortos2
from cortos2 import corto, E, txt, ani, obj, carta, reto, tacha
from cortos3 import T, TT, piezas
from cortos4 import mueve
from cortos5 import jug, vida
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS6=[]
def de(g):
    def f(*a,ir=None): corto(*a,ir=ir); CORTOS6[-1]["g"]=g
    return f
pelea,moba,tiros,bloques=map(de,("pelea","moba","tiros","bloques"))
def hud(izq=1,der=1,i2=None,d2=None,m=None,n="99",**o): return dict(q="hud",v=izq,w=der,n=n,**({"v2":izq if i2 is None else i2,"w2":der if d2 is None else d2,"m":m} if m else {}),**o)
TR=lambda:obj("torre",450,660,1.3,seco=1)

# ---------------------------------------------------------------- pelea
pelea("golpes","Golpe, bloqueo, agarre","уда́р · блок · бросо́к","presente","A1",[
("a1","e","Un juego de pelea es piedra, papel o tijera. Pero duele.",.25),("a2","f","Уда'р!",.25),("a3","e","Golpe.",.4),("a4","f","Блок!",.25),("a5","e","Bloqueo.",.4),("a6","f","Бросо'к!",.25),("a7","e","Agarre. Lanzamiento.",.7),
("b1","e","El bloqueo para el golpe. El agarre rompe el bloqueo. Y el golpe frena el agarre.",.4),("b2","e","Y varios golpes seguidos:",.2),("b3","m","Ко'мбо!",.7),
("d1","e","Te toca. Tu rival bloquea, y bloquea, y bloquea. ¿Qué usas?",2.8),("d2","f","Бросо'к!",.3),("d3","e","Un agarre. Contra eso, el bloqueo no sirve.",.6),
("e1","e","Yo uso el empujón de vaso. No hay defensa.",1.6)],[
E("a1","arena",hud(1,1,1,.55,["a2","a7"]),T("[Уда'р!:r]","a2","a4",s="golpe",t=100),T("[Блок!:b]","a4","a6",s="bloqueo",t=100),T("[Бросо'к!:v]","a6",s="agarre, lanzamiento",t=92),ani("gato",150,s=1.1,emos=[["a2","enojo"]]),ani("oso",390,s=1.15),obj("guante",270,610,1.1,"a2","a4"),obj("escudo",300,620,1.1,"a4","a6")),
E("b1","liso",carta(270,260,"b",[["блок",44,14]],"b1",w=190,h=90,a="b3"),carta(130,450,"r",[["уда'р",44,14]],"b1+.4",w=190,h=90,a="b3"),carta(410,450,"v",[["бросо'к",42,14]],"b1+1.6",w=200,h=90,a="b3"),obj("guante",130,440,1.1,"b3"),obj("guante",270,440,1.1,"b3+.2"),obj("guante",410,440,1.1,"b3+.4"),ani("gata",270,s=1),T("[Ко'мбо!:v]","b3",t=100)),
E("d1","arena",TT("d2"),T("[Бросо'к!:v]","d2",s="agarre",t=92),reto([["Уда'р!","","r"],["Бросо'к!","","v"]],1,"d1.b","d2",y=345),ani("gato",150,s=1.1,emos=[["d2","feliz"]]),ani("oso",390,s=1.15),obj("escudo",300,640,1.1,a="d2")),
E("e1","cocina",ani("gato",170,s=1.2,mira=1),mueve("leche",330,640,430,790,["e1.b-.2","e1.b+.4"],1,seco=1))],ir="#palabras")

pelea("palanca","La receta del golpe especial","вниз, вперёд, уда́р","lugar","A1",[
("a1","e","Toda técnica especial es una receta.",.2),("a2","m","Вниз, вперёд, уда'р!",.35),("a3","e","Abajo, adelante, golpe.",.7),
("b1","f","Вверх.",.2),("b2","e","Arriba.",.4),("b3","f","Вниз.",.2),("b4","e","Abajo.",.4),("b5","f","Вперёд.",.2),("b6","e","Adelante.",.4),("b7","f","Наза'д.",.2),("b8","e","Atrás.",.7),
("c1","e","Ojo. Esto es hacia dónde te mueves. Si algo ya está ahí, la palabra cambia.",.25),("c2","f","Вперёд. Впереди'.",.4),("c3","e","Hacia adelante. Enfrente.",.7),
("d1","e","Te toca. ¿Hacia dónde va la palanca?",.2),("d2","m","Наза'д, наза'д, уда'р!",2.8),("d3","e","Atrás, atrás, golpe.",.6),
("e1","e","Adelante, adelante, siesta. Mi técnica secreta.",1.6)],[
E("a1","arena",T("вниз, вперёд, [уда'р!:r]","a2",s="abajo, adelante, golpe"),obj("faba",130,440,.9,"a2"),obj("fder",270,440,.9,"a2+.5"),obj("guante",410,440,1,"a2+1.1"),ani("perro",270,s=1.15,habla=["a2"])),
E("b1","liso",T("[вверх:v]","b1","b3",s="(hacia) arriba",t=96),T("[вниз:v]","b3","b5",s="(hacia) abajo",t=96),T("[вперёд:v]","b5","b7",s="(hacia) adelante",t=96),T("[наза'д:v]","b7",s="(hacia) atrás",t=96),obj("farr",270,460,1.5,"b1","b3"),obj("faba",270,460,1.5,"b3","b5"),obj("fder",270,460,1.5,"b5","b7"),obj("fizq",270,460,1.5,"b7"),ani("gata",270,s=1,habla=["b1","b3","b5","b7"])),
E("c1","bosque",T("[вперёд:v]  ·  [впереди':t]","c2",s="hacia adelante  ·  enfrente"),ani("gato",60,s=1,x2=230,m=["c1","c1.b"]),obj("casa",430,700,1.5,"c2+.8")),
E("d1","arena",TT("d2"),T("наза'д, наза'д, уда'р!","d2"),reto([["atrás","","v"],["abajo","","t"]],0,"d2.b","d3",y=345,de="d2",t=36),ani("perro",270,s=1.15,habla=["d2"])),
E("e1","arena",ani("gato",270,812,1.5,p="duerme"))])

pelea("basta","¡Ya deja de saltar!","Хва́тит пры́гать!","presente","A2",[
("a1","e","Tu rival salta. Y salta. Y vuelve a saltar.",.2),("a2","m","Хва'тит пры'гать!",.35),("a3","e","¡Ya deja de saltar!",.7),
("b1","e","La fórmula es: basta, y un verbo sin conjugar.",.25),("b2","f","Хва'тит спа'мить!",.35),("b3","e","¡Deja de repetir el mismo golpe!",.5),("b4","f","Хва'тит убега'ть!",.35),("b5","e","¡Deja de huir!",.7),
("c1","e","Y sola, también funciona.",.2),("c2","f","Хва'тит!",.35),("c3","e","¡Basta!",.7),
("d1","e","Te toca. Tu amigo no para de hablar en plena pelea. ¿Qué le dices?",2.8),("d2","f","Хва'тит говори'ть!",.3),("d3","e","Deja de hablar. Y pelea.",.6),
("e1","e","Yo nunca salto. Excepto a la mesa. Y al techo.",1.6)],[
E("a1","arena",hud(.7,.9,n="54"),T("[Хва'тит:r] пры'гать!","a2",s="¡deja de saltar!"),ani("perro",140,s=1.05,habla=["a2"],emos=[["a2","enojo"]]),*[ani("raton",400,y=y,s=.95,de=f"a1+{i*.35:.2f}",a=f"a1+{(i+1)*.35:.2f}",seco=1) for i,y in enumerate([700,806,700,806,700,806,700])],ani("raton",400,s=.95,de="a1+2.45",seco=1)),
E("b1","liso",T("[Хва'тит:r] спа'м[ить:t]!","b2","b4",s="¡deja de repetir lo mismo!"),T("[Хва'тит:r] убега'[ть:t]!","b4",s="¡deja de huir!"),piezas([["хва'тит","basta","x","b1+.8"],["+","","n"],["verbo","-ть","t","b1+1.6"]],400,"b1+.6",t=52),ani("gata",270,s=1.05,habla=["b2","b4"])),
E("c1","arena",T("[Хва'тит!:r]","c2",s="¡basta!",t=96),ani("gata",270,s=1.3,habla=["c2"],emos=[["c2","enojo"]])),
E("d1","arena",TT("d2"),T("[Хва'тит:r] говори'ть!","d2",s="¡deja de hablar!"),reto([["Хва'тит|говори'ть!","","v"],["Хва'тит|пры'гать!","","t"]],0,"d1.b","d2",y=345),ani("gato",150,s=1.05,habla=["d2"]),ani("perro",390,s=1.1,habla=["d1"])),
E("e1","cuarto",obj("lampara",420,740,1.3),ani("gato",200,s=1.25,emo="feliz"))])

pelea("revancha","¡Revancha!","до трёх побе́д","genitivo","B1",[
("a1","e","Perdiste por un pelo. Solo queda una palabra.",.2),("a2","m","Рева'нш!",.35),("a3","e","¡Revancha!",.7),
("b1","e","¿Y a cuántas victorias?",.2),("b2","f","До двух побе'д.",.35),("b3","e","A dos.",.45),("b4","f","До трёх побе'д.",.35),("b5","e","A tres.",.7),
("c1","e","¿Notaste que el número suena distinto? Después de: hasta, el número también cambia.",.25),("c2","f","Два. До двух. Три. До трёх.",.7),
("d1","e","Te toca. Quieres un duelo a tres victorias. ¿Cuál es?",2.8),("d2","f","До трёх побе'д!",.3),("d3","e","Hasta tres. Con el número cambiado.",.6),
("e1","e","A la mejor de tres siestas. Acepto el reto.",1.6)],[
E("a1","arena",hud(.04,.08,n="03",a="a2"),T("[Рева'нш!:v]","a2",s="¡revancha!",t=96),ani("perro",150,s=1.1,habla=["a2"],emo="triste",emos=[["a2","enojo"]]),ani("oso",390,s=1.15,emo="feliz")),
E("b1","arena",T("До [двух:v] побе'д","b2","b4",s="a dos victorias",t=72),T("До [трёх:v] побе'д","b4",s="a tres victorias",t=72),*[obj("trofeo",130+i*140,480,1,k) for i,k in enumerate(["b2","b2+.2","b4"])],ani("gata",150,s=1.05,habla=["b2","b4"]),ani("perro",390,s=1.05)),
E("c1","liso",carta(144,350,"b",[["два",56,-30],["до двух",44,50]],"c2",h=200),carta(396,350,"v",[["три",56,-30],["до трёх",44,50]],"c2+1.6",h=200),ani("gata",270,s=1.1,habla=["c2"])),
E("d1","arena",TT("d2"),T("До [трёх:v] побе'д!","d2",s="a tres victorias",t=72),reto([["до три","","t"],["до трёх","","v"]],1,"d1.b","d2",y=345),ani("perro",150,s=1.1,habla=["d2"]),ani("oso",390,s=1.15)),
E("e1","noche",ani("gato",150,812,.95,p="duerme"),ani("oso",400,812,1,p="duerme"))])

pelea("rounds","La voz que anuncia la pelea","Ра́унд пе́рвый! Бой!","numeros","A1",[
("a1","e","Se apagan las luces, y una voz enorme dice:",.2),("a2","m","Ра'унд пе'рвый! Бой!",.4),("a3","e","Primer asalto. ¡Pelea!",.7),
("b1","f","Второ'й.",.2),("b2","e","Segundo.",.45),("b3","f","Тре'тий.",.2),("b4","e","Tercero.",.45),("b5","f","Фина'льный.",.2),("b6","e","El final.",.7),
("c1","e","Y cuando todo termina:",.2),("c2","f","Побе'да!",.3),("c3","e","¡Victoria!",.45),("c4","f","Пораже'ние.",.3),("c5","e","Derrota.",.45),("c6","f","Ничья'!",.3),("c7","e","Empate.",.7),
("d1","e","Te toca. Los dos caen al mismo tiempo. ¿Qué dice la voz?",2.8),("d2","m","Ничья'!",.3),("d3","e","Empate. Nadie gana, los dos presumen.",.6),
("e1","e","Primer asalto: el gato. Segundo asalto: la cena.",1.6)],[
E("a1","arena",hud(1,1),T("Ра'унд [пе'рвый!:v] [Бой!:r]","a2",s="primer asalto, ¡pelea!"),ani("gato",140,s=1.1,emo="enojo"),ani("perro",400,s=1.1,emo="enojo")),
E("b1","liso",T("[второ'й:v]","b1","b3",s="segundo",t=92),T("[тре'тий:v]","b3","b5",s="tercero",t=92),T("[фина'льный:r]","b5",s="final",t=84),txt("2",500,"b1","b3",t=190,g=800),txt("3",500,"b3","b5",t=190,g=800),obj("trofeo",270,470,1.4,"b5"),ani("gata",270,s=.95,habla=["b1","b3","b5"])),
E("c1","arena",T("[Побе'да!:t]","c2","c4",s="¡victoria!",t=92),T("[Пораже'ние:r]","c4","c6",s="derrota"),T("[Ничья'!:v]","c6",s="empate",t=96),ani("gata",140,s=1.1,emos=[["c2","feliz"],["c4","triste"],["c6",""]]),ani("perro",400,s=1.1,emos=[["c2","triste"],["c4","feliz"],["c6",""]]),obj("trofeo",270,600,.9,"c2","c4")),
E("d1","arena",TT("d2"),hud(.02,.02,n="00",de="d2",y=470),T("[Ничья'!:v]","d2",s="¡empate!",t=96),reto([["Побе'да!","","t"],["Ничья'!","","v"]],1,"d1.b","d2",y=345),ani("gato",130,812,.95,p="duerme"),ani("perro",400,812,.95,p="duerme")),
E("e1","cocina",ani("gato",180,s=1.25,emo="feliz"),obj("pez",400,730,1.3))])

# ---------------------------------------------------------------- MOBA
moba("mid","Yo voy al medio","на мид · в лес","lugar","A2",[
("a1","e","La primera pelea de la partida es contra tu propio equipo.",.2),("a2","m","Я мид!",.35),("a3","e","¡Yo voy al medio!",.7),
("b1","e","Con la frase completa: voy para allá.",.2),("b2","m","Я иду' на мид.",.35),("b3","e","Y cuando ya llegaste:",.2),("b4","m","Я на ми'де.",.35),("b5","e","Estoy en el medio. Cambia el final.",.7),
("c1","e","La jungla, en ruso, es bosque a secas.",.2),("c2","f","Я иду' в лес.",.3),("c3","e","Voy a la jungla.",.45),("c4","f","Я в лесу'.",.3),("c5","e","Estoy en la jungla.",.7),
("d1","e","Te toca. Ya estás en la jungla, y te preguntan dónde andas.",2.8),("d2","f","Я в лесу'!",.3),("d3","e","Ya está ahí. Si fuera de camino, sería la otra.",.6),
("e1","e","Y yo, en la base. Cuidando la fuente.",1.6)],[
E("a1","carril",T("Я [мид!:v]","a2",s="¡yo voy al medio!",t=100),jug("gato",100,s=.9,habla=["a2"],emo="enojo"),jug("perro",270,s=.95,habla=["a2"],emo="enojo"),jug("gata",430,s=.9,habla=["a2"],emo="enojo")),
E("b1","carril",T("Я [иду':t] на мид","b2","b4",s="voy al medio"),T("Я на ми'д[е:v]","b4",s="estoy en el medio",t=84),TR(),jug("perro",-60,s=1,x2=250,m=["b1","b3.b"],habla=["b4"])),
E("c1","parque",T("Я [иду':t] в лес","c2","c4",s="voy a la jungla",t=80),T("Я в лес[у':v]","c4",s="estoy en la jungla",t=84),jug("gata",-60,s=1.05,x2=270,m=["c1","c3.b"],habla=["c4"])),
E("d1","parque",TT("d2"),T("Я в лес[у':v]!","d2",s="¡estoy en la jungla!",t=84),reto([["в лес","","t"],["в лесу'","","v"]],1,"d1.b","d2",y=345),jug("gata",270,s=1.15,habla=["d2"])),
E("e1","carril",ani("gato",270,812,1.4,p="duerme"))])

moba("perdido","¡Desapareció el del medio!","Мид пропа́л!","genitivo","A2",[
("a1","e","Tu rival ya no está en su línea. Eso nunca es buena noticia.",.2),("a2","m","Мид пропа'л!",.35),("a3","e","¡Desapareció el del medio!",.7),
("b1","e","Todos empiezan a mirar el mapa.",.2),("b2","f","Где он?",.3),("b3","e","¿Dónde está?",.45),("b4","m","Я его' не ви'жу!",.3),("b5","e","¡No lo veo!",.45),("b6","f","Никого' нет!",.3),("b7","e","¡No hay nadie!",.7),
("c1","e","Y de pronto, sale del arbusto.",.2),("c2","m","Он здесь!",.35),("c3","e","¡Está aquí!",.7),
("d1","e","Te toca. Miras tu línea, y está vacía. ¿Qué gritas?",2.8),("d2","f","Никого' нет!",.3),("d3","e","No hay nadie. Todavía.",.6),
("e1","e","Cuando el gato desaparece, revisa la cocina.",1.6)],[
E("a1","carril",T("Мид [пропа'л!:r]","a2",s="¡desapareció el del medio!",t=80),TR(),jug("perro",180,s=1.1,habla=["a2"],emos=[["a2","triste"]]),obj("duda",320,600,.9,"a1+1")),
E("b1","carril",T("[Где:v] он?","b2","b4",s="¿dónde está?",t=96),T("Я его' [не ви'жу!:r]","b4","b6",s="¡no lo veo!",t=76),T("[Никого':r] нет!","b6",s="¡no hay nadie!",t=80),jug("gata",140,s=1.05,habla=["b2","b6"]),jug("perro",390,s=1.05,habla=["b4"])),
E("c1","carril",T("Он [здесь!:r]","c2",s="¡está aquí!",t=96),jug("perro",150,s=1.05,habla=["c2"],emos=[["c1.b","triste"]]),obj("arbusto",400,750,1.5,seco=1),ani("oso",400,s=1.05,de="c1.b",emo="feliz")),
E("d1","carril",TT("d2"),T("[Никого':r] нет!","d2",s="¡no hay nadie!",t=80),reto([["Он здесь!","","t"],["Никого' нет!","","r"]],1,"d1.b","d2",y=345,t=34),TR(),jug("gata",180,s=1.1,habla=["d2"])),
E("e1","cocina",ani("gato",230,s=1.25,emo="feliz"),obj("espina",420,760,1.1))],ir="#tema/acusativo")

moba("retirada","Atacar o correr","Отхо́дим! Напада́ем!","presente","A2",[
("a1","e","Son cinco. Tú eres uno. Y te dan ganas de entrar.",.2),("a2","m","Не лезь!",.35),("a3","e","¡No te metas!",.7),
("b1","f","Отхо'дим!",.3),("b2","e","¡Nos retiramos!",.5),("b3","e","Y cuando la cosa pinta bien:",.2),("b4","m","Напада'ем!",.3),("b5","e","¡Atacamos!",.7),
("c1","e","Las dos terminan en eme. Esa eme quiere decir: nosotros.",.25),("c2","f","Отхо'дим. Напада'ем. Выи'грываем!",.35),("c3","e","Nos retiramos, atacamos, ¡ganamos!",.7),
("d1","e","Te toca. Ellos son cinco, ustedes son dos. ¿Qué propones?",2.8),("d2","f","Отхо'дим!",.3),("d3","e","Retirada. Con elegancia.",.6),
("e1","e","No huyo. Ataco en dirección contraria.",1.6)],[
E("a1","carril",T("[Не лезь!:r]","a2",s="¡no te metas!",t=96),jug("gato",110,s=1,emo="enojo"),*[obj("fantasma",290+i%3*88,640+i//3*90,.8,seco=1,flota=1) for i in range(5)]),
E("b1","carril",T("[Отхо'дим!:t]","b1","b3",s="¡nos retiramos!",t=84),T("[Напада'ем!:r]","b4",s="¡atacamos!",t=84),jug("gata",330,s=1,x2=-90,m=["b1","b2.b+.3"],a="b3",seco=1),jug("perro",450,s=1,x2=30,m=["b1","b2.b+.3"],a="b3",seco=1),jug("gata",-60,s=1,x2=380,m=["b3","b5.b"],de="b3",seco=1),jug("perro",-190,s=1,x2=250,m=["b3","b5.b"],de="b3",seco=1)),
E("c1","liso",carta(270,360,"t",[["отхо'дим",46,-62],["напада'ем",46,6],["выи'грываем!",46,74]],"c2",w=360,h=240),jug("gata",270,s=1.05,habla=["c2"])),
E("d1","carril",TT("d2"),T("[Отхо'дим!:t]","d2",s="¡nos retiramos!",t=84),reto([["Напада'ем!","","r"],["Отхо'дим!","","t"]],1,"d1.b","d2",y=345,t=38),jug("gato",150,s=1,habla=["d2"]),jug("gata",320,s=1),obj("fantasma",460,620,.9,flota=1)),
E("e1","carril",ani("gato",430,s=1.1,x2=-120,m=["e1","e1.b+1"]))])

moba("rol","¿Con quién juegas?","на та́нке · на ма́ге","lugar","B1",[
("a1","e","Pantalla de selección. Alguien te pregunta:",.2),("a2","f","На ком ты игра'ешь?",.35),("a3","e","¿Con qué personaje juegas?",.7),
("b1","e","Se contesta así. Y mira el final.",.2),("b2","m","Я игра'ю на та'нке.",.3),("b3","e","Juego de tanque.",.45),("b4","f","Я игра'ю на ма'ге.",.3),("b5","e","Juego de mago.",.45),("b6","e","O más corto:",.2),("b7","f","Я саппо'рт.",.3),("b8","e","Soy soporte.",.7),
("c1","e","Es la misma fórmula de los instrumentos.",.2),("c2","m","Я игра'ю на гита'ре.",.35),("c3","e","Toco la guitarra. Como si el personaje fuera tu instrumento.",.7),
("d1","e","Te toca. Juegas de mago. ¿Cuál es?",2.8),("d2","f","Я игра'ю на ма'ге.",.3),("d3","e","Con e al final.",.6),
("e1","e","Yo juego de gato. Daño alto, obediencia cero.",1.6)],[
E("a1","liso",T("На [ком:v] ты игра'ешь?","a2",s="¿con quién juegas?"),carta(100,390,"b",[["танк",40,74]],w=150,h=210,o="escudo",oy=-30,os=.8),carta(270,390,"r",[["маг",40,74]],"a1+.3",w=150,h=210,o="pocion",oy=-30,os=.8),carta(440,390,"t",[["хил",40,74]],"a1+.6",w=150,h=210,o="corazon",oy=-30,os=.9),jug("gata",270,s=1,habla=["a2"])),
E("b1","carril",T("Я игра'ю на та'нк[е:v]","b2","b4",s="juego de tanque"),T("Я игра'ю на ма'г[е:v]","b4","b6",s="juego de mago"),T("Я [саппо'рт:t]","b7",s="soy soporte",t=84),jug("oso",270,s=1.25,de="b1",a="b4",habla=["b2"]),obj("escudo",410,700,1.2,"b2","b4"),jug("gata",270,s=1.15,de="b4",habla=["b4","b7"]),obj("pocion",420,700,1.2,"b4")),
E("c1","parque",T("Я игра'ю на гита'р[е:v]","c2",s="toco la guitarra"),ani("perro",180,s=1.2,habla=["c2"],emo="feliz"),obj("guitarra",400,690,1.5)),
E("d1","liso",TT("d2"),T("Я игра'ю на ма'г[е:v]","d2",s="juego de mago"),reto([["на маг","","t"],["на ма'ге","","v"]],1,"d1.b","d2",y=345),jug("gata",180,s=1.15,habla=["d2"]),obj("pocion",400,720,1.3)),
E("e1","carril",jug("gato",270,s=1.4,emo="feliz"))])

moba("nomueras","¡No regales muertes!","Не фиди́! Не сдава́йся!","imperativo","B1",[
("a1","e","Mueres siete veces en diez minutos. Y te escriben:",.2),("a2","m","Не фиди'!",.35),("a3","e","No alimentes. O sea: no le regales puntos al rival.",.7),
("b1","e","Para prohibir: no, y la orden.",.2),("b2","f","Не умира'й!",.3),("b3","e","¡No te mueras!",.45),("b4","f","Не спи!",.3),("b5","e","¡No te duermas!",.45),("b6","f","Не сдава'йся!",.3),("b7","e","¡No te rindas!",.7),
("d1","e","Te toca. Tu equipo quiere rendirse. ¿Qué dices?",2.8),("d2","f","Не сдава'йся!",.3),("d3","e","No te rindas. Si son varios, añade te.",.25),("d4","f","Не сдава'йтесь!",.6),
("e1","e","Dormir no es rendirse. Que quede claro.",1.6)],[
E("a1","carril",txt("0 / 7 / 0",230,a="a2",t=92,g=800),T("Не [фиди'!:r]","a2",s="¡no alimentes al rival!",t=92),jug("gato",150,s=1.05,emo="triste"),jug("oso",400,s=1.15,habla=["a2"],emo="enojo")),
E("b1","carril",T("Не [умира'й!:r]","b2","b4",s="¡no te mueras!",t=80),T("Не [спи!:r]","b4","b6",s="¡no te duermas!",t=100),T("Не [сдава'йся!:r]","b6",s="¡no te rindas!"),jug("gata",140,s=1.05,habla=["b2","b4","b6"]),jug("perro",400,s=1.05,emo="triste",a="b4"),ani("perro",400,812,1,p="duerme",de="b4",a="b5"),jug("perro",400,s=1.05,de="b5",emo="feliz")),
E("d1","carril",TT("d2"),T("Не сдава'йся!","d2","d4",s="¡no te rindas!"),T("Не сдава'й[тесь!:v]","d4",s="¡no se rindan!"),reto([["Не спи!","","t"],["Не|сдава'йся!","","v"]],1,"d1.b","d2",y=345),jug("gata",110,s=1,habla=["d2","d4"]),jug("perro",270,s=.95,emo="triste",emos=[["d4","feliz"]]),jug("oso",430,s=1,emo="triste",emos=[["d4","feliz"]])),
E("e1","carril",ani("gato",270,812,1.45,p="duerme"))])

moba("torre","Rompe la torre","Лома́й ба́шню!","acusativo","A2",[
("a1","e","Todo el juego se resume en romper edificios ajenos.",.2),("a2","m","Лома'й ба'шню!",.35),("a3","e","¡Rompe la torre!",.7),
("b1","e","La torre, quieta, es así.",.2),("b2","f","Ба'шня.",.3),("b3","e","Pero cuando recibe el golpe, cambia el final.",.2),("b4","f","Лома'й ба'шню! Защища'й ба'зу!",.35),("b5","e","Rompe la torre. Defiende la base.",.7),
("c1","e","Los masculinos sin vida, ni se enteran.",.2),("c2","m","Лома'й трон!",.35),("c3","e","Rompe el trono. Igualito.",.7),
("d1","e","Te toca. Hay que defender la base.",2.8),("d2","f","Защища'й ба'зу!",.3),("d3","e","Femenina, y la estás cuidando: con u.",.6),
("e1","e","Yo rompo sofás. Es parecido.",1.6)],[
E("a1","carril",T("Лома'й [ба'шню!:v]","a2",s="¡rompe la torre!"),TR(),jug("perro",160,s=1.1,habla=["a2"],emo="enojo"),obj("fuego",450,560,.8,"a2")),
E("b1","carril",T("ба'шн[я:t]","b2","b4",s="la torre",t=92),T("Лома'й ба'шн[ю:v]!","b4","b4+1.3",s="¡rompe la torre!"),T("Защища'й ба'з[у:v]!","b4+1.3",s="¡defiende la base!"),TR(),jug("gata",160,s=1.1,habla=["b2","b4"])),
E("c1","carril",T("Лома'й [трон!:t]","c2",s="¡rompe el trono!",t=80),obj("trono",410,680,1.4,seco=1),jug("perro",160,s=1.1,habla=["c2"],emo="enojo")),
E("d1","carril",TT("d2"),T("Защища'й ба'з[у:v]!","d2",s="¡defiende la base!"),reto([["ба'за","","t"],["ба'зу","","v"]],1,"d1.b","d2",y=345),jug("gata",160,s=1.1,habla=["d2"]),obj("escudo",400,700,1.5)),
E("e1","cuarto2",ani("gato",270,s=1.45,emo="feliz"))])

# ---------------------------------------------------------------- shooters
tiros("cuantos","¿Cuántos vienen?","оди́н, дво́е, тро́е","numeros","B1",[
("a1","e","Oyes pasos. Tu equipo necesita un número, ya.",.2),("a2","f","Оди'н!",.25),("a3","e","Uno.",.4),("a4","f","Дво'е!",.25),("a5","e","Dos.",.4),("a6","f","Тро'е!",.25),("a7","e","Tres.",.7),
("b1","e","No son el dos y el tres de siempre. Estos cuentan gente.",.25),("b2","m","Дво'е на кры'ше!",.35),("b3","e","¡Dos en el techo!",.5),("b4","m","Оди'н оста'лся!",.35),("b5","e","¡Queda uno!",.7),
("d1","e","Te toca. ¿Cuántos son?",.2),("d2","m","Тро'е в до'ме!",2.8),("d3","e","Tres, en la casa.",.6),
("e1","e","En esta casa vive uno que manda. Adivina.",1.6)],[
E("a1","almacen",T("[Оди'н!:v]","a2","a4",s="uno",t=100),T("[Дво'е!:v]","a4","a6",s="dos (personas)",t=100),T("[Тро'е!:v]","a6",s="tres (personas)",t=100),jug("gato",110,s=1,seco=1),obj("fantasma",270,640,.95,"a2",flota=1),obj("fantasma",370,600,.95,"a4",flota=1),obj("fantasma",465,650,.95,"a6",flota=1)),
E("b1","azotea",T("[Дво'е:v] на кры'ше!","b2","b4",s="¡dos en el techo!"),T("[Оди'н:v] оста'лся!","b4",s="¡queda uno!",t=72),carta(270,400,"#cfe0e4",[["два  →  дво'е",44,-18],["три  →  тро'е",44,44]],"b1+1",w=380,h=170,a="b2"),obj("fantasma",370,470,.8,"b2",flota=1),obj("fantasma",450,470,.8,"b2",a="b4",flota=1),jug("perro",120,s=1.05,habla=["b2","b4"])),
E("d1","almacen",TT("d2"),T("[Тро'е:v] в до'ме!","d2",t=80),reto([["1","","b"],["2","","t"],["3","","v"]],2,"d2.b","d3",y=345,de="d2",t=58),jug("perro",270,s=1.15,habla=["d2"])),
E("e1","cuarto2",ani("gato",270,s=1.5,emo="feliz"))],ir="#numeros")

tiros("recargo","La palabra más larga del tiroteo","Перезаряжа́юсь!","reflexivos","B1",[
("a1","e","Clic. Clic. Nada. Y gritas la palabra más larga, en el peor momento.",.2),("a2","m","Перезаряжа'юсь!",.4),("a3","e","¡Recargando!",.7),
("b1","e","Por piezas no asusta. Otra vez. Cargar. Yo, a mí mismo.",.4),("b2","f","Перезаряжа'юсь!",.7),
("c1","e","Y si ya no queda ni una bala:",.2),("c2","m","У меня' нет патро'нов!",.35),("c3","e","¡No tengo balas! Lo que falta, cambia de final.",.4),("c4","f","У меня' нет грана'т!",.35),("c5","e","¡No tengo granadas!",.7),
("d1","e","Te toca. No te quedan balas. ¿Cuál es?",2.8),("d2","m","Нет патро'нов!",.3),("d3","e","Sin balas. Queda el valor.",.6),
("e1","e","Yo me recargo en el sofá. Ocho horas.",1.6)],[
E("a1","almacen",T("[Перезаряжа'юсь!:v]","a2",s="¡recargando!"),txt("0 / 30",230,a="a2",t=100,g=800),jug("perro",270,s=1.15,habla=["a2"],emos=[["a1","triste"]]),obj("cargador",420,700,1.2,"a2")),
E("b1","liso",piezas([["пере","otra vez","v","b1+1.2"],["заряжа'","cargar","n","b1+2.1"],["юсь","yo mismo","t","b1+2.9"]],280,"b1+1",t=54),obj("cargador",270,500,1.4,flota=1),jug("gata",270,s=.95,habla=["b2"])),
E("c1","almacen",T("У меня' нет патро'н[ов!:r]","c2","c4",s="¡no tengo balas!"),T("У меня' нет грана'т!","c4",s="¡no tengo granadas!"),obj("cargador",400,690,1.3,"c1","c4"),tacha(400,690,"c2+.6",150,a="c4"),jug("perro",170,s=1.1,habla=["c2"],emos=[["c2","triste"]])),
E("d1","almacen",TT("d2"),T("Нет патро'н[ов!:r]","d2",s="¡no hay balas!",t=72),reto([["патро'ны","","t"],["патро'нов","","r"]],1,"d1.b","d2",y=345,t=38),jug("perro",270,s=1.15,habla=["d2"],emo="triste")),
E("e1","cuarto2",ani("gato",270,812,1.45,p="duerme"),vida("e1",None,.1,1,["e1","e1.b+1"],y=300))])

tiros("dondeesta","Detrás, debajo, en el techo","на кры́ше, за две́рью","lugar","B1",[
("a1","e","Te dispararon. No grites: allá. Di dónde.",.2),("a2","m","Он на кры'ше!",.35),("a3","e","¡Está en el techo!",.6),
("b1","f","Он за две'рью!",.3),("b2","e","¡Detrás de la puerta!",.5),("b3","f","Он под мосто'м!",.3),("b4","e","¡Debajo del puente!",.5),("b5","f","Он у окна'!",.3),("b6","e","¡Junto a la ventana!",.7),
("c1","e","Cada palabrita exige su propio final. Apréndelas en pareja, no sueltas.",.7),
("d1","e","Te toca. ¿Dónde está?",.2),("d2","m","Он за две'рью!",2.8),("d3","e","Detrás de la puerta. No abras.",.6),
("e1","e","El gato está en el techo. Para variar.",1.6)],[
E("a1","azotea",T("Он [на:v] кры'ше!","a2",s="¡está en el techo!",t=80),obj("fantasma",400,470,1,"a2",flota=1),jug("perro",130,s=1.05,habla=["a2"])),
E("b1","almacen",T("Он [за:v] две'рью!","b1","b3",s="¡detrás de la puerta!",t=72),T("Он [под:v] мосто'м!","b3","b5",s="¡debajo del puente!",t=72),T("Он [у:v] окна'!","b5",s="¡junto a la ventana!",t=84),obj("fantasma",455,600,1,"b1",a="b3",flota=1),obj("puerta",400,674,1.3,a="b3",seco=1),obj("puente",380,640,1.2,"b3",a="b5"),obj("fantasma",380,700,.8,"b3+.4",a="b5",flota=1),obj("ventana",420,560,1.4,"b5"),obj("fantasma",310,640,.9,"b5+.4",flota=1),jug("gata",130,s=1.05,habla=["b1","b3","b5"])),
E("c1","liso",carta(144,300,"v",[["на кры'ше",38,-8],["en el techo",24,34]],"c1",h=130),carta(396,300,"t",[["за две'рью",38,-8],["tras la puerta",24,34]],"c1+.4",h=130),carta(144,460,"r",[["под мосто'м",36,-8],["bajo el puente",24,34]],"c1+.8",h=130),carta(396,460,"b",[["у окна'",38,-8],["junto a la ventana",24,34]],"c1+1.2",h=130),jug("gata",270,s=1)),
E("d1","almacen",TT("d2"),T("Он [за:v] две'рью!","d2",t=72),reto([["detrás","","v"],["debajo","","t"]],0,"d2.b","d3",y=345,de="d2"),obj("puerta",400,674,1.3,seco=1),obj("fantasma",465,600,.9,"d3",flota=1),jug("perro",150,s=1.05,habla=["d2"])),
E("e1","azotea",ani("gato",400,y=520,s=.9,emo="feliz"))])

tiros("menosuno","Uno menos","Ми́нус оди́н! Хоро́ш!","numeros","A2",[
("a1","e","Tumbas a un rival. Y el ruso lo anuncia con matemáticas.",.2),("a2","m","Ми'нус оди'н!",.35),("a3","e","¡Uno menos!",.6),
("b1","m","Ми'нус два!",.3),("b2","e","¡Dos menos!",.5),("b3","e","¿Y los que faltan?",.2),("b4","f","Оста'лось дво'е.",.35),("b5","e","Quedan dos.",.7),
("c1","e","Si tu amigo se luce, no le digas: muy bien, como la maestra. Dile:",.2),("c2","m","Хоро'ш!",.35),("c3","e","¡Qué bueno eres!",.7),
("d1","e","Te toca. Tu amigo tumbó a tres él solo. ¿Qué le dices?",2.8),("d2","m","Хоро'ш!",.3),("d3","e","Grande. La otra es: cuidado.",.6),
("e1","e","Menos un pescado. Quedan cuatro.",1.6)],[
E("a1","almacen",T("[Ми'нус:r] оди'н!","a2",s="¡uno menos!",t=80),jug("gato",130,s=1.05,habla=["a2"]),*[obj("fantasma",x,640,.9,flota=1) for x in (350,450)],obj("fantasma",250,640,.9,a="a2",flota=1)),
E("b1","almacen",T("[Ми'нус:r] два!","b1","b3",s="¡dos menos!",t=92),T("Оста'лось [дво'е:v]","b4",s="quedan dos"),jug("perro",130,s=1.05,habla=["b1"]),*[obj("fantasma",x,640,.9,flota=1,**k) for x,k in ((290,{}),(390,{}))],*[obj("fantasma",x,500,.9,a="b1",flota=1) for x in (290,390)]),
E("c1","almacen",T("[Хоро'ш!:v]","c2",s="¡qué bueno eres!",t=100),jug("perro",150,s=1.1,habla=["c2"],emo="feliz"),jug("gata",390,s=1.1,emos=[["c2.b","feliz"]]),obj("trofeo",390,540,.8,"c3")),
E("d1","almacen",TT("d2"),T("[Хоро'ш!:v]","d2",s="¡grande!",t=100),reto([["Осторо'жно!","","t"],["Хоро'ш!","","v"]],1,"d1.b","d2",y=345,t=38),jug("perro",150,s=1.1,habla=["d2"]),jug("oso",400,s=1.2,emos=[["d2.b","feliz"]])),
E("e1","cocina",ani("gato",170,s=1.2,emo="feliz"),*[obj("pez",400,540+i*64,.9,flota=1) for i in range(4)])])

tiros("dame","Dame un arma, porfa","Дай! Держи́! Лови́!","imperativo","A2",[
("a1","e","No tienes arma. Tu amigo tiene tres.",.2),("a2","f","Дай ору'жие!",.35),("a3","e","¡Dame un arma!",.7),
("b1","e","En jerga, suéltala:",.2),("b2","m","Дро'пни!",.35),("b3","e","Es la palabra inglesa, con final ruso de orden.",.5),("b4","e","Con modales:",.2),("b5","f","Дай, пожа'луйста, апте'чку.",.35),("b6","e","Dame, por favor, un botiquín.",.7),
("c1","e","Y el que entrega, dice:",.2),("c2","m","Держи'!",.3),("c3","e","¡Ten!",.45),("c4","m","Лови'!",.3),("c5","e","¡Atrapa!",.7),
("d1","e","Te toca. Te lanzan un botiquín por el aire. ¿Qué te gritan?",2.8),("d2","m","Лови'!",.3),("d3","e","Atrapa. La otra, es: dame.",.6),
("e1","e","Dame, dame, dame. Mi idioma materno.",1.6)],[
E("a1","almacen",T("[Дай:v] ору'жие!","a2",s="¡dame un arma!",t=76),jug("gata",140,s=1.05,habla=["a2"]),jug("oso",370,s=1.15),*[obj("espada",460,y,.6) for y in (560,640,720)]),
E("b1","almacen",T("[Дро'пни!:v]","b2","b5",s="¡suéltala!",t=92),T("[Дай:v], пожа'луйста, апте'чку","b5",s="dame, por favor, un botiquín"),jug("gata",140,s=1.05,habla=["b5"]),jug("perro",400,s=1.05,habla=["b2"]),obj("botiquin",270,560,1,"b5",flota=1)),
E("c1","almacen",T("[Держи'!:t]","c2","c4",s="¡ten!",t=96),T("[Лови'!:v]","c4",s="¡atrapa!",t=96),jug("oso",130,s=1.1,habla=["c2","c4"]),jug("gata",410,s=1.05,emos=[["c5","feliz"]]),mueve("botiquin",160,560,400,560,["c4","c4+.9"],.9,de="c2")),
E("d1","almacen",TT("d2"),T("[Лови'!:v]","d2",s="¡atrapa!",t=96),reto([["Дай!","","t"],["Лови'!","","v"]],1,"d1.b","d2",y=345),jug("perro",130,s=1.05,habla=["d2"]),jug("gato",410,s=1.05),mueve("botiquin",160,570,400,580,["d2","d2+.8"],.9)),
E("e1","cocina",ani("gato",200,s=1.3,habla=["e1"]),obj("pez",420,640,1.2,flota=1))])

# ---------------------------------------------------------------- Minecraft y Hytale
bloques("enruso","Pon tu juego en ruso","Настро́йки → Язы́к","presente","A1",[
("a1","e","La mejor clase de ruso ya la tienes instalada. Máincraft y Jáitel se pueden poner en ruso.",.4),
("b1","f","Настро'йки.",.25),("b2","e","Ajustes.",.4),("b3","f","Язы'к.",.25),("b4","e","Idioma. También significa: lengua.",.4),("b5","f","Ру'сский.",.25),("b6","e","Ruso. Y listo.",.7),
("c1","e","Desde ahí, el menú te enseña gratis.",.2),("c2","f","Нача'ть игру'.",.25),("c3","e","Empezar la partida.",.4),("c4","f","Продо'лжить.",.25),("c5","e","Continuar.",.4),("c6","f","Вы'йти.",.25),("c7","e","Salir.",.7),
("d1","e","Te toca. Quieres seguir donde te quedaste. ¿Qué tocas?",2.8),("d2","f","Продо'лжить.",.3),("d3","e","Continuar. La otra te saca del juego.",.6),
("e1","e","Acuérdate de dónde estaba el botón de idioma. Por si acaso.",1.7)],[
E("a1","bloques",txt("¡en ruso!",230,"a1+3.5",t=96,g=800),jug("gato",270,s=1.2,emos=[["a1+3.5","feliz"]])),
E("b1","bloques",carta(270,250,"#cfd8dc",[["Настро'йки",46,-2],["ajustes",26,36]],"b1",w=400,h=120),carta(270,390,"v",[["Язы'к",46,-2],["idioma",26,36]],"b3",w=400,h=120),carta(270,530,"t",[["Ру'сский ✓",46,-2],["ruso",26,36]],"b5",w=400,h=120),jug("gata",270,s=.95,habla=["b1","b3","b5"])),
E("c1","bloques",carta(270,250,"t",[["Нача'ть игру'",46,-2],["empezar partida",26,36]],"c2",w=400,h=120),carta(270,390,"v",[["Продо'лжить",46,-2],["continuar",26,36]],"c4",w=400,h=120),carta(270,530,"r",[["Вы'йти",46,-2],["salir",26,36]],"c6",w=400,h=120),jug("gata",270,s=.95,habla=["c2","c4","c6"])),
E("d1","bloques",TT("d2"),T("[Продо'лжить:v]","d2",s="continuar"),reto([["Вы'йти","","r"],["Продо'лжить","","v"]],1,"d1.b","d2",y=345,t=38),jug("gato",270,s=1.2,emos=[["d2","feliz"]])),
E("e1","mina",jug("gato",270,s=1.2,emo="triste"),obj("duda",270,480,1.2))],ir="#palabras")

bloques("materiales","De madera a diamante","кирка́ из желе́за","genitivo","A2",[
("a1","e","Todo minero empieza pegándole a un árbol.",.2),("a2","f","Де'рево.",.25),("a3","e","Madera. Y también: árbol.",.45),("a4","f","Ка'мень.",.25),("a5","e","Piedra.",.4),("a6","f","Желе'зо.",.25),("a7","e","Hierro.",.4),("a8","f","Алма'з!",.25),("a9","e","¡Diamante!",.7),
("b1","e","¿Y de qué es tu pico? Usa esta palabrita, y cambia el final.",.25),("b2","f","Кирка' из де'рева.",.3),("b3","e","Pico de madera.",.5),("b4","f","Кирка' из желе'за.",.3),("b5","e","Pico de hierro.",.7),
("d1","e","Te toca. Pico de diamante. ¿Cuál es?",2.8),("d2","f","Кирка' из алма'за.",.3),("d3","e","De diamante. Ahora sí, a minar.",.6),
("e1","e","Uñas de gato. Durabilidad: infinita.",1.6)],[
E("a1","bloques",T("[де'рево:v]","a2","a4",s="madera · árbol",t=92),T("[ка'мень:v]","a4","a6",s="piedra",t=92),T("[желе'зо:v]","a6","a8",s="hierro",t=92),T("[алма'з!:t]","a8",s="diamante",t=96),obj("bmadera",90,480,.9,"a2"),obj("bpiedra",210,480,.9,"a4"),obj("bhierro",330,480,.9,"a6"),obj("bdiamante",450,480,.9,"a8"),jug("gato",270,s=1.05,emos=[["a8","feliz"]])),
E("b1","mina",T("кирка' [из:t] де'рев[а:v]","b2","b4",s="pico de madera"),T("кирка' [из:t] желе'з[а:v]","b4",s="pico de hierro"),obj("picom",400,600,1.4,"b2",a="b4"),obj("picoh",400,600,1.4,"b4"),jug("perro",160,s=1.1,habla=["b2","b4"])),
E("d1","mina",TT("d2"),T("кирка' [из:t] алма'з[а:v]","d2",s="pico de diamante"),reto([["из алма'з","","t"],["из алма'за","","v"]],1,"d1.b","d2",y=345,t=38),obj("picod",400,610,1.4,"d2"),jug("perro",160,s=1.1,habla=["d2"],emos=[["d3","feliz"]])),
E("e1","bloques",ani("gato",270,s=1.4,emo="feliz",saluda=1))])

bloques("noexcaves","La primera regla del minero","Не копа́й под собо́й!","instrumental","B1",[
("a1","e","Primera regla de todo minero.",.2),("a2","f","Не копа'й под собо'й!",.35),("a3","e","¡No caves debajo de ti!",.7),
("b1","e","¿Por qué? Porque:",.2),("b2","m","Внизу' ла'ва!",.35),("b3","e","¡Abajo hay lava!",.7),
("c1","e","Si quieres decir nunca, el ruso pone dos negaciones. Igual que tú cuando dices: no voy nunca.",.25),("c2","f","Никогда' не копа'й под собо'й!",.35),("c3","e","Nunca caves debajo de ti.",.7),
("d1","e","Te toca. ¿Qué hay abajo?",.2),("d2","m","Внизу' алма'зы!",2.8),("d3","e","¡Diamantes! Y lo cavaste con cuidado, ¿verdad?",.6),
("e1","e","No lo cavaste con cuidado.",1.7)],[
E("a1","mina",T("Не копа'й [под собо'й!:r]","a2",s="¡no caves debajo de ti!"),jug("gata",270,s=1.15,habla=["a2"]),obj("picoh",420,680,1)),
E("b1","lava",T("[Внизу':v] ла'ва!","b2",s="¡abajo hay lava!",t=76),jug("perro",270,y=640,s=1,habla=["b2"],emos=[["b2","triste"]])),
E("c1","mina",T("[Никогда' не:r] копа'й под собо'й!","c2",s="nunca caves debajo de ti"),piezas([["никогда'","nunca","x","c1+1"],["не","no","x","c1+1.5"]],420,"c1+1",t=54),jug("gata",270,s=1.1,habla=["c2"])),
E("d1","mina",TT("d2"),T("[Внизу':v] алма'зы!","d2",t=72),reto([["lava","","r"],["diamantes","","t"]],1,"d2.b","d3",y=345,de="d2",t=38),jug("perro",150,s=1.05,habla=["d2"],emos=[["d3","feliz"]]),obj("bdiamante",330,760,.9,"d3"),obj("bdiamante",425,760,.9,"d3+.15")),
E("e1","lava",ani("gato",270,y=640,s=1,emo="triste"),vida("e1",None,1,.1,["e1","e1.b+.8"],y=300))],ir="#tema/imperativo")

bloques("noche","¿Quién no está durmiendo?","Кто не спит?","presente","A2",[
("a1","e","Se pone el sol en el servidor. Y alguien escribe en el chat:",.2),("a2","m","Кто не спит?",.35),("a3","e","¿Quién no está durmiendo?",.7),
("b1","f","Ско'ро ночь.",.3),("b2","e","Pronto es de noche.",.5),("b3","f","Иди' спать!",.3),("b4","e","¡Vete a dormir!",.7),
("c1","e","Dormir es un verbo con sorpresa. En yo, aparece una letra de la nada.",.25),("c2","f","Я сплю. Ты спишь. Он спит.",.35),("c3","e","Yo duermo, tú duermes, él duerme.",.7),
("d1","e","Te toca. Ya estás en la cama. ¿Qué escribes?",2.8),("d2","f","Я сплю!",.3),("d3","e","Estoy durmiendo. Escrito por alguien que no duerme.",.6),
("e1","e","Yo siempre duermo. Los demás son el problema.",1.6)],[
E("a1","bloquesnoche",T("Кто [не спит?:v]","a2",s="¿quién no está durmiendo?",t=80),jug("perro",150,s=1.05,habla=["a2"]),obj("cama",390,780,.95,seco=1)),
E("b1","bloquesnoche",T("[Ско'ро:v] ночь","b1","b3",s="pronto es de noche",t=80),T("Иди' [спать!:v]","b3",s="¡vete a dormir!",t=80),jug("gata",150,s=1.05,habla=["b1","b3"]),jug("oso",390,s=1.15,emos=[["b3","triste"]])),
E("c1","liso",carta(270,350,"b",[["я сп[л:r]ю",50,-62],["ты спишь",50,6],["он спит",50,74]],"c2",w=330,h=240),jug("gata",270,s=1.05,habla=["c2"])),
E("d1","bloquesnoche",TT("d2"),T("Я [сплю!:v]","d2",s="estoy durmiendo",t=96),reto([["Он спит","","t"],["Я сплю","","v"]],1,"d1.b","d2",y=345),ani("perro",270,812,1.3,p="duerme")),
E("e1","bloquesnoche",ani("gato",270,812,1.5,p="duerme"))])

bloques("exploto","¿Quién voló mi casa?","Э́то не я!","tiempo","A2",[
("a1","e","Tres semanas construyendo. Un siseo detrás de ti. Y entonces:",.2),("a2","m","Мой дом взорва'лся!",.35),("a3","e","¡Explotó mi casa!",.7),
("b1","m","Кто э'то сде'лал?",.35),("b2","e","¿Quién hizo esto?",.5),("b3","f","Э'то не я!",.35),("b4","e","¡No fui yo!",.7),
("c1","e","El verbo termina igual que volver y romperse. A la casa le pasó, ella sola.",.25),("c2","f","Дом взорва'лся. Окно' слома'лось. Ла'мпа слома'лась.",.35),("c3","e","La casa explotó. La ventana se rompió. La lámpara se rompió.",.7),
("d1","e","Te toca. Sí fuiste tú, pero nadie te vio. ¿Qué dices?",2.8),("d2","f","Э'то не я!",.3),("d3","e","No fui yo. Aprendes rápido.",.6),
("e1","e","La lámpara de la sala, tampoco fui yo.",1.6)],[
E("a1","bloques",obj("casabloque",330,650,1.5,a="a2",seco=1),obj("boom",330,640,1.9,"a2","a3"),obj("crater",330,770,1.5,"a3",seco=1),T("Мой дом [взорва'лся!:r]","a2",s="¡explotó mi casa!"),jug("perro",110,s=1,habla=["a2"],emos=[["a2","triste"]])),
E("b1","bloques",T("[Кто:v] э'то сде'лал?","b1","b3",s="¿quién hizo esto?"),T("Э'то [не я!:r]","b3",s="¡no fui yo!",t=84),obj("crater",270,780,1.2,seco=1),jug("perro",110,s=1,habla=["b1"],emo="enojo"),jug("gata",430,s=1,habla=["b3"])),
E("c1","liso",carta(270,360,"v",[["дом взорва'л[ся:r]",42,-62],["окно' слома'л[ось:r]",42,6],["ла'мпа слома'л[ась:r]",42,74]],"c2",w=420,h=240),jug("gata",270,s=1.05,habla=["c2"])),
E("d1","bloques",TT("d2"),T("Э'то [не я!:r]","d2",s="¡no fui yo!",t=84),reto([["Э'то я!","","t"],["Э'то не я!","","r"]],1,"d1.b","d2",y=345),obj("crater",400,780,1.1,seco=1),jug("gato",160,s=1.1,habla=["d2"],mira=-1)),
E("e1","cuarto",ani("gato",200,s=1.3,mira=-1),obj("lampara",420,790,1.2,r=1.6))],ir="#tema/reflexivos")

bloques("granja","La granja cuadrada","коро́ва, овца́, свинья́","genitivo","A1",[
("a1","e","Antes de buscar diamantes, hay que comer. La granja:",.25),("a2","f","Коро'ва.",.25),("a3","e","Vaca.",.4),("a4","f","Овца'.",.25),("a5","e","Oveja.",.4),("a6","f","Свинья'.",.25),("a7","e","Cerdo.",.4),("a8","f","Ку'рица.",.25),("a9","e","Gallina.",.7),
("b1","e","Todas acaban en a. Todas, femeninas. Hasta el cerdo.",.25),("b2","f","Моя' овца'. Моя' свинья'.",.35),("b3","e","Mi oveja. Mi cerdo.",.7),
("c1","e","Y se te escapa una. Siempre se escapa una.",.2),("c2","m","Где моя' овца'?",.35),("c3","e","¿Dónde está mi oveja?",.7),
("d1","e","Te toca. ¿Cómo dices: mi vaca?",2.8),("d2","f","Моя' коро'ва.",.3),("d3","e","Acaba en a. Femenina.",.6),
("e1","e","¿Y el gato? El gato no es ganado. Es el dueño.",1.6)],[
E("a1","bloques",T("[коро'ва:v]","a2","a4",s="vaca",t=92),T("[овца':v]","a4","a6",s="oveja",t=92),T("[свинья':v]","a6","a8",s="cerdo",t=92),T("[ку'рица:v]","a8",s="gallina",t=92),obj("vaca",270,710,1.9,"a2",a="a4"),obj("oveja",270,710,1.9,"a4",a="a6"),obj("cerdo",270,710,1.9,"a6",a="a8"),obj("gallina",270,710,1.8,"a8")),
E("b1","bloques",T("[моя':v] овц[а':v]","b2","b2+1.2",s="mi oveja",t=84),T("[моя':v] свинь[я':v]","b2+1.2",s="mi cerdo",t=80),obj("oveja",130,740,1.2),obj("cerdo",410,740,1.2),jug("gata",270,s=1,habla=["b2"])),
E("c1","bloques",T("Где моя' [овца'?:v]","c2",s="¿dónde está mi oveja?"),jug("perro",200,s=1.1,habla=["c2"],emos=[["c2","triste"]]),mueve("oveja",380,740,680,740,["c1","c1.b"],1.1,seco=1)),
E("d1","bloques",TT("d2"),T("[моя':v] коро'в[а:v]","d2",s="mi vaca",t=80),reto([["мой","","b"],["моя'","","v"],["моё","","t"]],1,"d1.b","d2",y=345),obj("vaca",380,720,1.5),jug("gata",130,s=1,habla=["d2"])),
E("e1","bloques",ani("gato",270,s=1.5,emo="feliz"),obj("corona",270,490,1.1))],ir="#tema/concordancia")

bloques("explorar","¿A dónde vamos hoy?","в го́ры, в пеще́ру","acusativo","A2",[
("a1","e","Mundo nuevo de Jáitel. Cuatro zonas. Y una sola pregunta.",.2),("a2","f","Куда' идём?",.35),("a3","e","¿A dónde vamos?",.7),
("b1","m","В го'ры!",.25),("b2","e","A las montañas.",.4),("b3","m","В лес!",.25),("b4","e","Al bosque.",.4),("b5","m","В пусты'ню!",.25),("b6","e","Al desierto.",.4),("b7","m","В пеще'ру!",.25),("b8","e","A la cueva.",.7),
("c1","e","Desierto y cueva son femeninas. Si vas hacia ellas, la a se vuelve u.",.25),("c2","f","Пеще'ра. В пеще'ру.",.7),
("d1","e","Te toca. Vamos a la cueva. ¿Cuál es?",2.8),("d2","f","Мы идём в пеще'ру!",.3),("d3","e","Vamos hacia allá: con u. Lleva antorchas.",.6),
("e1","e","Vayan ustedes. Yo cuido el campamento.",1.6)],[
E("a1","bloques",T("[Куда':v] идём?","a2",s="¿a dónde vamos?",t=80),jug("gata",110,s=.95,habla=["a2"]),jug("perro",270,s=.95),jug("gato",430,s=.95)),
E("b1","bloques",T("[В го'ры!:v]","b1","b3",s="a las montañas",t=92),T("[В лес!:v]","b3","b5",s="al bosque",t=92),T("[В пусты'ню!:v]","b5","b7",s="al desierto",t=80),T("[В пеще'ру!:v]","b7",s="a la cueva",t=80),obj("montana",390,640,1.6,"b1","b3"),obj("arbolb",400,650,1.6,"b3","b5"),obj("cactus",400,680,1.6,"b5","b7"),obj("bocacueva",390,670,1.6,"b7"),jug("perro",140,s=1.05,habla=["b1","b3","b5","b7"])),
E("c1","liso",T("пеще'р[а:t]  →  в пеще'р[у:v]","c2",s="cueva → a la cueva"),obj("bocacueva",270,480,1.5),jug("gata",270,s=.95,habla=["c2"])),
E("d1","bloques",TT("d2"),T("Мы идём в пеще'р[у:v]!","d2",s="¡vamos a la cueva!"),reto([["в пеще'ре","","t"],["в пеще'ру","","v"]],1,"d1.b","d2",y=345,t=38),obj("bocacueva",400,680,1.5),jug("gata",140,s=1,habla=["d2"])),
E("e1","bloquesnoche",obj("fuego",400,760,1.1),ani("gato",190,812,1.2,p="duerme"))])

bloques("cualmejor","La pelea eterna","Что лу́чше?","comparar","B1",[
("a1","e","La pelea eterna: Jáitel, o Máincraft.",.2),("a2","m","Что лу'чше?",.35),("a3","e","¿Cuál es mejor?",.7),
("b1","e","Dice uno:",.15),("b2","f","Э'та игра' краси'вее!",.3),("b3","e","¡Este juego es más bonito!",.4),("b4","e","Dice otro:",.15),("b5","m","А э'та бо'льше!",.3),("b6","e","¡Y este es más grande!",.7),
("c1","e","Más bonito, más interesante: casi siempre, le pegas este final.",.25),("c2","f","Краси'вый, краси'вее. Интере'сный, интере'снее.",.35),("c3","e","Y mejor, va por su cuenta. Como en español.",.7),
("d1","e","Te toca. ¿Cómo dices: más interesante?",2.8),("d2","f","Интере'снее!",.3),("d3","e","Más interesante.",.6),
("d4","f","Мне нра'вятся о'бе.",.3),("d5","e","Me gustan los dos. Frase que evita guerras.",.7),
("e1","e","El mejor juego del mundo es una caja.",1.6)],[
E("a1","bloques",T("Что [лу'чше?:v]","a2",s="¿cuál es mejor?",t=84),jug("gata",140,s=1.05,emo="enojo"),jug("perro",400,s=1.05,habla=["a2"],emo="enojo"),txt("VS",560,t=90,g=800)),
E("b1","bloques",T("Э'та игра' [краси'вее!:v]","b2","b4",s="¡este juego es más bonito!"),T("А э'та [бо'льше!:t]","b5",s="¡y este es más grande!",t=72),jug("gata",140,s=1.05,habla=["b2"]),jug("perro",400,s=1.05,habla=["b5"])),
E("c1","liso",carta(270,330,"v",[["краси'в[ый:g] → краси'в[ее:r]",36,-28],["интере'сн[ый:g] → интере'сн[ее:r]",32,44]],"c2",w=480,h=180),txt("лу'чше = mejor",530,"c3",t=46),jug("gata",270,s=1,habla=["c2"])),
E("d1","bloques",TT("d2"),T("[интере'снее:v]","d2","d4",s="más interesante"),T("Мне нра'вятся [о'бе:t]","d4",s="me gustan los dos"),reto([["краси'вее","","t"],["интере'снее","","v"]],1,"d1.b","d2",y=345,t=34),jug("gata",140,s=1.05,habla=["d2","d4"]),jug("perro",400,s=1.05,emos=[["d4","feliz"]])),
E("e1","cuarto",ani("gato",270,s=1.55,p="caja"))])

bloques("porfin","Ocho años esperando","Наконе́ц-то!","tiempo","A2",[
("a1","e","Jáitel tardó unos ocho años en llegar, desde el anuncio. Y llegó así:",.2),("a2","f","Ра'нний до'ступ.",.35),("a3","e","Acceso anticipado. Temprano, con ocho años de retraso.",.7),
("b1","e","¿Qué dijeron los fans?",.2),("b2","m","Наконе'ц-то!",.35),("b3","e","¡Por fin!",.5),("b4","f","Мы так до'лго жда'ли!",.35),("b5","e","¡Esperamos tanto tiempo!",.7),
("c1","e","Funciona para todo lo que tarda. El autobús, la pizza, el fin de semana.",.25),("c2","f","Наконе'ц-то пя'тница!",.35),("c3","e","¡Por fin es viernes!",.7),
("d1","e","Te toca. Llega la pizza, después de una hora. ¿Qué gritas?",2.8),("d2","m","Наконе'ц-то!",.3),("d3","e","Por fin. La otra es: hasta luego.",.6),
("e1","e","Ocho años. Son cincuenta, en años de gato. Más o menos.",1.7)],[
E("a1","bloques",T("[Ра'нний:v] до'ступ","a2",s="acceso anticipado"),txt("8 años",230,"a1+1",a="a2",t=110,g=800),ani("gato",270,812,1.3,p="duerme",a="a2"),jug("gato",270,s=1.2,de="a2")),
E("b1","bloques",T("[Наконе'ц-то!:v]","b2","b4",s="¡por fin!"),T("Мы так [до'лго:t] жда'ли!","b4",s="¡esperamos tanto tiempo!"),jug("perro",130,s=1,habla=["b2"],emos=[["b2","feliz"]]),jug("gata",290,s=1,habla=["b4"],emos=[["b2","feliz"]]),jug("oso",440,s=1,emos=[["b2","feliz"]])),
E("c1","calle",T("[Наконе'ц-то:v] пя'тница!","c2",s="¡por fin es viernes!"),mueve("bus",-170,772,330,772,["c1","c2"],1.1,seco=1),ani("gata",90,s=.95,habla=["c2"],emos=[["c2.b","feliz"]])),
E("d1","cuarto2",TT("d2"),T("[Наконе'ц-то!:v]","d2",s="¡por fin!"),reto([["Пока'!","","t"],["Наконе'ц-то!","","v"]],1,"d1.b","d2",y=345,t=36),ani("perro",160,s=1.1,habla=["d2"],emos=[["d2.b","feliz"]]),obj("pizza",400,700,1.4,"d1.b")),
E("e1","noche",ani("gato",270,812,1.45,p="duerme"))])
cortos2.CORTOS2=_antes
