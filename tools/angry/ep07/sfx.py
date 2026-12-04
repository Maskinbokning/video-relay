import sys; sys.path.insert(0,"/home/claude/facts"); sys.path.insert(0,"/home/claude/angry/ep07")
from fxlib import Snd, SR
import numpy as np, wave, math
D=12.4
s=Snd(D,seed=7)
def slap(t,v=0.7):
    n=s.noise(0.09,40,0.001); s.add(t,n,v*0.9); s.hit(t,v*0.5); s.add(t,s.tone(220,0.12,30),v*0.3)
slap(0.0); slap(1.75,0.75); slap(2.95,0.9); s.impact(2.95,0.4)
# mosquito buzz: a nasal saw wave with wobble, loud when flying, silent when landed/dead
T=np.arange(int(D*SR))/SR
amp=np.zeros_like(T)
for i in range(0,len(T),441):
    t=T[i]; 
    if 9.65<=t<11.0 or 5.56<=t<7.1: a=0.15 if 5.56<=t<7.1 else 0
    else:
        landed=any(a0<=t<b0 for a0,b0 in ((1.6,1.75),(2.85,2.95),(4.5,5.25),(12.0,12.4)))
        a=0 if landed else 1
        if 7.1<=t<8.6: a=0.35
        if 10.9<=t<11.0: a=0
    amp[i:i+441]=a
amp=np.convolve(amp,np.ones(2000)/2000,'same')
f=560+40*np.sin(T*2*np.pi*3.1)+25*np.sin(T*2*np.pi*7.3)
ph=np.cumsum(f)/SR
saw=2*(ph%1)-1
buzz=saw*amp*(0.8+0.2*np.sin(T*2*np.pi*31))
buzz=np.convolve(buzz,np.ones(6)/6,'same')
# tension riser + explosion
for t in (5.2,5.32,5.4,5.46,5.5,5.53): s.add(t,s.tone(2400,0.05,60),0.16)
s.impact(5.56,0.9); s.thunder(5.58,0.5); s.add(5.58,s.lp(s.noise(1.5,0.8,0.03),0.25)*4,0.3)
for i in range(9): s.add(5.56+i*0.16,s.tone(60,0.25,14),0.5)
s.a[int(7.03*SR):int(7.09*SR)]*=np.linspace(1,0,int(0.06*SR)); s.a[int(7.09*SR):int(7.1*SR)]*=0
s.add(7.5,s.tone(2200,0.15,20,f2=900),0.15); s.ding(7.56,0.22)
# zzt
s.add(9.65,s.lp(s.noise(0.3,10,0.002),0.6)*np.sign(np.sin(np.arange(int(0.3*SR))/SR*2*np.pi*90)),0.35)
s.add(9.7,s.tone(1200,0.6,3,f2=300),0.08)          # falling whistle
s.add(10.45,s.tone(140,0.12,25),0.15)              # tiny thud
s.ding(10.62,0.16)                                  # proud ding
s.add(12.25,s.lp(s.noise(0.15,6,0.05),0.1)*3,0.12)  # whoosh into the loop slap
fx=s.a[:int(D*SR)]
v=np.load("voice.npy")[:len(fx)]
m=fx/np.abs(fx).max()*0.5+v*0.9+buzz[:len(fx)]*0.13
m/=np.abs(m).max()/0.95
w=wave.open("ep07_mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print("audio ok")
