"use strict";
/* Cortos propios: animación dibujada en vivo y sincronizada con un solo audio. Escenario lógico de 540 x 960. */
const CORTOS=(()=>{
const AN=540,AL=960,TAU=Math.PI*2;
const K={noche:"#182a40",pared:"#3a7d7b",pared2:"#2f6f6e",suelo:"#b98a61",suelo2:"#a2754f",crema:"#fbf3df",tinta:"#17303a",va:"#f6b73c",esta:"#8fe3d8",rojo:"#c4264d",carton:"#d9a566",carton2:"#b98345",carton3:"#8f6230",pelo:"#39444c",pelo2:"#4d5b64",panza:"#cfd8dc",rosa:"#f0a3ae"};
const lim=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mez=(a,b,p)=>a+(b-a)*p;
const sua=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,sale=p=>1-Math.pow(1-p,3),reb=p=>p<=0?0:p>=1?1:1+2.4*Math.pow(p-1,3)+1.4*Math.pow(p-1,2);

/* ---------- dibujo ---------- */
function pincel(c){
  const G={c,
  con(x,y,f,{s=1,sx=s,sy=s,r=0,a=1}={}){if(a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(r)c.rotate(r);if(sx!==1||sy!==1)c.scale(sx,sy);f();c.restore()},
  rect(x,y,w,h,col,r=0){c.fillStyle=col;c.beginPath();r?c.roundRect(x,y,w,h,r):c.rect(x,y,w,h);c.fill()},
  elip(x,y,a,b,col,r=0){c.fillStyle=col;c.beginPath();c.ellipse(x,y,a,b,r,0,TAU);c.fill()},
  poli(ps,col){c.fillStyle=col;c.beginPath();ps.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();c.fill()},
  forma(d,col){c.fillStyle=col;c.fill(new Path2D(d))},
  traza(d,col,w,cap="round"){c.strokeStyle=col;c.lineWidth=w;c.lineCap=cap;c.lineJoin="round";c.stroke(typeof d==="string"?new Path2D(d):d)},
  fuente(t,w=700,f="Golos"){c.font=`${w} ${t}px ${f},sans-serif`},
  /* renglón centrado hecho de trozos: [texto, color, {s,dy,a}] */
  renglon(tr,x,y,t,{w=700,a=1,max=490}={}){G.fuente(t,w);
    /* la vocal tónica en color y sin tilde: amarilla sobre letras claras, rojiza sobre oscuras */
    const ac=typeof acentos!=="function"||acentos(),cl=k=>{const m=/^#([0-9a-f]{6})/i.exec(k);if(!m)return 1;const n=parseInt(m[1],16);return ((n>>16)*.3+(n>>8&255)*.59+(n&255)*.11)>140};
    tr=tr.flatMap(q=>{if(!q[0].includes("\u0301"))return [q];if(!ac)return [[q[0].replace(/\u0301/g,""),...q.slice(1)]];const r=[],tono=cl(q[1])?"#ffc145":"#c2410c";for(const [i,p] of q[0].split(/([аеёиоуыэюяАЕЁИОУЫЭЮЯ]\u0301)/).entries())if(p)r.push(i%2?[p[0],tono,q[2]]:[p.replace(/\u0301/g,""),q[1],q[2]]);return r});let an=tr.map(q=>c.measureText(q[0]).width),tot=an.reduce((p,q)=>p+q,0);const e=Math.min(1,max/tot);G.con(x,y,()=>{let px=-tot/2;c.textBaseline="alphabetic";c.textAlign="left";tr.forEach((q,i)=>{const o=q[2]||{};G.con(px+an[i]/2,o.dy||0,()=>{c.fillStyle=q[1];c.fillText(q[0],-an[i]/2,0)},{s:o.s||1,a:o.a??1});px+=an[i]})},{s:e,a});return tot*e},
  flecha(x1,y1,x2,y2,alto,p,col,w=9){if(p<=0)return;const cx=(x1+x2)/2,cy=Math.min(y1,y2)-alto,q=u=>[(1-u)*(1-u)*x1+2*(1-u)*u*cx+u*u*x2,(1-u)*(1-u)*y1+2*(1-u)*u*cy+u*u*y2];const r=new Path2D();for(let i=0;i<=24;i++){const u=i/24*p,[x,y]=q(u);i?r.lineTo(x,y):r.moveTo(x,y)}G.traza(r,col,w);
    const [ex,ey]=q(p),[bx,by]=q(Math.max(0,p-.04)),an=Math.atan2(ey-by,ex-bx);G.con(ex,ey,()=>G.poli([[16,0],[-12,-15],[-12,15]],col),{r:an})}};
  return G}

/* ---------- Tetera ---------- */
const parpadeo=t=>{const m=t%3.7;return m<.14?Math.abs(m-.07)/.07:1};
function cabeza(G,{ojo=1,mira=0,oreja=0,boca=0,dur=0}={}){
  const {c}=G;G.poli([[-40,-18],[-46+oreja*3,-66],[-10,-42]],K.pelo);G.poli([[40,-18],[46+oreja*2,-66],[10,-42]],K.pelo);G.poli([[-35,-30],[-39+oreja*3,-54],[-19,-42]],K.rosa);G.poli([[35,-30],[39+oreja*2,-54],[19,-42]],K.rosa);
  G.elip(0,-10,48,40,K.pelo);G.elip(0,6,25,17,K.pelo2);
  for(const s of [-1,1]){if(ojo<.12||dur){G.traza(`M${s*20-9} -13q9 ${dur?7:4} 18 0`,K.va,3.6);continue}G.con(s*20,-14,()=>{G.elip(0,0,11.5,12.5,K.va);G.elip(mira*4.5,0,4.6,9.5,"#12191d");G.elip(mira*4.5+2,-4,2.2,2.6,"#fff")},{sy:ojo})}
  G.poli([[-5,-1],[5,-1],[0,5]],K.rosa);G.traza(boca?`M0 5v3M-8 10q8 ${8+boca*10} 16 0`:"M0 5v4q-5 6-10 2M0 9q5 6 10 2",  "#1d262c",2.4);
  G.traza("M-28 4l-26-5M-28 9l-25 5M28 4l26-5M28 9l25 5","#aab6bb",1.6)}
const cola=(G,x,y,f,al=1)=>G.traza(`M${x} ${y}q${46*al} ${-4} ${44*al} ${-44}q0 ${-22} ${18*al+Math.sin(f)*12} ${-30+Math.cos(f)*4}`,K.pelo,15);
function sentado(G,x,y,t,o={}){const r=Math.sin(t*2.1)*.012;G.con(x,y,()=>{G.elip(0,2,66,9,"#0002");cola(G,34,-18,t*1.7);G.forma("M-46 0Q-56-72-26-108L26-108Q56-72 46 0Z",K.pelo);G.forma("M-20-6Q-27-64 0-92Q27-64 20-6Z",K.pelo2);G.elip(-21,-5,20,10,K.pelo);G.elip(21,-5,20,10,K.pelo);G.traza("M-26-4v5M-17-4v5M17-4v5M26-4v5","#222c32",2);G.con(0,-128,()=>cabeza(G,{ojo:parpadeo(t),...o}),{r:o.lad||0})},{sx:(o.s||1)*(1+(1-(o.ap??1))*.35),sy:(o.s||1)*(o.ap??1)*(1+r)})}
function andando(G,x,y,t,{s=1,paso=0,est=1,r=0,dir=1,mochila=0,ojo}={}){G.con(x,y,()=>{const b=Math.abs(Math.sin(paso))*4;if(!r&&est===1)G.elip(0,2,70,8,"#0002");G.con(0,-b,()=>{G.traza(`M-52 -62q-34-6-38-44q-2-20-16-${24+Math.sin(t*5)*6}`,K.pelo,14);
  [[-40,0],[-22,Math.PI],[28,Math.PI],[46,0]].forEach(([px,f],i)=>{const a=est>1.05?(i<2?.95:-.95):Math.sin(paso+f)*.5;G.con(px,-42,()=>{G.rect(-8,-6,16,46+b*.5,i%2?K.pelo:"#2c363d",8);G.elip(4,40,11,7,i%2?K.pelo:"#2c363d")},{r:a})});
  G.rect(-62,-84,124,50,K.pelo,25);G.rect(-40,-50,82,16,K.pelo2,8);if(mochila){G.rect(-38,-112,46,44,K.rojo,10);G.rect(-31,-98,32,18,"#e7768f",5);G.traza("M4-96q20 8 18 32",K.rojo,6)}
  G.con(66,-98,()=>cabeza(G,{ojo:ojo??parpadeo(t),mira:.8}),{s:.86})})},{sx:s*dir*est,sy:s/Math.sqrt(est),r})}
const cajaAtras=(G,x,y,s=1)=>G.con(x,y,()=>{G.elip(0,3,104,12,"#0003");G.poli([[-84,-92],[84,-92],[70,-114],[-70,-114]],K.carton3)},{s});
const cajaDelante=(G,x,y,s=1,tiem=0)=>G.con(x,y,()=>{G.rect(-86,-92,172,92,K.carton,3);G.rect(-86,-92,172,9,"#0001");G.rect(-17,-92,34,92,"#e8c08a");G.poli([[-86,-92],[-128,-70+tiem*10],[-116,-58+tiem*10],[-80,-82]],K.carton2);G.poli([[86,-92],[128,-70+tiem*10],[116,-58+tiem*10],[80,-82]],K.carton2);G.traza("M44-26v-28M36-46l8-9 8 9M62-26v-28M54-46l8-9 8 9",K.carton3,4)},{s,r:Math.sin(tiem*9)*tiem*.05});
function enCaja(G,x,y,t,{s=1,sube=1,...o}={}){cajaAtras(G,x,y,s);G.con(x,y,()=>{G.c.save();G.c.beginPath();G.c.rect(-120,-330,240,240);G.c.clip();G.con(0,-112+(1-sube)*110+Math.sin(t*2)*1.5,()=>{G.rect(-32,20,64,60,K.pelo,20);cabeza(G,{ojo:parpadeo(t),...o})});G.c.restore()},{s});cajaDelante(G,x,y,s,o.tiem||0);if(sube>.8)G.con(x,y,()=>{G.elip(-34,-90,15,11,K.pelo);G.elip(34,-90,15,11,K.pelo)},{s})}

/* ---------- fondos ---------- */
function cuarto(G,v){G.rect(v.x,v.y,v.w,v.h,K.pared);G.rect(v.x,560,v.w,180,K.pared2);G.rect(v.x,556,v.w,7,"#ffffff22");G.rect(v.x,736,v.w,v.y+v.h-736,K.suelo);G.rect(v.x,736,v.w,12,"#6d4a30");for(let i=0;i<6;i++)G.rect(v.x,785+i*44+i*i*3,v.w,2.5,K.suelo2)}
function ventana(G,t,x=402,y=372){G.rect(x-72,y-82,144,164,K.crema,4);G.rect(x-62,y-72,124,144,K.noche);G.elip(x+30,y-38,17,17,"#fbe2ac");G.elip(x+23,y-42,15,15,K.noche);[[-40,-48],[-14,-20],[38,20],[-34,24],[8,44]].forEach(([a,b],i)=>G.elip(x+a,y+b,1.8+Math.sin(t*2+i*2)*.6,1.8,"#fff"));G.rect(x-3,y-72,6,144,K.crema);G.rect(x-62,y-3,124,6,K.crema);G.rect(x-82,y+80,164,12,K.crema,3)}
function calle(G,v,dia="#9fd0dc"){G.rect(v.x,v.y,v.w,v.h,dia);G.elip(84,352,32,32,"#fff3c4");[[400,330,1],[190,392,.7]].forEach(([x,y,s])=>G.con(x,y,()=>{G.elip(0,0,44,17,"#ffffffcc");G.elip(-26,5,28,13,"#ffffffcc");G.elip(28,6,30,12,"#ffffffcc")},{s}));G.rect(v.x,744,v.w,v.y+v.h-744,"#7fae74");G.rect(v.x,762,v.w,52,"#d8c9a8");G.rect(v.x,744,v.w,7,"#6b9a62")}
function escuela(G,x,y,dentro,t){G.con(x,y,()=>{G.rect(-125,-230,250,230,"#e9b487");G.poli([[-142,-228],[142,-228],[104,-290],[-104,-290]],"#a9264a");G.rect(-62,-222,124,36,K.crema,4);G.renglon([["ШКОЛА",K.tinta]],0,-195,25,{w:800});G.rect(-30,-92,60,92,dentro?"#7a4f33":"#5d3b26",3);G.elip(19,-46,4,4,K.va);
  for(const a of [-82,82]){G.rect(a-31,-160,62,62,K.crema,3);G.rect(a-26,-155,52,52,dentro&&a>0?"#ffe39b":"#6da3b5")}
  if(dentro){G.c.save();G.c.beginPath();G.c.rect(56,-155,52,52);G.c.clip();G.con(82,-112,()=>cabeza(G,{ojo:parpadeo(t),mira:Math.sin(t)*.7}),{s:.48});G.c.restore();G.rect(80,-155,4,12,K.crema)}})}
const arbol=(G,x,y,s,t)=>G.con(x,y,()=>{G.rect(-9,-90,18,90,"#7a4f33",4);G.con(0,-90,()=>{G.elip(0,-44,58,60,"#3f8a55");G.elip(-34,-16,38,36,"#357a4a");G.elip(34,-20,40,38,"#4a9a62")},{r:Math.sin(t*1.2+x)*.02})},{s});
function parque(G,v,t){calle(G,v);arbol(G,90,750,1.35,t);arbol(G,470,748,1.1,t);G.con(356,756,()=>{G.rect(-72,-46,144,11,"#8d5f41",4);G.rect(-72,-84,144,9,"#8d5f41",4);G.rect(-72,-68,144,9,"#8d5f41",4);G.rect(-60,-40,9,40,"#4a4f55");G.rect(51,-40,9,40,"#4a4f55")})}
function tejado(G,v,t){G.rect(v.x,v.y,v.w,v.h,"#233a56");G.elip(96,470,40,40,"#fbe2ac");G.elip(80,462,36,36,"#233a56");for(let i=0;i<22;i++)G.elip((i*97)%540,300+(i*53)%330,1.4+Math.sin(t*2+i)*.6,1.6,"#fff");G.rect(250,610,230,v.y+v.h-610,"#c98f62");G.poli([[222,616],[508,616],[452,520],[278,520]],K.rojo);for(let i=0;i<3;i++)G.rect(246+i*14,596-i*28,236-i*28,3,"#8f1c3a");G.rect(424,474,32,60,"#8d5f41");for(const a of [300,392]){G.rect(a,668,48,58,K.crema,3);G.rect(a+5,673,38,48,a===300?"#ffe39b":"#31435c")}G.rect(v.x,800,v.w,v.y+v.h-800,"#31445a")}

/* ---------- subtítulos en español ---------- */
function trozos(t,m=62){const r=[];for(const f of t.match(/[^.?:]+[.?:]+["»]?\s*|[^.?:]+$/g)){const u=r.at(-1);if(u!==undefined&&(u+f).length<=40)r[r.length-1]+=f;else if(f.length<=m)r.push(f);else{let i=f.lastIndexOf(", ",m)+1;if(i<14)i=f.lastIndexOf(" ",m);r.push(f.slice(0,i+1),f.slice(i+1))}}return r}
function subtitulo(G,C,t){const l=C.lineas.find(l=>l.v==="e"&&t>=l.a-.05&&t<l.b+.25);if(!l)return;/* nombres escritos para que la voz los diga bien */const dic=l.dice.replace(/Jáitel/g,"Hytale").replace(/Máincraft/g,"Minecraft"),ps=trozos(dic),tot=dic.length;let x=(t-l.a)/(l.b-l.a)*tot,i=0;while(i<ps.length-1&&x>ps[i].length){x-=ps[i].length;i++}
  const c=G.c;G.fuente(28,600);const w=ps[i].trim().split(" "),rs=[""];for(const q of w){const z=(rs.at(-1)+" "+q).trim();if(c.measureText(z).width>440)rs.push(q);else rs[rs.length-1]=z}
  const an=Math.max(...rs.map(r=>c.measureText(r).width))+44,h=rs.length*37+24,y=884-h/2;G.rect(270-an/2,y,an,h,"#0d1a24e0",12);rs.forEach((r,k)=>G.renglon([[r,"#fff"]],270,y+42+k*37,28,{w:600}))}

/* ---------- corto: в коробку / в коробке ---------- */
const E={};
E.caja=(G,C,t,v)=>{
  const L=C.L,c=G.c,p=(k,d=0,dur=.5)=>lim((t-L[k].a-d)/dur),desde=k=>t>=L[k].a-.12;
  const cinta=(tr,y,s,a=1)=>{if(a<=0)return;G.rect(v.x,y-s*1.12,v.w,s*1.62,`rgba(13,26,36,${.82*a})`);G.renglon(tr,270,y,s,{a})};
  const B=K.crema;
  if(!desde("b1")){ /* ---- salta y se queda ---- */
    cuarto(G,v);ventana(G,t,120,400);const cx=372,cy=800,d=L.a2.b-L.a2.a,j0=L.a2.a+d*.22,j1=j0+.82,j=lim((t-j0)/(j1-j0)),agacha=lim((t-(j0-.34))/.3);
    if(j<=0){cajaAtras(G,cx,cy,1.12);cajaDelante(G,cx,cy,1.12);const mi=t<1.4?0:sua(lim((t-1.4)/.4));sentado(G,128,806,t,{s:1.12,ap:1-agacha*.26,mira:mi*.9,oreja:Math.sin(t*9)*(t%2.6<.4?1:0),lad:mi*.1})}
    else if(j<1){cajaAtras(G,cx,cy,1.12);const x=mez(128,cx,j),y=mez(800,cy-96,j)-Math.sin(j*Math.PI)*205;G.c.save();if(j>.78){G.c.beginPath();G.c.rect(v.x,v.y,v.w,cy-100-v.y);G.c.clip()}andando(G,x,y+50*j,t,{s:1.02,est:1+Math.sin(j*Math.PI)*.16,r:mez(-.75,1.15,j),ojo:1});G.c.restore();cajaDelante(G,cx,cy,1.12);
      c.setLineDash([2,15]);const r=new Path2D();for(let i=0;i<=20;i++){const q=i/20*j;r[i?"lineTo":"moveTo"](mez(128,cx,q),mez(760,cy-110,q)-Math.sin(q*Math.PI)*205)}G.traza(r,K.va,6);c.setLineDash([])}
    else{const q=lim((t-j1)/.5),as=desde("a4")?reb(p("a4",-.1,.45)):0;enCaja(G,cx,cy,t,{s:1.12,sube:as,tiem:1-sale(q),mira:Math.sin(t*1.3)*.8});if(q<1)for(let i=0;i<7;i++){const a=i/6*Math.PI;G.elip(cx-Math.cos(a)*(70+q*80),cy-Math.sin(a)*(18+q*46),9*(1-q),9*(1-q),"#f3e2c4")}}
    if(t<L.a2.a-.1){const a=sale(lim(t/.5))*(1-lim((t-L.a2.a+.45)/.35));G.con(270,170,()=>{G.renglon([["Una sola letra",B]],0,0,76,{w:800});G.renglon([["у",K.va,{dy:-Math.abs(Math.sin(t*3))*9}],["  o  ","#cfe3e0"],["е",K.esta,{dy:-Math.abs(Math.sin(t*3+1.4))*9}]],0,104,92,{w:700})},{a,s:mez(.9,1,a)})}
    if(t>=L.a2.a-.1&&!desde("a4")){const a=sale(p("a2",-.1,.3));cinta([["Кот пры́гнул в коро́бк",B],["у",K.va,{s:1+.35*Math.sin(p("a2",d-.75,.5)*Math.PI)}]],190,46,a)}
    if(desde("a4")){const e=L.a4.b-L.a4.a;cinta([["Кот в коро́бк",B],["е",K.esta,{s:1+.35*Math.sin(p("a4",e-.6,.5)*Math.PI)}]],190,56,sale(p("a4",-.1,.3)))}
  }else if(!desde("c1")){ /* ---- las dos, lado a lado ---- */
    const en=sale(p("b1",-.1,.5)),foco=desde("b5")?2:desde("b3")?1:0,f1=foco===2?mez(1,.28,sale(p("b5",-.1,.4))):1,f2=foco===1?mez(1,.28,sale(p("b3",-.1,.4))):foco===2?mez(.28,1,sale(p("b5",-.1,.4))):1;
    G.rect(v.x,v.y,v.w,v.h,K.noche);
    const panel=(y0,col,a,f)=>G.con(0,y0,()=>{G.rect(22,0,496,344,K.pared,14);c.save();c.beginPath();c.roundRect(22,0,496,344,14);c.clip();G.rect(22,256,496,90,K.suelo);G.rect(22,252,496,7,"#6d4a30");f();c.restore();c.strokeStyle=col;c.lineWidth=6;c.beginPath();c.roundRect(22,0,496,344,14);c.stroke()},{a});
    const ciclo=(t*.55)%1,jj=lim((ciclo-.18)/.42);
    const es=!desde("b2"),cam=sale(p("b2",-.05,.45)),let_=p("b2",(L.b2.b-L.b2.a)*.62,.5);
    const rot=(y,pre,raiz,fin,col,k)=>{const ap=es?1:1-cam;if(ap>0)G.renglon([[pre,col,{s:1+.14*Math.sin(p("b1",2+(k?.95:0),.6)*Math.PI)}],[" la caja",B]],270,y,48,{a:ap});if(!es){const s=let_>0?1+.3*Math.sin(Math.min(1,let_)*Math.PI)+(foco===k+1?.12+.06*Math.sin(t*5):0):1;G.renglon([["в ",let_>0&&!foco?"#9fb5bf":B],[raiz,let_>0&&!foco?"#9fb5bf":B],[fin,col,{s}]],270,y,60,{a:cam})}};
    G.con(0,mez(50,0,en),()=>{
      panel(66,K.va,f1,()=>{rot(62,"a","коро́бк","у",K.va,0);const bx=400,by=318;cajaAtras(G,bx,by,.82);if(jj<=0)sentado(G,120,320,t,{s:.74,mira:.9,ap:1-.2*lim((ciclo-.1)/.08)});else if(jj<1){c.save();if(jj>.78){c.beginPath();c.rect(0,0,540,by-74);c.clip()}andando(G,mez(120,bx,jj),mez(318,by-60,jj)-Math.sin(jj*Math.PI)*96+26*jj,t,{s:.7,est:1+.16*Math.sin(jj*Math.PI),r:mez(-.6,1,jj),ojo:1});c.restore()}cajaDelante(G,bx,by,.82,jj>=1?Math.max(0,.5-(ciclo-.6)*3):0);
        if(foco===1)G.flecha(150,190,372,206,96,sua(p("b4",.5,.7)),K.va,10);if(foco===1)G.renglon([["у",K.va],[" suena «u»",B]],150,124,30,{a:p("b4",.1,.3)})});
      panel(424,K.esta,f2,()=>{rot(62,"en","коро́бк","е",K.esta,1);enCaja(G,270,318,t,{s:1,mira:Math.sin(t*1.1)*.7,dur:foco===2&&p("b6",1.2,.1)>=1?1:0});if(foco===2){const q=p("b6",.4,.4);G.con(270,124,()=>{G.forma("M0 34C-30 4-24-22 0-22S30 4 0 34Z",K.esta);G.elip(0,-1,8,8,K.noche)},{s:reb(q),a:q})}});
    },{a:en})
  }else if(!desde("d1")){ /* ---- escuela ---- */
    calle(G,v);const est=desde("c3");if(!est){escuela(G,388,760,false,t);const q=lim((t-L.c1.a+.1)/(L.c2.b+.35-L.c1.a));andando(G,mez(-30,300,q),806,t,{s:.92,paso:t*8.5,mochila:1});G.flecha(120,640,356,664,60,sua(p("c2",.1,.6)),K.va,10)}else{escuela(G,mez(388,290,sua(p("c3",-.1,.5))),800,true,t);const q=p("c4",.1,.4);G.con(372,612,()=>{G.forma("M0 34C-30 4-24-22 0-22S30 4 0 34Z","#0d7f78");G.elip(0,-1,8,8,"#fff")},{s:reb(q)*1.15,a:q})}
    if(desde("c2")&&!est)cinta([["Я иду́ в шко́л",B],["у",K.va,{s:1.12+.08*Math.sin(t*6)}]],190,60,sale(p("c2",-.1,.3)));if(desde("c4"))cinta([["Я в шко́л",B],["е",K.esta,{s:1.12+.08*Math.sin(t*6)}]],190,66,sale(p("c4",-.1,.3)))
  }else if(!desde("e1")){ /* ---- parque ---- */
    parque(G,v,t);const mov=desde("d5");if(!mov){if(desde("d3"))sentado(G,356,724,t,{s:.8*reb(p("d3",0,.4)),mira:Math.sin(t)*.6})}else{const q=lim((t-L.d5.a)/(L.d6.b+.5-L.d5.a));andando(G,mez(-60,300,q),812,t,{s:.95,paso:t*8.5})}
    if(desde("d2")&&!desde("d4"))cinta([["парк",B],...(desde("d3")?[["е",K.esta,{s:reb(p("d3",1.1,.4))||.01,a:p("d3",1.1,.2)}]]:[])],190,78,sale(p("d2",-.1,.3)));
    if(desde("d4")&&!mov)cinta([["Я в па́рк",B],["е",K.esta,{s:1.12+.08*Math.sin(t*6)}]],190,66);
    if(mov){if(!desde("d6"))cinta([["парк",B]],190,78);else{cinta([["Я иду́ в парк",B]],190,62);G.fuente(62);const an=c.measureText("Я иду́ в парк").width;const q=p("d6",1,.4);c.setLineDash([7,7]);c.strokeStyle=K.va;c.lineWidth=3.5;c.globalAlpha=q;c.strokeRect(270+an/2+7,146,32,48);c.setLineDash([]);c.globalAlpha=1}}
  }else if(!desde("f1")){ /* ---- reto ---- */
    tejado(G,v,t);const dos=desde("e4"),rk=dos?"e6":"e3",qk=dos?"e5":"e2",ok=desde(rk),hue=L[rk].a-L[qk].b,cu=lim((t-L[qk].b)/Math.max(.1,hue-.15));
    if(!dos)sentado(G,350,522,t,{s:.72,mira:Math.sin(t*1.4)*.7});else{const q=lim((t-L.e5.a)/(L.e6.b-L.e5.a+.3));G.con(0,0,()=>{for(let i=0;i<9;i++)G.rect(176+i*6.6,770-i*31,62,6,"#c9a27c");G.traza("M170 800L232 520M236 800L292 520","#a2754f",8)});andando(G,mez(140,252,q),mez(806,560,sua(q)),t,{s:.66,paso:t*7,r:-.62*lim(q*5)*lim((1-q)*8)})}
    const raiz=dos?"Кот идёт на кры́ш":"Кот на кры́ш",fin=dos?"у":"е",col=dos?K.va:K.esta;
    if(desde(qk))cinta([[raiz,B],ok?[fin,col,{s:reb(p(rk,.1,.45))||.01}]:["_",K.crema,{a:.5+.5*Math.sin(t*7)}]],190,dos?52:62,sale(p(qk,-.1,.3)));else G.renglon([[dos?"Otra más":"Te toca",B]],270,190,84,{w:800});
    if(desde(qk)){[["у","va",K.va,160],["е","ya está",K.esta,380]].forEach(([l,d,co,x],i)=>{const bien=(i===1)!==dos,a=ok&&!bien?.22:1;G.con(x,316,()=>{G.rect(-86,-46,172,92,ok&&bien?co:"#0d1a24",14);c.strokeStyle=co;c.lineWidth=5;c.beginPath();c.roundRect(-86,-46,172,92,14);c.stroke();G.renglon([[l,ok&&bien?K.tinta:co]],0,2,48);G.renglon([[d,ok&&bien?K.tinta:"#d8e4e6"]],0,32,22,{w:600})},{a,s:ok&&bien?1+.1*Math.sin(p(rk,.1,.5)*Math.PI):reb(p(qk,.15+i*.12,.4))})});
      if(!ok&&cu>0){c.strokeStyle="#ffffff30";c.lineWidth=8;c.beginPath();c.arc(270,316,20,0,TAU);c.stroke();c.strokeStyle="#fff";c.beginPath();c.arc(270,316,20,-TAU/4,-TAU/4+TAU*(1-cu));c.stroke()}}
  }else{ /* ---- cierre ---- */
    cuarto(G,v);const d=L.f1.b-L.f1.a;[["у","¿A dónde?","se mueve",K.va,0],["е","¿Dónde?","ya está",K.esta,1]].forEach(([l,q,s,co,i])=>{const z=p("f1",.15+i*d*.48,.45);G.con(i?396:144,290,()=>{G.rect(-112,-150,224,300,co,18);G.renglon([[l,K.tinta]],0,-8,140);G.renglon([[q,K.tinta]],0,64,40,{w:800});G.renglon([[s,K.tinta]],0,104,25,{w:600})},{s:reb(z)||.01,a:z,r:(i?1:-1)*.03})});
    const abre=p("f2",2.2,.2);enCaja(G,270,812,t,{s:1.35,dur:abre<1?1:0,ojo:abre<1?0:1,mira:0,oreja:abre>=1?Math.sin(t*14)*lim(1-(t-L.f2.a-2.4)):0});if(abre<1)for(let i=0;i<3;i++){const q=((t*.45+i/3)%1);G.renglon([["z","#eaf4f2"]],352+q*52,620-q*86,24+q*26,{a:Math.sin(q*Math.PI)})}}
  /* paso de una escena a otra */
  for(const k of ["b1","c1","c3","d1","e1","f1"]){const q=(t-(L[k].a-.12))/.26;if(q>-1&&q<1){const a=1-Math.abs(q);G.rect(v.x,v.y,v.w,v.h,`rgba(13,26,36,${a*a})`)}}
};

/* ---------- reproductor ---------- */
const EC=ESTUDIOC({K,lim,mez,sua,sale,reb,TAU,parpadeo,cuarto,ventana,calle,parque,cajaAtras,cajaDelante});
function prepara(C){if(!C.L){C.L=Object.fromEntries(C.lineas.map(l=>[l.k,l]));if(C.esc)EC.prepara(C)}return C}
function pinta(cv,C,t,sub=true){prepara(C);const c=cv.getContext("2d"),w=cv.width,hh=cv.height,e=Math.min(w/AN,hh/AL),ox=(w-AN*e)/2,oy=(hh-AL*e)/2;c.setTransform(e,0,0,e,ox,oy);c.globalAlpha=1;const v={x:-ox/e-2,y:-oy/e-2,w:w/e+4,h:hh/e+4},G=pincel(c);C.esc?EC.escena(G,C,t,v):E[C.id](G,C,t,v);if(sub)subtitulo(G,C,t)}
function tarjeta(C){
  const a=document.createElement("article");a.className="s s-v s-p";a.dataset.id="c-"+C.id;
  a.innerHTML=`<div class="vert"><canvas></canvas><button class="gesto" aria-label="Reproducir o pausar: ${h(C.t)}"><span class="play">${ICO.play}</span></button><input class="avance" type="range" min="0" max="${C.dura}" step="0.1" value="0" aria-label="Avance"></div><div class="bajo"><div><b>${h(C.t)}</b><span lang="ru">${h(C.d)}</span></div><button data-otra>Otra vez</button><button data-pr>${(C.ir||"").startsWith("#leer")?"Leer":"Practicar"}</button></div>`;
  const cv=$("canvas",a),au=new Audio(),pl=$(".play",a),av=$(".avance",a);let url="",baja=null;
  /* entero en memoria: así funciona sin conexión y se puede avanzar */
  const carga=()=>baja??=fetch("./cortos/"+C.mp3).then(r=>{if(!r.ok)throw 0;return r.blob()}).then(b=>{if(fuera)return;url=URL.createObjectURL(b);au.src=url}).catch(()=>{baja=null;throw 0});let id=0,t0=0,r0=0,dentro=false,fuera=false;carga().catch(()=>{});
  const ahora=()=>{const q=au.currentTime;if(au.paused)return q;const n=performance.now();if(q!==t0){t0=q;r0=n}return Math.min(C.dura,t0+Math.min(.25,(n-r0)/1e3))};
  const mide=()=>{const b=cv.parentNode.getBoundingClientRect(),d=Math.min(2.5,devicePixelRatio||1);const w=Math.round(b.width*d),q=Math.round(b.height*d);if(w&&(cv.width!==w||cv.height!==q)){cv.width=w;cv.height=q;una()}};
  const una=()=>{if(cv.width)pinta(cv,C,au.currentTime||(au.paused&&!dentro?1:0))},gira=()=>{cancelAnimationFrame(id);const f=()=>{const t=ahora();pinta(cv,C,t);av.value=t;if(!au.paused)id=requestAnimationFrame(f)};f()};
  const ro=new ResizeObserver(mide);ro.observe(cv.parentNode);document.fonts.ready.then(una);
  const corre=async()=>{try{if(!url)await carga();if(dentro)await au.play()}catch(e){pl.hidden=false;if(!url)aviso("No pude cargar este corto. Revisa la conexión.")}};au.onplay=()=>{pl.hidden=true;gira()};au.onpause=()=>{pl.hidden=false;una()};
  $(".gesto",a).onclick=()=>{if(au.ended)au.currentTime=0;au.paused?corre():au.pause()};av.oninput=()=>{au.currentTime=+av.value;una()};
  $("[data-otra]",a).onclick=()=>{au.currentTime=0;corre()};$("[data-pr]",a).onclick=()=>location.hash=C.ir||"#tema/"+C.tema;
  a.entra=()=>{dentro=true;pl.hidden=false;if(solo()&&activo())corre()};a.inicio=()=>{au.currentTime=0};a.sale=()=>{dentro=false;au.pause()};a.suelta=()=>{au.pause();cancelAnimationFrame(id);ro.disconnect();fuera=true;if(url)URL.revokeObjectURL(url)};return a}
/* dirección directa: #corto/caja. Al deslizar siguen los demás. */
function pantalla(id){
  const i=Math.max(0,D.cortos.findIndex(c=>c.id===id)),otros=D.cortos.filter((c,k)=>k!==i),cuando=c=>S.vistos["c-"+c.id]?.[1]||0,yo=D.cortos[i],/* si es una serie, primero los capítulos que siguen */sig=otros.filter(c=>yo.s&&c.o>yo.o).sort((a,b)=>a.o-b.o),l=[yo,...sig,...otros.filter(c=>!sig.includes(c)&&!(c.pre&&!cuando({id:c.pre})&&!(yo.s&&c.o<yo.o))).sort((a,b)=>cuando(a)-cuando(b))];document.body.classList.add("inm");M.innerHTML=`<h1 class="oculto">Cortos</h1><div id="muro"></div><button class="vol" data-ir="#cortos">Todos los cortos</button>`;M.onclick=irA;const W=$("#muro");let act=null;const hechas=[];
  const ob=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting&&e.target!==act){if(act)act.sale();act=e.target;act.entra();visto(act.dataset.id);pon()}},{root:W,threshold:.6});
  const pon=()=>{while(hechas.length<l.length&&hechas.length<hechas.indexOf(act)+3){const a=tarjeta(l[hechas.length]);hechas.push(a);W.append(a);ob.observe(a)}};pon();
  limpiar.push(()=>{ob.disconnect();hechas.forEach(a=>{a.sale();a.suelta()});document.body.classList.remove("inm")})}
const visto=id=>{S.vistos[id]=[(S.vistos[id]?.[0]||0)+1,Date.now()/1e3];manda("/api/visto",{id})};
/* todos, con portada y por secciones */
const SEC=[["tren","Serie: El tren nocturno"],["faro","Segunda temporada: El secreto del faro"],["historia","Historias"],["","Gramática"],["vida","Para la vida diaria"],["sonido","Cómo suena"],["truco","Trucos de vocabulario"],["pelea","Juegos de pelea"],["moba","MOBA"],["tiros","Shooters"],["bloques","Minecraft y Hytale"],["gamer","Jerga gamer"],["calle","De la calle"],["curioso","Curiosidades"]];
function lista(){
  M.onclick=irA;M.innerHTML=`<div class="barra" style="max-width:none"><button class="btn sec" data-ir="#camino">Volver</button></div><div class="cab"><div><h1>Cortos</h1><p>Una idea por video, explicada en español. También salen en Descubrir.</p></div></div><div class="ctn">${SEC.map(([g,n],i)=>`<button data-sec="${i}">${n}</button>`).join("")}</div>${SEC.map(([g,n])=>{const l=D.cortos.map((c,i)=>[c,i]).filter(([c])=>(c.g||"")===g);return l.length?`<h2 class="ctg" id="ct-${SEC.findIndex(q=>q[0]===g)}">${n}</h2><div class="cts">${l.map(([c,i])=>`<button data-ir="#corto/${c.id}"><canvas width="324" height="496" data-i="${i}" aria-hidden="true"></canvas><b>${h(c.t)}</b><span lang="ru">${h(c.d)}</span></button>`).join("")}</div>`:""}).join("")}`;
  M.querySelectorAll("[data-sec]").forEach(b=>b.onclick=()=>$("#ct-"+b.dataset.sec).scrollIntoView({block:"start"}));document.fonts.ready.then(()=>M.querySelectorAll(".cts canvas").forEach(cv=>{const C=prepara(D.cortos[cv.dataset.i]),l=C.lineas.find(l=>l.v!=="e"),t=C.esc?l.b-.1:C.L.a4.b,g=document.createElement("canvas");g.width=324;g.height=576;pinta(g,C,t,false);cv.getContext("2d").drawImage(g,0,-42)}))}
/* el texto de una historia: cada frase con su voz y cada palabra con su significado */
function leer(id){
  const i=D.cortos.findIndex(c=>c.id===id),C=D.cortos[i];if(!C||!C.lineas.some(l=>l.es)){location.replace("#cortos");return}
  const ls=C.lineas.filter(l=>l.es).map(l=>({ru:l.dice,es:l.es,v:l.v})),otra=D.cortos.filter(c=>c.g===C.g),sig=otra[(otra.indexOf(C)+1)%otra.length];
  M.onclick=irA;M.innerHTML=`<div class="barra"><button class="btn sec" data-ir="#cortos">Volver</button></div><div class="hoja"><h1 lang="ru">${ver(C.d)}</h1><p class="es" style="margin:6px 0 16px">${h(C.t)}. Toca una palabra para ver qué significa.</p><div class="fila" style="margin-bottom:12px"><button class="btn" data-todo>Escuchar completo</button><button class="btn sec" data-ir="#corto/${C.id}">Ver el corto</button></div>${lineas(ls)}<div class="fila" style="margin-top:22px"><button class="btn sec" data-ir="#corto/${sig.id}">${C.s?(sig.n>C.n?"Capítulo siguiente: ":"Volver al principio: "):"Otra historia: "}${h(sig.t)}</button></div></div>`;
  $("[data-todo]",M).onclick=e=>{e.stopPropagation();todo(ls)}}
return {pinta,tarjeta,pantalla,lista,leer}})();
