import os; os.environ['DUR']='22.6'
exec(open('sfxlib.py').read())
def bonk(g=1.0):
    d=0.6; t=T(d)
    thump=np.sin(2*np.pi*(110*np.exp(-t*5)+60)*t)*np.exp(-t/0.09)
    ring=sum(np.sin(2*np.pi*f*t)*a for f,a in ((1180,1),(1730,0.6),(2610,0.35)))*np.exp(-t/0.25)*0.25*(1+0.6*np.sin(2*np.pi*9*t))
    return (thump*0.9+ring)*0.6*g
def rattle(g=1.0):
    d=0.35; t=T(d); n=noise(d)
    clat=sum(np.exp(-((t-k*0.05)%0.05)/0.006)*(t>k*0.05) for k in range(5))
    return (lp_fast(n,5)*clat*0.6+np.sin(2*np.pi*900*t)*0.08*np.exp(-t/0.1))*np.exp(-t/0.18)*g
def squeak(d=0.7):
    t=T(d); f=2200+600*np.sin(2*np.pi*3*t)+300*np.sin(2*np.pi*23*t)
    return tone(f,d)*0.07*np.sin(np.pi*t/d)*(0.6+0.4*np.sin(2*np.pi*17*t))
def whistle(notes_, t0, dur=0.22):
    for i,f in enumerate(notes_):
        t=T(dur); ff=f*(1+0.012*np.sin(2*np.pi*6*t))
        add((tone(ff,dur)+0.02*noise(dur))*0.11*np.sin(np.pi*t/dur)**0.5, t0+i*dur)
def tick():
    t=T(0.03); return (noise(0.03)-lp_fast(noise(0.03),2))*np.exp(-t/0.004)*0.35
def gulp():
    d=0.25; t=T(d); return tone(500*np.exp(-t*6)+150,d)*np.exp(-t/0.08)*0.25
def bloop(f=700):
    d=0.2; t=T(d); return tone(f*(1+0.5*t),d)*np.exp(-t/0.07)*0.2
def sting():
    out=np.zeros(int(SR*1.3))
    for k,(st,f,dd) in enumerate(((0,73.4,0.25),(0.3,69.3,0.25),(0.6,65.4,0.7))):
        t=T(dd); s=sum(np.sign(np.sin(2*np.pi*f*m*t))/m for m in (1,2,3,4))
        s=lp_fast(s,6)*np.exp(-t/(dd*0.6))*0.25
        i=int(st*SR); out[i:i+len(s)]+=s[:len(out)-i]
    return out
def choir(d=1.1):
    t=T(d); s=sum(np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*5*t))*a for f,a in ((523.3,1),(659.3,0.8),(784,0.7),(1046.5,0.4)))
    s+=lp_fast(noise(d),3)*0.15
    return s*0.09*np.minimum(1,t/0.15)*np.minimum(1,(d-t)/0.4)
def fwip():
    d=0.4; t=T(d); n=noise(d); return (n-lp_fast(n,3))*np.sin(np.pi*t/d)**2*0.25
def creak(d):
    t=T(d); f=180+40*np.sin(2*np.pi*1.3*t); s=tone(f,d,'sq')*0.03*(0.5+0.5*np.sin(2*np.pi*11*t))
    return lp_fast(s,8)*np.minimum(1,t/0.2)*np.minimum(1,(d-t)/0.2)
def cricket(t0,d):
    k=0.0
    while k<d:
        t=T(0.05); add(tone(4300,0.05)*0.05*np.sin(np.pi*t/0.05)*(0.5+0.5*np.sign(np.sin(2*np.pi*60*t))), t0+k); k+=0.09 if int(k*11)%3 else 0.25
def wind(d):
    n=noise(d); t=T(d); return lp_fast(n,60)*3*np.sin(np.pi*t/d)*0.12
def autodoor():
    d=0.6; t=T(d); n=noise(d); return (lp_fast(n,12)*0.5+tone(90,d)*0.15)*np.sin(np.pi*t/d)*0.5
def trombone(f0,d,glide=0.0,wob=False):
    t=T(d); f=f0*(1-glide*t/d)*(1+ (0.03*np.sin(2*np.pi*6*t) if wob else 0))
    ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(m*ph)/m**1.2 for m in range(1,9))
    s=lp_fast(s,5); return s*0.12*np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.08)
def click_():
    t=T(0.12); return (lp_fast(noise(0.12),3)*np.exp(-t/0.01)+np.sin(2*np.pi*1600*t)*np.exp(-t/0.02)*0.3)*0.6
def brush():
    d=0.12; t=T(d); n=noise(d); return (n-lp_fast(n,4))*np.sin(np.pi*t/d)*0.18
# --- timeline ---
for k in np.arange(-0.2,0.6,np.pi/11.2):
    if k>=0: add(step(),k+0.02,0.8)
add(boing(560,0.22),0.62,0.6); add(ding(),0.66,0.6)
add(squeak(0.25),1.05); add(bloop(900),1.45)
add(bloop(650),2.15,0.8)
for k in np.arange(2.75,4.46,0.5): add(step(),k,1.0); add(squelch()*0.15,k+0.01)
add(tick(),3.6,1.5)
add(rattle(0.5),5.12); add(bonk(0.9),5.25)
add(squeak(0.75),5.7,1.2)
for q,g in ((6.95,0.7),(7.55,0.9),(8.15,1.2)): add(rattle(g),q); add(lp_fast(noise(0.3),40)*0.4*np.exp(-T(0.3)/0.1),q-0.1)
add(bloop(500),8.65,0.8); add(gulp(),9.45)
whistle([784,880,988,784,659],10.05,0.18)
for k in (11.15,11.3,11.45): add(tick(),k)
add(rattle(0.8),12.05); add(boing(420,0.2),12.05,0.5)
for k,f in enumerate((1568,1760,1975,1760)): add(tone(f,0.07)*0.05*np.sin(np.pi*T(0.07)/0.07),12.1+k*0.07)
add(tone(1200+300*np.sin(2*np.pi*40*T(0.6)),0.6)*0.04*np.sin(np.pi*T(0.6)/0.6),12.55)
add(whoosh(0.35),13.35,0.5); add(whoosh(0.35),13.75,0.5)
add(rattle(1.0),14.35); add(rattle(1.0),14.75); add(bonk(0.4),14.35); add(bonk(0.4),14.75)
add(autodoor(),14.5,0.35); add(autodoor(),15.55,0.3)
add(whoosh(0.3),15.0,1.0); add(sting(),15.15,1.0)
add(boing(700,0.2),16.25,0.7)
add(clink(1800,0.25),16.7,0.8)
add(fwip(),17.0); add(choir(),17.05)
add(brush(),18.15); add(brush(),18.27); add(whoosh(0.3),18.45,0.5)
cricket(18.95,0.85); add(wind(1.0),18.9)
add(autodoor(),19.95,0.8); add(ding(),20.1,0.5)
add(creak(2.0),20.1,1.0)
add(trombone(233,0.3),21.5); add(trombone(220,0.3),21.85); add(trombone(207,0.55,0.05,True),22.15)
add(click_(),22.15)
bpm=120; beat=60/bpm
music(0.25,5.45,mel1,0.42,True)
music(6.5,15.0,mel1,0.38,True)
music(18.0,18.9,mel2,0.4)
music(20.0,21.2,mel2,0.5,True)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.05):]=np.linspace(1,0,int(SR*0.05)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep2v2.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
