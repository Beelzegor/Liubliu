"""Une las voces de un corto, pone efectos propios (sin música de fondo) y guarda cortos/ID.mp3 y los tiempos en contenido/cortos.json.
Uso: python3 fuente/mezclar.py (hacen falta ffmpeg y numpy, y que las voces ya estén en audio/)."""
import hashlib, json, os, re, subprocess, sys
import numpy as np
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); sys.path[:0]=[B,os.path.join(B,"fuente")]
import cortos, taller
SR=44100; rng=np.random.default_rng(7)
# cada personaje de las historias tiene su tono
TONO={"gato":1.1,"gata":1.07,"perro":.98,"oso":.83,"raton":1.27,"abuela":.88,"zorra":.93,"liebre":1.21,"tigre":.76,"foca":1.36}
def lee(r,tono=1):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",r,*(["-af",f"aresample={SR},asetrate={int(SR*tono)},aresample={SR},atempo={1/tono:.4f}"] if tono!=1 else []),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
    m=np.abs(x)>.012*max(1e-6,np.abs(x).max())*1.6; i=np.flatnonzero(m); x=x[max(0,i[0]-int(.03*SR)):i[-1]+int(.09*SR)]
    v=np.abs(x)>.05*np.abs(x).max(); x*= .11/np.sqrt(np.mean(x[v]**2)); n=int(.02*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
t_=lambda d:np.arange(int(d*SR))/SR
def ruido(d,f0,f1):
    t=t_(d); r=rng.normal(0,1,len(t)); o=np.empty_like(r); s=0.
    c=np.linspace(f0,f1,len(t)); al=1-np.exp(-2*np.pi*c/SR)
    for i in range(len(r)): s+=al[i]*(r[i]-s); o[i]=s
    return o/np.abs(o).max()*np.sin(np.pi*t/d)**1.5
FX={"toque":lambda:np.sin(2*np.pi*(390*t_(.09)+1500*t_(.09)**2))*np.exp(-t_(.09)*42)*.11,"salto":lambda:ruido(.6,500,3800)*.20,"caja":lambda:(np.sin(2*np.pi*(95*t_(.22)-110*t_(.22)**2))*np.exp(-t_(.22)*17)*.42),"pop":lambda:np.sin(2*np.pi*(420*t_(.11)+2400*t_(.11)**2))*np.exp(-t_(.11)*32)*.20,
"bien":lambda:sum(np.pad(np.sin(2*np.pi*f*t_(.7))*np.exp(-t_(.7)*6),(int(k*.09*SR),int((2-k)*.09*SR))) for k,f in enumerate([659.3,784,1046.5]))*.075}
def efectos(L):
    d=L["a2"]["b"]-L["a2"]["a"]; j=L["a2"]["a"]+d*.22; f=L["f1"]; yield from [(j-.05,"salto"),(j+.78,"caja"),(.15,"pop")]
    for k in ("a4","b3","b5","c2","c4","d4"): yield L[k]["a"]-.05,"pop"
    yield L["d3"]["a"]+1.1,"pop"; yield f["a"]+.15,"pop"; yield f["a"]+.15+(f["b"]-f["a"])*.48,"pop"
    for r in ("e3","e6"): yield L[r]["a"]+.05,"bien"
def efectos2(c):
    """Un toque suave por rótulo o carta que entra, y acierto en cada reto."""
    L={l["k"]:l for l in c["lineas"]}
    def T(s):
        m=re.match(r"([a-z]\d+)(\.b)?([+-][\d.]+)?$",s); return L[m[1]]["b" if m[2] else "a"]+float(m[3] or 0)
    v=[]
    for k,e in enumerate(c["esc"]):
        ini=T(e["d"]) if k else 0
        for x in e["e"]:
            if x["q"]=="reto": yield T(x["r"])+.05,"bien"; continue
            if x["q"]=="ani" and x.get("p")=="cae": yield T(x["de"])+.42,"caja"; continue
            if x["q"]=="piezas": v+=[T(q[3]) for q in x["l"] if len(q)>3]
            elif x["q"] in("carta","tacha","flecha") or x["q"] in("tira","obj") and x.get("de") and not x.get("m"): v.append(T(x["de"]) if x.get("de") else ini)
    u=-9
    for t in sorted(v):
        if t-u>.22: yield max(0,t-.04),"toque"; u=t
def mezcla(c):
    pz=[np.zeros(int(.9*SR))]; t=.9
    for l in c["lineas"]:
        r=taller.ruta_audio(l["dice"],l["v"])
        if not os.path.exists(r): print("falta la voz:",c["id"],l["dice"]); return False
        x=lee(r,TONO.get(l.get("q"),1))*(1.12 if l["v"]!="e" else 1); l["a"]=round(t,3); t+=len(x)/SR; l["b"]=round(t,3); t+=l["p"]; pz+=[x,np.zeros(int(l["p"]*SR))]; t=sum(map(len,pz))/SR
    v=np.concatenate(pz); d=len(v)/SR; c["dura"]=round(d,2); y=v.copy()
    for x,k in (efectos2(c) if "esc" in c else efectos({l["k"]:l for l in c["lineas"]})):
        f=FX[k](); a=max(0,int(x*SR)); y[a:a+len(f)]+=f[:len(y)-a]
    y=np.tanh(y*1.5)/1.1; tmp=os.path.join(B,"cortos",c["id"]+"_.mp3"); os.makedirs(os.path.join(B,"cortos"),exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=9","-ar",str(SR),"-b:a","96k",tmp],input=y.astype(np.float32).tobytes(),check=True)
    # el nombre lleva una huella: si el sonido cambia, los teléfonos bajan el nuevo
    c["mp3"]=c["id"]+"-"+hashlib.sha1(open(tmp,"rb").read()).hexdigest()[:8]+".mp3"
    for f in os.listdir(os.path.join(B,"cortos")):
        if f.startswith(c["id"]+"-") and f!=c["mp3"]: os.remove(os.path.join(B,"cortos",f))
    os.replace(tmp,os.path.join(B,"cortos",c["mp3"])); print(c["id"],c["dura"],"s"); return True
if __name__=="__main__":
    cortos.guardar(os.path.join(B,"contenido"))
    listos=[c for c in cortos.CORTOS if mezcla(c)]  # los que aún no tienen todas las voces se quedan fuera
    json.dump(listos,open(os.path.join(B,"contenido","cortos.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
