import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
def tink(t0): add(clink(3200,0.25),t0,0.6); add(clink(4100,0.2),t0+0.06,0.4)
add(lp_fast(noise(17.5),80)*2.5*0.04,0.0,0.5)
music(0.0,4.4,mel1,0.17,False)
add(ding(),0.6,0.3); add(tone(900,0.08)*0.12,1.8,1.0); add(tone(700,0.12)*0.12,1.95,1.0)
add(whoosh(0.5),3.2,0.5); tink(4.0)
add(creak(1.6),4.5,0.6); add(sting(),4.6,0.35)
for k in np.arange(4.6,6.0,0.18): add(rattle(),k,0.15)
add(tone(500,0.2)*0.1,6.4,1.0)
add(creak(0.9),7.9,0.7); 
for k in np.arange(7.9,8.8,0.12): add(rattle(),k,0.22)
add(fwip(),8.9,0.6); chime_gliss(9.0)
for k in np.arange(9.8,10.4,0.15): add(tone(1400,0.03)*0.12,k,1.0)
music(9.0,13.2,mel2,0.18,False)
add(whoosh(0.6),10.9,0.4); add(choir(0.8),11.6,0.35); add(ding(),11.65,0.5)
add(boing(900,0.15),12.4,0.4); add(fwip(),13.0,0.5)
add(click(),13.95,0.5); add(creak(0.3),14.0,0.6); add(thud(),14.3,1.0); add(rattle(),14.32,0.8); add(clunk(),14.4,0.6)
add(trombone(185,0.25),14.6,0.35)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep19s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
