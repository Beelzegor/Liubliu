"use strict";
/* Jugar: ocho juegos que se ganan entendiendo ruso. Sin reloj, vidas ni puntos: lo que no sale se explica y se vuelve a intentar. */
const JUEGOS=(()=>{
const uno=a=>a[Math.random()*a.length|0],ent=(a,b)=>a+(Math.random()*(b-a+1)|0),espera=ms=>new Promise(r=>setTimeout(r,ms));
let vez=0,seguidas=0,ult={};
/* evita que salga dos veces lo mismo */
const otro=(k,a,id=x=>x)=>{const l=a.filter(x=>id(x)!==ult[k]),x=uno(l.length?l:a);ult[k]=id(x);return x};
const N="#182a40",P="#2f6f6e",V="#f6b73c",RO="#a9264a",MA="#7a4f33";
const gato=(x,y,e=1)=>`<g transform="translate(${x} ${y}) scale(${e})" class="gat" stroke="#fbe2ac" stroke-width="1.4"><path d="M14 8q14-2 11-17" fill="none" stroke="#3d4a52" stroke-width="5" stroke-linecap="round"/><ellipse cx="0" cy="4" rx="16" ry="13" fill="#3d4a52"/><circle cx="0" cy="-12" r="11" fill="#3d4a52"/><path d="M-10-17l1-11 8 6zM10-17l-1-11-8 6z" fill="#3d4a52"/><circle cx="-4" cy="-13" r="2.2" fill="${V}"/><circle cx="4" cy="-13" r="2.2" fill="${V}"/></g>`;

const LISTA=[
{id:"cuarto",t:"La habitación cerrada",d:"Un escape en ruso. Sigue las notas, junta la clave y abre la puerta.",e:"leer y buscar",c:N,i:"🗝️",va:cerrado},
{id:"testigo",t:"El testigo",d:"Alguien tocó el timbre del 47. Escucha las pistas y di quién fue.",e:"ropa, colores y aspecto",c:RO,i:"🕵️",va:testigo},
{id:"taxi",t:"Taxi",d:"Tú conduces y el pasajero indica el camino.",e:"izquierda, derecha y recto",c:V,i:"🚕",va:taxi},
{id:"gato",t:"¿Dónde está Tetera?",d:"El gato se escondió. Te dicen dónde: encuéntralo.",e:"encima, debajo, detrás",c:P,i:"🐈‍⬛",va:escondite},
{id:"tienda",t:"La tienda",d:"Llena la bolsa con lo que pide cada cliente.",e:"comida y cantidades",c:"#23683f",i:"🧺",va:tienda},
{id:"ascensor",t:"Ascensorista",d:"Lleva a cada vecino a su piso.",e:"números de orden",c:"#1f3fa6",i:"🛗",va:ascensor},
{id:"mudanza",t:"La mudanza",d:"Guarda cada cosa en su caja: мой, моя́, моё o мои́.",e:"masculino, femenino y neutro",c:MA,i:"📦",va:mudanza},
{id:"letrero",t:"El letrero",d:"Se apagaron las letras. Enciéndelas en orden.",e:"escribir en ruso",c:"#5b3a78",i:"💡",va:letrero}];

function pantalla(id){
  vez++;const j=LISTA.find(x=>x.id===id);M.onclick=irA;
  if(!j){M.innerHTML=`<div class="cab"><div><h1>Jugar</h1><p>Se ganan entendiendo ruso. Sin reloj ni puntos: si algo no sale, te digo por qué y sigues.</p></div></div><div class="jgs">${LISTA.map(x=>`<button class="jgt" data-ir="#jugar/${x.id}"><span class="jgi" style="background:${x.c}" aria-hidden="true">${x.i}</span><span><b>${x.t}</b><span>${h(x.d)}</span><i>${x.e}</i></span></button>`).join("")}</div>`;return}
  seguidas=0;ult={};limpiar.push(()=>vez++);
  M.innerHTML=`<div class="barra jb"><button class="btn sec" data-ir="#jugar">Salir</button><div class="seg" role="group" aria-label="Dificultad">${["Fácil","Medio","Difícil"].map((t,i)=>`<button data-niv="${i+1}">${t}</button>`).join("")}</div></div><div class="hoja jg"><h1>${j.t}</h1><div class="jo"></div><div class="jt"></div><div class="jd" role="status"></div></div>`;
  const marca=()=>M.querySelectorAll("[data-niv]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.niv==nivel(id)));marca();
  M.onclick=e=>{const b=e.target.closest("[data-niv]");if(b){pon(id,+b.dataset.niv);seguidas=0;marca();ronda(j);return}irA(e)};ronda(j)}
const nivel=id=>mem.get("juegos",{})[id]||1,pon=(id,n)=>mem.set("juegos",{...mem.get("juegos",{}),[id]:n});

function ronda(j){
  const yo=++vez;parar();const O=$(".jo"),T=$(".jt"),R=$(".jd");O.innerHTML=T.innerHTML=R.innerHTML="";let limpio=true;
  const J={n:nivel(j.id),T,vivo:()=>yo===vez,
    /* orden hablada: suena, se puede repetir y, si hace falta, leer */
    oye(cs,txt,{leer=false,voz=true}={}){cs=[].concat(cs);O.innerHTML=`<p class="es">${txt}</p><div class="fila jv"><button class="son" aria-label="Escuchar">${ICO.son}</button><button class="son lento" aria-label="Escuchar despacio">×0,7</button>${leer?"":`<button class="btn sec" data-leer>Ver escrito</button>`}</div><div class="jl" ${leer?"":"hidden"}>${cs.map(c=>`<div>${ru(c.ru)} <span class="es" ${leer?"hidden":""}>${h(c.es)}</span></div>`).join("")}</div>${leer?`<button class="btn sec" data-es>Ver en español</button>`:""}`;
      const [a,b]=O.querySelectorAll(".son");a.onclick=()=>todo(cs);b.onclick=async()=>{const t=vozN;let k=0;for(const c of cs){await decir(c.ru,c.v,true);k++;if(vozN!==t+k)return}};
      const l=$("[data-leer]",O);if(l)l.onclick=()=>{$(".jl",O).hidden=false;l.remove()};const e=$("[data-es]",O);if(e)e.onclick=()=>{O.querySelectorAll(".jl .es").forEach(x=>x.hidden=false);e.remove()};
      if(voz&&activo())todo(cs)},
    mal(t){limpio=false;R.innerHTML=`<div class="exp jm">${t}</div>`;R.scrollIntoView({block:"nearest",behavior:"smooth"})},
    di(t){R.innerHTML=t?`<div class="exp">${t}</div>`:""},
    bien(t,b="Otra"){seguidas=limpio?seguidas+1:0;const sube=seguidas>=4&&J.n<3;R.innerHTML=`<div class="exp"><b>${limpio?"¡Eso es!":"Resuelto"}</b><div>${t}</div></div><div class="acc"><button class="btn" data-otra>${b}</button>${sube?`<button class="btn sec" data-sube>Probar algo más difícil</button>`:""}</div>`;
      $("[data-otra]",R).onclick=()=>ronda(j);const s=$("[data-sube]",R);if(s)s.onclick=()=>{$(`[data-niv="${J.n+1}"]`).click()};$("[data-otra]",R).focus({preventScroll:true});R.scrollIntoView({block:"nearest",behavior:"smooth"})}};
  j.va(J)}
const dice=(c,es=1)=>`<span class="jx">${ru(c.ru)}</span>${es?` <span class="es">${h(c.es)}</span>`:""}`;
const agita=el=>{el.classList.remove("agita");void el.getBoundingClientRect();el.classList.add("agita")};

/* ---------- ascensor ---------- */
function ascensor(J){
  const A=D.juegos.ascensor,tope=J.n===1?6:12,fs=A.slice(0,tope);let cola,cs;
  if(J.n<3){const x=otro("asc",fs,x=>x.n);cola=[x.n];cs=[J.n===1?x.pide:x.vive]}else{const [a,b]=azar(fs);cola=[a.n,b.n];cs=[a.antes,b.luego]}
  J.oye(cs,J.n<3?"¿A qué piso va?":"Dos paradas, en este orden.");
  let piso=ult.piso||1,ocupado=false;const y=n=>(tope-n)*(100/tope);
  J.T.innerHTML=`<div class="asc"><div class="hueco_">${fs.map(x=>`<i style="top:${y(x.n)}%;height:${100/tope}%"><span>${x.n}</span></i>`).join("")}<div class="cab_" style="height:${100/tope}%;top:${y(Math.min(piso,tope))}%"></div></div><div class="bots">${[...fs].reverse().map(x=>`<button data-p="${x.n}" aria-label="Piso ${x.n}">${x.n}</button>`).join("")}</div></div>`;
  $(".bots",J.T).onclick=async e=>{const b=e.target.closest("button");if(!b||ocupado||!cola.length)return;const n=+b.dataset.p;
    if(n!==cola[0]){agita(b);J.mal(`Ese es el ${n}: ${dice(J.n===2?A[n-1].vive:A[n-1].pide,0)} Escucha otra vez.`);return}
    ocupado=true;b.classList.add("si");J.di("");$(".cab_",J.T).style.top=y(n)+"%";ult.piso=n;await espera(900);if(!J.vivo())return;ocupado=false;cola.shift();
    if(cola.length)J.di(`Primera parada. Falta una.`);else{J.T.querySelectorAll("button").forEach(x=>x.disabled=true);J.bien(cs.map(c=>dice(c)).join("<br>"),"Siguiente vecino")}}}

/* ---------- habitación ---------- */
const SIT={mesa:[80,172],bajomesa:[80,242],cama:[92,308],bajocama:[92,372],sobrearmario:[312,44],armario:[306,150],trasarmario:[374,190],caja:[206,334],ventana:[78,96],sillon:[296,322],trassillon:[366,322],puerta:[196,222]};
function sala(abierta){return `<rect width="400" height="400" fill="#dfe8ea"/><rect y="150" width="400" height="106" fill="${P}" opacity=".55"/><rect y="256" width="400" height="144" fill="#c9a27c"/>
  <rect x="28" y="20" width="100" height="92" fill="#fff"/><rect x="34" y="26" width="88" height="80" fill="${N}"/><circle cx="104" cy="42" r="8" fill="#fbe2ac"/><path d="M78 26v80M34 66h88" stroke="#fff" stroke-width="4"/><rect x="22" y="110" width="112" height="8" fill="#fff"/>
  <rect x="164" y="76" width="64" height="180" fill="${abierta?"#fbe2ac":RO}"/>${abierta?`<path d="M164 76l-22 14v176l22-10z" fill="${RO}"/>`:`<circle cx="216" cy="172" r="5" fill="${V}"/><rect x="174" y="90" width="44" height="56" fill="none" stroke="#0003" stroke-width="3"/>`}
  <rect x="268" y="62" width="78" height="196" fill="${MA}"/><path d="M307 66v188" stroke="#0005" stroke-width="3"/><circle cx="300" cy="206" r="3.5" fill="${V}"/><circle cx="314" cy="206" r="3.5" fill="${V}"/>
  <rect x="18" y="190" width="124" height="11" fill="#8d5f41"/><rect x="26" y="201" width="9" height="68" fill="#8d5f41"/><rect x="125" y="201" width="9" height="68" fill="#8d5f41"/>
  <rect x="10" y="292" width="10" height="100" fill="#5c3b26"/><rect x="18" y="322" width="150" height="28" fill="#fff"/><rect x="62" y="322" width="106" height="28" fill="#1f3fa6"/><rect x="22" y="312" width="38" height="14" rx="5" fill="#e8eef0"/><rect x="160" y="350" width="9" height="42" fill="#5c3b26"/>
  <path d="M182 326h50v38h-50z" fill="#d9a566"/><path d="M182 326l-10-12M232 326l10-12" stroke="#b98345" stroke-width="5"/>
  <rect x="256" y="284" width="80" height="62" rx="12" fill="#23683f"/><rect x="250" y="322" width="16" height="46" rx="6" fill="#1b5331"/><rect x="326" y="322" width="16" height="46" rx="6" fill="#1b5331"/><rect x="264" y="338" width="64" height="26" fill="#2c7f4d"/>`}
const puntos=(ks,cl="")=>ks.map(k=>`<g class="pto ${cl}" data-k="${k}" role="button" tabindex="0" aria-label="${h(D.juegos.cuarto.find(x=>x.k===k).es)}"><circle cx="${SIT[k][0]}" cy="${SIT[k][1]}" r="24" fill="transparent"/><circle class="aro" cx="${SIT[k][0]}" cy="${SIT[k][1]}" r="13"/></g>`).join("");
const teclas=(el,f)=>{el.onclick=e=>{const g=e.target.closest("[data-k]");if(g)f(g.dataset.k,g)};el.onkeydown=e=>{if((e.key==="Enter"||e.key===" ")&&e.target.dataset?.k){e.preventDefault();f(e.target.dataset.k,e.target)}}};
function escondite(J){
  const C=D.juegos.cuarto,x=otro("gato",C,x=>x.k),c=[x.esta,x.va,x.no][J.n-1];let fin=false;
  J.oye(c,J.n===2?"¿Adónde fue el gato? Toca el sitio.":"¿Dónde está el gato? Toca el sitio.");
  J.T.innerHTML=`<svg class="sala" viewBox="0 0 400 400" aria-label="Una habitación">${sala()}<g class="cosas"></g>${puntos(C.map(x=>x.k))}</svg>`;
  teclas($("svg",J.T),(k,g)=>{if(fin)return;if(k!==x.k){const t=C.find(y=>y.k===k);agita($(".aro",g));J.mal(`Ahí sería ${dice(J.n===2?t.va:t.esta)} No hay gato.`);return}
    fin=true;$(".cosas",J.T).innerHTML=gato(...SIT[k]);J.T.querySelectorAll(".pto").forEach(p=>p.remove());J.bien(dice(c),"Se escondió otra vez")})}

/* ---------- habitación cerrada ---------- */
function cerrado(J){
  const C=D.juegos.cuarto,K=D.juegos.clave,hay=C.filter(x=>x.k!=="puerta"),ruta=azar(hay).slice(0,3),cod=[0,0,0].map(()=>ent(0,9)),pide=x=>J.n===1?x.busca:x.mira;let paso=0,hechas=[],fin=false;
  const leer=J.n<3;
  J.T.innerHTML=`<svg class="sala" viewBox="0 0 400 400" aria-label="Una habitación cerrada">${sala()}<g class="cosas"></g>${puntos(C.map(x=>x.k))}</svg><div class="cod" aria-label="Clave">${cod.map(()=>`<span>?</span>`).join("")}</div><div class="teclas" hidden></div>`;
  J.oye(pide(ruta[0]),leer?"La puerta está cerrada. Debajo de ella hay una nota:":"La puerta está cerrada. Alguien susurra del otro lado:",{leer});
  teclas($("svg",J.T),(k,g)=>{if(fin)return;
    if(paso<3&&k===ruta[paso].k){const n=paso++,cs=[K.orden[n],K.num[cod[n]]];const sig=paso<3?pide(ruta[paso]):K.puerta;$(".cosas",J.T).insertAdjacentHTML("beforeend",`<g transform="translate(${SIT[k][0]-10} ${SIT[k][1]-12})"><rect width="20" height="24" fill="#fff" stroke="${N}"/><path d="M4 7h12M4 12h12M4 17h7" stroke="${N}" stroke-width="1.5"/></g>`);
      hechas.push(n);J.di("Encontraste una nota.");J.oye([...cs,sig],paso<3?"La nota dice una cifra y dónde seguir. Apunta la cifra tú mismo.":"La última nota. Ya tienes las tres cifras.",{leer});return}
    if(k==="puerta"){if(paso<3){agita($(".aro",g));J.mal("Cerrada. Necesitas tres cifras: están en las notas.");return}abre();return}
    agita($(".aro",g));const t=C.find(x=>x.k===k),y=ruta[paso];J.mal(`${dice(K.vacio)}${y&&!hechas.includes(ruta.findIndex(r=>r.k===k))?`<br>Este sitio es ${dice({ru:t.lugar,es:t.es})}.`:""}`)});
  function abre(){const t=$(".teclas",J.T),sp=J.T.querySelectorAll(".cod span");if(!t.hidden)return;let pu=[];t.hidden=false;J.di("Marca la clave. Si se te olvidó una cifra, vuelve a tocar las notas.");
    t.innerHTML=[1,2,3,4,5,6,7,8,9,0].map(n=>`<button data-d="${n}">${n}</button>`).join("")+`<button class="rep" data-rep>Oír las cifras otra vez</button>`;t.scrollIntoView({block:"nearest",behavior:"smooth"});
    t.onclick=e=>{if(fin)return;if(e.target.closest("[data-rep]")){todo(cod.flatMap((c,i)=>[K.orden[i],K.num[c]]));return}const b=e.target.closest("[data-d]");if(!b)return;pu.push(+b.dataset.d);sp.forEach((s,i)=>s.textContent=pu[i]??"?");if(pu.length<3)return;
      const malas=pu.map((x,i)=>x===cod[i]?-1:i).filter(i=>i>=0);
      if(malas.length){agita($(".cod",J.T));J.mal(malas.map(i=>`Marcaste ${pu[i]}, que es ${dice(K.num[pu[i]],0)} La nota decía ${dice(K.num[cod[i]],0)}`).join("<br>"));pu=[];setTimeout(()=>{if(J.vivo()&&!fin&&!pu.length)sp.forEach(s=>s.textContent="?")},900);return}
      fin=true;t.hidden=true;$("svg",J.T).innerHTML=sala(true)+gato(196,236);todo([K.abierta]);J.bien(`${dice(K.abierta)}<br>Del otro lado solo estaba Tetera.`,"Otra habitación")}}}

/* ---------- taxi ---------- */
const DX=[0,1,0,-1],DY=[-1,0,1,0],GI={i:-1,r:0,d:1,u:2},MAP=5;
function trazo(n,vuelta){
  for(;;){let x=ent(0,MAP-1),y=ent(0,MAP-1),d=ent(0,3);const ini={x,y,d},v=new Set([x+","+y]),r=[];let u=false;
    while(r.length<n){const ps=["i","r","d"].map(m=>{const e=(d+GI[m]+4)%4;return{m,e,x:x+DX[e],y:y+DY[e]}}).filter(p=>p.x>=0&&p.y>=0&&p.x<MAP&&p.y<MAP&&!v.has(p.x+","+p.y));
      if(vuelta&&!u&&r.length>1&&r.length<n-1&&Math.random()<.35){const e=(d+2)%4;u=true;r.push("u");d=e;x+=DX[e];y+=DY[e];continue}
      if(!ps.length)break;const p=uno(ps);r.push(p.m);({x,y}=p);d=p.e;v.add(x+","+y)}
    if(r.length===n&&new Set(r).size>1)return{ini,r}}}
function taxi(J){
  const T=D.juegos.taxi,dos=J.n===3,{ini,r}=trazo(dos?6:5,J.n===2),s=otro("taxi",T.sitios,x=>x.letrero);let {x,y,d}=ini,g=d*90,i=0,ocupado=false,fin=false;const px=n=>36+n*72;
  let man="";for(let a=0;a<MAP-1;a++)for(let b=0;b<MAP-1;b++)man+=`<rect x="${px(a)+15}" y="${px(b)+15}" width="42" height="42" rx="3" fill="${(a*3+b*5)%7===0?"#23683f":(a+b)%3?"#8aa4ab":"#a9b9bf"}"/>`;
  J.T.innerHTML=`<svg class="sala" viewBox="0 0 360 360" aria-label="Mapa con un taxi"><rect width="360" height="360" fill="#31434d"/>${man}<g class="meta"></g><g class="coche"><g class="giro"><rect x="-11" y="-18" width="22" height="36" rx="6" fill="${V}"/><rect x="-8" y="-11" width="16" height="9" rx="2" fill="${N}"/><rect x="-8" y="8" width="16" height="5" rx="2" fill="${N}"/><path d="M-6-21h12l-6-8z" fill="#fff"/></g></g></svg><div class="mando"><button data-m="i" aria-label="Izquierda">↰</button><button data-m="r" aria-label="Recto">↑</button><button data-m="d" aria-label="Derecha">↱</button>${J.n===2?`<button data-m="u" aria-label="Dar la vuelta">↶</button>`:""}</div>`;
  const co=$(".coche",J.T),gi=$(".giro",J.T),pinta=()=>{co.style.transform=`translate(${px(x)}px,${px(y)}px)`;gi.style.transform=`rotate(${g}deg)`};pinta();
  const orden=()=>dos?T.dos[r[i-i%2]+r[i-i%2+1]]:(J.n===1?T.corto:T.largo)[r[i]];
  const pide=pre=>J.oye([...(pre?[s.va]:[]),orden()],pre?"La flecha blanca marca hacia dónde mira el taxi.":"Sigue conduciendo.");pide(true);
  const m1={i:"нале́во",r:"пря́мо",d:"напра́во",u:"разверни́тесь"},m2={i:"a la izquierda",r:"recto",d:"a la derecha",u:"dar la vuelta"};
  $(".mando",J.T).onclick=async e=>{const b=e.target.closest("button");if(!b||ocupado||fin)return;const m=b.dataset.m;
    if(m!==r[i]){agita(gi.parentNode.parentNode);J.mal(`${dice(T.no)}<br>Eso es ${dice({ru:m1[m],es:m2[m]})}. Escucha otra vez. Cuenta desde el taxi, no desde ti.`);return}
    ocupado=true;J.di("");d=(d+GI[m]+4)%4;g+=GI[m]*90;x+=DX[d];y+=DY[d];i++;pinta();
    if(i===r.length){fin=true;$(".mando",J.T).hidden=true;$(".meta",J.T).innerHTML=`<circle cx="${px(x)}" cy="${px(y)}" r="30" fill="${V}" opacity=".35"/>`;await espera(650);if(!J.vivo())return;todo([T.fin]);J.bien(`${s.em} <b lang="ru">${s.letrero}</b><br>${dice(T.fin)}`,"Otro pasajero");return}
    await espera(dos&&i%2?350:650);if(!J.vivo())return;ocupado=false;if(!dos||i%2===0)pide(false)}}

/* ---------- mudanza ---------- */
function mudanza(J){
  const X=D.juegos.mudanza,cl=J.n===3?"rojo":"mio",fs=J.n===2?X.dificiles:X.faciles;const cajas=X.cajas;
  let cola=[];for(const c of cajas)cola.push(...azar(fs.filter(x=>x.g===c.g&&!(ult.mu||[]).includes(x.t))).slice(0,2));if(cola.length<8)cola=[...cola,...azar(fs.filter(x=>!cola.includes(x))).slice(0,8-cola.length)];cola=azar(cola);ult.mu=cola.map(x=>x.t);
  $(".jo").innerHTML=`<p class="es">${J.n===1?"¿En qué caja va? Fíjate en cómo termina la palabra.":J.n===2?"Estas engañan: no siempre se ve en el final.":"Ahora las cajas dicen «rojo». La misma idea."}</p>`;
  J.T.innerHTML=`<div class="cosa"></div><div class="cajas">${cajas.map(c=>`<button data-g="${c.g}"><b lang="ru">${ver(c[cl])}</b><span></span></button>`).join("")}</div>`;
  let x,ocupado=false;const sig=()=>{x=cola.shift();if(!x){$(".cosa",J.T).innerHTML="";J.bien("Camión lleno.","Otro camión");return}$(".cosa",J.T).innerHTML=`<div class="grp" lang="ru">${ver(x.t)}</div><p class="es">${h(x.es)}</p>`};sig();
  $(".cajas",J.T).onclick=async e=>{const b=e.target.closest("[data-g]");if(!b||!x||ocupado)return;
    if(b.dataset.g!==x.g){agita(b);J.mal(`<b lang="ru">${ver(x.t)}</b>: ${h(x.nota)}`);return}
    ocupado=true;b.classList.add("si");$("span",b).insertAdjacentHTML("beforeend",`<i lang="ru">${ver(x.t)}</i>`);J.di(dice(x[cl]));$(".cosa",J.T).firstElementChild.classList.add("entra");
    await Promise.race([decir(x[cl].ru,x[cl].v),espera(2200)]);if(!J.vivo())return;b.classList.remove("si");ocupado=false;sig()}}

/* ---------- tienda ---------- */
function tienda(J){
  const T=D.juegos.tienda,ps=azar(T.prod.filter(p=>!(ult.ti||[]).includes(p.es))).slice(0,J.n),ped=ps.map(p=>{const i=ent(0,T.cant.length-1);return{p,n:T.cant[i],c:p.forma[i]}});ult.ti=ps.map(p=>p.es);const bolsa=new Map();let fin=false;
  J.oye([T.hola,...ped.map(x=>x.c)],"¿Qué quiere el cliente?");
  J.T.innerHTML=`<div class="est">${T.prod.map((p,i)=>`<button data-i="${i}" aria-label="${h(p.es)}">${p.em}</button>`).join("")}</div><p class="es" style="margin:14px 0 6px">Bolsa. Toca algo para sacarlo.</p><div class="bolsa"></div><div class="acc"><button class="btn" data-listo disabled>Entregar</button></div>`;
  const B=$(".bolsa",J.T),pin=()=>{B.innerHTML=[...bolsa].map(([p,n])=>`<button data-q="${T.prod.indexOf(p)}" aria-label="Quitar ${h(p.es)}">${p.em}<b>${n}</b></button>`).join("");$("[data-listo]",J.T).disabled=!bolsa.size};
  J.T.onclick=e=>{if(fin)return;const a=e.target.closest("[data-i]"),q=e.target.closest("[data-q]");
    if(a){const p=T.prod[a.dataset.i];if((bolsa.get(p)||0)<12)bolsa.set(p,(bolsa.get(p)||0)+1);pin()}
    if(q){const p=T.prod[q.dataset.q],n=bolsa.get(p)-1;n?bolsa.set(p,n):bolsa.delete(p);pin()}
    if(e.target.closest("[data-listo]")){const er=[];for(const x of ped){const n=bolsa.get(x.p)||0;if(n!==x.n)er.push(n?`${x.p.em} Llevas ${n}. Pidió ${dice(x.c)}`:`Falta algo: ${dice(x.c,0)}`)}
      for(const [p] of bolsa)if(!ped.some(x=>x.p===p))er.push(`${p.em} no lo pidió. Eso es ${dice(p.forma[0])}`);
      if(er.length){agita(B);J.mal(er.join("<br>"));return}
      fin=true;J.T.onclick=null;J.T.querySelectorAll("button").forEach(b=>b.disabled=true);todo([T.gracias]);J.bien(`${ped.map(x=>`${x.p.em} ${dice(x.c)}`).join("<br>")}${ped.some(x=>x.n>1)?`<p class="es" style="margin-top:8px">Con 2, 3 y 4 la palabra acaba de una manera; desde 5, de otra.</p>`:""}`,"Siguiente cliente")}}}

/* ---------- testigo ---------- */
const COL={rojo:"#c4264d",azul:"#2c54c9",verde:"#2b8a4e",negro:"#23282d",amarillo:"#f0b429",oscuro:"#3a2a22",rubio:"#e7c66a",rojizo:"#c5602a"},MANO={zonta:"☂️",maleta:"🧳",flor:"🌷",libro:"📕"};
const cara=p=>`<svg viewBox="0 0 120 150" aria-hidden="true"><rect width="120" height="150" fill="#e8eef0"/>${p.sexo==="f"?`<path d="M30 56q0-36 30-36t30 36v46H30z" fill="${COL[p.pelo]}"/>`:`<path d="M34 54q0-34 26-34t26 34z" fill="${COL[p.pelo]}"/>`}<path d="M18 150v-28q0-20 24-22h36q24 2 24 22v28z" fill="${COL[p.abrigo]}"/><path d="M60 102v48" stroke="#0004" stroke-width="2"/><rect x="51" y="82" width="18" height="22" fill="#e3b493"/><ellipse cx="60" cy="62" rx="22" ry="26" fill="#f0c6a6"/><path d="M${p.sexo==="f"?"38 56q4-22 22-22t22 22q-12-12-22-12t-22 12":"38 50q4-18 22-18t22 18q-10-8-22-8t-22 8"}z" fill="${COL[p.pelo]}"/><circle cx="51" cy="62" r="2.6" fill="#222"/><circle cx="69" cy="62" r="2.6" fill="#222"/><path d="M53 76q7 5 14 0" fill="none" stroke="#8c4a3a" stroke-width="2.4"/>${p.gafas==="si"?`<g fill="none" stroke="#111" stroke-width="2.6"><circle cx="50" cy="62" r="8.5"/><circle cx="70" cy="62" r="8.5"/><path d="M58.500 62h3"/></g>`:""}${p.gorro!=="no"?`<path d="M35 44q0-30 25-30t25 30z" fill="${COL[p.gorro]}"/><rect x="33" y="39" width="54" height="10" rx="5" fill="${COL[p.gorro]}"/><path d="M33 44h54" stroke="#0003" stroke-width="2"/><circle cx="60" cy="13" r="6" fill="#fff"/>`:""}<text x="88" y="140" font-size="32" text-anchor="middle">${MANO[p.mano]}</text></svg>`;
function testigo(J){
  const T=D.juegos.testigo,AT=["sexo","gorro","gafas","abrigo","pelo","mano"],op=a=>Object.keys(T[a]),n=[4,6,9][J.n-1],gente=()=>Object.fromEntries(AT.map(a=>[a,uno(op(a))]));
  const culpa=gente(),ps=[culpa];while(ps.length<n){const x={...culpa};for(const a of azar(AT).slice(0,J.n===1?4:3))x[a]=uno(op(a));if(!ps.some(p=>AT.every(a=>p[a]===x[a])))ps.push(x)}
  const orden=azar(ps);let quedan=ps,pistas=[];for(const a of azar(AT)){const f=quedan.filter(p=>p[a]===culpa[a]);if(f.length<quedan.length){pistas.push(a);quedan=f}if(quedan.length===1)break}
  let k=1,fin=false;const cs=()=>pistas.slice(0,k).map(a=>T[a][culpa[a]]);
  const habla=()=>J.oye(cs(),k<pistas.length?"Esto vio el testigo. Toca a quien creas que fue, o pide otra pista.":"Con estas pistas ya solo puede ser una persona.",{voz:false});habla();if(activo())todo(cs());
  J.T.innerHTML=`<div class="sos">${orden.map((p,i)=>`<button data-i="${i}" aria-label="Sospechoso ${i+1}">${cara(p)}</button>`).join("")}</div><div class="acc">${pistas.length>1?`<button class="btn sec" data-pista>Otra pista</button>`:""}</div>`;
  const mas=$("[data-pista]",J.T);if(mas)mas.onclick=()=>{k++;habla();todo([T[pistas[k-1]][culpa[pistas[k-1]]]]);J.di("");if(k>=pistas.length)mas.remove()};
  $(".sos",J.T).onclick=e=>{const b=e.target.closest("[data-i]");if(!b||fin||b.classList.contains("fuera"))return;const p=orden[b.dataset.i];
    if(p!==culpa){const m=pistas.slice(0,k).find(a=>p[a]!==culpa[a]);b.classList.add("fuera");
      if(m)J.mal(`No cuadra. El testigo dijo: ${dice(T[m][culpa[m]])}`);else J.di(`Podría ser, pero no. ${mas&&mas.isConnected?"Pide otra pista.":""}`);return}
    fin=true;b.classList.add("si");if(mas)mas.remove();const s=culpa.sexo==="m"?T.el:T.ella;todo([s]);J.bien(`${dice(s)}<br>${cs().map(c=>dice(c)).join("<br>")}`,"Otro caso")}}

/* ---------- letrero ---------- */
function letrero(J){
  const [a,b]=[[3,4],[5,6],[7,10]][J.n-1],x=otro("le",D.palabras.filter(p=>{const t=sinAc(p.ru);return /^[а-яё]+$/.test(t)&&t.length>=a&&t.length<=b}),p=>p.id),t=sinAc(x.ru),ex=azar([..."абвгдежзиклмнопрстуфхцчшщыьэюя"].filter(l=>!t.includes(l))).slice(0,[0,2,3][J.n-1]),fs=azar([...t,...ex]);let i=0,f=0;
  J.oye({ru:x.ru,es:x.es,v:x.v},`Escucha y escribe: <b>${h(x.es)}</b>`);
  J.T.innerHTML=`<div class="neon" lang="ru" aria-live="polite">${[...t].map(()=>`<span>·</span>`).join("")}</div><div class="letras" lang="ru">${fs.map(l=>`<button data-l="${l}">${l}</button>`).join("")}</div>`;
  const sp=J.T.querySelectorAll(".neon span");
  $(".letras",J.T).onclick=e=>{const b=e.target.closest("[data-l]");if(!b||b.disabled||i>=t.length)return;
    if(b.dataset.l!==t[i]){agita(b);if(++f>=2){const s=[...J.T.querySelectorAll("[data-l]")].find(q=>!q.disabled&&q.dataset.l===t[i]);s.classList.add("pista");J.mal("Te marco la que sigue.")}else J.mal(`Todavía no va esa. Escucha otra vez.`);return}
    b.disabled=true;b.classList.remove("pista");sp[i].textContent=t[i];sp[i].className="on";i++;f=0;J.di("");
    if(i===t.length){$(".neon",J.T).classList.add("todo");$(".letras",J.T).hidden=true;if(x.frase)todo([{ru:x.ru,v:x.v},{ru:x.frase,v:x.v}]);J.bien(`<b lang="ru">${ver(x.ru)}</b>: ${h(x.es)}${x.frase?`<br>${dice({ru:x.frase,es:x.fes})}`:""}`,"Otro letrero")}}}
return {pantalla,LISTA,trazo}})();
