import numpy as np, wave, sys, soundfile as sf
sys.path.insert(0,'.')
import anim_truett as A
import anim_truett3 as C
import anim_truett2 as B
SR=44100; DUR=C.DUR; N=int(SR*DUR); OFF=0.1
rng=np.random.default_rng(9)
L=np.zeros(N); R=np.zeros(N); ML=np.zeros(N); MR=np.zeros(N)
T=np.arange(N)/SR
def lp(x,a):
    from scipy.signal import lfilter
    return lfilter([a],[1,-(1-a)],x)
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/max(att,1e-4))*np.exp(-t/dec)
def add(buf,sig,t,g=1.0,pan=0.0):
    bl,br=buf; i=int(t*SR); j=min(N,i+len(sig))
    if i>=N or j<=i: return
    s=sig[:j-i]*g; bl[i:j]+=s*(1-pan); br[i:j]+=s*(1+pan)
FX=(L,R); MU=(ML,MR)
# ---------- HOOK (0–2.6): sub hit, flicker buzz, tension drone, heartbeat
n=int(SR*2.1); t=np.arange(n)/SR
drone=(np.sin(2*np.pi*55*t)+0.5*np.sin(2*np.pi*82.4*t)+0.3*np.sin(2*np.pi*110*t*(1+0.002*np.sin(t*3))))*np.minimum(1,t/0.4)*0.35
add(FX,drone,0.0,0.7)
n=int(SR*2.5); t=np.arange(n)/SR
hit=np.sin(2*np.pi*(38+70*np.exp(-t*12))*t)*np.exp(-t/0.9)
add(FX,hit,0.0,1.0)
# electrical flicker buzz
for a,b in ((0.0,0.1),(0.15,0.19),(0.1,0.15)):
    n=int(SR*(b-a)); t=np.arange(n)/SR
    bz=np.sign(np.sin(2*np.pi*120*t))*0.15+rng.standard_normal(n)*0.08
    add(FX,bz*np.hanning(n),a,0.5)
def thump():
    n=int(SR*0.25); t=np.arange(n)/SR; return np.sin(2*np.pi*(48+30*np.exp(-t*25))*t)*env(n,0.002,0.07)
for tb in (0.55,0.78,1.25,1.48):
    add(FX,thump(),tb,0.55)
# whoosh into the cut
n=int(SR*0.6); t=np.arange(n)/SR; wh=lp(rng.standard_normal(n),0.15)*(t/0.6)**2.5
add(FX,wh,1.5,0.7)
# ---------- ambience (from cut)
amb=lp(rng.standard_normal(N),0.02); amb/=np.abs(amb).max()
ag=np.clip((T-2.0)/0.2,0,1)*np.clip(1-(T-8.4)/0.3,0,1)
L+=amb*0.10*ag; R+=np.roll(amb,900)*0.10*ag
hum=(np.sin(2*np.pi*120*T)*0.5+np.sin(2*np.pi*240*T)*0.2)*0.012*ag; L+=hum; R+=hum*0.8
# ---------- footsteps
def step():
    n=int(SR*0.18); x=lp(rng.standard_normal(n)*env(n,0.001,0.025),0.25)
    return x*0.9+np.sin(2*np.pi*90*np.arange(n)/SR)*env(n,0.001,0.04)*0.6
def time_of_phase(p):
    lo,hi=0,6
    for _ in range(50):
        m=(lo+hi)/2
        if A.phase_at(m)<p: lo=m
        else: hi=m
    return lo
k=0
while k+0.25<=A.P_END:
    for off in (0.25,0.75):
        p=k+off
        if p>A.P_END: break
        ts=time_of_phase(p)+OFF; x=A.X0+A.CYC*p
        if x>-250 and 2.1<ts<4.4: add(FX,step(),ts,0.5,float(np.clip((x-540)/700,-0.8,0.8)))
    k+=1
add(FX,step(),time_of_phase(A.P_END)+0.25+OFF,0.33)
# ---------- music: beat drops on the cut
bpm=92; beat=60/bpm; t0=C.HOOK_END
def kick():
    n=int(SR*0.35); t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.001,0.12)
def snare():
    n=int(SR*0.3); x=lp(rng.standard_normal(n),0.5)*env(n,0.001,0.07)
    return x*0.8+np.sin(2*np.pi*190*np.arange(n)/SR)*env(n,0.001,0.05)*0.5
def hat():
    n=int(SR*0.06); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*env(n,0.0005,0.012)
def keys(freqs,d,dec=1.6):
    n=int(SR*d); t=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs: s+=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)*np.exp(-t*3)
    return s*(1+0.15*np.sin(2*np.pi*4.5*t))*np.minimum(1,t/0.02)*np.exp(-t/dec)/len(freqs)
m2f=lambda m:440*2**((m-69)/12)
CH=[[57,60,64,67,71],[53,57,60,64,69],[50,53,57,60,65],[52,56,59,62,64]]
bar=0; tb=t0
while tb<8.4:
    add(MU,keys([m2f(m) for m in CH[bar%4]],beat*4),tb,0.22)
    add(MU,keys([m2f(CH[bar%4][0]-12)],beat*4)*1.5,tb,0.2)
    for b in range(4):
        te=tb+b*beat
        if te>=8.4: break
        if b==0: add(MU,kick(),te,0.6)
        if b==2 and te+beat*0.5<8.4: add(MU,kick(),te+beat*0.5,0.5)
        if b in (1,3): add(MU,snare(),te,0.38)
        for h in range(2):
            sw=0 if h==0 else beat*0.58
            if te+sw<8.4: add(MU,hat(),te+sw,0.16 if h==0 else 0.12,0.3)
    bar+=1; tb+=beat*4
# muffled during the walk, opens at the cut to medium (6.6)
ok=np.clip((T-4.3)/0.2,0,1)
ML[:]=lp(ML,0.08)*(1-ok)+ML*ok; MR[:]=lp(MR,0.08)*(1-ok)+MR*ok
# drop-out right before "Say it plain." for impact, back in after
gap=1-0.75*np.clip((T-7.05)/0.08,0,1)*np.clip(1-(T-8.1)/0.12,0,1)
# ---------- VO + ducking
VL=np.zeros(N)
for name,t0v in B.VO.items():
    x,sr=sf.read(f'vo/{name}_f.wav')
    if sr!=SR:
        import scipy.signal as ss; x=ss.resample_poly(x,SR,sr)
    i=int(t0v*SR); j=min(N,i+len(x)); VL[i:j]+=x[:j-i]
vo_env=np.convolve(np.abs(VL),np.ones(4410)/4410,'same'); duck=1-0.55*np.clip(vo_env/0.02,0,1)
mus=0.85*gap*duck
L+=ML*mus; R+=MR*mus
# slight room on VO
rev=np.zeros(N)
for d,g in ((0.031,0.25),(0.047,0.18),(0.073,0.12),(0.11,0.08)):
    rev[int(d*SR):]+=VL[:N-int(d*SR)]*g
vo=VL*1.0+lp(rev,0.3)
L+=vo*1.7; R+=vo*1.7
# vinyl crackle
cr=np.zeros(N); idx=rng.integers(int(2.1*SR),N,size=int(DUR*25)); cr[idx]=rng.uniform(-1,1,len(idx)); cr=lp(cr,0.4)
L+=cr*0.12; R+=np.roll(cr,333)*0.12
# ---------- title
n=int(SR*1.4); t=np.arange(n)/SR; ris=lp(rng.standard_normal(n),0.08)*(t/1.4)**2
add(FX,ris,7.0,0.0)
n=int(SR*3.5); t=np.arange(n)/SR
add(FX,np.sin(2*np.pi*(45+40*np.exp(-t*8))*t)*np.exp(-t/0.8),8.4,0.9)
add(FX,keys([m2f(m) for m in [45,57,60,64,67,71,76]],3.0)*1.6,8.4,0.55)
add(FX,keys([m2f(m) for m in [76,79,83]],2.0)*0.8,9.5,0.25,0.3)
n=int(SR*1.2); t=np.arange(n)/SR; add(FX,np.sin(2*np.pi*1318*t)*np.exp(-t/0.35)*0.3,9.5,0.5,-0.3)
tail=np.clip((DUR-T)/0.5,0,1); L*=tail; R*=tail
m=max(np.abs(L).max(),np.abs(R).max()); L/=m; R/=m
st=(np.stack([L,R],1)*32767*0.9).astype(np.int16)
w=wave.open('out/truett_test3.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('ok')
