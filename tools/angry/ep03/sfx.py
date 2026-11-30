import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
D=13.4
s=Snd(D,seed=9)
def tsss(t,d=0.7,v=0.35): n=s.noise(d,3.5,0.005); s.add(t,(n-s.lp(n,0.2))*1.2,v)
def plip(t,v=0.25): s.add(t,s.tone(1500,0.12,25,f2=600),v)
def tick(t,v=0.16): s.add(t,s.tone(2400,0.05,60),v)
def creak(t,d=0.4,v=0.18,f=180): 
    x=s.tone(f,d,1.5,f2=f*0.7); m=1+0.5*np.sign(np.sin(np.arange(len(x))/SR*2*np.pi*35)); s.add(t,x*m,v)
# soft hum at start
for j,f in enumerate((392,494,587)): s.add(0.0+j*0.03,s.tone(f,0.25,8),0.05)
plip(0.08); tsss(0.12)
creak(2.62,0.4,0.2); s.add(2.62,s.lp(s.noise(0.38,2,0.02),0.2)*2,0.12)
plip(3.28); tsss(3.32)
s.add(4.1,s.tone(500,0.15,15,f2=900),0.2); s.add(4.12,s.lp(s.noise(0.1,30),0.4),0.25)   # umbrella pop
for t in (4.72,5.12,5.57): tick(t,0.22); s.add(t,s.tone(900,0.08,30),0.1)
cr=s.noise(1.1,0.5,0.05); cr=cr*(np.random.default_rng(3).random(len(cr))>0.97); s.add(5.0,cr,0.4)  # crackle
plip(6.08); tsss(6.12,0.8,0.4)
for t in (6.4,6.55,6.68,6.78,6.86,6.93): tick(t)
s.impact(7.02,0.9); s.thunder(7.04,0.5); s.add(7.04,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
for i in range(9): s.add(7.02+i*0.16,s.tone(60,0.25,14),0.5)
tsss(7.5,0.4,0.25); tsss(8.15,0.4,0.25)
s.a[int(8.52*SR):int(8.58*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(8.58*SR):]*=0
s.add(9.3,s.tone(2200,0.15,20,f2=900),0.15); s.ding(9.38,0.22)
s.add(10.0,s.tone(1900,0.5,0.5,f2=700),0.08); plip(10.62,0.3)
creak(11.1,0.5,0.25,140); creak(11.55,0.6,0.3,110)
s.add(11.1,s.lp(s.noise(1.0,0.5,0.3),0.05)*3,0.25)
s.impact(12.12,0.8); s.add(12.12,s.lp(s.noise(0.9,2.5,0.01),0.35)*3,0.6)
tsss(12.5,0.9,0.3)
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
w=wave.open("ep03_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
