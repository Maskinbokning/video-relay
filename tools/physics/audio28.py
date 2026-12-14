import os; os.environ['DUR']='17.5'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
exec(open('audio14.py').read().split("add(lp_fast(noise(17.5)")[0].split("exec(open('sfx2.py').read())")[1])
# cabin hum
add(lp_fast(noise(17.5),120)*2.5*0.09,0.0,0.6)
add(tone(1100,0.12)*0.08,0.05,1.0)
for k in np.arange(0.2,4.0,1.3): add(lp_fast(noise(0.5),300)*0.5,k,0.35)   # snores
add(creak(0.4),0.0,0.5)
add(knock(),1.5,0.5); add(knock(),1.75,0.5)
add(creak(0.6),2.0,0.7); add(squeak(0.3),2.1,0.4)
add(ding(),3.2,0.35)
add(click(),4.15,0.8)
add(whoosh(0.6),4.4,0.5); add(creak(0.5),4.4,0.6)
music(4.6,5.5,mel2,0.14,False)
add(thud(),5.6,0.9); add(clink(1800,0.25),5.62,0.6); add(clink(2600,0.2),5.66,0.5)
add(sting(),6.2,0.45)
for k in np.arange(7.6,9.0,0.11): add(click(),k,0.35)
add(whoosh(0.3),9.3,0.5); add(clunk(),9.45,0.8)
add(boing(500,0.2),9.6,0.4)
add(creak(0.5),12.2,0.6)
for k in np.arange(12.8,15.0,1.3): add(lp_fast(noise(0.5),300)*0.5,k,0.35)
add(trombone(185,0.6),13.0,0.3)
add(ding(),15.15,0.6); add(boing(700,0.2),15.4,0.5)
jingle(15.4)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep22s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
