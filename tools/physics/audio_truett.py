import numpy as np, wave, sys
sys.path.insert(0,'.')
import anim_truett as A
SR=44100; DUR=A.DUR; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(5)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N or j<=i: return
    s=sig[:j-i]*gain
    L[i:j]+=s*(1-pan)*0.5*2**0.5; R[i:j]+=s*(1+pan)*0.5*2**0.5
def lp(x,a):
    y=np.zeros_like(x); acc=0.0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/max(att,1e-4))*np.exp(-t/dec)
# --- city ambience
amb=rng.standard_normal(N); amb=lp(amb,0.02); amb/=np.abs(amb).max()
fade=np.minimum(1,np.arange(N)/SR/1.0)
amb_gain=np.where(np.arange(N)/SR<11.6,1.0,np.maximum(0,1-(np.arange(N)/SR-11.6)/0.4))
L+=amb*0.10*fade*amb_gain; R+=np.roll(amb,900)*0.10*fade*amb_gain
# lamp hum
t=np.arange(N)/SR
hum=(np.sin(2*np.pi*120*t)*0.5+np.sin(2*np.pi*240*t)*0.2)*0.012*amb_gain*fade
L+=hum; R+=hum*0.8
# distant car pass
n=int(SR*3.0); tt=np.arange(n)/SR; car=lp(rng.standard_normal(n),0.05)*np.sin(np.pi*tt/3.0)**2
add(car,0.6,0.25,-0.6)
# --- footsteps
def step():
    n=int(SR*0.18); x=rng.standard_normal(n)*env(n,0.001,0.025); x=lp(x,0.25)
    th=np.sin(2*np.pi*90*np.arange(n)/SR)*env(n,0.001,0.04)
    return (x*0.9+th*0.6)
def time_of_phase(p):
    lo,hi=0,6
    for _ in range(50):
        m=(lo+hi)/2
        if A.phase_at(m)<p: lo=m
        else: hi=m
    return lo
k=0
while True:
    for off in (0.25,0.75):
        p=k+off
        if p>A.P_END: break
        ts=time_of_phase(p)
        x=A.X0+A.CYC*p
        if x>-250: add(step(),ts,0.55,np.clip((x-540)/700,-0.8,0.8))
    if k+0.25>A.P_END: break
    k+=1
add(step(),time_of_phase(A.P_END)+0.25,0.35,0.0)
# --- music: original 88bpm boom-bap, starts at 1.0, opens at 4.6
bpm=88; beat=60/bpm; t0=1.0
def kick():
    n=int(SR*0.35); tt=np.arange(n)/SR; f=50+90*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.001,0.12)
def snare():
    n=int(SR*0.3); x=lp(rng.standard_normal(n),0.5)*env(n,0.001,0.07)
    return x*0.8+np.sin(2*np.pi*190*np.arange(n)/SR)*env(n,0.001,0.05)*0.5
def hat():
    n=int(SR*0.06); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*env(n,0.0005,0.012)
def keys(freqs,d):
    n=int(SR*d); tt=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        s+=np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*3)
    trem=1+0.15*np.sin(2*np.pi*4.5*tt)
    return s*trem*np.minimum(1,tt/0.02)*np.exp(-tt/1.6)/len(freqs)
def m2f(m): return 440*2**((m-69)/12)
CH=[[57,60,64,67,71],[53,57,60,64,69],[50,53,57,60,65],[52,56,59,62,64]]  # Am9 Fmaj9 Dm9 E7sus-ish
mus_L=np.zeros(N); mus_R=np.zeros(N)
def madd(sig,t,g,pan=0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    mus_L[i:j]+=sig[:j-i]*g*(1-pan); mus_R[i:j]+=sig[:j-i]*g*(1+pan)
bar=0; tb=t0
while tb<11.6:
    madd(keys([m2f(m) for m in CH[bar%4]],beat*4),tb,0.22)
    madd(keys([m2f(CH[bar%4][0]-12)],beat*4)*1.5,tb,0.18)
    for b in range(4):
        tbe=tb+b*beat
        if tbe<2.4 and b%2==1: pass
        if b in (0,) : madd(kick(),tbe,0.55)
        if b==2: madd(kick(),tbe+beat*0.5,0.45)
        if b in (1,3) and tbe>=2.4: madd(snare(),tbe,0.35)
        for h in range(2):
            sw=0.0 if h==0 else beat*0.58
            if tbe+sw>=1.6: madd(hat(),tbe+sw,0.12 if h else 0.16,0.3)
    bar+=1; tb+=beat*4
# filter: muffled until 4.6 then open
tt=np.arange(N)/SR
open_k=np.clip((tt-4.4)/0.4,0,1)
mL=lp(mus_L,0.06); mR=lp(mus_R,0.06)
mus_L=mL*(1-open_k)+mus_L*open_k; mus_R=mR*(1-open_k)+mus_R*open_k
mfade=np.clip((tt-1.0)/1.2,0,1)
L+=mus_L*mfade*0.9; R+=mus_R*mfade*0.9
# vinyl crackle
cr=np.zeros(N); idx=rng.integers(0,N,size=int(DUR*25)); cr[idx]=rng.uniform(-1,1,len(idx))
cr=lp(cr,0.4); L+=cr*0.15; R+=np.roll(cr,333)*0.15
# --- title: riser into hit + final held chord
n=int(SR*1.6); tt2=np.arange(n)/SR; ris=lp(rng.standard_normal(n),0.08)*(tt2/1.6)**2
add(ris,10.0,0.35)
n=int(SR*3.5); tt3=np.arange(n)/SR
boom=np.sin(2*np.pi*(45+40*np.exp(-tt3*8))*tt3)*np.exp(-tt3/0.8)
add(boom,11.6,0.9)
add(keys([m2f(m) for m in [45,57,60,64,67,71,76]],4.0)*1.6,11.6,0.55)
add(keys([m2f(m) for m in [76,79,83]],2.5)*0.8,13.0,0.25,0.3)
# sparkle on "Say it plain."
n=int(SR*1.2); tt4=np.arange(n)/SR
add(np.sin(2*np.pi*1318*tt4)*np.exp(-tt4/0.35)*0.3,13.0,0.5,-0.3)
# end fade
tail=np.clip((DUR-np.arange(N)/SR)/0.5,0,1)
L*=tail; R*=tail
m=max(np.abs(L).max(),np.abs(R).max()); L/=m; R/=m
st=(np.stack([L,R],1)*32767*0.9).astype(np.int16)
w=wave.open('out/truett_test.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print("audio ok")
