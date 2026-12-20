"""Historias: un minuto en ruso con los mismos cinco vecinos. La traducción sale cuando la frase ya terminó.
S(decorado, "gato@150 perro@390:triste", (quién, ruso, español)...)  quién: n (narradora), gato, gata, perro, oso, raton, abuela."""
import re
import cortos2
from cortos2 import corto, E, txt, ani, obj, reto
from cortos3 import TT
from cortos4 import mueve
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS8=[]
VOZ={"n":"f","gato":"m","gata":"f","perro":"m","oso":"m","raton":"f","abuela":"f"}
def S(f,p,*l,mas=(),cascos=0): return f,p,l,mas,cascos
zz=lambda k,x=270,s=1.2,**o:ani(k,x,812,s,p="duerme",**o)
def hist(id,es,ru,nivel,escenas,preg,ops,ok,exp,fin):
    L=[("a1","e","Historia: "+es+(" " if es[-1] in "?!" else ". ")+"Escucha, y al final te pregunto.",.5)]
    X=[E("a1","vino",txt(ru,300,t=88 if len(ru)<14 else 66,g=800),txt(es,370,"a1+.5",t=30,g=600),ani("gato",270,s=1.15,emo="feliz"))]
    def escena(q,sc):
        f,p,l,mas,ca=sc; els=[]; ks=[]
        for i,(w,r,e) in enumerate(l):
            c=f"{q}{i+1}"; L.append((c,VOZ[w],r.replace("[","").replace("]",""),1.35,w,e)); ks.append((c,w,r,e))
        for j,(c,w,r,e) in enumerate(ks):
            els.append(dict(q="tira",tx=r,de=c,s=e,sd=c+".b-.1",t=80 if len(r)<13 else 60,**({"a":ks[j+1][0]} if j+1<len(ks) else {})))
        g=[]
        for x in p.split():
            k,_,r=x.partition("@"); px,_,em=r.partition(":"); s={"oso":1.2,"raton":.8}.get(k,1.02); h=[c for c,w,_,_ in ks if w==k]
            g.append(ani(k,int(px),s=s,**({"habla":h} if h else {}),**({"emo":em} if em else {}),**({"cascos":1} if ca else {})))
        rel=lambda v:v.replace("@",q) if isinstance(v,str) else [rel(y) for y in v] if isinstance(v,(list,tuple)) else v
        X.append(E(f"{q}1",f,*[{a:rel(v) for a,v in m.items()} for m in mas],*g,*els))
    for q,sc in zip("bcdefghi",escenas): escena(q,sc)
    L.append(("p1","e","Te toca. "+preg,3)); L.append(("p2","e",exp,.8))
    X.append(E("p1",escenas[0][0] if escenas[0][0] not in("lluvia",) else "parque",txt("Te toca",190,t=84,g=800),reto([[o,"",c] for o,c in zip(ops,"vt")],ok,"p1.b","p2",y=345,t=38),ani("gato",270,s=1.2,emos=[["p2","feliz"]])))
    w,r,e=fin; escena("z",S("noche",("gato" if w in("n","abuela") else w)+"@270:feliz",fin)); L[-1]=(*L[-1][:3],2,*L[-1][4:])
    corto(id,es,ru,"lugar",nivel,L,X,ir="#leer/"+id); CORTOS8[-1]["g"]="historia"

hist("h-vecinos","Cinco vecinos","Сосе'ди","A1",[
S("calle","",("n","Э'то дом.","Esta es una casa."),("n","Здесь живу'т пять друзе'й.","Aquí viven cinco amigos."),mas=[obj("casa",270,650,3,seco=1)]),
S("cocina","gato@160",("n","Э'то Ча'йник. Он кот.","Este es Tetera. Es un gato."),("gato","Я люблю' ры'бу и спать.","Me gustan el pescado y dormir."),mas=[obj("pez",400,700,1.2,"@2",flota=1)]),
S("parque","perro@170",("n","Э'то Ша'рик. Он игра'ет весь день.","Este es Sharik. Juega todo el día."),("perro","Где мой мяч?","¿Dónde está mi pelota?"),mas=[mueve("pelota",280,780,620,780,["@1.b-.6","@2"],1)]),
S("cuarto2","gata@170",("n","Э'то Со'ня. Она' чита'ет.","Esta es Sonia. Está leyendo."),("gata","Ти'хо, пожа'луйста!","¡Silencio, por favor!"),mas=[obj("libro",400,700,1.2)]),
S("campo","oso@190",("n","Э'то Ми'ша. Он большо'й и до'брый.","Este es Misha. Es grande y bueno."),("oso","Кто хо'чет мёд?","¿Quién quiere miel?"),mas=[obj("miel",410,710,1.4)]),
S("cuarto","raton@270",("n","А э'то Пик. Он ма'ленький, но у'мный.","Y este es Pik. Es pequeño, pero listo."),("raton","Я зна'ю всё!","¡Yo lo sé todo!"))],
"¿Quién pide silencio porque está leyendo?",["Sharik","Sonia"],1,"Sonia, la gata. Sharik busca la pelota.",("gato","А когда' у'жин?","¿Y cuándo es la cena?"))

hist("h-pescado","¿Quién se comió el pescado?","Где ры'ба?","A1",[
S("cocina","",("n","У'тром на столе' была' ры'ба.","Por la mañana había un pescado en la mesa."),("n","Днём ры'бы нет.","Al mediodía, el pescado no está."),mas=[obj("mesa",270,740,1.6,seco=1),obj("pez",270,660,1.2,a="@2",seco=1),obj("espina",270,668,1.1,"@2")]),
S("cocina","gata@140 gato@400",("gata","Кто съел ры'бу?","¿Quién se comió el pescado?"),("gato","Я не зна'ю. Я спал.","No sé. Yo estaba durmiendo.")),
S("parque","gata@140 perro@400",("gata","Ша'рик, э'то ты?","Sharik, ¿fuiste tú?"),("perro","Нет! Я не люблю' ры'бу.","¡No! No me gusta el pescado.")),
S("cuarto","gata@140 raton@400",("gata","Пик, э'то ты?","Pik, ¿fuiste tú?"),("raton","Нет. Но я ви'дел, кто э'то был.","No. Pero vi quién fue."),("raton","У него' чёрный хвост и жёлтые глаза'.","Tiene la cola negra y los ojos amarillos.")),
S("cocina","gata@140:enojo gato@400:triste",("gata","Ча'йник!","¡Tetera!"),("gato","Я съел её во сне.","Me lo comí dormido."))],
"¿Quién se comió el pescado?",["el gato","el perro"],0,"El gato. Cola negra, ojos amarillos, y cero vergüenza.",("n","На у'жин бы'ло молоко'.","De cena hubo leche."))

hist("h-caja","La caja","Коро'бка","A2",[
S("cuarto","gata@150",("n","Пришла' больша'я посы'лка.","Llegó un paquete grande."),("gata","Э'то мои' но'вые кни'ги!","¡Son mis libros nuevos!"),mas=[obj("caja",400,740,1.7,seco=1)]),
S("cuarto","gata@130 gato@270",("n","Со'ня откры'ла коро'бку и взяла' кни'ги.","Sonia abrió la caja y sacó los libros."),("gato","А что э'то?","¿Y esto qué es?"),("gata","Э'то про'сто коро'бка.","Es solo una caja."),mas=[obj("caja",430,750,1.4,seco=1),obj("libro",130,560,.9,"@1.b-.5")]),
S("cuarto","",("n","Ча'йник сел в коро'бку.","Tetera se metió en la caja."),("gato","Тепе'рь э'то мой дом.","Ahora esta es mi casa."),mas=[ani("gato",270,s=1.45,p="caja",habla=["@2"],emo="feliz")]),
S("cuarto","oso@120",("oso","Мо'жно войти'?","¿Puedo entrar?"),("gato","Нельзя'. Ты большо'й.","No se puede. Eres grande."),mas=[ani("gato",380,s=1.2,p="caja",habla=["@2"])]),
S("cuarto","raton@120",("raton","А мне мо'жно?","¿Y yo puedo?"),("gato","Тебе' мо'жно. Ты как поду'шка.","Tú sí. Eres como una almohada."),mas=[ani("gato",380,s=1.2,p="caja",habla=["@2"],emos=[["@2.b","feliz"]])])],
"¿Qué venía dentro de la caja?",["libros","pescado"],0,"Libros. Pero lo importante era la caja.",("gata","В сле'дующий раз я куплю' две коро'бки.","La próxima vez compro dos cajas."))

hist("h-paraguas","Un paraguas para cinco","Оди'н зонт","A2",[
S("parque","perro@130:feliz gata@270 gato@410",("n","Друзья' гуля'ют в па'рке.","Los amigos pasean por el parque."),("perro","Како'й хоро'ший день!","¡Qué buen día!")),
S("lluvia","gata@140 raton@400",("n","Вдруг пошёл дождь.","De pronto empezó a llover."),("gata","У кого' есть зонт?","¿Quién tiene un paraguas?"),("raton","У меня' есть!","¡Yo tengo!")),
S("lluvia","raton@270:feliz",("n","Но зонт о'чень ма'ленький.","Pero el paraguas es muy pequeño."),mas=[obj("paraguas",270,610,.8)]),
S("lluvia","",("oso","Иди'те сюда'!","¡Vengan acá!"),("n","Ми'ша — как большо'й зонт.","Misha es como un paraguas grande."),mas=[ani("oso",270,s=2.1,habla=["@1"]),ani("gato",110,812,.6,de="@2",emo="feliz"),ani("gata",210,822,.6,de="@2+.2",emo="feliz"),ani("perro",330,822,.6,de="@2+.4",emo="feliz"),ani("raton",430,812,.5,de="@2+.6",emo="feliz")]),
S("lluvia","gata@130 oso@390",("gata","Спаси'бо, Ми'ша! А ты?","¡Gracias, Misha! ¿Y tú?"),("oso","Я люблю' дождь.","A mí me gusta la lluvia."))],
"¿Quién tenía un paraguas?",["el ratón","el oso"],0,"El ratón. Pero el que los cubrió a todos fue Misha.",("gato","А я люблю' дом.","Y a mí me gusta la casa."))

hist("h-medico","El gato va al médico","Кот у врача'","A2",[
S("cocina","gata@140 gato@400:triste",("gata","Ча'йник, пора' мыть посу'ду.","Tetera, toca lavar los platos."),("gato","Не могу'. У меня' боли'т ла'па.","No puedo. Me duele la pata."),mas=[obj("plato",270,590,.9),obj("plato",270,566,.9)]),
S("cuarto2","oso@390 gato@130:triste",("n","Они' пошли' к врачу'.","Fueron al médico."),("oso","Кака'я ла'па боли'т?","¿Qué pata te duele?"),("gato","Э'та. Нет, э'та!","Esta. ¡No, esta!"),mas=[obj("botiquin",270,570,1)]),
S("cuarto2","oso@390 gato@130",("oso","Поня'тно. Э'то серьёзно.","Entiendo. Es grave."),("oso","Тебе' нельзя' есть ры'бу неде'лю.","No puedes comer pescado en una semana."),mas=[obj("prohibido",270,570,1,"@2")]),
S("cuarto2","gato@270:feliz",("gato","Ой! Уже' не боли'т!","¡Uy! ¡Ya no me duele!"),("n","Э'то бы'ло чу'до.","Fue un milagro."))],
"¿Le dolía la pata de verdad?",["sí","no"],1,"No. Le dolían los platos.",("n","Ве'чером Ча'йник мыл посу'ду.","Por la noche, Tetera lavaba los platos."))

hist("h-tren","El tren equivocado","Не тот по'езд","A2",[
S("calle","perro@180",("n","Ша'рик е'дет к ба'бушке.","Sharik va a casa de su abuela."),("perro","Оди'н биле'т, пожа'луйста!","¡Un boleto, por favor!"),mas=[obj("maleta",370,756,1.1)]),
S("vagon","",("n","Он сел в по'езд и усну'л.","Se subió al tren y se durmió."),mas=[zz("perro",s=1.3)]),
S("vagon","perro@150 raton@400",("perro","Извини'те, когда' бу'дет дере'вня?","Disculpe, ¿cuándo llegamos al pueblo?"),("raton","Дере'вня? Э'то по'езд на мо'ре!","¿Al pueblo? ¡Este tren va al mar!")),
S("playa","perro@180",("n","Ша'рик вы'шел. Пе'ред ним бы'ло мо'ре.","Sharik bajó. Delante de él estaba el mar."),("perro","Ба'бушка, я опозда'ю. На неде'лю.","Abuela, voy a llegar tarde. Una semana."),mas=[obj("telefono",370,640,1,"@2"),obj("maleta",420,756,1)])],
"¿A dónde llegó Sharik?",["al pueblo","al mar"],1,"Al mar. Se durmió en el tren equivocado. O en el correcto.",("n","Ба'бушка то'же прие'хала на мо'ре.","La abuela también vino al mar."))

hist("h-sorpresa","Nadie se acuerda","Сюрпри'з","A2",[
S("calle","oso@270:triste",("n","Сего'дня у Ми'ши день рожде'ния.","Hoy es el cumpleaños de Misha."),("oso","Никто' не по'мнит.","Nadie se acuerda.")),
S("calle","oso@390 gata@130",("oso","Со'ня, како'й сего'дня день?","Sonia, ¿qué día es hoy?"),("gata","Вто'рник. Мне пора'!","Martes. ¡Me tengo que ir!")),
S("parque","oso@390 perro@130",("oso","Ша'рик, пойдём гуля'ть?","Sharik, ¿vamos a pasear?"),("perro","Не могу'. Я о'чень за'нят.","No puedo. Estoy muy ocupado.")),
S("noche","oso@150:triste",("n","Ми'ша пришёл домо'й. В до'ме темно'.","Misha llegó a casa. La casa está a oscuras."),mas=[obj("casa",400,690,2)]),
S("fiesta","",("gata","С днём рожде'ния!","¡Feliz cumpleaños!"),("oso","Вы по'мнили!","¡Se acordaban!"),mas=[ani("oso",270,s=1.35,habla=["@2"],emos=[["@2","feliz"]]),ani("gata",80,s=.8,habla=["@1"],emo="feliz"),ani("perro",460,s=.8,emo="feliz"),obj("pastel",270,790,.9,seco=1)])],
"¿Por qué tenían todos tanta prisa?",["por la fiesta","por trabajo"],0,"Estaban preparando la fiesta. Ocupadísimos, sí.",("gato","Торт был с ры'бой. Э'то моя' иде'я.","El pastel era de pescado. Fue idea mía."))

hist("h-ruido","El ruido de la cocina","Кто там?","B1",[
S("cuarto","gata@270",("n","Но'чью Со'ня услы'шала шум.","De noche, Sonia oyó un ruido."),("gata","Кто там?","¿Quién anda ahí?"),("n","Никто' не отве'тил.","Nadie respondió.")),
S("cuarto2","gata@130 perro@390",("gata","Ша'рик, просни'сь! На ку'хне кто'-то есть.","¡Sharik, despierta! Hay alguien en la cocina."),("perro","Мо'жет быть, э'то привиде'ние?","¿Y si es un fantasma?"),mas=[obj("fantasma",270,520,1,"@2",flota=1)]),
S("cocina","gata@110:triste perro@260:triste",("n","Они' ти'хо откры'ли дверь.","Abrieron la puerta en silencio."),("n","Там сиде'л бе'лый кот.","Allí estaba sentado un gato blanco."),mas=[ani("blanco",430,s=1,de="@2")]),
S("cocina","gata@110",("gato","Э'то мука'. Я хоте'л сде'лать блины'.","Es harina. Quería hacer panqueques."),mas=[ani("blanco",390,s=1.15,habla=["@1"]),obj("blin",250,770,.8)])],
"¿Por qué estaba blanco el gato?",["del susto","por la harina"],1,"Por la harina. El fantasma quería panqueques.",("perro","А блины' есть?","¿Y hay panqueques?"))

hist("h-bosque","No estamos perdidos","В лесу'","B1",[
S("parque","raton@130 gato@390",("n","Пик и Ча'йник пошли' в лес за гриба'ми.","Pik y Tetera fueron al bosque a buscar setas."),("raton","Я зна'ю доро'гу.","Yo conozco el camino."),mas=[obj("hongo",270,780,.9)]),
S("bosquenoche","raton@130 gato@390",("n","Прошло' три часа'.","Pasaron tres horas."),("gato","Мы уже' ви'дели э'то де'рево.","Ya vimos este árbol."),("raton","Э'то друго'е де'рево.","Es otro árbol.")),
S("bosquenoche","raton@130 gato@390:enojo",("gato","Пик, мы заблуди'лись?","Pik, ¿estamos perdidos?"),("raton","Нет. Мы ме'дленно гуля'ем.","No. Paseamos despacio.")),
S("bosquenoche","oso@400 gato@230 raton@90",("oso","Приве'т! Что вы де'лаете в моём саду'?","¡Hola! ¿Qué hacen en mi jardín?"),("n","Дом был в двух шага'х.","La casa estaba a dos pasos."),mas=[obj("casa",270,500,1.2,"@2")])],
"¿Dónde estaban en realidad?",["en otro pueblo","en el jardín"],1,"En el jardín de Misha. Llevaban tres horas dando vueltas.",("gato","Грибо'в нет. Зато' есть мёд.","Setas no hay. Pero hay miel."))

hist("h-trabajo","Primer día de trabajo","Но'вая рабо'та","B1",[
S("palacio","gato@140 oso@390",("n","Ча'йник нашёл рабо'ту в музе'е.","Tetera consiguió trabajo en el museo."),("oso","Ты до'лжен лови'ть мыше'й.","Tienes que cazar ratones."),("gato","Поня'тно.","Entendido.")),
S("palacio","gato@390 raton@130",("n","Но'чью пришла' мышь. Э'то был Пик.","De noche llegó un ratón. Era Pik."),("raton","Ты бу'дешь меня' лови'ть?","¿Me vas a cazar?"),("gato","А ты бу'дешь чай?","¿Y tú quieres té?")),
S("palacio","gato@400:feliz raton@130:feliz",("n","Они' пи'ли чай и смотре'ли карти'ны.","Tomaban té y miraban los cuadros."),mas=[obj("te",270,760,1),obj("cuadro",270,480,1.3,seco=1)]),
S("palacio","oso@390 gato@140",("oso","Ну что, мы'ши бы'ли?","Y bien, ¿hubo ratones?"),("gato","Одна'. Но о'чень культу'рная.","Uno. Pero muy culto."))],
"¿Qué hicieron esa noche el gato y el ratón?",["se pelearon","tomaron té"],1,"Tomaron té. La cacería quedó para otro día.",("n","Тепе'рь в музе'е рабо'тают дво'е.","Ahora en el museo trabajan dos."))

hist("h-partida","La última partida","После'дняя ка'тка","A2",[
S("setup","perro@130 raton@270",("n","Час но'чи. Друзья' игра'ют.","Es la una de la madrugada. Los amigos juegan."),("perro","После'дняя ка'тка, и спать!","¡La última partida, y a dormir!"),mas=[obj("monitor",430,745,1,seco=1)],cascos=1),
S("pixel","perro@150 raton@390",("raton","Сза'ди!","¡Detrás!"),("perro","Где? Где?","¿Dónde? ¿Dónde?"),("n","По'здно.","Demasiado tarde."),mas=[obj("fantasma",60,640,.9,"@1",flota=1),dict(q="vida",y=300,v=.8,v2=.02,m=["@2","@3"],de="@1")],cascos=1),
S("setup","perro@130 raton@270",("raton","Кто нас победи'л?","¿Quién nos ganó?"),("n","И'мя игрока' бы'ло «Ба'бушка».","El nombre del jugador era: Abuela."),mas=[obj("monitor",430,745,1,seco=1)],cascos=1),
S("setup","perro@170:triste",("perro","Ба'бушка?! Э'то ты?","¡¿Abuela?! ¿Eres tú?"),("abuela","Иди' спать, Ша'рик!","¡Vete a dormir, Sharik!"),mas=[obj("monitor",410,740,1.2,seco=1)],cascos=1)],
"¿Quién les ganó la partida?",["un tramposo","la abuela"],1,"La abuela. Y encima, lo mandó a dormir.",("abuela","Ещё одна' ка'тка!","¡Una partida más!"))

hist("h-arbolito","El arbolito más calentito","Но'вый год","B1",[
S("invierno","gata@140 gato@400",("n","Три'дцать пе'рвое декабря'. Идёт снег.","Treinta y uno de diciembre. Está nevando."),("gata","У нас нет ёлки!","¡No tenemos arbolito!")),
S("invierno","perro@130 oso@390",("n","Магази'ны уже' закры'ты.","Las tiendas ya están cerradas."),("perro","Что де'лать?","¿Qué hacemos?"),("oso","У меня' есть иде'я.","Tengo una idea.")),
S("fiesta","",("n","Ми'ша встал в це'нтре ко'мнаты.","Misha se paró en el centro de la sala."),("n","Друзья' пове'сили на него' игру'шки.","Los amigos le colgaron adornos."),mas=[ani("oso",270,s=1.7,emos=[["@2","feliz"]]),obj("adornos",270,690,1.7,"@2")]),
S("fiesta","",("raton","Са'мая тёплая ёлка в ми'ре!","¡El arbolito más calentito del mundo!"),("gata","С Но'вым го'дом!","¡Feliz Año Nuevo!"),mas=[ani("oso",270,s=1.5,emo="feliz"),obj("adornos",270,703,1.5,seco=1),ani("raton",90,s=.75,habla=["@1"],emo="feliz"),ani("gata",450,s=.85,habla=["@2"],emo="feliz")])],
"¿Qué usaron como arbolito?",["a Misha","una planta"],0,"A Misha. Calentito, y con hambre.",("gato","Ёлка съе'ла весь торт.","El arbolito se comió todo el pastel."))
cortos2.CORTOS2=_antes
