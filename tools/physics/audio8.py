import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def pant(t0,d):
    k=0.0
    while k<d:
        dd=0.22; t=T(dd); n=noise(dd); add((n-lp_fast(n,3))*0.18*np.sin(np.pi*t/dd),t0+k); k+=0.3
def motor(t0,d,g=1.0):
    t=T(d); s=tone(62,d)*0.08+lp_fast(noise(d),25)*0.25; add(s*np.minimum(1,t/0.3)*np.minimum(1,(d-t)/0.3)*g,t0)
whistle([784,880,988,784,659],0.25,0.2)
for k in np.arange(0.1,1.35,0.35): add(step(),k,0.7)
add(boing(700,0.2),1.5,0.6)
add(click_(),2.12,0.9); add(beep(0.12,1800),2.15,0.4)
for k in np.arange(1.75,2.78,0.17): add(step(),k,0.9)
add(autodoor(),2.3,0.8)
add(slam(1.2),2.8); add(bonk(0.8),2.8); add(splash(),2.82,0.8)
add(trombone(185,0.3),3.15,0.7); add(trombone(155,0.6,0.05,True),3.45,0.7)
motor(3.2,7.8,0.9)
add(ding(),3.6,0.25)
add(fwoosh(0.6),4.05,0.8); add(whoosh(0.4),4.35,0.8)
for k in np.arange(4.55,9.95,0.12): add(step(),k,0.7)
for f in range(1,8):
    tt=4.55+(f/7)*5.4; add(tick(),tt,1.5); add(bloop(500+f*90),tt,0.5)
pant(5.0,4.9)
add(whoosh(0.5),7.35,1.0)
music(4.55,9.95,mel1,0.42,True)
add(slam(0.6),10.0); pant(10.0,0.8)
add(gulp(),10.62); add(slurp(),11.0,0.7)
add(ding(),11.02,0.8); add(autodoor(),11.1,0.8)
add(sting(),11.45,0.7); add(boing(300,0.3),11.45,0.7)
for k in np.arange(12.4,12.75,0.17): add(step(),k,0.6)
for k in (13.05,13.15,13.25): add(beep(0.07,2400),k,0.45)
add(click_(),13.38,0.9); add(autodoor(),13.5,0.8)
add(slide_whistle(0.9,1400,180),13.95,1.4); add(roar(0.8,0.8),13.95)
add(slam(0.5),14.75,0.6)
chime_gliss(14.2); add(choir(1.1),14.25,0.8)
add(trombone(185,0.35),15.5,0.7); add(trombone(160,0.4),15.85,0.7); add(trombone(130,0.7,0.06,True),16.2,0.8)
add(slam(0.8),16.35)
add(ding(),17.3,0.4)
music(0.0,2.3,mel2,0.26)
music(10.85,13.4,mel2,0.26)
music(14.2,15.5,mel1,0.3)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep4s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
