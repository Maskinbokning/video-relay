import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def scratch():
    d=0.45; t=T(d); f=900*np.exp(-t*6)+120; s=tone(f,d,'sq')*0.1+lp_fast(noise(d),3)*0.3
    return s*np.exp(-t/0.2)
def engine(t0,d,g=1.0,rise=0.0):
    t=T(d); f=55+rise*40*t/d+4*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/SR
    s=lp_fast(np.sign(np.sin(ph))*0.5+noise(d)*0.2,10)*0.35
    add(s*np.minimum(1,t/0.15)*np.minimum(1,(d-t)/0.2)*g,t0)
def screech(t0,d):
    t=T(d); n=noise(d); s=(lp_fast(n,3)-lp_fast(n,12))*1.5*(0.7+0.3*np.sin(2*np.pi*30*t))+tone(2300+200*np.sin(2*np.pi*9*t),d)*0.05
    add(s*np.minimum(1,t/0.03)*np.minimum(1,(d-t)/0.15)*0.6,t0)
def clap():
    d=0.15; t=T(d); return (noise(d)-lp_fast(noise(d),4))*np.exp(-t/0.025)*0.9
def honk(t0):
    for k in (0,0.22):
        d=0.16; t=T(d); add((tone(400,d,'sq')+tone(500,d,'sq'))*0.06*np.minimum(1,(d-t)/0.02),t0+k)
def traffic(d):
    n=noise(d); return lp_fast(n,80)*2.5*0.12
add(traffic(22.0)*np.linspace(1,1,int(SR*22.0)),0.0,0.6)
birds(0.2,4.0); birds(8.0,4.0); birds(14.0,4.4)
whistle([659,784,880,784],0.2,0.22)
for k in np.arange(0.05,1.3,0.35): add(step(),k,0.7)
add(chirp(),1.45,0.6); add(boing(800,0.18),1.5,0.4)
add(boing(600,0.25),2.25,0.7); chime_gliss(2.55)
for k in np.arange(2.95,4.4,0.39): add(boing(500,0.2),k,0.35)
music(2.9,5.45,mel1,0.4,True)
for k in np.arange(4.35,7.15,0.31): add(step(),k,0.6)
whistle([1046,880],4.5,0.18)
add(scratch(),5.45,1.0)
cricket(5.7,0.6)
add(trombone(185,0.25),6.0,0.6); add(trombone(155,0.5,0.05,True),6.25,0.6)
add(clap(),7.2,1.1); add(clink(3100,0.2),7.22,0.4)
add(stretch(0.6),7.55,0.8); add(trombone(140,0.5,0.05),7.7,0.4)
for k in (8.62,8.78,8.94): add(squish(),k,0.8)
add(boing(900,0.2),9.12,0.5)
whistle([2200,2600],9.4,0.16)
engine(10.2,0.8,1.0); screech(10.6,0.45)
add(gulp(),11.1); cricket(11.4,1.1)
for k in np.arange(12.3,12.75,0.2): add(step(),k,0.6)
add(click_(),12.8,0.8); add(slam(0.6),13.55)
add(chirp(),13.95,0.6)
add(whoosh(0.3),15.2,0.6); add(boing(700,0.2),15.4,0.6)
chime_gliss(15.85); add(choir(1.1),15.9,0.7)
music(15.85,18.6,mel2,0.32,True)
engine(16.8,1.8,1.0,1.0); honk(17.2)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep5s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
