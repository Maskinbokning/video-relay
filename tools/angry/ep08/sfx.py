import sys; sys.path.insert(0,"/home/claude/facts")
from fxlib import Snd, SR
import numpy as np, wave
D=12.0
s=Snd(D,seed=8)
def splash(t,v=0.7):
    n=s.lp(s.noise(0.35,9,0.002),0.35); s.add(t,n*3,v*0.8); s.add(t,s.tone(320,0.18,14,f2=120),v*0.35); s.hit(t,v*0.3)
splash(0.0); splash(1.75,0.8)
s.add(1.45,s.lp(s.noise(0.3,4,0.05),0.2)*2,0.2)          # blowing
s.add(2.95,s.tone(900,0.25,8,f2=1500),0.12)              # slip whoop
s.impact(3.25,0.35); s.add(3.25,s.noise(1.3,1.6,0.01),0.22)   # TSSS hiss
for t in (5.2,5.32,5.4,5.46,5.5,5.53): s.add(t,s.tone(2400,0.05,60),0.16)
s.impact(5.56,0.9); s.thunder(5.58,0.5); s.add(5.58,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
s.add(5.6,s.tone(300,0.6,3,f2=1400),0.15)               # mug rockets up
for i in range(9): s.add(5.56+i*0.16,s.tone(60,0.25,14),0.5)
s.a[int(7.03*SR):int(7.09*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(7.09*SR):int(7.1*SR)]*=0
s.add(7.5,s.tone(2200,0.15,20,f2=900),0.15); s.ding(7.56,0.22)
s.add(8.3,s.tone(1500,0.5,2,f2=500),0.1)                 # falling whistle
s.add(8.8,s.tone(1800,0.15,25),0.18); s.add(8.8,s.tone(140,0.1,25),0.15)   # clink catch
s.ding(9.1,0.16)
s.add(11.75,s.lp(s.noise(0.15,6,0.05),0.1)*3,0.12)        # whoosh into the loop splash
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9
m/=np.abs(m).max()/0.95
w=wave.open("ep08_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
