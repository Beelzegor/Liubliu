"""Los números: piezas, audios y frases para practicar. Todo sale de unas pocas reglas."""
from base import cu,oi,di,mi,tr
def F(ru,es,v='f'): return {"ru":ru,"es":es,"v":v}
U="ноль оди'н два три четы'ре пять шесть семь во'семь де'вять де'сять оди'ннадцать двена'дцать трина'дцать четы'рнадцать пятна'дцать шестна'дцать семна'дцать восемна'дцать девятна'дцать".split()
D="_ _ два'дцать три'дцать со'рок пятьдеся'т шестьдеся'т се'мьдесят во'семьдесят девяно'сто".split()
C="_ сто две'сти три'ста четы'реста пятьсо'т шестьсо'т семьсо'т восемьсо'т девятьсо'т".split()
def ru(n):
    if n==1000: return "ты'сяча"
    p=[]
    if n>=100: p.append(C[n//100]); n%=100
    if n>=20:
        p.append(D[n//10]); n%=10
        if n: p.append(U[n])
    elif n or not p: p.append(U[n])
    return ' '.join(p)
def forma(n,a,b,c):
    if n%100 in(11,12,13,14): return c
    return {1:a,2:b,3:b,4:b}.get(n%10,c)
PREC=[12,15,19,21,24,28,32,33,40,41,44,46,50,51,53,54,57,60,62,65,68,70,73,76,80,82,85,87,90,91,94,95,99]
EDAD=[11,12,14,15,18,19,20,21,22,25,28,30,31,33,36,40,42,44,50,53,61,67,70,84,90,99]
NUM={"n":[F(ru(i),str(i),'fm'[i%2]) for i in range(101)],"cien":[F(ru(i*100),str(i*100),'fm'[i%2]) for i in range(2,10)],"mil":F(ru(1000),"1000"),
"precio":[{"n":n,**F(f"С вас {ru(n)} {forma(n,'рубль','рубля'+chr(39),'рубле'+chr(39)+'й')}.",f"Son {n} {'rublo' if n==1 else 'rublos'}.",'f')} for n in PREC],
"edad":[{"n":n,**F(f"Мне {ru(n)} {forma(n,'год','го'+chr(39)+'да','лет')}.",f"Tengo {n} años.",'mf'[i%2])} for i,n in enumerate(EDAD)],
"cl":{"apto":F("Кварти'ра но'мер…","Apartamento número…",'m'),"casa":F("Дом но'мер…","Casa número…"),"vive":F("Э'тот челове'к живёт в кварти'ре но'мер…","Esa persona vive en el apartamento número…"),"todo":F("Всё пра'вильно. Приходи'те ещё!","Todo correcto. ¡Vuelva pronto!"),
 "mas":F("Кто бо'льше?","¿Quién da más?",'m'),"vendido":F("Про'дано!","¡Vendido!",'m'),"aqui":F("Внима'ние! Слу'шайте но'мер.","¡Atención! Escuche el número.",'m'),"finr":F("Коне'ц связи'.","Fin de la transmisión.",'m')}}
# ---------- máquina de frases ----------
DA=[("Мне","A mí me"),("Тебе'","A ti te"),("Ему'","A él le"),("Ей","A ella le"),("Нам","A nosotros nos"),("Вам","A ustedes les"),("Им","A ellos les")]
GE=[("У меня'","Yo"),("У тебя'","Tú"),("У него'","Él"),("У неё","Ella"),("У нас","Nosotros"),("У вас","Ustedes"),("У них","Ellos")]
TEN=["tengo","tienes","tiene","tiene","tenemos","tienen","tienen"]; NEC=["Necesito","Necesitas","Él necesita","Ella necesita"]
NOM=[("Я","Yo"),("Ты","Tú"),("Он","Él"),("Мы","Nosotros"),("Вы","Ustedes"),("Они'","Ellos")]
IDU="иду' идёшь идёт идём идёте иду'т".split(); VOY="Voy Vas Va Vamos Van Van".split(); HO="хочу' хо'чешь хо'чет хоти'м хоти'те хотя'т".split(); QU="Quiero Quieres Quiere Queremos Quieren Quieren".split()
MAQ=[]
def maq(id,t,niv,regla,ruedas,fr): MAQ.append(dict(id=id,t=t,niv=niv,regla=regla,ruedas=ruedas,frases=[dict(p=list(p),**F(' '.join(p)+'.',es,'fm'[i%2])) for i,(p,es) in enumerate(fr)]))
X=[("нра'вится","ко'фе","gusta el café"),("нра'вится","э'та пе'сня","gusta esta canción"),("нра'вятся","коты'","gustan los gatos")]
maq("gustar","A alguien le gusta algo",1,"A quién + нра'вится + lo que gusta. Con varias cosas, нра'вятся. La persona nunca cambia el verbo.",[[a for a,_ in DA],["нра'вится","нра'вятся"],[x[1] for x in X]],[((a,v,c),f"{e} {s}.") for a,e in DA for v,c,s in X])
X=[("есть","кот","un gato",""),("нет","кота'","gato","no "),("есть","вре'мя","tiempo",""),("нет","вре'мени","tiempo","no ")]
maq("tener","Alguien tiene o no tiene",1,"У + quién + есть + algo. Para negar, нет, y el final de la cosa cambia: кот, нет кота'.",[[a for a,_ in GE],["есть","нет"],[x[1] for x in X]],[((a,v,c),f"{e} {n}{TEN[i]} {s}.") for i,(a,e) in enumerate(GE) for v,c,s,n in X])
TI=["Tengo","Tienes","Él tiene","Ella tiene","Tenemos","Ustedes tienen","Ellos tienen"]
X=[(21,"год"),(23,"го'да"),(35,"лет")]
maq("edad","Cuántos años tiene",2,"A quién + número + año. Manda la última palabra del número: оди'н год; два, три, четы'ре го'да; desde пять, лет.",[[a for a,_ in DA],[ru(n) for n,_ in X],["год","го'да","лет"]],[((a,ru(n),y),f"{TI[i]} {n} años.") for i,(a,_) in enumerate(DA) for n,y in X])
X=[("ну'жен","биле'т","un boleto"),("нужна'","по'мощь","ayuda"),("ну'жно","вре'мя","tiempo"),("нужны'","де'ньги","dinero")]
maq("necesitar","Alguien necesita algo",2,"A quién + ну'жен, нужна', ну'жно o нужны' + algo. La palabra del medio copia el género de la cosa.",[[a for a,_ in DA[:4]],[x[0] for x in X],[x[1] for x in X]],[((a,v,c),f"{NEC[i]} {s}.") for i,(a,_) in enumerate(DA[:4]) for v,c,s in X])
X=[("в шко'лу","a la escuela"),("домо'й","a casa"),("к врачу'","al médico")]
maq("ir","Alguien va a un sitio",2,"Quién + идти' + a dónde. A un lugar, в; a una persona, к; a casa, solo домо'й.",[[a for a,_ in NOM],IDU,[x[0] for x in X]],[((a,IDU[i],c),f"{e} {VOY[i].lower()} {s}.") for i,(a,e) in enumerate(NOM) for c,s in X])
X=[("спать","dormir"),("есть","comer")]
maq("querer","Alguien quiere hacer algo",3,"Quién + хоте'ть + verbo sin cambiar. хоте'ть es raro: en singular va con ч; en plural, con т.",[[a for a,_ in NOM],HO,[x[0] for x in X]],[((a,HO[i],c),f"{e} {QU[i].lower()} {s}.") for i,(a,e) in enumerate(NOM) for c,s in X])
X=[("понра'вился","фильм","gustó la película"),("понра'вилась","пе'сня","gustó la canción"),("понра'вилось","кафе'","gustó el café (el local)"),("понра'вились","пода'рки","gustaron los regalos")]
maq("gusto","A alguien le gustó algo",3,"A quién + понра'вился, -лась, -лось o -лись + lo que gustó. El verbo copia el género de la cosa, no el de la persona.",[[a for a,_ in DA[:4]],[x[0] for x in X],[x[1] for x in X]],[((a,v,c),f"{e} {s}.") for a,e in DA[:4] for v,c,s in X])
NUM["maq"]=MAQ
# ---------- tarjetas ----------
def tarjetas():
    for l in '''11 es «uno sobre diez»|-надцать es на де'сять dicho deprisa: «sobre diez». Así, двена'дцать es «dos sobre diez», y de ahí salen todos hasta el 19.|пятна'дцать|15: пят + на + дцать|reloj
Dos dieces, tres dieces|Ese mismo -дцать, sin на, es «diez» a secas: два'дцать es «dos dieces» y три'дцать, «tres dieces».|два'дцать|20: два + дцать|
Cinco dieces|Del 50 al 80 pones el número y -десят: пятьдеся'т, шестьдеся'т, се'мьдесят, во'семьдесят. Es casi la palabra де'сять entera.|пятьдеся'т|50: пять + десят|
Los dos rebeldes|De las decenas, solo dos no siguen la fórmula: со'рок (40) y девяно'сто (90). Apréndete esas dos y las demás se arman solas.|со'рок, девяно'сто|40, 90|noche
Sin «y»|En español dices «cincuenta y tres». En ruso las pones juntas, sin nada en medio: пятьдеся'т три.|пятьдеся'т три|53: cincuenta tres|
El 28 por piezas|два'дцать (20) y во'семь (8): два'дцать во'семь. Cambia la última y tienes 21, 22, 23… hasta 29.|два'дцать во'семь|28|
El 44 suena a trabalenguas|со'рок es la pieza rebelde; четы'ре, la de siempre. 44 es со'рок четы'ре y 45, со'рок пять.|со'рок четы'ре|44|
¿15 o 50?|Escucha la cola. Si oyes -на'дцать, es del 11 al 19. Si oyes -деся'т, son decenas: пятна'дцать es 15 y пятьдеся'т, 50.|Не пятна'дцать, а пятьдеся'т.|No quince, sino cincuenta.|telefono
¿12 o 20?|двена'дцать lleva на: «dos sobre diez», 12. два'дцать no lo lleva: «dos dieces», 20. Esa sílaba lo decide todo.|Не двена'дцать, а два'дцать.|No doce, sino veinte.|reloj
Cien, doscientos, quinientos|100 es сто. Luego hay tres colas: две'сти; три'ста y четы'реста; y de 500 a 900, siempre -сот: пятьсо'т, шестьсо'т…|пятьсо'т|500: пять + сот|
Números largos|Se leen de izquierda a derecha, pieza a pieza: 347 es три'ста со'рок семь. Nunca hay «y».|три'ста со'рок семь|347|
La letra ь se muda|Hasta el 30, la ь va al final: пятна'дцать. Del 50 al 80 va en medio: пятьдеся'т. Al escribir, es la pista para no confundirlos.|шестна'дцать, шестьдеся'т|16, 60|
Un rublo, dos rublos, cinco rublos|Mira la última palabra del número. Con оди'н: рубль. Con два, три, четы'ре: рубля'. Con las demás: рубле'й.|Два'дцать оди'н рубль, два'дцать пять рубле'й.|21 rublos, 25 rublos.|te
Del 11 al 14, ojo|Acaban en -надцать, así que no cuentan como «uno» ni «dos»: оди'ннадцать рубле'й, двена'дцать лет.|Мне двена'дцать лет.|Tengo doce años.|
Teléfonos a trozos|Los números de teléfono se dicen en grupos: tres cifras, tres, dos y dos. Por eso conviene reconocer decenas de golpe.|со'рок пять, шестьдеся'т семь|45, 67|telefono
Cuarenta cuarentas|со'рок es tan raro que nadie sabe del todo de dónde viene. Una teoría: era un fardo de cuarenta pieles, lo justo para un abrigo.|со'рок|40|puerta
El número de los chistes|En los chistes rusos, el número que más sale es el 40: es la graduación típica del vodka y también la de una buena helada.|Ми'нус со'рок!|¡Cuarenta bajo cero!|ventana'''.split('\n'):
        t,es,r,s,e=l.split('|'); cu(t,es,r,s,e or None)
    for l in '''Кварти'ра пятьдеся'т три.|Apartamento 53|Apartamento 15|Apartamento 35|пятьдеся'т: cinco dieces, 50. Y три, 3.|puerta|f
Мне два'дцать во'семь лет.|Tengo 28 años|Tengo 18 años|Tengo 82 años|два'дцать во'семь: 20 y 8. 18 sería восемна'дцать.||m
С вас со'рок четы'ре рубля'.|Son 44 rublos|Son 14 rublos|Son 404 rublos|со'рок es 40, la pieza rebelde.|te|f
Авто'бус но'мер двена'дцать.|Autobús 12|Autobús 20|Autobús 2|Lleva на: «dos sobre diez».|patio|m
По'езд че'рез шестьдеся'т мину'т.|El tren sale en 60 minutos|El tren sale en 16 minutos|El tren sale en 6 minutos|-десят: seis dieces.|tren|f
Здесь девяно'сто девя'ть страни'ц.|Aquí hay 99 páginas|Aquí hay 19 páginas|Aquí hay 90 páginas|девяно'сто es el otro rebelde: 90.||f
Моему' отцу' пятьдеся'т оди'н год.|Mi padre tiene 51 años|Mi padre tiene 15 años|Mi padre tiene 61 años|Acaba en оди'н, por eso год.||m
Э'то сто'ит три'ста рубле'й.|Cuesta 300 rublos|Cuesta 30 rublos|Cuesta 13 rublos|-ста: cientos.|te|f
Я живу' на семна'дцатом этаже'.|Vivo en el piso 17|Vivo en el piso 7|Vivo en el piso 70|Lleva -надцат-: siete sobre diez.|ascensor|m
Сто два'дцать челове'к.|120 personas|112 personas|20 personas|сто, 100, y два'дцать, 20.|metro|f'''.split('\n'):
        a,c1,c2,c3,x,e,v=l.replace("девя'ть","де'вять").split('|'); oi(a,[c1,c2,c3],x,e or None,None,v)
    for es,mal,r,x in [("Veintiocho","двадцать и восемь","два'дцать во'семь","Sin и: las piezas van seguidas."),("Cuarenta","четырдесят","со'рок","Por la fórmula debería existir, pero 40 va por libre: со'рок."),("Tengo 21 años","Мне двадцать один лет","Мне два'дцать оди'н год.","Manda la última palabra: оди'н год."),("Veintidós chicas","двадцать два девушки","два'дцать две де'вушки","Con femenino, два pasa a две, también dentro de un número largo.")]: tr(es,mal,r,x,"genitivo")
    di("¿Cuánto es?",[('f',"С вас пятьдеся'т рубле'й.","Son cincuenta rublos."),('m',"Пятна'дцать?","¿Quince?"),('f',"Пятьдеся'т.","Cincuenta."),('m',"Жаль.","Lástima.")],"-на'дцать o -деся'т: 35 rublos de diferencia.","te")
    di("El autobús correcto",[('m',"Э'то два'дцать восьмо'й?","¿Este es el 28?"),('f',"Нет, со'рок восьмо'й.","No, el 48."),('m',"А где два'дцать восьмо'й?","¿Y dónde está el 28?"),('f',"Уже' уе'хал.","Ya se fue.")],"Para autobuses se usa «vigésimo octavo»: solo cambia la última pieza.","patio")
    di("¿Cuántos años tienes?",[('f',"Ско'лько вам лет?","¿Cuántos años tiene?"),('m',"Три'дцать де'вять.","Treinta y nueve."),('f',"Вы э'то говори'ли год наза'д.","Eso dijo hace un año."),('m',"Я не меня'ю мне'ние.","No cambio de opinión.")],"Para la edad basta con el número: la palabra лет se entiende.","te")
    mi("Обра'тный счёт","noche",[("По ра'дио го'лос счита'ет: пять, четы'ре, три, два…","En la radio una voz cuenta: cinco, cuatro, tres, dos…"),("На сло'ве «оди'н» свет пога'с.","Al decir «uno», se fue la luz."),("Го'лос сказа'л: «Тепе'рь ты».","La voz dijo: «Ahora tú».")])
    mi("Со'рок ступе'ней","ascensor",[("Ка'ждый день я счита'ю ступе'ни. Их со'рок.","Cada día cuento los escalones. Son cuarenta."),("Сего'дня их со'рок одна'.","Hoy son cuarenta y uno."),("После'дняя была' тёплая.","El último estaba tibio.")])
