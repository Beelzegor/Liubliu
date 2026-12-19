"use strict";
const $=(s,r=document)=>r.querySelector(s), M=$("#main");
const D={}; let S=null, limpiar=[];
const h=t=>String(t??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const mem={get(k,d){try{const v=localStorage.getItem(k);return v===null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const azar=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const sinAc=t=>t.replace(/\u0301/g,"");
const norma=t=>sinAc(t).toLowerCase().replace(/ё/g,"е").replace(/[^а-я0-9 ]/g," ").replace(/\s+/g," ").trim();
const ICO={son:'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 9v6h4l6 5V4L7 9zM16 7.5v9a5 5 0 0 0 0-9z"/></svg>',play:'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l14-8z"/></svg>'};
async function api(u,b){if(window.LOCAL)return LOCAL.api(u,b);const r=await fetch(u,b?{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(b)}:{cache:"no-store"});const j=await r.json();if(!r.ok)throw new Error(j.error||"Algo falló");return j}
const manda=(u,b)=>api(u,b).catch(()=>aviso(window.LOCAL?"No se pudo guardar en este dispositivo. Puede que falte espacio.":"No se pudo guardar. Revisa que la ventana negra del programa siga abierta."));
let avT;function aviso(t){const a=$("#aviso");a.textContent=t;a.hidden=false;clearTimeout(avT);avT=setTimeout(()=>a.hidden=true,4200)}

/* ---- texto ruso: cada palabra se puede tocar ---- */
const acentos=()=>mem.get("acentos",true);
const ver=t=>h(acentos()?t:sinAc(t));
function ru(t){return `<span class="ru" lang="ru">`+t.split(/([а-яёА-ЯЁ\u0301]+(?:-[а-яё\u0301]+)*)/).map((x,i)=>i%2?`<span class="w" data-w="${h(x)}">${ver(x)}</span>`:h(x)).join("")+`</span>`}
/* ---- voz ---- */
const au=new Audio();let vozN=0;
function vozRusa(){return (window.speechSynthesis?speechSynthesis.getVoices():[]).filter(v=>/^ru/i.test(v.lang))}
function parar(){vozN++;au.pause();if(window.speechSynthesis)speechSynthesis.cancel();document.querySelectorAll(".suena").forEach(x=>x.classList.remove("suena"))}
async function decir(t,v="f",lento=false,btn=null){
  parar();const n=vozN;if(btn)btn.classList.add("suena");
  try{
    if(S.voz){try{
      const pista=window.LOCAL?await LOCAL.audio(sinAc(t),v):"/audio?v="+v+"&t="+encodeURIComponent(sinAc(t));if(n!==vozN)return;if(!pista)throw 0;au.src=pista;au.playbackRate=lento?.68:mem.get("vel",1);au.preservesPitch=true;
      await au.play();await new Promise(r=>{au.onended=r;au.onpause=r;au.onerror=r});return}catch(e){if(n!==vozN)return}}
    if(n!==vozN)return;
    const vs=vozRusa();if(!vs.length){aviso(window.LOCAL?"No pude cargar este audio. Prueba otra vez con internet.":"No encontré una voz rusa. Cierra el programa y vuelve a abrirlo con internet, o usa Microsoft Edge.");return}
    const u=new SpeechSynthesisUtterance(sinAc(t));u.lang="ru-RU";u.voice=vs.find(x=>(v==="m"?/dmitr|pavel|male\b/i:/svetlana|irina|google/i).test(x.name))||vs[0];u.rate=lento?.6:.9*mem.get("vel",1);
    await new Promise(r=>{u.onend=r;u.onerror=r;speechSynthesis.speak(u)});
  }finally{if(btn)btn.classList.remove("suena")}
}
const son=(t,v="f",ch=1)=>`<button class="son ${ch?"ch":""}" data-di="${h(t)}" data-v="${v}" aria-label="Escuchar">${ICO.son}</button>`;
const lento=(t,v="f",ch=0)=>`<button class="son lento ${ch?"ch":""}" data-di="${h(t)}" data-v="${v}" data-l="1" aria-label="Escuchar despacio">×0,7</button>`;
if(window.speechSynthesis)speechSynthesis.getVoices();

/* ---- guardados ---- */
const tiene=(t,i)=>S.guardados.some(g=>g.tipo===t&&g.id===i);
function poner(tipo,id,on,datos){S.guardados=S.guardados.filter(g=>!(g.tipo===tipo&&g.id===id));if(on)S.guardados.unshift({tipo,id,datos});manda("/api/guardar",{tipo,id,on,datos})}
function anotar(item,ok,hab,pat){if(!S.practicados.includes(item))S.practicados.push(item);S.fallos=S.fallos.filter(x=>x!==item);if(!ok)S.fallos.push(item);manda("/api/evidencia",{item,ok,hab,pat})}

document.addEventListener("click",e=>{
  const g=$("#globo");
  const b=e.target.closest("[data-di]");if(b){e.stopPropagation();decir(b.dataset.di,b.dataset.v,!!b.dataset.l,b);return}
  const w=e.target.closest(".w");
  if(w&&!w.closest("button")&&!w.closest(".tapa")){const k=sinAc(w.dataset.w).toLowerCase(),es=D.glosario[k];
    g.innerHTML=`<div class="fila" style="flex-wrap:nowrap">${son(w.dataset.w)}<b lang="ru">${ver(w.dataset.w)}</b></div><p style="margin:8px 0">${es?h(es):"Buscando…"}</p>`+(es?`<button class="btn sec" id="gp">${tiene("palabra",k)?"Quitar de mis palabras":"Guardar palabra"}</button>`:"");
    g.hidden=false;const r=w.getBoundingClientRect();g.style.left=Math.max(8,Math.min(r.left,innerWidth-300))+"px";g.style.top=(r.bottom+scrollY+8)+"px";
    const gp=$("#gp");if(gp)gp.onclick=ev=>{ev.stopPropagation();const on=!tiene("palabra",k);poner("palabra",k,on,{ru:w.dataset.w,es});gp.textContent=on?"Quitar de mis palabras":"Guardar palabra"};
    if(!es){const pe=$("p",g);VOZIA.significado(k,sinAc(w.closest(".ru")?.textContent||"")).then(x=>{if(g.hidden||!pe.isConnected)return;if(!x){pe.textContent="Aún no tengo esta palabra en el glosario.";return}D.glosario[k]=x;pe.textContent=x;const b=document.createElement("button");b.className="btn sec";b.textContent=tiene("palabra",k)?"Quitar de mis palabras":"Guardar palabra";b.onclick=ev=>{ev.stopPropagation();const on=!tiene("palabra",k);poner("palabra",k,on,{ru:w.dataset.w,es:x});b.textContent=on?"Quitar de mis palabras":"Guardar palabra"};g.append(b)})}
    return}
  if(!e.target.closest("#globo"))g.hidden=true;
});
addEventListener("keydown",e=>{if(e.key==="Escape")$("#globo").hidden=true});

/* ---- teclado ruso ---- */
let campo=null;
function teclado(){const t=$("#teclado");const on=mem.get("teclado",false)&&campo&&campo.isConnected;t.hidden=!on;if(on&&!t.innerHTML){t.innerHTML=["ёйцукенгшщзхъ","фывапролджэ","ячсмитьбю"].map(f=>`<div>${[...f].map(c=>`<button data-c="${c}">${c}</button>`).join("")}</div>`).join("")+`<div><button class="lar" data-c="B">Borrar</button><button class="lar" data-c=" ">espacio</button><button class="lar" data-c="X">Ocultar</button></div>`;
  t.onmousedown=e=>{e.preventDefault();const b=e.target.closest("button");if(!b||!campo)return;const c=b.dataset.c;if(c==="X"){mem.set("teclado",false);teclado();return}
    const a=campo.selectionStart,z=campo.selectionEnd;if(c==="B")campo.setRangeText("",a===z?Math.max(0,a-1):a,z,"end");else campo.setRangeText(c,a,z,"end");campo.dispatchEvent(new Event("input"));campo.focus()}}}
function usaCampo(el){campo=el;teclado()}
const btnTecl=`<button class="btn sec" data-tecl>Teclado ruso</button>`;
document.addEventListener("click",e=>{if(e.target.closest("[data-tecl]")){mem.set("teclado",!mem.get("teclado",false));teclado();if(campo)campo.focus()}});

/* ================= DESCUBRIR ================= */
let recientes=[],turno=0,cartas=0;
function mazo(){
  const fuera=i=>recientes.includes(i);
  const peso=i=>S.vistos[i]?S.vistos[i][1]/1e5+Math.random()*2:Math.random();
  const tj=D.tarjetas.filter(x=>!fuera(x.id)).sort((a,b)=>{const va=!!S.vistos[a.id],vb=!!S.vistos[b.id];return va-vb||peso(a.id)-peso(b.id)});
  const vd=D.videos.videos.filter(v=>v.corto&&!fuera("v"+v.id)&&!tiene("ocultar",v.id)).sort((a,b)=>{const va=!!S.vistos["v"+a.id],vb=!!S.vistos["v"+b.id];return va-vb||peso("v"+a.id)-peso("v"+b.id)});
  return {tj,vd};
}
const flojos=()=>new Set(D.unidades.flatMap(u=>u.escenas).flatMap(e=>e.items||[]).filter(x=>S.fallos.includes(x.id)).map(x=>x.pat));
function siguiente(){
  turno++;const {tj,vd}=mazo();let x=null;
  /* de cada cinco pantallas, dos son videos; de cada cinco tarjetas, una es vocabulario y otra un juego */
  if((turno%5===2||turno%5===0)&&navigator.onLine!==false&&vd.length){
    const ult=recientes.filter(i=>i[0]==="v").slice(-2).map(i=>D.videos.videos.find(v=>"v"+v.id===i)?.c);
    x=vd.find(v=>!ult.includes(v.c))||vd[0];recientes.push("v"+x.id);if(recientes.length>60)recientes.shift();return {video:x}}
  cartas++;if(cartas%5===3&&D.palabras.length)return {voc:1};if(cartas%5===0&&D.palabras.length>20)return {juego:1};
  const vuelve=cartas%7===0&&D.tarjetas.find(c=>!recientes.includes(c.id)&&(S.fallos.includes(c.id)||tiene("tarjeta",c.id)||(c.pat&&flojos().has(c.pat)))&&(S.vistos[c.id]||c.pat));
  const ultT=D.tarjetas.find(c=>c.id===recientes.filter(i=>i[0]!=="v"||i.includes("-")).at(-1))?.tipo;
  x=vuelve||tj.find(c=>c.tipo!==ultT&&!!S.vistos[c.id]===!!S.vistos[tj[0].id])||tj[0];
  if(!x)return null;recientes.push(x.id);if(recientes.length>60)recientes.shift();return {tarjeta:x,otra:!!S.vistos[x.id]};
}
const pie=(c)=>`<div class="pie"><button data-guarda="${c.id}">${tiene("tarjeta",c.id)?"Guardada":"Guardar"}</button></div>`;
const aud=(t,v)=>`<div class="aud">${son(t,v,0)}${lento(t,v)}</div>`;
const lineas=(ls,tapado)=>ls.map(l=>`<div class="lin ${l.v}">${son(l.ru,l.v)}<div>${ru(l.ru)}<div class="es ${tapado?"tapa":""}" ${tapado?'title="Toca para ver"':""}>${h(l.es)}</div></div></div>`).join("");
function tarjeta(c,otra){
  const a=document.createElement("article");let x="";const e=ESC(c.escena);let tipo=c.tipo;
  if(c.tipo==="frase"&&otra&&c.ru.replace(/[^ ]/g,"").length>=2)tipo="ordenar";
  a.className=`t t-${tipo}${e?" con":""}`;
  if(tipo==="ordenar"){a.innerHTML=e+`<div class="cu"><p style="margin-bottom:12px">Ármala de oído</p><div class="aud">${son(c.ru,c.v,0)}${lento(c.ru,c.v)}</div><div class="ej"></div></div>`+pie(c);
    ordenar($(".ej",a),{ru:c.ru,es:c.es,alt:[]},ok=>anotar(c.id,ok,null,c.pat));return a}
  if(tipo==="frase")x=aud(c.ru,c.v)+`<div class="big">${ru(c.ru)}</div><p class="es">${h(c.es)}</p><p class="nota">${h(c.nota)}</p>`;
  if(tipo==="palabra")x=`<div class="big">${ru(c.ru)}</div><p class="es">${h(c.es)}</p><div class="lin" style="margin-top:14px">${son(c.frase,c.v)}<div>${ru(c.frase)}<div class="es">${h(c.fes)}</div></div></div><p class="nota">${h(c.nota)}</p>`;
  if(tipo==="jerga")x=`<div class="big">${ru(c.ru)}</div><p><b>${h(c.es)}</b></p><p class="nota es">${h(c.nota)}</p><div class="aud" style="margin:16px 0 0">${son(c.ru,c.v,0)}</div>`;
  if(tipo==="trampa")x=`<p>«${h(c.es)}» no se dice así:</p><p class="malo" lang="ru">${h(c.mal)}</p><div class="big" style="margin-top:12px">${ru(c.ru)}</div><div class="aud" style="margin:0">${son(c.ru,c.v)}</div><p class="nota">${h(c.exp)}</p>`;
  if(tipo==="dialogo")x=`<h3 style="margin-bottom:8px">${h(c.t)}</h3>${lineas(c.lineas)}<p class="nota">${h(c.nota)}</p><div class="aud" style="margin:14px 0 0"><button class="btn sec" data-todo>Escuchar completo</button></div>`;
  if(tipo==="cultura")x=`<h3>${h(c.t)}</h3><p style="margin:10px 0 16px">${h(c.es)}</p><div class="lin">${son(c.ru,c.v)}<div>${ru(c.ru)}<div class="es">${h(c.res)}</div></div></div>`;
  if(tipo==="micro")x=`<h3 lang="ru">${ver(c.t)}</h3>${lineas(c.lineas,1)}<div class="aud" style="margin:14px 0 0"><button class="btn" data-todo>Escuchar la historia</button></div>`;
  if(tipo==="oido")x=`<p style="margin-bottom:12px">¿Qué oyes?</p>${aud(c.ru,c.v)}<div class="ej"></div>`;
  a.innerHTML=e+`<div class="cu">${x}</div>`+pie(c);
  if(tipo==="oido")opciones($(".ej",a),c.ops,c.exp,ok=>{anotar(c.id,ok,"escucha",c.pat)},c.ru);
  const t=$("[data-todo]",a);if(t)t.onclick=()=>todo(c.lineas);
  return a}
async function todo(ls,al){for(const l of ls){if(al)al(l);const antes=vozN+1;await decir(l.ru,l.v);if(vozN!==antes)return false;await new Promise(r=>setTimeout(r,260));if(vozN!==antes)return false}return true}
const dur=s=>s?(s<60?s+" s":s<3600?Math.round(s/60)+" min":Math.floor(s/3600)+" h "+Math.round(s%3600/60)+" min"):"";
const canal=v=>D.videos.canales.find(x=>x.k===v.c)?.nombre||"";
/* ---- reproductor de YouTube: lo maneja la página y cuenta el tiempo visto de verdad ---- */
function reproductor(caja,v,o={}){
  const f=document.createElement("iframe");let est=-1,pos=null,vivo=true,oido=false,pend=0,cambia=0;
  f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;f.referrerPolicy="strict-origin-when-cross-origin";f.title=v.t;
  f.src=`https://www.youtube.com/embed/${v.id}?autoplay=${o.auto?1:0}${o.mudo?"&mute=1":""}&rel=0&playsinline=1&cc_load_policy=1&cc_lang_pref=ru&enablejsapi=1${o.desde?"&start="+Math.floor(o.desde):""}&origin=${encodeURIComponent(location.origin)}`;
  const di=m=>f.contentWindow&&f.contentWindow.postMessage(JSON.stringify(m),"https://www.youtube.com");
  const cmd=(func,args=[])=>di({event:"command",func,args});
  const apunta=()=>{if(pend>=1){const n=pend;pend=0;anotaVideo(v,n,o.largo?pos:null,o.largo?R.dura:null)}};
  const R={cmd,cuenta:!o.bucle,get estado(){return est},set estado(x){est=x},get oido(){return oido},dura:v.s||0,
    carga(n){apunta();pend=0;v=n;f.title=n.t;pos=null;est=-1;R.dura=n.s||0;cambia=Date.now();cmd("loadVideoById",[n.id])},quitar(){if(!vivo)return;vivo=false;apunta();clearInterval(sal);clearInterval(gua);removeEventListener("message",oye);f.remove()}};
  const oye=e=>{if(e.source!==f.contentWindow)return;let d;try{d=JSON.parse(e.data)}catch(x){return}if(!oido){oido=true;o.listo&&o.listo()}if(d.event==="onReady")o.listo&&o.listo();
    if(d.event==="onError")o.error&&o.error(d.info);const i=d.info;if(!i||typeof i!=="object")return;
    /* al cambiar de video pueden llegar avisos atrasados del anterior */
    if(cambia){const q=i.videoData&&i.videoData.video_id;if(q?q===v.id:([-1,3,5].includes(i.playerState)||Date.now()-cambia>2500))cambia=0;else return}
    if(i.duration)R.dura=i.duration;
    if(typeof i.currentTime==="number"){const dt=pos===null?0:i.currentTime-pos;if(R.cuenta&&est===1&&dt>0&&dt<3)pend+=dt;pos=i.currentTime;if(o.bucle&&R.cuenta&&est===1&&R.dura>3&&pos>R.dura-.45){pos=0;cmd("seekTo",[0,true])}}
    if(typeof i.playerState==="number"&&i.playerState!==est){est=i.playerState;if(est!==1)apunta();o.cambio&&o.cambio(est)}};
  addEventListener("message",oye);const sal=setInterval(()=>{if(!oido)di({event:"listening",id:1});},400),gua=setInterval(apunta,8000);
  caja.append(f);return R}
function anotaVideo(v,seg,pos,dura){
  const a=S.videos[v.id]||{seg:0};a.seg+=seg;a.t=Date.now();a.titulo=v.t;a.c=v.c;a.corto=v.corto;
  if(pos!==null){a.pos=pos;a.dura=dura;if(dura&&pos/dura>.9)a.visto=true}S.videos[v.id]=a;
  if(window.LOCAL)manda("/api/video",{id:v.id,seg,pos,dura,visto:!!a.visto,titulo:v.t,c:v.c,corto:!!v.corto})}

/* ---- Descubrir: una cosa por pantalla ---- */
const solo=()=>mem.get("solo",true);
function pantallaVideo(v){
  const a=document.createElement("article");a.className="s s-v";a.v=v;
  a.innerHTML=`<div class="vert"><img alt="" src="https://i.ytimg.com/vi/${v.id}/oardefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/${v.id}/hqdefault.jpg'"><button class="gesto" aria-label="Reproducir o pausar: ${h(v.t)}"><span class="play">${ICO.play}</span></button><button class="sonido" hidden>Toca para oírlo</button></div><div class="bajo"><div><b>${h(v.t)}</b><span>${h(canal(v))}</span></div><button data-gv>${tiene("video",v.id)?"Guardado":"Guardar"}</button><button data-no>No me interesa</button></div>`;
  /* El reproductor es prestado (ver piscina). Antes de que llegues, el video corre un instante en silencio y se queda parado al principio, ya descargado.
     Al entrar arranca en silencio, que siempre está permitido, y enseguida se activa el sonido. Si el teléfono lo frena, vuelve a silencio y espera un toque. */
  let r=null,t1,t2,t3,quiere=false,ceba=false,n=0;const g=$(".gesto",a),pl=$(".play",a),so=$(".sonido",a);a.lista=false;
  const corre=()=>r&&(r.estado===1||r.estado===3);
  const voz=x=>{if(!r)return;r.mudo=!x;r.cmd(x?"unMute":"mute");if(x)r.cmd("setVolume",[100])};
  const suena=toque=>{if(!r||!r.mudo)return;clearTimeout(t2);voz(true);so.hidden=true;t2=setTimeout(()=>{if(!r||!quiere)return;if(corre()){r.vetado=false;return}
    r.vetado=true;voz(false);r.cmd("playVideo");if(toque)libre();else so.hidden=false},900)};
  const libre=()=>{a.classList.add("libre");if(r)r.caja.classList.add("ya")};
  const lista=()=>{if(a.lista)return;a.lista=true;a.alListo&&a.alListo()};
  const pinta=e=>{
    if(ceba&&e===1){ceba=false;r.cmd("pauseVideo");r.cmd("seekTo",[0,true]);r.estado=2;return lista()}
    if(e===1&&!quiere&&!a.classList.contains("libre")){r.cmd("pauseVideo");r.cmd("seekTo",[0,true]);r.estado=2;return lista()}
    if(e===0&&quiere){r.cmd("seekTo",[0,true]);r.cmd("playVideo");return}
    pl.hidden=quiere||e===1||e===3;a.classList.toggle("va",e===1);if(e!==1||!quiere)return;
    r.caja.classList.add("ya");lista();if(!r.mudo)return;if(activo()&&!r.vetado)suena(false);else so.hidden=false};
  const insiste=()=>{clearTimeout(t1);if(!quiere||!r||r.estado===1)return;if(r.oido&&++n>24){quiere=false;libre();pl.hidden=true;return}if(r.oido&&r.estado!==3)r.cmd("playVideo");t1=setTimeout(insiste,500)};
  const crea=()=>{if(r||navigator.onLine===false)return;a.lista=false;r=piscina.presta(a,v)};
  a.cambio=pinta;a.listo=()=>{if(quiere)insiste()};
  a.fallo=()=>{quiere=ceba=false;clearTimeout(t1);pl.hidden=true;lista();$(".bajo span",a).innerHTML=`Este video no se puede ver aquí. <a href="https://www.youtube.com/shorts/${v.id}" target="_blank" rel="noopener">Abrir en YouTube</a>`};
  a.prepara=()=>{if(r)return;ceba=true;crea();if(!r)ceba=false};
  const toca=()=>{ceba=false;quiere=true;n=0;pl.hidden=true;crea();if(!r){quiere=false;pl.hidden=false;return}r.cuenta=true;clearTimeout(t3);t3=setTimeout(()=>{if(quiere&&r)r.caja.classList.add("ya")},7000);if(r.estado===1)pinta(1);else insiste()};
  a.entra=()=>{if(solo())toca();else a.prepara()};
  a.inicio=()=>{if(r)r.cmd("seekTo",[0,true])};
  a.sale=()=>{quiere=false;clearTimeout(t1);clearTimeout(t2);clearTimeout(t3);if(r&&!ceba){r.cmd("pauseVideo");r.cuenta=false}};
  a.suelta=()=>{ceba=false;a.sale();r=null;a.lista=false;pl.hidden=false;so.hidden=true;a.classList.remove("va","libre")};
  g.onclick=()=>{if(r&&r.estado===1){if(r.mudo)suena(true);else{quiere=false;r.cmd("pauseVideo")}}else toca()};
  so.onclick=()=>suena(true);
  $("[data-gv]",a).onclick=e=>{const on=!tiene("video",v.id);poner("video",v.id,on,{t:v.t,c:v.c});e.target.textContent=on?"Guardado":"Guardar"};
  $("[data-no]",a).onclick=()=>{poner("ocultar",v.id,true,null);aviso("Listo, ese video no vuelve a salir.");mueve(1)};
  return a}
const activo=()=>navigator.userActivation?navigator.userActivation.hasBeenActive:tocado;let tocado=false;addEventListener("click",()=>tocado=true,{once:true,capture:true});
function pantallaTarjeta(c,otra){
  const a=document.createElement("article");a.className="s s-t";a.append(tarjeta(c,otra));
  const suena=["frase","palabra","jerga","trampa","oido"].includes(c.tipo);
  a.entra=()=>{if(suena&&solo()&&activo())decir(c.tipo==="palabra"?c.ru:c.ru,c.v)};a.sale=()=>parar();a.suelta=()=>{};return a}
/* Tres reproductores para todo Descubrir: el que miras y los dos que vienen. Abrir uno cuesta segundos; cambiarle el video, casi nada. */
let piscina=null;
function crearPiscina(W){
  const js=[],pos=a=>[...W.children].indexOf(a);
  const coloca=()=>js.forEach(j=>{if(!j.a)return;const b=$(".vert",j.a);j.caja.style.top=j.a.offsetTop+"px";j.caja.style.height=b.offsetHeight+"px"});
  return{coloca,
    presta(a,v){
      let j=js.length<3?null:js.filter(x=>!x.a||x.a!==W.act).sort((x,y)=>{const p=pos(W.act),d=z=>!z.a?1e9:pos(z.a)<p?1e6+p-pos(z.a):pos(z.a)-p;return d(y)-d(x)})[0];
      if(j){if(j.a)j.a.suelta();j.a=a;j.caja.classList.remove("ya");coloca();j.r.cuenta=false;j.r.mudo=true;j.r.cmd("mute");j.r.carga(v);return j.r}
      j={a,caja:document.createElement("div")};j.caja.className="rep";W.append(j.caja);js.push(j);coloca();
      j.r=reproductor(j.caja,v,{bucle:true,auto:true,mudo:true,listo:()=>j.a&&j.a.listo(),cambio:e=>j.a&&j.a.cambio(e),error:()=>j.a&&j.a.fallo()});
      j.r.caja=j.caja;j.r.mudo=true;j.r.vetado=false;return j.r},
    cierra(){js.forEach(j=>{j.r.quitar();j.caja.remove()});js.length=0}}}
let mueve=()=>{};
function descubrir(){
  document.body.classList.add("inm");
  M.innerHTML=`<h1 class="oculto">Descubrir</h1><div id="muro" tabindex="0" aria-label="Desliza para ver lo siguiente"></div><div class="flechas"><button aria-label="Anterior" data-m="-1"><svg viewBox="0 0 24 24"><path d="M5 15l7-7 7 7" fill="none" stroke="currentColor" stroke-width="3"/></svg></button><button aria-label="Siguiente" data-m="1"><svg viewBox="0 0 24 24"><path d="M5 9l7 7 7-7" fill="none" stroke="currentColor" stroke-width="3"/></svg></button></div>`;
  const W=$("#muro");let act=null,tm,tp;const hojas=()=>[...W.children].filter(x=>x.classList.contains("s"));
  piscina=crearPiscina(W);const ro=new ResizeObserver(()=>piscina&&piscina.coloca());ro.observe(W);
  if(avisoA2()){const a=document.createElement("article");a.className="s s-t";a.innerHTML=avisoA2();a.entra=a.sale=a.suelta=()=>{};a.dataset.id="";W.append(a)}
  const pon=()=>{const n=siguiente();if(!n)return;const a=n.voc?ESTUDIO.enFeed()||ESTUDIO.juego():n.juego?ESTUDIO.juego():n.video?pantallaVideo(n.video):pantallaTarjeta(n.tarjeta,n.otra);if(!a)return pon();a.dataset.id=n.voc||n.juego?"":n.video?"v"+n.video.id:n.tarjeta.id;W.append(a);ob.observe(a);ro.observe(a)};
  const entra=a=>{if(a===act)return;if(act)act.sale();parar();act=W.act=a;const id=a.dataset.id;if(id&&!a.dataset.v){a.dataset.v=1;S.vistos[id]=[(S.vistos[id]?.[0]||0)+1,Date.now()/1e3];manda("/api/visto",{id})}
    const l=hojas(),i=l.indexOf(a);for(let k=l.length-i-1;k<4;k++)pon();
    a.entra();clearTimeout(tp);if(a.v&&!a.lista){a.alListo=()=>{if(act===a)adelanta()};tp=setTimeout(()=>{if(act===a)adelanta()},2500)}else tp=setTimeout(()=>{if(act===a)adelanta()},150)};
  /* Descarga los siguientes de uno en uno, cuando el actual ya corre, para no quitarle conexión. */
  const adelanta=()=>{clearTimeout(tp);const l=hojas(),i=l.indexOf(act),ahorro=navigator.connection&&navigator.connection.saveData;
    const p=l.slice(i+1,i+5).filter(x=>x.v).slice(0,ahorro?1:2),f=p.find(x=>!x.lista);if(!f)return;f.alListo=()=>adelanta();f.prepara()};
  const ob=new IntersectionObserver(es=>{const e=es.filter(x=>x.isIntersecting).sort((a,b)=>b.intersectionRatio-a.intersectionRatio)[0];if(e){clearTimeout(tm);tm=setTimeout(()=>entra(e.target),50)}},{root:W,threshold:[.55,.8]});
  if(W.firstChild)ob.observe(W.firstChild);for(let i=0;i<4;i++)pon();
  /* Un toque al abrir la app basta para que el resto suene solo: el navegador no cuenta deslizar como toque. */
  if(solo()&&!activo()&&!avisoA2()){const e=document.createElement("button");e.className="emp";e.innerHTML=`<span class="vtn" style="--luz:.5" aria-hidden="true"><i></i></span><b lang="ru">Люблю</b><span>Toca para empezar con sonido</span>`;e.onclick=()=>{e.remove();W.focus({preventScroll:true});if(act){if(act.inicio)act.inicio();act.entra()}};M.append(e)}
  mueve=d=>{const l=hojas(),i=Math.max(0,l.indexOf(act)),x=l[i+d];if(x)x.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth",block:"start"})};
  const tec=e=>{if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;if(["ArrowDown","PageDown","j"].includes(e.key)){e.preventDefault();mueve(1)}else if(["ArrowUp","PageUp","k"].includes(e.key)){e.preventDefault();mueve(-1)}else if(e.key===" "&&act&&act.v&&e.target.tagName!=="BUTTON"){e.preventDefault();$(".gesto",act).click()}};
  /* rueda del ratón: un gesto, una pantalla */
  let quieto=true,tq;W.addEventListener("wheel",e=>{if(act&&act.offsetHeight>W.clientHeight+4)return;e.preventDefault();clearTimeout(tq);tq=setTimeout(()=>quieto=true,160);if(quieto&&Math.abs(e.deltaY)>6){quieto=false;mueve(e.deltaY>0?1:-1)}},{passive:false});
  addEventListener("keydown",tec);const esc=()=>{if(document.hidden&&act)act.sale()};document.addEventListener("visibilitychange",esc);
  limpiar.push(()=>{clearTimeout(tm);clearTimeout(tp);ob.disconnect();ro.disconnect();hojas().forEach(x=>x.suelta());piscina.cierra();piscina=null;removeEventListener("keydown",tec);document.removeEventListener("visibilitychange",esc);document.body.classList.remove("inm");mueve=()=>{}});
  M.onclick=e=>{const m=e.target.closest("[data-m]");if(m)return mueve(+m.dataset.m);
    const g=e.target.closest("[data-guarda]");if(g){const on=!tiene("tarjeta",g.dataset.guarda);const c=D.tarjetas.find(x=>x.id===g.dataset.guarda);poner("tarjeta",c.id,on,{ru:c.ru||c.t,es:c.ru?c.es:""});g.textContent=on?"Guardada":"Guardar"}
    const tp=e.target.closest(".tapa");if(tp)tp.classList.remove("tapa")};
}

/* ================= VIDEOS LARGOS ================= */
let fNivel="todos",fCanal="todos";
const avance=id=>{const a=S.videos[id];return a&&a.dura&&!a.visto?Math.min(1,a.pos/a.dura):0};
const buscaV=id=>{const v=D.videos.videos.find(x=>x.id===id);if(v)return v;const a=S.videos[id];return a&&!a.corto?{id,t:a.titulo,c:a.c,s:a.dura||0,nivel:""}:null};
const NIV={todos:"Todos",A1:"Muy fácil",A2:"Fácil",B1:"Medio",nativo:"Para nativos"};
const ficha=v=>{const p=avance(v.id),a=S.videos[v.id];return `<button class="vf" data-ir="#videos/${v.id}"><span class="mini"><img loading="lazy" alt="" src="https://i.ytimg.com/vi/${v.id}/mqdefault.jpg"><i>${dur(v.s)}</i>${p?`<em style="width:${(p*100).toFixed(0)}%"></em>`:""}</span><b>${h(v.t)}</b><span class="es">${h(canal(v))}${v.nivel?", "+NIV[v.nivel].toLowerCase():""}${a&&a.visto?", visto":""}</span></button>`};
function videosL(id){
  const v=id&&buscaV(id);if(v)return verVideo(v);
  const largos=D.videos.videos.filter(v=>!v.corto&&!tiene("ocultar",v.id));
  const seguir=Object.entries(S.videos).filter(([i,a])=>!a.corto&&!a.visto&&a.pos>20&&!tiene("ocultar",i)).sort((a,b)=>b[1].t-a[1].t).slice(0,4).map(([i])=>buscaV(i)).filter(Boolean);
  const gs=S.guardados.filter(g=>g.tipo==="video").map(g=>largos.find(v=>v.id===g.id)).filter(Boolean);
  let l=largos.filter(v=>(fNivel==="todos"||v.nivel===fNivel)&&(fCanal==="todos"||v.c===fCanal));
  /* mezcla canales para que no salgan todos seguidos; lo ya visto va al final */
  const por={};l.sort((a,b)=>!!S.videos[a.id]?.visto-!!S.videos[b.id]?.visto).forEach(v=>(por[v.c]??=[]).push(v));const mz=[];for(let i=0;mz.length<l.length;i++)for(const k in por)if(por[k][i])mz.push(por[k][i]);l=mz;
  const cs=D.videos.canales.filter(c=>largos.some(v=>v.c===c.k));
  M.innerHTML=`<div class="cab"><div><h1>Videos</h1><p>Para sentarte con calma. Cada uno se queda en el minuto donde lo dejaste.</p></div></div>
  ${seguir.length?`<section><h2 style="margin-bottom:14px">Sigue viendo</h2><div class="vfs">${seguir.map(ficha).join("")}</div></section>`:""}
  ${gs.length?`<section class="${seguir.length?"bloq":""}"><h2 style="margin-bottom:14px">Guardados</h2><div class="vfs">${gs.map(ficha).join("")}</div></section>`:""}
  <section class="${seguir.length||gs.length?"bloq":""}"><div class="cab" style="margin-bottom:16px"><div class="seg" role="group" aria-label="Nivel">${Object.entries(NIV).map(([k,t])=>`<button data-n="${k}" aria-pressed="${fNivel===k}">${t}</button>`).join("")}</div><select id="fc" aria-label="Canal"><option value="todos">Todos los canales</option>${cs.map(c=>`<option value="${c.k}" ${fCanal===c.k?"selected":""}>${h(c.nombre)}</option>`).join("")}</select></div><div class="vfs" id="vl"></div>${l.length?"":"<p>No hay videos con ese filtro. Prueba otro nivel o canal.</p>"}<div id="vm" style="height:1px"></div></section>`;
  let n=0;const mas=()=>{$("#vl").insertAdjacentHTML("beforeend",l.slice(n,n+=18).map(ficha).join(""));if(n>=l.length)ob.disconnect()};
  const ob=new IntersectionObserver(e=>{if(e[0].isIntersecting){mas();ob.unobserve($("#vm"));if(n<l.length)requestAnimationFrame(()=>$("#vm")&&ob.observe($("#vm")))}},{rootMargin:"700px"});ob.observe($("#vm"));limpiar.push(()=>ob.disconnect());
  $("#fc").onchange=e=>{fCanal=e.target.value;ir()};M.onclick=e=>{const b=e.target.closest("[data-n]");if(b){fNivel=b.dataset.n;ir();return}irA(e)}}
function verVideo(v){
  const a=S.videos[v.id]||{},desde=a.pos>15&&!a.visto?a.pos-3:0;
  M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#videos">Volver a Videos</button></div><div class="cine"></div><h2 style="margin-top:20px">${h(v.t)}</h2><p class="es" style="margin-top:6px">${h(canal(v))}${v.nivel?", "+NIV[v.nivel].toLowerCase():""}${desde?`. Sigues desde el minuto ${Math.floor(desde/60)}:${String(Math.floor(desde%60)).padStart(2,"0")}`:""}</p><p class="es" id="er"></p><div class="acc"><button class="btn sec" id="gv">${tiene("video",v.id)?"Quitar de guardados":"Guardar"}</button><button class="btn sec" id="vt"></button>${desde?'<button class="btn sec" id="de">Ver desde el principio</button>':""}<button class="btn sec" id="ni">No me interesa</button></div>`;
  const r=reproductor($(".cine"),v,{auto:true,desde,largo:true,cambio:()=>vt(),error:()=>$("#er").innerHTML=`Este video no se puede ver aquí. <a href="https://www.youtube.com/watch?v=${v.id}" target="_blank" rel="noopener">Abrir en YouTube</a>`});limpiar.push(()=>r.quitar());
  const vt=()=>{const b=$("#vt");if(b)b.textContent=S.videos[v.id]?.visto?"Quitar de vistos":"Ya lo vi"};vt();
  M.onclick=irA;$("#gv").onclick=e=>{const on=!tiene("video",v.id);poner("video",v.id,on,{t:v.t,c:v.c});e.target.textContent=on?"Quitar de guardados":"Guardar"};
  $("#vt").onclick=()=>{const x=S.videos[v.id]||(S.videos[v.id]={seg:0,titulo:v.t,c:v.c,corto:false});x.visto=!x.visto;if(!x.visto)x.pos=0;x.t=Date.now();manda("/api/video",{id:v.id,seg:0,pos:x.pos||0,dura:r.dura,visto:x.visto,titulo:v.t,c:v.c,corto:false});vt()};
  if($("#de"))$("#de").onclick=()=>r.cmd("seekTo",[0,true]);$("#ni").onclick=()=>{poner("ocultar",v.id,true,null);location.hash="#videos";aviso("Listo, ese video no vuelve a salir.")}}
const luego=k=>(mem.get("luego-"+k,0)>Date.now());
function avisoA2(){
  if(S.senal==="listo"&&!luego("listo"))return `<div class="senal"><h2>Creo que ya eres A2</h2><p style="margin-top:10px">Te salen frases nuevas en escucha, lectura y gramática, en días distintos, y pasaste el simulacro. Ve a hacer el test Pushkin, a ver qué tal. Cuando lo tengas, anota el resultado en Mi ruso.</p><div class="acc"><button class="btn" data-ir="#mio">Ir a Mi ruso</button><button class="btn" data-luego="listo">Ahora no</button></div></div>`;
  if(S.senal==="simulacro"&&!luego("simulacro"))return `<div class="senal"><h2>Te veo cerca de A2</h2><p style="margin-top:10px">Llevas varios días acertando con frases que no habías visto. ¿Probamos un simulacro para confirmarlo? Son unos 25 minutos y puedes pausarlo.</p><div class="acc"><button class="btn" data-ir="#simulacro">Hacer el simulacro</button><button class="btn" data-luego="simulacro">Ahora no</button></div></div>`;
  return ""}
document.addEventListener("click",e=>{const b=e.target.closest("[data-luego]");if(b){mem.set("luego-"+b.dataset.luego,Date.now()+5*864e5);ir();return}if(e.target.closest(".senal [data-ir]"))irA(e)});

/* ================= EJERCICIOS ================= */
function cierre(el,ok,exp,sol,al){const d=document.createElement("div");d.className="exp";d.setAttribute("role","status");d.style.color="var(--tinta)";d.innerHTML=`<b>${ok?"Eso es":"Casi"}</b>${sol?`<div style="font-size:20px">${ru(sol)}</div>`:""}${h(exp||"")}`;el.append(d);al(ok)}
function opciones(el,ops,exp,al,sol){
  const o=azar(ops.map((t,i)=>({t,i})));
  el.innerHTML=`<div class="ops">${o.map(x=>`<button class="op" data-i="${x.i}">${ver(x.t)}</button>`).join("")}</div>`;
  $(".ops",el).onclick=e=>{const b=e.target.closest(".op");if(!b||b.disabled)return;const ok=b.dataset.i==="0";b.classList.add("elegida");
    el.querySelectorAll(".op").forEach(x=>{x.disabled=true;if(x.dataset.i==="0")x.classList.add("si")});if(!ok)b.classList.add("no");cierre(el,ok,exp,sol,al)}}
function ordenar(el,x,al){
  const ps=x.ru.replace(/[.!?,«»:]/g,"").replace(/ — /g," ").split(/\s+/).map((t,i)=>({t:i?t:(/^(Марк|Вер|Ма́?ш|Москв)/.test(t)?t:t[0].toLowerCase()+t.slice(1)),i}));
  let mez=azar(ps);if(ps.length>1)while(mez.every((p,i)=>p.i===i))mez=azar(ps);let puestas=[];
  el.innerHTML=`<div class="fichas hueco" aria-label="Tu frase"></div><div class="fichas"></div><div class="acc" style="margin-top:8px"><button class="btn sec">Comprobar</button></div>`;
  const [A,B]=el.querySelectorAll(".fichas"),bt=$(".acc .btn",el);bt.style.color="inherit";
  const f=p=>`<button class="ficha" lang="ru" data-i="${p.i}">${ver(p.t)}</button>`;
  const pinta=()=>{A.innerHTML=puestas.map(f).join("");B.innerHTML=mez.filter(p=>!puestas.includes(p)).map(f).join("");bt.disabled=puestas.length<ps.length};pinta();
  A.onclick=e=>{const b=e.target.closest(".ficha");if(b&&!el.dataset.ya){puestas=puestas.filter(p=>p.i!=b.dataset.i);pinta()}};
  B.onclick=e=>{const b=e.target.closest(".ficha");if(b){puestas.push(ps[b.dataset.i]);pinta()}};
  bt.onclick=()=>{el.dataset.ya=1;bt.parentNode.remove();const y=norma(puestas.map(p=>p.t).join(" "));const ok=[x.ru,...(x.alt||[])].some(t=>norma(t)===y);B.remove();cierre(el,ok,x.es,x.ru,al)}}
function escribir(el,x,al){
  el.innerHTML=`<input class="esc_" lang="ru" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Tu respuesta en ruso" style="margin-top:16px"><div class="acc" style="margin-top:14px"><button class="btn" disabled>Comprobar</button>${btnTecl}</div>`;
  const i=$("input",el),b=$(".btn",el);usaCampo(i);i.onfocus=()=>usaCampo(i);i.oninput=()=>b.disabled=!norma(i.value);i.onkeydown=e=>{if(e.key==="Enter"&&!b.disabled){e.preventDefault();e.stopPropagation();b.click()}};setTimeout(()=>i.focus(),30);
  b.onclick=()=>{const ac=x.ok||[x.ru],y=norma(i.value),ok=ac.some(t=>norma(t)===y);i.disabled=true;$(".acc",el).remove();usaCampo(null);cierre(el,ok,x.exp||x.es,ok&&!x.ru?"":x.ru||ac[0],al)}}
function ejercicio(el,x,al){
  let c="";
  if(x.texto)c+=`<div class="cita">${ru(x.texto)}</div>`;
  if(x.tipo==="opcion")c=`<div>${c}<p class="preg" style="${x.texto?"margin-top:18px":""}">${/[а-яё]/i.test(x.q)&&x.q.includes("…")?ru(x.q):h(x.q).replace(/[а-яё\u0301]+/gi,m=>ver(m))}</p></div>`;
  if(x.tipo==="escucha")c+=aud2(x)+`<p class="preg">${h(x.q)}</p>`;
  if(x.tipo==="responder")c+=`<p class="es" style="margin-bottom:14px">Escucha la pregunta y elige la respuesta.</p>`+aud2(x);
  if(x.tipo==="dictado")c+=`<p class="es" style="margin-bottom:14px">Escribe lo que oyes.</p>`+aud2(x);
  if(x.tipo==="texto")c+=`<p class="preg">${x.q.includes("…")?ru(x.q):h(x.q)}</p>`;
  if(x.tipo==="ordenar")c+=`<p class="es" style="margin-bottom:8px">Dilo en ruso</p><p class="preg">${h(x.es)}</p>`;
  el.innerHTML=c+`<div class="ej"></div>`;const z=$(".ej",el);
  if(x.tipo==="opcion")opciones(z,x.ops,x.exp,al,x.q.includes("…")?x.q.replace(/…( \.)?/,x.ops[0]+(x.q.includes("… .")?".":"")).replace(/\.\.$/,"."):"");
  if(x.tipo==="escucha"||x.tipo==="responder")opciones(z,x.ops,x.exp,al,x.ru);
  if(x.tipo==="ordenar")ordenar(z,x,al);
  if(x.tipo==="dictado"||x.tipo==="texto")escribir(z,x,al);
  if(x.ru&&x.tipo!=="ordenar")decir(x.ru,x.v)}
const aud2=x=>`<div class="aud" style="display:flex;gap:10px;margin-bottom:16px">${son(x.ru,x.v,0)}${lento(x.ru,x.v)}</div>`;
/* Serie: lo que falla vuelve una vez al final. Sin contador. */
function serie(el,items,hab,fin){
  let q=[...items],otra=new Set(),bien=0,fall=[];
  const va=()=>{if(!q.length){fin(bien,fall);return}const x=q.shift();el.innerHTML=`<div class="uno"></div><div class="acc sig" hidden><button class="btn">${q.length?"Seguir":"Terminar"}</button></div>`;
    ejercicio($(".uno",el),x,ok=>{const rep=otra.has(x.id);if(!rep){anotar(x.id,ok,x.hab||hab(x),x.pat);ok?bien++:fall.push(x)}
      if(!ok&&!rep&&hab.repite){otra.add(x.id);q.push(x)}
      const s=$(".sig",el);$("button",s).textContent=q.length?"Seguir":"Terminar";s.hidden=false;$("button",s).focus({preventScroll:true});s.scrollIntoView({block:"nearest"});$("button",s).onclick=va})};va()}
const habDe=x=>({escucha:"escucha",responder:"escucha",dictado:"escucha"})[x.tipo]||"gramatica";

/* ================= CAMINO ================= */
const hecha=(u,e)=>S.escenas.includes(u+"/"+e);
let abierto=null;
function camino(){
  const us=D.unidades,u=us.find(u=>u.escenas.some(e=>!hecha(u.id,e.id)))||us.at(-1),s=u.escenas.find(e=>!hecha(u.id,e.id));const ab=abierto||u.id;
  M.innerHTML=`<div class="cab"><div><h1>Camino</h1><p>Cada unidad es un piso del edificio. Entra por la ventana que quieras: puedes saltar, repetir o dejar algo a medias.</p></div></div>
  <div class="calle"><div class="casa"><p class="prox es">Más arriba, los pisos 9 a 12 terminan de llevar a B1. Aún están en obras.</p><div class="niebla"></div>
  ${[...us].reverse().map(u=>`<section class="piso ${u.id===ab?"":"min"}"><button class="tit" data-ab="${u.id}" aria-expanded="${u.id===ab}"><span class="placa">${u.n}</span><span><b lang="ru">${ver(u.ru)}</b><span class="es">${h(u.es)}</span></span></button><div class="vents">${u.escenas.map(e=>`<button class="vent ${hecha(u.id,e.id)?"luz":""}" data-ir="#escena/${u.id}/${e.id}"><i></i><span>${h(e.t)}</span></button>`).join("")}</div></section>`).join("")}
  <div class="porton"><i></i></div><div class="nieve"></div></div>
  <div class="sigue">${s?`<h2>${h(s.t)}</h2><p class="es">${u.n}. <span lang="ru">${ver(u.ru)}</span> Es lo que sigue, si te apetece.</p><button class="btn" data-ir="#escena/${u.id}/${s.id}">${hecha(u.id,u.escenas[0].id)||u.n>1?"Seguir":"Empezar"}</button>`:`<h2>El edificio está encendido</h2><p class="es">Puedes volver a cualquier ventana. «Pruébalo con frases nuevas» cambia cada vez.</p>`}${ESTUDIO.extras()}</div></div>`;
  M.onclick=e=>{const a=e.target.closest("[data-ab]");if(a){abierto=a.dataset.ab;const y=a.getBoundingClientRect().top;camino();scrollBy(0,$(`[data-ab="${abierto}"]`).getBoundingClientRect().top-y);return}irA(e)}}
function escena(uid,eid){
  const u=D.unidades.find(x=>x.id===uid),i=u?u.escenas.findIndex(x=>x.id===eid):-1;if(i<0)return location.hash="#camino";const e=u.escenas[i],sg=u.escenas[i+1];
  M.innerHTML=`<div class="barra"><button class="btn sec" data-sal>Volver al edificio</button><span class="es" lang="ru">${ver(u.ru)}</span></div><div class="hoja ${e.tipo==="historia"?"ancha":""}" id="hj"></div>`;
  $("[data-sal]").onclick=()=>location.hash="#camino";
  const H=$("#hj");
  const fin=(t,p,extra="")=>{parar();if(!hecha(uid,eid)){S.escenas.push(uid+"/"+eid);manda("/api/escena",{id:uid+"/"+eid})}
    ESTUDIO.senalAhora();abierto=null;H.innerHTML=`<h2>${t}</h2><p style="margin-top:10px">${p}</p>${extra}<div class="acc">${sg?`<button class="btn" id="sg">${h(sg.t)}</button>`:""}<button class="btn sec" id="vv">Volver al edificio</button></div>`;
    if(sg)$("#sg").onclick=()=>location.hash=`#escena/${uid}/${sg.id}`;$("#vv").onclick=()=>location.hash="#camino";scrollTo(0,0)};
  if(e.tipo==="historia")lector(H,D.historias.find(x=>x.id===e.historia),()=>fin("Se encendió una luz","La historia sigue más adelante. Ahora vamos a mirar de cerca tres frases que acabas de oír."));
  if(e.tipo==="patron")patron(H,e,()=>fin("Con eso basta","No hace falta memorizar la tabla. Lo vas a ir oyendo en las historias y en Descubrir."));
  if(e.tipo==="practica"){habDe.repite=true;const nv=e.items.filter(x=>!S.practicados.includes(x.id));serie(H,nv.length?nv:e.items,habDe,(b,f)=>fin("Practicado",f.length?"Esto es lo que más te costó. Volverá a salir más adelante, en otras frases.":"Te salió a la primera.",repasa(f)))}
  if(e.tipo==="reto"){habDe.repite=false;
    const pool=["escucha","lectura","gramatica"].flatMap((k,j)=>{const c=azar(e.items.filter(x=>x.hab===k)).sort((a,b)=>S.practicados.includes(a.id)-S.practicados.includes(b.id));return c.slice(0,3)});
    H.innerHTML=`<h2>${h(e.t)}</h2><p style="margin:10px 0 0">Unas pocas situaciones que no están en la lección: un audio, una nota en la puerta, una frase. Sirve para ver qué ya te sale solo. Puedes repetirlo cuando quieras y cambian las frases.</p><div class="acc"><button class="btn" id="ya">Empezar</button></div>`;
    $("#ya").onclick=()=>serie(H,azar(pool),habDe,(b,f)=>{const n=pool.length;if(b>=n*.75&&!hecha(uid,"logrado")){S.escenas.push(uid+"/logrado");manda("/api/escena",{id:uid+"/logrado"})}fin(b>=n*.75?"Esto ya es tuyo":b>=n/2?"Va tomando forma":"Todavía está fresco",b>=n*.75?"Resolviste situaciones que no habías visto. Ya puedes: "+u.puedes[0].toLowerCase()+".":"Es normal con frases nuevas. Estas son las que conviene mirar otra vez:",repasa(f))})}
  if(e.tipo==="dialogo")charla(H,D.dialogos.find(x=>x.id===e.dialogo),()=>fin("Colgaste","Acabas de tener una conversación por teléfono en ruso."));
  if(e.tipo==="usalo")usalo(H,e,()=>fin("Lo contaste tú","Hablar y escribir con tus palabras es lo que más fija lo aprendido."))}
const repasa=f=>f.length?`<div style="margin-top:14px">${f.slice(0,5).map(x=>`<div class="punto"><div><b>${x.ru?ru(x.ru):ver(x.q)}</b><div class="es">${ver(x.exp||x.es)}</div></div></div>`).join("")}</div>`:"";
function lector(H,hi,al){
  let tr=mem.get("trad",false);
  H.innerHTML=`<div class="pt">${ESC(hi.escena)}</div><h1 lang="ru">${ver(hi.ru)}</h1><p class="es" style="margin:6px 0 16px">${h(hi.es)}. Toca una palabra para ver qué significa.</p><div class="fila" style="margin-bottom:12px"><button class="btn" id="todo">Escuchar la historia</button><button class="btn sec" id="tr"></button></div><div id="ls">${lineas(hi.lineas)}</div><div class="acc"><button class="btn" id="pq">Ya la entendí</button></div>`;
  const pon=()=>{H.querySelectorAll("#ls .es").forEach(x=>x.hidden=!tr);$("#tr").textContent=tr?"Ocultar español":"Mostrar español"};pon();
  $("#tr").onclick=()=>{tr=!tr;mem.set("trad",tr);pon()};
  const fs=[...H.querySelectorAll("#ls .lin")];
  $("#todo").onclick=async()=>{if($("#todo").dataset.on){parar();$("#todo").dataset.on="";$("#todo").textContent="Escuchar la historia";fs.forEach(f=>f.style.background="");return}
    $("#todo").dataset.on=1;$("#todo").textContent="Parar";await todo(hi.lineas,l=>{fs.forEach((f,i)=>f.style.background=hi.lineas[i]===l?"var(--ventana2)":"");fs[hi.lineas.indexOf(l)].scrollIntoView({block:"nearest"})});
    const t=$("#todo");if(t){t.dataset.on="";t.textContent="Escuchar la historia";fs.forEach(f=>f.style.background="")}};
  $("#pq").onclick=()=>{parar();habDe.repite=false;scrollTo(0,0);serie(H,hi.preguntas.map((p,i)=>({...p,id:`hist-${hi.id}-${i+1}`})),habDe,al)}}
function patron(H,e,al){
  const marca=(t,m)=>{const i=t.indexOf(m);return ru(t.slice(0,i))+`<mark>${ver(m)}</mark>`+ru(t.slice(i+m.length))};
  H.innerHTML=`<h2>${h(e.t)}</h2><p style="margin:8px 0 10px">${h(e.intro)}</p>${e.ejemplos.map(x=>`<div class="eje">${son(x.ru)}<div><div class="ru">${marca(x.ru,x.marca)}</div><div class="es">${h(x.es)}</div></div></div>`).join("")}<p class="preg" style="margin-top:24px">${ver(e.pregunta.q)}</p><div class="ej"></div><div id="re" hidden><p style="margin-top:22px;font-size:19px">${h(e.idea)}</p><div class="tabla"><table>${e.tabla.map((f,i)=>`<tr>${f.map((c,j)=>i&&j?`<td>${ru(c)}</td>`:`<th>${ver(c)}</th>`).join("")}</tr>`).join("")}</table></div><details><summary>Quiero saber más</summary><ul>${e.mas.map(m=>`<li>${ver(m)}</li>`).join("")}</ul></details><div class="acc"><button class="btn">Entendido</button></div></div>`;
  opciones($(".ej",H),e.pregunta.ops,"",()=>{const x=$(".exp",H);x.innerHTML+=ver(e.pregunta.exp);$("#re").hidden=false});$("#re .btn").onclick=al}
function charla(H,d,al){
  H.innerHTML=`<h2>${h(d.t)}</h2><p class="es" style="margin:6px 0 20px">${h(d.es)}</p><div class="chat"></div><div class="ej"></div>`;const C=$(".chat",H),O=$(".ej",H);let n=0;
  const gl=(x,yo)=>{C.insertAdjacentHTML("beforeend",`<div class="gl ${yo?"yo":""}">${son(x.ru,yo?"m":x.v)}<div>${ru(x.ru)}<div class="es">${h(x.es)}</div></div></div>`)};
  const va=async()=>{const t=d.turnos[n++];if(!t)return;gl(t);decir(t.ru,t.v);
    if(!t.ops.length){O.innerHTML=`<div class="acc"><button class="btn">Terminar</button></div>`;$("button",O).onclick=al;O.scrollIntoView({block:"nearest"});return}
    O.innerHTML=`<div class="ops">${azar(t.ops).map(o=>`<button class="op" lang="ru" data-i="${t.ops.indexOf(o)}">${ver(o.ru)}</button>`).join("")}</div>`;O.scrollIntoView({block:"nearest"});let limpio=true;
    $(".ops",O).onclick=async e=>{const b=e.target.closest(".op");if(!b||b.disabled)return;const o=t.ops[b.dataset.i];
      if(!o.ok){b.disabled=true;b.classList.add("no");limpio=false;$(".exp",O)?.remove();O.insertAdjacentHTML("beforeend",`<div class="exp">${ver(o.nota)}</div>`);return}
      anotar(`dial-${d.id}-${n}`,limpio,"escucha",null);O.innerHTML="";gl(o,1);const antes=vozN+1;await decir(o.ru,"m");if(vozN===antes&&C.isConnected)setTimeout(va,350);else if(C.isConnected)va()}};va()}
/* grabadora: nada sale de la computadora */
let rec=null;
function soltarMicro(){if(rec){try{rec.stop()}catch(e){}rec.stream.getTracks().forEach(t=>t.stop());rec=null}}
async function grabar(b,sal){
  if(rec){rec.stop();return}
  try{parar();const st=await navigator.mediaDevices.getUserMedia({audio:true});rec=new MediaRecorder(st);const p=[];rec.ondataavailable=e=>p.push(e.data);
    rec.onstop=()=>{st.getTracks().forEach(t=>t.stop());rec=null;b.textContent="Grabar otra vez";sal.innerHTML="";const a=document.createElement("audio");a.controls=true;a.src=URL.createObjectURL(new Blob(p));sal.append(a)};
    rec.start();b.textContent="Parar"}catch(e){aviso("No pude usar el micrófono. Revisa el permiso en el navegador.")}}
const pedir=(m,t)=>`Estoy aprendiendo ruso (nivel A2 aproximadamente) y hablo español. Corrige este texto mío. Primero dime si se entiende, luego dame la versión corregida y explícame como máximo tres errores, los más importantes, en palabras sencillas. La tarea era: ${m}\n\nMi texto:\n${t}`;
async function copiar(t){try{await navigator.clipboard.writeText(t);aviso("Copiado. Pégalo en un chat con Claude.")}catch(e){aviso("No pude copiar. Selecciona el texto y cópialo a mano.")}}
const redactar=w=>`<h3>${h(w.t)}</h3><p style="margin:6px 0 12px">${h(w.pide)}</p><textarea lang="ru" data-es="${w.id}" spellcheck="false" aria-label="${h(w.t)}">${h(S.escritos[w.id]||"")}</textarea><div class="acc" style="margin-top:12px"><button class="btn ${VOZIA.lista()?"sec":""}" data-copia="${w.id}">Copiar para que Claude lo corrija</button>${VOZIA.lista()?`<button class="btn" data-corrige="${w.id}">Corregir aquí</button>`:""}${btnTecl}</div><div class="cor_"></div><details><summary>Ver un ejemplo</summary><div class="lin">${son(w.modelo,"m")}<div>${ru(w.modelo)}<div class="es">${h(w.mes)}</div></div></div></details>`;
const hablaUno=x=>`<div style="padding:16px 0;border-bottom:1px solid var(--linea)"><div class="lin">${son(x.ru,x.v)}<div>${ru(x.ru)}<div class="es">${h(x.es)}</div></div></div><div class="fila"><button class="btn sec" data-graba>Grabar mi respuesta</button><span class="gr"></span></div><details><summary>Oír una respuesta posible</summary><div class="lin">${son(x.modelo,"m")}<div>${ru(x.modelo)}<div class="es">${h(x.mes)}</div></div></div></details></div>`;
function enlaza(el,ws){
  el.querySelectorAll("[data-graba]").forEach(b=>b.onclick=()=>grabar(b,$(".gr",b.parentNode)));
  el.querySelectorAll("textarea[data-es]").forEach(t=>{let k;t.onfocus=()=>usaCampo(t);t.oninput=()=>{S.escritos[t.dataset.es]=t.value;clearTimeout(k);k=setTimeout(()=>manda("/api/escrito",{id:t.dataset.es,texto:t.value}),600)}});
  el.querySelectorAll("[data-corrige]").forEach(b=>b.onclick=async()=>{const w=ws.find(x=>x.id===b.dataset.corrige),t=(S.escritos[w.id]||"").trim(),z=b.closest(".acc").nextElementSibling;if(!t)return aviso("Escribe algo primero, aunque sea una frase.");b.disabled=true;b.textContent="Leyendo…";try{z.innerHTML=VOZIA.vistaC(await VOZIA.corrige(t,w.pide))}catch(e){aviso(e.message)}b.disabled=false;b.textContent="Corregir aquí"});
  el.querySelectorAll("[data-copia]").forEach(b=>b.onclick=()=>{const w=ws.find(x=>x.id===b.dataset.copia),t=(S.escritos[w.id]||"").trim();t?copiar(pedir(w.pide,t)):aviso("Escribe algo primero, aunque sea una frase.")})}
function usalo(H,e,al){H.innerHTML=`<h2>${h(e.t)}</h2><p style="margin:8px 0">Contesta en voz alta con tu propia vida. La grabación es solo para que te oigas: no se guarda ni se envía.</p>${e.habla.map(hablaUno).join("")}<div style="margin-top:28px">${redactar(e.escribe)}</div><div class="acc"><button class="btn">Terminar</button></div>`;enlaza(H,[e.escribe]);[...H.querySelectorAll(".acc")].at(-1).firstChild.onclick=()=>{usaCampo(null);soltarMicro();al()}}

/* ================= HISTORIAS, HABLAR ================= */
const libro=(ir,x,sub)=>`<button class="lib" data-ir="${ir}">${ESC(x.escena)}<div class="cu"><h3 ${x.ru?'lang="ru"':""}>${ver(x.ru||x.t)}</h3><p class="es">${h(sub)}</p></div></button>`;
const irA=e=>{const b=e.target.closest("[data-ir]");if(b)location.hash=b.dataset.ir};
function historias(id){
  const hi=D.historias.find(x=>x.id===id);
  if(hi){M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#historias">Volver a Historias</button></div><div class="hoja ancha" id="hj"></div>`;M.onclick=irA;lector($("#hj"),hi,()=>{$("#hj").innerHTML=`<h2>Fin</h2><p style="margin-top:8px">Vuelve a escucharla otro día sin leer. Se nota la diferencia.</p><div class="acc"><button class="btn" data-ir="#historias">Volver a Historias</button></div>`});return}
  M.innerHTML=`<div class="cab"><div><h1>Historias</h1><p>Escucha, lee y toca las palabras que no conozcas.</p></div></div><div class="lista">${D.historias.map(x=>libro("#historias/"+x.id,x,x.es+". "+x.nota)).join("")}</div>`;M.onclick=irA}
function hablar(id){
  const d=D.dialogos.find(x=>x.id===id);
  if(d){M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#hablar">Volver</button></div><div class="hoja" id="hj"></div>`;M.onclick=irA;charla($("#hj"),d,()=>location.hash="#hablar");return}
  const ws=D.unidades.flatMap(u=>u.escenas.filter(e=>e.escribe).map(e=>e.escribe)).concat([{id:"libre",t:"Escribe lo que quieras",pide:"Tu día, un video que viste, una historia de miedo. Dos frases ya sirven.",modelo:"Вчера' ве'чером я смотре'л стра'шное видео. Мне о'чень понра'вилось!".replace(/'/g,"\u0301").replace("видео","ви\u0301део"),mes:"Anoche vi un video de miedo. ¡Me gustó mucho!"}]);
  const hs=D.unidades.flatMap(u=>u.escenas.filter(e=>e.habla).flatMap(e=>e.habla));
  M.innerHTML=`<div class="cab"><div><h1>Hablar y escribir</h1><p>Sin nota. Llama a alguien, elige qué contestar, grábate o escribe.</p></div></div>${VOZIA.tarjetas()}<section class="bloq"><h2 style="margin-bottom:14px">Conversaciones para elegir</h2><div class="lista">${D.dialogos.map(x=>libro("#hablar/"+x.id,x,x.es)).join("")}</div></section><section class="bloq"><h2>Contesta en voz alta</h2><div class="hoja" style="max-width:none">${hs.map(hablaUno).join("")}</div></section><section class="bloq"><h2>Escribe</h2><div class="cols">${ws.map(w=>`<div class="hoja" style="margin:0">${redactar(w)}</div>`).join("")}</div></section>`;M.onclick=irA;enlaza(M,ws)}

/* ================= MI RUSO ================= */
const NOM={escucha:"Entender lo que oyes",lectura:"Entender lo que lees",gramatica:"Armar frases",lugar:"Dónde, a dónde, de dónde",gustar:"Decir qué te gusta",concordancia:"Que las palabras concuerden",tiempo:"Pasado, presente y futuro",genitivo:"Lo que falta y lo que se cuenta",instrumental:"Con quién y con qué",prefijos:"Entrar, salir, llegar",cual:"Describir y comparar"};
const juicio=(v,m)=>v.n<m?"Aún no tengo suficientes respuestas tuyas para opinar.":v.pct>=75?"Te sale con frases que no habías visto.":v.pct>=55?"Va por buen camino, con algunos tropiezos.":"Conviene practicarlo un poco más.";
async function mio(){
  const ps=S.guardados.filter(g=>g.tipo==="palabra"),ts=S.guardados.filter(g=>g.tipo==="tarjeta"),vs=S.guardados.filter(g=>g.tipo==="video");
  const vz=Object.values(S.videos),min=f=>vz.filter(f).reduce((n,x)=>n+x.seg,0),esc_=min(()=>true);const pu=D.unidades.flatMap(u=>hecha(u.id,"logrado")?u.puedes:[]);const A=await api("/api/archivo").catch(()=>null);if(!location.hash.startsWith("#mio"))return;
  M.innerHTML=`<div class="cab"><div><h1>Mi ruso</h1></div><button class="btn" id="cv">¿Cómo voy?</button></div>${avisoA2()}<div id="cvr"></div>
  <section><h2 style="margin-bottom:12px">Ya puedes</h2>${pu.length?pu.map(p=>`<div class="punto"><span>${h(p)}</span></div>`).join(""):`<p>Cuando pruebes una unidad con frases nuevas, aquí aparecerá lo que ya sabes hacer. <a href="#camino">Ir a Camino</a></p>`}</section>
  <section class="bloq"><h2>Ruso que has escuchado</h2>${esc_>=60?`<p><b style="font:800 44px/1.1 Sofia">${dur(esc_)}</b></p><p class="es">${dur(min(x=>!x.corto))||"Nada todavía"} en videos largos y ${dur(min(x=>x.corto))||"nada todavía"} en cortos. Cuento solo lo que de verdad se reprodujo. ${vz.filter(x=>x.visto).length?`Videos largos terminados: ${vz.filter(x=>x.visto).length}.`:""}</p>`:"<p>Cuando veas videos en la app, aquí se irá sumando el tiempo.</p>"}</section>
  <section class="bloq"><h2>Palabras que ya recuerdas</h2>${ESTUDIO.sabidas()?`<p><b style="font:800 44px/1.1 Sofia">${ESTUDIO.sabidas()}</b></p><p class="es">Las acertaste varias veces, con días de por medio.</p>`:"<p>Cuando aciertes una palabra varias veces, con días de por medio, contará aquí.</p>"}<div class="acc" style="margin-top:12px"><button class="btn sec" data-ir="#palabras">Repasar palabras</button></div></section><section class="bloq"><h2>Palabras que guardaste</h2>${ps.length?ps.map(g=>`<div class="pal">${son(g.datos.ru)}<div><b lang="ru">${ver(g.datos.ru)}</b> <span class="es">${h(g.datos.es)}</span></div><button class="btn sec" data-q="palabra" data-id="${h(g.id)}">Quitar</button></div>`).join(""):"<p>Toca cualquier palabra rusa y guárdala. No es una lista de tareas: es para cuando quieras volver a verla.</p>"}</section>
  ${ts.length?`<section class="bloq"><h2>Tarjetas guardadas</h2>${ts.map(g=>`<div class="pal">${son(g.datos.ru)}<div>${ru(g.datos.ru)} <span class="es">${h(g.datos.es)}</span></div><button class="btn sec" data-q="tarjeta" data-id="${g.id}">Quitar</button></div>`).join("")}</section>`:""}
  ${vs.length?`<section class="bloq"><h2>Videos guardados</h2>${vs.map(g=>`<div class="pal"><span></span><a ${buscaV(g.id)&&!buscaV(g.id).corto?`href="#videos/${h(g.id)}"`:`href="https://www.youtube.com/watch?v=${h(g.id)}" target="_blank" rel="noopener"`}>${h(g.datos.t)}</a><button class="btn sec" data-q="video" data-id="${h(g.id)}">Quitar</button></div>`).join("")}</section>`:""}
  <section class="bloq"><h2>Test Pushkin</h2>${A?A.pushkin.map(p=>`<div class="punto"><span>${h(p.puntaje)} puntos${p.nivel?", nivel "+h(p.nivel):""}${p.day?", "+h(p.day):""}${p.nota?". "+h(p.nota):""}</span></div>`).join(""):""}<p style="margin:8px 0">Sin fecha. Cuando vea que te salen frases nuevas de los cinco primeros pisos, en días distintos, te propondré un simulacro. Si te va bien, te diré que vayas a hacer el Pushkin. Toca «¿Cómo voy?» para ver en qué punto estás.</p>${S.simulacros.length?S.simulacros.slice(0,3).map(x=>`<div class="punto"><span>Simulacro del ${new Date(x.t).toLocaleDateString("es",{day:"numeric",month:"long"})}: ${x.total} %</span></div>`).join(""):""}${S.senal==="simulacro"||S.simulacros.length?`<div class="acc" style="margin:8px 0 14px"><button class="btn sec" data-ir="#simulacro">${S.simulacros.length?"Repetir el simulacro":"Hacer el simulacro"}</button></div>`:""}<details><summary>Anotar un resultado</summary><div class="fila"><input class="cor" id="pp" placeholder="Puntaje" aria-label="Puntaje"><select id="pn" aria-label="Nivel"><option value="">Nivel</option><option>A1</option><option>A2</option><option>B1</option><option>B2</option></select><button class="btn" id="pg">Guardar resultado</button></div></details></section>
  <section class="bloq"><h2>A tu gusto</h2><div class="fila"><label><input type="checkbox" id="ac" ${acentos()?"checked":""}> Mostrar los acentos</label><label><input type="checkbox" id="sl" ${solo()?"checked":""}> En Descubrir, que suene solo al deslizar</label><label>Velocidad <select id="ve"><option value="0.8">Pausada</option><option value="1">Normal</option><option value="1.15">Rápida</option></select></label><label>Colores <select id="te"><option value="">Como el sistema</option><option value="claro">Claro</option><option value="oscuro">Oscuro</option></select></label></div></section>
  ${window.LOCAL?LOCAL.panel():`<section class="bloq"><details><summary><span style="font:800 32px/1 Sofia">Archivo</span></summary>${A?archivo(A):"<p>No pude leer el archivo.</p>"}</details></section>`}`;
  if(window.LOCAL)LOCAL.enlazar(mio);
  $("#ve").value=String(mem.get("vel",1));$("#te").value=document.documentElement.dataset.tema||"";
  $("#ac").onchange=e=>{mem.set("acentos",e.target.checked);ir()};$("#sl").onchange=e=>mem.set("solo",e.target.checked);$("#ve").onchange=e=>mem.set("vel",+e.target.value);
  $("#te").onchange=e=>{const v=e.target.value;if(v)document.documentElement.dataset.tema=v;else delete document.documentElement.dataset.tema;try{v?localStorage.setItem("tema",v):localStorage.removeItem("tema")}catch(x){}};
  $("#pg").onclick=async()=>{const p=$("#pp").value.trim();if(!p)return aviso("Escribe el puntaje.");try{await api("/api/pushkin",{puntaje:p,nivel:$("#pn").value});mio()}catch(e){aviso(e.message)}};
  $("#cv").onclick=async()=>{const s=await api("/api/senal").catch(()=>null);if(!s)return;const f=(o,m)=>Object.entries(o).map(([k,v])=>`<tr><th>${NOM[k]}</th><td>${juicio(v,m)}</td></tr>`).join("");
    $("#cvr").innerHTML=`<div class="hoja" style="max-width:none;margin-bottom:30px"><div class="tabla" style="margin:0"><table>${f(s.habilidades,8)}${f(s.patrones,5)}</table></div>${s.falta&&s.falta.length?`<h3 style="margin:22px 0 6px">Para decirte «ve al Pushkin», me falta ver</h3>${s.falta.map(x=>`<div class="punto"><span>${h(x)}</span></div>`).join("")}`:""}<p class="es" style="margin-top:14px">Cuento solo la primera vez que ves cada frase. Hablar y escribir no los puedo calificar bien, así que no aparecen.</p></div>`};
  M.onclick=async e=>{if(e.target.closest("[data-ir]"))return irA(e);const q=e.target.closest("[data-q]");if(q){poner(q.dataset.q,q.dataset.id,false);q.closest(".pal").remove();return}
    const a=e.target.closest("[data-a]");if(!a)return;try{
      if(a.dataset.a==="ini")await api("/api/timer/start",{area:$("#ca").value,note:$("#cn").value});
      if(a.dataset.a==="fin")await api("/api/timer/stop",{area:a.dataset.k});
      if(a.dataset.a==="man")await api("/api/manual",{area:$("#ca").value,note:$("#cn").value,minutes:+$("#cm").value});
      if(a.dataset.a==="anki")await api("/api/anki/sync",{});
      await mio();$("details:last-of-type",[...M.querySelectorAll("section")].at(-1)).open=true;aviso("Listo.")}catch(x){aviso(x.message)}}}
const AR={contenido:"Contenido en ruso",gramatica:"Gramática",otros:"Otros"};
function archivo(A){return `<p style="margin:10px 0 18px">Tus hojas en PDF y tu registro anterior. Está por si lo quieres consultar: no influye en nada.</p><h3>Hojas en PDF</h3>${A.materiales.map(m=>`<div style="padding:6px 0"><a target="_blank" href="/materiales/${m.name.split("/").map(encodeURIComponent).join("/")}">${h(m.title)}</a></div>`).join("")}
<h3 style="margin-top:26px">Cronómetro y notas</h3>${A.cronos.map(c=>`<div class="fila" style="margin:8px 0">${h(AR[c.area])}: en marcha <button class="btn" data-a="fin" data-k="${c.area}">Parar y guardar</button></div>`).join("")}<div class="fila" style="margin:10px 0"><select id="ca" aria-label="Área">${Object.entries(AR).map(([k,v])=>`<option value="${k}">${v}</option>`).join("")}</select><input class="cor" id="cn" placeholder="Qué hiciste" aria-label="Qué hiciste"><button class="btn sec" data-a="ini">Iniciar cronómetro</button><input class="cor" id="cm" type="number" min="1" max="600" placeholder="Minutos" aria-label="Minutos" style="width:110px"><button class="btn sec" data-a="man">Anotar minutos</button></div>
<div class="fila" style="margin:14px 0"><button class="btn sec" data-a="anki">Traer datos de Anki</button><a href="/api/export.csv">Descargar CSV</a><a href="/api/respaldo">Descargar progreso para el teléfono</a></div>
<h3 style="margin-top:20px">Registro</h3><div class="tabla"><table>${A.entradas.map(e=>`<tr><td style="white-space:nowrap">${e.day}</td><td>${h(AR[e.area]||e.area)}</td><td>${h(e.note||"")}</td><td style="white-space:nowrap">${Math.round(e.minutes)} min</td></tr>`).join("")}${A.anki.map(e=>`<tr><td>${e.day}</td><td>Anki</td><td>${e.reviewed} tarjetas</td><td>${Math.round(e.minutes)} min</td></tr>`).join("")}</table></div>`}

/* ================= RUTAS ================= */
function ir(){
  limpiar.forEach(f=>f());limpiar=[];parar();soltarMicro();usaCampo(null);$("#globo").hidden=$("#aviso").hidden=true;M.onclick=null;
  const [r,a,b]=(location.hash.slice(1)||"descubrir").split("/");const sec={escena:"camino",palabras:"camino",pronunciar:"camino",gramatica:"camino",tema:"camino",llamar:"hablar",simulacro:"mio"}[r]||r;
  document.querySelectorAll("#nav a").forEach(x=>x.hash==="#"+sec?x.setAttribute("aria-current","page"):x.removeAttribute("aria-current"));
  scrollTo(0,0);({descubrir,camino,videos:videosL,historias,hablar,mio,escena,llamar:k=>VOZIA.pantalla(k),palabras:ESTUDIO.palabras,pronunciar:ESTUDIO.pronuncia,gramatica:ESTUDIO.gramatica,tema:ESTUDIO.tema,simulacro:ESTUDIO.simulacro}[r]||descubrir)(a,b);M.focus({preventScroll:true})}
(async()=>{try{
  const n=["unidades","historias","tarjetas","dialogos","glosario","palabras","banco","pronunciacion","gramatica"];
  const r=await Promise.all([...n.map(x=>api(`/contenido/${x}.json`)),api("/api/videos"),api("/api/estado")]);n.forEach((x,i)=>D[x]=r[i]);D.videos=r[n.length];S=r[n.length+1];S.repaso||={};S.simulacros||=[];S.videos||={};S.llamadas||=[];
  addEventListener("hashchange",ir);ir();
  if(window.LOCAL)LOCAL.iniciar(()=>{S=LOCAL.estado();if(/^#?(camino|mio)?$/.test(location.hash.slice(1))&&!campo&&location.hash)ir()});
  setTimeout(()=>api("/api/videos").then(v=>D.videos=v).catch(()=>{}),25000);
}catch(e){M.innerHTML=`<h1>No pude cargar el curso</h1><p>${window.LOCAL?"Revisa tu conexión y vuelve a abrir la app.":"Cierra la ventana negra del programa y vuelve a abrir «Iniciar rastreador»."}</p><p class="es">${h(e.message)}</p>`}})();
