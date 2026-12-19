"use strict";
/* Números: se arman por piezas. De aquí salen la máquina, la práctica, las tarjetas del scroll y parte de los juegos. */
const NUMEROS=(()=>{
const uno=a=>a[Math.random()*a.length|0],ent=(a,b)=>a+(Math.random()*(b-a+1)|0);
const U=["ноль","оди́н","два","три","четы́ре","пять","шесть","семь","во́семь","де́вять","де́сять"],R11=["оди́н","две","три","четы́р","пят","шест","сем","восем","девят"],R50=["пять","шесть","семь","во́семь"];
/* cada pieza: [texto, qué significa, clase] */
function piezas(n){
  if(n===1000)return [["ты́сяча","1000","c"]];const r=[];
  if(n>=100){const c=n/100|0;n%=100;if(c===1)r.push(["сто","100","c"]);else if(c===2)r.push(["две","2","u"],["сти","× 100","c"]);else if(c<5)r.push([sinAc(U[c]),c+"","u"],["ста","× 100","c"]);else r.push([sinAc(U[c]),c+"","u"],["сот","× 100","c"]);if(!n)return r}
  if(n>10&&n<20)return [...r,[sinAc(R11[n-11]),n-10+"","u"],["на","sobre","n"],["дцать","10","d"]];
  if(n>=20){const d=n/10|0;n%=10;if(d<4)r.push([d===2?"два":"три",d+"","u"],["дцать","× 10","d"]);else if(d===4)r.push(["со́рок","40","x"]);else if(d===9)r.push(["девяно́сто","90","x"]);else r.push([sinAc(R50[d-5]),d+"","u"],["десят","× 10","d"]);if(!n)return r}
  return [...r,[U[n],n+"","u"]]}
/* audio: los de hasta 100 están grabados enteros; los grandes suenan en dos partes */
function clips(n){const N=D.numeros;if(n===1000)return [N.mil];if(n<=100)return [N.n[n]];const c=n/100|0,r=n%100,a=c===1?N.n[100]:N.cien[c-2];return r?[a,N.n[r]]:[a]}
const texto=n=>clips(n).map(c=>c.ru).join(" ");
const voz=n=>todo(clips(n));
const bloques=(n,es=1)=>`<div class="pz" lang="ru">${piezas(n).map(p=>`<span class="p-${p[2]}"><b>${ver(p[0])}</b>${es?`<i>${p[1]}</i>`:""}</span>`).join("")}</div>`;
function regla(n){
  if(n===1000)return "ты́сяча es una palabra suelta.";if(n===0||n<=10)return "De las diez que se aprenden tal cual.";const r=n%100,c=n>=100?(n<200?"сто es 100. ":"Primero los cientos. "):"";if(!r)return c||"сто es 100.";
  if(r<=10)return c+"Luego, la unidad, sin «y».";if(r<20)return c+"-надцать es «sobre diez»: "+(r-10)+" sobre diez.";
  const d=r/10|0,x=d===4?"со́рок es rebelde: no sigue la fórmula.":d===9?"девяно́сто es rebelde: no sigue la fórmula.":d<4?"-дцать, sin на, son dieces sueltos.":"-десят son dieces: "+d+" dieces.";return c+x+(r%10?" Después, la unidad, sin «y».":"")}
/* lo que más se falla sale más */
const est=()=>mem.get("numeros",{}),nota=(n,ok)=>{const e=est(),k=n>100?"g"+(n/100|0):n,a=e[k]||[0,0];a[ok?0:1]++;e[k]=a;mem.set("numeros",e)};
const sabido=n=>{const a=est()[n];return a&&a[0]>=2&&a[0]>a[1]*2};
let ultimos=[];
function elige(a,b){const e=est();let m=null,mp=-1;for(let i=0;i<12;i++){const n=b>100&&Math.random()<.25?ent(Math.ceil(a/100),b/100|0)*100:ent(a,b);if(ultimos.includes(n)&&b-a>6)continue;const k=e[n>100?"g"+(n/100|0):n]||[0,0],p=Math.random()*(1+Math.max(0,k[1]*1.5-k[0]*.4+1));if(p>mp){mp=p;m=n}}m??=ent(a,b);ultimos.push(m);if(ultimos.length>6)ultimos.shift();return m}
/* números que se confunden de verdad con n: 15 y 50, 28 y 82, 12 y 20… */
function parecidos(n,k=3,max=n>100?999:100){
  const s=new Set(),c=n-n%100,r=n%100,d=r/10|0,u=r%10,mete=x=>{if(x!==n&&x>=0&&x<=max)s.add(x)};
  if(r>10&&r<20)mete(c+(r-10)*10);if(d>1&&!u){mete(c+10+d);if(n<100)mete(d*100)}if(r>20&&u&&u!==d)mete(c+u*10+d);if(r>20&&u){mete(c+10+u);mete(c+u)}if(c){mete(r);mete((c/100%9+1)*100+r)}
  const cerca=azar([n+10,n-10,n+1,n-1,n+20,n-20,n+2,n-2,n+3]);const l=azar([...s]).slice(0,k);for(const x of cerca){if(l.length>=k)break;if(x!==n&&x>=0&&x<=max&&!l.includes(x))l.push(x)}while(l.length<k){const x=ent(0,max);if(x!==n&&!l.includes(x))l.push(x)}return l}
const solo_=n=>n+" es "+texto(n)+".";

/* ---------- armar un número pieza a pieza ---------- */
const POZO=["на","дцать","десят","сот","со́рок","девяно́сто","сто","ста","сти"];
function arma(el,n,al,{extra=4,audio=false}={}){
  const ps=piezas(n).map(p=>p[0]),otras=[...POZO,...["пять","пят","шесть","шест","две","два","три","семь","сем","четы́ре","во́семь"]];
  const cf=ps.flatMap(p=>({дцать:["десят","на"],десят:["дцать","на"],сот:["десят","ста"],"со́рок":["четы́ре","десят"],"девяно́сто":["де́вять","десят"],на:["десят"],сто:["сот"],ста:["сот"],сти:["ста"],пят:["пять"],пять:["пят"],шест:["шесть"],шесть:["шест"],две:["два"],два:["две"]})[p]||[]).filter(x=>!ps.includes(x));
  const mas=[...new Set([...azar(cf),...azar(otras.filter(x=>!ps.includes(x)))])].slice(0,extra),f=azar([...ps,...mas]);let i=0,fallos=0;
  el.innerHTML=`<div class="pz armar" lang="ru">${ps.map(()=>`<span class="vacia"><b>&nbsp;</b></span>`).join("")}</div><div class="pozo" lang="ru">${f.map(t=>`<button data-t="${h(t)}">${ver(t)}</button>`).join("")}</div><p class="es pista_" role="status"></p>`;
  const H=el.querySelectorAll(".armar span"),P=$(".pista_",el),info=piezas(n);
  const dime=(t,q)=>{const r=n%100;if(ps[i]==="на")return "Es del 11 al 19: falta «sobre», на.";if(ps[i]==="дцать"&&r<20)return "«Sobre diez» acaba en -дцать.";if(ps[i]==="дцать")return "Con 20 y 30, los dieces son -дцать.";if(ps[i]==="десят")return "Del 50 al 80, los dieces son -десят.";if(/со́р|девян/.test(ps[i]))return "Esta decena es rebelde: tiene palabra propia.";if(/^с(то|та|ти|от)$/.test(ps[i]))return "Aquí van los cientos: 100 сто, 200 -сти, 300 y 400 -ста, desde 500 -сот.";if(sinAc(t).slice(0,3)===sinAc(ps[i]).slice(0,3))return r>10&&r<20&&i===ps.length-3?"Del 11 al 19 se usa la forma corta, sin la última letra. En 12, две.":"Casi: aquí va la forma completa, "+ps[i]+".";return "Busca la pieza que vale "+q[1].replace("× ","")+"."};
  $(".pozo",el).onclick=e=>{const b=e.target.closest("button");if(!b||b.disabled||i>=ps.length)return;
    if(b.dataset.t!==ps[i]){fallos++;b.classList.remove("agita");void b.offsetWidth;b.classList.add("agita");P.innerHTML=ver(dime(b.dataset.t,info[i]));return}
    P.textContent="";b.disabled=true;H[i].className="p-"+info[i][2];H[i].innerHTML=`<b>${ver(ps[i])}</b><i>${info[i][1]}</i>`;i++;
    if(i===ps.length){$(".pozo",el).hidden=true;nota(n,!fallos);voz(n);al(!fallos)}}}

/* ---------- un ejercicio suelto ---------- */
let clase=ent(0,3);
function reto(el,[a,b],al,tipo){
  const n=elige(a,b);tipo??=["oye","lee","arma","escribe"][clase++%4];if(tipo==="arma"&&n<=10)tipo="oye";const ops=()=>[n,...parecidos(n,3,Math.max(b,20))];
  const fin=ok=>{nota(n,ok);al(ok,n)},exp=()=>regla(n);
  if(tipo==="oye"){el.innerHTML=`<p class="es">¿Qué número oyes?</p><div class="fila" style="margin:10px 0"><button class="son" data-voz aria-label="Escuchar">${ICO.son}</button></div><div class="ej gordos"></div>`;opciones($(".ej",el),ops().map(String),"",ok=>{$(".exp",el).insertAdjacentHTML("beforeend",bloques(n)+`<div>${ver(exp())}</div>`);fin(ok)},"")}
  if(tipo==="lee"){el.innerHTML=`<p class="es">¿Cómo se dice?</p><div class="gran">${n}</div><div class="ej"></div>`;opciones($(".ej",el),ops().map(texto),"",ok=>{$(".exp",el).insertAdjacentHTML("beforeend",bloques(n)+`<div>${ver(exp())}</div>`);voz(n);fin(ok)},"")}
  if(tipo==="arma"){el.innerHTML=`<p class="es">Ármalo</p><div class="gran">${n}</div><div class="ej"></div>`;arma($(".ej",el),n,ok=>{$(".pista_",el).innerHTML=ver(exp());al(ok,n)})}
  if(tipo==="escribe"){el.innerHTML=`<p class="es">Escribe en cifras lo que oyes</p><div class="fila" style="margin:10px 0"><button class="son" data-voz aria-label="Escuchar">${ICO.son}</button></div><form class="fila"><input class="cor" inputmode="numeric" maxlength="4" autocomplete="off" aria-label="Número" style="font-size:28px;width:130px"><button class="btn">Comprobar</button></form>`;
    $("form",el).onsubmit=e=>{e.preventDefault();const i=$("input",el),v=i.value.trim();if(!/^\d+$/.test(v)||i.disabled)return;i.disabled=true;$("form .btn",el).remove();const ok=+v===n;el.insertAdjacentHTML("beforeend",`<div class="exp" role="status"><b>${ok?"Eso es":"Casi: es "+n}</b>${bloques(n)}<div>${ver(exp())}${ok||+v>1000?"":" "+ver("Lo que escribiste, "+v+", es "+texto(+v)+".")}</div></div>`);fin(ok)}}
  const s=$("[data-voz]",el);if(s)s.onclick=()=>voz(n);return {n,suena:!!s}}

/* ---------- pantalla ---------- */
const RAN={a:["Del 0 al 10",0,10],b:["Del 11 al 19",11,19],c:["Del 20 al 99",20,99],d:["Cientos",100,999]};
function pantalla(sub){
  M.onclick=irA;if(RAN[sub])return practica(sub);let n=mem.get("nmaq",28);const pg=D.gramatica.find(g=>g.id==="numeros");const sig=pg.partes.findIndex((p,i)=>!S.escenas.includes("g/numeros/"+(i+1)));
  M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#camino">Volver</button></div><div class="cab"><div><h1>Números</h1><p>Aprendes diez y dos rebeldes. Todos los demás se arman por piezas.</p></div><button class="btn" data-ir="#gramatica/numeros/${sig<0?1:sig+1}">${sig<0?"Repasar los trucos":sig?"Seguir con los trucos":"Empezar por los trucos"}</button></div>
  <section class="hoja nmaq"><h2>La máquina</h2><p class="es">Pon cualquier número hasta 1000 y mira de qué está hecho.</p><div class="nsel"><button data-mas="-1" aria-label="Uno menos">−</button><input inputmode="numeric" maxlength="4" aria-label="Número" autocomplete="off"><button data-mas="1" aria-label="Uno más">+</button><button class="btn sec" data-azar>Al azar</button></div><div id="nm"></div></section>
  <section class="bloq"><h2>Practicar</h2><p style="margin-bottom:12px">Mezcla oír, leer, armar y escribir. Para cuando quieras. Lo que fallas vuelve a salir más.</p><div class="pors">${Object.entries(RAN).map(([k,r])=>`<button class="por" data-ir="#numeros/${k}">${r[0]}</button>`).join("")}</div></section>
  <section class="bloq"><h2>Del 0 al 100</h2><p style="margin-bottom:12px">Toca uno para oírlo. Se encienden los que ya te salen.</p><div class="cien">${D.numeros.n.map((x,i)=>`<button data-n="${i}" class="${sabido(i)?"luz":""} ${i===40||i===90?"reb":""}">${i}</button>`).join("")}</div></section>
  <section class="bloq"><h2>Jugando</h2><div class="pors">${["fabrica","radio","subasta","tienda"].map(k=>JUEGOS.LISTA.find(x=>x.id===k)).map(x=>`<button class="por" data-ir="#jugar/${x.id}">${x.t}</button>`).join("")}<a class="por pdf" href="./pdf/gramatica-numeros.pdf" target="_blank" rel="noopener">Los trucos en PDF</a></div></section>`;
  const I=$(".nsel input"),pin=(v,s=1)=>{n=Math.max(0,Math.min(1000,v));I.value=n;mem.set("nmaq",n);$("#nm").innerHTML=`<div class="fila" style="margin-top:14px"><button class="son" data-son aria-label="Escuchar">${ICO.son}</button><div class="ntx">${clips(n).map(c=>ru(c.ru)).join(" ")}</div></div>${bloques(n)}<p>${ver(regla(n))}</p>`;if(s)voz(n)};pin(n,0);
  I.onfocus=()=>I.select();I.oninput=()=>{if(/^\d{1,4}$/.test(I.value)&&+I.value<=1000){const v=+I.value;n=v;mem.set("nmaq",n);$("#nm").innerHTML=`<div class="fila" style="margin-top:14px"><button class="son" data-son aria-label="Escuchar">${ICO.son}</button><div class="ntx">${clips(n).map(c=>ru(c.ru)).join(" ")}</div></div>${bloques(n)}<p>${ver(regla(n))}</p>`}};I.onkeydown=e=>{if(e.key==="Enter"){I.blur();voz(n)}};
  M.onclick=e=>{const m=e.target.closest("[data-mas]"),c=e.target.closest("[data-n]");if(m)return pin(n+ +m.dataset.mas);if(e.target.closest("[data-azar]"))return pin(ent(11,uno([99,99,999])));if(e.target.closest("[data-son]"))return voz(n);if(c){pin(+c.dataset.n);$(".nmaq").scrollIntoView({block:"nearest",behavior:"smooth"});return}irA(e)}}
function practica(k){
  const [t,a,b]=RAN[k];M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#numeros">Basta por ahora</button><span class="es">${t}</span></div><div class="hoja" id="hj"></div>`;const H=$("#hj");
  const va=()=>{parar();H.innerHTML=`<div class="uno"></div><div class="acc" hidden><button class="btn">Seguir</button></div>`;const r=reto($(".uno",H),[a,b],()=>{const s=$(".acc",H);s.hidden=false;$("button",s).focus({preventScroll:true});s.scrollIntoView({block:"nearest"})});$(".acc button",H).onclick=va;if(r.suena&&activo())voz(r.n)};va()}
/* ---------- tarjeta del scroll ---------- */
function carta(c){const e=est(),vis=Object.keys(e).length,[a,b]=uno(vis<12?[[0,10],[11,19],[11,19],[20,60]]:[[11,19],[20,99],[20,99],[20,99],[100,999]]);c.innerHTML="<div></div>";const r=reto(c.firstChild,[a,b],()=>{},uno(["oye","lee","arma","arma"]));return r.suena?()=>voz(r.n):null}
return {piezas,clips,texto,voz,bloques,regla,elige,parecidos,arma,reto,nota,pantalla,carta}})();
