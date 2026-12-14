import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
exec(open('scene24.py').read().split("def press_times")[1].split("PRESSES")[0].replace("():","def press_times():",1)) if False else None
PR=[0.35,1.6]+[2.7+i*0.13 for i in range(10)]
def car_pass(t0,d=0.9): tt=T(d); add(lp_fast(noise(d),6)*np.sin(np.pi*tt/d)**2*0.7,t0,1.0)
add(lp_fast(noise(17.5),60)*2.5*0.06,0.0,0.5)
for p in PR: add(click(),p,0.7)
for t0 in (1.0,2.2,5.0,12.6): car_pass(t0)
music(0.0,4.0,mel1,0.15,False)
add(creak(0.5),4.4,0.5); add(whoosh(0.5),5.0,0.5)
for k in np.arange(5.4,6.8,1.2): add(tone(180,0.4)*0.08,k,1.0)
for k in (6.8,6.95,7.1): add(thud(),k,0.35)
add(sting(),6.9,0.35); add(tone(1200,0.05)*0.2,7.3,1.0); add(fwip(),7.32,0.6)
add(whoosh(0.5),8.0,0.5)
for k in np.arange(9.6,10.0,0.25): add(step(),k,0.4)
for i in range(5): add(tone(1800,0.06)*0.18,10.0+i*0.22,1.0)
for k in np.arange(10.0,11.4,0.25): add(step(),k,0.35)
add(tone(300,0.35)*0.2,11.15,1.0); add(sting(),11.2,0.4)
add(click(),12.6,0.6); add(boing(400,0.2),12.45,0.4); add(tone(1200,0.06)*0.15,13.0,1.0)
add(trombone(185,0.25),13.6,0.35); add(trombone(155,0.5,0.05,True),13.85,0.35)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep18s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
