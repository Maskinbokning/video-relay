import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
D=12.3
s=Snd(D,seed=5)
def crunch(t,v=0.55):
    n=s.noise(0.18,30,0.001); s.add(t,(n-s.lp(n,0.15))*2.0,v); s.hit(t,v*0.7); s.add(t,s.tone(140,0.15,25),v*0.6)
def thump(t,v=0.18): s.add(t,s.tone(90,0.12,30),v)
crunch(0.0); crunch(1.9); crunch(2.9,0.7); crunch(10.22,0.6)
for k in range(4): thump(0.4+0.36*(k+1)); 
for k in range(2): thump(2.16+0.36*(k+1))
s.add(3.1,s.tone(700,0.3,8,f2=500),0.06)
for t in (5.8,5.95,6.08,6.18,6.26,6.32): s.add(t,s.tone(2400,0.05,60),0.16)
s.impact(6.42,0.9); s.thunder(6.44,0.5); s.add(6.44,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
for i in range(9): s.add(6.42+i*0.16,s.tone(60,0.25,14),0.5)
s.a[int(7.88*SR):int(7.94*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(7.94*SR):]*=0
s.add(8.45,s.tone(2200,0.15,20,f2=900),0.15); s.ding(8.52,0.22)
s.add(10.1,s.tone(200,0.1,30),0.15)          # plop
s.whoosh(10.3,0.45,0.3); s.add(10.3,s.tone(300,0.4,6,f2=1400),0.15)   # rocket up
s.impact(10.75,0.6); s.add(10.75,s.tone(180,0.3,12),0.4)              # ceiling BONK
s.add(11.15,s.tone(1800,1.15,0.6,f2=500),0.14)                        # falling whistle -> loops into the crunch
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
w=wave.open("ep05_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
