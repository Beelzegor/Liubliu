"use strict";
/* Anki: recibe del complemento las palabras estudiadas y los repasos. Solo lee; nunca cambia el mazo. */
const ANKI=(()=>{
const K="ruso-anki",CY=/[а-яё]/i;
let A=mem.get(K,null),idx=null;
const clave=t=>norma(String(t).replace(/\(.*?\)/g," "));
const vale=x=>x&&typeof x==="object"&&x.tipo==="liubliu-anki"&&typeof x.t==="number"&&Array.isArray(x.palabras)&&Array.isArray(x.dias)&&x.palabras.every(p=>Array.isArray(p)&&typeof p[0]==="string"&&typeof p[1]==="string");
const datos=()=>A;
function pon(x){if(!vale(x)||A&&x.t<=A.t)return false;A=x;idx=null;mem.set(K,x);return true}
/* 0: no está, 1: la estás aprendiendo, 2: asentada */
function sabe(t){if(!A)return 0;if(!idx){idx=new Map();for(const p of A.palabras){const k=clave(p[0]);if(k)idx.set(k,Math.max(idx.get(k)||0,p[4]||1))}}return idx.get(clave(t))||0}
const fecha=d=>new Date(d+"T12:00").toLocaleDateString("es",{weekday:"long",day:"numeric",month:"long"});
const firmes=()=>A.palabras.filter(p=>p[4]===2).length;
function panel(){
  return `<section class="bloq" id="anki"><h2>Tu Anki</h2>${A?`<p><b style="font:800 44px/1.1 Sofia">${A.palabras.length}</b></p><p class="es">palabras empezadas en «${h(A.mazo)}»; ${firmes()} ya asentadas, con tres semanas o más entre repasos.${A.dias[0]?` Último repaso: ${fecha(A.dias[0][0])}.`:""}</p><div class="acc" style="margin-top:12px"><button class="btn sec" data-ir="#anki">Ver y practicar</button></div>`:`<p>Conecta tu mazo y la app sabrá qué palabras ya llevas allí: no te las enseñará otra vez como nuevas.</p><div class="acc" style="margin-top:12px"><button class="btn sec" data-ir="#anki">Conectar Anki</button></div>`}</section>`}
const pasos=()=>`<ol class="pasos"><li>En la PC, <a href="./anki/liubliu.ankiaddon" download>descarga el complemento</a> y ábrelo con doble clic. Anki pregunta si quieres instalarlo. Después reinicia Anki.</li><li>En Anki: <b>Herramientas &gt; Liubliu &gt; Conectar</b>. Pega la misma clave de GitHub que usas en «Mismo progreso en el teléfono y la PC».</li><li>Ya está. Cada vez que Anki sincronice, aquí se actualiza solo.</li></ol><details><summary>Sin clave de GitHub</summary><p style="margin:8px 0">En Anki: Herramientas &gt; Liubliu &gt; Copiar repasos. Luego pégalos aquí, en el mismo equipo.</p><textarea id="ak" aria-label="Repasos copiados de Anki" style="min-height:90px"></textarea><div class="acc" style="margin-top:10px"><button class="btn sec" id="akp">Guardar repasos</button></div></details><p class="es" style="margin-top:12px">Si repasas en el teléfono, sincroniza AnkiDroid o AnkiMobile con AnkiWeb y abre Anki en la PC de vez en cuando: de ahí los toma Liubliu.</p>`;
function enlaza(){const b=$("#akp");if(b)b.onclick=()=>{let x=null;try{x=JSON.parse($("#ak").value)}catch(e){}
  if(!vale(x))return aviso("Eso no parece la copia de Anki. Vuelve a usar «Copiar repasos».");if(A&&x.t<=A.t)return aviso("Ya tenía estos repasos o unos más nuevos.");pon(x);if(window.LOCAL)LOCAL.pronto(500);aviso("Listo.");pantalla()}}
function pantalla(sub){
  M.onclick=irA;if(sub==="practica"&&A)return practica();
  const dif=A?dificiles().slice(0,12):[];
  M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#mio">Volver</button></div><div class="cab"><div><h1>Tu Anki</h1><p>${A?`Mazo «${h(A.mazo)}». Datos del ${new Date(A.t).toLocaleString("es",{day:"numeric",month:"long",hour:"numeric",minute:"2-digit"})}.`:"Liubliu solo lee tu mazo. No cambia nada en Anki."}</p></div></div>
  ${A?`<div class="hoja" style="margin:0 0 26px;max-width:none"><p style="font-size:19px"><b>${A.palabras.length}</b> palabras empezadas, <b>${firmes()}</b> asentadas. ${cubre()}</p>${A.palabras.length>=4?`<div class="acc"><button class="btn" data-ir="#anki/practica">Practicar las que se te resisten</button></div>`:""}</div>
  ${dif.length?`<section class="bloq"><h2>Las que más se te resisten</h2>${dif.map(p=>`<div class="pal" style="grid-template-columns:auto 1fr">${audible(p[0])?son(audible(p[0]),"f"):`<i style="width:42px"></i>`}<div><b lang="ru">${h(p[0])}</b> <span class="es">${h(p[1])}</span></div></div>`).join("")}</section>`:""}
  ${A.dias.length?`<section class="bloq"><h2>Días en que repasaste</h2><div class="tabla"><table>${A.dias.slice(0,14).map(d=>`<tr><td>${fecha(d[0])}</td><td>${d[1]} ${d[1]===1?"repaso":"repasos"}</td><td>${d[2]<1?"menos de 1":Math.round(d[2])} min</td></tr>`).join("")}</table></div></section>`:""}
  <section class="bloq"><details><summary>Cómo se actualiza</summary>${pasos()}<div class="acc"><button class="btn sec" id="akq">Quitar Anki de este dispositivo</button></div></details></section>`:`<div class="hoja" style="margin:0;max-width:none">${pasos()}</div>`}`;
  enlaza();const q=$("#akq");if(q)q.onclick=()=>{A=null;idx=null;try{localStorage.removeItem(K)}catch(e){}pantalla();aviso("Quitado de este dispositivo. Si el complemento sigue conectado, volverá al sincronizar.")}}
const cubre=()=>{const n=D.palabras.filter(p=>sabe(p.ru)).length;return n?`De las ${D.palabras.length} palabras de Liubliu, ${n} ya las llevas en Anki, así que no te saldrán como nuevas.`:""};
const dificiles=()=>A.palabras.filter(p=>p[5]>0&&p[4]!==2).sort((a,b)=>b[5]-a[5]);
/* práctica libre: no cuenta como repaso de Anki ni lo modifica */
function practica(){
  M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#anki">Basta por ahora</button></div><div class="hoja" id="hj"></div>`;M.onclick=irA;const H=$("#hj");
  let l=dificiles().slice(0,40);if(l.length<8)l=[...l,...azar(A.palabras.filter(p=>!l.includes(p))).slice(0,20)];let cola=[];
  const va=()=>{parar();if(!cola.length)cola=azar(l);const p=cola.pop(),v=new Set([clave2(p[1])]),ops=[p[1]];
    for(const x of azar(A.palabras)){const k=clave2(x[1]);if(!v.has(k)){v.add(k);ops.push(x[1])}if(ops.length===4)break}
    const voz=audible(p[0]);
    H.innerHTML=`<div class="grp" lang="ru" style="font-size:40px">${h(p[0])}</div>${voz?`<div class="fila" style="margin:8px 0">${son(voz,"f",0)}</div>`:""}<div class="ej"></div><div class="acc" hidden><button class="btn">Seguir</button></div>`;
    opciones($(".ej",H),ops,"",ok=>{if(!ok)cola.splice(Math.max(0,cola.length-4),0,p);const d=$(".exp",H);if(d&&p[2])d.insertAdjacentHTML("beforeend",`<div class="lin" style="margin-top:10px;grid-template-columns:1fr"><div>${ru(p[2])}<div class="es">${h(p[3])}</div></div></div>`);const s=$(".acc",H);s.hidden=false;const b=$("button",s);b.onclick=va;b.focus({preventScroll:true})},"");if(voz&&activo())decir(voz,"f")};va()}
const audible=t=>{const l=t.toLowerCase();return window.LOCAL&&LOCAL.hayAudio(l)?l:vozRusa().length?t:""};
const clave2=t=>String(t).toLowerCase().replace(/\s+/g," ").trim();
return {datos,pon,sabe,panel,pantalla,vale}})();
