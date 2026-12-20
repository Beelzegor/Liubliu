"""Sexta tanda: lo importante para A2 y B1. Se escribe en corto y aquí se arma el guion completo.
B(decorado, personajes, líneas...): texto = narrador; (voz, ruso marcado, español[, objeto]) = ruso + su traducción hablada. Un español que empieza por "-" se ve y no se dice."""
import re
import cortos2
from cortos2 import corto, E, txt, ani, obj, carta, reto, tacha
from cortos3 import T, TT, piezas
_antes=cortos2.CORTOS2; cortos2.CORTOS2=CORTOS7=[]
limpia=lambda s:re.sub(r"\[([^\]]+):[a-z]\]",r"\1",s)
def B(f,p,*l,**o): return dict(tp="b",f=f,p=p,l=l,**o)
def R(f,p,preg,ops,ok,ru,exp,oir=0,**o): return dict(tp="r",f=f,p=p,preg=preg,ops=ops,ok=ok,ru=ru,exp=exp,oir=oir,**o)
def F(f,p,tx,**o): return dict(tp="f",f=f,p=p,tx=tx,**o)
zz=lambda k,x=270,s=1.3,**o:ani(k,x,812,s,p="duerme",**o)
VOZ={"gato":"f","gata":"f","raton":"f","perro":"m","oso":"m"}; TAM={"oso":1.1,"raton":.95}
def gente(ps,hay,L):
    """Coloca a los personajes y hace hablar al que tiene la voz de cada línea."""
    ps=ps.split(); n=len(ps); xs={1:[160 if hay else 270],2:[140,400] ,3:[100,270,440]}[n]; k={1:1.15,2:1.05,3:.92}[n]; r=[]
    for i,p in enumerate(ps):
        p,_,em=p.partition(":"); h=[c for c,v in L if v==VOZ[p] or not any(VOZ[q.split(":")[0]]==v for q in ps) and i==0]
        if sum(VOZ[q.split(":")[0]]==VOZ[p] for q in ps[:i]): h=[]
        r.append(ani(p,xs[i],s=round(k*TAM.get(p,1),2),**({"habla":h} if h else {}),**({"emo":em} if em else {}),**({"emos":[[h[-1]+".b","feliz"]]} if h and not em and i==0 and n==1 else {})))
    return r
def lec(g,id,t,d,tema,niv,*bl,ir=None):
    L=[]; S=[]
    for q,b in zip("abcdefgh",bl):
        k=0; els=[]; hab=[]; ini=len(L)
        def pon(v,x,p):
            nonlocal k; k+=1; c=f"{q}{k}"; L.append((c,v,x,p)); return c
        if b["tp"]=="b":
            ru=[]; obs=[]
            for l in b["l"]:
                if isinstance(l,str): pon("e",l,.3); continue
                v,x,es,*o=l; c=pon(v,limpia(x),.3); hab.append((c,v)); ru.append((c,x,es.lstrip("-"))); obs.append((c,o[0] if o else None))
                if es[0]!="-": pon("e",es,.5)
            for i,(c,x,es) in enumerate(ru):
                fin=ru[i+1][0] if i+1<len(ru) else None
                # rótulo corto: la primera frase de la traducción
                els.append(T(x,c,fin,s=re.split(r"(?<=[.!?]) ",es)[0].rstrip(".") ,t=92 if len(limpia(x))<11 else 76))
                if obs[i][1]: els.append(obj(obs[i][1],400 if len(b["p"].split())==1 else 270,690 if len(b["p"].split())==1 else 560,b.get("os",1.3 if len(b["p"].split())==1 else .95),c,fin,flota=1))
            hay=any(o for _,o in obs) or b.get("hay")
        elif b["tp"]=="r":
            p1=pon("e","Te toca. "+b["preg"],2.8 if not b["oir"] else .2)
            if b["oir"]: v=b["oir"]; c=pon(v,limpia(b["ru"]),2.8); hab.append((c,v)); a=pon("e",b["exp"],.7); els+=[TT(c),T(b["ru"],c),reto([[o,"",x] for o,x in zip(b["ops"],"vtb")],b["ok"],c+".b",a,y=345,de=c,t=b.get("t",38))]
            else: v=b.get("v","f"); a=pon(v,limpia(b["ru"]),.3); hab.append((a,v)); e=pon("e",b["exp"],.7); els+=[TT(a),T(b["ru"],a),reto([[o,"",x] for o,x in zip(b["ops"],"vtb")],b["ok"],p1+".b",a,y=345,t=b.get("t",38))]
            hay=b.get("hay")
        else: pon("e",b["tx"],1.6); hay=b.get("hay")
        u=L[-1]; L[-1]=(u[0],u[1],u[2],max(u[3],.75))
        if b["p"].startswith("duerme"): els.append(ani(b["p"].split()[1] if " " in b["p"] else "gato",270,812,1.45,p="duerme"))
        elif b["p"]: els=gente(b["p"],hay,hab)+els
        if b.get("hay"): els.append(obj(b["hay"],410,b.get("hy",720),b.get("os",1.3)))
        for x in b.get("mas",[]):  # adornos con la clave relativa "@2"
            rel=lambda v:v.replace("@",q) if isinstance(v,str) else [rel(y) for y in v] if isinstance(v,(list,tuple)) else v
            els.insert(0,{a:rel(v) for a,v in x.items()})
        S.append(E(f"{q}1",b["f"],*els))
    corto(id,t,d,tema,niv,L,S,ir=ir)
    if g: CORTOS7[-1]["g"]=g

# ============================================================ gramática
lec("","veoalgato","Veo la mesa, veo al gato","ви́жу стол · ви́жу кота́","acusativo","A2",
B("cuarto2","",("f","Я ви'жу стол","Veo la mesa."),("f","Я ви'жу кот[а':v]","Veo al gato."),mas=[ani("gata",130,s=1.05,habla=["@1","@3"]),obj("mesa",390,740,1.5),ani("gato",390,y=694,s=.95,de="@3")]),
B("liso","gato","¿Notaste el: al? En español, lo vivo lleva algo extra. En ruso, también: lleva una a.",("m","Я зна'ю Ива'н[а:v]","Conozco a Iván."),("m","Я зна'ю дом","Conozco la casa. No respira, no cambia.")),
R("parque","perro oso","¿Cómo dices: veo al oso?",["медве'дь","медве'дя"],1,"Я ви'жу медве'д[я:v]!","Está vivo, así que cambia. Y si lo ves, corre.",v="m"),
F("noche","gato:feliz","Si respira, cambia. Si es una mesa, ahí se queda."))

lec("","dale","¿A quién se lo das?","дай коту́","gustar","A2",
B("cocina","gato",("f","Дай мне ры'бу","Dame pescado.","pez"),("f","Дай кот[у':v] ры'бу","Dale pescado al gato.","pez")),
B("liso","perro","El que recibe cambia de final. Si es él, una u. Si es ella, una e.",("m","Я звоню' бра'т[у:v]","Llamo a mi hermano."),("m","Я пишу' ма'м[е:t]","Le escribo a mamá.")),
R("cuarto","gata","¿Cómo dices: le escribo a mi hermano?",["бра'та","бра'ту"],1,"Я пишу' бра'т[у:v]","Él recibe el mensaje: con u.",hay="telefono"),
F("cocina","gato:feliz","Ya sabes lo importante: dale pescado al gato."))

lec("","edad","¿Cuántos años tienes?","год · го́да · лет","genitivo","A1",
B("fiesta","gata",hay="pastel",hy=735,*[("f","Ско'лько тебе' лет?","¿Cuántos años tienes? Palabra por palabra: cuántos años a ti."),("m","Мне два'дцать лет","Tengo veinte años. O sea: a mí, veinte años.")]),
B("liso","gato","La palabra año cambia según el número.",("f","Оди'н [год:v]","Un año."),("f","Два [го'да:t]","Dos años. También con tres y con cuatro."),("f","Пять [лет:r]","Cinco años. Y de ahí hasta veinte.")),
R("fiesta","perro","¿Cómo dices: tres años?",["три го'да","три лет"],0,"Три [го'да:t]","Tres va con dos y con cuatro.",v="m"),
F("noche","gato","¿Yo? Los que digas. Pero con pastel."))

lec("","necesito","Necesito ayuda","ну́жен · нужна́ · ну́жно","gustar","A2",
B("calle","perro",("m","Мне [ну'жен:b] телефо'н","Necesito un teléfono.","telefono"),("m","Мне [нужна':v] по'мощь","Necesito ayuda."),("m","Мне [ну'жно:t] вре'мя","Necesito tiempo.")),
B("liso","gata","La que manda es la cosa, no tú. Teléfono es él, ayuda es ella, tiempo es neutro. Es como decir: me hace falta.",("f","Мне [нужны':r] де'ньги","Necesito dinero. En ruso, dinero va en plural.","rublo")),
R("cuarto","gata","Necesito un libro. Y libro, en ruso, es femenino.",["ну'жен","нужна'"],1,"Мне [нужна':v] кни'га","Me hace falta ella: el libro.",hay="libro"),
F("cocina","gato","A mí me hace falta todo. Empecemos por la cena."))

lec("","seopuedo","Sé nadar, no puedo nadar","уме́ю · могу́","presente","A2",
B("playa","gata",("f","Я [уме'ю:v] пла'вать","Sé nadar. Aprendí."),("f","Сего'дня я не [могу':t] пла'вать","Hoy no puedo nadar. Estoy cansada.")),
B("liso","perro","Una es lo que aprendiste. La otra, lo que la vida te deja hacer hoy.",("m","Ты [мо'жешь:t] мне помо'чь?","¿Puedes ayudarme?"),("m","Я не [уме'ю:v] гото'вить","No sé cocinar.","blin")),
R("cocina","gata","Sé cocinar, porque aprendí. ¿Cuál es?",["уме'ю","могу'"],0,"Я [уме'ю:v] гото'вить","Habilidad aprendida. Y bien aprendida.",hay="borsch"),
F("cuarto","gato:feliz","Sé bajarme de la mesa. Otra cosa es que pueda."))

lec("","tengoque","Tengo que irme","до́лжен · должна́ · на́до","gustar","A2",
B("calle","perro gata",("m","Я [до'лжен:b] идти'","Tengo que irme. Lo dice él."),("f","Я [должна':v] идти'","Tengo que irme. Lo dice ella.")),
B("cuarto2","gato","¿Muy complicado? Hay un atajo que no cambia nunca.",("f","Мне [на'до:t] спать","Me toca dormir."),("f","Мне [на'до:t] рабо'тать","Me toca trabajar.")),
R("setup","gata","Ella tiene que trabajar. ¿Qué dice?",["Я до'лжен","Я должна'"],1,"Я [должна':v] рабо'тать","Es ella: con a al final."),
F("noche","duerme","A mí solo me toca dormir. Es una gran responsabilidad."))

lec("","entrarsalir","Entró, salió, entró, salió","вошёл · вы́шел","prefijos","B1",
B("calle","",("f","Кот [во:v]шёл в дом","El gato entró a la casa."),("f","Кот [вы':r]шел из до'ма","El gato salió de la casa."),mas=[obj("casa",400,690,2.3,seco=1),ani("gato",-60,s=.8,x2=400,m=["@1","@2"],a="@2+.2",seco=1),ani("gato",400,s=.8,x2=-80,m=["@3","@4.b"],de="@3",seco=1)]),
B("liso","perro","Una pieza mete y la otra saca. Las mismas que ves en los letreros.",("m","[В:v]ход","Entrada.","fder"),("m","[Вы':r]ход","Salida.","fizq")),
R("vagon","gata","Suena la alarma de incendio. ¿Qué letrero buscas?",["Вход","Вы'ход"],1,"[Вы':r]ход","Salida. Rápido, y sin correr.",t=48),
F("cuarto","gato","Entro. Salgo. Entro. ¿Por qué cerraste la puerta?",hay="puerta",hy=680))

lec("","voysiempre","Voy ahora, voy siempre","иду́ · хожу́","movimiento","A2",
B("calle","",mas=[ani("gata",-70,s=1.05,x2=620,m=["@1","@2.b"],mochila=1,a="@3"),ani("gata",-70,s=1.05,x2=300,m=["@3","@4"],mochila=1,de="@3",a="@4+.6",seco=1),ani("gata",300,s=1.05,x2=-90,m=["@4+.6","@4.b"],mochila=1,de="@4+.6",seco=1)],*[("f","Я [иду':v] в шко'лу","Voy a la escuela. Ahora mismo, voy de camino."),("f","Я [хожу':t] в шко'лу","Voy a la escuela. Todos los días, ida y vuelta.")]),
B("parque","perro","Si puedes añadir: cada día, usa la segunda.",("m","Ка'ждый день я [хожу':t] в парк","Todos los días voy al parque."),("m","Куда' ты [идёшь:v]?","¿A dónde vas? Ahora.")),
R("calle","gata","Cada sábado vas a la tienda. ¿Cuál usas?",["иду'","хожу'"],1,"Я [хожу':t] в магази'н","Cada sábado: es costumbre.",t=48),
F("cocina","gato","Todos los días voy al plato. Cada hora, en realidad.",hay="plato",hy=780))

lec("","elque","El gato que duerme","кото́рый","cual","B1",
B("noche","",mas=[zz("gato",a="@3"),zz("gata",de="@3",a="@5"),zz("perro",140,.9,de="@5"),zz("oso",400,.95,de="@5")],*[("f","Кот, [кото'рый:v] спит","El gato que duerme."),("f","Ко'шка, [кото'рая:t] спит","La gata que duerme."),("f","Лю'ди, [кото'рые:r] спят","La gente que duerme.")]),
B("liso","gato","En español, un solo: que. En ruso, mira a quién se refiere, y se viste igual: él, ella, o varios. Y siempre lleva una coma delante.",("m","Друг, [кото'рый:v] живёт в Москве'","El amigo que vive en Moscú.")),
R("fiesta","gata","La muchacha que canta. ¿Cuál es?",["кото'рый","кото'рая"],1,"Де'вушка, [кото'рая:t] поёт","Es ella. Con a, como siempre."),
F("noche","duerme","El gato que no contesta. Ese soy yo."))

lec("","porque","¿Por qué? Porque sí","потому́ что · поэ́тому","condicion","A2",
B("invierno","gata perro",("f","[Почему':v] ты до'ма?","¿Por qué estás en casa?"),("m","[Потому' что:t] хо'лодно","Porque hace frío.")),
B("liso","gato","Y si empiezas por la causa, le das la vuelta.",("f","Хо'лодно, [поэ'тому:r] я до'ма","Hace frío, por eso estoy en casa.")),
R("cuarto2","perro:triste","Estoy cansado, por eso duermo. ¿Qué pones en el medio?",["потому' что","поэ'тому"],1,"Я уста'л, [поэ'тому:r] сплю","Primero la causa. Después: por eso.",v="m",t=34),
F("cuarto","gato","¿Por qué tiré el vaso? Porque estaba ahí."))

lec("","silueve","Si llueve, si yo fuera gato","е́сли · е́сли бы","condicion","B1",
B("lluvia","gata",("f","[Е'сли:v] бу'дет дождь, я бу'ду до'ма","Si llueve, me quedo en casa. En ruso, las dos partes van en futuro.")),
B("noche","",mas=[ani("perro",130,s=1.05,habla=["@2"]),zz("gato",390,.95,de="@2")],*["¿Y lo imaginario? Añade dos letras, y pon todo en pasado.",("m","[Е'сли бы:r] я был кото'м, я бы спал","Si yo fuera gato, dormiría.")]),
R("calle","perro","Si yo fuera rico. Pero no lo eres. ¿Cuál usas?",["е'сли","е'сли бы"],1,"[Е'сли бы:r] я был бога'т…","Es un sueño: con las dos letras.",v="m",t=44),
F("noche","duerme","Si yo fuera humano, también dormiría."))

lec("","supropio","Su pescado, ¿de quién?","свой","concordancia","B1",
B("cocina","gato",("f","Кот ест [свою':v] ры'бу","El gato come su pescado. El suyo propio.","pez"),("f","Кот ест [его':r] ры'бу","El gato come su pescado. El de otro. Problemas.","espina")),
B("liso","gato","En español no se sabe de quién es. El ruso tiene una palabra solo para lo propio.",("f","Я люблю' [свой:v] дом","Me gusta mi casa."),("m","Он лю'бит [свою':v] рабо'ту","A él le gusta su trabajo. El propio.")),
R("parque","gata perro","Ella quiere a su hermano, el de ella. ¿Cuál es?",["своего'","его'"],0,"Она' лю'бит [своего':v] бра'та","Lo propio, con la palabra de lo propio."),
F("cocina","gato:feliz","Todo pescado es mi pescado. Problema resuelto."))

lec("","futuro","Dos maneras de decir mañana","бу́ду чита́ть · прочита́ю","tiempo","B1",
B("cuarto2","gata",("f","Я [бу'ду чита'ть:t]","Voy a estar leyendo. Importa el rato.","libro"),("f","Я [прочита'ю:v] кни'гу","Voy a leer el libro. Entero, hasta el final.","libro")),
B("liso","perro","Si es un rato, dos palabras. Si es un resultado, una sola.",("m","Я [сде'лаю:v] э'то за'втра","Lo hago mañana. Y quedará hecho.")),
R("setup","perro","Voy a estar trabajando todo el día. ¿Cuál es?",["бу'ду|рабо'тать","сде'лаю"],0,"Я [бу'ду рабо'тать:t] весь день","Todo el día es un rato largo: dos palabras.",v="m"),
F("noche","duerme","Mañana también voy a estar durmiendo. Sin resultado."))

lec("","quieroque","Quiero que vengas","хочу́, что́бы","condicion","B1",
B("cuarto","gata",("f","Я хочу' спать","Quiero dormir. Yo."),("f","Я хочу', [что'бы ты спал:v]","Quiero que duermas. Tú.")),
B("liso","perro","Donde tú pones: duermas, vengas, leas, el ruso pone una palabra, y el verbo en pasado. Sin subjuntivo. De nada.",("m","Я хочу', [что'бы ты пришёл:v]","Quiero que vengas.")),
R("parque","gata","Quiero que leas. ¿Cómo termina la frase?",["ты чита'ешь","ты чита'л"],1,"Я хочу', что'бы ты [чита'л:v]","Pasado, aunque hable de mañana.",t=34),
F("cocina","gato","Quiero que abras esa lata. Ahora."))

lec("","plurales","Gatos, libros, ventanas","коты́ · кни́ги · о́кна","concordancia","A1",
B("liso","gata",mas=[ani("gato",330+i*75,812,.5,de="@2+%.1f"%(.3+i*.4),a="@4") for i in range(3)],*["El plural ruso no lleva ese.",("f","Кот — кот[ы':v]","Gato, gatos."),("f","Кни'га — кни'г[и:v]","Libro, libros.","libro"),("f","Окно' — о'кн[а:t]","Ventana, ventanas. Los neutros acaban en a.","ventana")]),
B("parque","perro gata","Y dos rebeldes que vas a usar a diario.",("m","Челове'к — [лю'ди:r]","Persona, gente."),("f","Ребёнок — [де'ти:r]","Niño, niños.")),
R("cuarto","gata","¿Cuál quiere decir ventanas?",["о'кны","о'кна"],1,"О'кн[а:t]","Neutro: en plural, con a.",t=48),
F("noche","gato","Un gato es ternura. Siete gatos, una reunión."))

lec("","yatodavia","Ya, todavía, todavía no","уже́ · ещё · ещё не","tiempo","A2",
B("cocina","perro",("m","Я [ещё не:r] ел","Todavía no he comido.","plato"),("m","Я [ещё:t] ем","Todavía estoy comiendo.","borsch"),("m","Я [уже':v] пое'л","Ya comí.","plato")),
B("liso","gato","Y la segunda tiene otro oficio: también quiere decir más.",("f","[Ещё:t] чай?","¿Más té?","te")),
R("calle","gata perro","Alguien se levanta de la mesa. ¿Ya te vas?",["уже'","ещё"],0,"Ты [уже':v] идёшь?","Ya. La otra sería: todavía.",t=48),
F("cocina","gato","Ya comí. Todavía tengo hambre. No hay contradicción."))

lec("","nadienada","Nadie nunca nada","никто́ ничего́ не","genitivo","B1",
B("noche","gata",("f","[Никто' ничего' не:r] зна'ет","Nadie sabe nada."),("f","Я [никогда' не:r] опа'здываю","Nunca llego tarde."),("f","Он [нигде' не:r] рабо'тает","No trabaja en ninguna parte.")),
B("liso","perro","Quién, qué, cuándo, dónde: pégales esta pieza, y quedan vacíos. Y el verbo siempre lleva su no.",("m","[Ни:r]кто', [ни:r]что', [ни:r]когда', [ни:r]где'","Nadie, nada, nunca, en ninguna parte.")),
R("cuarto2","gata","Nadie lo sabe. ¿Cuál es nadie?",["никто'","ничего'"],0,"[Никто':r] не зна'ет","De quién sale nadie."),
F("cocina","gato","¿Quién se comió el queso? Nadie nunca sabe nada."))

lec("","quehora","¿Qué hora es?","три часа́ · пять часо́в","numeros","A2",
B("calle","gata perro",("f","Ско'лько вре'мени?","¿Qué hora es?"),("m","Три [часа':t]","Las tres.","reloj3"),("m","Пять [часо'в:v]","Las cinco.","reloj5")),
B("liso","gato","Dos, tres y cuatro, un final. De cinco en adelante, otro. Es la misma regla de las rosas y los años. Y para una cita:",("f","[В:v] три часа'","A las tres.","reloj3"),("f","[В:v] час","A la una. Sin el uno.","reloj1")),
R("cuarto","gata","Quedaron a las siete. ¿Cuál es?",["семь часа'","семь часо'в"],1,"В семь [часо'в:v]","Siete pasa de cuatro.",hay="reloj7",t=36),
F("noche","gato","Es la hora de la cena. Siempre es la hora de la cena."),ir="#numeros")

lec("","frecuencia","Siempre, a veces, nunca","всегда́ · иногда́ · никогда́","presente","A2",
B("cocina","gata",("f","Я [всегда':v] пью чай","Siempre tomo té.","te"),("f","Я [ча'сто:v] пью чай","Tomo té a menudo.","te"),("f","Я [иногда':t] пью чай","A veces tomo té.","te"),("f","Я [ре'дко:t] пью чай","Rara vez tomo té.","te"),("f","Я [никогда' не:r] пью чай","Nunca tomo té.","cafe")),
R("calle","perro","¿Qué dice? ¿Con qué frecuencia corre?",["siempre","a veces"],1,"Я [иногда':t] бе'гаю","A veces. O sea: en enero.",oir="m"),
F("noche","gato","¿Cuándo obedezco? La última de la lista."))

lec("","dedonde","¿De dónde eres?","из · с · от","lugar","A2",
B("calle","gata perro",("f","[Отку'да:v] ты?","¿De dónde eres?"),("m","Я [из:v] Ме'ксик[и:v]","Soy de México."),("f","А я [из:v] Москв[ы':v]","Y yo, de Moscú.")),
B("liso","gato","De un lugar, esa. Pero si viene de una persona, otra.",("f","Письмо' [от:t] ма'м[ы:t]","Una carta de mamá.")),
R("parque","perro","Vienes del parque. ¿Cuál es?",["из парк","из па'рка"],1,"Я [из:v] па'рк[а:v]","Masculino: se le pega una a.",v="m"),
F("cuarto","gato","¿De dónde vengo? De una caja. ¿A dónde voy? A otra."))

# ============================================================ para la vida diaria
lec("vida","mellamo","Mucho gusto","Меня́ зову́т…","acusativo","A1",
B("parque","gata perro",("m","Меня' [зову'т:v] Ива'н","Me llamo Iván. Palabra por palabra: a mí me llaman Iván."),("f","А как [тебя' зову'т:v]?","¿Y tú, cómo te llamas?"),("f","[О'чень прия'тно!:t]","¡Mucho gusto!")),
B("cuarto2","oso","Con alguien mayor, o con un desconocido:",("m","Как [вас:r] зову'т?","¿Cómo se llama usted?")),
R("calle","gata perro","Alguien te acaba de decir su nombre. ¿Qué respondes?",["О'чень|прия'тно!","Пожа'луйста!"],0,"О'чень прия'тно!","Mucho gusto. La otra es: de nada."),
F("cuarto","gato:feliz","A mí me llaman Tetera. Yo no voy, pero me llaman."))

lec("vida","pedircomida","Pedir comida sin señalar","Мне, пожа́луйста, борщ","gustar","A2",
B("calle","gata oso",("f","Мо'жно [меню':v]?","¿Me trae el menú?"),("f","[Мне:v], пожа'луйста, борщ","Para mí un borsch, por favor.","borsch"),("f","[Без:r] лу'ка","Sin cebolla."),("m","Прия'тного аппети'та!","¡Buen provecho!")),
B("cuarto2","gata","Y al terminar:",("f","[Счёт:t], пожа'луйста","La cuenta, por favor.","cuenta")),
R("cocina","gata","Quieres té sin azúcar. ¿Cuál es?",["без са'хар","без са'хара"],1,"Чай [без:r] са'хар[а:v]","Después de sin, falta algo: cambia el final.",hay="te"),
F("cocina","gato","Para mí, pescado. Sin nada. Sin plato, incluso.",hay="pez"))

lec("vida","medico","Me duele la cabeza","У меня́ боли́т…","gustar","A2",
B("cuarto","perro:triste",("m","У меня' [боли'т:v] голова'","Me duele la cabeza."),("m","У меня' [боли'т:v] живо'т","Me duele la barriga."),("m","У меня' температу'ра","Tengo fiebre."),("m","Мне [пло'хо:r]","Me siento mal.")),
B("cuarto2","gata","Y el médico te preguntará:",("f","[Что:v] у вас боли'т?","¿Qué le duele?","botiquin")),
R("calle","perro:triste","Te duele una muela. ¿Qué dices?",["боли'т живо'т","боли'т зуб"],1,"У меня' боли'т [зуб:v]!","Muela, diente: la misma palabra.",v="m",t=30),
F("cocina","gato:triste","Me duele el plato. Está vacío.",hay="plato",hy=780))

lec("vida","emergencia","Palabras que ojalá no uses","Помоги́те! 112","imperativo","A2",
B("calle","gata:triste",("f","[Помоги'те!:r]","¡Ayuda!"),("f","[Вы'зовите:v] ско'рую!","¡Llame a una ambulancia!","telefono"),("f","[Вы'зовите:v] поли'цию!","¡Llame a la policía!","telefono")),
B("liso","oso","Y el número de emergencias en Rusia:",("m","Сто [двена'дцать:v]","Ciento doce. Funciona como el nueve once.")),
R("parque","gata","Alguien se desmayó en la calle. ¿A quién llamas?",["ско'рую","поли'цию"],0,"Вы'зовите [ско'рую:v]!","Ambulancia. Literalmente: la rápida."),
F("noche","gato:feliz","Apréndelas hoy, para no buscarlas ese día."))

lec("vida","perdido2","Me perdí","Как пройти́ к метро́?","movimiento","A2",
B("calle","perro gata",("m","Извини'те, я [заблуди'лся:r]","Disculpe, me perdí."),("m","[Как пройти' к:v] метро'?","¿Cómo llego al metro?","metro")),
B("liso","gata","Y entonces viene la parte difícil: entender la respuesta.",("f","[Пря'мо:v]","Derecho.","farr"),("f","[Нале'во:v]","A la izquierda.","fizq"),("f","[Напра'во:v]","A la derecha.","fder")),
R("calle","gata","¿Hacia dónde?",["izquierda","derecha"],0,"Иди'те нале'во","A la izquierda.",oir="f"),
F("parque","gato","Yo nunca me pierdo. Solo exploro sin avisar."))

lec("vida","puertas","Empuje, jale y otras trampas","От себя́ · К себе́","lugar","A1",
B("calle","gato",("f","[От:v] себя'","Empuje. Palabra por palabra: lejos de ti.","puerta"),("f","[К:t] себе'","Jale. O sea: hacia ti.","puerta"),os=1.2),
B("calle","gata","Y antes de pelearte con la puerta, mira si dice esto.",("f","[Откры'то:t]","Abierto.","tienda"),("f","[Закры'то:r]","Cerrado.","tienda"),os=1),
R("cuarto2","gato","La puerta dice esto. ¿Qué haces?",["empujo","jalo"],1,"К себе'","Jalar: hacia ti.",oir="f",hay="puerta",hy=680),
F("cuarto","gato:feliz","Los gatos no empujan ni jalan. Lloran hasta que abres.",hay="puerta",hy=680))

lec("vida","cita","Nos vemos a las cinco","Договори́лись!","imperativo","A2",
B("parque","gata perro",("m","Дава'й [встре'тимся:v]!","¡Veámonos!"),("f","[Когда':t]?","¿Cuándo?"),("m","За'втра [в пять:v]","Mañana a las cinco."),("f","[Договори'лись!:t]","¡Trato hecho!")),
B("calle","gata","Y al día siguiente, a las cinco y diez:",("f","Я [опа'здываю!:r]","¡Voy tarde!","telefono")),
R("calle","gata perro","Te gustó el plan. ¿Qué contestas?",["Договори'лись!","Опа'здываю!"],0,"[Договори'лись!:t]","Trato hecho. La otra se dice después.",t=32),
F("noche","gato","Mañana a las cinco no puedo. Tengo siesta de cuatro a nueve."))

lec("vida","clima","La lluvia camina","идёт дождь","presente","A1",
B("invierno","oso",("m","Сего'дня [хо'лодно:b]","Hoy hace frío.")),
B("playa","oso",("m","Сего'дня [жа'рко:r]","Hoy hace calor. Para un oso."),("m","Сего'дня [тепло':v]","Hoy está agradable. Tibio.")),
B("lluvia","gata","En ruso, la lluvia no llueve. Camina.",("f","[Идёт:v] дождь","Está lloviendo.")),
B("invierno","gata",("f","[Идёт:v] снег","Está nevando. La nieve también camina.")),
R("invierno","gata","¿Qué está cayendo?",["lluvia","nieve"],1,"Идёт снег","Nieve. Ponte las botas.",oir="f"),
F("cuarto","gato","Llueva o camine, yo lo veo por la ventana."))

lec("vida","mesiento","¿Cómo te sientes?","Мне гру́стно","gustar","A2",
B("parque","",mas=[ani("gata",270,s=1.25,habla=["@1","@3","@5","@7"],emos=[["@1","feliz"],["@3","triste"],["@5","triste"],["@7",""]])],*[("f","Мне [ве'село:v]!","¡Me estoy divirtiendo!"),("f","Мне [гру'стно:b]","Estoy triste."),("f","Мне [стра'шно:r]","Tengo miedo."),("f","Мне [ску'чно:g]","Me aburro.")]),
B("liso","gato:triste","La fórmula es siempre la misma: a mí, y la sensación. Sirve para el frío, el calor y el corazón.",("f","[Тебе':v] гру'стно?","¿Estás triste?")),
R("cueva","perro:triste","Hay un ruido en la cueva. ¿Qué dices?",["Мне стра'шно","Мне ску'чно"],0,"Мне [стра'шно!:r]","Tengo miedo. Aburrido no estás.",v="m",t=34),
F("cuarto","gato","Me aburro. Voy a tirar algo de la mesa."))

lec("vida","opinar","Di lo que piensas","По-мо́ему… Я согла́сен","comparar","B1",
B("parque","gata perro",("f","[По-мо'ему:v], э'то вку'сно","En mi opinión, está rico.","blin"),("m","[Я ду'маю, что:t] э'то до'рого","Creo que es caro.","rublo")),
B("calle","gata perro","Y cuando habla el otro:",("m","Я [согла'сен:v]","Estoy de acuerdo. Dicho por él."),("f","Я [согла'сна:v]","Estoy de acuerdo. Dicho por ella."),("f","Я так [не:r] ду'маю","No lo creo.")),
R("cocina","gata","Ella está de acuerdo. ¿Qué dice?",["согла'сен","согла'сна"],1,"Я [согла'сна:v]","Ella: con a. Como casi siempre."),
F("noche","gato","En mi opinión, los gatos deberían votar."))

lec("vida","contardia","Cuenta tu día","снача́ла · пото́м · в конце́","tiempo","A2",
B("cocina","",mas=[ani("gato",160,s=1.15,habla=["@1"],a="@3"),zz("gato",200,1.15,de="@3",a="@5"),ani("gato",160,s=1.15,habla=["@5"],de="@5",emo="feliz")],*[("f","[Снача'ла:v] я ем","Primero, como.","pez"),("f","[Пото'м:v] я сплю","Después, duermo."),("f","[В конце':v] я ем ещё раз","Al final, como otra vez.","pez")]),
B("liso","gata","Con tres palabras, cualquier lista de verbos se vuelve una historia. Y para el momento del día:",("f","[У'тром:t], [днём:v], [ве'чером:r]","Por la mañana, de día, por la noche temprano.")),
R("calle","perro","Primero trabajo, y después descanso. ¿Cómo dices: y después?",["снача'ла","пото'м"],1,"Я рабо'таю, а [пото'м:v] отдыха'ю","Después. La otra es: primero.",v="m"),
F("noche","duerme","Mi día completo, contado en tres palabras."))

# ============================================================ cómo suena
lec("sonido","oquesuenaa","La o que se hace pasar por a","молоко́","presente","A1",
B("cocina","gata",("f","М[о:r]л[о:r]ко'","Leche. Suena: malakó.","leche"),("f","[О:r]кно'","Ventana. Suena: aknó.","ventana")),
B("liso","gato","Solo la o con acento suena a o. Las demás se relajan, y suenan a una a flojita. Por eso aquí siempre te marcamos el acento.",("f","К[о:v]т","Gato. Una sola o, y bien fuerte.")),
R("bosque","gata","¿Cómo suena la palabra: bien?",["jorosho","jarashó"],1,"Х[о:r]р[о:r]шо'","Jarashó. Tres letras o, y solo una de verdad."),
F("cocina","gato:feliz","Malakó. La palabra más bonita del idioma.",hay="leche"),ir="#pronunciar")

lec("sonido","laletray","La vocal que no tenemos","ы","presente","A1",
B("liso","gato","Sonríe como si fueras a decir i. Ahora, sin mover los labios, lleva la lengua hacia atrás.",("f","[Ы:v]","-ni i, ni u"),("f","Т[ы:v]","Tú."),("f","М[ы:v]","Nosotros.")),
B("vino","gata","Y sí importa. Escucha la diferencia.",("f","Б[и:t]ть","Golpear."),("f","Б[ы:v]ть","Ser, estar.")),
R("cuarto2","gata","Escucha bien. ¿Cuál es?",["golpear","ser, estar"],1,"Быть","La de la lengua atrás: ser.",oir="f"),
F("noche","gato","Suena como cuando te pisan la cola. Practica."),ir="#pronunciar")

lec("sonido","signoblando","La letra que no suena","ь","presente","A2",
B("liso","gata","Esta letra no tiene sonido propio. Ablanda a la de antes, como si le pegaras una i cortísima.",("f","Бра[т:t]","Hermano."),("f","Бра[ть:v]","Agarrar, tomar."),("f","У'го[л:t]","Rincón."),("f","У'го[ль:v]","Carbón.")),
B("bosque","gato","Por eso se escribe en tantos verbos: casi todos acaban así.",("f","Спа[ть:v], чита'[ть:v], игра'[ть:v]","Dormir, leer, jugar.")),
R("mina","perro","Estás en la mina. ¿Qué encontraste?",["un rincón","carbón"],1,"У'голь!","Carbón. Final blandito.",oir="m",t=34),
F("noche","gato","No hace ruido y lo cambia todo. Como yo, de noche."),ir="#pronunciar")

lec("sonido","finalapagado","El final que se apaga","друг · хлеб · год","presente","A2",
B("cocina","gata",("f","Хле[б:r]","Pan. Al final no oyes una be, oyes una pe.","pan"),("f","Дру[г:r]","Amigo. Al final suena a ka."),("f","Го[д:r]","Año. Al final suena a te.")),
B("liso","gato","Al final de palabra, el ruso apaga la vibración. Pero si después viene una vocal, despierta.",("f","Дру[г:r], дру'[г:v]а","Amigo, del amigo. Ahí sí suena la ge.")),
R("cuarto","gata","¿Cómo suena la palabra: diente?",["zub","zup"],1,"Зу[б:r]","Se apaga: zup.",t=52),
F("noche","duerme","Al final del día, yo también me apago."),ir="#pronunciar")

lec("sonido","silbidos","Tres maneras de silbar","ш · щ · ж","presente","A1",
B("liso","gato",("f","[Ш:v]ко'ла","Escuela. Boca redonda, como pidiendo silencio."),("f","Бор[щ:t]","Borsch. Más larga y más suave, casi sonriendo.","borsch"),("f","[Ж:r]ена'","Esposa. Como la primera, pero vibrando, como un abejorro.")),
B("parque","gata perro","Escúchalas en palabras que ya conoces.",("m","Хоро[шо':v]","Bien."),("f","Е[щё:t]","Más, todavía."),("m","Мо'[ж:r]но","Se puede.")),
R("cuarto2","gata","¿Cuál de estas zumba como un abejorro?",["шко'ла","жена'"],1,"[Ж:r]ена'","Pon la mano en la garganta: vibra.",t=44),
F("cocina","gato","Yo tengo un cuarto silbido. Es para el perro del vecino."),ir="#pronunciar")

# ============================================================ trucos de vocabulario
lec("truco","cion","Mil palabras gratis","-ция = -ción","concordancia","A1",
B("vino","gata","Cambia tu: ción, por este final.",("f","Револю'[ция:v]","Revolución."),("f","Информа'[ция:v]","Información."),("f","Тради'[ция:v]","Tradición."),("f","Эмо'[ция:v]","Emoción.")),
B("liso","gato","Y todas son femeninas, igual que en español.",("m","Интере'сн[ая:t] тради'ция","Una tradición interesante.")),
R("bosque","gata","¿Cómo será: situación?",["ситуа'ция","ситуацио'н"],0,"Ситуа'[ция:v]","Acabas de decir una palabra que nadie te enseñó.",t=34),
F("noche","gato:feliz","Hasta estación funciona. La del metro, no la de las flores."),ir="#palabras")

lec("truco","hod","Una raíz, cinco palabras","ход","prefijos","B1",
B("liso","gato","Esta raíz quiere decir: ir, paso. Ponle cabezas.",("f","[В:v]ход","Entrada. Ir hacia dentro.","fder"),("f","[Вы':v]ход","Salida. Ir hacia fuera.","fizq"),("f","[Пере:v]хо'д","Cruce. Ir al otro lado.","puente"),("f","[По:v]хо'д","Excursión. Irse por ahí.","montana")),
B("vagon","gata","En el metro la vas a ver en todas partes.",("f","Перехо'д на другу'ю ли'нию","Cambio a otra línea.")),
R("calle","perro","Lees esto junto a la calle. ¿Qué es?",["un cruce","una salida"],0,"Перехо'д","Por aquí se cruza.",oir="m"),
F("noche","gato","Aprende la raíz, y las demás vienen solas. Como los gatos al atún."),ir="#palabras")

lec("truco","profesiones","El que hace algo","-тель","concordancia","A2",
B("calle","gata","A muchos verbos les pegas este final, y sale una persona.",("f","Учи'ть — учи'[тель:v]","Enseñar, maestro."),("f","Чита'ть — чита'[тель:v]","Leer, lector.","libro"),("f","Писа'ть — писа'[тель:v]","Escribir, escritor.")),
B("carretera","","¿Y el que conduce?",("m","Води'ть — води'[тель:v]","Conducir, conductor."),hay="bus",hy=772),
R("cuarto2","gata","Ella escribe novelas. ¿Qué es?",["чита'тель","писа'тель"],1,"Она' — писа'[тель:v]","Escritora. Las que leen son las otras."),
F("cuarto","gato","¿Y el que duerme? Esa profesión la inventé yo."),ir="#palabras")

lec("truco","chiquito","Gatito, casita, tecito","ко́тик · до́мик · чаёк","concordancia","A2",
B("cuarto","gata",mas=[ani("gato",400,812,.5,de="@2",a="@4")],*["Los rusos achican las cosas con cariño. Igual que tú.",("f","Кот — ко'т[ик:v]","Gato, gatito."),("f","Дом — до'м[ик:v]","Casa, casita.","casa"),("f","Чай — ча[ёк:v]","Té, tecito.","te")]),
B("calle","perro","Y no siempre es porque sea chiquito.",("m","Мину'т[очку:v]!","¡Un minutito! Que pueden ser veinte.")),
R("bosque","gata","¿Cómo le dices a una casa pequeña y linda?",["до'мик","дома'"],0,"До'м[ик:v]","Casita. La otra es: casas.",t=48),
F("noche","gato:feliz","Gatito está bien. Pero solo si hay comida."),ir="#palabras")

lec("truco","conno","Dos letras que duplican tu vocabulario","не-","comparar","A2",
B("calle","gata","Pega un no delante, y tienes otra palabra.",("f","[Не:v]далеко'","Cerca. No lejos."),("f","[Не:v]дорого'й","Barato. No caro."),("f","[Не:v]пло'хо","Nada mal.")),
B("liso","perro","Y además suena más amable que decirlo directo.",("m","Э'то [не:v]пра'вда","Eso no es verdad. O sea: es mentira, pero con modales.")),
R("calle","perro","¿El metro queda cerca, o lejos?",["cerca","lejos"],0,"Метро' недалеко'","No lejos: cerca.",oir="m",t=46),
F("cocina","gato","La comida no está mal. Eso, en gato, es una ovación."),ir="#palabras")

lec("curioso","alemanas","Palabras rusas que hablan alemán","бутербро́д","concordancia","A2",
B("cocina","gata",("f","Бутербро'д","Sándwich. En alemán: pan con mantequilla. En ruso, casi nunca lleva mantequilla.","pan"),("f","Га'лстук","Corbata. En alemán: pañuelo del cuello."),("f","Рюкза'к","Mochila. En alemán: saco de la espalda.","maleta")),
B("calle","perro","Y la más rara de todas:",("m","Парикма'хер","Peluquero. En alemán: el que hace pelucas.")),
R("parque","gata","Vas de excursión. ¿Qué te cuelgas en la espalda?",["га'лстук","рюкза'к"],1,"[Рюкза'к:v]","La mochila. Con corbata no se sube una montaña."),
F("cocina","gato","Sándwich sin mantequilla. Me lo como igual."),ir="#palabras")
cortos2.CORTOS2=_antes
