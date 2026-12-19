"""Une las voces de un corto, pone música y efectos propios y guarda cortos/ID.mp3 y los tiempos en contenido/cortos.json.
Uso: python3 fuente/mezclar.py (hacen falta ffmpeg y numpy, y que las voces ya estén en audio/)."""
import hashlib, json, os, subprocess, sys
import numpy as np
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); sys.path[:0]=[B,os.path.join(B,"fuente")]
import cortos, taller
SR=44100; rng=np.random.default_rng(7)
def lee(r):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",r,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
    m=np.abs(x)>.012*max(1e-6,np.abs(x).max())*1.6; i=np.flatnonzero(m); x=x[max(0,i[0]-int(.03*SR)):i[-1]+int(.09*SR)]
    v=np.abs(x)>.05*np.abs(x).max(); x*= .11/np.sqrt(np.mean(x[v]**2)); n=int(.02*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
t_=lambda d:np.arange(int(d*SR))/SR
def cuerda(f,d=1.6,am=.996):  # cuerda pulsada (Karplus-Strong)
    n=int(SR/f); b=rng.uniform(-1,1,n); b=(b+np.roll(b,1)+np.roll(b,2))/3; y=np.empty(int(d*SR)); 
    for k in range(0,len(y),n):
        m=min(n,len(y)-k); y[k:k+m]=b[:m]; b=am*.5*(b+np.roll(b,1))
    return y*np.exp(-t_(d)*1.6)[:len(y)]
def musica(d):
    y=np.zeros(int(d*SR)+SR*3); pa=60/92/2; ac=[[110,220,261.6,329.6],[87.3,174.6,261.6,349.2],[130.8,196,261.6,329.6],[98,196,246.9,293.7]]; pat=[0,2,3,2,1,2,3,2]; cache={}
    for i in range(int(d/pa)):
        f=ac[i//8%4][pat[i%8]]; k=cache.setdefault(f,cuerda(f)); a=int(i*pa*SR); y[a:a+len(k)]+=k*(.9 if i%8==0 else .55)
    y=y[:int(d*SR)]; y/=np.sqrt(np.mean(y**2)); n=int(1.2*SR); y[:n]*=np.linspace(0,1,n); y[-2*n:]*=np.linspace(1,0,2*n); return y
def ruido(d,f0,f1):
    t=t_(d); r=rng.normal(0,1,len(t)); o=np.empty_like(r); s=0.
    c=np.linspace(f0,f1,len(t)); al=1-np.exp(-2*np.pi*c/SR)
    for i in range(len(r)): s+=al[i]*(r[i]-s); o[i]=s
    return o/np.abs(o).max()*np.sin(np.pi*t/d)**1.5
FX={"salto":lambda:ruido(.6,500,3800)*.20,"caja":lambda:(np.sin(2*np.pi*(95*t_(.22)-110*t_(.22)**2))*np.exp(-t_(.22)*17)*.42),"pop":lambda:np.sin(2*np.pi*(420*t_(.11)+2400*t_(.11)**2))*np.exp(-t_(.11)*32)*.20,
"tic":lambda:np.sin(2*np.pi*1250*t_(.05))*np.exp(-t_(.05)*95)*.10,"bien":lambda:sum(np.pad(np.sin(2*np.pi*f*t_(.7))*np.exp(-t_(.7)*6),(int(k*.09*SR),int((2-k)*.09*SR))) for k,f in enumerate([659.3,784,1046.5]))*.075}
def efectos(L):
    d=L["a2"]["b"]-L["a2"]["a"]; j=L["a2"]["a"]+d*.22; f=L["f1"]; yield from [(j-.05,"salto"),(j+.78,"caja"),(.15,"pop")]
    for k in ("a4","b3","b5","c2","c4","d4"): yield L[k]["a"]-.05,"pop"
    yield L["d3"]["a"]+1.1,"pop"; yield f["a"]+.15,"pop"; yield f["a"]+.15+(f["b"]-f["a"])*.48,"pop"
    for q,r in (("e2","e3"),("e5","e6")):
        x=L[q]["b"]+.25
        while x<L[r]["a"]-.3: yield x,"tic"; x+=.5
        yield L[r]["a"]+.05,"bien"
def mezcla(c):
    pz=[np.zeros(int(.9*SR))]; t=.9
    for l in c["lineas"]:
        r=taller.ruta_audio(l["dice"],l["v"])
        if not os.path.exists(r): raise SystemExit("Falta la voz: "+l["dice"])
        x=lee(r)*(1.12 if l["v"]!="e" else 1); l["a"]=round(t,3); t+=len(x)/SR; l["b"]=round(t,3); t+=l["p"]; pz+=[x,np.zeros(int(l["p"]*SR))]; t=sum(map(len,pz))/SR
    v=np.concatenate(pz); d=len(v)/SR; c["dura"]=round(d,2); env=np.convolve(np.abs(v)[::100],np.ones(130)/130,"same"); duck=1-.45*np.clip(np.interp(np.arange(len(v)),np.arange(len(env))*100,env)/.06,0,1)
    y=v+musica(d)[:len(v)]*.021*duck
    for x,k in efectos({l["k"]:l for l in c["lineas"]}):
        f=FX[k](); a=max(0,int(x*SR)); y[a:a+len(f)]+=f[:len(y)-a]
    y=np.tanh(y*1.5)/1.1; tmp=os.path.join(B,"cortos",c["id"]+"_.mp3"); os.makedirs(os.path.join(B,"cortos"),exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5:LRA=9","-ar",str(SR),"-b:a","96k",tmp],input=y.astype(np.float32).tobytes(),check=True)
    # el nombre lleva una huella: si el sonido cambia, los teléfonos bajan el nuevo
    c["mp3"]=c["id"]+"-"+hashlib.sha1(open(tmp,"rb").read()).hexdigest()[:8]+".mp3"
    for f in os.listdir(os.path.join(B,"cortos")):
        if f.startswith(c["id"]+"-") and f!=c["mp3"]: os.remove(os.path.join(B,"cortos",f))
    os.replace(tmp,os.path.join(B,"cortos",c["mp3"])); print(c["id"],c["dura"],"s")
if __name__=="__main__":
    cortos.guardar(os.path.join(B,"contenido"))
    for c in cortos.CORTOS: mezcla(c)
    json.dump(cortos.CORTOS,open(os.path.join(B,"contenido","cortos.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
