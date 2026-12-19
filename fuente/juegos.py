"""Frases de los minijuegos. La app las combina; aquí solo está lo que se oye."""
def F(ru,es,v='f'): return {"ru":ru,"es":es,"v":v}
V=lambda i:'fm'[i%2]
# ---------- ascensor ----------
PISOS='''пе'рвый|пе'рвом|primero
второ'й|второ'м|segundo
тре'тий|тре'тьем|tercero
четвёртый|четвёртом|cuarto
пя'тый|пя'том|quinto
шесто'й|шесто'м|sexto
седьмо'й|седьмо'м|séptimo
восьмо'й|восьмо'м|octavo
девя'тый|девя'том|noveno
деся'тый|деся'том|décimo
оди'ннадцатый|оди'ннадцатом|undécimo
двена'дцатый|двена'дцатом|duodécimo'''.split('\n')
asc=[]
for i,l in enumerate(PISOS):
    a,b,e=l.split('|'); ap={'primero':'primer','tercero':'tercer'}.get(e,e)
    asc.append({"n":i+1,"pide":F(f"На {a}, пожа'луйста.",f"Al {e}, por favor.",V(i)),"vive":F(f"Я живу' на {b} этаже'.",f"Vivo en el {ap} piso.",V(i+1)),
      "antes":F(f"Снача'ла на {a}.",f"Primero, al {e}."),"luego":F(f"Пото'м на {a}.",f"Luego, al {e}.")})
# ---------- la habitación: gato y cuarto cerrado ----------
# id | está | va | encima/debajo en español | busca (acusativo) | contraste (id del lugar negado)
LUG='''mesa|на столе'|пры'гнул на стол|sobre la mesa|на стол|bajomesa
bajomesa|под столо'м|зале'з под стол|debajo de la mesa|под стол|mesa
cama|на крова'ти|пры'гнул на крова'ть|en la cama|на крова'ть|bajocama
bajocama|под крова'тью|зале'з под крова'ть|debajo de la cama|под крова'ть|cama
sobrearmario|на шкафу'|зале'з на шкаф|encima del armario|на шкаф|armario
armario|в шкафу'|зале'з в шкаф|dentro del armario|в шкаф|trasarmario
trasarmario|за шка'фом|пошёл за шкаф|detrás del armario|за шкаф|sobrearmario
caja|в коро'бке|пры'гнул в коро'бку|en la caja|в коро'бку|sillon
ventana|на окне'|пры'гнул на окно'|en la ventana|на окно'|puerta
sillon|в кре'сле|пры'гнул в кре'сло|en el sillón|в кре'сло|trassillon
trassillon|за кре'слом|пошёл за кре'сло|detrás del sillón|за кре'сло|sillon
puerta|у две'ри|пошёл к две'ри|junto a la puerta|к две'ри|ventana'''.split('\n')
D_={l.split('|')[0]:l.split('|') for l in LUG}
cuarto=[]
for i,l in enumerate(LUG):
    k,esta,va,es,bus,no=l.split('|')
    x={"k":k,"es":es,"lugar":esta,"esta":F(f"Кот {esta}.",f"El gato está {es}.",V(i)),
       "va":F(f"Кот {va}.",{"puerta":"El gato fue hacia la puerta.","trasarmario":"El gato fue detrás del armario.","trassillon":"El gato fue detrás del sillón."}.get(k,f"El gato se metió o saltó: {es}."),V(i+1)),
       "no":F(f"Кот не {D_[no][1]}, а {esta}.",f"El gato no está {D_[no][3]}, sino {es}.",V(i))}
    if k!='puerta': x["busca"]=F(f"Ищи' {esta}.",f"Busca {es}.",'m'); x["mira"]=F(f"Посмотри' {bus}.",f"Mira {es}.",'m')
    x["raton"]=F(f"Мышь {esta}.",f"El ratón está {es}.",V(i+1)); cuarto.append(x)
NUM="ноль оди'н два три четы'ре пять шесть семь во'семь де'вять".split()
clave={"orden":[F("Пе'рвая ци'фра.","La primera cifra.",'m'),F("Втора'я ци'фра.","La segunda cifra.",'m'),F("Тре'тья ци'фра.","La tercera cifra.",'m')],
 "num":[F(n+".",e,'m') for n,e in zip(NUM,"cero uno dos tres cuatro cinco seis siete ocho nueve".split())],
 "puerta":F("Тепе'рь откро'й дверь.","Ahora abre la puerta.",'m'),"abierta":F("Дверь откры'та. Ты свобо'ден!","La puerta está abierta. ¡Eres libre!",'m'),"vacio":F("Здесь ничего' нет.","Aquí no hay nada.",'m')}
# ---------- taxi ----------
taxi={"corto":{"i":F("Нале'во!","¡A la izquierda!"),"r":F("Пря'мо!","¡Recto!"),"d":F("Напра'во!","¡A la derecha!")},
 "largo":{"i":F("Поверни'те нале'во.","Gire a la izquierda.",'m'),"r":F("Поезжа'йте пря'мо.","Siga recto.",'m'),"d":F("Поверни'те напра'во.","Gire a la derecha.",'m'),"u":F("Разверни'тесь.","Dé la vuelta.",'m')},
 "dos":{},"no":F("Нет, не туда'!","¡No, por ahí no!"),"fin":F("Мы прие'хали. Спаси'бо!","Llegamos. ¡Gracias!"),"sitios":[]}
R={"i":("нале'во","a la izquierda"),"r":("пря'мо","recto"),"d":("напра'во","a la derecha")}
for a in R:
    for b in R:
        taxi["dos"][a+b]=F(f"Снача'ла {R[a][0]}, пото'м {R[b][0]}." if a!=b else {"i":"Два ра'за нале'во.","r":"Пря'мо, и ещё раз пря'мо.","d":"Два ра'за напра'во."}[a],f"Primero {R[a][1]}, luego {R[b][1]}." if a!=b else f"Dos veces {R[a][1]}.")
for l in '''в апте'ку|АПТЕКА|a la farmacia|💊
в банк|БАНК|al banco|🏦
на вокза'л|ВОКЗАЛ|a la estación|🚉
в музе'й|МУЗЕЙ|al museo|🏛️
в кафе'|КАФЕ|al café|☕
в шко'лу|ШКОЛА|a la escuela|🏫
в больни'цу|БОЛЬНИЦА|al hospital|🏥
в гости'ницу|ГОСТИНИЦА|al hotel|🏨'''.split('\n'):
    a,r,e,m=l.split('|'); taxi["sitios"].append({"letrero":r,"em":m,"va":F(f"Здра'вствуйте! Мне {a}.",f"¡Hola! Voy {e}.")})
# ---------- mudanza ---------- género: m f n p
COSAS='''m|стол|mesa
m|стул|silla
m|дива'н|sofá
m|телефо'н|teléfono
m|зонт|paraguas
m|чемода'н|maleta
m|шкаф|armario
f|ла'мпа|lámpara
f|кни'га|libro
f|су'мка|bolso
f|ку'ртка|chaqueta
f|ша'пка|gorro
f|карти'на|cuadro
f|ча'шка|taza
n|окно'|ventana
n|пальто'|abrigo
n|кре'сло|sillón
n|зе'ркало|espejo
n|одея'ло|manta
n|письмо'|carta
p|часы'|reloj
p|очки'|lentes
p|ключи'|llaves
p|ту'фли|zapatos
p|кни'ги|libros'''.split('\n')
DIF='''m|слова'рь|diccionario|Acaba en -ь y es masculino. Con -ь hay que aprenderlo.
m|день|día|Acaba en -ь y es masculino: до'брый день.
m|па'па|papá|Acaba en -а, pero es un hombre.
m|де'душка|abuelo|Acaba en -а, pero es un hombre.
m|ко'фе|café|Acaba en -е y aun así es masculino.
m|музе'й|museo|-й es siempre masculino.
m|чай|té|-й es siempre masculino.
m|дождь|lluvia|Acaba en -ь y es masculino.
f|тетра'дь|cuaderno|Acaba en -ь y es femenino.
f|дверь|puerta|Acaba en -ь y es femenino.
f|крова'ть|cama|Acaba en -ь y es femenino.
f|ночь|noche|Acaba en -ь y es femenino: споко'йной но'чи.
f|жизнь|vida|Acaba en -ь y es femenino.
f|пе'сня|canción|-я suele ser femenino.
n|и'мя|nombre|Acaba en -мя: son pocas, y todas neutras.
n|вре'мя|tiempo|Acaba en -мя: son pocas, y todas neutras.
n|мо'ре|mar|-е suele ser neutro.
n|кафе'|café, el local|No cambia nunca y es neutro.
n|метро'|metro|No cambia nunca y es neutro.
p|де'ньги|dinero|En ruso, el dinero va siempre en plural.
p|джи'нсы|jeans|Siempre en plural.
p|но'жницы|tijeras|Siempre en plural, como en español.
p|роди'тели|padres|Plural: -и.'''.split('\n')
MOY={"m":"мой","f":"моя'","n":"моё","p":"мои'"}; ROJ={"m":"кра'сный","f":"кра'сная","n":"кра'сное","p":"кра'сные"}
UNO={"m":"оди'н","f":"одна'","n":"одно'","p":"одни'"}; EST={"m":"э'тот","f":"э'та","n":"э'то","p":"э'ти"}
REG={"m":"Acaba en consonante: masculino.","f":"Acaba en -а: femenino.","n":"Acaba en -о: neutro.","p":"Son varios, o siempre va en plural."}
mud={"cajas":[{"g":g,"mio":MOY[g],"rojo":ROJ[g],"uno":UNO[g],"este":EST[g]} for g in "mfnp"],"faciles":[],"dificiles":[]}
for i,l in enumerate(COSAS):
    g,r,e=l.split('|'); mud["faciles"].append({"g":g,"t":r,"es":e,"nota":REG[g],"mio":F(f"{MOY[g].capitalize()} {r}.",e,V(i)),"rojo":F(f"{ROJ[g].capitalize()} {r}.",e,V(i+1)),"uno":F(f"{UNO[g].capitalize()} {r}.",e,V(i)),"este":F(f"{EST[g].capitalize()} {r}.",e,V(i+1))})
for i,l in enumerate(DIF):
    g,r,e,n=l.split('|'); mud["dificiles"].append({"g":g,"t":r,"es":e,"nota":n,"mio":F(f"{MOY[g].capitalize()} {r}.",e,V(i))})
# ---------- tienda ----------
CANT=[1,2,3,5,7]
PROD='''🍎|manzana|одно' я'блоко|два я'блока|три я'блока|пять я'блок|семь я'блок
🍌|plátano|оди'н бана'н|два бана'на|три бана'на|пять бана'нов|семь бана'нов
🍋|limón|оди'н лимо'н|два лимо'на|три лимо'на|пять лимо'нов|семь лимо'нов
🍅|tomate|оди'н помидо'р|два помидо'ра|три помидо'ра|пять помидо'ров|семь помидо'ров
🥒|pepino|оди'н огуре'ц|два огурца'|три огурца'|пять огурцо'в|семь огурцо'в
🥚|huevo|одно' яйцо'|два яйца'|три яйца'|пять яи'ц|семь яи'ц
🥐|bollo|одну' бу'лочку|две бу'лочки|три бу'лочки|пять бу'лочек|семь бу'лочек
🐟|pescado|одну' ры'бу|две ры'бы|три ры'бы|пять рыб|семь рыб
🍬|caramelo|одну' конфе'ту|две конфе'ты|три конфе'ты|пять конфе'т|семь конфе'т
🍐|pera|одну' гру'шу|две гру'ши|три гру'ши|пять груш|семь груш
🍊|naranja|оди'н апельси'н|два апельси'на|три апельси'на|пять апельси'нов|семь апельси'нов
🎂|tarta|оди'н торт|два то'рта|три то'рта|пять то'ртов|семь то'ртов'''.split('\n')
PL={"limón":"limones","plátano":"plátanos"}
tienda={"cant":CANT,"hola":F("Здра'вствуйте! Да'йте, пожа'луйста…","¡Hola! Deme, por favor…"),"gracias":F("Всё пра'вильно. Спаси'бо!","Todo correcto. ¡Gracias!"),"prod":[]}
for l in PROD:
    p=l.split('|'); s=p[1]; tienda["prod"].append({"em":p[0],"es":s,"forma":[F(x,f"{n} {s if n==1 else PL.get(s,s+'s')}") for n,x in zip(CANT,p[2:])]})
# ---------- testigo ----------
tes={"sexo":{"m":F("Э'то был мужчи'на.","Era un hombre."),"f":F("Э'то была' же'нщина.","Era una mujer.")},
"gorro":{"rojo":F("На голове' была' кра'сная ша'пка.","Llevaba un gorro rojo."),"azul":F("На голове' была' си'няя ша'пка.","Llevaba un gorro azul."),"verde":F("На голове' была' зелёная ша'пка.","Llevaba un gorro verde."),"no":F("Ша'пки не' было.","No llevaba gorro.")},
"gafas":{"si":F("Челове'к был в очка'х.","La persona llevaba lentes."),"no":F("Очко'в не' было.","No llevaba lentes.")},
"abrigo":{"negro":F("Пальто' бы'ло чёрное.","El abrigo era negro."),"rojo":F("Пальто' бы'ло кра'сное.","El abrigo era rojo."),"azul":F("Пальто' бы'ло си'нее.","El abrigo era azul."),"amarillo":F("Пальто' бы'ло жёлтое.","El abrigo era amarillo.")},
"pelo":{"oscuro":F("Во'лосы бы'ли тёмные.","El pelo era oscuro."),"rubio":F("Во'лосы бы'ли све'тлые.","El pelo era claro."),"rojizo":F("Во'лосы бы'ли ры'жие.","Era pelirrojo o pelirroja.")},
"mano":{"zonta":F("В руке' был зонт.","Llevaba un paraguas en la mano."),"maleta":F("В руке' был чемода'н.","Llevaba una maleta en la mano."),"flor":F("В руке' был цвето'к.","Llevaba una flor en la mano."),"libro":F("В руке' была' кни'га.","Llevaba un libro en la mano.")},
"el":F("Да, э'то он!","¡Sí, es él!"),"ella":F("Да, э'то она'!","¡Sí, es ella!"),"no":F("Нет, э'то не тот челове'к.","No, no es esa persona.")}
JUEGOS={"ascensor":asc,"cuarto":cuarto,"clave":clave,"taxi":taxi,"mudanza":mud,"tienda":tienda,"testigo":tes}
