import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def clap_():
    d=0.15; t=T(d); return (noise(d)-lp_fast(noise(d),4))*np.exp(-t/0.025)*0.9
def cough():
    d=0.18; t=T(d); return lp_fast(noise(d),6)*np.exp(-t/0.05)*0.8
def thud():
    d=0.5; t=T(d); return np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*7)*1.2+lp_fast(noise(d),8)*np.exp(-t*20)*0.5
def gong_pole():
    d=1.2; t=T(d); return (np.sin(2*np.pi*310*t)+0.6*np.sin(2*np.pi*487*t)+0.3*np.sin(2*np.pi*812*t))*np.exp(-t*3)*0.25
def giggle(t0,n=5,f0=900):
    for i in range(n): add(boing(f0+60*(i%2),0.09),t0+i*0.11,0.25)
add(lp_fast(noise(22.0),80)*2.5*0.12,0.0,0.5)
birds(0.2,5.0); birds(9.0,4.0)
for k in np.arange(0.05,1.6,0.33): add(step(),k,0.6)
add(boing(600,0.25),0.75,0.7); chime_gliss(1.05)
add(chirp(),1.7,0.5)
add(brush(),2.6,0.6); add(boing(900,0.15),2.95,0.4)
for k in np.arange(3.0,3.4,0.2): add(step(),k,0.6)
music(3.6,6.2,mel1,0.32,True)
add(fwip(),3.7,0.6)
add(cough(),4.65,0.9); add(cough(),5.05,0.9); cricket(5.25,0.4)
add(creak(0.5),5.7,0.5)
add(slide_whistle(0.4,900,300),6.25,0.6) if 'slide_whistle' in dir() else None
add(gong_pole(),6.3,0.8); add(thud(),6.62,1.0); add(rattle(),6.7,0.5)
cricket(6.9,0.5)
add(boing(500,0.3),7.45,0.7); add(stretch(0.5),7.85,0.6)
giggle(7.95,7)
for k in np.arange(8.6,9.5,0.31): add(step(),k,0.6)
music(8.6,10.6,mel2,0.28,True)
add(squish(),9.85,0.7); add(boing(1100,0.15),10.0,0.4)
add(boing(600,0.25),10.9,0.7); add(sting(),11.3,0.5)
for k in np.arange(12.4,13.6,0.3): add(step(),k,0.6)
add(squish(),12.25,0.9)
giggle(12.9,10,1000); giggle(13.1,8,700)
add(boing(500,0.3),14.0,0.7); add(trombone(185,0.25),14.2,0.5)
for k in np.arange(14.3,15.8,0.17): add(fwip(),k,0.35)
chime_gliss(16.4); add(choir(1.0),16.45,0.5)
music(16.4,18.6,mel2,0.3,True)
add(rub(16.4,0.6),16.4,0.0) if False else rub(16.4,0.6)
add(trombone(155,0.6,0.05,True),17.2,0.5)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep6s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
