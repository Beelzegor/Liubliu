"""Cortos propios. Cada línea: (clave, voz, texto, pausa en segundos después). Voces: e = narrador en español, f y m = ruso.
La animación de cada corto vive en web/cortos.js y se engancha a las claves. El sonido se mezcla con mezclar.py."""
import json, os, re
CORTOS=[{"id":"caja","t":"Una letra y el gato se mueve","d":"в коробку / в коробке","tema":"lugar","nivel":"A1","lineas":[
("a1","e","Este gato va a hacer dos cosas. Y en ruso, la diferencia está en una sola letra.",.35),
("a2","f","Кот пры'гнул в коро'бку.",.25),
("a3","e","El gato saltó a la caja.",.7),
("a4","f","Кот в коро'бке.",.25),
("a5","e","El gato está en la caja.",.6),
("b1","e","En español cambiamos la palabrita: a la caja, en la caja.",.3),
("b2","e","En ruso, la palabrita es la misma las dos veces. Lo que cambia es el final.",.45),
("b3","f","В коро'бку.",.2),
("b4","e","Termina en u: hay movimiento. El gato va hacia allá.",.45),
("b5","f","В коро'бке.",.2),
("b6","e","Termina en e: ya está ahí, quieto.",.6),
("c1","e","Funciona con muchísimas palabras. Mira: voy a la escuela.",.25),
("c2","f","Я иду' в шко'лу.",.5),
("c3","e","Estoy en la escuela.",.25),
("c4","f","Я в шко'ле.",.7),
("d1","e","¿Y si la palabra no acaba en a, como parque?",.2),
("d2","f","Парк.",.35),
("d3","e","Quieto, igual: termina en e.",.25),
("d4","f","Я в па'рке.",.5),
("d5","e","Y con movimiento, se queda como está.",.25),
("d6","f","Я иду' в парк.",.8),
("e1","e","Te toca. ¿Va hacia el techo, o ya está en él?",.3),
("e2","f","Кот на кры'ше.",2.6),
("e3","e","Ya está. Termina en e.",.6),
("e4","e","¿Y ahora?",.2),
("e5","f","Кот идёт на кры'шу.",2.6),
("e6","e","Va hacia allá. Termina en u.",.7),
("f1","e","Si se mueve, u. Si ya está, e.",.5),
("f2","e","Y con eso ya sabes más ruso que este gato.",1.6)]}]
from cortos2 import CORTOS2
from cortos3 import CORTOS3
from cortos4 import CORTOS4
from cortos5 import CORTOS5
from cortos6 import CORTOS6
from cortos7 import CORTOS7
from cortos8 import CORTOS8
from cortos9 import CORTOS9
from cortos10 import CORTOS10
# se alternan para que nunca salgan varios seguidos del mismo tipo
from itertools import zip_longest
_todos=CORTOS10+CORTOS9+CORTOS8+CORTOS7+CORTOS6+CORTOS5+CORTOS4+CORTOS3+CORTOS2  # lo más nuevo, primero
CORTOS+=[c for q in zip_longest(*[[c for c in _todos if c.get("g","")==g] for g in ("faro","tren","historia","","vida","truco","sonido","pelea","bloques","moba","tiros","gamer","calle","curioso")]) for c in q if c]
def acentos(o):  # apóstrofo tras vocal rusa -> acento
    if isinstance(o,str): return re.sub("(?<=[аеёиоуыэюяАЕИОУЫЭЮЯ])'","\u0301",o)
    if isinstance(o,list) or isinstance(o,tuple): return [acentos(x) for x in o]
    if isinstance(o,dict): return {k:acentos(v) for k,v in o.items()}
    return o
def guardar(dest):
    for c in CORTOS:
        c["d"]=acentos(c["d"])
        if "esc" in c: c["esc"]=acentos(c["esc"])
    for c in CORTOS: c["lineas"]=[{"k":k,"v":v,"dice":t.replace("'","\u0301"),"p":p,**({"q":o[0],"es":o[1]} if o else {})} if not isinstance(l,dict) else l for l in c["lineas"] for k,v,t,p,*o in [l if not isinstance(l,dict) else (0,0,'',0)]]
    json.dump(CORTOS,open(os.path.join(dest,"guiones.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
if __name__=="__main__": guardar(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","contenido"))
