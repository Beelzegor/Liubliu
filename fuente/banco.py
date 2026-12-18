"""Ejercicios de temas sueltos, simulacro A2, pronunciación y tarjetas nuevas."""
from base import *
B=[]
def add(pat,x): x['id']=f"b-{pat}-{sum(y['pat']==pat for y in B)+1}"; x['pat']=pat; B.append(x)
# ---- lugar ----
L_="""в шко'ле|в шко'лу|из шко'лы|la escuela
в магази'не|в магази'н|из магази'на|la tienda
на рабо'те|на рабо'ту|с рабо'ты|el trabajo
в па'рке|в парк|из па'рка|el parque
в теа'тре|в теа'тр|из теа'тра|el teatro
на вокза'ле|на вокза'л|с вокза'ла|la estación
в университе'те|в университе'т|из университе'та|la universidad
в больни'це|в больни'цу|из больни'цы|el hospital
в апте'ке|в апте'ку|из апте'ки|la farmacia
в ба'нке|в банк|из ба'нка|el banco
в музе'е|в музе'й|из музе'я|el museo
в библиоте'ке|в библиоте'ку|из библиоте'ки|la biblioteca
на ры'нке|на ры'нок|с ры'нка|el mercado
на по'чте|на по'чту|с по'чты|el correo
в дере'вне|в дере'вню|из дере'вни|el pueblo
на мо'ре|на мо'ре|с мо'ря|el mar
в рестора'не|в рестора'н|из рестора'на|el restaurante
на конце'рте|на конце'рт|с конце'рта|el concierto
на уро'ке|на уро'к|с уро'ка|la clase"""
QU=[("Мы","Nosotros"),("А'нна","Anna"),("Ива'н","Iván"),("Де'ти","Los niños")]
for i,l in enumerate(L_.split('\n')):
    p,a,g,es=l.split('|'); al=es.replace('el ','al ',1) if es.startswith('el ') else 'a '+es; de=es.replace('el ','del ',1) if es.startswith('el ') else 'de '+es
    if p!=a: add('lugar',op(["Мой брат сейча'с … .","Вчера' ве'чером мы бы'ли … .","Я забы'л зонт … ."][i%3],[p,a,g],f"Está ahí: ¿где? {p[0].upper()+p[1:]}.",hab='gramatica'))
    add('lugar',op(["За'втра я пойду' … .","Ка'ждое у'тро она' хо'дит … .","Куда' ты идёшь? – Я иду' … ."][i%3],[a,g]+([p] if p!=a else []),f"Va hacia allí: ¿куда'? {a[0].upper()+a[1:]}.",hab='gramatica'))
    add('lugar',op(["Мы верну'лись … по'здно.","Он то'лько что пришёл … .","Я звоню' тебе', когда' иду' домо'й … ."][i%3],[g,a]+([p] if p!=a else []),f"Viene de allí: ¿отку'да? {g[0].upper()+g[1:]}.",hab='gramatica'))
    s=["Ма'ма","Мой друг","Моя' сестра'"][i%3]; f=i%3!=1
    k=i%3; ru=[f"{s} сейча'с {p}.",f"{s} идёт {a}.",f"{s} идёт {g}."][k]; ops=[f"Está en {es}",f"Va {al}",f"Viene {de}"]
    if not (p==a): add('lugar',esc(ru,"¿Qué hace esta persona?",[ops[k]]+[o_ for j,o_ in enumerate(ops) if j!=k],["Está ahí: где.","Va hacia allí: куда'.","Viene de allí: отку'да."][k],v='fm'[i%2],hab='escucha'))
for i,l in enumerate("""у ба'бушки|к ба'бушке|от ба'бушки
у дру'га|к дру'гу|от дру'га
у врача'|к врачу'|от врача'
у сестры'|к сестре'|от сестры'
у бра'та|к бра'ту|от бра'та
у подру'ги|к подру'ге|от подру'ги
у сосе'да|к сосе'ду|от сосе'да
у роди'телей|к роди'телям|от роди'телей""".split('\n')):
    p,a,g=l.split('|')
    add('lugar',op("В суббо'ту я был … .",[p,a,g],f"Estuve en su casa: ¿где? {p[0].upper()+p[1:]}.",hab='gramatica'))
    add('lugar',op("Сейча'с я иду' … .",[a,p,g],f"Voy a su casa: ¿куда'? {a[0].upper()+a[1:]}.",hab='gramatica'))
    add('lugar',op(["Я получи'л письмо' … .","Мы верну'лись … в де'вять."][i%2],[g,p,a],f"De parte o desde su casa: {g}.",hab='gramatica'))
# ---- gustar ----
for i,l in enumerate("""m|э'тот фильм|э'того фи'льма|esta película
f|э'та пе'сня|э'ту пе'сню|esta canción
n|э'то кафе'|э'того кафе'|este café
p|э'ти кни'ги|э'тих книг|estos libros
m|твой го'лос|твоего' го'лоса|tu voz
f|ва'ша иде'я|ва'шу иде'ю|su idea
n|э'то пла'тье|э'того пла'тья|este vestido
p|ру'сские ска'зки|ру'сских ска'зок|los cuentos rusos
f|э'та игра'|э'ту игру'|este juego
m|наш го'род|на'шего го'рода|nuestra ciudad
p|э'ти боти'нки|э'тих боти'нок|estas botas
f|на'ша ку'хня|на'шу ку'хню|nuestra cocina""".split('\n')):
    k,n,x,es=l.split('|'); pl=k=='p'
    add('gustar',op(f"Мне … {n}.",["нра'вятся","нра'вится"] if pl else ["нра'вится","нра'вятся"],"Son varios: нра'вятся." if pl else "Es uno: нра'вится.",hab='gramatica'))
    add('gustar',op("А'нне о'чень нра'вятся … ." if pl else "А'нне о'чень нра'вится … .",[n,x],"Lo que gusta no cambia de forma.",hab='gramatica'))
    fm={'m':"понра'вился",'f':"понра'вилась",'n':"понра'вилось",'p':"понра'вились"}
    add('gustar',op(f"Вчера' мне … {n}.",[fm[k]]+[v for q,v in fm.items() if q!=k][:2],"En pasado copia a lo que gustó.",hab='gramatica'))
    add('gustar',esc(f"{['Мне','Нам','Ей'][i%3]} не нра'{'вятся' if pl else 'вится'} {n}.","¿A quién y qué?",[f"{['A mí','A nosotros','A ella'][i%3]} no {'me' if i%3==0 else 'nos' if i%3==1 else 'le'} gusta{'n' if es.startswith(('estos','estas','los')) else ''} {es}",f"{['A ella','A mí','A nosotros'][i%3]} no {['le','me','nos'][i%3]} gusta{'n' if es.startswith(('estos','estas','los')) else ''} {es}"],"мне: a mí; нам: a nosotros; ей: a ella.",v='mf'[i%2],hab='escucha'))
# ---- concordancia ----
for i,l in enumerate("""m|дом|но'в|большо'й
f|маши'на|ста'р|кра'сная
n|окно'|но'в|большо'е
p|о'кна|но'в|больши'е
m|чемода'н|ста'р|тяжёлый
f|ку'ртка|но'в|тёплая
n|письмо'|стра'нн|коро'ткое
p|боти'нки|чёрн|гря'зные
f|дверь|бе'л|ста'рая
m|слова'рь|хоро'ш|большо'й
n|пальто'|чёрн|дли'нное
f|соба'ка|бе'л|ма'ленькая
p|ключи'|стра'нн|ма'ленькие
m|сосе'д|стра'нн|ти'хий
n|я'блоко|кра'сн|вку'сное
f|тетра'дь|си'н|то'лстая""".split('\n')):
    k,n,r,a2=l.split('|')
    end={'m':"ый",'f':"ая",'n':"ое",'p':"ые"}
    if r=="хоро'ш": end={'m':"ий",'f':"ая",'n':"ее",'p':"ие"}
    if r=="си'н": end={'m':"ий",'f':"яя",'n':"ее",'p':"ие"}
    g_={'m':"masculino",'f':"femenino",'n':"neutro",'p':"plural"}[k]
    add('concordancia',op(f"Э'то … {n}.",[r+end[k]]+[r+end[q] for q in 'mfnp' if q!=k][:2],f"{n} es {g_}.",hab='gramatica'))
    ch={'m':"Чей",'f':"Чья",'n':"Чьё",'p':"Чьи"}; my={'m':"мой",'f':"моя'",'n':"моё",'p':"мои'"}
    add('concordancia',op(f"… э'то {n}?",[ch[k]]+[v for q,v in ch.items() if q!=k][:2],f"{n} es {g_}: {ch[k].lower()}.",hab='gramatica'))
    add('concordancia',op(f"Э'то не твой! Э'то … {n}." if k=='m' else f"Осторо'жно, э'то … {n}!",[my[k]]+[v for q,v in my.items() if q!=k][:2],f"{n} es {g_}: {my[k]}.",hab='gramatica'))
# ---- tiempo ---- (imperf. pasado, perf. pasado, presente, futuro perf., complemento, español: hacía/hizo/hará)
for i,l in enumerate("""писа'л|написа'л|пишу'|напишу'|письмо'|una carta|escribí|escribiré|escribo
чита'л|прочита'л|чита'ю|прочита'ю|кни'гу|un libro|leí|leeré|leo
де'лал|сде'лал|де'лаю|сде'лаю|уро'ки|los deberes|hice|haré|hago
покупа'л|купи'л|покупа'ю|куплю'|хлеб|pan|compré|compraré|compro
гото'вил|пригото'вил|гото'влю|пригото'влю|у'жин|la cena|preparé|prepararé|preparo
смотре'л|посмотре'л|смотрю'|посмотрю'|фильм|una película|vi|veré|veo
открыва'л|откры'л|открыва'ю|откро'ю|окно'|la ventana|abrí|abriré|abro
учи'л|вы'учил|учу'|вы'учу|слова'|palabras|aprendí|aprenderé|aprendo
пил|вы'пил|пью|вы'пью|ко'фе|café|me tomé|me tomaré|tomo
получа'л|получи'л|получа'ю|получу'|посы'лку|un paquete|recibí|recibiré|recibo
пока'зывал|показа'л|пока'зываю|покажу'|фотогра'фию|una foto|enseñé|enseñaré|enseño
закрыва'л|закры'л|закрыва'ю|закро'ю|дверь|la puerta|cerré|cerraré|cierro""".split('\n')):
    ip,pp,pr,fu,c_,es,e1,e2,e3=l.split('|')
    add('tiempo',op(f"Я уже' … {c_}.",[pp,pr,fu],f"уже' y resultado: {pp}.",hab='gramatica'))
    add('tiempo',op(f"За'втра я обяза'тельно … {c_}.",[fu,pp,ip],f"Mañana, una vez: {fu}.",hab='gramatica'))
    add('tiempo',op(f"Ра'ньше я ка'ждый день … {c_}.",[ip,fu,pr],f"Costumbre en el pasado: {ip}.",hab='gramatica'))
    k=i%3; ru=[f"Я уже' {pp} {c_}.",f"Ве'чером я {fu} {c_}.",f"Сейча'с я {pr} {c_}."][k]; o3=[f"Ya {e1} {es}",f"Esta noche {e2} {es}",f"Ahora mismo {e3} {es}"]
    add('tiempo',esc(ru,"¿Qué dice?",[o3[k]]+[z for j,z in enumerate(o3) if j!=k],["уже': ya está hecho.","ве'чером: más tarde, futuro.","сейча'с: ahora."][k],v='mf'[i%2],hab='escucha'))
# ---- genitivo ----
for i,l in enumerate("""m|биле'т|биле'та|биле'тов|un boleto
f|кни'га|кни'ги|книг|un libro
m|стол|стола'|столо'в|una mesa
f|маши'на|маши'ны|маши'н|un carro
m|студе'нт|студе'нта|студе'нтов|un estudiante
f|ко'мната|ко'мнаты|ко'мнат|una habitación
n|письмо'|письма'|пи'сем|una carta
n|я'блоко|я'блока|я'блок|una manzana
m|вопро'с|вопро'са|вопро'сов|una pregunta
f|ча'шка|ча'шки|ча'шек|una taza
m|ключ|ключа'|ключе'й|una llave
f|оши'бка|оши'бки|оши'бок|un error
m|час|часа'|часо'в|una hora
f|мину'та|мину'ты|мину'т|un minuto""".split('\n')):
    k,n,g1,g5,es=l.split('|'); n2="две" if k=='f' else "два"
    if n not in("час","мину'та"): add('genitivo',op(f"У меня' нет … .",[g1,n,g5] if i%2 else [g1,n],f"нет y {g1}.",hab='gramatica'))
    add('genitivo',op(f"Здесь пять … ." if n not in("час","мину'та") else f"Мы жда'ли пять … .",[g5,g1,n],f"Desde 5: {g5}.",hab='gramatica'))
    add('genitivo',op(f"У нас то'лько {n2} … .",[g1,g5,n],f"Con 2, 3 y 4: {g1}.",hab='gramatica'))
for ru,q,ops in [("С вас две'сти со'рок рубле'й.","¿Cuánto hay que pagar?",["240","214","420"]),("По'езд ухо'дит в шесть три'дцать.","¿A qué hora sale el tren?",["6:30","6:13","7:30"]),("Мне три'дцать оди'н год.","¿Qué edad tiene?",["31","21","13"]),("До конца' уро'ка де'сять мину'т.","¿Cuánto falta?",["10 minutos","2 minutos","12 minutos"]),("В гру'ппе двена'дцать челове'к.","¿Cuántas personas hay?",["12","20","2"]),("Сы'ра нет, есть то'лько ма'сло.","¿Qué hay?",["Mantequilla","Queso","Las dos cosas"]),("Э'то сто'ит ты'сячу рубле'й.","¿Cuánto cuesta?",["1000","100","10 000"]),("Мой но'мер — пятьдеся'т семь.","¿Qué número es?",["57","75","507"])]:
    add('genitivo',esc(ru,q,ops,"Escúchalo otra vez despacio si se te escapó la cifra.",v='fm'[len(B)%2],hab='escucha'))

# ================= Simulacro A2 =================
S=[]
def s_(h_,x): x['hab']=h_; S.append(x); x['id']=f"sim-a2-{len(S)}"; x.setdefault('pat',None)
for q,ops,e,p in [
("Ле'том мы е'здили … .",["на мо'ре","на мо'ря","в мо'ря"],"е'здили: ¿куда'? На мо'ре.",'lugar'),
("Врач рабо'тает … .",["в поликли'нике","в поликли'нику","из поликли'ники"],"¿Где? В поликли'нике.",'lugar'),
("Они' прие'хали … вчера'.",["из Росси'и","в Росси'и","Росси'я"],"¿Отку'да? Из Росси'и.",'lugar'),
("По'сле рабо'ты я зайду' … .",["к роди'телям","у роди'телей","роди'тели"],"Hacia personas: к роди'телям.",'lugar'),
("Тури'стам … наш го'род.",["понра'вился","понра'вилась","понра'вились"],"го'род: понра'вился.",'gustar'),
("… ну'жно отдохну'ть.",["Вам","Вас","Вы"],"ну'жно va con вам.",'gustar'),
("Моему' сы'ну не нра'вится … .",["ка'ша","ка'шу","ка'ши"],"Lo que gusta no cambia.",'gustar'),
("Она' наде'ла … пла'тье.",["краси'вое","краси'вая","краси'вый"],"пла'тье es neutro.",'concordancia'),
("… э'то очки'?",["Чьи","Чей","Чья"],"очки' es plural.",'concordancia'),
("Кто … тебе' цветы'?",["подари'л","подари'ла","подари'ли"],"кто va con masculino.",'concordancia'),
("Когда' мы бы'ли ма'ленькими, мы ча'сто … в лес.",["ходи'ли","пошли'","пойдём"],"Costumbre: ходи'ли.",'tiempo'),
("Я … э'то упражне'ние за пять мину'т. Вот оно'!",["сде'лал","де'лал","де'лаю"],"Resultado: сде'лал.",'tiempo'),
("На сле'дующей неде'ле они' … в Москву'.",["пое'дут","пое'хали","е'здили"],"Futuro: пое'дут.",'tiempo'),
("У нас нет … .",["соба'ки","соба'ка","соба'ку"],"нет соба'ки.",'genitivo'),
("Я живу' здесь уже' шесть … .",["ме'сяцев","ме'сяца","ме'сяц"],"Desde 5: ме'сяцев.",'genitivo'),
("Я хочу' стать … .",["врачо'м","врач","врача'"],"стать va con «como médico»: врачо'м.",None),
("Она' пьёт чай … .",["с лимо'ном","с лимо'на","лимо'н"],"Con: с лимо'ном.",None),
("Я не пошёл в шко'лу, … боле'л.",["потому' что","поэ'тому","что'бы"],"La causa: потому' что.",None)]: s_('gramatica',op(q,ops,e,p))
for t,q,ops,e in [
("Дороги'е го'сти! За'втрак с семи' до десяти' часо'в на пе'рвом этаже'. Ключ, пожа'луйста, оставля'йте у администра'тора.","¿Dónde se dejan las llaves?",["En recepción","En la habitación","En el comedor"],"у администра'тора."),
("Приве'т! Я уже' купи'л биле'ты, места' хоро'шие. Нача'ло в семь, но дава'й встре'тимся в шесть у вхо'да. Анто'н","¿A qué hora se encuentran?",["A las seis","A las siete","A las cinco"],"встре'тимся в шесть."),
("Моя' сестра' живёт в дере'вне. У неё большо'й дом и три соба'ки. Она' не лю'бит го'род: говори'т, что там сли'шком шу'мно.","¿Por qué no le gusta la ciudad?",["Por el ruido","Por los perros","Porque es cara"],"сли'шком шу'мно."),
("Продаю' велосипе'д. Почти' но'вый, ката'лся то'лько одно' ле'то. Цена' — во'семь ты'сяч. Звони'те по'сле шести'.","¿Cuándo hay que llamar?",["Después de las seis","Por la mañana","Solo en verano"],"по'сле шести'."),
("Вчера' в музе'е бы'ло ма'ло люде'й. Мы до'лго смотре'ли карти'ны, а пото'м пи'ли ко'фе в ма'леньком кафе' на пе'рвом этаже'.","¿Qué hicieron después de ver los cuadros?",["Tomaron café","Se fueron a casa","Compraron un cuadro"],"пи'ли ко'фе."),
("Уважа'емые пассажи'ры! По'езд но'мер два'дцать опа'здывает на со'рок мину'т.","¿Qué pasa con el tren?",["Llega con 40 minutos de retraso","Sale en 20 minutos","Está cancelado"],"опа'здывает на со'рок мину'т."),
("Ми'ша, я у врача'. Ничего' стра'шного, про'сто боли'т зуб. Ве'чером бу'ду до'ма. Суп в холоди'льнике.","¿Qué le pasa a quien escribe?",["Le duele un diente","Tiene fiebre","Se rompió un brazo"],"боли'т зуб."),
("Я учу' ру'сский уже' год. Снача'ла бы'ло о'чень тру'дно, а тепе'рь я понима'ю пе'сни и немно'го говорю'.","¿Cómo va ahora?",["Entiende canciones y habla un poco","No entiende nada","Dejó de estudiar"],"тепе'рь я понима'ю пе'сни.")]: s_('lectura',op(q,ops,e,None,texto=t))
for ru,q,ops,e,v in [
("Извини'те, вы не зна'ете, где остано'вка? – Вон там, спра'ва от магази'на.","¿Dónde está la parada?",["A la derecha de la tienda","A la izquierda de la tienda","Detrás de la tienda"],"спра'ва от магази'на.",'f'),
("Дава'й пойдём не в кино', а в парк. Сего'дня тако'е со'лнце!","¿A dónde quiere ir?",["Al parque","Al cine","A casa"],"не в кино', а в парк.",'m'),
("Я сего'дня не обе'дал: не' было вре'мени.","¿Por qué no almorzó?",["No tuvo tiempo","No tenía hambre","No había comida"],"не' было вре'мени.",'m'),
("Мой сын хо'чет стать врачо'м, а дочь ещё не зна'ет.","¿Quién quiere ser médico?",["El hijo","La hija","Los dos"],"сын хо'чет стать врачо'м.",'f'),
("Магази'н рабо'тает с девяти' до восьми', а в воскресе'нье закры'т.","¿Qué día no abre?",["El domingo","El sábado","El lunes"],"в воскресе'нье закры'т.",'f'),
("Я звони'ла тебе' весь день! – Прости', телефо'н был до'ма.","¿Por qué no contestó?",["Dejó el teléfono en casa","Perdió el teléfono","Estaba durmiendo"],"телефо'н был до'ма.",'f'),
("Снача'ла иди'те пря'мо, пото'м нале'во. Библиоте'ка бу'дет ря'дом с ба'нком.","¿Junto a qué está la biblioteca?",["Al banco","A la farmacia","Al parque"],"ря'дом с ба'нком.",'m'),
("За'втра бу'дет тепло', но ве'чером пойдёт дождь.","¿Cómo será la noche de mañana?",["Lluviosa","Fría y seca","Con nieve"],"ве'чером пойдёт дождь.",'f')]: s_('escucha',esc(ru,q,ops,e,None,v))

# ================= Pronunciación =================
def par(a,b,ea,eb): return {"a":{"ru":a,"es":ea,"v":"f"},"b":{"ru":b,"es":eb,"v":"f"}}
def fr_(ru,es,v='f'): return {"ru":ru,"es":es,"v":v}
PRON=[
{"id":"acento","t":"La vocal que manda","idea":"En ruso una sílaba suena más larga y fuerte, y las demás se encogen. Por eso la о sin acento se oye casi como una a: молоко' suena «malakó».","truco":"Di la sílaba con acento un poco más larga de lo que te pide el cuerpo.","oye":[["за'мок","замо'к"]],"pares":[],"frases":[fr_("молоко'","leche"),fr_("хорошо'","bien"),fr_("Мо'жно окно'?","¿Puedo (abrir) la ventana?"),fr_("Она' говори'т о'чень хорошо'.","Ella habla muy bien.")]},
{"id":"y","t":"La ы","idea":"No existe en español. Pon la boca como para decir «i», pero lleva la lengua hacia atrás, como si fueras a decir «u» sin redondear los labios.","truco":"Di «u», deja la lengua quieta y estira los labios en una sonrisa.","pares":[par("мы","ми","nosotros","mi (nota musical)"),par("был","бил","estuvo","golpeaba"),par("мы'ло","ми'ло","jabón","con gracia, qué lindo"),par("ты'кать","ти'кать","señalar","hacer tic-tac")],"frases":[fr_("Мы бы'ли там.","Estuvimos allí."),fr_("Ты слы'шишь?","¿Oyes?"),fr_("Вы'ход здесь.","La salida está aquí.",'m')]},
{"id":"blandas","t":"Consonantes blandas","idea":"La ь no suena: ablanda la consonante de antes. La lengua sube hacia el paladar, como en la ñ de «año» o en «mario» dicho rápido. Cambia el significado.","truco":"Piensa en una «i» muy cortita pegada al final, sin llegar a decirla.","pares":[par("брат","брать","hermano","tomar"),par("у'гол","у'голь","rincón","carbón"),par("мел","мель","tiza","banco de arena"),par("стал","сталь","se volvió","acero"),par("мат","мать","jaque mate","madre")],"frases":[fr_("Пять рубле'й.","Cinco rublos."),fr_("Моя' мать не спит.","Mi madre no duerme.",'m'),fr_("О'чень жаль.","Qué lástima.")]},
{"id":"sh","t":"ш, щ, ч, ж","idea":"ш es una «sh» grave, con la lengua atrás. щ es más larga y sonriente, como pidiendo silencio con suavidad. ч es nuestra «ch». ж es la vibrante de ш: como una abeja.","truco":"Para ш baja el tono; para щ, sonríe.","pares":[par("прошу'","прощу'","pido","perdonaré"),par("плач","плащ","llanto","impermeable"),par("шар","жар","globo, bola","calor, fiebre"),par("шить","жить","coser","vivir")],"frases":[fr_("Что ещё?","¿Qué más?"),fr_("Я живу' на тре'тьем этаже'.","Vivo en el tercer piso.",'m'),fr_("Хорошо', жду тебя'.","Bien, te espero.")]},
{"id":"finales","t":"El final se apaga","idea":"Al final de palabra, б, д, г, в, з, ж pierden la voz: друг suena «druk», хлеб suena «jlep». Por eso код y кот suenan igual.","truco":"No fuerces la consonante final: déjala seca y corta.","pares":[],"frases":[fr_("друг","amigo"),fr_("хлеб","pan"),fr_("Мой друг ест хлеб.","Mi amigo come pan.",'m'),fr_("Сне'га нет, но есть лёд.","No hay nieve, pero hay hielo.")]},
{"id":"preguntas","t":"Preguntar con la voz","idea":"Muchas preguntas se escriben igual que la frase. Solo cambia la voz: sube de golpe en la palabra que preguntas y luego cae. En español subimos al final; en ruso, en la palabra clave.","truco":"Salta en la sílaba con acento de la palabra importante y suelta el resto.","pares":[],"frases":[fr_("Ты до'ма.","Estás en casa."),fr_("Ты до'ма?","¿Estás en casa?"),fr_("Он пришёл?","¿Llegó?",'m'),fr_("Ты зна'ешь А'нну?","¿Conoces a Anna?")]}]
for p_ in PRON: p_.pop('oye',None)

# ================= Tarjetas nuevas =================
def nuevas():
    fr("Мне хо'лодно.","Tengo frío.","Literalmente, «a mí, frío». Igual: мне жа'рко, мне ску'чно, мне стра'шно.","patio","gustar")
    fr("Я скоро бу'ду.".replace("скоро","ско'ро"),"Llego pronto.","Es un «estaré pronto». En un chat basta con: Ско'ро бу'ду.","metro","tiempo",'m')
    fr("Как тебя' зову'т?","¿Cómo te llamas?","Literalmente, «¿cómo te llaman?». Se contesta: Меня' зову'т…")
    fr("Я ничего' не понима'ю.","No entiendo nada.","ничего' y не van juntos, como nuestro «no entiendo nada».","ventana",None,'m')
    fr("Мо'жно войти'?","¿Se puede pasar?","Мо'жно, con tono de pregunta, pide permiso para casi todo.","puerta")
    fr("У меня' боли'т голова'.","Me duele la cabeza.","боли'т para una cosa, боля'т para varias: боля'т но'ги.","noche")
    fr("Ско'лько сейча'с вре'мени?","¿Qué hora es?","También se oye кото'рый час?, un poco más clásico.","reloj","genitivo",'m')
    fr("Мне э'то не ну'жно.","No necesito esto.","ну'жно también va con мне.",None,"gustar")
    fr("Я почти' зако'нчил.","Casi he terminado.","Una mujer dice зако'нчила.","reloj","tiempo",'m')
    fr("Дай мне, пожа'луйста, во'ду.","Dame el agua, por favor.","Con desconocidos: да'йте.","te")
    oi("Чья э'то соба'ка?",["¿De quién es este perro?","¿Dónde está el perro?","¿Qué perro es este?"],"чья: de quién, porque соба'ка es femenina.","patio","concordancia",'m')
    oi("Он вернётся че'рез неде'лю.",["Volverá en una semana","Volvió hace una semana","Se fue por una semana"],"че'рез: dentro de. неде'лю наза'д: hace una semana.",None,"tiempo")
    oi("Мне на'до рабо'тать.",["Tengo que trabajar","Me gusta trabajar","No voy a trabajar"],"мне на'до: tengo que.",None,"gustar",'m')
    oi("Биле'тов бо'льше нет.",["Ya no hay boletos","Hay más boletos","Los boletos son grandes"],"бо'льше нет: ya no hay.","tren","genitivo")
    oi("Она' ста'рше меня' на два го'да.",["Es dos años mayor que yo","Tiene dos años","Es dos años menor que yo"],"ста'рше: mayor.",None,None,'m')
    oi("Выключи свет, пожа'луйста.".replace("Выключи","Вы'ключи"),["Apaga la luz, por favor","Enciende la luz, por favor","Cierra la puerta, por favor"],"вы'ключи: apaga. включи': enciende.","noche")
    oi("Я уже' не хочу' есть.",["Ya no tengo hambre","Ya comí dos veces","Todavía quiero comer"],"уже' не: ya no.","te","tiempo",'m')
    oi("Тебе' кто'-то звони'л.",["Alguien te llamó","Llamaste a alguien","Nadie te llamó"],"тебе': a ti.","telefono","tiempo")
    tr("Tengo hambre","У меня есть голод","Я хочу' есть.","El hambre no se tiene: «quiero comer». También: я голо'дный.",None)
    tr("No tengo hermanos","У меня нет брат","У меня' нет бра'та.","Después de нет, la palabra cambia.","genitivo")
    tr("Una taza nueva","новый чашка","но'вая ча'шка","ча'шка termina en -а: femenina.","concordancia")
    tr("Ayer leí un libro entero","Вчера я прочитаю книгу","Вчера' я прочита'л кни'гу.","прочита'ю es futuro: «leeré».","tiempo")
    tr("Me llamo Ana","Мне зовут Ана","Меня' зову'т А'на.","зову'т es «llaman», y a quien llaman es меня'.",None)
    tr("Estoy de acuerdo","Я есть согласен","Я согла'сен.","Una mujer dice согла'сна. Y sin «ser».","concordancia")
    di("En la puerta",[('f',"Кто там?","¿Quién es?"),('m',"Э'то я, Марк.","Soy yo, Mark."),('f',"Заходи', не закры'то.","Pasa, no está cerrado.")],"Заходи' es para alguien de confianza. A los demás: заходи'те.","puerta")
    di("Se fue la luz",[('m',"Что случи'лось?","¿Qué pasó?"),('f',"Све'та нет.","No hay luz."),('m',"А где свеча'?","¿Y dónde está la vela?"),('f',"В шкафу', сле'ва.","En el armario, a la izquierda.")],"све'та нет: otra vez нет cambia la palabra.","noche","genitivo")
    di("¿Te gustó?",[('f',"Ну как фильм?","Bueno, ¿y la película?"),('m',"Понра'вился. Но бы'ло стра'шно.","Me gustó. Pero daba miedo."),('f',"Ты же лю'бишь ужа'стики!","¡Si a ti te encantan las de terror!")],"ужа'стик: película de terror, en confianza.","ventana","gustar")
    di("En la caja",[('f',"Ка'рта и'ли нали'чные?","¿Tarjeta o efectivo?"),('m',"Ка'рта.","Tarjeta."),('f',"Паке'т ну'жен?","¿Necesita bolsa?"),('m',"Нет, спаси'бо.","No, gracias.")],"Te lo preguntarán en cada tienda.",None)
    cu("El té, siempre","Cuando llegan visitas se pone agua a hervir casi por reflejo. Invitar a té es invitar a conversar, y suele venir con algo dulce.","Чай бу'дешь?","¿Quieres té?","te")
    cu("Nombre, patronímico, apellido","El segundo nombre sale del padre: Ива'нович es hijo de Iván; Ива'новна, hija. Usar nombre y patronímico es la forma respetuosa.","Как ва'ше о'тчество?","¿Cuál es su patronímico?",None)
    cu("No se saluda en el umbral","Hay quien cree que dar la mano o pasar algo a través de la puerta trae mala suerte. Primero se entra.","Не че'рез поро'г!","¡No a través del umbral!","puerta")
    cu("La dacha","Muchas familias tienen una casita fuera de la ciudad. En verano se va a plantar, asar carne y no hacer nada.","Ле'том мы живём на да'че.","En verano vivimos en la dacha.","patio")
    je("Капе'ц.","Qué desastre.","Sirve para sorpresa o frustración. Informal, no es una grosería.")
    je("Я в шо'ке.","Estoy en shock.","шок, del francés. Se usa hasta para cosas pequeñas.")
    je("Без поня'тия.","Ni idea.","Literalmente, «sin concepto».")
    mi("Отраже'ние","noche",[("Я смотрю' в окно'. Там темно'.","Miro por la ventana. Está oscuro."),("Я ви'жу своё лицо'.","Veo mi cara."),("Я улыба'юсь.","Sonrío."),("Лицо' в окне' не улыба'ется.","La cara de la ventana no sonríe.")])
    mi("Но'вый сосе'д","puerta",[("У нас но'вый сосе'д.","Tenemos un vecino nuevo."),("Он о'чень ве'жливый и ти'хий.","Es muy educado y callado."),("Ка'ждое у'тро он говори'т мне: «До'брое у'тро!»","Cada mañana me dice: «¡Buenos días!»."),("Вчера' я узна'л, что кварти'ра пуста'я уже' год.","Ayer supe que el apartamento lleva un año vacío.")])
    mi("После'дний по'езд","metro",[("Я сижу' в после'днем по'езде.","Voy en el último tren."),("В ваго'не то'лько я и ста'рая же'нщина.","En el vagón solo estamos una anciana y yo."),("Она' говори'т: «Не выходи' на сле'дующей ста'нции».","Ella dice: «No bajes en la próxima estación»."),("Но по'езд не остана'вливается. Тако'й ста'нции нет.","Pero el tren no se detiene. Esa estación no existe.")])
    mi("Сообще'ние","telefono",[("Но'чью мне пришло' сообще'ние: «Ты спишь?»","De noche me llegó un mensaje: «¿Duermes?»."),("Я написа'л: «Нет. Кто э'то?»","Escribí: «No. ¿Quién es?»."),("«Посмотри' под крова'ть».","«Mira debajo de la cama»."),("Я посмотре'л. Там лежи'т мой ста'рый телефо'н.","Miré. Allí está mi teléfono viejo.")])
