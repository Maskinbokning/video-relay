import os; os.environ['DUR']='18.6'
exec(open('sfxlib.py').read())
def bonk(g=1.0):
    d=0.6; t=T(d)
    thump=np.sin(2*np.pi*(110*np.exp(-t*5)+60)*t)*np.exp(-t/0.09)
    ring=sum(np.sin(2*np.pi*f*t)*a for f,a in ((1180,1),(1730,0.6),(2610,0.35)))*np.exp(-t/0.25)*0.25*(1+0.6*np.sin(2*np.pi*9*t))
    return (thump*0.9+ring)*0.6*g
def whack():
    d=0.6; t=T(d); n=noise(d)
    slap=(n-lp_fast(n,2))*np.exp(-t/0.02)*1.2
    return slap*0.5+bonk(1.1)[:len(t)]
def rattle():
    d=0.25; t=T(d); return (lp_fast(noise(d),8)*1.5*np.exp(-t/0.05)+np.sin(2*np.pi*1400*t)*0.1*np.exp(-t/0.1))*0.5
def tweet(t0):
    for i in range(3):
        d=0.12; tt=T(d); f=3200-i*300+600*np.sin(2*np.pi*12*tt)
        add(tone(f,d)*0.08*np.sin(np.pi*tt/d),t0+i*0.22)
add_steps=[k for k in np.arange(-0.3,0.86,np.pi/10)]
for k in add_steps:
    if k>=0: add(step(),k+0.02,0.7)
add(ding(),0.30,0.7)
add(bonk(),0.9); tweet(1.2)
for q in (2.6,3.2,3.8): add(rattle(),q)
add(boing(480,0.22),3.1,0.6); add(whoosh(0.4),4.45,0.5); add(boing(650,0.2),5.55,0.7)
for w in (6.38,10.66,16.86): add(whack(),w-0.02)
tweet(8.7); tweet(12.5); tweet(17.3)
for k in np.arange(9.15,10.2,np.pi/10): add(step(),k+0.05,0.6)
add(ding(),13.6,0.8); add(ding()*0.9,13.9,0.8)
music(0.0,6.3,mel1,0.5)
music(6.9,10.6,mel2,0.45)
music(13.6,16.8,mel2,0.55,True)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.05):]=np.linspace(1,0,int(SR*0.05)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep2.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
