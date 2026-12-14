import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def thud():
    d=0.5; t=T(d); return np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*7)*1.2+lp_fast(noise(d),8)*np.exp(-t*20)*0.5
def stretchy(t0,d):
    t=T(d); f=300+500*(t/d)**1.5; add(tone(f,d)*0.18*(0.6+0.4*np.sin(2*np.pi*9*t)),t0,1.0)
def rewind(t0,d):
    t=T(d); f=1400-1100*(t/d); add(tone(f,d,'sq')*0.08+lp_fast(noise(d),3)*0.15,t0,1.0)
def meow(t0):
    d=0.45; t=T(d); f=700+500*np.sin(np.pi*t/d); add(tone(f,d)*0.3*np.sin(np.pi*t/d)**0.5,t0,1.0)
def fanwhir(t0,d):
    t=T(d); s=lp_fast(noise(d),20)*(0.6+0.4*np.sin(2*np.pi*14*t)); add(s*0.5*np.minimum(1,t/0.2)*np.minimum(1,(d-t)/0.2),t0,1.0)
add(lp_fast(noise(17.5),80)*2.5*0.07,0.0,0.5)
# 0-1.2 flash-forward: slow-mo hit, heroic sting
add(thud(),0.0,1.0); add(sting(),0.0,0.7); add(choir(1.2),0.05,0.4); add(whoosh(1.1),0.05,0.6)
rewind(1.2,0.4); add(boing(900,0.15),1.25,0.4)
# 1.6 hands slam
add(slam(1.0),1.9,0.9); add(boing(400,0.3),1.92,0.6)
add(zap(),2.0,0.5); add(buzz(0.9),2.05,0.25)
# tug
stretchy(3.0,1.2); add(twang(),4.2,0.9); add(whoosh(0.4),4.2,0.6)
# fan
fanwhir(4.3,1.7); add(slide_whistle(0.7,600,1400),4.25,0.4)
for k in np.arange(4.7,6.0,0.3): add(fwip(),k,0.35)
# dive
add(whoosh(0.8),6.0,0.9); add(boing(600,0.3),6.2,0.5); music(6.0,7.4,mel2,0.3,True)
add(clunk(),6.85,0.7); add(thud(),7.35,0.8)
add(ding(),7.4,0.7); chime_gliss(7.45)
# cat
meow(7.5); add(fwip(),7.9,0.8); add(boing(800,0.2),8.1,0.6); add(sting(),8.12,0.5)
for k in np.arange(8.4,10.2,0.12): add(step(),k,0.4)
music(8.4,10.2,mel1,0.28,True)
# MIA, crash
add(creak(0.3),9.6,0.5); add(slide_whistle(0.4,1000,500),10.15,0.5)
add(thud(),10.4,1.0); add(bonk(),10.42,0.8); add(rattle(),10.45,0.5)
add(boing(700,0.25),10.6,0.5); add(ding(),10.9,0.7)
add(choir(1.0),11.2,0.45); chime_gliss(11.25)
for k in np.arange(11.3,12.5,0.25): add(squish(),k,0.3)
meow(12.0)
# gasp + faint
add(sting(),12.4,0.5)
add(trombone(185,0.25),13.0,0.5); add(trombone(155,0.6,0.05,True),13.25,0.5)
add(thud(),13.75,0.9)
cricket(14.0,0.8)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep8bs.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
