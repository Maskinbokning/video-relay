import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
def lowbat(t0):
    for k in range(3): add(tone(880,0.09)*0.25,t0+k*0.18,1.0)
def zapsnd(t0,d):
    t=T(d); s=np.sign(np.sin(2*np.pi*(60+30*np.sin(2*np.pi*7*t))*t))*0.3+noise(d)*0.5*(np.sin(2*np.pi*23*t)>0)
    add(lp_fast(s,3)*0.7,t0,1.0)
def charge_up(t0,d):
    t=T(d); f=400+1400*(t/d)**0.8; add(tone(f,d)*0.16*np.minimum(1,t/0.05),t0,1.0)
def shutter(t0):
    add(click(),t0,1.0); add(lp_fast(noise(0.12),2)*np.exp(-T(0.12)*30)*0.8,t0+0.02,1.0)
add(lp_fast(noise(17.5),80)*2.5*0.07,0.0,0.5)
add(thud(),0.0,1.0); add(sting(),0.0,0.7); add(choir(1.2),0.05,0.4); add(whoosh(1.1),0.05,0.6)
rewind(1.2,0.4)
lowbat(1.6); lowbat(1.65); add(zap(),2.0,0.4); add(buzz(0.8),2.05,0.25)
add(whoosh(0.6),2.8,0.8)
for k in np.arange(2.8,3.8,0.1): add(step(),k,0.5)
music(2.8,3.8,mel2,0.3,True)
add(thud(),3.8,1.0); add(slam(0.8),3.82,0.6); zapsnd(3.85,0.25)
stretchy(4.0,1.0); add(twang(),5.0,0.8); add(boing(400,0.3),5.05,0.6)
add(rattle(),5.6,0.5); add(slide_whistle(0.7,900,250),5.7,0.5); add(clank(),6.4,1.0); add(thud(),6.42,0.8)
add(tone(220,0.7)*0.25*np.exp(-T(0.7)*3),7.3,1.0); cricket(7.4,0.7)
add(click(),8.2,0.9); add(choir(1.0),8.25,0.5); chime_gliss(8.3)
add(whoosh(1.0),9.0,0.9); music(9.0,10.2,mel1,0.3,True)
add(thud(),10.2,1.0); add(bonk(),10.22,0.9); add(rattle(),10.25,0.5)
meow(11.2); add(boing(800,0.2),11.6,0.5)
add(click(),12.0,0.7); charge_up(12.0,0.6); add(ding(),12.6,0.7)
add(sting(),13.3,0.4); shutter(13.5); add(ding(),13.7,0.5)
add(trombone(185,0.25),14.0,0.4); add(trombone(155,0.5,0.05,True),14.25,0.4)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep9bs.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
