import os; os.environ['DUR']='14.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(14.0)")[0].split("exec(open('sfx2.py').read())")[1]) if False else None
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
add(lp_fast(noise(14.0),60)*2.5*0.035,0.0,0.5)        # restaurant murmur
add(clink(2600,0.3),0.0,0.6); add(ding(),0.02,0.35)   # plate down at frame 0
add(bloop(900),0.45,0.5)                                # "You too!"
add(tone(1,0.01),1.6,0); add(trombone(220,0.7,glide=-80),1.7,0.35)
add(creak(0.4),2.0,0.4)
add(slide_whistle(1.0,1300,300),2.2,0.45); add(clunk(),3.2,0.6)
for k in (3.5,): add(cricket(k,1.0),k,0.3) if False else None
add(boing(500,0.3),4.6,0.6); add(fwip(),4.7,0.4)
add(tone(700,0.06)*0.1,5.2,1.0)
music(5.4,8.0,mel1,0.10,False)
add(clink(3000,0.25),6.5,0.5)
add(tone(400,0.25,'saw')*0.05,7.2,0.6)
add(chime_gliss(8.7) if False else ding(),8.8,0.6)     # correct!
add(boing(800,0.15),9.6,0.4)
add(sting(),10.3,0.45)
add(slide_whistle(0.9,1300,300),11.0,0.45); add(clunk(),11.9,0.5)
jingle(12.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep24s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
