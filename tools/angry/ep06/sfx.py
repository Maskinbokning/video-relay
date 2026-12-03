import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
D=12.3
s=Snd(D,seed=6)
def slam(t,v=0.6):
    s.impact(t,v); s.hit(t,v*0.6)
    for f in (320,487,733): s.add(t,s.tone(f,0.35,14),v*0.25)   # metallic clang
def slide(t,d=0.25,v=0.12):
    n=s.noise(d,4,0.02); s.add(t,s.lp(n,0.08)*3,v)
slide(-0.0,0.01); slam(0.0,0.7)
slide(0.85); slide(1.6,0.15); slam(1.75,0.65)
slide(2.3); slide(2.82,0.13); slam(2.95,0.85)
slide(3.5)
s.add(4.0,s.tone(700,0.3,8,f2=500),0.05)
for t in (5.2,5.32,5.4,5.46,5.5,5.53): s.add(t,s.tone(2400,0.05,60),0.16)
s.impact(5.56,0.9); s.thunder(5.58,0.5); s.add(5.58,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
for i in range(9): s.add(5.56+i*0.16,s.tone(60,0.25,14),0.5)
s.a[int(7.03*SR):int(7.09*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(7.09*SR):]*=0
s.add(7.5,s.tone(2200,0.15,20,f2=900),0.15); s.ding(7.56,0.22)
s.ding(9.0,0.18)                                         # elevator arrives: polite ding
s.add(9.1,s.tone(180,0.65,2,f2=140),0.08); slide(9.1,0.6,0.08)   # doors creak in
s.add(10.2,s.tone(150,0.3,4,f2=200),0.06); slide(10.2,0.3,0.07)  # back off
slide(12.08,0.22,0.15)                                   # slam -> loops into frame 0 clang
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
w=wave.open("ep06_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
