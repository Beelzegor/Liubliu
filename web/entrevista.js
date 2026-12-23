"use strict";
/* La entrevista: Tetera pregunta en voz alta y se contesta hablando. Las grabaciones no se guardan: viven en memoria hasta salir. */
const ENTREVISTA=(()=>{
let hilo=[],tema=null,g=null,turno=0,salio=new Set();
const plato=()=>`<svg class="plato" viewBox="0 0 400 150" role="img" aria-label="El gato Tetera en un estudio, con un micrófono"><rect width="400" height="150" fill="#182a40"/><rect x="24" y="18" width="112" height="78" rx="4" fill="#2f4f74"/><path d="M24 96V74l16-14 14 10 18-26 16 20 14-12 34 28v16z" fill="#1f3a5a"/><circle cx="112" cy="36" r="8" fill="#fbe2ac"/>${JUEGOS.gato(212,92,2.1)}<path d="M168 150V104" stroke="#8fa3ad" stroke-width="5"/><rect x="157" y="72" width="22" height="36" rx="11" fill="#c3d0d4"/><path d="M157 86h22M157 95h22" stroke="#4c656e" stroke-width="2"/><rect y="124" width="400" height="26" fill="#7a4f33"/><rect y="124" width="400" height="5" fill="#96684a"/><g class="aire"><rect x="280" y="22" width="98" height="32" rx="4"/><text x="329" y="44" text-anchor="middle">ЭФИР</text></g><path d="M318 124l4-26h26l4 26z" fill="#a9264a"/><path d="M352 104q14 0 10 14h-9" fill="none" stroke="#a9264a" stroke-width="4"/></svg>`;
const aire=x=>{const s=$(".plato");if(s)s.classList.toggle("on",x)},clave=q=>"entrevista:"+q.id;
function corta(){if(g){g.tira=true;try{g.r.stop()}catch(e){}g.st.getTracks().forEach(t=>t.stop());clearTimeout(g.tm);g=null}aire(false)}
function limpia(){corta();turno++;hilo.forEach(x=>x.url&&URL.revokeObjectURL(x.url));hilo=[];tema=null;salio.clear()}
function elige(n){
  const vis=mem.get("entv",[]),l=D.entrevista.preguntas.filter(q=>(tema==="todo"||q.tema===tema)&&(!window.LOCAL||LOCAL.hay(sinAc(q.ru),q.v)));
  /* del nivel elegido; de vez en cuando una más fácil para respirar; si se acaban, del nivel más cercano */
  const orden=n>1&&Math.random()<.2?[n-1,n]:[n,n+1,n-1,n+2,n-2];let r=[];
  for(const k of [...orden,1,2,3]){r=l.filter(q=>q.n===k&&!salio.has(q.id));if(r.length)break}
  if(!r.length){l.forEach(q=>salio.delete(q.id));r=l.filter(q=>q.n===n);if(!r.length)r=l}
  const nue=r.filter(q=>!vis.includes(q.id)),q=nue.length?azar(nue)[0]:r.sort((a,b)=>vis.indexOf(a.id)-vis.indexOf(b.id))[0];
  salio.add(q.id);mem.set("entv",[...vis.filter(i=>i!==q.id),q.id].slice(-80));return q}
function va(J){
  corta();turno++;limpiar.push(limpia);const H=$(".jg"),O=$(".jo");if(!$(".plato",H))O.insertAdjacentHTML("beforebegin",plato());
  if(tema)return pregunta(J,elige(J.n),[]);
  const T=D.entrevista.temas;
  O.innerHTML=`<p>Tetera te pregunta en ruso y tú contestas <b>hablando</b>. Puedes pedir ayuda, repetir o cambiar de pregunta cuando quieras.</p>`;
  J.T.innerHTML=`<h2 style="margin:18px 0 10px">¿De qué quieres hablar?</h2><div class="pors"><button class="por luz" data-t="todo">De todo un poco</button>${Object.entries(T).map(([k,t])=>`<button class="por" data-t="${k}">${h(t)}</button>`).join("")}</div><p class="es" style="margin-top:18px">${VOZIA.lista()?"Cada respuesta se envía a Google con tu clave, para decirte qué se entendió y cómo mejorarla. Con la clave gratuita, Google puede usarla para mejorar sus productos: no cuentes nada privado. La app no guarda las grabaciones.":`Sin conexión con la IA puedes grabarte, oírte y comparar con un ejemplo. Si quieres que además te corrija, <a href="#llamar/ira">conéctala aquí</a>. Las grabaciones no se guardan.`}</p>`;
  J.T.onclick=e=>{const b=e.target.closest("[data-t]");if(!b)return;tema=b.dataset.t;pregunta(J,elige(J.n),[D.entrevista.hola])}}
function pregunta(J,q,antes){
  corta();const yo=++turno,vivo=()=>J.vivo()&&yo===turno,suya=S.escritos[clave(q)]||"",din=q.din;J.di("");J.T.onclick=null;
  /* las repreguntas las escribe la IA y no tienen audio grabado: van por escrito y, si el aparato tiene voz rusa, también suenan */
  J.oye([...antes,q],din?"Te repregunta:":"Tetera pregunta:",{leer:J.n===1||!!din,voz:!din||vozRusa().length>0});
  if(din&&!vozRusa().length)$(".jo").querySelectorAll(".son").forEach(b=>b.hidden=true);
  J.T.innerHTML=`<div class="acc ent"><button class="btn" data-g>Responder</button><button class="btn sec" data-otra>Otra pregunta</button></div>${q.ini?`<details class="ay"><summary>¿Cómo empiezo?</summary><p class="grp" style="font-size:26px;margin:8px 0">${ru(q.ini)}</p>${q.ayuda.map(a=>`<div>${ru(a.p)} <span class="es">${h(a.es)}</span></div>`).join("")}</details>`:""}${suya?`<details><summary>Mi respuesta guardada</summary><p style="font-size:19px">${ru(suya)}</p></details>`:""}${q.ej?`<details class="ejm"><summary>Ver un ejemplo</summary>${muestra(q)}</details>`:""}${hilo.length?`<div class="acc"><button class="btn sec" data-fin>Terminar la entrevista</button></div>`:""}`;
  J.T.onclick=e=>{if(e.target.closest("[data-g]"))return graba(J,q,vivo);if(e.target.closest("[data-otra]"))return pregunta(J,elige(J.n),[D.entrevista.otra]);if(e.target.closest("[data-fin]"))fin(J)}}
const muestra=q=>`<div class="fila" style="margin:8px 0">${son(q.ej.ru,q.ej.v,0)}${lento(q.ej.ru,q.ej.v)}</div><div style="font-size:19px">${ru(q.ej.ru)}</div><div class="es">${h(q.ej.es)}</div>`;
async function graba(J,q,vivo){
  const b=$("[data-g]",J.T);if(g){if(g.r.state==="recording")g.r.stop();return}if(b.disabled)return;
  parar();b.disabled=true;let st;
  try{st=await navigator.mediaDevices.getUserMedia({audio:true})}catch(e){b.disabled=false;aviso("No pude usar el micrófono. Revisa el permiso en el navegador.");return}
  if(!vivo()){st.getTracks().forEach(t=>t.stop());return}
  let r;try{r=new MediaRecorder(st)}catch(e){st.getTracks().forEach(t=>t.stop());b.disabled=false;aviso("Este navegador no permite grabar.");return}
  const p=[],yo=g={r,st,tira:false};r.ondataavailable=e=>{if(e.data.size)p.push(e.data)};
  r.onstop=()=>{clearTimeout(yo.tm);st.getTracks().forEach(t=>t.stop());if(g===yo)g=null;aire(false);if(yo.tira||!vivo())return;if(!p.length){b.disabled=false;b.textContent="Responder";aviso("No se grabó nada. Prueba otra vez.");return}
    const bl=new Blob(p,{type:p[0].type}),x={q,url:URL.createObjectURL(bl)};hilo.push(x);juzga(J,x,bl,vivo)};
  r.start();yo.tm=setTimeout(()=>{if(r.state==="recording"){r.stop();aviso("Paré la grabación a los dos minutos.")}},12e4);
  b.disabled=false;b.textContent="Ya terminé";$("[data-otra]",J.T).hidden=true;aire(true);J.di("")}
async function juzga(J,x,bl,vivo){
  const q=x.q,ia=VOZIA.lista()&&navigator.onLine!==false;
  J.T.innerHTML=`<p class="es">Tu respuesta</p><audio controls src="${x.url}" style="width:100%"></audio><div class="inf" role="status">${ia?'<p style="margin-top:12px" class="es">Escuchando lo que dijiste…</p>':""}</div><div class="acc"><button class="btn" data-sig>Siguiente pregunta</button><button class="btn sec" data-rep>Contestar otra vez</button><button class="btn sec" data-fin>Terminar la entrevista</button></div>`;
  const I=$(".inf",J.T),ejemplo=(ab)=>q.ej?`<details ${ab?"open":""}><summary>Un ejemplo para comparar</summary>${muestra(q)}</details>`:"";
  J.T.onclick=e=>{if(e.target.closest("[data-sig]"))return pregunta(J,elige(J.n),azar(D.entrevista.sigue.filter(c=>!window.LOCAL||LOCAL.hay(sinAc(c.ru),"f"))).slice(0,1));
    if(e.target.closest("[data-rep]")){const i=hilo.indexOf(x);if(i>=0)hilo.splice(i,1);URL.revokeObjectURL(x.url);x.fuera=true;return pregunta(J,q,[])}
    if(e.target.closest("[data-fin]"))return fin(J);
    if(e.target.closest("[data-mas]"))return pregunta(J,{id:q.id+"+",din:1,ru:x.r.repregunta.ru,es:x.r.repregunta.es,v:"f",ayuda:[]},[]);
    const gu=e.target.closest("[data-gu]");if(gu){S.escritos[clave(q)]=x.r.version;manda("/api/escrito",{id:clave(q),texto:x.r.version});gu.textContent="Guardada";gu.disabled=true}};
  if(!ia){I.innerHTML=`<p style="margin-top:12px">Óyete y compárate: ¿contestaste lo que preguntaba?, ¿se oyen las sílabas fuertes?</p>${ejemplo(1)}`;return}
  try{const r=await VOZIA.escucha(bl,q);x.r=r;if(x.fuera||!vivo()||!I.isConnected)return;
    if(!r.oido.trim()){hilo.splice(hilo.indexOf(x),1);I.innerHTML=`<div class="exp"><b>No oí ninguna respuesta</b>Prueba más cerca del micrófono, o en un sitio con menos ruido.</div>`;return}
    I.innerHTML=`<p class="es" style="margin-top:12px">Se entendió</p><p style="font-size:19px">${ru(r.oido)}</p><div class="exp"><b>${h(r.entiende)}</b>${r.version&&norma(r.version)!==norma(r.oido)?`<div class="es" style="color:inherit;margin-top:8px">Así suena mejor:</div><div style="font-size:19px">${ru(r.version)}</div>`:""}${(r.errores||[]).slice(0,2).map(e=>`<div style="margin-top:8px"><s lang="ru">${ver(e.dijiste)}</s> → <span lang="ru" style="font-weight:700">${ver(e.mejor)}</span><br>${ver(e.porque)}</div>`).join("")}</div><div class="acc">${r.repregunta?.ru?`<button class="btn sec" data-mas>Que me repregunte</button>`:""}${r.version&&!q.din?`<button class="btn sec" data-gu>Guardar mi respuesta</button>`:""}</div>${ejemplo(0)}<p class="es" style="margin-top:12px">Lo dice una IA y a veces se equivoca.</p>`;
  }catch(e){if(I.isConnected&&vivo())I.innerHTML=`<p style="margin-top:12px">No pude revisar esta respuesta. ${h(e.message)}</p>${ejemplo(1)}`}}
function fin(J){
  corta();turno++;$(".jo").innerHTML="";J.di("");const l=hilo;if(activo())decir(D.entrevista.chao.ru,"f");
  J.T.innerHTML=l.length?`<h2>Tu entrevista</h2><p class="es" style="margin:6px 0 12px">Se borra al salir. Lo que guardaste con el botón te espera en su pregunta.</p>${l.map(x=>`<div style="padding:13px 0;border-bottom:1px solid var(--linea)"><div><b>${ru(x.q.ru)}</b></div><div class="es">${h(x.q.es)}</div>${x.r?.version?`<p style="font-size:19px;margin:8px 0">${ru(x.r.version)}</p>`:""}<audio controls src="${x.url}" style="width:100%;margin-top:6px"></audio></div>`).join("")}<div class="acc"><button class="btn" data-nu>Otra entrevista</button><button class="btn sec" data-ir="#jugar">Volver a los juegos</button></div>`:`<div class="acc"><button class="btn" data-nu>Empezar otra</button><button class="btn sec" data-ir="#jugar">Volver a los juegos</button></div>`;
  J.T.onclick=e=>{if(e.target.closest("[data-nu]")){parar();limpia();$(".jo").innerHTML="";va(J)}};scrollTo(0,0)}
return {va}})();
