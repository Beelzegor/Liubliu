/* Páginas y contenido: primero internet, si falla lo guardado. Audio y fuentes: primero lo guardado. */
const C="ruso-app",F="ruso-fijo";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil((async()=>{
  const l=await(await fetch("./archivos.json",{cache:"no-store"})).json();
  await(await caches.open(C)).addAll(l.app.map(u=>new Request(u,{cache:"reload"})));
  const f=await caches.open(F);const falta=[];for(const u of l.fijo)if(!await f.match(u))falta.push(u);
  for(let i=0;i<falta.length;i+=12)await Promise.allSettled(falta.slice(i,i+12).map(u=>f.add(u)))})())});
self.addEventListener("activate",e=>e.waitUntil(clients.claim()));
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin||!u.href.startsWith(registration.scope)||u.pathname.endsWith("/version.json")&&u.search)return;
  const fijo=/\.(mp3|woff2|png)$/.test(u.pathname);
  e.respondWith((async()=>{const c=await caches.open(fijo?F:C);if(fijo){const g=await c.match(e.request);if(g)return g}
    try{const r=await fetch(e.request,fijo?{}:{cache:"no-cache"});if(r.ok)c.put(e.request,r.clone());return r}catch(x){const g=await c.match(e.request,{ignoreSearch:true})||(e.request.mode==="navigate"&&await c.match("./"));if(g)return g;throw x}})())});
