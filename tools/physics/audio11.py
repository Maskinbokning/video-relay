import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def thud():
    d=0.5; t=T(d); return np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*7)*1.2+lp_fast(noise(d),8)*np.exp(-t*20)*0.5
def roll(t0,d):
    t=T(d); s=lp_fast(noise(d),30)*1.6*(0.8+0.2*np.sin(2*np.pi*14*t)); add(s*np.minimum(1,t/0.1)*np.minimum(1,(d-t)/0.15)*0.5,t0)
def splatsnd():
    d=0.35; t=T(d); return lp_fast(noise(d),5)*np.exp(-t/0.06)*1.2
add(lp_fast(noise(22.0),80)*2.5*0.1,0.0,0.5)
birds(0.2,4.0); birds(14.0,4.0)
add(boing(700,0.2),0.1,0.5); chime_gliss(0.15)
music(0.3,4.4,mel1,0.3,True)
for k in np.arange(0.1,4.4,0.4): add(step(),k,0.5)
add(chirp(),1.5,0.5)
roll(3.6,1.6); add(whoosh(0.4),4.2,0.8)
add(boing(500,0.3),4.45,0.8); add(slide_whistle(1.1,500,1400),4.5,0.7)
for k in np.arange(5.3,6.85,0.14): add(step(),k,0.5)
add(slide_whistle(0.6,1400,600),6.3,0.6)
add(squish(),7.0,0.9); add(ding(),7.02,0.8); chime_gliss(7.05)
for k in np.arange(7.5,8.6,0.33): add(step(),k,0.5)
add(choir(1.0),8.9,0.5); add(boing(900,0.15),8.95,0.4)
roll(9.0,1.6); add(whistle,0,0) if False else None
add(whoosh(0.5),10.55,0.7); add(boing(300,0.4),10.6,0.5)
add(slide_whistle(0.6,1200,300),11.1,0.6)
add(thud(),11.6,1.0); add(splatsnd(),12.05,1.0); add(rattle(),12.1,0.5)
cricket(12.4,0.7)
add(trombone(185,0.25),13.2,0.5); add(trombone(155,0.6,0.05,True),13.45,0.5)
for k in np.arange(13.2,14.4,0.25): add(slurp() if 'slurp' in dir() else bloop(600),k,0.4)
chime_gliss(15.2); add(choir(1.0),15.25,0.5)
music(15.2,18.6,mel2,0.3,True)
add(whoosh(0.5),16.4,0.6); add(clunk(),16.9,1.0); add(bonk(),16.92,0.9)
add(boing(400,0.3),17.0,0.5)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep7s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
