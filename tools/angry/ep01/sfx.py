import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
s=Snd(25,seed=7)
T=Snd.T
# soft background music 0-12.0 and 19.6-23.0 : plucky chords
def pluck(f,d=0.5,v=0.06): return s.tone(f,d,6)*v + s.tone(f*2,d,9)*v*0.3
prog=[(261.6,329.6,392.0),(220.0,261.6,329.6),(174.6,220.0,261.6),(196.0,246.9,293.7)]
def music(t0,t1,vol=1.0):
    t=t0; i=0
    while t<t1:
        ch=prog[(i//4)%4]
        for j,f in enumerate(ch): s.add(t+j*0.04,pluck(f,0.6,0.05*vol))
        s.add(t,s.tone(ch[0]/2,0.5,4),0.06*vol)
        t+=0.3; i+=1
music(0.0,0.85)
def laugh(t):
    for i in range(4): s.add(t+i*0.13,s.tone(180+i*10,0.1,20),0.08)
laugh(0.15)
s.add(0.88,s.tone(800,0.12,15,f2=300),0.25); s.add(0.98,s.tone(300,0.25,8,f2=200),0.18)   # freeze "bwomp"
s.add(1.0,s.tone(1200,0.04,60),0.1)
def tap(t): s.add(t,s.lp(s.noise(0.03,80),0.6),0.35)
for t in (3.35,3.75,4.0,4.2,4.35): tap(t)
s.add(3.5,s.tone(330,0.15,10),0.15); s.add(3.65,s.tone(220,0.25,8),0.15)   # error beep
for t in (4.7,4.9): tap(t)
for t in (7.1,7.25,7.4,7.55,7.7,7.85): tap(t)
for i in range(6): s.add(7.5+i*0.17,s.tone(90,0.12,25),0.12)   # steps
s.add(8.6,s.tone(600,0.25,5,f2=900),0.08); s.add(9.5,s.tone(500,0.25,5,f2=300),0.08)
s.riser(9.8,2.0,0.10)
s.add(11.95,s.tone(1000,0.08,30),0.2); s.add(12.2,s.tone(160,0.6,3,f2=110),0.35); s.add(12.2,s.tone(155,0.6,3,f2=105),0.25)
for t in (12.9,12.95,13.0,13.05,13.1,13.15,13.2,13.25,13.3): s.add(t,s.tone(2400,0.04,60),0.14)
s.impact(13.4,0.9); s.thunder(13.42,0.45)
s.add(13.42,s.lp(s.noise(3.0,0.6,0.03),0.25)*4,0.28)
for i in range(18): s.add(13.4+i*0.17,s.tone(60,0.25,14),0.45)
s.add(13.4,s.tone(400,0.6,2,f2=1500)*0,0)
s.whoosh(16.9,0.6,0.2)
s.riser(17.7,0.8,0.14)
s.ding(18.5,0.35)
a0,a1=int(18.75*SR),int(19.15*SR); s.a[a0:a1]*=np.linspace(1,0.15,a1-a0)
s.a[int(19.15*SR):]*=0
s.add(19.2,s.tone(1500,0.12,25,f2=700),0.12)      # flame "fft"
s.add(20.3,s.tone(120,0.15,20),0.15)               # router set down
for t in (20.55,20.85): s.add(t,s.tone(300,0.06,40),0.1)
music(21.9,23.0,0.8)
s.add(23.0,s.tone(800,0.12,15,f2=300),0.25); s.add(23.1,s.tone(300,0.25,8,f2=200),0.18)
for t in (24.0,24.15,24.3,24.42,24.52): s.add(t,s.tone(2400,0.04,60),0.15)
s.add(24.62,s.lp(s.noise(0.35,5,0.01),0.15)*4,0.55); s.add(24.62,s.tone(70,0.38,6),0.6)
s.a[int(25*SR)-200:]*=0
fx=s.a[:int(25*SR)]
v=np.load("voice.npy")[:len(fx)]
mix=fx/max(1e-6,np.abs(fx).max())*0.55 + v*0.9
mix/=np.abs(mix).max()/0.95
w=wave.open("ep01_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
