"""Cortos hechos con el estudio (web/estudio_cortos.js). Aquí todo es guion: voces, decorados y cuándo aparece cada cosa.
Línea: (clave, voz, texto, pausa). Escena: E(desde, decorado, elementos...). Los tiempos se dan con la clave: "b2", "b2+.5" o "b2.b" (fin)."""
CORTOS2=[]
def corto(id,t,d,tema,nivel,lineas,esc,ir=None):
    c={"id":id,"t":t,"d":d,"tema":tema,"nivel":nivel,"lineas":lineas,"esc":esc}
    if ir: c["ir"]=ir
    CORTOS2.append(c)
E=lambda d,f,*e:{"d":d,"f":f,"e":[x for x in e]}
def tira(tx,de=None,a=None,s=None,**k): return dict(q="tira",tx=tx,**({"de":de} if de else {}),**({"a":a} if a else {}),**({"s":s} if s else {}),**k)
def txt(tx,y,de=None,a=None,**k): return dict(q="txt",tx=tx,y=y,**({"de":de} if de else {}),**({"a":a} if a else {}),**k)
def ani(k,x,y=806,s=1,**o): return dict(q="ani",k=k,x=x,y=y,s=s,**o)
def obj(k,x,y,s=1,de=None,a=None,**o): return dict(q="obj",k=k,x=x,y=y,s=s,**({"de":de} if de else {}),**({"a":a} if a else {}),**o)
def carta(x,y,c,l,de=None,**o): return dict(q="carta",x=x,y=y,c=c,l=l,**({"de":de} if de else {}),**o)
def reto(op,ok,p,r,**o): return dict(q="reto",op=op,ok=ok,p=p,r=r,**o)
def piezas(l,y,de=None,a=None,**o): return dict(q="piezas",l=l,y=y,**({"de":de} if de else {}),**({"a":a} if a else {}),**o)
tacha=lambda x,y,de,w=90,**o:dict(q="tacha",x=x,y=y,de=de,w=w,**o)

corto("gusta","El café me gusta a mí","Мне нра́вится","gustar","A1",[
("a1","e","Los que hablan inglés sufren con esta frase. Tú, no.",.35),
("a2","f","Мне нра'вится ко'фе.",.35),
("a3","e","A mí me gusta el café. La misma idea, y en el mismo orden que en español.",.6),
("b1","e","La primera palabra dice a quién. La segunda, que gusta.",.4),
("b2","e","Para cambiar de persona, cambia solo la primera.",.3),
("b3","f","Тебе' нра'вится ко'фе.",.55),
("b4","f","Ему' нра'вится ко'фе.",.55),
("b5","f","Ей нра'вится ко'фе.",.7),
("c1","e","Y si te gustan varias cosas, también como en español: cambia el verbo.",.3),
("c2","f","Мне нра'вится коро'бка.",.45),
("c3","f","Мне нра'вятся коро'бки.",.7),
("d1","e","Te toca. A ella le gusta la caja. ¿Con cuál empiezas?",2.8),
("d2","f","Ей нра'вится коро'бка.",.3),
("d3","e","A ella. La otra es ella, a secas.",.6),
("e1","e","Piensa en español, y por una vez, aciertas.",1.5)],[
E("a1","cocina",ani("gato",270,s=1.25,emos=[["a2","feliz"]],habla=["a2"]),txt("Esta es fácil",210,a="a2",t=72,g=800),tira("[Мне:v] [нра'вится:t] ко'фе","a2",s="a mí me gusta el café",t=56),obj("cafe",430,620,.95,"a2+.6",flota=1)),
E("b1","liso",piezas([["Мне","a mí","v","b1"],["нра'вится","gusta","t","b1+1.7"],["ко'фе","el café","n","b1+2.6"]],230,a="b2",t=44),tira("[Мне:v] нра'вится ко'фе","b2","b3",s="a mí",t=56),tira("[Тебе':v] нра'вится ко'фе","b3","b4",s="a ti",t=56),tira("[Ему':v] нра'вится ко'фе","b4","b5",s="a él",t=56),tira("[Ей:v] нра'вится ко'фе","b5",s="a ella",t=56),
 ani("gato",150,s=.92,a="b4",seco=1),ani("perro",390,s=.98,de="b3",habla=["b3"]),ani("oso",150,s=1.02,de="b4"),ani("gata",390,s=.94,de="b5",a=None) if False else ani("gata",270,y=812,s=.94,de="b5"),obj("cafe",270,520,1.05,flota=1)),
E("c1","cuarto2",ani("gato",130,s=.95,emos=[["c3","feliz"]]),tira("Мне нра'в[ит:t]ся коро'бка","c2","c3",s="me gusta la caja",t=50),tira("Мне нра'в[ят:v]ся коро'бки","c3",s="me gustan las cajas",t=50),obj("caja",380,770,1.2),obj("caja",440,660,1,"c3"),obj("caja",330,668,.95,"c3+.2"),obj("caja",392,576,.9,"c3+.4")),
E("d1","vino",txt("Te toca",190,a="d2",t=84,g=800),tira("[Ей:v] нра'вится коро'бка","d2",s="a ella le gusta la caja",t=52),reto([["Ей","","v"],["Она'","","t"]],0,"d1.b","d2",y=340),ani("gata",200,s=1.05,emos=[["d2","feliz"]]),obj("caja",410,760,1.2)),
E("e1","cocina",carta(270,300,"v",[["Мне",96,10],["a mí",44,78]],w=270,h=240,r=-.03),ani("gato",270,812,1.2,emo="feliz"),obj("cafe",440,640,.9,flota=1))])

corto("quince","¿Quince o cincuenta?","15 · 50","genitivo","A1",[
("a1","e","Dos números que suenan casi igual. Confundirlos sale caro.",.35),
("a2","f","Пятна'дцать.",.35),("a3","f","Пятьдеся'т.",.4),
("a4","e","Quince. Cincuenta.",.6),
("b1","e","No te fijes en el principio. Espera la cola.",.4),
("b2","f","Пятна'дцать.",.2),
("b3","e","Esta cola significa: sobre diez. Cinco sobre diez, quince.",.5),
("b4","f","Пятьдеся'т.",.2),
("b5","e","Esta otra significa: dieces. Cinco dieces, cincuenta.",.6),
("c1","e","Y funciona igual con los demás.",.25),
("c2","f","Шестна'дцать.",.45),("c3","f","Шестьдеся'т.",.7),
("d1","e","Te toca. El gato quiere pescado. ¿Cuánto le piden?",.3),
("d2","f","Пятьдеся'т рубле'й.",2.8),
("d3","e","Cincuenta. Cinco dieces.",.6),
("d4","e","¿Y ahora?",.2),
("d5","f","Семна'дцать рубле'й.",2.8),
("d6","e","Diecisiete. Siete sobre diez.",.7),
("e1","e","Escucha la cola, y nadie te cobra de más.",1.5)],[
E("a1","vino",txt("¿15 o 50?",230,a="a2",t=100,g=800),tira("пят[на'дцать:v]","a2","a3",t=74),tira("пять[деся'т:t]","a3",t=74),carta(150,430,"v",[["15",110,38]],"a4",w=200,h=180),carta(390,430,"t",[["50",110,38]],"a4+.9",w=200,h=180),ani("gato",270,s=1.15,emos=[["a3","triste"]])),
E("b1","liso",txt("Espera la cola",210,a="b2",t=66,g=800),tira("пят[на'дцать:v]","b2","b4",t=74),piezas([["пят","5","u","b3+.1"],["на","sobre","n","b3+1.1"],["дцать","10","d","b3+1.6"]],400,"b3","b4",t=58),txt("15",590,"b3+2.7","b4",t=120,g=800),tira("пять[деся'т:t]","b4",t=74),piezas([["пять","5","u","b5+.1"],["десят","dieces","d","b5+1.2"]],400,"b5",t=58),txt("50",590,"b5+2.4",t=120,g=800),ani("gato",270,s=.9)),
E("c1","bosque",tira("шест[на'дцать:v]","c2","c3",s="16: seis sobre diez",t=66),tira("шесть[деся'т:t]","c3",s="60: seis dieces",t=66),carta(150,470,"v",[["16",110,38]],"c2+.3",w=200,h=180),carta(390,470,"t",[["60",110,38]],"c3+.3",w=200,h=180),ani("gato",160,s=.95),ani("raton",390,s=.8,habla=["c2","c3"])),
E("d1","cocina",txt("Te toca",200,a="d2",t=84,g=800),tira("??? рубле'й","d2","d3",t=64),tira("[Пятьдеся'т:t] рубле'й","d3",t=54),reto([["15","","v"],["50","","t"]],1,"d2.b","d3",y=350,t=58,de="d2"),ani("gato",140,s=.95,emos=[["d3","triste"]]),ani("oso",400,s=1.05,habla=["d2"]),obj("pez",270,610,1,flota=1)),
E("d4","cocina",txt("Otra más",200,a="d5",t=84,g=800),tira("??? рубле'й","d5","d6",t=64),tira("[Семна'дцать:v] рубле'й","d6",t=50),reto([["17","","v"],["70","","t"]],0,"d5.b","d6",y=350,t=58,de="d5"),ani("gato",140,s=.95,emos=[["d6","feliz"]]),ani("oso",400,s=1.05,habla=["d5"]),obj("pez",270,610,1,flota=1)),
E("e1","noche",carta(144,320,"v",[["-на'дцать",42,-10],["sobre diez",30,40]],"e1",r=-.03),carta(396,320,"t",[["-деся'т",50,-10],["dieces",30,40]],"e1+.35",r=.03),ani("gato",250,812,1.15,emo="feliz"),obj("pez",430,740,1))],ir="#numeros/c")

corto("nohay","Aquí no hay gato","кот · нет кота́","genitivo","A2",[
("a1","e","Aquí hay un gato.",.2),("a2","f","Здесь кот.",.5),
("a3","e","Y ahora, no hay gato.",.2),("a4","f","Здесь нет кота'.",.4),
("a5","e","¿Lo oíste? El gato se fue, y su palabra cambió.",.6),
("b1","e","En ruso, cuando algo falta, se le cambia el final.",.35),
("b2","f","Кот. Нет кота'.",.35),
("b3","e","Si acaba en consonante, le pones una a.",.25),
("b4","f","Хлеб. Нет хле'ба.",.7),
("c1","e","Si acaba en a, la cambias por esta letra.",.3),
("c2","f","Ры'ба. Нет ры'бы.",.5),("c3","f","Вода'. Нет воды'.",.7),
("d1","e","Te toca. Esto es una lámpara.",.2),("d2","f","Ла'мпа.",.3),
("d3","e","¿Y si no hay?",2.8),("d4","f","Нет ла'мпы.",.3),
("d5","e","Acababa en a, así que cambia de letra.",.6),
("e1","e","Si está, normal. Si falta, cambia.",.4),("e2","f","О, кот!",.3),
("e3","e","Y si vuelve, la palabra también.",1.5)],[
E("a1","cuarto2",ani("gato",230,s=1.25,a="a3+.5",seco=1),tira("Здесь кот","a2","a4",s="aquí hay un gato",t=66),tira("Здесь нет кот[а':v]","a4",s="aquí no hay gato",t=60),obj("duda",240,680,1,"a3+.9")),
E("b1","liso",tira("[нет:r] = no hay","b1+.6","b2",t=62),tira("кот  ·  нет кот[а':v]","b2","b4",t=56),tira("хлеб  ·  нет хле'б[а:v]","b4",t=54),obj("pan",270,520,1.5,"b4"),tacha(270,520,"b4+1",170),ani("gato",270,s=1.1,de="b2",a="b4"),tacha(270,690,"b2+.9",200,a="b4"),txt("+ [а:v]",420,"b3+1.3","b4",t=90)),
E("c1","bosque",txt("[а:t]  →  [ы:v]",230,"c1+.8","c2",t=110),tira("ры'б[а:t]  ·  нет ры'б[ы:v]","c2","c3",t=52),tira("вод[а':t]  ·  нет вод[ы':v]","c3",t=52),obj("pez",270,480,1.7,"c2","c3"),tacha(270,480,"c2+1",190,a="c3"),obj("compota",270,480,0.01,"c3") if False else txt("H₂O",520,"c3",t=120,g=800),tacha(270,484,"c3+1",190),ani("gato",270,s=.95,emos=[["c2+1","triste"]])),
E("d1","cuarto",txt("Te toca",190,a="d2",t=84,g=800),tira("ла'мпа","d2","d4",s="lámpara",t=72),tira("нет ла'мп[ы:v]","d4",s="no hay lámpara",t=66),obj("lampara",380,740,1.45,a="d3"),reto([["нет ла'мпа","","v"],["нет ла'мпы","","t"]],1,"d3.b","d4",y=345,de="d3",t=34),ani("gato",170,s=1.05,emos=[["d3","triste"],["d4","feliz"]])),
E("e1","cuarto2",carta(144,300,"t",[["está",34,-70],["кот",70,20]],"e1",h=230,r=-.03),carta(396,300,"v",[["falta",34,-70],["кота'",70,20]],"e1+1.1",h=230,r=.03),ani("gato",270,812,1.25,p="cae",de="e2",seco=1,emos=[["e3","feliz"]]))])

corto("ruedas","¿Patas o ruedas?","идти́ · е́хать","movimiento","A1",[
("a1","e","En español, vas. A pie, en bus o en tren: siempre vas.",.4),
("a2","e","En ruso tienes que elegir.",.35),
("a3","f","Я иду'.",.2),("a4","e","Voy, con mis propias patas.",.5),
("a5","f","Я е'ду.",.2),("a6","e","Voy, sobre ruedas.",.7),
("b1","f","Я иду' в магази'н.",.25),("b2","e","Voy a la tienda, caminando.",.5),
("b3","f","Я е'ду в Москву'.",.25),("b4","e","Voy a Moscú. Nadie va a Moscú a pie.",.7),
("c1","e","Ahora, lo raro. El autobús, que tiene ruedas, en ruso camina.",.3),
("c2","f","Авто'бус идёт.",.3),("c3","e","No preguntes. Es así.",.7),
("d1","e","Te toca. Vas al mar, en tren. ¿Cuál usas?",2.8),
("d2","f","Я е'ду на мо'ре.",.3),("d3","e","Con ruedas: esta.",.7),
("e1","e","¿Patas, o ruedas? Pregúntatelo antes de salir.",1.5)],[
E("a1","calle",ani("gato",-70,s=1,x2=610,m=["a1","a1.b+.3"],paso=0),txt("voy",230,a="a2",t=120,g=800),tira("идти'  ·  е'хать","a2",t=66)),
E("a3","calle",tira("Я [иду':v]","a3",s="voy, a pie",t=78),ani("gato",90,s=1.2,x2=430,m=["a3","a4.b+.4"],emo="feliz")),
E("a5","carretera",tira("Я [е'ду:t]","a5",s="voy, en algo",t=78),obj("bus",270,772,1.6,seco=1),ani("gato",262,y=790,s=.62,seco=1) if False else txt("",0)),
E("b1","calle",tira("Я [иду':v] в магази'н","b1",s="voy a la tienda",t=56),obj("tienda",400,690,1.12,seco=1),ani("gato",0,s=1,x2=250,m=["b1","b2.b+.2"],mochila=1)),
E("b3","via",tira("Я [е'ду:t] в Москву'","b3",s="voy a Moscú",t=58),obj("tren",300,772,1.05,seco=1)),
E("c1","carretera",txt("¿Camina?",210,"c1+2.2","c2",t=84,g=800),tira("Авто'бус [идёт:v]","c2",s="el autobús viene (camina)",t=60),obj("bus",-160,772,1.35,x2=300,m=["c1","c1.b"],seco=1),ani("gato",440,s=.8,de="c3",emo="enojo") if False else obj("duda",430,560,1,"c3")),
E("d1","via",txt("Te toca",180,a="d2",t=84,g=800),tira("Я [е'ду:t] на мо'ре","d2",s="voy al mar",t=60),reto([["иду'","patas","v"],["е'ду","ruedas","t"]],1,"d1.b","d2",y=345),obj("tren",300,772,1.05,seco=1)),
E("e1","noche",carta(144,310,"v",[["иду'",80,0],["patas",34,62]],"e1",r=-.03),carta(396,310,"t",[["е'ду",80,0],["ruedas",34,62]],"e1+.6",r=.03),ani("gato",180,812,1.05),obj("bus",400,778,.85))])

corto("final","Mira cómo termina","мой, моя́, моё","concordancia","A1",[
("a1","e","¿La mesa, o el mesa? En español lo aprendiste de memoria. En ruso, casi siempre se ve.",.5),
("b1","e","¿Acaba en consonante? Masculino.",.25),("b2","f","Мой дом.",.6),
("b3","e","¿Acaba en a? Femenino.",.25),("b4","f","Моя' ры'ба.",.6),
("b5","e","¿Acaba en o? Aquí hay un tercero: neutro.",.25),("b6","f","Моё молоко'.",.7),
("c1","e","Mi casa, mi pescado, mi leche. Tres maneras de decir mi, y un gato muy egoísta.",.6),
("d1","e","Te toca. Esto es una ventana.",.2),("d2","f","Окно'.",.25),("d3","e","¿Cómo dices: mi ventana?",2.8),
("d4","f","Моё окно'.",.3),("d5","e","Acaba en o. Neutro.",.6),
("e1","e","Y hay un rebelde. Papá acaba en a, pero es él.",.25),("e2","f","Мой па'па.",.6),
("f1","e","Mira el final. Y con papá, no discutas.",1.5)],[
E("a1","vino",txt("¿él o ella?",220,t=84,g=800,a="a1.b+.2"),ani("gato",270,s=1.25,emo="")),
E("b1","liso",tira("[мой:b] дом","b2","b4",s="mi casa",t=72),tira("[моя':v] ры'б[а:v]","b4","b6",s="mi pescado",t=72),tira("[моё:t] молок[о':t]","b6",s="mi leche",t=66),
 txt("consonante",210,"b1+.6","b2",t=56),txt("-[а:v]",230,"b3+.5","b4",t=110),txt("-[о:t]",230,"b5+.5","b6",t=110),
 obj("casa",100,480,1.15,"b1+.5"),obj("pez",270,480,1.15,"b3+.4"),obj("leche",440,480,1.15,"b5+.4"),ani("gato",270,s=1,habla=["b2","b4","b6"])),
E("c1","cocina",carta(100,300,"#9cc4ff",[["мой",58,-8],["él",30,46]],"c1",w=154,h=190),carta(270,300,"v",[["моя'",58,-8],["ella",30,46]],"c1+.7",w=154,h=190),carta(440,300,"t",[["моё",58,-8],["neutro",30,46]],"c1+1.5",w=154,h=190),ani("gato",270,812,1.25,emos=[["c1+3.4","enojo"]]),obj("pez",440,740,.9),obj("leche",110,740,1)),
E("d1","bosque",txt("Te toca",190,a="d2",t=84,g=800),tira("окн[о':t]","d2","d4",s="ventana",t=78),tira("[моё:t] окн[о':t]","d4",s="mi ventana",t=72),reto([["мой","","b"],["моя'","","v"],["моё","","t"]],2,"d3.b","d4",y=345,de="d3"),obj("ventana",390,690,1.5),ani("gato",180,s=1.05,emos=[["d4","feliz"]])),
E("e1","cuarto2",tira("[мой:b] па'п[а:v]","e2",s="mi papá",t=72),txt("папá",200,a="e2",t=10) if False else txt("El rebelde",210,a="e2",t=80,g=800),ani("oso",350,s=1.35),ani("oso",150,s=.7,habla=["e2"],emo="feliz")),
E("f1","noche",txt("Mira el final",250,t=74,g=800),ani("gato",170,812,1.05),ani("oso",390,812,1.2,emo="enojo"))])

corto("pasado","El pasado más fácil","спал · спала́","tiempo","A1",[
("a1","e","Dormí, dormiste, durmió, dormimos. En ruso te ahorras casi todo eso.",.4),
("a2","f","Я спал.",.35),("a3","f","Ты спал.",.35),("a4","f","Он спал.",.35),
("a5","e","Yo dormí, tú dormiste, él durmió. La misma palabra tres veces.",.6),
("b1","e","Solo cambia según quién seas. Si es ella, lleva una a.",.25),("b2","f","Она' спала'.",.55),
("b3","e","Y si son varios, lleva una i.",.25),("b4","f","Они' спа'ли.",.7),
("c1","e","¿Cómo se hace? Quitas el final del verbo, y pones una ele.",.3),
("c2","f","Чита'ть.",.35),("c3","f","Чита'л.",.7),
("d1","e","Te toca. Ella quiere decir: yo leí. ¿Cuál usa?",2.8),
("d2","f","Я чита'ла.",.3),("d3","e","Es ella, así que lleva a.",.6),
("e1","e","Él, nada. Ella, a. Varios, i.",.4),("e2","e","Y ahora, a practicar el verbo dormir.",1.8)],[
E("a1","noche",ani("gato",270,s=1.35,p="duerme"),txt("dormí, dormiste…",210,a="a2",t=56),tira("Я [спал:t]","a2","a3",s="yo dormí",t=74),tira("Ты [спал:t]","a3","a4",s="tú dormiste",t=74),tira("Он [спал:t]","a4",s="él durmió",t=74)),
E("b1","noche",tira("Она' спал[а':v]","b2","b4",s="ella durmió",t=70),tira("Они' спа'л[и:r]","b4",s="ellos durmieron",t=70),txt("ella: + [а:v]",215,"b1+2","b2",t=70),ani("gata",270,s=1.25,p="duerme",a="b3"),ani("gato",150,s=.95,p="duerme",de="b3"),ani("gata",400,s=.95,p="duerme",de="b3+.2")),
E("c1","liso",piezas([["чита'","","n","c1+.3"],["ть","","x","c1+.5"]],300,a="c3",t=74),piezas([["чита'","","n","c3"],["л","","t","c3+.15"]],300,"c3",t=74),txt("leer",420,"c2","c3",t=40,g=500),txt("leía, leyó",420,"c3",t=40,g=500),obj("libro",270,560,1.2,flota=1),ani("gato",270,s=.85)),
E("d1","cuarto2",txt("Te toca",190,a="d2",t=84,g=800),tira("Я чита'л[а:v]","d2",s="yo leí (dice ella)",t=68),reto([["чита'л","","t"],["чита'ла","","v"]],1,"d1.b","d2",y=345),ani("gata",200,s=1.15,habla=["d2"],emos=[["d2.b","feliz"]]),obj("libro",400,730,1.15)),
E("e1","noche",carta(100,300,"t",[["спал",50,-8],["él",30,46]],"e1",w=158,h=190),carta(270,300,"v",[["спала'",46,-8],["ella",30,46]],"e1+.9",w=158,h=190),carta(440,300,"r",[["спа'ли",46,-8],["varios",30,46]],"e1+1.8",w=158,h=190),ani("gato",270,812,1.35,p="duerme",de="e2",seco=1),ani("gato",270,812,1.1,a="e2"))])

corto("tengo","En ruso no tienes nada","У меня́ есть","gustar","A1",[
("a1","e","En ruso casi nadie dice tengo. Dicen algo más raro.",.35),
("a2","f","У меня' есть ры'ба.",.3),
("a3","e","Palabra por palabra: junto a mí hay pescado. O sea: tengo un pescado.",.6),
("b1","e","Para cambiar de persona, toca solo el principio.",.3),
("b2","f","У тебя' есть ры'ба.",.5),("b3","f","У него' есть ры'ба.",.5),("b4","f","У неё есть ры'ба.",.7),
("c1","e","Y para preguntar, no cambies nada. Solo sube la voz.",.3),
("c2","m","У вас есть ко'фе?",.3),
("c3","e","¿Tienen café? Con esta frase sobrevives en cualquier tienda.",.7),
("d1","e","Te toca. ¿Cómo dices: tengo un gato?",3),
("d2","f","У меня' есть кот.",.3),
("d3","e","Cuidado con la otra. Quiere decir: yo soy un gato.",.4),
("d4","e","Y eso solo puedo decirlo yo.",1.6)],[
E("a1","cocina",txt("[tengo:g]",220,a="a2",t=100,g=800),tacha(270,186,"a1+1.6",150,a="a2"),tira("[У меня':v] есть ры'ба","a2",s="tengo un pescado",t=56),piezas([["У меня'","junto a mí","v","a3+1.2"],["есть","hay","t","a3+1.9"],["ры'ба","pescado","n","a3+2.3"]],400,"a3+1.1",t=38),ani("gato",200,s=1.15,habla=["a2"],emos=[["a3+3","feliz"]]),obj("pez",400,740,1.25,"a2+.8")),
E("b1","liso",tira("[У меня':v] есть ры'ба","b1","b2",s="yo tengo",t=56),tira("[У тебя':v] есть ры'ба","b2","b3",s="tú tienes",t=56),tira("[У него':v] есть ры'ба","b3","b4",s="él tiene",t=56),tira("[У неё:v] есть ры'ба","b4",s="ella tiene",t=56),ani("gato",100,s=.72,seco=1),ani("perro",213,s=.72,seco=1),ani("oso",327,s=.76,seco=1),ani("gata",440,s=.72,seco=1),
 dict(q="obj",k="pez",x=100,y=560,s=.95,x2=213,m=["b2-.25","b2+.15"],a="b3-.25",seco=1),dict(q="obj",k="pez",x=213,y=560,s=.95,x2=327,m=["b3-.25","b3+.15"],de="b3-.25",a="b4-.25",seco=1),dict(q="obj",k="pez",x=327,y=560,s=.95,x2=440,m=["b4-.25","b4+.15"],de="b4-.25",seco=1)),
E("c1","calle",tira("[У вас:v] есть ко'фе?","c2",s="¿tienen café?",t=58),txt("↗",250,"c1+2.1","c2",t=130),obj("tienda",370,694,1.2,seco=1),ani("perro",130,s=.98,habla=["c2"],seco=1),obj("cafe",130,530,.8,"c3",flota=1)),
E("d1","cuarto",txt("Te toca",190,a="d2",t=84,g=800),tira("[У меня':v] есть кот","d2",s="tengo un gato",t=62),reto([["У меня' есть кот","","v"],["Я кот","","t"]],0,"d1.b","d2",y=345,t=36),ani("perro",160,s=1,a="d4",habla=["d2"]),ani("gato",380,s=1,a="d4"),ani("gato",270,812,1.5,de="d4",habla=["d4"],saluda=1))])

corto("sobrediez","Once es uno sobre diez","11 – 19","genitivo","A1",[
("a1","e","Del once al diecinueve no memorices nada.",.3),
("a2","e","Toma un número, y ponlo sobre diez.",.3),
("a3","f","Три, на, де'сять.",.4),("a4","f","Трина'дцать.",.3),
("a5","e","Tres sobre diez: trece. La palabra diez, de tanto usarla, se gastó.",.6),
("b1","e","Siete sobre diez.",.2),("b2","f","Семна'дцать.",.5),
("b3","e","Nueve sobre diez.",.2),("b4","f","Девятна'дцать.",.7),
("c1","e","Solo hay dos detalles. En el doce, el dos va en femenino.",.25),("c2","f","Двена'дцать.",.5),
("c3","e","Y en el catorce, el cuatro pierde la última letra.",.25),("c4","f","Четы'рнадцать.",.7),
("d1","e","Te toca. ¿Qué número es?",.2),("d2","f","Восемна'дцать.",2.8),
("d3","e","Ocho sobre diez: dieciocho.",.6),
("e1","e","Nueve números gratis. De nada.",1.5)],[
E("a1","bosque",txt("11 – 19",230,a="a2",t=110,g=800),txt("3",470,"a2","a3",t=170,g=800),txt("10",660,"a2+1.2","a3",t=170,g=800),piezas([["три","3","u","a3"],["на","sobre","n","a3+.55"],["де'сять","10","d","a3+1"]],300,"a3","a4",t=52),piezas([["три","3","u"],["на'","sobre","n"],["дцать","10","d"]],300,"a4",t=60,sep=2),txt("13",560,"a5+.9",t=150,g=800),ani("gato",270,s=.85)),
E("b1","liso",piezas([["сем","7","u","b1"],["на'","sobre","n","b1+.5"],["дцать","10","d","b1+.9"]],270,a="b3",t=60,sep=2),txt("17",480,"b2",a="b3",t=150,g=800),piezas([["девят","9","u","b3"],["на'","sobre","n","b3+.5"],["дцать","10","d","b3+.9"]],270,"b3",t=56,sep=2),txt("19",480,"b4",t=150,g=800),ani("raton",270,s=1,habla=["b2","b4"])),
E("c1","vino",txt("2 detalles",220,a="c1+1.6",t=80,g=800),piezas([["две","2","x","c1+1.7"],["на'","sobre","n","c1+1.9"],["дцать","10","d","c1+2.1"]],270,"c1+1.6","c3",t=60,sep=2),txt("12",480,"c2","c3",t=150,g=800),piezas([["четы'р[ ]".replace("[ ]",""),"4","x","c3+.6"],["на","sobre","n","c3+.8"],["дцать","10","d","c3+1"]],270,"c3+.5",t=54,sep=2),txt("четы'р[е:r]",400,"c3+1","c4",t=50),txt("14",480,"c4",t=150,g=800),ani("gato",270,s=.95)),
E("d1","cuarto",txt("Te toca",190,a="d2",t=84,g=800),tira("восем[на'дцать:v]","d3",t=62),reto([["18","","v"],["80","","t"],["8","","b"]],0,"d2.b","d3",y=345,t=58,de="d2"),ani("gato",190,s=1.05,emos=[["d3","feliz"]]),ani("raton",400,s=.85,habla=["d2"])),
E("e1","bosque",piezas([["1–9","","u"],["на","sobre","n"],["дцать","10","d"]],280,t=60,sep=2),ani("gato",270,812,1.3,emo="feliz",saluda=1))],ir="#numeros/b")

corto("ser","El verbo que no está","Я до́ма","lugar","A1",[
("a1","e","¿Ser, o estar? El dolor de cabeza de todo el que aprende español.",.4),
("a2","e","En ruso, en presente, ninguno de los dos.",.35),
("a3","f","Я кот.",.25),("a4","e","Yo, gato. Soy un gato.",.5),
("a5","f","Я до'ма.",.25),("a6","e","Yo, en casa. Estoy en casa.",.7),
("b1","f","Э'то молоко'.",.25),("b2","e","Esto, leche. Esto es leche.",.5),
("b3","f","Где молоко'?",.25),("b4","e","¿Dónde, la leche? ¿Dónde está?",.7),
("c1","e","Pero en pasado, vuelve.",.2),("c2","f","Я был до'ма.",.25),("c3","e","Estaba en casa.",.5),
("c4","e","Y en futuro, también.",.2),("c5","f","Я бу'ду до'ма.",.25),("c6","e","Estaré en casa.",.7),
("d1","e","Te toca. ¿Cómo dices: ella está en casa?",2.8),
("d2","f","Она' до'ма.",.3),("d3","e","Ella, en casa. Y ya.",.6),
("e1","e","Menos palabras. Más siesta.",1.6)],[
E("a1","vino",txt("ser",230,a="a2+1.6",t=110,g=800,x=150),txt("estar",230,a="a2+1.6",t=110,g=800,x=385),tacha(150,194,"a2+.7",110,a="a2+1.6"),tacha(385,194,"a2+1",130,a="a2+1.6"),ani("gato",270,s=1.25)),
E("a3","cuarto",tira("Я [·:g] кот","a3","a5",s="yo (soy) gato",t=78),tira("Я [·:g] до'ма","a5",s="yo (estoy) en casa",t=78),ani("gato",300,s=1.25,habla=["a3","a5"],seco=1)),
E("b1","cocina",tira("Э'то [·:g] молоко'","b1","b3",s="esto (es) leche",t=66),tira("Где [·:g] молоко'?","b3",s="¿dónde (está) la leche?",t=66),obj("leche",400,730,1.35,a="b3"),ani("gato",200,s=1.15,habla=["b1","b3"],emos=[["b3","triste"]],seco=1),obj("duda",400,700,1.1,"b3+.5")),
E("c1","noche",txt("ayer",220,a="c2",t=90,g=800),tira("Я [был:v] до'ма","c2","c4",s="yo estaba en casa",t=66),txt("mañana",220,"c4","c5",t=90,g=800),tira("Я [бу'ду:t] до'ма","c5",s="yo estaré en casa",t=66),obj("casa",390,720,1.9),ani("gato",160,s=1,habla=["c2","c5"])),
E("d1","cuarto2",txt("Te toca",190,a="d2",t=84,g=800),tira("Она' [·:g] до'ма","d2",s="ella (está) en casa",t=72),reto([["Она' до'ма","","v"],["Она' есть до'ма","","t"]],0,"d1.b","d2",y=345,t=34),ani("gata",270,s=1.25,emos=[["d2","feliz"]])),
E("e1","noche",txt("Zzz",230,t=110,g=800),ani("gato",270,812,1.45,p="duerme"))])

corto("falsos","Palabras que te engañan","магази́н, фами́лия…","concordancia","A1",[
("a1","e","Estas palabras rusas parecen español. Y te están mintiendo.",.4),
("b1","f","Магази'н.",.2),("b2","e","¿Un magacín, una revista? No. Es una tienda.",.6),
("b3","f","Фами'лия.",.2),("b4","e","¿La familia? No. Es el apellido.",.35),
("b5","f","Кака'я у вас фами'лия?",.3),("b6","e","Si te lo preguntan, no respondas: mamá, papá y dos hermanos.",.7),
("c1","f","Гимна'зия.",.2),("c2","e","¿Un gimnasio? No. Es una escuela.",.6),
("c3","f","Компо'т.",.2),("c4","e","¿Compota? Casi. Es una bebida de fruta.",.7),
("d1","e","Otras sí dicen la verdad.",.25),("d2","f","Ко'фе. Шокола'д. Музе'й.",.7),
("e1","e","Te toca. ¿A dónde voy?",.2),("e2","f","Я иду' в магази'н.",2.8),
("e3","e","A la tienda. A comprar pescado.",.6),
("f1","e","Falsos amigos. Pero amigos.",1.5)],[
E("a1","vino",txt("Mentirosas",220,t=88,g=800),ani("gato",270,s=1.25,emo="enojo")),
E("b1","cuarto2",tira("магази'н","b1",s="tienda",t=78),obj("revista",150,470,1.35,"b2"),tacha(150,470,"b2+2.2",150),obj("tienda",380,480,1,"b2+2.7"),ani("gato",270,s=.95)),
E("b3","cuarto",tira("фами'лия","b3","b5",s="apellido",t=78),tira("Кака'я у вас фами'лия?","b5",s="¿cuál es su apellido?",t=46),obj("familia",140,480,1.35,"b4"),tacha(140,480,"b4+1",170),obj("carnet",400,480,1.35,"b4+1.5"),ani("gato",160,s=.9,emos=[["b6","feliz"]]),ani("perro",390,s=.95,habla=["b5"])),
E("c1","liso",tira("гимна'зия","c1","c3",s="escuela secundaria",t=74),obj("pesa",140,480,1.35,"c2","c3"),tacha(140,480,"c2+1.1",150,a="c3"),obj("escuelita",390,480,1.1,"c2+1.6","c3"),tira("компо'т","c3",s="bebida de fruta cocida",t=78),obj("compota",270,500,1.9,"c3"),ani("gato",270,s=.95,emos=[["c4+1","feliz"]])),
E("d1","bosque",txt("Las sinceras",220,a="d2",t=76,g=800),tira("ко'фе","d2","d2+.95",t=72),tira("шокола'д","d2+.95","d2+1.95",t=72),tira("музе'й","d2+1.95",t=72),obj("cafe",100,490,1.2,"d2"),obj("chocolate",270,490,1.15,"d2+.95"),obj("museo",440,490,1.15,"d2+1.95"),ani("gato",270,s=1,emo="feliz")),
E("e1","calle",txt("Te toca",180,a="e2",t=84,g=800),tira("Я иду' в магази'н","e2",t=56),dict(q="reto",op=[["tienda","","v"],["revistas","","t"]],ok=0,p="e2.b",r="e3",y=345,de="e2"),ani("gato",60,s=1,x2=190,m=["e2","e3"],habla=["e2"]),obj("tienda",410,700,1.05,seco=1,de="e3")),
E("f1","cuarto2",txt("Falsos amigos",230,t=72,g=800),ani("gato",170,812,1.1,emo="feliz"),ani("perro",390,812,1.1,emo="feliz",saluda=1))],ir="#palabras")
