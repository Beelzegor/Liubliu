"use strict";
/* Memoria de las palabras: FSRS 6, igual que la implementación de referencia (py-fsrs 6). Estado: s = días que aguanta con un 90 % de recuerdo, d = dificultad 1-10, u = último repaso.
   Notas: 1 no la sabía, 2 costó, 3 la sabía, 4 facilísima. Historial por palabra: "minutos en base 36" + nota, separados por comas. */
const MEMORIA=(()=>{
const DIA=864e5,BASE=[.212,1.2931,2.3065,8.2956,6.4133,.8334,3.0194,.001,1.8722,.1666,.796,1.4835,.0614,.2629,1.6483,.6014,1.8729,.5425,.0912,.0658,.1542];
let w=BASE;const lim=(x,a,b)=>x<a?a:x>b?b:x,S=s=>lim(s,.001,36500);
const factor=q=>.9**(-1/q[20])-1;
const R=(a,t,q=w)=>a?(1+factor(q)*Math.max(0,t-a.u)/DIA/a.s)**-q[20]:0;
/* días hasta que el recuerdo baje a «meta»; nunca más de un año sin verla */
const plazo=(s,meta=.9,q=w)=>Math.min(365,s/factor(q)*(meta**(-1/q[20])-1));
const d0=(g,q)=>q[4]-Math.exp(q[5]*(g-1))+1;
function paso(a,g,t,q=w){
  if(!a)return {s:S(q[g-1]),d:lim(d0(g,q),1,10),u:t};
  const dias=Math.max(0,t-a.u)/DIA,s=a.s,d=a.d;let n;
  if(dias<.5){let k=Math.exp(q[17]*(g-3+q[18]))*s**-q[19];if(g>1)k=Math.max(k,1);n=s*k}
  else{const r=R(a,t,q);n=g===1?Math.min(q[11]*d**-q[12]*((s+1)**q[13]-1)*Math.exp((1-r)*q[14]),s/Math.exp(q[17]*q[18])):s*(1+Math.exp(q[8])*(11-d)*s**-q[9]*(Math.exp((1-r)*q[10])-1)*(g===2?q[15]:g===4?q[16]:1))}
  const m=d-q[6]*(g-3)*(10-d)/9;return {s:S(n),d:lim(q[7]*d0(4,q)+(1-q[7])*m,1,10),u:t}}
const lee=h=>h?h.split(",").map(x=>[parseInt(x.slice(0,-1),36)*6e4,+x.slice(-1)]):[],anota=(h,t,g)=>(h?h+",":"")+Math.round(t/6e4).toString(36)+g;
const une=(a,b)=>[...new Set([...(a?a.split(","):[]),...(b?b.split(","):[])])].sort((x,y)=>parseInt(x.slice(0,-1),36)-parseInt(y.slice(0,-1),36)).join(",");
const repite=(l,q=w)=>l.reduce((a,[t,g])=>paso(a,g,t,q),null);
/* qué tan bien predice: pérdida logarítmica de los repasos hechos con al menos medio día de por medio */
function perdida(ls,q,desde,hasta){let n=0,x=0;for(const l of ls){let a=null;for(const [t,g] of l){if(t>=hasta)break;if(a&&t>=desde&&t-a.u>=DIA/2){const r=lim(R(a,t,q),1e-4,1-1e-4);x-=Math.log(g>1?r:1-r);n++}a=paso(a,g,t,q)}}return {n,x:n?x/n:0}}
/* ajusta los números a tu memoria. Aprende con el primer 80 % de los repasos y solo se queda con el cambio si predice mejor el 20 % que no había visto */
const LIBRES=[0,1,2,3,6,8,10,11,14,20],MIN=[.001,.001,.001,.001,1,.001,.001,.001,0,0,.001,.001,.001,.001,0,0,1,0,0,0,.1],MAX=[100,100,100,100,10,4,4,.75,4.5,.8,3.5,5,.25,.9,4,1,6,2,2,.8,.8];
const respira=()=>new Promise(f=>setTimeout(f,0));
async function ajusta(hist,vueltas=45){
  const ls=Object.values(hist).map(lee).filter(l=>l.length>1),ts=[];for(const l of ls)for(let i=1;i<l.length;i++)if(l[i][0]-l[i-1][0]>=DIA/2)ts.push(l[i][0]);
  if(ts.length<300)return {n:ts.length};ts.sort((a,b)=>a-b);const corte=ts[Math.floor(ts.length*.8)],n0=ts.length*.8;
  const sd=BASE.map(x=>.4*Math.abs(x)+.05),coste=q=>perdida(ls,q,0,corte).x+LIBRES.reduce((z,i)=>z+((q[i]-BASE[i])/sd[i])**2,0)*.5/n0*2;
  let q=[...BASE];const m={},v={};
  for(let k=1;k<=vueltas;k++){const c=coste(q),gr={};for(const i of LIBRES){const e=sd[i]*.01,z=[...q];z[i]+=e;gr[i]=(coste(z)-c)/.01;await respira()}
    for(const i of LIBRES){m[i]=.9*(m[i]||0)+.1*gr[i];v[i]=.99*(v[i]||0)+.01*gr[i]**2;q[i]=lim(q[i]-sd[i]*.08*(m[i]/(1-.9**k))/(Math.sqrt(v[i]/(1-.99**k))+1e-6),MIN[i],MAX[i])}}
  const antes=perdida(ls,BASE,corte,Infinity).x,ahora=perdida(ls,q,corte,Infinity).x;
  return {n:ts.length,antes,ahora,w:ahora<antes*.995?q.map(x=>+x.toFixed(5)):null}}
return {DIA,BASE,R,plazo,paso,lee,anota,une,repite,perdida,ajusta,usa:q=>{w=q&&q.length===21?q:BASE}}})();
if(typeof module!=="undefined")module.exports=MEMORIA;
