"use strict";
/* Palabras, pronunciación, temas sueltos y simulacro A2 */
const ESTUDIO=(()=>{
/* ---------- repaso de palabras ---------- */
const DIA=864e5,ESP=[0,1,3,7,16,35,80];
const mazoP=()=>{const l=[...D.palabras],h=new Set(l.map(p=>sinAc(p.ru).toLowerCase()));
  const mias=S.guardados.filter(g=>g.tipo==="palabra"&&!h.has(g.id)&&g.datos).map(g=>({id:"g:"+g.id,ru:g.datos.ru,es:g.datos.es,v:"f"}));return [...mias,...l]};
/* dónde está el hueco: palabra entera, para que «в» no aparezca dentro de otra */
const sitio=p=>{const L=/[\p{L}\u0301]/u;for(let i=p.frase.indexOf(p.hueco);i>=0;i=p.frase.indexOf(p.hueco,i+1))if(!L.test(p.frase[i-1]||" ")&&!L.test(p.frase[i+p.hueco.length]||" "))return i;return p.frase.indexOf(p.hueco)};
/* cada palabra tiene dos memorias: reconocerla (k "r") y decirla (k "d"). Entender no es lo mismo que poder decir */
const llave=(p,k)=>k==="d"?p.id+"<":p.id,est=(p,k)=>S.repaso[llave(p,k)],META=()=>+mem.get("ret",.9);
const fuerza=a=>a.s??[.4,1,3,7,16,35,80][a.e],entera=a=>a&&{...a,s:fuerza(a),d:a.d??5},recuerda=(a,t=Date.now())=>a?MEMORIA.R(entera(a),t):0;
const espera=(m,g)=>g<2?6e5:Math.max(.6,MEMORIA.plazo(m.s,META()))*DIA;
/* g: 0 recién vista, 1 no la sabía, 2 costó, 3 la sabía, 4 facilísima. «corrige» cambia la última respuesta en vez de sumar otra */
function anotaP(p,g,k="r",corrige){if(typeof g==="boolean")g=g?3:1;const a=corrige?corrige.a:est(p,k),t=Date.now(),m=MEMORIA.paso(entera(a),Math.max(1,g),t),id=llave(p,k);
  const r={e:g<2&&!a?0:ESP.filter((x,i)=>i&&m.s>=x).length,t:t+espera(m,g)*(.95+Math.random()*.1),u:t,n:a?a.n||t:t,s:+m.s.toFixed(3),d:+m.d.toFixed(3),f:(a&&a.f||0)+(a&&g===1&&fuerza(a)>=1?1:0),c:a?a.c||0:1};
  const v=S.hist[id]||"";S.hist[id]=MEMORIA.anota(corrige?v.split(",").slice(0,-1).join(","):v,t,Math.max(1,g));S.repaso[id]=r;manda("/api/repaso",{id,...r,g:Math.max(1,g),corrige:corrige?1:0})}
/* con 300 repasos empieza a ajustarse a tu memoria, y lo repite cada vez que el historial crece un tercio */
let ajustando=false;
async function afina(){const A=S.ajuste||{n:0},n=Object.values(S.hist).reduce((x,h)=>x+Math.max(0,h.split(",").length-1),0);if(ajustando||n<300||n<A.n*1.33)return;ajustando=true;
  try{const r=await MEMORIA.ajusta(S.hist);if(r.antes===undefined)return;const o={t:Date.now(),n,w:r.w||null};S.ajuste=o;manda("/api/ajuste",o);MEMORIA.usa(o.w);
    /* se recalcula cada palabra desde su historial, si está completo */
    const l=[];for(const id in S.hist){const a=S.repaso[id],h=MEMORIA.lee(S.hist[id]);if(!a||!a.c||!h.length)continue;const m=MEMORIA.repite(h),b={...a,s:+m.s.toFixed(3),d:+m.d.toFixed(3)};if(h.at(-1)[1]>1)b.t=a.u+Math.max(.6,MEMORIA.plazo(m.s,META()))*DIA;S.repaso[id]=b;l.push([id,b])}manda("/api/repasos",{l})}finally{ajustando=false}}
/* vocabulario del nivel: lo que hoy reconocerías y dirías, lo firme (aguanta tres semanas o más) y lo que no has visto */
function vocabulario(){const l=D.palabras.filter(p=>!p.x),v=l.map(p=>est(p)).filter(Boolean),q=l.map(p=>est(p,"d")).filter(Boolean),sum=x=>Math.round(x.filter(a=>fuerza(a)>=1).reduce((n,a)=>n+recuerda(a),0));
  return {total:l.length,hoy:sum(v),decir:sum(q),firmes:v.filter(a=>fuerza(a)>=21).length,camino:v.filter(a=>fuerza(a)<21).length,nuevas:l.length-v.length}}
/* de lo que de verdad tocó repasar (un día o más después), cuánto recordabas */
function acierto(){const x=[];for(const id in S.hist){const h=MEMORIA.lee(S.hist[id]);for(let i=1;i<h.length;i++)if(h[i][0]-h[i-1][0]>=DIA*.9)x.push(h[i])}x.sort((a,b)=>b[0]-a[0]);const u=x.slice(0,200);return {n:u.length,pct:u.length?Math.round(100*u.filter(y=>y[1]>1).length/u.length):0}}
let paso=0;
const raiz=p=>sinAc(p.ru).toLowerCase().slice(0,4);
/* qué sigue: primero lo que está por olvidarse; las nuevas y el paso a «decirla» se intercalan */
function eligeP(fuera=[],soloVistas=false){
  const ya=Date.now(),l=mazoP().filter(p=>!fuera.includes(p.id)),toca=[],decir_=[],nuevas=[];
  for(const p of l){const a=est(p),b=est(p,"d"),junto=x=>x&&ya-x.u<DIA/2;
    if(!a){if(!soloVistas)nuevas.push(p);continue}
    if(a.t<=ya&&!junto(b))toca.push({p,k:"r",r:recuerda(a,ya)});
    if(b){if(b.t<=ya&&(!junto(a)||fuerza(b)<1))toca.push({p,k:"d",r:recuerda(b,ya)})}else if(fuerza(a)>=7&&!junto(a))decir_.push({p,k:"d"})}
  /* si se juntaron muchas tras una pausa, primero las que todavía puedes salvar */
  toca.sort(toca.length>30?(a,b)=>b.r-a.r:(a,b)=>a.r-b.r);paso++;
  const una=()=>toca[Math.random()*Math.min(4,toca.length)|0];
  if(toca.length>40)return una();
  if(paso%4===2&&decir_.length)return decir_[Math.random()*decir_.length|0];
  if(nuevas.length&&(paso%3===0||!toca.length)){/* dos palabras parecidas no se estrenan el mismo día */
    const hoy=new Set(l.filter(p=>est(p)&&ya-est(p).u<DIA*.8).map(raiz));return {p:nuevas.find(p=>!hoy.has(raiz(p)))||nuevas[0],k:"r"}}
  return una()||decir_[0]||null}
const nuevasHoy=()=>{const d=new Date().toDateString();return Object.entries(S.repaso).filter(([k,r])=>!k.endsWith("<")&&fuerza(r)<3&&new Date(r.n).toDateString()===d).length};
const otras=(p,k)=>{const v=sinAc(p[k]||"").toLowerCase();const s=new Set([v]),r=[];for(const x of azar(D.palabras)){const y=sinAc(x[k]).toLowerCase();if(!s.has(y)&&(k!=="es"||!x.es.split(/[;,(]/)[0].includes(p.es.split(/[;,(]/)[0].trim()))){s.add(y);r.push(x[k])}if(r.length===3)break}return r};
const pieP=p=>(p.frase?`<div class="lin" style="margin-top:14px">${son(p.frase,p.v)}<div>${ru(p.frase)}<div class="es">${h(p.fes)}</div></div></div>`:"");
/* pinta una palabra en el; al(ok) cuando termina */
function unaP(el,p,al,k="r"){
  const a=est(p,k);let x="";
  if(!a&&k==="r"){el.innerHTML=`<p class="es">Palabra nueva</p><div class="grp">${ru(p.ru)}</div><div class="fila" style="margin:6px 0 10px">${son(p.ru,p.v,0)}<b style="font-size:20px">${h(p.es)}</b></div>${pieP(p)}<div class="acc"><button class="btn">Vista</button></div>`;
    $(".acc .btn",el).onclick=e=>{e.target.parentNode.remove();anotaP(p,0);al(true)};return}
  const z=Math.random(),tipo=k==="d"?(!a||a.e<4?"elige":"escribe"):a.e<2?(z<.5?"oye":"lee"):p.frase&&z<.4?"hueco":z<.7?"oye":"lee";
  const fin=ok=>{anotaP(p,ok,k);const d=$(".exp",el);if(d)d.insertAdjacentHTML("beforeend",pieP(p));al(ok)};
  if(tipo==="oye"||tipo==="lee"){el.innerHTML=(tipo==="oye"?`<p class="es" style="margin-bottom:12px">¿Qué palabra oyes?</p><div class="aud" style="display:flex;gap:10px">${son(p.ru,p.v,0)}${lento(p.ru,p.v)}</div>`:`<div class="grp">${ru(p.ru)}</div>`)+`<div class="ej"></div>`;
    if(tipo==="lee")el.querySelector(".ru").querySelectorAll(".w").forEach(w=>w.classList.remove("w"));
    opciones($(".ej",el),[p.es,...otras(p,"es")],"",fin,p.ru);el.suena=()=>tipo==="oye"&&decir(p.ru,p.v);return}
  if(tipo==="hueco"){const i=sitio(p);el.innerHTML=`<p class="es" style="margin-bottom:8px">${h(p.fes)}</p><p class="preg" lang="ru">${ver(p.frase.slice(0,i))}<span class="raya">&nbsp;</span>${ver(p.frase.slice(i+p.hueco.length))}</p><div class="ej"></div>`;opciones($(".ej",el),[p.hueco,...otras(p,"hueco")],p.es,fin,"");return}
  if(tipo==="elige"){el.innerHTML=`<p class="preg">${h(p.es)}</p><div class="ej"></div>`;opciones($(".ej",el),[p.ru,...otras(p,"ru")],"",fin,p.ru);return}
  el.innerHTML=`<p class="es">Escríbela en ruso</p><p class="preg">${h(p.es)}</p>${p.fes?`<p class="es">${h(p.fes)}</p>`:""}<div class="ej"></div>`;escribir($(".ej",el),{ok:[p.ru,...(p.hueco?[p.hueco]:[])],ru:p.ru,exp:p.es},fin)}
const plazo=ms=>{const d=ms/DIA;return d<.4?"en un rato":d<1.5?"mañana":d<14?Math.round(d)+" días":d<60?Math.round(d/7)+" semanas":d<365?Math.round(d/30)+" meses":"más de un año"};
/* otra frase con la misma palabra, sacada de las tarjetas: recordarla en un solo contexto no basta */
let usos=null;
function otraFrase(p){if(!usos){usos=new Map();for(const c of D.tarjetas)if(c.tipo==="frase")for(const x of new Set(sinAc(c.ru).toLowerCase().match(/[а-яё-]{3,}/g)||[]))usos.has(x)?usos.get(x).push(c):usos.set(x,[c])}
  const l=[p.ru,p.hueco||""].flatMap(x=>usos.get(sinAc(x).toLowerCase())||[]);const c=l[Math.random()*l.length|0];return c?{frase:c.ru,fes:c.es,v:c.v}:null}
/* el mazo: ves la palabra, piensas, la destapas y dices cómo te fue */
function mazo(){
  const rec=[],vuelve=[];let n=0,previa=null,avisado=false;
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#mio">Basta por ahora</button><button class="btn sec" id="co" hidden>Corregir la anterior</button></div><div class="hoja mazo" id="hj"></div>`;M.onclick=irA;const H=$("#hj"),co=$("#co");afina();
  const teclas=e=>{if(e.target.closest("input,textarea,select")||e.ctrlKey||e.metaKey)return;const v=$("#ver",H);if(v&&(e.key===" "||e.key==="Enter")){e.preventDefault();v.click()}else if(!v&&/^[1-4]$/.test(e.key)){const b=$(`[data-n="${e.key}"]`,H);if(b)b.click()}};
  document.addEventListener("keydown",teclas);limpiar.push(()=>document.removeEventListener("keydown",teclas));
  const carta=(p,k,corrige)=>{const a=corrige?corrige.a:est(p,k)||null,dice=k==="d",tr="truco:"+p.id;co.hidden=!previa;
    H.innerHTML=`<p class="es">${dice?"¿Cómo se dice en ruso? Dila en voz alta.":"¿Qué significa?"}</p>${dice?`<p class="grp">${h(p.es)}</p>${p.fes?`<p class="es" style="margin-top:8px">${h(p.fes)}</p>`:""}`:`<div class="grp">${ru(p.ru)}</div><div class="fila">${son(p.ru,p.v,0)}${lento(p.ru,p.v)}</div>`}<div class="acc"><button class="btn" id="ver">Destapar</button>${dice?`<button class="btn sec" id="pi">Una pista</button>`:""}</div>`;
    H.querySelectorAll(".w").forEach(w=>w.classList.remove("w"));if(!dice)decir(p.ru,p.v);
    if(dice)$("#pi",H).onclick=e=>{const x=sinAc(p.ru);e.target.outerHTML=`<span class="grp" lang="ru" style="font-size:26px;align-self:center">${h(x.slice(0,x.length>5?2:1))}…</span>`};
    $("#ver",H).onclick=()=>{parar();const firme=a&&fuerza(a)>=14,f=firme&&Math.random()<.6&&otraFrase(p)||p,truco=S.escritos[tr]||"",dura=a&&a.f>=4;
      H.innerHTML=`<div class="grp">${ru(p.ru)}</div><div class="fila" style="margin:6px 0 10px">${son(p.ru,p.v,0)}<b style="font-size:20px">${h(p.es)}</b></div>${pieP(f)}<details class="truco" ${truco||dura?"open":""}><summary>${truco?"Tu truco":dura?"Esta se te resiste: ponle un truco":"Ponerle un truco"}</summary><textarea rows="2" maxlength="200" aria-label="Tu truco para recordarla" placeholder="Una imagen, un sonido parecido, algo absurdo…">${h(truco)}</textarea></details><p class="es" style="margin-top:18px">¿Cómo te fue?</p><div class="notas">${["No la sabía","Me costó","La sabía","Facilísima"].map((x,i)=>{const m=MEMORIA.paso(entera(a),i+1,Date.now());return `<button class="btn sec" data-n="${i+1}"><b>${x}</b><span>${plazo(espera(m,i+1))}</span></button>`}).join("")}</div>`;
      $(".truco textarea",H).onchange=e=>{const v=e.target.value.trim();S.escritos[tr]=v;manda("/api/escrito",{id:tr,texto:v})};
      if(dice)decir(p.ru,p.v);H.querySelectorAll("[data-n]").forEach(b=>b.onclick=()=>{const g=+b.dataset.n,i=vuelve.findIndex(x=>x.p===p&&x.k===k);if(i>=0)vuelve.splice(i,1);anotaP(p,g,k,corrige);if(g===1)vuelve.push({p,k,en:n+6});previa={p,k,a};va()})}};
  co.onclick=()=>{const c=previa;previa=null;parar();carta(c.p,c.k,{a:c.a})};
  /* lo que fallas vuelve unas seis tarjetas después, en la misma sesión, hasta que salga */
  const va=()=>{parar();n++;scrollTo(0,0);const tope=!avisado&&nuevasHoy()>=10;let q=vuelve.find(x=>x.en<=n);if(!q)q=eligeP([...rec.slice(-5),...vuelve.map(x=>x.p.id)],tope)||vuelve[0];
    if(!q&&tope){avisado=true;co.hidden=!previa;H.innerHTML=`<h2>Ya viste bastantes palabras nuevas hoy</h2><p style="margin-top:10px">Se recuerdan mejor si las dejas reposar. Si quieres seguir, sigue: no pasa nada.</p><div class="acc"><button class="btn" id="si">Seguir un rato</button><button class="btn sec" data-ir="#mio">Dejarlo aquí</button></div>`;$("#si").onclick=va;return}
    if(!q){co.hidden=!previa;H.innerHTML=`<h2>No hay nada que repasar</h2><p style="margin-top:10px">Cada palabra volverá sola cuando esté a punto de olvidarse.</p>`;return}
    rec.push(q.p.id);carta(q.p,q.k)};va()}
/* medirse: 40 palabras al azar de la lista; con eso se estima el resto, con su margen */
function medir(){
  const N=40,ps=azar(D.palabras.filter(p=>!p.x)).slice(0,N),tot=D.palabras.filter(p=>!p.x).length,mal=[];let i=0,bien=0,error=0;
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#mio">Salir</button></div><div class="hoja" id="hj"></div>`;M.onclick=irA;const H=$("#hj");
  const va=()=>{parar();if(i===N)return fin();const p=ps[i++],ops=azar([p.es,...otras(p,"es")]);H.innerHTML=`<p class="es">¿Qué significa?</p><div class="grp">${ru(p.ru)}</div><div class="fila" style="margin-bottom:14px">${son(p.ru,p.v,0)}</div><div class="ops">${ops.map((o,k)=>`<button class="op" data-k="${k}">${h(o)}</button>`).join("")}</div><div class="acc"><button class="btn sec" data-k="-1">No la sé</button></div>`;
    H.querySelectorAll(".w").forEach(w=>w.classList.remove("w"));H.querySelectorAll("[data-k]").forEach(b=>b.onclick=()=>{const k=+b.dataset.k,ok=k>=0&&ops[k]===p.es;if(ok)bien++;else{mal.push(p);if(k>=0)error++}anotaP(p,ok?3:est(p)?1:0);va()})};
  const fin=()=>{/* se descuenta lo que se acierta adivinando, y el margen es el de Wilson al 90 % */
    const p=Math.max(0,(bien-error/3)/N),z=1.645,c=(p+z*z/2/N)/(1+z*z/N),m=z*Math.sqrt(p*(1-p)/N+z*z/4/N/N)/(1+z*z/N),r={t:Date.now(),lo:Math.max(0,c-m),hi:Math.min(1,c+m),n:N,tot};S.medidas=[r,...(S.medidas||[])];manda("/api/medida",r);senalAhora();
    H.innerHTML=`<h1>Reconoces entre ${Math.round(r.lo*100)} y ${Math.round(r.hi*100)} de cada 100</h1><p style="margin-top:12px">De las ${tot} palabras de la lista, serían entre ${Math.round(r.lo*tot)} y ${Math.round(r.hi*tot)}. Es una estimación con ${N} palabras al azar.</p><p style="margin-top:10px">Reconocer una palabra es más fácil que decirla. Para lo segundo está el mazo.</p>${mal.length?`<details open><summary>Las que no salieron</summary>${mal.map(p=>`<div class="pal">${son(p.ru,p.v)}<div><b lang="ru">${ver(p.ru)}</b> <span class="es">${h(p.es)}</span></div></div>`).join("")}</details>`:""}<div class="acc"><button class="btn" data-ir="#palabras/mazo">Abrir el mazo</button><button class="btn sec" data-ir="#mio">Volver a Mi ruso</button></div>`;scrollTo(0,0)};
  H.innerHTML=`<h1>¿Cuántas palabras sabes ya?</h1><p style="margin-top:12px">Cuarenta palabras al azar, unos cuatro minutos. Si no sabes una, toca «No la sé»: adivinar solo ensucia el resultado.</p><div class="acc"><button class="btn" id="em">Empezar</button></div>`;$("#em").onclick=va}
function panelV(){const v=vocabulario(),c=acierto(),m=(S.medidas||[])[0],q=n=>(100*n/v.total).toFixed(1)+"%";
  return `<section class="bloq"><h2>Tu vocabulario A2</h2>${v.total-v.nuevas?`<p><b style="font:800 44px/1.1 Sofia">${v.hoy}</b></p><p class="es">palabras que hoy reconocerías, de las ${v.total} de la lista. ${v.decir?`Y <b>${v.decir}</b> que podrías decir.`:"Cuando reconozcas bien una palabra, el mazo empezará a pedirte que la digas."}</p><div class="barv" role="img" aria-label="${v.firmes} firmes, ${v.camino} en camino, ${v.nuevas} sin ver"><i style="width:${q(v.firmes)}"></i><i style="width:${q(v.camino)}"></i></div><p class="leyv"><span>Firmes: ${v.firmes}</span><span>En camino: ${v.camino}</span><span>Sin ver: ${v.nuevas}</span></p>`:`<p>Son ${v.total} palabras. Empieza por medirte, así el mazo no te hace perder tiempo con lo que ya sabes.</p>`}${m?`<p style="margin-top:10px">Última medición, ${new Date(m.t).toLocaleDateString("es",{day:"numeric",month:"long"})}: reconoces entre ${Math.round(m.lo*100)} y ${Math.round(m.hi*100)} de cada 100.</p>`:""}${c.n>=20?`<p style="margin-top:10px">De lo último que tocó repasar, recordabas <b>${c.pct} de cada 100</b>.${S.ajuste&&S.ajuste.w?" Los plazos ya están ajustados a tu memoria.":""}</p>`:""}<div class="acc" style="margin-top:14px"><button class="btn" data-ir="#palabras/mazo">Abrir el mazo</button><button class="btn sec" data-ir="#palabras/medir">${m?"Medirme otra vez":"Medir cuántas sé"}</button><button class="btn sec" data-ir="#palabras">Practicar con ejercicios</button></div><label style="display:block;margin-top:14px">Cuánto quieres recordar <select id="re"><option value="0.85">85 %: menos repasos</option><option value="0.9">90 %: lo normal</option><option value="0.95">95 %: más firme, más del doble de repasos</option></select></label><details><summary>De dónde sale la lista</summary><p>Nos guiamos por el nivel básico (A2) de los exámenes de ruso para extranjeros: Н. П. Андрюшина, Т. В. Козлова, «Лексический минимум по русскому языку как иностранному. Базовый уровень», Златоуст. Pide unas 1300 palabras; aquí hay algo más. No pudimos leer ese libro entero, así que comprobamos cada palabra con los de A1 y B1 de la misma serie: todas las que cuentan aparecen en alguno de los dos. Algunas de las que solo están en el de B1 podrían ser de ese nivel. Las traducciones y las frases son nuestras. «Firme» quiere decir que debería aguantarte tres semanas o más sin repasarla.</p></details></section>`}
function palabras(q){
  if(q==="mazo")return mazo();if(q==="medir")return medir();
  const rec=[];let n=0,avisado=false;
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#camino">Basta por ahora</button></div><div class="hoja" id="hj"></div>`;M.onclick=irA;const H=$("#hj");
  const va=()=>{parar();n++;const tope=!avisado&&nuevasHoy()>=10,q=eligeP(rec.slice(-4),tope),p=q&&q.p;
    if(!p&&tope){avisado=true;H.innerHTML=`<h2>Ya viste bastantes palabras nuevas hoy</h2><p style="margin-top:10px">Se recuerdan mejor si las dejas reposar. Si quieres seguir, sigue: no pasa nada.</p><div class="acc"><button class="btn" id="si">Seguir un rato</button><button class="btn sec" data-ir="#camino">Dejarlo aquí</button></div>`;$("#si").onclick=va;return}
    if(!p){H.innerHTML=`<h2>No hay nada que repasar</h2><p style="margin-top:10px">Las palabras volverán solas cuando estén a punto de olvidarse.</p>`;return}
    rec.push(p.id);H.innerHTML=`<div class="uno"></div><div class="acc sig" hidden><button class="btn">Seguir</button></div>`;const U=$(".uno",H);const nueva=!est(p);
    unaP(U,p,()=>{if(nueva)return va();const s=$(".sig",H);s.hidden=false;const b=$("button",s);b.onclick=va;b.focus({preventScroll:true});s.scrollIntoView({block:"nearest"})},q.k);
    if(nueva)decir(p.ru,p.v);else U.suena&&U.suena()};va()}
/* palabra dentro de Descubrir */
function enFeed(){const q=eligeP([],true)||(nuevasHoy()<10?eligeP():null),p=q&&q.p;if(!p)return null;
  const a=document.createElement("article");a.className="s s-t";a.innerHTML=`<div class="t t-voc"><div class="cu"></div></div>`;const c=$(".cu",a);unaP(c,p,()=>{if(!$(".exp",c))c.insertAdjacentHTML("beforeend",`<p class="es" style="margin-top:16px">Volverá más adelante.</p>`)},q.k);
  a.dataset.id="";a.entra=()=>{if(solo()&&activo()&&(c.suena||/Palabra nueva/.test(c.textContent)))c.suena?c.suena():decir(p.ru,p.v)};a.sale=()=>parar();a.suelta=()=>{};return a}
/* juegos del scroll: salen de las palabras del curso, sin nota y sin tocar el repaso */
let ronda=Math.random()*3|0,usadas=[];
function toma(n,f=()=>true){const v=new Set(),r=[];for(const p of azar(D.palabras.filter(p=>!usadas.includes(p.id)&&f(p)))){if(v.has(p.es)||r.some(q=>sinAc(q.ru)===sinAc(p.ru)))continue;v.add(p.es);r.push(p);if(r.length===n)break}
  usadas.push(...r.map(p=>p.id));if(usadas.length>120)usadas=usadas.slice(-120);return r}
function juego(){
  const a=document.createElement("article");a.className="s s-t";a.dataset.id="";a.innerHTML=`<div class="t t-juego"><div class="cu"></div></div>`;const c=$(".cu",a);let suena=null;const k=[0,3,1,3,2][ronda++%5];
  if(k===3)suena=NUMEROS.carta(c);
  else if(k===0){const ps=toma(4);c.innerHTML=`<h3 style="margin-bottom:14px">Une las parejas</h3><div class="par"><div>${azar(ps).map(p=>`<button class="op" lang="ru" data-l="r" data-k="${p.id}">${ver(p.ru)}</button>`).join("")}</div><div>${azar(ps).map(p=>`<button class="op" data-l="e" data-k="${p.id}">${h(p.es)}</button>`).join("")}</div></div><p class="nota" aria-live="polite"></p>`;
    let sel=null,n=0;$(".par",c).onclick=e=>{const b=e.target.closest(".op");if(!b||b.disabled)return;const p=ps.find(x=>x.id===b.dataset.k);if(b.dataset.l==="r")decir(p.ru,p.v);
      if(!sel||sel.dataset.l===b.dataset.l){if(sel)sel.classList.remove("elegida");sel=sel===b?null:b;if(sel)sel.classList.add("elegida");return}
      const o=sel;sel=null;o.classList.remove("elegida");if(o.dataset.k===b.dataset.k){[o,b].forEach(x=>{x.classList.add("si");x.disabled=true});if(++n===4)$(".nota",c).textContent="Las cuatro. Desliza cuando quieras."}
      else{[o,b].forEach(x=>x.classList.add("no"));setTimeout(()=>[o,b].forEach(x=>x.classList.remove("no")),600)}}}
  else if(k===1){const [p]=toma(1,p=>p.frase&&p.hueco&&p.frase.includes(p.hueco)),i=sitio(p);
    c.innerHTML=`<p class="es" style="margin-bottom:8px">${h(p.fes)}</p><p class="preg" lang="ru">${ver(p.frase.slice(0,i))}<span class="raya">&nbsp;</span>${ver(p.frase.slice(i+p.hueco.length))}</p><div class="ej"></div>`;
    opciones($(".ej",c),[p.hueco,...otras(p,"hueco")],`${p.ru}: ${p.es}.`,()=>{},p.frase)}
  else{const [p,q]=toma(2,p=>p.frase&&p.fes),si=Math.random()<.5;suena=()=>decir(p.frase,p.v);
    c.innerHTML=`<p class="es" style="margin-bottom:12px">¿Dice esto?</p><div class="aud">${son(p.frase,p.v,0)}</div><p class="preg">${h((si?p:q).fes)}</p><div class="ej"></div>`;
    opciones($(".ej",c),si?["Sí","No"]:["No","Sí"],p.fes,()=>{},p.frase)}
  a.entra=()=>{if(suena&&solo()&&activo())suena()};a.sale=()=>parar();a.suelta=()=>{};return a}

/* ---------- pronunciación ---------- */
let gr=null;
async function oirme(b,sal,frase){
  if(gr){gr.stop();return}
  try{parar();const st=await navigator.mediaDevices.getUserMedia({audio:true});gr=new MediaRecorder(st);const p=[];gr.ondataavailable=e=>p.push(e.data);
    gr.onstop=()=>{st.getTracks().forEach(t=>t.stop());gr=null;b.textContent="Grabar otra vez";const bl=new Blob(p,{type:p[0]?.type});sal.innerHTML="";const a=document.createElement("audio");a.controls=true;a.src=URL.createObjectURL(bl);sal.append(a);
      if(VOZIA.lista()){const q=document.createElement("button");q.className="btn sec";q.textContent="¿Se entiende?";sal.append(q);q.onclick=async()=>{q.disabled=true;q.textContent="Escuchando…";try{const o=await VOZIA.transcribe(bl);const ok=norma(o)===norma(frase);sal.insertAdjacentHTML("beforeend",`<div class="exp" role="status"><b>${ok?"Se entiende":o?"Entendió otra cosa":"No entendió nada"}</b>${o?ru(o):"Prueba más cerca del micrófono."}${ok||!o?"":`<div class="es" style="color:inherit">Puede ser tu pronunciación o un fallo del reconocimiento. Escucha el modelo despacio y repite.</div>`}</div>`);q.remove()}catch(e){q.disabled=false;q.textContent="¿Se entiende?";aviso(e.message)}}}};
    gr.start();b.textContent="Parar";setTimeout(()=>{if(gr)gr.stop()},12000)}catch(e){aviso("No pude usar el micrófono. Revisa el permiso en el navegador.")}}
function pronuncia(id){
  limpiar.push(()=>{if(gr){try{gr.stop()}catch(e){}}});
  const x=D.pronunciacion.find(p=>p.id===id);
  if(!x){M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#camino">Volver</button></div><div class="cab"><div><h1>Pronunciación</h1><p>Ocho cosas que más cambian cómo suenas. Empieza por la que quieras.</p></div></div><div class="lista">${D.pronunciacion.map(p=>`<button class="lib" data-ir="#pronunciar/${p.id}"><div class="cu"><h3 lang="ru">${ver(p.t)}</h3><p class="es" style="margin-top:6px" lang="ru">${ver(p.frases[0].ru)}${p.pares[0]?", "+ver(p.pares[0].a.ru)+" y "+ver(p.pares[0].b.ru):""}</p></div></button>`).join("")}</div>`;M.onclick=irA;return}
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#pronunciar">Volver</button></div><div class="hoja"><h1 lang="ru">${ver(x.t)}</h1><p style="margin-top:12px;font-size:19px">${ver(x.idea)}</p><p class="exp">${ver(x.truco)}</p>${x.pares.length?`<h2 style="margin:30px 0 8px">¿Cuál oyes?</h2><div id="pa"></div>`:""}<h2 style="margin:30px 0 4px">Repite</h2><p class="es">Escucha, grábate y compara. No se guarda nada.</p>${x.frases.map((f,i)=>`<div style="padding:15px 0;border-bottom:1px solid var(--linea)"><div class="lin" style="grid-template-columns:auto auto 1fr">${son(f.ru,f.v)}${lento(f.ru,f.v,1)}<div>${ru(f.ru)}<div class="es">${h(f.es)}</div></div></div><div class="fila"><button class="btn sec" data-g="${i}">Grabarme</button><span class="fila gr"></span></div></div>`).join("")}</div>`;
  M.onclick=e=>{const g=e.target.closest("[data-g]");if(g){oirme(g,$(".gr",g.parentNode),x.frases[g.dataset.g].ru);return}irA(e)};
  if(x.pares.length){const P=$("#pa");let ult=null;const va=s=>{let p;do p=x.pares[Math.random()*x.pares.length|0];while(p===ult&&x.pares.length>1);ult=p;const k=Math.random()<.5?"a":"b",c=p[k],o=p[k==="a"?"b":"a"];
    P.innerHTML=`<div class="aud" style="display:flex;gap:10px">${son(c.ru,"f",0)}${lento(c.ru,"f")}</div><div class="ej"></div><div class="acc" hidden><button class="btn">Otra</button></div>`;
    const tx=z=>z.ru+" ("+z.es+")";opciones($(".ej",P),[tx(c),tx(o)],"",()=>{const d=$(".exp",P);d.insertAdjacentHTML("beforeend",`<div class="fila" style="margin-top:8px">${son(c.ru)} ${ver(c.ru)} &nbsp; ${son(o.ru)} ${ver(o.ru)}</div>`);const a=$(".acc",P);a.hidden=false;$("button",a).onclick=()=>va(1)});if(s)decir(c.ru,"f")};va()}}

/* ---------- gramática para consultar ---------- */
const vistaG=(g,n)=>S.escenas.includes(`g/${g}/${n}`);
const tablaG=x=>`<div class="tabla"><table>${x.tabla.map((f,i)=>`<tr>${f.map((c,j)=>i&&j?`<td>${ru(c)}</td>`:`<th>${ver(c)}</th>`).join("")}</tr>`).join("")}</table></div>`;
function gramatica(id,n){
  const x=D.gramatica.find(g=>g.id===id);M.onclick=irA;
  if(!x){const sg=D.gramatica.map(g=>[g,g.partes.findIndex((p,i)=>!vistaG(g.id,i+1))]).find(([g,i])=>i>=0);
    M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#camino">Volver</button></div><div class="cab"><div><h1>Gramática</h1><p>Porciones de uno o dos minutos: una idea, ejemplos para oír y tres preguntas. Empieza por el tema que quieras.</p></div>${sg?`<button class="btn" data-ir="#gramatica/${sg[0].id}/${sg[1]+1}">${sg[1]||sg[0]!==D.gramatica[0]?"Seguir":"Empezar"}: ${ver(sg[0].partes[sg[1]].t)}</button>`:""}</div>
      <div class="temas">${D.gramatica.map(g=>`<section><button class="tt" data-ir="#gramatica/${g.id}"><b lang="ru">${ver(g.t)}</b></button><div class="pors">${g.partes.map((p,i)=>`<button class="por ${vistaG(g.id,i+1)?"luz":""}" data-ir="#gramatica/${g.id}/${i+1}">${ver(p.t)}</button>`).join("")}</div></section>`).join("")}</div>
      <section class="bloq"><h2>Para imprimir o leer con calma</h2><p style="margin-bottom:12px">Cada tema en PDF, con sus ejercicios y la clave al final.</p><div class="pors">${window.LOCAL?`<a class="por pdf" href="./pdf/gramatica-completa.pdf" target="_blank" rel="noopener"><b>Cuaderno completo</b></a>${D.gramatica.map(g=>`<a class="por pdf" lang="ru" href="./pdf/gramatica-${g.id}.pdf" target="_blank" rel="noopener">${ver(g.t)}</a>`).join("")}`:""}</div></section>`;return}
  const p=x.partes[n-1];
  if(!p){M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#gramatica">Todos los temas</button></div><div class="hoja"><h1 lang="ru">${ver(x.t)}</h1><p style="margin:12px 0 18px;font-size:19px">${ver(x.idea)}</p><div class="ext" style="margin:0">${x.partes.map((p,i)=>`<button class="${vistaG(x.id,i+1)?"luz":""}" data-ir="#gramatica/${x.id}/${i+1}"><b>${ver(p.t)}</b><span lang="ru">${ver(p.ej[0].ru)}</span></button>`).join("")}</div><h2 style="margin:30px 0 0">Todo junto</h2>${tablaG(x)}<details><summary>Detalles y excepciones</summary><ul style="padding-left:20px">${x.mas.map(m=>`<li style="margin:9px 0">${ver(m)}</li>`).join("")}</ul></details><div class="acc">${x.tema?`<button class="btn" data-ir="#tema/${x.tema}">Practicar este tema</button>`:x.id==="numeros"?`<button class="btn" data-ir="#numeros">Máquina y práctica</button>`:""}${window.LOCAL?`<a class="btn sec" style="text-decoration:none" href="./pdf/gramatica-${x.id}.pdf" target="_blank" rel="noopener">Abrir en PDF</a>`:""}${x.piso?`<button class="btn sec" data-ir="#escena/${x.piso}/historia">Ver la historia del piso</button>`:""}</div></div>`;return}
  n=+n;const sig=x.partes[n],otro=D.gramatica[D.gramatica.indexOf(x)+1];
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#gramatica/${x.id}" lang="ru">${ver(x.t)}</button></div><div class="hoja" id="hj"><h1 lang="ru">${ver(p.t)}</h1><p style="margin:12px 0 18px;font-size:20px;line-height:1.5">${ver(p.idea)}</p>${p.ej.map(e=>`<div class="eje">${son(e.ru,e.v)}<div><div class="ru">${ru(e.ru)}</div><div class="es">${h(e.es)}</div></div></div>`).join("")}<div class="acc"><button class="btn" id="pr">Probar con tres frases</button></div></div>`;
  $("#pr").onclick=()=>{parar();habDe.repite=true;serie($("#hj"),azar(p.items),habDe,(b,f)=>{const k=`g/${x.id}/${n}`;if(!S.escenas.includes(k)){S.escenas.push(k);manda("/api/escena",{id:k})}senalAhora();
    $("#hj").innerHTML=`<h2>${f.length?"La idea ya la tienes":"Entendido a la primera"}</h2>${f.length?`<p style="margin-top:10px">${ver(p.idea)}</p>`:""}<div class="acc">${sig?`<button class="btn" data-ir="#gramatica/${x.id}/${n+1}" lang="ru">Siguiente: ${ver(sig.t)}</button>`:x.tema?`<button class="btn" data-ir="#tema/${x.tema}">Practicar todo el tema</button>`:x.id==="numeros"?`<button class="btn" data-ir="#numeros/c">Practicar números</button>`:otro?`<button class="btn" data-ir="#gramatica/${otro.id}/1">Otro tema: ${ver(otro.t)}</button>`:""}<button class="btn sec" data-ir="#gramatica">Dejarlo aquí</button></div>`;scrollTo(0,0)})}}

/* ---------- temas sueltos ---------- */
const TEMAS={lugar:"Dónde, a dónde, de dónde",gustar:"Lo que te gusta",tiempo:"Pasado, presente y futuro",concordancia:"Género y de quién es",genitivo:"Lo que falta y lo que se cuenta",instrumental:"Con quién y con qué",prefijos:"Entrar, salir, llegar",cual:"Describir y comparar"};
function tanda(pat,n){const l=D.banco.temas.filter(x=>x.pat===pat);const p=x=>S.practicados.includes(x.id)?(S.fallos.includes(x.id)?1:2):0;const o=azar(l).sort((a,b)=>p(a)-p(b));const es=o.filter(x=>x.hab==="escucha").slice(0,2);return azar([...es,...o.filter(x=>x.hab!=="escucha")].slice(0,n))}
function tema(pat){
  if(!TEMAS[pat])return location.hash="#camino";
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#camino">Volver</button><span class="es">${TEMAS[pat]}</span></div><div class="hoja" id="hj"></div>`;M.onclick=irA;const H=$("#hj");habDe.repite=true;
  const va=()=>serie(H,tanda(pat,8),habDe,(b,f)=>{H.innerHTML=`<h2>${f.length?"Vas fijando el patrón":"Te salieron a la primera"}</h2>${f.length?'<p style="margin-top:8px">Estas merecen otra mirada:</p>'+repasa(f):""}<div class="acc"><button class="btn" id="ot">Otras frases</button><button class="btn sec" data-ir="#camino">Dejarlo aquí</button></div>`;$("#ot").onclick=va;senalAhora()});va()}

/* ---------- simulacro A2 ---------- */
const PARTES={gramatica:"Léxico y gramática",lectura:"Lectura",escucha:"Escucha"};
function simulacro(){
  let g=mem.get("simA2",null);const todos=[...D.banco.simulacro,...D.banco.temas],bus=i=>todos.find(x=>x.id===i);
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#mio">Salir</button><span class="es" id="pt"></span></div><div class="hoja" id="hj"></div>`;M.onclick=irA;const H=$("#hj");
  const inicio=()=>{H.innerHTML=`<h1>Simulacro A2</h1><p style="margin-top:12px">Tres partes, como en el examen: gramática, lectura y escucha. Son unos 25 minutos. No te diré si aciertas hasta el final.</p><p style="margin-top:10px">Puedes salir cuando quieras: se queda donde lo dejes.</p><div class="acc"><button class="btn" id="em">${g?"Seguir donde lo dejé":"Empezar"}</button>${g?'<button class="btn sec" id="nu">Empezar de nuevo</button>':""}</div>`;
    const nuevo=()=>{const s=D.banco.simulacro,ex=["lugar","gustar","tiempo","concordancia","genitivo"].map(p=>azar(D.banco.temas.filter(x=>x.pat===p&&x.hab==="gramatica")).sort((a,b)=>S.practicados.includes(a.id)-S.practicados.includes(b.id))[0]);
      g={o:[...azar(s.filter(x=>x.hab==="gramatica")),...ex,...azar(s.filter(x=>x.hab==="lectura")),...azar(s.filter(x=>x.hab==="escucha"))].map((x,i)=>x.id),r:{}};mem.set("simA2",g)};
    $("#em").onclick=()=>{if(!g)nuevo();va()};if(g)$("#nu").onclick=()=>{nuevo();va()}};
  const va=()=>{parar();const id=g.o.find(i=>!(i in g.r));if(!id)return fin();const x=bus(id);if(!x){g.r[id]=0;return va()}$("#pt").textContent=PARTES[x.hab];
    H.innerHTML=`<div class="uno examen"></div><div class="acc sig" hidden><button class="btn">Seguir</button></div>`;ejercicio($(".uno",H),x,ok=>{g.r[id]=ok?1:0;mem.set("simA2",g);const s=$(".sig",H);s.hidden=false;const b=$("button",s);b.focus({preventScroll:true});b.onclick=va});scrollTo(0,0)};
  const fin=()=>{$("#pt").textContent="";const pct={};for(const k in PARTES){const l=g.o.filter(i=>bus(i)?.hab===k);pct[k]=Math.round(100*l.filter(i=>g.r[i]).length/l.length)}const tot=Math.round(100*g.o.filter(i=>g.r[i]).length/g.o.length);
    const mal=g.o.filter(i=>!g.r[i]).map(bus).filter(Boolean);g.o.forEach(i=>{const x=bus(i);if(x)anotar(i,!!g.r[i],x.hab,x.pat)});const reg={t:Date.now(),pct,total:tot};S.simulacros=[reg,...S.simulacros];manda("/api/simulacro",reg);mem.set("simA2",null);g=null;
    const pasa=tot>=75&&Object.values(pct).every(v=>v>=66);
    H.innerHTML=`<h1>${pasa?"Esto ya es nivel A2":"Todavía no, pero ya sabemos qué falta"}</h1><p style="margin-top:12px">${pasa?"En las tres partes pasas el mínimo del examen, que es 66 %.":"El examen pide 66 % en cada parte. Yo te pido un poco más para que vayas tranquilo."}</p><table style="margin-top:16px">${Object.entries(PARTES).map(([k,n])=>`<tr><th>${n}</th><td>${pct[k]} %</td></tr>`).join("")}</table>
      ${mal.length?`<details ${mal.length<9?"open":""}><summary>Lo que fallaste</summary>${mal.map(x=>`<div class="punto"><div>${x.texto?`<div class="es">${ver(x.texto)}</div>`:""}<b>${x.ru?ru(x.ru):/…/.test(x.q)?ver(x.q.replace(/…( \.)?/,x.ops[0]+(x.q.includes("… .")?".":""))):h(x.q)+" "+ver(x.ops[0])}</b><div class="es">${ver(x.exp)}</div></div></div>`).join("")}</details>`:""}
      <h2 style="margin:28px 0 8px">Las dos partes que no puedo calificar sola</h2>${redactar(TAREA)}<p style="margin-top:22px">Para la parte oral, llama a alguien y mantén la conversación unos cinco minutos.</p><div class="acc"><button class="btn sec" data-ir="#llamar/ira">Llamar a Ira</button><button class="btn" data-ir="#mio">Ver qué sigue</button></div>`;enlaza(H,[TAREA]);senalAhora();scrollTo(0,0)};
  inicio()}
const TAREA={id:"sim-escrito",t:"Escribe a un amigo",pide:"Invítalo a pasar el fin de semana contigo: di quién eres, dónde vives, qué hay allí, qué van a hacer y cómo llegar. Entre 7 y 10 frases.",modelo:"Приве́т, Анто́н! Как дела́? Я живу́ в ма́леньком го́роде на мо́ре. Приезжа́й ко мне в суббо́ту! У́тром мы пойдём на пляж, а ве́чером бу́дем гото́вить ры́бу. По́езд идёт два часа́. Я бу́ду ждать тебя́ на вокза́ле.",mes:"¡Hola, Antón! ¿Cómo estás? Vivo en una ciudad pequeña junto al mar. ¡Ven a verme el sábado! Por la mañana iremos a la playa y por la noche cocinaremos pescado. El tren tarda dos horas. Te esperaré en la estación."};
async function senalAhora(){try{S.senal=(await api("/api/senal")).estado}catch(e){}}

/* ---------- enlaces en Camino ---------- */
const extras=()=>`<div class="ext"><h3>También</h3><button data-ir="#palabras/mazo"><b>Mazo de palabras</b><span>Nuestro propio Anki. Vuelven justo antes de que las olvides.</span></button><button data-ir="#gramatica"><b>Gramática</b><span>En porciones de uno o dos minutos. También en PDF.</span></button><button data-ir="#cortos"><b>Cortos</b><span>Nuestros videos: una idea cada uno, con Tetera y compañía.</span></button><button data-ir="#numeros"><b>Números</b><span>Del 0 al 1000 con tres trucos, sin memorizarlos uno a uno.</span></button><button data-ir="#pronunciar"><b>Pronunciación</b><span>Los sonidos que más cuestan desde el español.</span></button><details><summary>Practicar un tema suelto</summary>${Object.entries(TEMAS).map(([k,t])=>`<button data-ir="#tema/${k}"><b>${t}</b></button>`).join("")}</details></div>`;
return {palabras,panelV,vocabulario,acierto,eligeP,anotaP,enFeed,juego,pronuncia,gramatica,tema,simulacro,extras,senalAhora}})();
