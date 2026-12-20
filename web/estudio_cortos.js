"use strict";
/* Estudio de cortos: decorados, personajes, objetos y rótulos que se combinan desde el guion (fuente/cortos2.py). */
window.ESTUDIOC=(X)=>{
const {K,lim,mez,sua,sale,reb,TAU,parpadeo}=X;
let claro=false;const COL={v:K.va,t:K.esta,r:"#ff9db0",g:"#9fb5bf",b:"#9cc4ff",n:K.tinta},B=K.crema;
/* "Мне [нра́вится:v] ко́фе" -> trozos con color */
const marca=(s,base=B)=>{const r=[];let m,i=0;const e=/\[([^\]]+):([a-z])\]/g;while(m=e.exec(s)){if(m.index>i)r.push([s.slice(i,m.index),base]);r.push([m[1],COL[m[2]]]);i=m.index+m[0].length}if(i<s.length)r.push([s.slice(i),base]);return r};

/* ---------- personajes ---------- */
const ESP={
 gato:{a:"#39444c",b:"#4d5b64",pa:"#2c363d",ojo:K.va,ni:"#12191d",ore:"pico",ro:K.rosa},
 gata:{a:"#e8935a",b:"#f9dcc0",pa:"#cf7a43",ojo:"#8fd694",ni:"#12191d",ore:"pico",ro:K.rosa,lazo:"#c4264d"},
 perro:{a:"#b07a4b",b:"#f1dcc2",pa:"#94633a",ojo:"#fff",ni:"#2a1b12",ore:"caida",ro:"#3a2a22",hoc:1},
 oso:{a:"#7b5236",b:"#c79d76",pa:"#65422b",ojo:"#fff",ni:"#23150c",ore:"bola",ro:"#2b1a10",hoc:1},
 raton:{a:"#aeb9c0",b:"#e6ecef",pa:"#95a2aa",ojo:"#fff",ni:"#1b2226",ore:"orejon",ro:"#f0a3ae"}};
function cara(G,P,{ojo=1,mira=0,boca=0,oreja=0,emo=""}={}){
  const s1=[-1,1];
  if(P.ore==="pico")for(const s of s1){G.poli([[s*40,-18],[s*46+oreja*3,-66],[s*10,-42]],P.a);G.poli([[s*35,-30],[s*39+oreja*3,-54],[s*19,-42]],P.ro)}
  if(P.ore==="bola")for(const s of s1){G.elip(s*34,-44,17,17,P.a);G.elip(s*34,-44,9,9,P.b)}
  if(P.ore==="orejon")for(const s of s1){G.elip(s*40,-50,27,27,P.a);G.elip(s*40,-50,18,18,P.ro)}
  G.elip(0,-10,48,40,P.a);if(P.ore==="caida")for(const s of s1)G.elip(s*45,-8,14,31,P.pa,s*-.22);
  G.elip(0,7,P.hoc?28:25,P.hoc?20:17,P.b);
  for(const s of s1){if(ojo<.12||emo==="feliz"){G.traza(emo==="feliz"?`M${s*20-10} -9q10 -12 20 0`:`M${s*20-9} -13q9 7 18 0`,P.ojo==="#fff"?P.ni:P.ojo,3.8);continue}
    G.con(s*20,-14,()=>{G.elip(0,0,11.5,12.5,P.ojo);P.ojo==="#fff"?G.elip(mira*4,0,6,7,P.ni):G.elip(mira*4.5,0,4.6,9.5,P.ni);G.elip(mira*4.5+2,-4,2.2,2.6,"#fff")},{sy:ojo})}
  if(emo==="triste")for(const s of s1)G.traza(`M${s*32} -30l${-s*18} -8`,P.ni,3.4);if(emo==="enojo")for(const s of s1)G.traza(`M${s*32} -36l${-s*20} 9`,P.ni,4);
  if(P.hoc)G.elip(0,-1,9,6.500,P.ro);else G.poli([[-5,-1],[5,-1],[0,5]],P.ro);
  if(boca>.12){G.elip(0,14,7+boca*3,2+boca*9,"#5a1f2b");G.elip(0,16+boca*4,4.5,boca*4,"#e7768f")}else G.traza(emo==="triste"?"M-9 15q9-8 18 0":"M0 5v4q-5 6-10 2M0 9q5 6 10 2",P.a==="#39444c"?"#1d262c":"#3a2a22",2.4);
  if(P.ore==="pico"||P.ore==="orejon")G.traza("M-28 4l-26-5M-28 9l-25 5M28 4l26-5M28 9l25 5",P.ore==="pico"&&P.a==="#39444c"?"#aab6bb":"#8a6a58",1.6);
  if(P.lazo)G.con(34,-46,()=>{G.poli([[0,0],[-19,-12],[-19,12]],P.lazo);G.poli([[0,0],[19,-12],[19,12]],P.lazo);G.elip(0,0,6,6,"#e7768f")},{r:.3,s:.9})}
function colaD(G,P,x,y,f){if(P.ore==="bola")return G.elip(x+12,y-12,11,11,P.a);if(P.ore==="orejon")return G.traza(`M${x} ${y}q40 8 44-24q2-18 16-${18+Math.sin(f)*5}`,P.ro,5);if(P.ore==="caida")return G.con(x,y-6,()=>G.traza("M0 0q30-8 34-40",P.a,14),{r:Math.sin(f*5)*.25});G.traza(`M${x} ${y}q46-4 44-44q0-22 ${18+Math.sin(f)*12}-${30-Math.cos(f)*4}`,P.a,15)}
function sienta(G,P,x,y,t,o){const r=Math.sin(t*2.1+x)*.012,ap=o.ap??1;G.con(x,y,()=>{G.elip(0,2,66,9,"#0002");colaD(G,P,34,-18,t*1.7);G.forma("M-46 0Q-56-72-26-108L26-108Q56-72 46 0Z",P.a);G.forma("M-22-6Q-30-64 0-94Q30-64 22-6Z",P.b);if(o.brazo)G.con(34,-82,()=>G.rect(-8,-2,16,50,P.pa,8),{r:-1.9+Math.sin(t*9)*.28});G.elip(-21,-5,20,10,P.a);G.elip(21,-5,20,10,P.a);G.traza("M-26-4v5M-17-4v5M17-4v5M26-4v5",P.pa,2);G.con(0,-128,()=>cara(G,P,o),{r:o.lad||Math.sin(t*1.1+x)*.03})},{sx:o.s*(o.dir||1)*(1+(1-ap)*.35),sy:o.s*ap*(1+r)})}
function anda(G,P,x,y,t,o){const paso=o.paso;G.con(x,y,()=>{const b=Math.abs(Math.sin(paso))*4;G.elip(0,2,70,8,"#0002");G.con(0,-b,()=>{G.con(-54,-62,()=>{if(P.ore==="pico")G.traza(`M2 0q-34-6-38-44q-2-20-16-${24+Math.sin(t*5)*6}`,P.a,14);else if(P.ore==="caida")G.con(0,0,()=>G.traza("M0 0q-26-8-30-38",P.a,13),{r:Math.sin(t*14)*.2});else if(P.ore==="orejon")G.traza("M0 8q-40 10-52-16",P.ro,5);else G.elip(-6,-6,11,11,P.a)});
  [[-40,0],[-22,Math.PI],[28,Math.PI],[46,0]].forEach(([px,f],i)=>G.con(px,-42,()=>{G.rect(-8,-6,16,46+b*.5,i%2?P.a:P.pa,8);G.elip(4,40,11,7,i%2?P.a:P.pa)},{r:Math.sin(paso+f)*.5}));
  G.rect(-62,-84,124,50,P.a,25);G.rect(-40,-50,82,16,P.b,8);if(o.mochila){G.rect(-38,-112,46,44,K.rojo,10);G.rect(-31,-98,32,18,"#e7768f",5);G.traza("M4-96q20 8 18 32",K.rojo,6)}G.con(66,-98,()=>cara(G,P,{...o,mira:.7}),{s:.86})})},{sx:o.s*(o.dir||1),sy:o.s})}
function duerme(G,P,x,y,t,o){const r=Math.sin(t*1.6)*.025;G.con(x,y,()=>{G.elip(0,6,132,20,"#8d3350");G.elip(0,3,116,15,"#b3546a");G.con(0,0,()=>{G.forma("M-84 0Q-92-66-20-72Q70-76 84-24Q88 0 70 0Z",P.a)},{sy:1+r});G.traza("M76-10q22 12-24 14l-60 0",P.a,15);G.con(-52,-30,()=>cara(G,P,{ojo:0}),{s:.84,r:-.1})},{s:o.s});for(let i=0;i<3;i++){const q=(t*.42+i/3)%1;G.renglon([["z","#eaf4f2"]],x-20*o.s+q*44,y-90*o.s-q*90,22+q*26,{a:Math.sin(q*Math.PI)})}}

/* ---------- objetos: centrados en 0,0, unos 100 de lado ---------- */
const corazon=(G,c)=>G.forma("M0 34C-60-6-42-44-18-40Q-4-38 0-22Q4-38 18-40C42-44 60-6 0 34Z",c);
const O={
 cafe(G,t){G.traza("M34-10q26 0 22 22q-4 18-28 14","#fff",9);G.forma("M-42-24H42Q42 44 14 46H-14Q-42 44-42-24Z","#fff");G.elip(0,-24,42,10,"#e3dccb");G.elip(0,-23,35,7,"#5b3420");for(const i of [-14,8]){const q=t*1.6+i;G.traza(`M${i}-42q${Math.sin(q)*9}-12 0-24t0-20`,"#ffffff88",5)}},
 rublo(G){G.elip(0,0,40,40,"#b58a2a");G.elip(0,-2,36,36,"#f1c84b");G.renglon([["₽","#7a5a12"]],0,19,52,{w:800})},
 pez(G,t){const m=Math.sin((t||0)*5)*4;G.poli([[34,0],[64,-24+m],[64,24+m]],"#4b91b0");G.elip(-4,0,46,25,"#62abc9");G.elip(-8,7,36,14,"#a7d6e6");G.elip(-32,-6,6,6,"#fff");G.elip(-33,-6,3,3,"#12191d");G.traza("M-12-12q8 12 0 24M6-14q8 14 0 28","#4b91b0",3)},
 espina(G){G.traza("M-30 0H34M-12-16v32M2-18v36M16-14v28","#e8eef0",6);G.elip(-38,0,17,15,"#e8eef0");G.elip(-42,-3,4,4,K.tinta);G.poli([[34,0],[56,-18],[56,18]],"#e8eef0")},
 leche(G){G.poli([[-28,-24],[28,-24],[18,-52],[-18,-52]],"#dfe8ee");G.rect(-28,-26,56,78,"#fff");G.rect(-28,0,56,28,"#4b7fd1");G.renglon([["МОЛОКО","#fff"]],0,20,13,{w:800});G.rect(-19,-60,38,10,"#4b7fd1",2)},
 pan(G){G.forma("M-56 22Q-66-32-26-34H26Q66-32 56 22Q54 34 40 34H-40Q-54 34-56 22Z","#b86f34");G.forma("M-46 20Q-54-22-22-24H22Q54-22 46 20Z","#dc9a55");G.traza("M-22-16l10 30M0-18l10 32M22-16l8 26","#b86f34",5)},
 casa(G){G.rect(-46,-14,92,64,"#e9b487");G.poli([[-60,-12],[60,-12],[0,-58]],"#a9264a");G.rect(-13,12,26,38,"#5d3b26",2);G.rect(22,0,18,18,"#ffe39b",2);G.rect(-40,0,18,18,"#ffe39b",2)},
 lampara(G){G.elip(0,14,60,52,"#ffe39b33");G.poli([[-22,-40],[22,-40],[42,10],[-42,10]],"#f6b73c");G.rect(-4,10,8,34,"#8d5f41");G.elip(0,46,26,7,"#8d5f41")},
 ventana(G){G.rect(-46,-50,92,100,"#fff",4);G.rect(-38,-42,76,84,"#7fb6cc");G.rect(-3,-42,6,84,"#fff");G.rect(-38,-3,76,6,"#fff");G.elip(20,-24,9,9,"#fff3c4")},
 libro(G){G.poli([[0,-30],[-58,-40],[-58,32],[0,42]],"#c4264d");G.poli([[0,-30],[58,-40],[58,32],[0,42]],"#a51d40");G.poli([[0,-34],[-50,-43],[-50,24],[0,34]],"#fffaf0");G.poli([[0,-34],[50,-43],[50,24],[0,34]],"#f1e9d8");G.traza("M-40-28l30 6M-40-14l30 6M-40 0l30 6M40-28l-30 6M40-14l-30 6M40 0l-30 6","#b9ad95",3)},
 caja(G){G.poli([[-50,-30],[50,-30],[40,-44],[-40,-44]],K.carton3);G.rect(-52,-30,104,66,K.carton,3);G.rect(-10,-30,20,66,"#e8c08a");G.poli([[-52,-30],[-74,-14],[-66,-8],[-46,-24]],K.carton2);G.poli([[52,-30],[74,-14],[66,-8],[46,-24]],K.carton2)},
 corazon(G,t){G.con(0,0,()=>corazon(G,"#e0385f"),{s:1+Math.sin(t*6)*.06})},
 bus(G,t){G.rect(-118,-58,236,96,"#c4264d",14);G.rect(-104,-44,154,38,"#bfe0ea",5);for(const x of [-54,-4])G.rect(x,-44,6,38,"#c4264d");G.rect(64,-44,36,76,"#bfe0ea",4);G.rect(-118,12,170,8,"#fbe2ac");for(const x of [-68,62])G.con(x,40,()=>{G.elip(0,0,23,23,"#20282d");G.elip(0,0,10,10,"#b9c4c9");G.traza("M-8 0h16M0-8v16","#5f6b71",3)},{r:t*9})},
 tren(G,t){for(const x of [-190,0]){G.con(x,0,()=>{G.rect(-90,-62,180,96,"#2b5fa8",10);G.rect(-90,-6,180,10,"#f6b73c");for(const a of [-64,-14,36])G.rect(a,-46,36,32,"#cfe7f2",4);for(const a of [-54,54])G.con(a,40,()=>{G.elip(0,0,17,17,"#20282d");G.traza("M-9 0h18M0-9v18","#7b878d",3)},{r:t*9})})}G.forma("M96-62h44q44 10 48 70v26H96Z","#2b5fa8");G.rect(96,-6,90,10,"#f6b73c");G.forma("M126-46h14q24 6 30 32h-44Z","#cfe7f2");G.con(140,40,()=>{G.elip(0,0,17,17,"#20282d");G.traza("M-9 0h18M0-9v18","#7b878d",3)},{r:t*9});G.traza("M-96 24h6M90 24h8","#20282d",8)},
 tienda(G){G.rect(-96,-84,192,150,"#f3e3c6",4);G.rect(-108,-112,216,34,"#23683f",4);G.renglon([["МАГАЗИН","#fff"]],0,-87,26,{w:800});for(let i=0;i<6;i++)G.forma(`M${-96+i*32}-78h32v16q-16 16-32 0Z`,i%2?"#fff":"#c4264d");G.rect(-82,-36,92,66,"#bfe0ea",3);G.rect(28,-36,50,102,"#5d3b26",3);G.con(-56,8,()=>O.pan(G),{s:.36});G.con(-14,8,()=>O.leche(G),{s:.4})},
 escuelita(G){G.rect(-100,-70,200,136,"#e9b487");G.poli([[-114,-68],[114,-68],[84,-112],[-84,-112]],"#a9264a");G.rect(-72,-58,144,28,"#fbf3df",3);G.renglon([["ГИМНАЗИЯ",K.tinta]],0,-37,21,{w:800});G.rect(-20,0,40,66,"#5d3b26",3);for(const x of [-76,46])G.rect(x,-8,32,34,"#6da3b5",3)},
 compota(G){G.forma("M-32-50H32L24 46Q0 54-24 46Z","#ffffff66");G.forma("M-29-28H29L23 42Q0 50-23 42Z","#d0455fdd");for(const [x,y] of [[-9,20],[9,28],[0,4]])G.elip(x,y,8,8,"#8e1f38")},
 chocolate(G){G.rect(-40,-50,80,100,"#5b3420",5);for(let i=0;i<6;i++)G.rect(-32+(i%2)*34,-43+(i/2|0)*31,30,26,"#74472d",3);G.poli([[-44,4],[44,-10],[44,54],[-44,54]],"#c4264d")},
 museo(G){G.poli([[-64,-18],[64,-18],[0,-54]],"#e9dfc8");for(const x of [-46,-18,10,38])G.rect(x,-14,12,48,"#f5eedd");G.rect(-64,34,128,12,"#d8ccb0")},
 telefono(G,t){G.con(0,0,()=>{G.rect(-30,-54,60,108,"#20282d",10);G.rect(-25,-44,50,82,"#8fe3d8",3);G.traza("M-8 46h16","#8b979d",4)},{r:Math.sin(t*30)*.04*(t%1.6<.7?1:0)})},
 carnet(G){G.rect(-70,-44,140,88,"#fffaf0",8);G.rect(-70,-44,140,20,"#1f3fa6",6);G.rect(-58,-14,36,44,"#cfd8dc",4);G.elip(-40,0,9,10,"#39444c");G.rect(-54,12,28,18,"#39444c",8);G.rect(-10,-12,66,11,"#f6b73c",3);G.rect(-10,8,50,7,"#b9ad95",3);G.rect(-10,22,40,7,"#b9ad95",3)},
 revista(G){G.con(0,0,()=>{G.rect(-40,-54,80,108,"#e0385f",4);G.renglon([["¡HOLA?","#fff"]],0,-30,21,{w:800});G.elip(0,10,22,24,"#f0c6a6");G.rect(-24,-18,48,16,"#5b3420",8)},{r:-.07})},
 familia(G,t){sienta(G,ESP.gato,-44,44,t,{s:.5,ojo:parpadeo(t)});sienta(G,ESP.gata,44,44,t,{s:.5,ojo:parpadeo(t+1)});sienta(G,ESP.gato,0,50,t,{s:.32,ojo:parpadeo(t+2)})},
 pesa(G){G.rect(-58,-8,116,16,"#7b878d",4);for(const s of [-1,1]){G.rect(s*58-11,-36,22,72,"#20282d",5);G.rect(s*38-8,-27,16,54,"#3b464c",4)}},
 periodico(G){G.rect(-46,-52,92,104,"#f5f1e6",3);G.renglon([["НОВОСТИ",K.tinta]],0,-30,18,{w:800});G.rect(-36,-20,34,30,"#b9c4c9");for(let i=0;i<3;i++)G.rect(6,-18+i*12,32,5,"#b9ad95");for(let i=0;i<3;i++)G.rect(-36,20+i*10,74,5,"#b9ad95")},
 duda(G){G.renglon([["?",K.va]],0,38,110,{w:800})},sol(G,t){G.con(0,0,()=>{for(let i=0;i<10;i++)G.con(0,0,()=>G.rect(-4,-58,8,18,"#f6b73c",4),{r:i*TAU/10+t*.3})});G.elip(0,0,34,34,"#f6b73c")},
 cama(G){G.rect(-120,-70,14,110,"#5c3b26",4);G.rect(106,-40,14,80,"#5c3b26",4);G.rect(-110,-22,220,40,"#fff",6);G.rect(-40,-26,150,46,"#1f3fa6",8);G.rect(-100,-38,52,24,"#e8eef0",10)},
 tele(G,t){G.rect(-96,-62,192,118,"#20282d",8);G.rect(-86,-52,172,98,"#6da3b5",3);G.poli([[-86,46],[-30,-8],[10,30],[40,4],[86,46]],"#2f6857");G.elip(50,-28,12,12,"#fff3c4");G.rect(-40,56,80,10,"#20282d",3);G.elip(-86+((t*30)%172),-34,14,6,"#ffffffaa")},
 rosa(G){G.traza("M0 0q4 34 0 66","#3f8a4f",6);G.con(10,38,()=>G.elip(8,0,14,6,"#3f8a4f"),{r:-.5});G.elip(0,-12,27,26,"#c4264d");G.elip(-11,-4,17,19,"#e0385f",.4);G.elip(11,-4,17,19,"#d12f56",-.4);G.traza("M-9-16q8-11 17-2q2 11-9 10","#8e1f38",4)},
 palacio(G){G.rect(-160,-60,320,124,"#5fae9b",2);G.rect(-168,-72,336,14,"#f5eedd",2);G.rect(-60,-92,120,24,"#f5eedd",2);for(let i=0;i<9;i++){const x=-146+i*34;if(i===4)continue;G.rect(x,-44,20,34,"#fff",8);G.rect(x+4,-40,12,28,"#2e4a6b",5);G.rect(x,8,20,30,"#fff",2);G.rect(x+4,12,12,22,"#2e4a6b",1)}for(let i=0;i<10;i++)G.rect(-163+i*34,-56,8,120,"#f5eedd");G.forma("M-16 64V14Q0-8 16 14V64Z","#5d3b26");G.rect(-16,-44,32,36,"#fff",8);G.rect(-11,-39,22,28,"#2e4a6b",6);G.rect(-168,60,336,9,"#d8ccb0",2);for(const x of [-150,-90,90,150])G.elip(x,-78,6,9,"#f6b73c")},
 corona(G){G.poli([[-50,30],[-58,-26],[-26,2],[0,-42],[26,2],[58,-26],[50,30]],"#f1c84b");G.rect(-50,26,100,16,"#d9a62a",3);for(const [x,y] of [[-58,-28],[0,-46],[58,-28]])G.elip(x,y,8,8,"#e0385f");for(const x of [-28,0,28])G.elip(x,34,5,5,"#9cc4ff")},
 blin(G){G.elip(0,38,78,16,"#fff");for(let i=0;i<5;i++){G.elip(0,28-i*9,60-i%2*4,15,"#b9762f");G.elip(0,25-i*9,60-i%2*4,14,"#e9b25f")}G.elip(0,-12,40,9,"#f6cf8a");G.elip(-4,-15,20,8,"#fff");G.elip(-4,-19,11,6,"#fffaf0")},
 llave(G){G.traza("M-10 0H50M34 0v18M48 0v18","#f6b73c",10);G.elip(-28,0,24,24,"#f6b73c");G.elip(-28,0,11,11,K.tinta)},
 cohete(G,t){const f=14+Math.sin(t*30)*9;G.poli([[-18,64],[18,64],[0,92+f]],"#f6b73c");G.poli([[-10,64],[10,64],[0,78+f*.6]],"#fff3c4");G.poli([[-26,20],[-50,66],[-22,60]],"#c4264d");G.poli([[26,20],[50,66],[22,60]],"#c4264d");G.forma("M0-92Q36-46 28 64H-28Q-36-46 0-92Z","#f3f6f7");G.forma("M0-92Q18-70 25-44H-25Q-18-70 0-92Z","#c4264d");G.elip(0,-12,18,18,"#5f6b71");G.elip(0,-12,13,13,"#9fd6e6");G.rect(-28,42,56,9,"#c4264d")},
 tierra(G,t){G.elip(0,0,78,78,"#9cc4ff33");G.elip(0,0,68,68,"#2f74b8");G.forma("M-48-30Q-20-60 4-44Q16-24-12-12Q-22 10-44 0Z","#5aa469");G.forma("M8 6Q40-10 52 12Q44 44 18 50Q2 30 8 6Z","#5aa469");G.traza("M-40 36q20-10 34 0M14-54q18 4 28 14","#ffffffbb",6)},
 silla(G){G.rect(-38,-66,12,132,"#8d5f41",4);G.rect(30,6,11,60,"#8d5f41",4);G.rect(-38,-2,80,14,"#b07a4b",4);G.rect(-34,-58,10,46,"#b07a4b",3)},
 cuenta(G){G.poli([[-38,-56],[38,-56],[38,50],[26,42],[13,52],[0,42],[-13,52],[-26,42],[-38,50]],"#fffaf0");G.renglon([["СЧЁТ",K.tinta]],0,-32,20,{w:800});for(let i=0;i<3;i++){G.rect(-26,-18+i*13,32,5,"#b9ad95");G.rect(16,-18+i*13,12,5,"#b9ad95")}G.renglon([["350 ₽","#a9264a"]],0,34,20,{w:800})},
 prohibido(G){G.elip(0,0,62,62,"#e0385f");G.elip(0,0,47,47,"#fff");G.con(0,4,()=>O.pez(G,0),{s:.62});G.con(0,0,()=>G.rect(-52,-7,104,14,"#e0385f"),{r:.785})},
 arco(G){["#d8394f","#ee8b3a","#f4cf4c","#59a867","#7cc4f2","#2446b8","#7a4fa8"].forEach((c,i)=>{const r=126-i*13;G.traza(`M${-r} 40A${r} ${r} 0 0 1 ${r} 40`,c,13.5)})},
 casaceleste(G){G.rect(-46,-14,92,64,"#7cc4f2");G.poli([[-60,-12],[60,-12],[0,-58]],"#5d6f7a");G.rect(-13,12,26,38,"#fff",2);G.rect(22,0,18,18,"#ffe39b",2);G.rect(-40,0,18,18,"#ffe39b",2)},
 cruz(G){G.rect(-48,-48,96,96,"#fff",10);G.rect(-12,-36,24,72,"#23994f",3);G.rect(-36,-12,72,24,"#23994f",3)},
 maleta(G){G.traza("M-18-44v-20h36v20","#5c3b26",8);G.rect(-58,-46,116,92,"#c0622f",10);G.rect(-38,-46,10,92,"#8d4420");G.rect(28,-46,10,92,"#8d4420");G.elip(0,4,15,15,"#fbe2ac");G.con(0,6,()=>corazon(G,"#e0385f"),{s:.24});G.rect(-46,46,16,8,"#20282d",3);G.rect(30,46,16,8,"#20282d",3)},
 pasaporte(G){G.rect(-38,-54,76,108,"#8e1f38",6);G.renglon([["ПАСПОРТ","#f1c84b"]],0,34,13,{w:800});G.elip(0,-12,20,20,"#f1c84b");G.con(0,-9,()=>corazon(G,"#8e1f38"),{s:.34})},
 botas(G){for(const x of [-30,26]){G.forma(`M${x-18}-52H${x+10}V12Q${x+36} 14 ${x+34} 34H${x-18}Z`,"#e0a23c");G.rect(x-20,30,56,8,"#20140d",3);G.rect(x-20,-56,32,12,"#f6cf8a",4)}},
 pantuflas(G){for(const x of [-36,30]){G.elip(x,20,32,11,"#8e1f38");G.elip(x,14,31,11,"#f5eedd");G.forma(`M${x-4} 18Q${x-8}-22 ${x+16}-12Q${x+36} 0 ${x+32} 18Z`,"#c4264d");G.elip(x+12,-8,9,8,"#fff")}},
 metro(G){G.rect(-5,0,10,110,"#5f6b71",3);G.elip(0,-20,48,48,"#fff");G.elip(0,-20,42,42,"#c4264d");G.renglon([["М","#fff"]],0,2,62,{w:800})},
 espalda(G){G.elip(0,2,66,9,"#0002");G.forma("M-46 0Q-56-72-26-108L26-108Q56-72 46 0Z","#7b5236");G.elip(0,-18,13,13,"#c79d76");for(const s of [-1,1])G.elip(s*34,-172,17,17,"#7b5236");G.elip(0,-138,48,40,"#7b5236");G.forma("M-34-104Q0-88 34-104L38-92Q0-74-38-92Z","#c4264d")},
 rana(G,t){const m=Math.max(0,Math.sin(t*5));G.elip(0,42,58,8,"#0002");G.elip(-44,28,22,14,"#3f8a4f");G.elip(44,28,22,14,"#3f8a4f");G.elip(0,12,50,32,"#59b266");G.elip(0,24,34,18,"#d6eeb0");for(const s of [-1,1]){G.elip(s*22,-18,17,17,"#59b266");G.elip(s*22,-20,12,12,"#fff");G.elip(s*22,-20,5,9,K.tinta)}G.elip(0,4,24,2+m*8,"#5a1f2b")},
 gallo(G,t){const r=Math.sin(t*4)*.05;G.traza("M-8 44v20h-10M12 44v20h12","#f6b73c",6);for(const [a,c] of [[-1.1,"#1f6f5c"],[-.75,"#2b5fa8"],[-.4,"#c4264d"]])G.con(-30,8,()=>G.elip(-26,-18,34,11,c,.5),{r:a+1});G.elip(0,14,44,34,"#c0622f");G.elip(-6,18,26,17,"#8d4420");G.con(22,-6,()=>{G.poli([[-14,10],[18,10],[12,-38],[-8,-38]],"#e58a3f");G.elip(4,-42,20,18,"#e58a3f");for(const x of [-8,4,15])G.elip(x,-62,8,10,"#e0385f");G.poli([[20,-50],[42,-42+Math.sin(t*9)*3],[20,-36]],"#f6b73c");G.elip(18,-26,6,10,"#e0385f");G.elip(9,-46,4.5,4.5,K.tinta)},{r})}
};

/* ---------- decorados ---------- */
const F={
 cuarto(G,v,t,sv){X.cuarto(G,v);if(!sv)X.ventana(G,t,120,400)},cuarto2(G,v,t,sv){G.rect(v.x,v.y,v.w,v.h,"#b4663c");G.rect(v.x,560,v.w,180,"#96512d");G.rect(v.x,556,v.w,7,"#ffffff22");G.rect(v.x,736,v.w,v.y+v.h-736,"#6d4a38");G.rect(v.x,736,v.w,12,"#452c20");if(!sv)X.ventana(G,t,424,410)},
 cocina(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#4a6d94");for(let x=Math.floor(v.x/60)*60;x<v.x+v.w;x+=60)G.rect(x,470,2,180,"#ffffff1c");for(let y=470;y<=650;y+=60)G.rect(v.x,y,v.w,2,"#ffffff1c");G.rect(v.x,650,v.w,26,"#f3e3c6");G.rect(v.x,676,v.w,v.y+v.h-676,"#2e4a6b");for(const x of [40,290]){G.rect(x,706,210,150,"#38587d",6);G.elip(x+190,770,6,6,"#f3e3c6")}},
 calle(G,v,t){X.calle(G,v)},parque(G,v,t){X.parque(G,v,t)},noche(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#233a56");for(let i=0;i<34;i++)G.elip(v.x+(i*97)%Math.max(1,v.w),60+(i*83)%620,1.3+Math.sin(t*2+i)*.6,1.6,"#fff");G.elip(440,330,38,38,"#fbe2ac");G.elip(425,322,34,34,"#233a56");G.rect(v.x,744,v.w,v.y+v.h-744,"#4b6484");G.rect(v.x,744,v.w,6,"#5f7a9c")},
 via(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#a9d5e0");G.elip(430,350,32,32,"#fff3c4");for(let i=0;i<4;i++){const x=((i*210-t*60)%840+840)%840-150;G.poli([[x-150,744],[x,560+i%2*50],[x+150,744]],i%2?"#6fa48a":"#5b937a")}G.rect(v.x,740,v.w,v.y+v.h-740,"#8fae74");G.rect(v.x,812,v.w,26,"#8d7f6c");for(let i=0;i<12;i++){const x=((i*56-t*300)%672+672)%672-60;G.rect(x,810,26,30,"#6b5233")}G.rect(v.x,812,v.w,5,"#4a4f55")},
 carretera(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#a9d5e0");G.elip(90,350,32,32,"#fff3c4");for(let i=0;i<7;i++){const x=((i*110-t*90)%770+770)%770-110,al=110+i*37%90;G.rect(x,744-al,92,al,["#e9b487","#c98f62","#8aa4ab"][i%3]);for(let k=0;k<3;k++)G.rect(x+12+k*26,744-al+20,14,18,"#fff3c4")}G.rect(v.x,744,v.w,v.y+v.h-744,"#4c565c");for(let i=0;i<6;i++){const x=((i*130-t*340)%780+780)%780-120;G.rect(x,838,70,7,"#fbe2ac")}},
 espacio(G,v,t){F.noche(G,v,t)},
 invierno(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#8fb3c9");G.rect(v.x,724,v.w,v.y+v.h-724,"#eef4f7");for(let i=0;i<46;i++){const y=(i*71+t*(34+i%5*9))%760;G.elip(v.x+(i*127+Math.sin(t+i)*12)%Math.max(1,v.w),v.y+y,2.5+i%3,2.5+i%3,"#ffffffcc")}},
 lluvia(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#3f5566");G.rect(v.x,744,v.w,v.y+v.h-744,"#34434d");for(const [x,y] of [[120,300],[420,260]]){G.elip(x,y,90,34,"#5d7484");G.elip(x+40,y-20,56,34,"#5d7484")}for(let i=0;i<60;i++){const x=v.x+(i*89)%Math.max(1,v.w),y=(i*131+t*900)%900;G.rect(x,v.y+y,2.5,26,"#b9d6e477")}},
 palacio(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#a9264a");for(const x of [20,160,300,440]){G.rect(x,300,80,440,"#8d1f3d");G.rect(x+8,308,64,424,"#9b2344")}for(const x of [-30,124,264,404,544]){G.rect(x,284,26,460,"#f5eedd");G.rect(x-6,274,38,16,"#f1c84b",3);G.rect(x-6,728,38,16,"#f1c84b",3)}G.rect(v.x,744,v.w,v.y+v.h-744,"#c98f4e");for(let i=-2;i<12;i++)G.poli([[i*60,744],[i*60+30,744],[i*60+10,v.y+v.h],[i*60-50,v.y+v.h]],"#b67a3c")},
 playa(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#7cc4f2");G.elip(440,330,34,34,"#fff3c4");G.rect(v.x,560,v.w,200,"#2446b8");for(let i=0;i<9;i++){const x=((i*97+t*22)%640)-50;G.traza(`M${x} ${590+i*47%140}q14-9 28 0t28 0`,"#7f9cf0",4)}G.rect(v.x,744,v.w,v.y+v.h-744,"#ecd29a");G.traza(`M${v.x} 746q${v.w/4} ${10+Math.sin(t)*4} ${v.w/2} 0t${v.w/2} 0`,"#fff",7)},
 campo(G,v){G.rect(v.x,v.y,v.w,v.h,"#cfe9ef");G.elip(120,790,330,150,"#9cc58c");G.elip(450,800,330,130,"#83b377");G.rect(v.x,760,v.w,v.y+v.h-760,"#6fa35f")},
 liso(G,v){G.rect(v.x,v.y,v.w,v.h,K.noche);G.elip(270,520,330,330,"#20364f");G.elip(270,520,220,220,"#284261")},vino(G,v){G.rect(v.x,v.y,v.w,v.h,"#5e2238");G.elip(270,520,330,330,"#6c2942");G.elip(270,520,220,220,"#7b314d")},bosque(G,v){G.rect(v.x,v.y,v.w,v.h,"#1f4b3d");G.elip(270,520,330,330,"#26594a");G.elip(270,520,220,220,"#2f6857")}};

/* ---------- elementos del guion ---------- */
const caja=(G,x,y,w,al,col,r=14)=>G.rect(x-w/2,y-al/2,w,al,col,r);
const Q={
 tira(G,C,e,t,v){const a=sale(lim((t-e.t0)/.28))*lim((e.t1-t)/.16),y=e.y||190,s=e.t||60;if(a<=0)return;const al=s*1.62+(e.s?38:0);G.rect(v.x,y-s*1.12,v.w,al,`rgba(13,26,36,${.84*a})`);G.renglon(marca(e.tx),270,y,s,{a});if(e.s)G.renglon([[e.s,"#cfe0e4"]],270,y+s*.5+20,26,{a,w:500})},
 txt(G,C,e,t){const p=lim((t-e.t0)/.4),a=lim((e.t1-t)/.16);G.con(e.x??270,e.y,()=>{const s=e.t||44;if(e.caja){G.fuente(s,700);const w=Math.max(e.w||0,G.c.measureText(e.tx.replace(/\[([^\]]+):[a-z]\]/g,"$1")).width+44);caja(G,0,-s*.34,w,s*1.5,COL[e.caja]||e.caja)}G.renglon(marca(e.tx,e.caja||claro?K.tinta:B),0,0,s,{w:e.g||700})},{s:reb(p)||.01,a})},
 ani(G,C,e,t){const P=ESP[e.k||"gato"],s=e.s||1;let x=e.x,y=e.y||806,dir=e.dir||1;const habla=(e.habla||[]).some(k=>t>=C.L[k].a&&t<C.L[k].b)?Math.abs(Math.sin(t*10.5))*.7+.3*Math.abs(Math.sin(t*17)):0;let emo=e.emo||"";for(const [k,m] of e.emos||[])if(t>=C.T(k))emo=m;const o={s,dir,ojo:parpadeo(t+x*.01),mira:e.mira??Math.sin(t*.9+x)*.5,boca:habla,emo,brazo:e.saluda};
  const en=e.seco?1:reb(lim((t-e.t0)/.4)),a=lim((e.t1-t)/.18);G.con(0,0,()=>{let p=e.p||"sienta";if(e.x2!==undefined){const [m0,m1]=e.m,q=lim((t-m0)/(m1-m0));x=mez(e.x,e.x2,e.suave?sua(q):q);if(e.x2<e.x)o.dir=-1;p=q>0&&q<1?"anda":e.p2||p;o.paso=(x-e.x)*.055/s*(o.dir)}
   if(p==="anda")anda(G,P,x,y,t,{...o,paso:o.paso??t*8.5,mochila:e.mochila});else if(p==="duerme")duerme(G,P,x,y,t,o);else if(p==="caja"){X.cajaAtras(G,x,y,s);G.c.save();G.c.beginPath();G.c.rect(x-200*s,y-340*s,400*s,248*s);G.c.clip();G.con(x,y-(112-(1-en)*120)*s+Math.sin(t*2)*1.5,()=>{G.rect(-32,20,64,60,P.a,20);cara(G,P,o)},{s});G.c.restore();X.cajaDelante(G,x,y,s);if(en>.9){G.elip(x-34*s,y-90*s,15*s,11*s,P.a);G.elip(x+34*s,y-90*s,15*s,11*s,P.a)}}
   else if(p==="cae"){const q=lim((t-e.t0)/.5);sienta(G,P,x,y-(1-q*q)*500,t,{...o,ap:q<1?1:1-.2*Math.sin(lim((t-e.t0-.5)/.25)*Math.PI)})}
   else G.con(x,y,()=>sienta(G,P,0,0,t,o),{s:p==="sienta"?en||.01:1})},{a})},
 obj(G,C,e,t){const p=lim((t-e.t0)/.4),a=lim((e.t1-t)/.18);let x=e.x??270,y=e.y??520;if(e.m){const q=sua(lim((t-e.m[0])/(e.m[1]-e.m[0])));x=mez(x,e.x2??x,q);y=mez(y,e.y2??y,q)}G.con(x,y+(e.flota?Math.sin(t*2+x)*6:0),()=>O[e.k](G,t),{s:(e.s||1)*(e.seco?1:reb(p)||.01),a,r:e.r||0})},
 flecha(G,C,e,t){G.flecha(e.x1,e.y1,e.x2,e.y2,e.alto??60,sua(lim((t-e.t0)/.6)),COL[e.c]||K.va,10)},
 tacha(G,C,e,t){const p=sale(lim((t-e.t0)/.35)),w=e.w||90;G.con(e.x,e.y,()=>{G.traza(`M${-w/2} ${-w/2}L${-w/2+w*lim(p*2)} ${-w/2+w*lim(p*2)}`,"#e0385f",13);if(p>.5)G.traza(`M${w/2} ${-w/2}L${w/2-w*lim(p*2-1)} ${-w/2+w*lim(p*2-1)}`,"#e0385f",13)})},
 carta(G,C,e,t){const p=lim((t-e.t0)/.45),a=lim((e.t1-t)/.16),w=e.w||224,al=e.h||290;G.con(e.x,e.y,()=>{caja(G,0,0,w,al,COL[e.c]||e.c,18);for(const [tx,s,y] of e.l)G.renglon(marca(tx,K.tinta),0,y,s,{w:s>60?700:800,max:w-24});if(e.o)G.con(0,e.oy||0,()=>O[e.o](G,t),{s:e.os||1})},{s:reb(p)||.01,a,r:e.r||0})},
 /* piezas de un número o de una palabra, cada una entra en su momento */
 piezas(G,C,e,t){const s=e.t||52,a=lim((e.t1-t)/.16);G.fuente(s,700);const sep=e.sep??10,w=e.l.map(q=>G.c.measureText(q[0]).width+34),tot=w.reduce((p,q)=>p+q,0)+sep*(w.length-1),es=Math.min(1,500/tot);G.con(e.x??270,e.y,()=>{let x=-tot/2;e.l.forEach((q,i)=>{const p=reb(lim((t-q.t)/.4));G.con(x+w[i]/2,0,()=>{caja(G,0,0,w[i],s*1.75,{u:"#3158c9",d:"#c0622f",n:"#607a85",x:"#b32c50",v:K.va,t:K.esta}[q[2]],9);const os=q[2]==="v"||q[2]==="t"?K.tinta:"#fff";G.renglon([[q[0],os]],0,q[1]?s*.12:s*.34,s);if(q[1])G.renglon([[q[1],os]],0,s*.64,s*.4,{w:600})},{s:p||.01});x+=w[i]+sep})},{s:es,a})},
 /* pregunta con opciones: e.q = fin de la pregunta, e.r = momento de la respuesta */
 reto(G,C,e,t){const c=G.c,n=e.op.length,ok=t>=e.rt,w=n===3?158:212,cu=lim((t-e.qt)/Math.max(.2,e.rt-e.qt-.15)),y=e.y||330;e.op.forEach(([l,d,co],i)=>{const x=270+(i-(n-1)/2)*(w+14),bien=i===e.ok,col=COL[co]||co,s=e.t||(d?44:40);G.con(x,y,()=>{const mal=ok&&!bien;caja(G,0,0,w,100,mal?"#2b3a44":ok?col:"#0d1a24");c.strokeStyle=mal?"#43545f":col;c.lineWidth=5;c.beginPath();c.roundRect(-w/2,-50,w,100,14);c.stroke();const f=mal?"#7f919b":ok?K.tinta:B;G.renglon([[l,f]],0,d?3:14,s,{max:w-20});if(d)G.renglon([[d,f]],0,33,21,{w:600,max:w-16})},{a:lim((e.t1-t)/.16),s:ok&&bien?1+.1*Math.sin(lim((t-e.rt-.05)/.5)*Math.PI):reb(lim((t-e.t0-i*.12)/.4))||.01})});
  if(!ok&&cu>0){G.rect(270-120,y+70,240,9,"#ffffff2e",5);G.rect(270-120,y+70,240*(1-cu),9,"#fff",5)}}
};
const CLAROS=["calle","parque","via","carretera","invierno","playa","campo"];
function escena(G,C,t,v){
  let i=C.esc.length-1;while(i&&t<C.esc[i].t0-.12)i--;const e=C.esc[i];claro=CLAROS.includes(e.f);F[e.f](G,v,t,e.sv);for(const x of e.e)if(t>=x.t0&&t<x.t1)Q[x.q](G,C,x,t,v);
  for(const s of C.esc.slice(1)){const q=(t-(s.t0-.12))/.22;if(q>-1&&q<1){const a=1-Math.abs(q);G.rect(v.x,v.y,v.w,v.h,`rgba(13,26,36,${a*a})`)}}}
/* tiempos: "b2", "b2+.5", "b2.b-.3" */
function prepara(C){
  C.T=s=>{if(typeof s==="number")return s;const m=/^([a-z]\d+)(\.b)?([+-][\d.]+)?$/.exec(s);if(!m||!C.L[m[1]])throw Error(C.id+": tiempo "+s);return C.L[m[1]][m[2]?"b":"a"]+(+m[3]||0)};
  C.esc.forEach((s,i)=>{s.sv=s.e.some(x=>x.q==="reto"||x.q==="carta"||x.q==="obj"&&x.y<600);s.t0=i?C.T(s.d):0;s.t1=i+1<C.esc.length?C.T(C.esc[i+1].d)-.12:C.dura+9});
  for(const s of C.esc)for(const e of s.e){e.t0=e.de?C.T(e.de)-.08:s.t0-.12;e.t1=e.a?C.T(e.a)-.06:s.t1;if(e.m)e.m=e.m.map(C.T);if(e.q==="piezas")e.l.forEach((q,i)=>q.t=q[3]?C.T(q[3]):e.t0+i*.25);if(e.q==="reto"){e.rt=C.T(e.r);e.qt=C.T(e.p)}}}
return {escena,prepara,ESP,O,F,Q}};
