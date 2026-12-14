import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
add(lp_fast(noise(17.5),60)*2.5*0.04,0.0,0.5)
for k in (0.3,1.2): add(lp_fast(tone(70,0.5,'saw'),4)*0.9,k,0.5)   # stomach growl
add(tone(1300,0.06)*0.1,0.05,1.0)
add(click(),2.3,0.6); add(whoosh(0.5),2.35,0.4)
music(2.4,3.7,mel1,0.12,False)
add(sting(),3.7,0.45)
add(slide_whistle(0.9,500,1300),5.0,0.4); add(boing(600,0.2),6.0,0.5)
for k in np.arange(6.0,6.8,0.08): add(tone(300+40*(k*10%3),0.05,'saw')*0.06,k,0.5)
add(creak(0.3),7.0,0.4); add(ding(),7.5,0.5)
add(tone(900,0.08)*0.12,9.0,1.0); add(tone(1200,0.08)*0.12,9.1,1.0)
add(slide_whistle(0.8,1300,500),10.4,0.4)
add(chime_gliss(11.3) if False else tone(1,0.01),11.3,0)
add(bloop(800),11.9,0.6); add(boing(300,0.15),12.0,0.4)
add(click(),12.98,0.8)
add(beep(0.12,1500),13.4,0.3)
add(lp_fast(tone(70,0.6,'saw'),4)*0.9,14.0,0.5)
add(trombone(185,0.6),14.2,0.3)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep23s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
