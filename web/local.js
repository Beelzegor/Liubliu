"use strict";
/* Versión web: guarda el progreso en este dispositivo y, si quieres, lo sincroniza con un gist secreto de tu GitHub. */
const LOCAL=(()=>{
const K="ruso-progreso",A="liubliu-progreso.json",HAB=["escucha","lectura","gramatica"],PAT=["lugar","gustar","tiempo","concordancia","genitivo"],NP={lugar:"dónde, a dónde y de dónde",gustar:"lo que te gusta y necesitas",tiempo:"pasado, presente y futuro",concordancia:"género y de quién es algo",genitivo:"lo que falta y lo que se cuenta"},NH={escucha:"escucha",lectura:"lectura",gramatica:"gramática"};
const vacio=()=>({formato:1,evidencia:[],guardados:{},escenas:{},vistos:{},escritos:{},pushkin:[],videos:{},llamadas:[],repaso:{},simulacros:[],medidas:[],hist:{},ajuste:null});
const lee=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}};
let P={...vacio(),...lee(K,{})},lista=[],meta,audios={},ver=null;
const hoy=()=>{const d=new Date(Date.now()-4*36e5);return new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
const guarda=ms=>{localStorage.setItem(K,JSON.stringify(P));pronto(ms)};
const YO=lee("ruso-disp",null)||(()=>{const d=Math.random().toString(36).slice(2,8);try{localStorage.setItem("ruso-disp",JSON.stringify(d))}catch(e){}return d})();
/* Une dos progresos sin perder nada: lo más reciente gana, y lo hecho en cualquiera queda hecho. */
function unir(a,b){
  const r=vacio(),ev=new Map();for(const x of [...(a.evidencia||[]),...(b.evidencia||[])])ev.set(x.t+"|"+x.item,x);r.evidencia=[...ev.values()].sort((x,y)=>x.t-y.t);
  for(const c of ["guardados","escritos"])for(const o of [a[c]||{},b[c]||{}])for(const k in o)if(!r[c][k]||o[k].t>r[c][k].t)r[c][k]=o[k];
  for(const o of [a.escenas||{},b.escenas||{}])for(const k in o)r.escenas[k]=Math.min(r.escenas[k]??Infinity,o[k]);
  for(const o of [a.vistos||{},b.vistos||{}])for(const k in o){const v=r.vistos[k]||[0,0];r.vistos[k]=[Math.max(v[0],o[k][0]),Math.max(v[1],o[k][1])]}
  /* videos: los segundos se cuentan por dispositivo, así al unir no se pierden ni se duplican */
  for(const o of [a.videos||{},b.videos||{}])for(const k in o){const v=r.videos[k],n=o[k];if(!v){r.videos[k]={...n,seg:{...n.seg}};continue}const seg={...v.seg};for(const d in n.seg)seg[d]=Math.max(seg[d]||0,n.seg[d]);r.videos[k]={...(n.t>v.t?n:v),seg}}
  for(const o of [a.repaso||{},b.repaso||{}])for(const k in o)if(!r.repaso[k]||o[k].u>r.repaso[k].u)r.repaso[k]=o[k];
  const sm=new Map();for(const x of [...(a.simulacros||[]),...(b.simulacros||[])])sm.set(x.t,x);r.simulacros=[...sm.values()].sort((x,y)=>y.t-x.t);
  for(const o of [a.hist||{},b.hist||{}])for(const k in o)r.hist[k]=r.hist[k]?MEMORIA.une(r.hist[k],o[k]):o[k];
  r.ajuste=[a.ajuste,b.ajuste].filter(Boolean).sort((x,y)=>y.t-x.t)[0]||null;
  const md=new Map();for(const x of [...(a.medidas||[]),...(b.medidas||[])])md.set(x.t,x);r.medidas=[...md.values()].sort((x,y)=>y.t-x.t).slice(0,30);
  const ll=new Map();for(const x of [...(a.llamadas||[]),...(b.llamadas||[])])ll.set(x.t,x);r.llamadas=[...ll.values()].sort((x,y)=>y.t-x.t).slice(0,20);
  const pu=new Map();for(const x of [...(a.pushkin||[]),...(b.pushkin||[])])pu.set([x.day,x.puntaje,x.nivel].join("|"),x);r.pushkin=[...pu.values()].sort((x,y)=>x.t-y.t);return r}
const primeras=()=>{const v=new Set();return P.evidencia.filter(e=>!v.has(e.item)&&v.add(e.item))};
function senal(){
  const m=meta.senal_a2;
  /* si ya hizo el Pushkin después de un aviso y siguió en A1, se pide un poco más y con respuestas posteriores */
  const mal=P.simulacros.length?P.pushkin.filter(x=>x.day&&x.nivel==="A1"&&x.t>P.simulacros.at(-1).t):[],desde=mal.length?Math.max(...mal.map(x=>x.t)):0,min=Math.min(90,m.acierto+5*mal.length);
  const pr=primeras().reverse().filter(e=>e.t>desde),res=(c,v,n)=>{const f=pr.filter(e=>e[c]===v).slice(0,n);return {n:f.length,pct:f.length?Math.round(100*f.filter(e=>e.ok).length/f.length):null,dias:new Set(f.map(e=>e.day)).size}};
  const habilidades=Object.fromEntries(HAB.map(h=>[h,res("hab",h,40)])),patrones=Object.fromEntries(PAT.map(h=>[h,res("pat",h,12)])),falta=[];
  const un=m.unidades.filter(u=>!P.escenas[u+"/reto"]);if(un.length)falta.push(un.length===1?"La prueba con frases nuevas del piso "+ +un[0].slice(1):"Las pruebas con frases nuevas de los pisos "+un.map(u=>+u.slice(1)).join(", ").replace(/, (\d+)$/," y $1"));
  for(const k of HAB){const v=habilidades[k];if(v.n<m.min_por_habilidad)falta.push("Más respuestas tuyas de "+NH[k]);else if(v.pct<min)falta.push("Más aciertos a la primera en "+NH[k]);else if(v.dias<m.dias_distintos)falta.push("Que "+NH[k]+" te salga también otros días")}
  for(const k of PAT){const v=patrones[k];if(v.n<m.min_por_patron)falta.push("Más práctica de «"+NP[k]+"»");else if(v.pct<min)falta.push("Que «"+NP[k]+"» te salga a la primera más a menudo")}
  /* vocabulario: dos tercios de la lista, por repaso o por una medición */
  const sabe=lista.filter(i=>{const a=P.repaso[i];return a&&(a.s??[.4,1,3,7,16,35,80][a.e])>=2}).length;if(lista.length&&sabe<.66*lista.length&&!P.medidas.some(x=>x.lo>=.66&&x.t>desde&&x.tot>=lista.length))falta.push("Recordar dos tercios de las palabras de la lista A2");
  const u=P.simulacros.find(x=>x.t>desde),sim=u&&u.total>=min&&Object.values(u.pct).every(x=>x>=66),ya=P.pushkin.some(x=>x.day&&/A2|B/.test(x.nivel));
  if(!falta.length&&!sim)falta.push("El simulacro A2");
  return {estado:ya?"superado":falta.length>1||falta.length&&!/simulacro/.test(falta[0])?"todavia_no":sim?"listo":"simulacro",habilidades,patrones,falta:ya?[]:falta}}
function estado(){
  const ult={};P.evidencia.forEach(e=>ult[e.item]=e.ok);
  return {escenas:Object.keys(P.escenas),guardados:Object.entries(P.guardados).filter(([,g])=>g.on).sort((a,b)=>b[1].t-a[1].t).map(([k,g])=>{const i=k.indexOf("/");return {tipo:k.slice(0,i),id:k.slice(i+1),datos:g.datos}}),
    vistos:JSON.parse(JSON.stringify(P.vistos)),escritos:Object.fromEntries(Object.entries(P.escritos).map(([k,v])=>[k,v.texto])),practicados:Object.keys(ult),fallos:Object.keys(ult).filter(k=>!ult[k]),videos:Object.fromEntries(Object.entries(P.videos).map(([k,v])=>[k,{...v,seg:Object.values(v.seg).reduce((a,b)=>a+b,0)}])),llamadas:[...P.llamadas],repaso:{...P.repaso},simulacros:[...P.simulacros],medidas:[...P.medidas],hist:{...P.hist},ajuste:P.ajuste,voz:true,senal:senal().estado}}
const json=async u=>{const r=await fetch(u);if(!r.ok)throw new Error("No pude cargar "+u);return r.json()};
async function api(u,b){
  const t=Date.now();
  if(!b){
    if(u.startsWith("/contenido/"))return json("."+u);
    if(u==="/api/videos")return json("./contenido/videos.json");
    if(u==="/api/estado"){let pl;[meta,audios,ver,pl]=await Promise.all([json("./contenido/curso.json"),json("./audios.json"),json("./version.json"),json("./contenido/palabras.json")]);lista=pl.filter(p=>!p.x).map(p=>p.id);return estado()}
    if(u==="/api/senal")return senal();
    if(u==="/api/archivo")return {pushkin:[...P.pushkin].reverse()};
  }else{
    if(u==="/api/evidencia")P.evidencia.push({t:Math.max(t,(P.evidencia.at(-1)?.t||0)+1),day:hoy(),hab:HAB.includes(b.hab)?b.hab:null,pat:b.pat||null,item:b.item,ok:b.ok?1:0});
    else if(u==="/api/guardar")P.guardados[b.tipo+"/"+b.id]={on:!!b.on,t,datos:b.on?b.datos??null:null};
    else if(u==="/api/escena")P.escenas[b.id]??=t;
    else if(u==="/api/visto")P.vistos[b.id]=[(P.vistos[b.id]?.[0]||0)+1,t/1e3];
    else if(u==="/api/escrito")P.escritos[b.id]={texto:String(b.texto).slice(0,5000),t};
    else if(u==="/api/pushkin")P.pushkin.push({t,day:hoy(),puntaje:b.puntaje,nivel:b.nivel,nota:""});
    else if(u==="/api/repaso"){P.repaso[b.id]={e:b.e,t:b.t,u:b.u,n:b.n,s:b.s,d:b.d,f:b.f,c:b.c};const v=P.hist[b.id]||"";P.hist[b.id]=MEMORIA.anota(b.corrige?v.split(",").slice(0,-1).join(","):v,b.u,b.g)}
    else if(u==="/api/repasos")for(const [k,v] of b.l)P.repaso[k]=v;
    else if(u==="/api/ajuste")P.ajuste=b;
    else if(u==="/api/simulacro")P.simulacros=[b,...P.simulacros];
    else if(u==="/api/medida")P.medidas=[b,...P.medidas].slice(0,30);
    else if(u==="/api/llamada")P.llamadas=[b,...P.llamadas].slice(0,20);
    else if(u==="/api/video"){const v=P.videos[b.id]||{seg:{}};v.seg[YO]=Math.round(((v.seg[YO]||0)+b.seg)*10)/10;v.t=t;v.titulo=b.titulo;v.c=b.c;v.corto=b.corto;if(b.pos!==null){v.pos=Math.round(b.pos);v.dura=Math.round(b.dura);v.visto=b.visto}P.videos[b.id]=v;guarda(45000);return {ok:true}}
    else throw new Error("No existe");
    guarda();return {ok:true}}
  throw new Error("No existe")}
/* audio: se baja una vez y queda en el dispositivo */
const pistas=new Map();
async function audio(t,v){const f=audios[(v==="m"?"m":"f")+"|"+t.replace(/\s+/g," ").trim()];if(!f)return null;if(!pistas.has(f)){const r=await fetch("./audio/"+f);if(!r.ok)return null;pistas.set(f,URL.createObjectURL(await r.blob()))}return pistas.get(f)}

/* sincronización */
let reloj,ocupado=false,alCambiar=()=>{},ultimo=lee("ruso-sync","");
const ficha=()=>{try{return localStorage.getItem("ruso-ficha")||""}catch(e){return ""}};
let toca=0;const pronto=(ms=6000)=>{if(!ficha())return;const c=Date.now()+ms;if(toca>Date.now()&&toca<=c&&ms>6000)return;toca=c;clearTimeout(reloj);reloj=setTimeout(()=>sincronizar().catch(()=>{}),ms)};
async function gh(p,m="GET",b){const r=await fetch("https://api.github.com"+p,{method:m,cache:"no-store",headers:{Authorization:"Bearer "+ficha(),Accept:"application/vnd.github+json"},body:b&&JSON.stringify(b)});
  if(r.status===401)throw new Error("GitHub no reconoce la clave. Crea otra y pégala de nuevo.");if(r.status===403||r.status===404)throw Object.assign(new Error("La clave no tiene permiso para gists."),{c:r.status});if(!r.ok)throw new Error("GitHub no respondió. Inténtalo más tarde.");return r.json()}
async function sincronizar(){
  if(ocupado||!ficha()||navigator.onLine===false)return;ocupado=true;
  try{
    let id=lee("ruso-gist",null);
    if(!id){for(let p=1;p<6&&!id;p++){const l=await gh("/gists?per_page=100&page="+p);id=l.find(g=>g.files[A])?.id;if(l.length<100)break}}
    let g=null;if(id)try{g=await gh("/gists/"+id)}catch(e){if(e.c!==404)throw e;id=null;localStorage.removeItem("ruso-gist")}
    const antes=JSON.stringify(P);let remoto=null;
    if(g?.files[A]){let c=g.files[A].content;if(g.files[A].truncated)c=await(await fetch(g.files[A].raw_url)).text();remoto=JSON.parse(c)}
    if(remoto)P=unir(P,remoto);const txt=JSON.stringify(P);localStorage.setItem(K,txt);
    if(!g)id=(await gh("/gists","POST",{description:"Progreso de Liubliu",public:false,files:{[A]:{content:txt}}})).id;
    else if(!remoto||JSON.stringify(unir(remoto,{}))!==txt)await gh("/gists/"+id,"PATCH",{files:{[A]:{content:txt}}});
    localStorage.setItem("ruso-gist",JSON.stringify(id));ultimo=new Date().toLocaleString("es",{dateStyle:"medium",timeStyle:"short"});localStorage.setItem("ruso-sync",JSON.stringify(ultimo));
    if(antes!==txt)alCambiar()
  }finally{ocupado=false}}
function panel(){const c=!!ficha();return `<section class="bloq"><h2>Mismo progreso en el teléfono y la PC</h2>${c?`<p>Conectado. ${ultimo?"Última vez: "+ultimo+".":""}</p><div class="acc" style="margin-top:12px"><button class="btn" id="sy">Sincronizar ahora</button><button class="btn sec" id="sd">Desconectar este dispositivo</button></div>`
  :`<p>Tu progreso se guarda en este dispositivo. Para compartirlo entre los dos, conéctalo una vez en cada uno:</p><ol><li><a href="https://github.com/settings/tokens/new?scopes=gist&description=Liubliu" target="_blank" rel="noopener">Crea una clave en GitHub</a>. Ya viene marcado el único permiso necesario, «gist». En «Expiration» elige cuánto durará.</li><li>Copia la clave y pégala aquí. Usa la misma en el otro dispositivo.</li></ol><div class="fila"><input class="cor" id="sk" type="password" autocomplete="off" placeholder="Clave de GitHub" aria-label="Clave de GitHub"><button class="btn" id="sc">Conectar</button></div>`}
  <details><summary>Copia en un archivo</summary><div class="fila"><button class="btn sec" id="ex">Descargar mi progreso</button><label class="btn sec" style="cursor:pointer">Traer desde un archivo<input type="file" id="im" accept=".json,application/json" style="position:absolute;opacity:0;width:1px"></label></div></details></section>`}
function enlazar(redibuja){
  const on=(id,f)=>{const e=document.getElementById(id);if(e)e.onclick=f};
  const corre=async()=>{try{await sincronizar();aviso("Sincronizado.");redibuja()}catch(e){aviso(e.message);return false}return true};
  on("sy",corre);on("sd",()=>{["ruso-ficha","ruso-gist","ruso-sync"].forEach(k=>localStorage.removeItem(k));ultimo="";redibuja();aviso("Desconectado. Tu progreso sigue en este dispositivo.")});
  on("sc",async()=>{const v=document.getElementById("sk").value.trim();if(!v)return aviso("Pega la clave primero.");localStorage.setItem("ruso-ficha",v);if(!await corre())localStorage.removeItem("ruso-ficha")});
  on("ex",()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(P)],{type:"application/json"}));a.download="progreso-liubliu.json";a.click()});
  const im=document.getElementById("im");if(im)im.onchange=async()=>{try{const x=JSON.parse(await im.files[0].text());if(x.formato!==1||!Array.isArray(x.evidencia))throw 0;P=unir(P,x);guarda();alCambiar();redibuja();aviso("Listo, traje tu progreso.")}catch(e){aviso("Ese archivo no es una copia de tu progreso.")}}}
/* versión nueva: avisa, no recarga por su cuenta */
async function mirarVersion(){try{const v=await(await fetch("./version.json?"+Date.now(),{cache:"no-store"})).json();if(ver&&v.v!==ver.v&&!document.getElementById("nueva")){const d=document.createElement("div");d.id="nueva";d.setAttribute("role","status");d.innerHTML=`Hay una versión nueva <button>Actualizar</button>`;d.lastChild.onclick=async()=>{const r=await navigator.serviceWorker?.getRegistration();await r?.update().catch(()=>{});location.reload()};document.body.append(d)}}catch(e){}}
function iniciar(f){localStorage.removeItem("ruso-anki");alCambiar=f;navigator.storage?.persist?.().catch(()=>{});sincronizar().catch(()=>{});setInterval(mirarVersion,3e5);mirarVersion();
  document.addEventListener("visibilitychange",()=>{if(document.hidden){if(ficha()){clearTimeout(reloj);sincronizar().catch(()=>{})}}else{mirarVersion();sincronizar().catch(()=>{})}});
  addEventListener("online",()=>sincronizar().catch(()=>{}));
  if("serviceWorker" in navigator)navigator.serviceWorker.register("./sw.js").catch(()=>{})}
const hay=(t,v)=>!!audios[(v==="m"?"m":"f")+"|"+t.replace(/\s+/g," ").trim()];
return {api,audio,hay,estado,panel,enlazar,iniciar,unir}})();
window.LOCAL=LOCAL;
