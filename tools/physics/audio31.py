import os; os.environ['DUR']='14.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
hum=lp_fast(tone(60,14.0,'saw'),3)*0.03
add(hum,0.0,0.6)                                     # fridge hum
for k0 in (0.0,4.3,7.7,11.7):
    add(creak(0.3),k0,0.4); add(lp_fast(noise(0.8),20)*0.15,k0+0.05,0.5)   # door + cold air
add(tone(1,0.01),0.3,0); add(pluck(523),0.3,0.3)    # "Still nothing, sir."
for k in (2.2,6.2,10.35): add(clunk(),k,0.9); add(bonk(),k,0.4)
for k in np.arange(2.5,3.9,0.35): add(step(),k,0.5)
for k in np.arange(6.5,7.4,0.35): add(step(),k,0.5)
add(ding(),4.5,0.5); add(trombone(196,0.6,glide=-40),5.0,0.3)
add(lp_fast(noise(0.6),10)*0.2,7.9,0.4); add(tone(330,0.5)*0.08,8.0,0.6)   # yawn-ish
add(trombone(150,0.5,wob=True),8.4,0.25)
music(4.3,9.3,mel1,0.09,False)
add(boing(500,0.25),9.4,0.4)
add(sting(),10.4,0.5)
add(tone(1,0.01),11.7,0); add(pluck(523),11.8,0.3)
jingle(12.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep25s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
