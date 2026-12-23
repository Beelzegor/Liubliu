"""Crea los .json de contenido/. Uso: python fuente/generar.py"""
import collections,sys
import unidades as u, unidades2, palabras as p, banco as b, gramatica as gm
from base import *
b.nuevas(); import banco2; banco2.nuevas2(); import tarjetas3; tarjetas3.mas(); import numeros; numeros.tarjetas(); import tarjetas4; tarjetas4.mas()
save('unidades.json',u.UNIDADES); save('historias.json',hist); save('dialogos.json',dial); save('tarjetas.json',C)
save('palabras.json',p.PAL); save('banco.json',{"temas":b.B,"simulacro":b.S}); save('pronunciacion.json',b.PRON)
save('gramatica.json',gm.HOJAS); import juegos; save('juegos.json',juegos.JUEGOS); save('numeros.json',numeros.NUM); import entrevista; save('entrevista.json',entrevista.ENTREVISTA)
TODO=[entrevista.ENTREVISTA,numeros.NUM,juegos.JUEGOS,gm.HOJAS,u.UNIDADES,hist,dial,C,p.PAL,b.B,b.S,b.PRON]
CY=r"[а-яёА-ЯЁ\u0301]+"
bad=collections.Counter(); doble=collections.Counter(); formas={}
def z(o,k=None):
    if isinstance(o,str):
        for t in re.findall(CY,ac(o)):
            n=t.count('\u0301'); vs=len(re.findall('[аеёиоуыэюя]',t.lower()))
            if vs>1 and n==0 and 'ё' not in t.lower(): bad[t]+=1
            if n>1 or (n and 'ё' in t.lower()) or (n and vs==1) or re.search(r"(?<![аеёиоуыэюяАЕЁИОУЫЭЮЯ])\u0301",t): doble[t]+=1
            if n: formas.setdefault(t.replace('\u0301','').lower(),collections.Counter())[t.lower()]+=1
        if "'" in ac(o) : doble["apóstrofo: "+o[:50]]+=1
    elif isinstance(o,list): [z(x) for x in o]
    elif isinstance(o,dict): [z(v,kk) for kk,v in o.items() if kk not in('ok','mal','id')]
z(TODO)
print('sin acento:',dict(bad)); print('raros:',dict(doble))
print('acento variable:',{k:list(v) for k,v in formas.items() if len(v)>1})
H=collections.Counter()
def it(o):
    if isinstance(o,list): [it(x) for x in o]
    elif isinstance(o,dict):
        if o.get('tipo') in('opcion','escucha','responder','dictado','texto','ordenar'):
            H[(o.get('hab'),o.get('pat'))]+=1
            if 'ops' in o: assert len(set(o['ops']))==len(o['ops'])>=2,o
        [it(v) for v in o.values()]
it([u.UNIDADES,hist,b.B,b.S]); print(dict(H)); print(len(C),'tarjetas',len(b.B),'banco',len(b.S),'simulacro')

import glosas
gl=glosas.completar(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'glosario_base.json'),encoding='utf-8')))
pl=lambda t:ac(t).replace('\u0301','').lower()
for x in p.PAL:
    a_,b_=pl(x['ru']),pl(x['hueco'])
    if ' ' not in a_: gl.setdefault(a_,x['es'])
    if ' ' not in b_ and b_!=a_: gl.setdefault(b_,x['es']+f" (de «{a_}»)")
save('glosario.json',gl)
F=set()
def w(o):
    if isinstance(o,str):
        F.update(pl(t) for t in re.findall(r"[а-яёА-ЯЁ\u0301]+(?:-[а-яё\u0301]+)*",ac(o)))
    elif isinstance(o,list): [w(x) for x in o]
    elif isinstance(o,dict): [w(v) for k,v in o.items() if k in('ru','frase','lineas','turnos','ops','modelo','texto','ejemplos','habla','escribe','escenas','items')]
w([hist,u.UNIDADES,dial,C,p.PAL]); RU=lambda o:[RU(x) for x in o] if isinstance(o,list) else [w(v) if k=='ru' else RU(v) for k,v in o.items()] if isinstance(o,dict) else 0
RU([juegos.JUEGOS,numeros.NUM,entrevista.ENTREVISTA]); print(len(gl),'glosas; faltan:',' '.join(sorted(x for x in F if x not in gl)))
