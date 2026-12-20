"""Serie por capítulos: «Ночной поезд» (El tren nocturno). Pistas: agua caliente, samovar roto del revisor, té caliente, olor a la derecha, sombra grande."""
import cortos2
from cortos2 import corto, E, txt, ani, obj, reto
from cortos4 import mueve
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS9=[]
VOZ=dict(n="f",gato="m",gata="f",perro="m",oso="m",raton="f",zorra="f",liebre="m")
TAM=dict(oso=1.18,raton=.78,zorra=1.02,liebre=.95)
GORRO=dict(gato="sombrero",oso="gorra",gata="gafas",zorra="perlas")
ORD=["пе'рвая","втора'я","тре'тья","четвёртая","пя'тая","шеста'я","седьма'я","восьма'я","девя'тая","деся'тая"]
NUM="uno dos tres cuatro cinco seis siete ocho nueve diez".split()
SER=dict(id="tren",base=0,es="El tren nocturno",intro=" Un misterio en diez capítulos. Fíjate en las pistas.",ru="Ночно'й по'езд",fuera="anden",casa="comedor")
def S(f,p,*l,mas=()): return f,p,l,mas
def A(k,x,y=806,s=1,**o): return ani(k,x,y,round(s*TAM.get(k,1),2),**({"gorro":GORRO[k]} if k in GORRO else {}),**o)
def cap(n,es,ru,nivel,escenas,preg,ops,ok,exp,fin,ultimo=0):
    R=SER; id=f"{R['id']}-{n}"; o=R["base"]+n
    L=[("a1","e",f"{R['es']}. Capítulo {NUM[n-1]}: {es}{'' if es[-1] in '?!' else '.'}"+(R["intro"] if n==1 else ""),.3),("a2","f","Глава' "+ORD[n-1]+".",.6,"n",f"Capítulo {NUM[n-1]}.")]
    X=[E("a1",R["fuera"],txt(R["ru"],170,t=62,g=800),txt(f"Глава' {n}",250,t=44,g=700),txt(ru,330,"a2",t=56 if len(ru)<15 else 44,g=800),txt(es,384,"a2+.3",t=30,g=600),A("gato",270,s=1.05))]
    def escena(q,sc,pausa=1.35):
        f,p,l,mas=sc; els=[]; ks=[]
        for i,(w,r,e) in enumerate(l):
            c=f"{q}{i+1}"; L.append((c,VOZ[w],r,pausa,w,e)); ks.append((c,w,r,e))
        for j,(c,w,r,e) in enumerate(ks):
            els.append(dict(q="tira",tx=r,de=c,s=e,sd=c+".b-.1",t=80 if len(r)<13 else 60,**({"a":ks[j+1][0]} if j+1<len(ks) else {})))
        g=[]
        for x in p.split():
            k,_,r=x.partition("@"); px,_,em=r.partition(":"); h=[c for c,w,_,_ in ks if w==k]
            g.append(A(k,int(px),**({"habla":h} if h else {}),**({"emo":em} if em else {})))
        rel=lambda v:v.replace("@",q) if isinstance(v,str) else [rel(y) for y in v] if isinstance(v,(list,tuple)) else v
        X.append(E(f"{q}1",f,*[{a:rel(v) for a,v in m.items()} for m in mas],*g,*els))
    for q,sc in zip("bcdefgh",escenas): escena(q,sc)
    L.append(("p1","e","Te toca. "+preg,3)); L.append(("p2","e",exp,.8))
    X.append(E("p1",R["casa"],txt("Te toca",190,t=84,g=800),reto([[o,"",c] for o,c in zip(ops,"vt")],ok,"p1.b","p2",y=345,t=38),A("gato",170,s=1.1,emos=[["p2","feliz"]]),obj("lupa",390,690,1.3)))
    escena("y",fin)
    fr,fe=("Коне'ц.","Fin.") if ultimo else ("Продолже'ние сле'дует.","Continuará.")
    L.append(("z1","f",fr,1.6,"n",fe))
    X.append(E("z1",R["fuera"],txt(fr,250,t=96 if ultimo else 46,g=800),txt(fe,320,"z1+.6",t=34,g=600)))
    corto(id,f"{n}. {es}",ru,"lugar",nivel,L,X,ir="#leer/"+id); cortos2.CORTOS2[-1].update(g=R["id"],s=R["id"],n=n,o=o,**({"pre":ANT[-1]} if ANT else {})); ANT.append(id)
ANT=[]
SAM=lambda x=270,y=690,s=1.1,**o:obj("samovar",x,y,s,seco=1,**o)
PIE=lambda x=270,**o:obj("mesa",x,762,1.1,seco=1,**o)

cap(1,"El samovar de oro","Золото'й самова'р","A2",[
S("anden","oso@400",("n","Зима'. Ночь. По'езд Москва' — Владивосто'к.","Invierno. Noche. El tren Moscú–Vladivostok."),("oso","Биле'ты, пожа'луйста!","¡Boletos, por favor!")),
S("comedor","zorra@90 gata@450",("zorra","Э'то мой самова'р. Он золото'й.","Este es mi samovar. Es de oro."),("gata","Како'й краси'вый! И дорого'й…","¡Qué bonito! Y qué caro…"),mas=[PIE(),SAM()]),
S("comedor","perro@440",("n","По'езд вошёл в тунне'ль.","El tren entró en un túnel."),mas=[PIE(),SAM(),A("zorra",90)]),
S("oscuro","",("n","Ста'ло темно'.","Se puso oscuro."),("zorra","Ай! Кто здесь?","¡Ay! ¿Quién anda ahí?"),mas=[obj("ojos",90,670,1),obj("ojosb",440,670,1,flota=1)]),
S("comedor","zorra@90:triste perro@440",("n","Свет верну'лся. А самова'ра нет!","Volvió la luz. ¡Y el samovar no está!"),mas=[PIE()])],
"¿De quién era el samovar?",["de la zorra","del perro"],0,"De Alisa, la zorra cantante. Era, porque ya no está.",
S("comedor","",("zorra","Где мой самова'р?!","¡¿Dónde está mi samovar?!"),mas=[A("zorra",270,s=1.35,habla=["@1"],emo="triste")]))

cap(2,"El detective duerme","Детекти'в спит","A2",[
S("kupe","",("n","В купе' но'мер три спал детекти'в Ча'йник.","En el compartimento tres dormía el detective Tetera."),("raton","Ча'йник, просни'сь! Кра'жа!","¡Tetera, despierta! ¡Un robo!"),("gato","Пять мину'т…","Cinco minutos…"),mas=[ani("gato",330,812,1.05,p="duerme"),A("raton",90,habla=["@2"],de="@2")]),
S("comedor","gato@160 raton@390",("gato","Никто' не выхо'дит из по'езда!","¡Nadie sale del tren!"),("raton","По'езд е'дет. Никто' не мо'жет вы'йти.","El tren está en marcha. Nadie puede salir."),("gato","О'чень хорошо'.","Muy bien.")),
S("comedor","gato@130 raton@430",("gato","Смотри', Пик. На полу' вода'.","Mira, Pik. Hay agua en el piso."),("raton","И вода' горя'чая!","¡Y el agua está caliente!"),mas=[obj("charco",285,806,1.1,seco=1),obj("lupa",250,640,.8,"@1+.5")])],
"¿Qué encontraron en el piso?",["una llave","agua"],1,"Agua, y caliente. Guarda ese dato.",
S("comedor","",("gato","Э'то пе'рвая ули'ка.","Esta es la primera pista."),mas=[A("gato",200,s=1.25,habla=["@1"]),obj("lupa",400,660,1.3)]))

cap(3,"El revisor","Проводни'к","A2",[
S("pasillo","gato@130 oso@400",("gato","Где вы бы'ли в де'сять часо'в?","¿Dónde estaba usted a las diez?"),("oso","Я рабо'тал. Всё пло'хо сего'дня!","Trabajando. ¡Hoy todo sale mal!"),("oso","Мой ста'рый самова'р слома'лся.","Se rompió mi viejo samovar.")),
S("pasillo","gato@130 oso@400",("oso","Хоти'те ча'ю? Он горя'чий.","¿Quiere té? Está caliente."),("gato","Да, спаси'бо.","Sí, gracias."),mas=[obj("te",268,600,.9,flota=1)]),
S("pasillo","gato@130 oso@400",("oso","Но'чью был шум в купе' семь.","Por la noche hubo ruido en el compartimento siete."),("gato","Кто там е'дет?","¿Quién viaja ahí?"),("oso","Никто'. Э'то пусто'е купе'.","Nadie. Es un compartimento vacío."))],
"¿Qué le ofreció el revisor al detective?",["té caliente","pan"],0,"Té caliente. Qué amable. ¿No notas nada raro?",
S("pasillo","",("raton","Пусто'е купе', а там шум…","Un compartimento vacío, y hay ruido…"),mas=[obj("puerta",390,672,1.35,seco=1),A("raton",170,s=1.35,habla=["@1"])]))

cap(4,"La escritora","Писа'тельница","B1",[
S("kupe","gato@130 gata@400",("gato","Что вы пи'шете?","¿Qué está escribiendo?"),("gata","Рома'н. Он называ'ется «Кра'жа самова'ра».","Una novela. Se llama «El robo del samovar»."),mas=[obj("libro",268,590,.9,flota=1)]),
S("kupe","raton@110 gata@400:triste",("raton","Ага'! Э'то она'!","¡Ajá! ¡Fue ella!"),("gata","Э'то про'сто кни'га! Я на'чала её год наза'д.","¡Es solo un libro! Lo empecé hace un año.")),
S("kupe","gato@130 gata@400",("gato","А кто вор в ва'шей кни'ге?","¿Y quién es el ladrón en su libro?"),("gata","Тот, о ком никто' не ду'мает.","Aquel en quien nadie piensa."))],
"¿Cuándo empezó Sonia su novela?",["esta noche","hace un año"],1,"Hace un año. Sospechosa, sí. Culpable, quién sabe.",
S("kupe","",("gata","Но'чью кто'-то ел морко'вь. Хрум-хрум!","De noche, alguien comía zanahoria. ¡Crac, crac!"),mas=[A("gata",170,s=1.2,habla=["@1"]),obj("zanahoria",400,640,1.3,"@1+.6",flota=1)]))

cap(5,"La nariz de Sharik","Нос Ша'рика","A2",[
S("pasillo","gato@130 perro@400",("gato","Ша'рик, нам нужна' твоя' по'мощь.","Sharik, necesitamos tu ayuda."),("perro","Я люблю' помога'ть!","¡Me encanta ayudar!")),
S("comedor","perro@270",("perro","Здесь па'хнет ча'ем… и морко'вью.","Aquí huele a té… y a zanahoria."),mas=[obj("te",110,570,.9,"@1+1",flota=1),obj("zanahoria",430,570,.9,"@1+1.8",flota=1)]),
S("comedor","perro@270",("perro","Морко'вь — нале'во. Чай — напра'во.","La zanahoria, a la izquierda. El té, a la derecha."),mas=[obj("fizq",90,480,.8),obj("zanahoria",90,590,.9),obj("fder",450,480,.8),obj("te",450,590,.9)]),
S("pasillo","gato@140 raton@390",("raton","Куда' идём?","¿A dónde vamos?"),("gato","Нале'во. В купе' семь.","A la izquierda. Al compartimento siete."))],
"¿Hacia dónde iba el olor a té?",["izquierda","derecha"],1,"A la derecha. Y ellos se fueron a la izquierda. Mmm.",
S("pasillo","",("n","За две'рью кто'-то дыша'л.","Detrás de la puerta, alguien respiraba."),mas=[obj("puerta",390,672,1.35,seco=1),A("gato",110,s=.95),A("raton",235)]))

cap(6,"La liebre","За'яц","B1",[
S("pasillo","gato@130",("gato","Откро'йте дверь!","¡Abra la puerta!"),("liebre","Здесь никого' нет!","¡Aquí no hay nadie!"),mas=[obj("puerta",390,672,1.35,seco=1)]),
S("kupe","liebre@400:triste raton@90 gato@220",("raton","Э'то за'яц!","¡Es una liebre!"),("gato","Да. И ещё «за'яц».","Sí. Y además, una «liebre».")),
S("kupe","liebre@400",("n","В Росси'и «за'яц» — э'то пассажи'р без биле'та.","En Rusia, una «liebre» es un pasajero sin boleto."),mas=[obj("boleto",170,590,1.1,flota=1),dict(q="tacha",x=170,y=590,de="@1+1.6",w=110)]),
S("kupe","liebre@400 gato@130",("liebre","У меня' нет биле'та. Но я не вор!","No tengo boleto. ¡Pero no soy un ladrón!"),("gato","Почему' я до'лжен вам ве'рить?","¿Por qué debo creerle?"))],
"En el transporte ruso, ¿qué es una liebre?",["un colado","un ladrón"],0,"Alguien que viaja sin boleto. Se dice también en la vida real.",
S("kupe","",("liebre","Потому' что я ви'дел во'ра.","Porque yo vi al ladrón."),mas=[A("liebre",270,s=1.35,habla=["@1"])]))

cap(7,"La sombra grande","Больша'я тень","B1",[
S("kupe","liebre@400 gato@130",("gato","Расскажи'те всё.","Cuéntelo todo."),("liebre","Бы'ло темно'. Я шёл по коридо'ру.","Estaba oscuro. Yo iba por el pasillo.")),
S("pasillonoche","liebre@90:triste",("liebre","Вдруг я уви'дел большу'ю тень.","De pronto vi una sombra grande."),("liebre","Она' несла' что'-то тяжёлое.","Llevaba algo pesado."),("liebre","И ти'хо пе'ла.","Y cantaba bajito."),mas=[mueve("sombra",330,640,390,640,["@1","@3.b"],1.5,seco=1),txt("♪ ♫",400,"@3",t=60,x=390,g=800)]),
S("pasillo","raton@120 gato@390",("raton","Пе'ла? Али'са — певи'ца!","¿Cantaba? ¡Alisa es cantante!"),("gato","Но Али'са ма'ленькая.","Pero Alisa es pequeña."))],
"¿Cómo era la sombra?",["grande","pequeña"],0,"Grande. Llevaba algo pesado, y cantaba.",
S("pasillo","",("raton","Мо'жет быть, она' укра'ла свой самова'р?","¿Y si se robó su propio samovar?"),mas=[A("raton",170,s=1.35,habla=["@1"]),obj("duda",390,560,1.2)]))

cap(8,"La bolsa de Alisa","Су'мка Али'сы","B1",[
S("kupe","zorra@410 gato@240 raton@90",("gato","Что в су'мке?","¿Qué hay en la bolsa?"),("zorra","Э'то секре'т.","Es un secreto."),("raton","Су'мка тяжёлая!","¡La bolsa pesa mucho!"),mas=[obj("maleta",325,778,.65,seco=1)]),
S("kupe","zorra@430 gato@110",("n","Ча'йник откры'л су'мку. Там бы'ли… ча'шки.","Tetera abrió la bolsa. Dentro había… tazas."),("zorra","Шесть но'вых ча'шек. Э'то сюрпри'з.","Seis tazas nuevas. Es una sorpresa."),mas=[obj("cafe",200+i%3*70,530+i//3*90,.6,"@1.b-.6",flota=1) for i in range(6)]),
S("kupe","zorra@410:triste gato@130",("zorra","Ми'ша тако'й гру'стный. Его' самова'р слома'лся.","Misha está muy triste. Se le rompió el samovar."),("gato","Подожди'те… Слома'лся?","Un momento… ¿Se rompió?"))],
"¿Qué había en la bolsa?",["el samovar","tazas"],1,"Seis tazas. Y la pista más importante de todas la dijo ella sin querer.",
S("pasillo","",("gato","Самова'р слома'лся. А чай был горя'чий…","El samovar se rompió. Pero el té estaba caliente…"),mas=[A("gato",170,s=1.25,habla=["@1"]),obj("te",400,680,1.3)]))

cap(9,"Ya sé dónde está","Все здесь","B1",[
S("pasillo","gato@130 raton@390",("gato","Пик, позови' всех!","¡Pik, llama a todos!"),("raton","Ты зна'ешь, кто вор?","¿Sabes quién es el ladrón?"),("gato","Во'ра нет. Но я зна'ю, где самова'р.","No hay ladrón. Pero sé dónde está el samovar.")),
S("comedor","",("gato","Вода' на полу' была' горя'чая.","El agua del piso estaba caliente."),("gato","За'пах ча'я был спра'ва.","El olor a té estaba a la derecha."),("gato","А тень была' больша'я.","Y la sombra era grande."),mas=[A("gato",270,s=1.05,habla=["@1","@2","@3"]),A("zorra",60,s=.72),A("gata",150,s=.72),A("perro",390,s=.72),A("liebre",480,s=.72),obj("charco",270,470,.9,"@1","@2",flota=1),obj("te",270,470,1,"@2","@3",flota=1),obj("sombra",270,470,.9,"@3",flota=1)]),
S("comedor","",("n","Все посмотре'ли на Ми'шу.","Todos miraron a Misha."),mas=[A("oso",270,s=1.35,emo="triste"),A("zorra",60,s=.72),A("gata",480,s=.72)])],
"¿Quién se llevó el samovar?",["la liebre","Misha"],1,"Misha. El suyo estaba roto, y aun así servía té caliente.",
S("comedor","",("oso","Э'то я. Прости'те…","Fui yo. Perdónenme…"),mas=[A("oso",270,s=1.4,habla=["@1"],emo="triste")]))

cap(10,"Té para todos","Чай для всех","B1",[
S("comedor","oso@390:triste zorra@130",("oso","Мой самова'р слома'лся. А всем бы'ло хо'лодно.","Se rompió mi samovar. Y todos tenían frío."),("oso","Я хоте'л верну'ть его' у'тром.","Quería devolverlo por la mañana."),("zorra","Почему' ты не спроси'л?","¿Por qué no preguntaste?"),("oso","Мне бы'ло сты'дно.","Me daba vergüenza.")),
S("comedor","oso@440 zorra@90:feliz",("zorra","Глу'пый! Э'то пода'рок. Для тебя'.","¡Tonto! Es un regalo. Para ti."),("oso","Для меня'?!","¡¿Para mí?!"),mas=[PIE(),SAM()]),
S("comedor","",("n","Все пи'ли чай и пе'ли.","Todos tomaron té y cantaron."),("n","А за'яц получи'л биле'т.","Y la liebre recibió un boleto."),mas=[PIE(),SAM(),A("oso",440,s=.95,emo="feliz"),A("zorra",80,s=.85,emo="feliz"),A("perro",170,822,.7,emo="feliz"),A("liebre",350,822,.7,emo="feliz"),obj("boleto",350,600,.8,"@2",flota=1)])],
"¿Para quién era el samovar, desde el principio?",["para Misha","para vender"],0,"Para Misha. Se robó su propio regalo.",
S("kupe","",("gata","Тепе'рь у меня' есть коне'ц рома'на!","¡Ahora tengo el final de la novela!"),mas=[A("gata",170,s=1.25,habla=["@1"],emos=[["@1.b-.2","feliz"]]),obj("libro",400,690,1.2)]),ultimo=1)
cortos2.CORTOS2=_antes
