import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
def tick_(t0): add(tone(1500,0.04)*0.18,t0,1.0)
def shutter(t0): add(click(),t0,1.0); add(lp_fast(noise(0.12),2)*np.exp(-T(0.12)*30)*0.8,t0+0.02,1.0)
add(lp_fast(noise(17.5),80)*2.5*0.04,0.0,0.5); birds(0.2,14.0) if 'birds' in dir() else None
music(0.0,12.0,mel1,0.18,False)
for p,f in ((0.4,2.4),(3.7,5.7),(6.9,8.9),(10.0,12.0)):
    add(click(),p+0.1,0.8); bp=None
    for k in (f-1.5,f-1.0,f-0.5): tick_(k)
for f in (2.4,5.7,8.9): shutter(f)
add(trombone(185,0.2),2.7,0.3)
add(tone(880,0.08)*0.15,3.2,1.0); add(tone(990,0.08)*0.15,3.35,1.0)
add(trombone(170,0.2),6.0,0.3)
add(whoosh(0.4),8.4,0.6); add(thud(),8.9,1.0); add(trombone(155,0.3,0.05,True),9.1,0.35)
add(errbeep(),12.0,0.7); add(sting(),12.9,0.35)
for k in np.arange(12.0,12.8,0.2): add(step(),k,0.35)
shutter(13.8); chime_gliss(14.0); add(ding(),14.1,0.6)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep16s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
