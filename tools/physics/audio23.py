import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
def hum(t0,d): add(lp_fast(noise(d),30)*0.25+tone(60,d)*0.08,t0,1.0)
add(lp_fast(noise(17.5),80)*2.5*0.04,0.0,0.5)
music(0.0,4.2,mel1,0.16,False)
add(tone(500,0.15)*0.12,0.9,1.0); add(tone(420,0.2)*0.12,1.05,1.0)
add(creak(0.6),1.8,0.4)
add(tone(1400,0.05)*0.15,3.0,1.0); add(tone(1700,0.05)*0.15,3.12,1.0); add(sting(),3.05,0.5)
add(whoosh(0.6),4.2,0.7); chime_gliss(4.4)
# club music: disco-ish beat
tt_=T(4.3); bt_=(np.sin(2*np.pi*2*tt_)>0.95).astype(float)
add(lp_fast(noise(4.3),4)*bt_*0.4,4.7,1.0); music(4.7,9.0,mel2,0.24,True)
add(boing(300,0.25),6.4,0.4); add(choir(1.0),6.6,0.4); add(ding(),7.4,0.6); add(click(),7.45,0.5)
add(whoosh(0.6),9.0,0.7)
add(slam(0.6),9.45,0.6); hum(9.6,1.4)
for k in np.arange(9.6,11.0,0.12): add(rattle(),k,0.12)
add(ding(),11.0,0.6); add(fwip(),11.05,0.7); add(boing(800,0.2),11.7,0.5)
add(choir(0.8),12.0,0.3); add(tone(880,0.12)*0.15,12.5,1.0); add(tone(1100,0.18)*0.15,12.65,1.0)
add(click(),14.2,0.6); add(ding(),14.3,0.4)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep17s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
