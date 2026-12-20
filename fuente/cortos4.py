"""Tercera tanda: calle, curiosidades y gramática."""
import cortos2
from cortos2 import corto, E, txt, ani, obj, carta, reto, tacha
from cortos3 import T, TT, piezas
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS4=[]
def nuevo(g,*a,**k):
    corto(*a,**k)
    if g: CORTOS4[-1]["g"]=g
def calle(*a,ir="#hablar"): nuevo("calle",*a,ir=ir)
def curioso(*a,ir=None): nuevo("curioso",*a,ir=ir)
def gram(*a,ir=None): nuevo("",*a,ir=ir)
def mueve(k,x,y,x2,y2,m,s=1,**o): return dict(q="obj",k=k,x=x,y=y,x2=x2,y2=y2,m=m,s=s,**o)

# ---------------------------------------------------------------- de la calle
calle("kruto","Reacciona como un ruso","Кру́то! Класс! Жесть!","concordancia","A2",[
("a1","e","Te enseñan algo increíble. ¿Qué dices?",.2),("a2","f","Кру'то!",.35),("a3","e","¡Qué chévere!",.6),
("b1","e","También puedes decir:",.2),("b2","f","Класс!",.3),("b3","e","¡Genial!",.4),("b4","m","Су'пер!",.3),("b5","e","Esta ya te la sabías.",.7),
("c1","e","Y si es increíble, pero para mal:",.2),("c2","m","Жесть!",.35),("c3","e","¡Qué fuerte! Literalmente: hojalata.",.7),
("d1","e","Te toca. Tu amiga se ganó un viaje. ¿Qué le dices?",2.8),("d2","f","Кру'то!",.3),("d3","e","Chévere. La otra es para cuando pierda el avión.",.6),
("e1","e","Una palabra, y ya tienes opinión.",1.5)],[
E("a1","parque",T("[Кру'то!:v]","a2",s="¡qué chévere!",t=100),ani("gata",150,s=1.05,habla=["a2"],emos=[["a2.b","feliz"]]),ani("perro",390,s=1,saluda=1),obj("corona",390,540,.8,"a1+.6",flota=1)),
E("b1","liso",T("[Класс!:t]","b2","b4",s="¡genial!",t=96),T("[Су'пер!:v]","b4",s="¡súper!",t=96),ani("gata",150,s=1,habla=["b2"],emos=[["b2","feliz"]]),ani("perro",390,s=1.05,habla=["b4"],emos=[["b4","feliz"]])),
E("c1","lluvia",T("[Жесть!:r]","c2",s="¡qué fuerte! (hojalata)",t=96),ani("oso",270,s=1.25,habla=["c2"],emos=[["c2","triste"]])),
E("d1","calle",TT("d2"),T("[Кру'то!:v]","d2",s="¡qué chévere!",t=92),reto([["Кру'то!","","v"],["Жесть!","","r"]],0,"d1.b","d2",y=345),ani("gato",130,s=1,habla=["d2"]),ani("gata",300,s=1,emo="feliz"),obj("maleta",450,756,1)),
E("e1","parque",ani("gato",270,s=1.4,emo="feliz"),txt("Класс!",230,t=100,g=800))])

calle("silencio","La letra que pide silencio","что · коне́чно","presente","A1",[
("a1","e","Esta letra suena como en chocolate.",.2),("a2","f","Чай.",.3),("a3","e","Té.",.6),
("b1","e","Pero en la palabra más usada de todas, suena como cuando pides silencio.",.25),("b2","f","Что?",.35),("b3","e","¿Qué? Se escribe con una letra, y se dice con otra.",.7),
("c1","e","Aquí también.",.2),("c2","f","Коне'чно.",.3),("c3","e","Claro, por supuesto.",.45),("c4","f","Ску'чно.",.3),("c5","e","Aburrido.",.7),
("d1","e","Te toca. ¿En cuál de estas suena a silencio?",2.8),("d2","f","Что.",.3),("d3","e","En qué. El té sí suena a chocolate.",.6),
("e1","e","Qué, claro, aburrido. Las tres, como en una biblioteca.",1.6)],[
E("a1","cocina",txt("[ч:v]",240,"a1+.2","a2",t=170,g=800),T("[ч:v]ай","a2",s="té",t=100),obj("te",400,720,1.4,"a2"),ani("gato",170,s=1.1,habla=["a2"])),
E("b1","liso",T("[ч:r]то?","b2",s="¿qué?",t=100),txt("[ч:r]  →  [ш:t]",400,"b3+.8",t=100,g=800),ani("gato",270,s=1.15,habla=["b2"])),
E("c1","bosque",T("коне'[ч:r]но","c2","c4",s="claro, por supuesto",t=88),T("ску'[ч:r]но","c4",s="aburrido",t=88),txt("[ч:r]  →  [ш:t]",400,"c2+.4",t=80,g=800),ani("gata",270,s=1.15,habla=["c2","c4"],emos=[["c4","triste"]])),
E("d1","cuarto2",TT("d2"),T("[ч:r]то","d2",s="suena: што",t=96),reto([["чай","","v"],["что","","t"]],1,"d1.b","d2",y=345),ani("gato",270,s=1.2,habla=["d2"])),
E("e1","noche",txt("Ш-ш-ш…",240,t=96,g=800),ani("gato",270,812,1.45,p="duerme"))],ir="#pronunciar")

calle("denada","De nada, a la rusa","Не́ за что","imperativo","A1",[
("a1","e","Te dan las gracias.",.15),("a2","f","Спаси'бо!",.3),("a3","e","¿Y ahora qué dices?",.6),
("b1","e","La respuesta clásica:",.2),("b2","m","Пожа'луйста.",.3),("b3","e","De nada. Y sí, es la misma de por favor.",.4),("b4","e","También se dice al entregar algo.",.2),("b5","m","Пожа'луйста, ваш чай.",.3),("b6","e","Aquí tiene su té.",.7),
("c1","e","Y una más relajada:",.2),("c2","f","Не' за что!",.35),("c3","e","No hay de qué. La fuerza va al principio, y todo se dice pegado.",.7),
("d1","e","Te toca. ¿Qué respondes?",.2),("d2","m","Спаси'бо за по'мощь!",2.8),("d3","f","Не' за что!",.3),("d4","e","No hay de qué. Él dijo: gracias por la ayuda.",.6),
("e1","e","Pedir, dar, y responder, con una sola palabra. Eficiencia.",1.6)],[
E("a1","cuarto",T("[Спаси'бо!:v]","a2",s="¡gracias!",t=88),ani("gata",390,s=1.05,habla=["a2"],emos=[["a2","feliz"]]),ani("gato",140,s=1.05,emos=[["a3",""]]),obj("duda",140,500,.8,"a3")),
E("b1","cocina",T("[Пожа'луйста:t]","b2","b5",s="de nada · por favor"),T("[Пожа'луйста:t], ваш чай","b5",s="aquí tiene su té"),ani("perro",150,s=1.05,habla=["b2","b5"]),ani("gata",410,s=.95),mueve("te",150,540,400,540,["b5","b5+1"],1,de="b4",flota=1)),
E("c1","liso",T("[Не' за что!:v]","c2",s="¡no hay de qué!",t=84),piezas([["НЕ'","","v","c3+1"],["за","","n","c3+1.2"],["что","","n","c3+1.4"]],400,"c3+1",t=56,sep=2),ani("gata",270,s=1.2,habla=["c2"])),
E("d1","calle",TT("d2"),T("Спаси'бо за по'мощь!","d2","d3",s="¡gracias por la ayuda!"),T("[Не' за что!:v]","d3",s="¡no hay de qué!",t=84),reto([["Не' за что!","","v"],["Извини'те!","","t"]],0,"d2.b","d3",y=345,de="d2",t=38),ani("oso",390,s=1.2,habla=["d2"],emo="feliz"),ani("gato",140,s=1,habla=["d3"])),
E("e1","cocina",T("[Пожа'луйста:t]",s="por favor · aquí tiene · de nada"),ani("gato",200,s=1.2,emo="feliz"),obj("te",410,730,1.2))])

calle("despacio","Cuando no entiendes nada","Поме́дленнее!","imperativo","A1",[
("a1","m","Вы не подска'жете, как пройти' к ближа'йшему метро'?",.4),("a2","e","No entendiste nada. Respira. Tienes tres salvavidas.",.7),
("b1","f","Я не понима'ю.",.3),("b2","e","No entiendo.",.5),("b3","f","Повтори'те, пожа'луйста.",.3),("b4","e","Repita, por favor.",.5),("b5","f","Поме'дленнее, пожа'луйста.",.3),("b6","e","Más despacio, por favor.",.7),
("c1","e","Y por si acaso, avisa:",.2),("c2","f","Я чуть-чу'ть говорю' по-ру'сски.",.3),("c3","e","Hablo un poquito de ruso.",.7),
("d1","e","Te toca. Habla rapidísimo, y quieres que baje la velocidad. ¿Cuál usas?",2.8),("d2","f","Поме'дленнее!",.3),("d3","e","Más despacio. La otra es: repita.",.6),
("e1","e","No entender también se dice en ruso. Y eso ya es hablar.",1.6)],[
E("a1","calle",ani("oso",380,s=1.25,habla=["a1"]),ani("gato",130,s=1,emos=[["a2","triste"]]),obj("duda",130,540,.8,"a1+1"),txt("???",230,"a1+.6",t=130,g=800)),
E("b1","mar",T("Я [не понима'ю:v]","b1","b3",s="no entiendo"),T("[Повтори'те:v], пожа'луйста","b3","b5",s="repita, por favor"),T("[Поме'дленнее:v], пожа'луйста","b5",s="más despacio, por favor"),obj("salvavidas",110,450,.9,"b1"),obj("salvavidas",270,450,.9,"b3"),obj("salvavidas",430,450,.9,"b5"),ani("gato",270,s=1.15,habla=["b1","b3","b5"])),
E("c1","parque",T("Я [чуть-чу'ть:v] говорю' по-ру'сски","c2",s="hablo un poquito de ruso"),ani("gato",270,s=1.3,habla=["c2"],emos=[["c3","feliz"]])),
E("d1","calle",TT("d2"),T("[Поме'дленнее!:v]","d2",s="¡más despacio!"),reto([["Повтори'те!","","t"],["Поме'дленнее!","","v"]],1,"d1.b","d2",y=345,t=38),ani("oso",390,s=1.2),ani("gato",140,s=1,habla=["d2"])),
E("e1","noche",ani("gato",170,s=1.1,emo="feliz"),ani("oso",390,s=1.2,emo="feliz"))])

calle("precio","¿Cuánto cuesta el pescado?","Ско́лько сто́ит?","genitivo","A1",[
("a1","e","En el mercado, nada tiene etiqueta. Necesitas esto.",.2),("a2","f","Ско'лько сто'ит?",.35),("a3","e","¿Cuánto cuesta?",.6),
("b1","e","Y si son varias cosas:",.2),("b2","f","Ско'лько сто'ят?",.35),("b3","e","¿Cuánto cuestan?",.7),
("c1","m","Сто рубле'й.",.3),("c2","e","Cien rublos. ¿Y tú qué dices?",.3),("c3","f","До'рого!",.3),("c4","e","¡Caro!",.4),("c5","m","Дёшево!",.3),("c6","e","¡Barato! Cada quien con su opinión.",.7),
("d1","e","Te toca. Preguntas por un solo pescado.",2.8),("d2","f","Ско'лько сто'ит ры'ба?",.3),("d3","e","Uno solo: cuesta.",.6),
("e1","e","Y ve practicando la cara de: qué caro.",1.6)],[
E("a1","mercado",T("Ско'лько [сто'ит:v]?","a2",s="¿cuánto cuesta?"),ani("gato",140,s=1.05,habla=["a2"]),ani("oso",420,s=1.05),obj("pez",280,600,1.1,flota=1)),
E("b1","mercado",T("Ско'лько [сто'ят:t]?","b2",s="¿cuánto cuestan?"),ani("gato",140,s=1.05,habla=["b2"]),ani("oso",420,s=1.05),obj("pez",280,600,1,flota=1),obj("pez",270,540,1,"b1+.6",flota=1),obj("pez",290,480,1,"b1+.9",flota=1)),
E("c1","mercado",T("Сто рубле'й","c1","c3",s="cien rublos"),T("[До'рого!:r]","c3","c5",s="¡caro!",t=92),T("[Дёшево!:t]","c5",s="¡barato!",t=92),ani("gato",140,s=1.05,habla=["c3"],emos=[["c3","enojo"]]),ani("oso",420,s=1.05,habla=["c1","c5"],emos=[["c5","feliz"]]),obj("rublo",280,560,1,"c1",flota=1)),
E("d1","mercado",TT("d2"),T("Ско'лько [сто'ит:v] ры'ба?","d2",s="¿cuánto cuesta el pescado?"),reto([["сто'ит","","v"],["сто'ят","","t"]],0,"d1.b","d2",y=345),ani("gato",140,s=1.05,habla=["d2"]),ani("oso",420,s=1.05),obj("pez",280,600,1.1,flota=1)),
E("e1","noche",txt("350 ₽",230,t=110,g=800),ani("gato",270,s=1.45,emo="enojo"))],ir="#numeros")

calle("oye","Cómo empieza un buen chisme","Слу́шай! Представля́ешь?","imperativo","A2",[
("a1","e","Un chisme en ruso empieza así.",.2),("a2","f","Слу'шай!",.3),("a3","e","¡Oye! Literalmente: escucha.",.7),
("b1","e","Si vas a enseñar algo:",.2),("b2","f","Смотри'!",.3),("b3","e","¡Mira!",.45),("b4","e","Y para el remate:",.2),("b5","f","Представля'ешь?",.3),("b6","e","¿Te imaginas?",.7),
("c1","e","Todo junto.",.2),("c2","f","Слу'шай, он съел всю ры'бу! Представля'ешь?",.35),("c3","e","Oye, ¡se comió todo el pescado! ¿Te imaginas?",.7),
("d1","e","Te toca. Vas a enseñar una foto. ¿Cómo empiezas?",2.8),("d2","f","Смотри'!",.3),("d3","e","Mira. Con los ojos, no con las orejas.",.6),
("e1","e","Y sí. El del pescado, fui yo.",1.6)],[
E("a1","parque",T("[Слу'шай!:v]","a2",s="¡oye! (escucha)",t=92),ani("gata",160,s=1.05,habla=["a2"]),ani("perro",390,s=1.05)),
E("b1","parque",T("[Смотри'!:t]","b2","b4",s="¡mira!",t=92),T("[Представля'ешь?:v]","b5",s="¿te imaginas?"),ani("gata",160,s=1.05,habla=["b2","b5"]),ani("perro",390,s=1.05,emos=[["b5","feliz"]]),obj("telefono",270,560,1,"b2","b4")),
E("c1","cuarto2",T("[Слу'шай:v], он съел всю ры'бу!","c2",s="oye, ¡se comió todo el pescado!"),ani("gata",160,s=1.05,habla=["c2"]),ani("perro",400,s=1.05,emos=[["c3","triste"]]),obj("espina",275,500,1.3,"c2+1")),
E("d1","calle",TT("d2"),T("[Смотри'!:t]","d2",s="¡mira!",t=92),reto([["Смотри'!","","t"],["Слу'шай!","","v"]],0,"d1.b","d2",y=345),ani("gato",150,s=1.05,habla=["d2"]),obj("telefono",290,700,1),ani("perro",410,s=1)),
E("e1","cocina",ani("gato",240,s=1.4,emo="feliz"),obj("espina",430,760,1))],ir="#tema/imperativo")

calle("comosedice","Tres preguntas y nunca te trabas","Как э́то по-ру́сски?","presente","A1",[
("a1","e","No tienes que saber todas las palabras. Tienes que saber pedirlas.",.3),("a2","f","Как э'то по-ру'сски?",.35),("a3","e","¿Cómo se dice esto en ruso? Señalas, y listo.",.7),
("b1","e","Si lo tienes en la punta de la lengua:",.2),("b2","f","Как сказа'ть…",.4),("b3","e","¿Cómo decirlo?",.5),("b4","e","Y si escuchas una palabra rara:",.2),("b5","f","Что э'то зна'чит?",.35),("b6","e","¿Qué significa eso?",.7),
("d1","e","Te toca. Señalas una lámpara. ¿Qué preguntas?",2.8),("d2","f","Как э'то по-ру'сски?",.35),("d3","m","Э'то ла'мпа.",.35),("d4","e","Lámpara. Te salió gratis.",.6),
("e1","e","Con tres preguntas, todo el mundo es tu profesor.",1.6)],[
E("a1","cuarto",T("Как э'то [по-ру'сски:v]?","a2",s="¿cómo se dice esto en ruso?"),ani("gato",160,s=1.1,habla=["a2"]),obj("lampara",400,740,1.4),obj("duda",400,560,.8,"a2")),
E("b1","liso",T("Как [сказа'ть:v]…","b2","b4",s="¿cómo decirlo…?",t=84),T("Что э'то [зна'чит:t]?","b5",s="¿qué significa eso?"),ani("gata",270,s=1.25,habla=["b2","b5"]),obj("duda",130,540,.8,"b2"),obj("duda",410,540,.8,"b5")),
E("d1","cuarto",TT("d2"),T("Как э'то по-ру'сски?","d2","d3",s="¿cómo se dice esto en ruso?"),T("Э'то [ла'мпа:v]","d3",s="esto es una lámpara",t=84),reto([["Как э'то|по-ру'сски?","","v"],["Что э'то|зна'чит?","","t"]],0,"d1.b","d2",y=345,t=34),ani("gato",110,s=.95,habla=["d2"]),obj("lampara",265,750,1.2),ani("perro",430,s=.95,habla=["d3"])),
E("e1","parque",ani("gato",110,s=.9,emo="feliz"),ani("perro",270,s=.95,emo="feliz"),ani("oso",430,s=1,emo="feliz"))])

calle("suerte","Para desear suerte, al diablo","Ни пу́ха ни пера́!","genitivo","B1",[
("a1","e","Tienes un examen. Y tu amiga te desea suerte, a la rusa.",.2),("a2","f","Ни пу'ха ни пера'!",.35),("a3","e","Ni plumón, ni pluma.",.7),
("b1","e","Se lo decían a los cazadores. Desear suerte de frente, traía mala suerte.",.35),("b2","e","Y la respuesta es mejor todavía.",.2),("b3","m","К чёрту!",.35),("b4","e","¡Al diablo! No es grosero. Es lo que toca.",.7),
("c1","e","Si prefieres algo normal:",.2),("c2","f","Уда'чи!",.3),("c3","e","¡Suerte!",.7),
("d1","e","Te toca. Mañana tienes examen. ¿Qué contestas?",.2),("d2","f","Ни пу'ха ни пера'!",2.8),("d3","m","К чёрту!",.3),("d4","e","Al diablo. Dar las gracias, dicen, da mala suerte.",.6),
("e1","e","Guárdala para el día de tu examen de ruso.",1.6)],[
E("a1","cuarto2",T("[Ни пу'ха ни пера'!:v]","a2",s="¡ni plumón ni pluma! = ¡suerte!"),ani("gata",400,s=1.05,habla=["a2"]),ani("gato",140,s=1.05,emo="triste"),obj("pluma",270,540,1,"a3",flota=1),obj("libro",270,770,.8)),
E("b1","bosque",T("[К чёрту!:r]","b3",s="¡al diablo!",t=92),obj("pluma",180,430,1,"b1","b3",flota=1),obj("pluma",360,470,1,"b1+.4","b3",flota=1),ani("perro",270,s=1.25,habla=["b3"],emos=[["b3","enojo"],["b4+1","feliz"]])),
E("c1","parque",T("[Уда'чи!:t]","c2",s="¡suerte!",t=92),ani("gata",270,s=1.3,habla=["c2"],emo="feliz")),
E("d1","cuarto2",TT("d2"),T("Ни пу'ха ни пера'!","d2","d3"),T("[К чёрту!:r]","d3",s="¡al diablo!",t=88),reto([["Спаси'бо!","","t"],["К чёрту!","","r"]],1,"d2.b","d3",y=345,de="d2"),ani("gata",400,s=1.05,habla=["d2"]),ani("gato",140,s=1.05,emos=[["d3","enojo"],["d4","feliz"]])),
E("e1","noche",ani("gato",270,s=1.3,emo="feliz"),obj("libro",430,760,.9))])

calle("enserio","¿En serio?","Серьёзно? Не мо́жет быть!","presente","A2",[
("a1","e","Te cuentan algo difícil de creer. Escala tu sorpresa.",.3),("a2","f","Пра'вда?",.3),("a3","e","¿De verdad?",.5),("a4","f","Серьёзно?",.3),("a5","e","¿En serio?",.5),("a6","f","Не мо'жет быть!",.3),("a7","e","¡No puede ser!",.7),
("b1","e","Y para que siga contando:",.2),("b2","f","И что пото'м?",.35),("b3","e","¿Y después qué?",.7),
("d1","e","Te toca. El gato jura que él no se comió el pescado. ¿Qué dices?",2.8),("d2","f","Серьёзно?",.3),("d3","e","¿En serio? La otra es para desear suerte.",.6),
("e1","e","No tengo nada que declarar.",1.6)],[
E("a1","vino",T("[Пра'вда?:t]","a2","a4",s="¿de verdad?",t=80),T("[Серьёзно?:v]","a4","a6",s="¿en serio?",t=92),T("[Не мо'жет быть!:r]","a6",s="¡no puede ser!"),ani("gata",270,s=1.1,a="a4",habla=["a2"]),ani("gata",270,s=1.35,de="a4",a="a6",habla=["a4"],seco=1),ani("gata",270,s=1.65,de="a6",habla=["a6"],seco=1)),
E("b1","parque",T("И что [пото'м:v]?","b2",s="¿y después qué?",t=84),ani("gata",400,s=1.05,habla=["b2"]),ani("perro",150,s=1.05)),
E("d1","cocina",TT("d2"),T("[Серьёзно?:v]","d2",s="¿en serio?",t=88),reto([["Уда'чи!","","t"],["Серьёзно?","","v"]],1,"d1.b","d2",y=345),ani("gato",150,s=1.1),obj("espina",285,770,.9),ani("gata",410,s=1,habla=["d2"],emos=[["d2","enojo"]])),
E("e1","cocina",ani("gato",270,s=1.5,mira=1),obj("espina",450,770,.8))])

# ---------------------------------------------------------------- curiosidades
curioso("brindis","El brindis que los rusos no dicen","За здоро́вье!","acusativo","A2",[
("a1","e","En las películas, los rusos brindan así.",.2),("a2","m","На здоро'вье!",.4),("a3","e","En Rusia, casi nadie brinda así.",.7),
("b1","e","Eso es lo que respondes cuando alguien te agradece la comida.",.25),("b2","f","Спаси'бо, о'чень вку'сно!",.3),("b3","m","На здоро'вье!",.3),("b4","e","Gracias, estaba muy rico. Y él dice: que te aproveche.",.7),
("c1","e","Para brindar, cambia la primera palabrita.",.2),("c2","m","За вас!",.3),("c3","e","¡Por ustedes!",.45),("c4","m","За здоро'вье!",.3),("c5","e","¡Por la salud!",.7),
("d1","e","Te toca. Levantas el vaso. ¿Cuál dices?",2.8),("d2","m","За здоро'вье!",.3),("d3","e","Por la salud. Con leche también vale.",.6),
("e1","e","Por ti, y por el pescado.",1.6)],[
E("a1","vino",T("На здоро'вье!","a2",s="¿el brindis ruso?"),tacha(270,470,"a3+.6",190),obj("copa",215,470,1.2,seco=1,r=.15),obj("copa",325,470,1.2,seco=1,r=-.15),ani("oso",270,s=1.15,habla=["a2"])),
E("b1","cocina",T("Спаси'бо, о'чень вку'сно!","b2","b3",s="gracias, ¡muy rico!"),T("[На здоро'вье!:t]","b3",s="¡que aproveche!"),ani("gata",150,s=1.05,habla=["b2"],emos=[["b2.b","feliz"]]),ani("oso",410,s=1.1,habla=["b3"]),obj("blin",280,600,.9,flota=1)),
E("c1","fiesta",T("[За:v] вас!","c2","c4",s="¡por ustedes!",t=96),T("[За:v] здоро'вье!","c4",s="¡por la salud!"),ani("oso",400,s=1.1,habla=["c2","c4"]),ani("gato",140,s=1.05,emo="feliz"),obj("copa",225,600,1,"c2",r=.12),obj("copa",315,600,1,"c2",r=-.12)),
E("d1","fiesta",TT("d2"),T("[За:v] здоро'вье!","d2",s="¡por la salud!"),reto([["На|здоро'вье!","","t"],["За|здоро'вье!","","v"]],1,"d1.b","d2",y=345,t=34),ani("gato",140,s=1.05,emos=[["d2","feliz"]]),ani("perro",400,s=1.05,habla=["d2"]),obj("leche",270,610,1,flota=1)),
E("e1","fiesta",ani("gato",270,s=1.35,emo="feliz",saluda=1),obj("pez",440,740,1))])

curioso("plaza","La Plaza Roja no es por el color","Кра́сная пло́щадь","concordancia","A1",[
("a1","e","La plaza más famosa de Moscú.",.2),("a2","f","Кра'сная пло'щадь.",.35),("a3","e","La Plaza Roja. Pero el nombre no viene del color.",.7),
("b1","e","Hace siglos, esta palabra también quería decir: hermosa.",.25),("b2","f","Кра'сная.",.3),("b3","e","O sea: la plaza bonita.",.5),("b4","e","Hoy, bonito se dice parecido, pero más largo.",.2),("b5","f","Краси'вый.",.7),
("c1","f","Кра'сный дом.",.25),("c2","e","Casa roja.",.45),("c3","f","Краси'вый дом.",.25),("c4","e","Casa bonita.",.7),
("d1","e","Te toca. ¿Qué le está diciendo el perro?",.2),("d2","m","Ты о'чень краси'вая!",2.8),("d3","e","Que es muy bonita. Aunque roja, también es un poco.",.6),
("e1","e","Rojo y bonito. Primos desde hace siglos.",1.6)],[
E("a1","plaza",T("[Кра'сная:r] пло'щадь","a2",s="la Plaza Roja"),ani("gato",270,s=1,habla=["a2"])),
E("b1","plaza",T("[Кра'сная:r]","b2","b4",s="antes: hermosa · hoy: roja",t=84),T("[Краси'вый:v]","b5",s="bonito, hermoso",t=84),ani("gata",270,s=1.1,habla=["b2","b5"],emos=[["b3","feliz"]])),
E("c1","campo",T("[Кра'сный:r] дом","c1","c3",s="casa roja"),T("[Краси'вый:v] дом","c3",s="casa bonita"),obj("casaroja",270,650,2.3,a="c3"),obj("casa",270,650,2.3,"c3"),*[obj("rosa",x,790,.9,"c3+.3") for x in (90,140,400,450)]),
E("d1","parque",TT("d2"),T("Ты о'чень [краси'вая:v]!","d2",s="¡eres muy …!",a="d3"),T("Ты о'чень [краси'вая:v]!","d3",s="¡eres muy bonita!"),reto([["roja","","r"],["bonita","","v"]],1,"d2.b","d3",y=345,de="d2"),ani("perro",150,s=1.05,habla=["d2"]),ani("gata",400,s=1.05,emos=[["d3","feliz"]]),obj("rosa",275,700,.9)),
E("e1","noche",carta(144,320,"r",[["кра'сный",44,-6],["rojo",32,50]],"e1",h=210,r=-.03),carta(396,320,"v",[["краси'вый",42,-6],["bonito",32,50]],"e1+.6",h=210,r=.03),ani("gato",270,s=1.1,emo="feliz"))])

curioso("patronimico","El nombre del medio es tu papá","Ива́н Петро́вич","concordancia","A2",[
("a1","e","Un ruso tiene nombre, apellido, y en el medio, a su papá.",.25),("a2","f","Ива'н Петро'вич.",.35),("a3","e","Iván, hijo de Piotr.",.7),
("b1","e","Si es mujer, cambia el final.",.2),("b2","f","А'нна Петро'вна.",.35),("b3","e","Ana, hija de Piotr. Seguramente, hermana de Iván.",.5),("b4","e","Así se llama, con respeto, a profesores, médicos y jefes.",.7),
("c1","e","¿Y si el papá se llama Iván?",.2),("c2","f","Ива'нович. Ива'новна.",.35),("c3","e","Hijo de Iván. Hija de Iván.",.7),
("d1","e","Te toca. El papá de Ana se llama Iván. ¿Cómo la llamas a ella?",2.8),("d2","f","А'нна Ива'новна.",.3),("d3","e","Ana, hija de Iván.",.6),
("e1","e","Mi papá era un gato de azotea. Prefiero no poner eso en el carnet.",1.7)],[
E("a1","cuarto",T("Ива'н [Петро'вич:t]","a2",s="Iván, hijo de Piotr"),ani("oso",360,s=1.3),ani("oso",150,s=.8,habla=["a2"],seco=1)),
E("b1","liso",piezas([["Пётр","papá","n","b1"],["→","","n"],["Петро'вна","hija","v","b1+.9"]],270,a="b2",t=44),T("А'нна [Петро'вна:v]","b2",s="Ana, hija de Piotr"),carta(144,400,"t",[["-вич",60,-4],["hijo",30,46]],"b3",h=180),carta(396,400,"v",[["-вна",60,-4],["hija",30,46]],"b3+.5",h=180),ani("gata",270,s=1,habla=["b2"])),
E("c1","bosque",T("Ива'н[ович:t] · Ива'н[овна:v]","c2",s="hijo de Iván · hija de Iván"),txt("Ива'н",230,a="c2",t=100,g=800),ani("perro",150,s=1.05),ani("gata",390,s=1.05)),
E("d1","cuarto2",TT("d2"),T("А'нна Ива'н[овна:v]","d2",s="Ana, hija de Iván"),reto([["Ива'нович","","t"],["Ива'новна","","v"]],1,"d1.b","d2",y=345,t=38),ani("gata",270,s=1.25,emos=[["d2","feliz"]])),
E("e1","noche",obj("carnet",270,400,1.5),ani("gato",270,s=1.2))])

curioso("sasha","¿Sasha es él o ella?","Са́ша","tiempo","A1",[
("a1","f","Са'ша.",.3),("a2","e","Sasha. ¿Es él, o es ella?",.5),("a3","e","Los dos. Es el apodo de Alejandro, y el de Alejandra.",.7),
("b1","e","Entre amigos, casi nadie usa el nombre completo.",.25),("b2","f","Мари'я. Ма'ша.",.5),("b3","f","Дми'трий. Ди'ма.",.5),("b4","f","Екатери'на. Ка'тя.",.5),("b5","e","Todos acaban en a o en ya. Hasta el señor con barba.",.7),
("c1","e","¿Entonces, cómo sabes quién es? Mira el verbo.",.25),("c2","f","Са'ша спал.",.3),("c3","e","Él durmió.",.5),("c4","f","Са'ша спала'.",.3),("c5","e","Ella durmió.",.7),
("d1","e","Te toca. ¿Él, o ella?",.2),("d2","f","Са'ша чита'ла.",2.8),("d3","e","Ella leía. El verbo lleva a.",.6),
("e1","e","El nombre guarda el secreto. El verbo lo cuenta.",1.6)],[
E("a1","vino",T("[Са'ша:v]","a1",t=100),ani("perro",150,s=1.05),ani("gata",390,s=1.05),obj("duda",270,480,1.1,"a2",a="a3"),txt("[Алекса'ндр:t]",430,"a3+1",x=144,t=36),txt("[Алекса'ндра:v]",430,"a3+2",x=396,t=36)),
E("b1","liso",T("Мари'я  →  [Ма'ша:v]","b2","b3"),T("Дми'трий  →  [Ди'ма:v]","b3","b4"),T("Екатери'на  →  [Ка'тя:v]","b4"),ani("gata",270,s=1.15,de="b2",a="b3"),ani("oso",270,s=1.25,de="b3",a="b4"),ani("gata",270,s=1.15,de="b4",a="b5"),ani("oso",270,s=1.35,de="b5",emo="feliz"),ani("gato",270,s=1.1,a="b2")),
E("c1","noche",T("Са'ша [спал:t]","c2","c4",s="él durmió",t=80),T("Са'ша спал[а':v]","c4",s="ella durmió",t=80),ani("perro",270,s=1.3,p="duerme",de="c2",a="c4"),ani("gata",270,s=1.3,p="duerme",de="c4"),ani("gato",270,s=1.1,a="c2")),
E("d1","cuarto2",TT("d2"),T("Са'ша чита'л[а:v]","d3",s="ella leía",t=80),T("Са'ша чита'ла","d2","d3",t=80),reto([["él","","t"],["ella","","v"]],1,"d2.b","d3",y=345,de="d2"),obj("libro",270,600,1.2,a="d3",flota=1),ani("gata",270,s=1.15,de="d3")),
E("e1","noche",ani("perro",150,s=1.05,emo="feliz"),ani("gata",390,s=1.05,emo="feliz"))],ir="#tema/concordancia")

curioso("sputnik","Sputnik quiere decir otra cosa","Спу́тник","instrumental","A2",[
("a1","e","Mil novecientos cincuenta y siete. Una bola de metal da la primera vuelta a la Tierra.",.3),("a2","f","Спу'тник.",.35),("a3","e","No era un nombre inventado. Quiere decir: compañero de viaje.",.7),
("b1","e","Se arma con tres piezas. Con. Camino. Y: el que.",.4),("b2","e","El que va contigo en el camino.",.3),("b3","f","Спу'тник.",.7),
("c1","e","El camino está en otra frase útil.",.2),("c2","f","Счастли'вого пути'!",.3),("c3","e","¡Buen viaje! Feliz camino.",.5),("c4","e","Y la última pieza hace gente. El de la escuela:",.2),("c5","f","Шко'льник.",.3),("c6","e","Escolar.",.7),
("d1","e","Te toca. ¿Qué significa la pieza del medio?",2.8),("d2","f","Путь.",.3),("d3","e","Camino.",.6),
("e1","e","Hasta la Tierra quería compañía.",1.6)],[
E("a1","espacio",txt("1957",210,a="a2",t=110,g=800),T("[Спу'тник:v]","a2",s="compañero de viaje",t=92),obj("tierra",270,560,1.7,seco=1),mueve("satelite",40,430,500,400,["a1","a3.b"],.7,seco=1),ani("gato",270,s=.7)),
E("b1","liso",piezas([["с","con","v","b1+1.4"],["пут","camino","t","b1+2.1"],["ник","el que","x","b1+3"]],270,"b1+1.4",t=78),obj("satelite",270,500,1,"b2",flota=1),ani("gato",270,s=.95,habla=["b3"])),
E("c1","via",T("Счастли'вого [пути':t]!","c2",s="¡feliz camino!"),obj("tren",300,772,1.05,seco=1)),
E("c4","calle",T("шко'ль[ник:r]","c5",s="escolar",t=88),ani("gato",-60,s=1.1,x2=330,m=["c4","c5.b"],mochila=1)),
E("d1","espacio",TT("d2"),T("[путь:t]","d2",s="camino",t=96),reto([["luna","","v"],["camino","","t"]],1,"d1.b","d2",y=345),piezas([["с","","n"],["ПУТ","","t"],["ник","","n"]],500,t=66),ani("gato",270,s=1)),
E("e1","espacio",obj("tierra",190,430,1.4),obj("satelite",340,330,.7,flota=1),ani("gato",270,s=1.1,emo="feliz"))])

curioso("sinombre","El animal que nadie nombraba","медве́дь","acusativo","A2",[
("a1","e","Los antiguos eslavos le temían tanto al oso, que no decían su nombre.",.3),("a2","e","Le pusieron un apodo: el que come miel.",.25),("a3","f","Медве'дь.",.35),("a4","e","El apodo se quedó. Y el nombre de verdad, se perdió.",.7),
("b1","e","La miel todavía se ve, si miras bien.",.2),("b2","f","Мёд.",.3),("b3","e","Miel.",.45),("b4","f","Медве'дь лю'бит мёд.",.3),("b5","e","Al oso le encanta la miel.",.7),
("c1","e","Hoy ya no asusta tanto. Hasta tiene apodo cariñoso.",.2),("c2","f","Ми'шка.",.3),("c3","e","Osito.",.7),
("d1","e","Te toca. ¿Qué está comiendo?",.2),("d2","f","Он ест мёд.",2.8),("d3","e","Miel. Como dice su nombre.",.6),
("e1","e","A los gatos nos llamaron gatos. Nadie nos tuvo miedo. Error.",1.7)],[
E("a1","noche",txt("¿…?",230,a="a2",t=110,g=800),piezas([["мед","miel","v","a2+.6"],["ведь","el que come","x","a2+1.2"]],260,"a2+.6","a3",t=64),T("[медве'дь:v]","a3",s="oso (el que come miel)",t=88),ani("oso",270,s=1.75,emo="enojo",a="a4"),ani("oso",270,s=1.75,de="a4",seco=1)),
E("b1","campo",T("[мёд:v]","b2","b4",s="miel",t=100),T("[Медве'дь:v] лю'бит [мёд:v]","b4",s="al oso le encanta la miel"),obj("miel",130,720,1.4,"b2"),ani("oso",350,s=1.35,emos=[["b2","feliz"]])),
E("c1","cuarto2",T("[ми'шка:t]","c2",s="osito",t=96),ani("oso",270,s=.8,emo="feliz",saluda=1)),
E("d1","campo",TT("d2"),T("Он ест [мёд:v]","d2",t=84),reto([["miel","","v"],["pescado","","t"]],0,"d2.b","d3",y=345,de="d2"),ani("oso",270,s=1.25,emos=[["d3","feliz"]]),obj("miel",430,740,1.1,"d3")),
E("e1","noche",ani("gato",270,s=1.6,emo="enojo"))])

curioso("vozmetro","La voz del metro es un mapa","Сле́дующая ста́нция…","movimiento","B1",[
("a1","e","En el metro de Moscú, la voz te dice hacia dónde vas. Sin decírtelo.",.5),
("b1","e","Si anuncia un hombre, vas hacia el centro.",.25),("b2","m","Сле'дующая ста'нция — Театра'льная.",.5),("b3","e","Si anuncia una mujer, te estás alejando.",.25),("b4","f","Сле'дующая ста'нция — Университе'т.",.4),("b5","e","Próxima estación. Así se orientan también los pasajeros que no ven.",.7),
("c1","e","Y esta la vas a oír en cada parada.",.2),("c2","f","Осторо'жно, две'ри закрыва'ются.",.35),("c3","e","Cuidado, las puertas se cierran.",.7),
("d1","e","Te toca. ¿Vas al centro, o te alejas?",.2),("d2","m","Сле'дующая ста'нция — Театра'льная.",2.8),("d3","e","Voz de hombre: al centro.",.6),
("e1","e","Él te lleva. Ella te regresa a casa.",1.6)],[
E("a1","vagon",obj("metro",270,290,.85,"a1+.5"),ani("gato",270,s=1.15)),
E("b1","vagon",T("[Сле'дующая ста'нция:v]…","b2","b3",s="próxima estación… → al centro"),T("[Сле'дующая ста'нция:v]…","b4",s="próxima estación… → a las afueras"),ani("perro",150,s=1.1,habla=["b2"],a="b3"),ani("gata",150,s=1.1,habla=["b4"],de="b3"),ani("gato",400,s=1)),
E("c1","vagon",T("[Осторо'жно:r], две'ри закрыва'ются","c2",s="cuidado, las puertas se cierran"),ani("gato",270,s=1.2,emos=[["c2","triste"]])),
E("d1","vagon",TT("d2"),T("Сле'дующая ста'нция…","d2",s="próxima estación…"),reto([["al centro","","v"],["me alejo","","t"]],0,"d2.b","d3",y=345,de="d2"),ani("gato",270,s=1.15,emos=[["d3","feliz"]])),
E("e1","vagon",ani("perro",110,s=.95,emo="feliz"),ani("gato",270,s=1),ani("gata",430,s=.95,emo="feliz"))])

curioso("lloro","Lo que lloró el gato","Кот напла́кал","genitivo","B1",[
("a1","e","¿Queda poco dinero? ¿Poca comida? Los rusos dicen esto.",.2),("a2","f","Кот напла'кал.",.35),("a3","e","Lo que lloró el gato. O sea: casi nada.",.7),
("b1","e","Porque los gatos no lloramos. Somos gente seria.",.4),("b2","m","Де'нег — кот напла'кал.",.35),("b3","e","Dinero: lo que lloró el gato.",.7),
("c1","e","Sin meter al gato, se dice así.",.2),("c2","f","Ма'ло.",.25),("c3","e","Poco.",.45),("c4","f","Мно'го.",.25),("c5","e","Mucho.",.7),
("d1","e","Te toca. ¿Cuánto tiempo queda?",.2),("d2","f","Вре'мени — кот напла'кал.",2.8),("d3","e","Muy poco. Apúrate.",.6),
("e1","e","Y no estaba llorando. Era alergia.",1.6)],[
E("a1","vino",T("[Кот:v] напла'кал","a2",s="lo que lloró el gato = casi nada"),ani("gato",270,s=1.35,emos=[["a2","triste"]]),mueve("gota",325,650,325,800,["a3","a3+1"],.5,de="a3",a="a3+1.1")),
E("b1","cocina",T("Де'нег — [кот напла'кал:v]","b2",s="dinero: casi nada"),ani("gato",140,s=1.05,emos=[["b1","enojo"]]),ani("perro",410,s=1.05,habla=["b2"],emos=[["b2","triste"]]),obj("rublo",280,580,.7,"b2",flota=1)),
E("c1","liso",T("[ма'ло:r]","c2","c4",s="poco",t=92),T("[мно'го:t]","c4",s="mucho",t=92),obj("pez",270,500,.8,"c2","c4"),*[obj("pez",110+i%3*160,400+i//3*90,.85,"c4") for i in range(9)],ani("gato",270,s=.9,emos=[["c2","triste"],["c4","feliz"]],y=812)),
E("d1","cuarto",TT("d2"),T("Вре'мени — [кот напла'кал:v]","d2"),reto([["mucho","","t"],["muy poco","","r"]],1,"d2.b","d3",y=345,de="d2"),ani("gata",270,s=1.2,habla=["d2"])),
E("e1","noche",ani("gato",270,s=1.5,emo="triste"),obj("gota",350,620,.35))])

curioso("dosanos","Dos Años Nuevos al año","С Но́вым го́дом!","instrumental","A1",[
("a1","e","Los rusos celebran el Año Nuevo, dos veces.",.2),("a2","f","С Но'вым го'дом!",.35),("a3","e","¡Feliz Año Nuevo!",.7),
("b1","e","Una, el primero de enero. Y otra, en la noche del trece al catorce.",.3),("b2","f","Ста'рый Но'вый год.",.35),("b3","e","El viejo Año Nuevo. En mil novecientos dieciocho el país cambió de calendario, y se movió trece días. La fiesta vieja se quedó.",.7),
("c1","e","Fíjate en la primera letra. Con ella se felicita todo.",.2),("c2","f","С днём рожде'ния!",.3),("c3","e","¡Feliz cumpleaños!",.45),("c4","f","С пра'здником!",.3),("c5","e","¡Felices fiestas!",.7),
("d1","e","Te toca. Treinta y uno de diciembre, medianoche. ¿Qué gritas?",2.8),("d2","f","С Но'вым го'дом!",.3),("d3","e","Feliz año. Y guarda comida para el trece.",.6),
("e1","e","Dos fiestas. El doble de sobras. Apruebo.",1.6)],[
E("a1","fiesta",T("[С:v] Но'вым го'дом!","a2",s="¡feliz Año Nuevo!"),obj("arbolito",400,690,1.6,seco=1),ani("gato",160,s=1.1,habla=["a2"],emos=[["a3","feliz"]])),
E("b1","invierno",carta(144,420,"t",[["1",110,20],["enero",32,70]],"b1+.5",h=200),carta(396,420,"v",[["13–14",70,10],["enero",32,70]],"b1+2.4",h=200),T("[Ста'рый:v] Но'вый год","b2",s="el viejo Año Nuevo"),ani("gata",270,s=1,habla=["b2"])),
E("c1","fiesta",T("[С:v] днём рожде'ния!","c2","c4",s="¡feliz cumpleaños!"),T("[С:v] пра'здником!","c4",s="¡felices fiestas!"),txt("[С:v] …!",230,a="c2",t=110,g=800),ani("perro",150,s=1.05,habla=["c2","c4"],emo="feliz"),obj("arbolito",400,690,1.6,seco=1)),
E("d1","fiesta",TT("d2"),T("[С:v] Но'вым го'дом!","d2",s="¡feliz Año Nuevo!"),reto([["С Но'вым|го'дом!","","v"],["С днём|рожде'ния!","","t"]],0,"d1.b","d2",y=345,t=34),ani("gato",120,s=.95,emos=[["d2","feliz"]]),ani("gata",280,s=.95,habla=["d2"],emos=[["d2.b","feliz"]]),obj("arbolito",440,710,1.3,seco=1)),
E("e1","fiesta",ani("gato",230,812,1.35,p="duerme"),obj("espina",440,790,.9))])

curioso("disfraz","Letras disfrazadas","Р · С · Н · В","presente","A1",[
("a1","e","Este letrero parece decir: pectopá. Suena a jarabe.",.4),("a2","f","Рестора'н.",.35),("a3","e","Dice restaurante. Algunas letras se disfrazan.",.7),
("b1","e","Esta no es pe. Es erre.",.5),("b2","e","Esta no es ce. Es ese.",.5),("b3","e","Esta no es hache. Es ene.",.5),("b4","e","Y esta no es be. Es uve.",.7),
("c1","e","Quítales el disfraz, y ya lees.",.2),("c2","f","Спорт.",.3),("c3","e","Deporte.",.45),("c4","f","Вино'.",.3),("c5","e","Vino. Igualito.",.7),
("d1","e","Te toca. ¿Qué dice aquí?",2.8),("d2","f","Сон.",.3),("d3","e","Sueño. Mi palabra favorita.",.6),
("e1","e","Cuatro disfraces menos.",1.6)],[
E("a1","calle",obj("restaurante",270,610,1.5,seco=1),txt("¿pectopa?",230,a="a2",t=84,g=800),T("[рестора'н:v]","a2",s="restaurante",t=84),ani("gato",130,s=.75,habla=["a2"],seco=1)),
E("b1","liso",*[x for i,(l,m,s,c) in enumerate([("Р","p","r","v"),("С","c","s","t"),("Н","h","n","b"),("В","b","v","r")]) for x in (carta(84+i*124,330,c,[[l,100,30],["= "+s,42,86]],f"b{i+1}",w=114,h=230),)],ani("gato",270,s=1.15)),
E("c1","bosque",T("[спорт:v]","c2","c4",s="deporte",t=96),T("[вино':t]","c4",s="vino",t=96),obj("pesa",270,500,1.4,"c2","c4"),obj("copa",270,490,1.5,"c4"),ani("gato",270,s=1,habla=["c2","c4"])),
E("d1","noche",TT("d2"),T("[сон:v]","d2",s="sueño",t=100),txt("СОН",530,t=96,g=800,a="d2"),reto([["sueño","","v"],["coh…","","t"]],0,"d1.b","d2",y=345,t=38),ani("gato",270,s=1.1,a="d2"),ani("gato",270,812,1.3,p="duerme",de="d2")),
E("e1","liso",txt("Р  С  Н  В",250,t=96,g=800),ani("gato",270,s=1.35,emo="feliz"))],ir="#pronunciar")

curioso("elefante","De una mosca, un elefante","из му́хи слона́","genitivo","B1",[
("a1","e","En español, te ahogas en un vaso de agua. En ruso, haces algo más grande.",.25),("a2","f","Де'лать из му'хи слона'.",.35),("a3","e","Hacer, de una mosca, un elefante.",.7),
("b1","f","Му'ха.",.25),("b2","e","Mosca.",.45),("b3","f","Слон.",.25),("b4","e","Elefante.",.7),
("c1","e","Se lo dices al que exagera.",.2),("c2","f","Не де'лай из му'хи слона'!",.35),("c3","e","¡No hagas de una mosca un elefante!",.7),
("d1","e","Te toca. El plato lleva tres minutos vacío, y el gato grita. ¿Qué es eso?",2.8),("d2","f","Му'ха.",.3),("d3","e","Una mosca. Un problemita.",.6),
("e1","e","Protesto. Tres minutos, es un elefante.",1.6)],[
E("a1","campo",T("Де'лать из [му'хи:t] [слона':v]","a2",s="hacer de una mosca un elefante"),obj("mosca",270,560,1,a="a3+1.2",flota=1),obj("elefante",270,660,1.7,"a3+1.2")),
E("b1","liso",T("[му'ха:t]","b1","b3",s="mosca",t=96),T("[слон:v]","b3",s="elefante",t=96),obj("mosca",130,470,1.1,"b1",flota=1),obj("elefante",370,480,1.1,"b3"),ani("gato",270,s=.95,habla=["b1","b3"])),
E("c1","parque",T("Не де'лай из [му'хи:t] [слона':v]!","c2",s="¡no exageres!"),ani("gata",400,s=1.05,habla=["c2"]),ani("perro",150,s=1.05,emo="triste"),obj("mosca",270,520,.7,flota=1)),
E("d1","cocina",TT("d2"),T("[му'ха:t]","d2",s="mosca = problemita",t=92),reto([["слон","elefante","v"],["му'ха","mosca","t"]],1,"d1.b","d2",y=345),ani("gato",200,s=1.2,habla=["d1"],emo="triste"),obj("plato",410,780,1)),
E("e1","cocina",obj("elefante",300,600,1.9),ani("gato",150,s=.8,emo="enojo"),obj("plato",420,790,.8))])

# ---------------------------------------------------------------- gramática
gram("llego","Llegó, se fue","пришёл · ушёл","prefijos","B1",[
("a1","f","Кот пришёл.",.25),("a2","e","El gato llegó.",.6),("a3","f","Кот ушёл.",.25),("a4","e","El gato se fue. El mismo verbo, con otra cabeza.",.7),
("b1","e","Esta cabeza lo trae hacia acá.",.6),("b2","e","Y esta se lo lleva.",.7),
("c1","e","Sobre ruedas, igual.",.2),("c2","f","Авто'бус прие'хал.",.25),("c3","e","El autobús llegó.",.5),("c4","f","Авто'бус уе'хал.",.25),("c5","e","Se fue. Justo cuando tú llegabas.",.7),
("d1","e","Te toca. Preguntas por Sasha, y te dicen esto. ¿Qué pasó?",.2),("d2","f","Он ушёл.",2.8),("d3","e","Se fue.",.6),
("e1","e","Una cabeza trae. La otra se lleva. Y el bus, siempre se lleva.",1.7)],[
E("a1","parque",T("Кот [при:v]шёл","a1","a3",s="el gato llegó",t=84),T("Кот [у:r]шёл","a3",s="el gato se fue",t=84),ani("gato",-70,s=1.1,x2=270,m=["a1-.6","a2.b"],a="a3",seco=1),ani("gato",270,s=1.1,x2=650,m=["a3","a4.b"],de="a3",seco=1)),
E("b1","liso",piezas([["при","hacia acá","v","b1+.2"],["шёл","","n","b1+.5"]],300,a="b2",t=74),piezas([["у","lejos","x","b2"],["шёл","","n","b2+.2"]],300,"b2",t=74),ani("gato",-70,s=1,x2=270,m=["b1","b1.b"],a="b2",seco=1),ani("gato",270,s=1,x2=640,m=["b2","b2.b+.5"],de="b2",seco=1)),
E("c1","calle",T("Авто'бус [при:v]е'хал","c2","c4",s="el autobús llegó"),T("Авто'бус [у:r]е'хал","c4",s="el autobús se fue"),obj("bus",-170,772,1.2,x2=310,m=["c1","c2.b"],a="c4",seco=1),obj("bus",310,772,1.2,x2=760,m=["c4","c4+1.6"],de="c4",seco=1),ani("gato",70,s=.9,de="c5",emo="triste")),
E("d1","cuarto2",TT("d2"),T("Он [у:r]шёл","d2",t=88),reto([["llegó","","v"],["se fue","","r"]],1,"d2.b","d3",y=345,de="d2"),ani("gata",150,s=1.05,habla=["d2"]),obj("puerta",410,680,1.3,seco=1)),
E("e1","calle",obj("bus",-170,772,1.2,x2=760,m=["e1","e1.b+.6"],seco=1),ani("gato",270,s=1,emo="triste"),carta(144,310,"v",[["при-",64,2],["llega",32,50]],"e1",h=190),carta(396,310,"r",[["у-",64,2],["se va",32,50]],"e1+1",h=190))])

gram("conleche","Café con algo","с молоко́м","instrumental","A2",[
("a1","e","Café con leche.",.2),("a2","f","Ко'фе с молоко'м.",.35),("a3","e","Leche, sola, es así.",.2),("a4","f","Молоко'.",.3),("a5","e","Pero cuando acompaña, se cambia de ropa.",.7),
("b1","e","Masculinos y neutros terminan en om.",.2),("b2","f","Чай с лимо'ном.",.3),("b3","e","Té con limón.",.5),("b4","e","Y los femeninos, en oy.",.2),("b5","f","Хлеб с ры'бой.",.3),("b6","e","Pan con pescado.",.7),
("c1","e","Con la gente, y con los gatos, es igual.",.2),("c2","f","Я живу' с кото'м.",.3),("c3","e","Vivo con un gato.",.7),
("d1","e","Te toca. Pan con queso. ¿Cuál es?",2.8),("d2","f","Хлеб с сы'ром.",.3),("d3","e","Queso es masculino, así que: om.",.6),
("e1","e","Conmigo, todo sabe mejor.",1.6)],[
E("a1","cocina",T("ко'фе с молок[о'м:v]","a2","a3",s="café con leche"),T("молок[о':t]","a4",s="leche",t=84),obj("cafe",170,560,1.2,flota=1),obj("leche",370,560,1.2,"a1+.5",flota=1),ani("gato",270,s=.95,emos=[["a5","feliz"]])),
E("b1","liso",T("чай с лимо'н[ом:v]","b2","b4",s="té con limón"),T("хлеб с ры'б[ой:t]","b5",s="pan con pescado"),txt("él · ello: [-ом:v]",220,"b1+1",a="b2",t=64),txt("ella: [-ой:t]",220,"b4+.8",a="b5",t=64),obj("te",180,480,1.3,"b2","b4"),obj("limon",360,480,1.3,"b2+.5","b4"),obj("pan",180,480,1.2,"b5"),obj("pez",370,480,1.2,"b5+.5"),ani("gata",270,s=1,habla=["b2","b5"])),
E("c1","cuarto",T("Я живу' с кот[о'м:v]","c2",s="vivo con un gato"),ani("perro",400,s=1.1,habla=["c2"]),ani("gato",160,s=1.1,emo="feliz")),
E("d1","cocina",TT("d2"),T("хлеб с сы'р[ом:v]","d2",s="pan con queso"),reto([["с сы'р","","t"],["с сы'ром","","v"]],1,"d1.b","d2",y=345),obj("pan",130,560,1.1,flota=1),obj("queso",410,560,1.2,flota=1),ani("raton",270,s=1.1,emo="feliz")),
E("e1","noche",ani("gato",270,s=1.4,emo="feliz"),txt("с кот[о'м:v]",240,t=96,g=800))])

gram("cuarenta","Cuarenta no quiso","со́рок","numeros","A1",[
("a1","e","Las decenas se arman solas. Dos dieces, tres dieces.",.25),("a2","f","Два'дцать. Три'дцать.",.35),("a3","e","¿Y cuarenta? Cuarenta no quiso.",.25),("a4","f","Со'рок.",.7),
("b1","e","Una explicación muy contada: así se llamaba un atado de cuarenta pieles, para vender. Y la palabra se quedó con el número.",.8),
("c1","e","Después vuelve el orden.",.2),("c2","f","Пятьдеся'т. Шестьдеся'т. Се'мьдесят. Во'семьдесят.",.35),("c3","e","Cinco dieces, seis, siete, ocho. Hasta el noventa, que también salió raro.",.2),("c4","f","Девяно'сто.",.7),
("d1","e","Te toca. ¿Qué número es?",.2),("d2","f","Со'рок.",2.8),("d3","e","Cuarenta. El rebelde.",.6),
("e1","e","Dos rebeldes: cuarenta y noventa. Los demás, por fórmula.",1.7)],[
E("a1","bosque",piezas([["два","2","u","a1+1.6"],["дцать","10","d","a1+1.8"]],250,a="a3",t=36,x=145,sep=2),piezas([["три","3","u","a1+2.3"],["дцать","10","d","a1+2.5"]],250,a="a3",t=36,x=400,sep=2),txt("20",430,"a1+1.8","a3",x=145,t=110,g=800),txt("30",430,"a1+2.5","a3",x=400,t=110,g=800),T("[со'рок:r]","a4",s="cuarenta",t=96),txt("40",460,"a3",t=170,g=800),ani("gato",270,s=1,emos=[["a3","enojo"]])),
E("b1","mercado",T("[со'рок:r]","b1",s="¿un atado de 40 pieles?",t=96),ani("perro",270,s=1.2),txt("[40:v]",470,"b1+1.5",t=130,g=800)),
E("c1","liso",*[x for i,(a,n) in enumerate([("пять","50"),("шесть","60"),("семь","70"),("во'семь","80")]) for x in (piezas([[a,"","u"],["десят","","d"]],180+i*88,f"c2+{i*1.05:.2f}","c4",t=42,x=200,sep=2),txt(n,198+i*88,f"c2+{i*1.05:.2f}","c4",x=440,t=58,g=800))],T("[девяно'сто:r]","c4",s="noventa",t=88),txt("90",460,"c4",t=170,g=800),ani("raton",270,s=.85,habla=["c2","c4"])),
E("d1","cuarto",TT("d2"),T("[со'рок:r]","d3",s="cuarenta",t=96),reto([["14","","t"],["40","","r"],["60","","b"]],1,"d2.b","d3",y=345,t=58,de="d2"),ani("gato",270,s=1.2)),
E("e1","vino",carta(144,320,"r",[["40",90,10],["со'рок",38,66]],"e1+.7",h=220,r=-.03),carta(396,320,"v",[["90",90,10],["девяно'сто",34,66]],"e1+1.3",h=220,r=.03),ani("gato",270,s=1.15,emo="enojo"))],ir="#numeros")

gram("quiero","El verbo favorito del gato","хочу́ · хоти́м","presente","A1",[
("a1","f","Я хочу' ры'бу.",.3),("a2","e","Quiero pescado. Primera frase de todo gato.",.7),
("b1","e","Este verbo es indeciso. En singular usa una letra:",.2),("b2","f","Я хочу'. Ты хо'чешь. Он хо'чет.",.45),("b3","e","Y en plural, otra:",.2),("b4","f","Мы хоти'м. Вы хоти'те. Они' хотя'т.",.7),
("c1","e","Para sonar más amable:",.2),("c2","f","Я хоте'ла бы ко'фе.",.3),("c3","e","Quisiera un café. Si eres hombre:",.2),("c4","m","Я хоте'л бы ко'фе.",.7),
("d1","e","Te toca. Queremos dormir. ¿Cuál es?",2.8),("d2","f","Мы хоти'м спать.",.3),("d3","e","Es plural: con te.",.6),
("e1","e","Quiero, quieres, quiere. Y después, siesta.",1.6)],[
E("a1","cocina",T("Я [хочу':v] ры'бу","a1",s="quiero pescado",t=84),ani("gato",180,s=1.2,habla=["a1"],emos=[["a2","feliz"]]),obj("pez",400,600,1.2,flota=1)),
E("b1","liso",T("хо[ч:v]у' · хо'[ч:v]ешь · хо'[ч:v]ет","b2","b3",s="quiero · quieres · quiere"),T("хо[т:t]и'м · хо[т:t]и'те · хо[т:t]я'т","b4",s="queremos · quieren · quieren (ellos)"),ani("gato",270,s=1.1,a="b4",habla=["b2"]),ani("gato",110,s=.85,de="b4"),ani("gata",270,s=.9,de="b4",habla=["b4"]),ani("perro",430,s=.9,de="b4"),txt("1 → [ч:v]",400,"b2",a="b4",t=76,g=800),txt("2+ → [т:t]",400,"b4",t=76,g=800)),
E("c1","calle",T("Я хоте'л[а:v] [бы:t] ко'фе","c2","c4",s="quisiera un café (ella)"),T("Я хоте'л [бы:t] ко'фе","c4",s="quisiera un café (él)"),ani("gata",150,s=1.05,habla=["c2"]),ani("perro",400,s=1.05,habla=["c4"]),obj("cafe",275,560,1,flota=1)),
E("d1","noche",TT("d2"),T("Мы хо[т:t]и'м спать","d2",s="queremos dormir"),reto([["хо'чем","","v"],["хоти'м","","t"]],1,"d1.b","d2",y=345),ani("gato",150,s=1),ani("gata",390,s=1,habla=["d2"])),
E("e1","noche",txt("Zzz",230,t=110,g=800),ani("gato",150,812,.95,p="duerme"),ani("gata",400,812,.95,p="duerme"))])

gram("terminaste","¿Leías, o ya lo leíste?","чита́л · прочита́л","tiempo","B1",[
("a1","m","Я чита'л кни'гу.",.3),("a2","e","Estaba leyendo un libro. Quizás sigue en la página tres.",.5),("a3","m","Я прочита'л кни'гу.",.3),("a4","e","Leí el libro. Entero. Se acabó.",.7),
("b1","e","El ruso tiene parejas de verbos. Uno es la película. El otro, la foto del final.",.35),("b2","m","Де'лал. Сде'лал.",.3),("b3","e","Hacía. Hice.",.5),("b4","m","Писа'л. Написа'л.",.3),("b5","e","Escribía. Escribí.",.7),
("d1","e","Te toca. Terminaste la tarea. ¿Cuál dices?",2.8),("d2","m","Я сде'лал!",.3),("d3","e","Lo hice. Hay resultado.",.6),
("d4","e","¿Y qué hiciste toda la tarde, aunque no acabaras?",2.8),("d5","m","Я чита'л.",.3),("d6","e","Estuve leyendo. Sin resultado, pero contento.",.6),
("e1","e","Yo duermo en película. Nunca hay foto final.",1.7)],[
E("a1","cuarto2",T("Я [чита'л:t] кни'гу","a1","a3",s="estaba leyendo un libro"),T("Я [про:v]чита'л кни'гу","a3",s="leí el libro (entero)"),ani("perro",170,s=1.15,habla=["a1","a3"],emos=[["a4","feliz"]]),obj("libro",400,720,1.2),txt("pág. 3",490,"a2+1.5","a3",x=170,t=64,g=800),txt("FIN",490,"a4+.5",x=170,t=100,g=800)),
E("b1","liso",carta(144,400,"t",[["película",38,-40],["…",80,30]],"b1+1.5",h=200,a="b2"),carta(396,400,"v",[["foto final",36,-40],["✓",70,40]],"b1+2.8",h=200,a="b2"),T("де'лал  ·  [с:v]де'лал","b2","b4",s="hacía · hice"),T("писа'л  ·  [на:v]писа'л","b4",s="escribía · escribí"),ani("perro",270,s=1.1,habla=["b2","b4"])),
E("d1","cuarto2",TT("d2"),T("Я [с:v]де'лал!","d2",s="¡lo hice!",t=84),reto([["де'лал","","t"],["сде'лал","","v"]],1,"d1.b","d2",y=345),ani("perro",270,s=1.15,habla=["d2"],emos=[["d2.b","feliz"]])),
E("d4","parque",txt("Otra más",190,a="d5",t=84,g=800),T("Я [чита'л:t]","d5",s="estuve leyendo",t=84),reto([["чита'л","","t"],["прочита'л","","v"]],0,"d4.b","d5",y=345,t=38),ani("perro",170,s=1.1,habla=["d5"],emos=[["d6","feliz"]]),obj("libro",390,730,1.1)),
E("e1","noche",ani("gato",270,812,1.45,p="duerme"),txt("Zzz",230,t=110,g=800))])
cortos2.CORTOS2=_antes
