import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def thud():
    d=0.5; t=T(d); return np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*7)*1.2+lp_fast(noise(d),8)*np.exp(-t*20)*0.5
def splatsnd():
    d=0.35; t=T(d); return lp_fast(noise(d),5)*np.exp(-t/0.06)*1.2
def stretchy(t0,d):
    t=T(d); f=300+500*(t/d)**1.5; add(tone(f,d)*0.18*(0.6+0.4*np.sin(2*np.pi*9*t)),t0,1.0)
def growl(t0,d):
    t=T(d); s=np.sin(2*np.pi*(55+20*np.sin(2*np.pi*3*t))*t)*(0.6+0.4*np.sin(2*np.pi*11*t))
    add(lp_fast(s+noise(d)*0.2,6)*0.9*np.minimum(1,t/0.05)*np.minimum(1,(d-t)/0.1),t0,1.0)
add(lp_fast(noise(22.0),80)*2.5*0.08,0.0,0.5)
# hook: sneaky creeping hands
add(boing(700,0.2),0.05,0.5)
for k,f in enumerate([196,208,220,233,247,262]): add(pluck(f,0.3) if 'pluck' in dir() else bloop(f*3),0.05+k*0.2,0.5)
# standoff
add(whistle(['E5','A5','E6'],1.4,0.3),0,0) if False else None
for k in np.arange(1.4,3.2,0.5): add(tick(),k,0.6)
add(wind(1.6),1.6,0.6); cricket(2.2,0.8)
# ZIG points
add(boing(900,0.15),3.2,0.7); add(sting(),3.25,0.5)
add(whoosh(0.35),3.6,0.6)
# grab
add(fwip(),4.45,0.8); add(bloop(800),4.6,0.5)
music(4.6,5.2,mel1,0.25,True)
# door opens, MIA appears
add(creak(0.4),5.2,0.6); add(boing(500,0.3),5.55,0.8); add(slide_whistle(0.5,1300,500),5.6,0.5)
for k in np.arange(5.3,6.2,0.33): add(step(),k,0.4)
add(choir(1.0),6.2,0.45); chime_gliss(6.6)
for k in np.arange(6.4,7.3,0.3): add(step(),k,0.4)
add(ding(),7.75,0.7)
# MIA eats, ZIG tummy
for k in np.arange(8.4,9.6,0.2): add(squish() if k%0.4<0.2 else bloop(500),k,0.35)
growl(9.0,0.9)
add(trombone(185,0.25),9.1,0.4); add(trombone(155,0.5,0.05,True),9.35,0.4)
# REX notices
add(boing(300,0.4),9.4,0.7); add(sting(),9.45,0.5)
add(rustle(0.7),10.1,0.6); add(clunk(),10.85,0.7)
add(ding(),10.95,0.7); music(10.95,12.4,mel2,0.28,True)
# cheese stretch
stretchy(12.4,2.1)
add(twang(),14.6,0.9); add(whoosh(0.3),14.62,0.6)
add(splatsnd(),14.95,1.2); add(thud(),14.96,0.8); add(rattle(),15.0,0.4)
cricket(15.1,0.5)
# share
add(rip:=lp_fast(noise(0.3),3)*np.exp(-T(0.3)/0.08)*0.8,15.4,0.6)
chime_gliss(16.1); add(choir(1.0),16.15,0.5)
music(16.1,18.6,mel1,0.28,True)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep8s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
