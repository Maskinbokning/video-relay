import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np
s=Snd(13.2,seed=5)
def slurp(t): s.add(t,s.lp(s.noise(0.18,8),0.3)*2,0.15)
def plop(t,v=0.5): s.add(t,s.tone(220,0.3,12,f2=90),v); s.add(t,s.lp(s.noise(0.12,20),0.3)*2,v*0.5)
def tick(t): s.add(t,s.tone(2400,0.05,60),0.16)
for t in (0.1,0.35,0.6,3.45,3.6): slurp(t)
s.add(0.9,s.tone(500,0.35,4,f2=250),0.15)          # wobble/slide
plop(1.3)
for t in (1.85,2.0,2.3): tick(t)
s.whoosh(2.55,0.45,0.15); s.add(2.95,s.lp(s.noise(0.4,3,0.05),0.15)*3,0.2)
sz=s.noise(2.6,0.2,0.3); s.add(3.6,s.lp(sz,0.5),0.05)   # sizzle while melting
s.add(4.15,s.tone(700,0.25,6,f2=1100),0.12)           # realization
for t in (5.0,5.6,5.95): s.add(t,s.tone(380,0.3,5,f2=300),0.12)  # slide creaks
for t in (6.45,6.5,6.55,6.6,6.65): tick(t)
plop(6.43,0.7)
s.impact(6.72,0.9); s.thunder(6.74,0.5); s.add(6.74,s.lp(s.noise(1.1,0.8,0.03),0.25)*4,0.35)
for i in range(7): s.add(6.72+i*0.16,s.tone(60,0.25,14),0.5)
s.add(6.8,s.tone(300,0.5,3,f2=1400),0.25)              # boing launch
s.a[int(7.86*SR):int(7.9*SR)]*=np.linspace(1,0,int(0.04*SR)); s.a[int(7.9*SR):]*=0
s.add(8.55,s.tone(2200,0.15,20,f2=900),0.15)           # pinch "fft"
s.ding(8.62,0.22)
for t in (9.0,9.2): s.add(t,s.tone(2600,0.12,12,f2=3400),0.07)
s.whoosh(9.4,0.4,0.15)
s.add(9.95,s.tone(1900,0.6,0.5,f2=500),0.12)          # falling whistle
plop(10.55,0.7); s.add(10.57,s.noise(0.8,3,0.01)*np.linspace(1,0.1,int(0.8*SR)),0.2)
tick(12.08); tick(12.15)
s.add(12.3,s.lp(s.noise(0.5,4,0.02),0.12)*4,0.5); s.add(12.3,s.tone(90,0.5,4),0.4)  # FWUMP
fx=s.a[:int(13.2*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
import wave
w=wave.open("ep02_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
