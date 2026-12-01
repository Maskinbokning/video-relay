import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
D=13.2
s=Snd(D,seed=4)
def beep(t,v=0.22): s.add(t,s.tone(2000,0.16,4),v); s.add(t,s.tone(4000,0.16,6),v*0.2)
def whirr(t,d,v=0.12):
    n=s.T(d); x=np.sign(np.sin(2*np.pi*95*n))*0.5+np.sin(2*np.pi*190*n); x*=np.minimum(1,n/0.05)*np.minimum(1,(d-n)/0.05); s.add(t,x,v)
def rip(t,v=0.4): n=s.noise(0.25,10,0.002); s.add(t,(n-s.lp(n,0.1))*1.5,v)
def rustle(t,v=0.15): n=s.noise(0.12,25,0.003); s.add(t,(n-s.lp(n,0.3)),v)
def tick(t,v=0.16): s.add(t,s.tone(2400,0.05,60),v)
for t in (0.0,0.4,4.25,4.55,11.42,11.72,12.95): beep(t)
for k in range(5): rustle(0.05+k*0.13,0.18)
rip(0.68,0.5)
s.whoosh(1.72,0.4,0.15)
tick(2.0,0.25); whirr(1.97,0.6,0.1)
s.add(2.56,s.tone(300,0.12,20,f2=900),0.2)   # thwip
s.hit(2.72,0.35); s.add(2.74,s.tone(900,0.25,12,f2=500),0.12)  # bonk
s.add(3.72,s.lp(s.noise(0.15,25,0.002),0.3)*3,0.5); s.add(3.72,s.tone(120,0.2,20),0.4)   # smack
whirr(3.78,0.45,0.1)
for t in (5.8,5.95,6.08,6.18,6.26,6.32): tick(t)
s.impact(6.42,0.9); s.thunder(6.44,0.5); s.add(6.44,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
for i in range(9): s.add(6.42+i*0.16,s.tone(60,0.25,14),0.5)
s.a[int(7.88*SR):int(7.94*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(7.94*SR):]*=0
s.add(8.45,s.tone(2200,0.15,20,f2=900),0.15); s.ding(8.52,0.22)
for j,f in enumerate((784,988,1318)): s.add(9.45+j*0.07,s.tone(f,0.2,10),0.08)   # ready chime
whirr(9.72,1.63,0.16)
for i in range(18): rustle(9.75+i*0.085+0.05,0.2)
s.add(10.37,s.lp(s.noise(0.5,4,0.01),0.4)*2,0.3)   # paper burns whoosh
s.add(11.35,s.tone(80,0.15,15),0.3); rustle(11.36,0.3)
for k in range(4): rustle(12.78+k*0.13,0.18)
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
w=wave.open("ep04_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
