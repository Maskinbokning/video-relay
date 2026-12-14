import numpy as np, wave
SR=48000; DUR=19.8
N=int(SR*DUR); mix=np.zeros(N)
rng=np.random.default_rng(1)
def T(d): return np.arange(int(SR*d))/SR
def add(sig,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i<N: mix[i:j]+=sig[:j-i]*g
def env(n,a=0.005,r=0.1):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/max(r,1e-4)); return e
def lp(x,a):  # one-pole lowpass, a in 0..1 (vectorized via cumulative approach)
    y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
def lp_fast(x,k):
    k=int(max(1,k)); c=np.convolve(x,np.ones(k)/k,'same'); return c
def noise(d): return rng.standard_normal(int(SR*d))
def tone(f,d,shape='sin'):
    t=T(d); ph=2*np.pi*np.cumsum(np.broadcast_to(f,t.shape))/SR if np.ndim(f) else 2*np.pi*f*t
    return np.sin(ph) if shape=='sin' else np.sign(np.sin(ph))
# --- sfx ---
def whoosh(d=0.55):
    n=noise(d); t=T(d)
    lo=lp_fast(n,30); hi=n-lp_fast(n,6)
    e=np.sin(np.pi*np.clip(t/d,0,1))**2
    return (lo*1.6+hi*0.3)*e*0.5
def boing(f0=600,d=0.25):
    t=T(d); f=f0*(1+0.6*np.exp(-t*20))*(1+0.05*np.sin(2*np.pi*18*t)); return tone(f,d)*env(len(t),0.002,0.08)*0.5
def fwoosh(d=0.6,g=1.0):
    n=noise(d); t=T(d); b=lp_fast(n,12)
    e=np.minimum(1,t/0.03)*np.exp(-t/0.22)
    thump=np.sin(2*np.pi*(90*np.exp(-t*6))*t)*np.exp(-t/0.12)
    return (b*1.4*e+thump*0.6)*0.6*g
def clink(f=2900,d=0.35):
    t=T(d); s=sum(np.sin(2*np.pi*f*m*t)*a for m,a in ((1,1),(1.52,0.6),(2.31,0.4),(3.1,0.2)))
    return s*env(len(t),0.001,0.07)*0.22
def knock(d=0.08):
    t=T(d); return (np.sin(2*np.pi*180*t)+lp_fast(noise(d),4)*0.4)*env(len(t),0.001,0.02)*0.35
def ring(d=0.35):
    t=T(d); f=np.where((t*22)%1<0.5,1300,1650); return tone(f,d)*0.16*np.minimum(1,(d-t)/0.03)
def beep(d=0.18,f=3100):
    t=T(d); return tone(f,d,'sq')*0.12*np.minimum(1,t/0.005)*np.minimum(1,(d-t)/0.01)
def click():
    t=T(0.05); return (noise(0.05)-lp_fast(noise(0.05),3))*np.exp(-t/0.006)*0.6
def spray(d):
    n=noise(d); h=n-lp_fast(n,3); t=T(d)
    e=np.minimum(1,t/0.08)*np.minimum(1,(d-t)/0.4)
    gurgle=lp_fast(noise(d),40)*3*(1+0.5*np.sin(2*np.pi*7*t))
    return (h*0.25+gurgle*0.25)*e
def splash():
    d=0.5; t=T(d); n=noise(d); return (lp_fast(n,6)*1.2+(n-lp_fast(n,3))*0.3)*env(len(t),0.003,0.12)*0.7
def zap():
    d=0.35; t=T(d); return (tone(120+60*np.sin(2*np.pi*30*t),d,'sq')*0.15+noise(d)*0.08)*np.exp(-t/0.12)
def sizzle(d=0.9):
    n=noise(d); h=n-lp_fast(n,2); t=T(d); return h*0.25*np.minimum(1,t/0.05)*np.exp(-t/0.35)
def ding():
    d=1.2; t=T(d); s=sum(np.sin(2*np.pi*f*t)*a*np.exp(-t/(0.5/m)) for m,(f,a) in enumerate(((1568,1),(2349,0.5),(3136,0.3)),1))
    return s*0.22*np.minimum(1,t/0.002)
def squelch():
    d=0.18; t=T(d); f=300*np.exp(-t*8)+120; return (tone(f,d)*0.4+lp_fast(noise(d),5)*0.5)*env(len(t),0.003,0.05)*0.6
def step():
    d=0.08; t=T(d); return lp_fast(noise(d),10)*np.exp(-t/0.02)*0.5
def slurp():
    d=0.7; t=T(d); n=noise(d); b=n-lp_fast(n,2); m=(0.5+0.5*np.sin(2*np.pi*(9+6*t)*t))**3
    return b*m*0.3*np.sin(np.pi*t/d)
def clunk():
    d=0.15; t=T(d); return (np.sin(2*np.pi*140*t)+lp_fast(noise(d),6)*0.6)*np.exp(-t/0.04)*0.5
def chirp():
    d=0.09; t=T(d); return tone(3900,d)*0.22*np.minimum(1,t/0.003)*np.minimum(1,(d-t)/0.01)
def crackle(d, amp_fn):
    n=N; out=np.zeros(n); i0=int(1.3*SR); i1=int(13.2*SR)
    # sparse pops + soft roar
    idx=rng.integers(i0,i1,size=900)
    for i in idx:
        a=amp_fn(i/SR)
        if a<=0: continue
        L=int(SR*0.006); out[i:i+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(SR*0.0015))*0.25*a
    roar=lp_fast(rng.standard_normal(i1-i0),25)*2.0
    amps=np.array([amp_fn(t) for t in np.arange(i0,i1)/SR])
    out[i0:i1]+=roar*amps*0.12
    return out
import importlib.util,sys
sys.path.insert(0,'.')
spec=importlib.util.spec_from_file_location("sc","scene1.py"); sc=importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
fa=lambda t: min(1.0, sc.flame_at(t)/1.4)
mix+=crackle(DUR,fa)
add(whoosh(),0.0,1.0); add(boing(520),0.42); add(fwoosh(),1.30,1.0)
for c in sc.COINS: add(clink(2700+((hash(c)%5)*90)),c)
for k in np.arange(4.0,6.55,0.13):
    if (k*10)%3<2: add(knock(),k,0.6)
add(ring(),6.95); add(ring(),7.4)
for b in (10.4,10.7,11.0): add(beep(),b)
add(click(),11.38); add(spray(2.4),11.5,1.1); add(splash(),11.62); add(zap(),11.9,0.8)
add(sizzle(0.9),12.25); add(ding(),13.15)
for k in np.arange(14.6,16.8,np.pi/9): add(squelch(),k+0.08)
for k in np.arange(16.2,17.0,np.pi/11): add(step(),k+0.05,0.7)
add(clunk(),17.22); add(slurp(),17.55); add(chirp(),18.40); add(boing(700,0.2),18.80,0.6); add(fwoosh(0.5,0.7),18.95)
# --- music: plucky loop ---
def pluck(f,d=0.45):
    n=int(SR*d); p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.5*(buf[i%p]+buf[(i+1)%p])*0.996
    return out*0.25
bpm=118; beat=60/bpm
notes={'C4':261.6,'D4':293.7,'E4':329.6,'F4':349.2,'G4':392,'A4':440,'B4':493.9,'C5':523.3,'D5':587.3,'E5':659.3,'G3':196,'A3':220,'F3':174.6,'C3':130.8}
pl_cache={}
def P(nm):
    if nm not in pl_cache: pl_cache[nm]=pluck(notes[nm])
    return pl_cache[nm]
mel1=['C5','E4','G4','E4','A4','C5','G4','E4','F4','A4','C5','A4','G4','B4','D5','B4']
bass1=['C3','C3','A3','A3','F3','F3','G3','G3']
def music(t0,t1,mel,gain,hats=False):
    k=0; t=t0
    while t<t1-0.05:
        add(P(mel[k%len(mel)]),t,gain*0.7)
        if k%2==0: add(P(bass1[(k//2)%len(bass1)])*1.3,t,gain)
        if hats and k%2==1:
            d=0.05; add((noise(d)-lp_fast(noise(d),2))*np.exp(-T(d)/0.01)*0.15,t,gain)
        t+=beat/2; k+=1
music(0.0,7.0,mel1,0.55)
music(7.0,9.95,mel1,0.65,True)
mel2=['C5','G4','E5','C5','D5','B4','G4','D5','C5','E5','G4','C5','A4','C5','E5','D5']
music(11.7,18.3,mel2,0.55,True)
# master
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.05):]=np.linspace(1,0,int(SR*0.05)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
pcm=(mix*32767).astype(np.int16)
with wave.open('out/ep1.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok")
