import os; os.environ['DUR']='19.6'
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

def tweet(t0):
    for i in range(3):
        d=0.12; tt=T(d); f=3200-i*300+600*np.sin(2*np.pi*12*tt)
        add(tone(f,d)*0.08*np.sin(np.pi*tt/d),t0+i*0.22)
def slide_whistle(d, f0, f1):
    t=T(d); f=f0*(f1/f0)**(t/d); s=tone(f*(1+0.01*np.sin(2*np.pi*6*t)),d)
    return s*0.1*np.minimum(1,t/0.05)*np.minimum(1,(d-t)/0.1)
def chime_gliss(t0):
    for i,f in enumerate((784,988,1175,1568,1976,2349)):
        add(np.sin(2*np.pi*f*T(0.8))*np.exp(-T(0.8)/0.35)*0.09, t0+i*0.04)
def plip():
    d=0.12; t=T(d); return tone(1400*np.exp(-t*10)+600,d)*np.exp(-t/0.03)*0.25
def tremolo(d):
    t=T(d); return tone(880,d)*0.035*(0.5+0.5*np.sin(2*np.pi*14*t))*np.minimum(1,t/0.2)
def patter(t0,t1):
    k=t0
    while k<t1: add(step()*0.8,k); k+=0.1

for k in np.arange(-0.3,0.55,np.pi/11):
    if k>=0: add(step(),k+0.02,0.8)
add(whoosh(0.25),0.8,0.5); add(boing(500,0.35),0.85,0.9); add(ding(),0.87,0.6)
add(whoosh(0.15),1.26,0.4); add(whoosh(0.15),1.34,0.4)
add(squeak(0.22),1.5); add(bloop(900),1.75)
add(bloop(650),1.98,0.7)
for k in np.arange(2.3,3.06,0.5): add(step(),k,1.0); add(squelch()*0.12,k+0.01)
add(clink(3000,0.3),2.85,0.8)
add(rattle(0.4),3.25); add(bonk(1.1),3.45)
add(squeak(0.8),3.7,1.2)
add(bloop(520),4.45,0.8)
patter(4.9,6.35)
for q in (5.2,5.55,5.9): add(rattle(0.8),q)
for k,f in enumerate((1568,1760,1975,1760)): add(tone(f,0.07)*0.05*np.sin(np.pi*T(0.07)/0.07),5.5+k*0.07)
whistle([784,880,988,784,659],6.45,0.13)
for k in (7.2,7.32,7.44): add(tick(),k)
add(rattle(0.9),7.55); add(boing(420,0.2),7.55,0.5)
for k,f in enumerate((1568,1760,1975,1760)): add(tone(f,0.07)*0.05*np.sin(np.pi*T(0.07)/0.07),7.62+k*0.07)
add(tremolo(0.8),8.2)
for k in np.arange(9.0,9.35,np.pi/12): add(step(),k+0.03,0.7)
add(creak(0.15),9.5,1.5)
for k in np.arange(9.6,9.98,np.pi/22): add(step(),k+0.02,0.9)
add(whoosh(0.3),9.65,0.8)
add(bonk(1.3),10.0)
add(boing(260,0.4),10.25,0.8); add(whoosh(0.3),10.25,0.7)
add(lp_fast(noise(0.2),12)*np.exp(-T(0.2)/0.04)*0.8,10.7)
tweet(10.75)
add(slide_whistle(0.5,300,900),10.85,0.6)
add(sting(),11.25,1.0); add(boing(720,0.2),11.25,0.6)
add(clink(2400,0.15),11.7,0.7); add(fwip(),11.85); add(choir(0.9),11.9)
add(bloop(700),13.25)
for k in np.arange(13.65,13.95,np.pi/10): add(step(),k+0.03,0.6)
chime_gliss(14.2); add(ding(),14.2,0.7)
add(clink(3200,0.25),14.45,0.6)
for k in np.arange(14.76,15.5,np.pi/10): add(step(),k+0.03,0.5)
add(creak(0.8),14.9,0.8); add(click_(),15.7,0.6)
for k in np.arange(15.6,16.2,np.pi/9): add(step(),k+0.03,0.6)
add(bonk(1.0),16.55); add(splash(),16.55,1.3)
add(plip(),17.4); add(slide_whistle(0.65,900,260),17.72,0.9)
add(trombone(155,0.45,0.04,True),18.38,0.9); add(plip(),18.9)
bpm=120; beat=60/bpm
music(0.0,0.8,mel1,0.4)
music(1.75,3.45,mel1,0.42,True)
music(4.9,8.2,mel1,0.36,True)
music(12.4,16.5,mel2,0.46,True)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.05):]=np.linspace(1,0,int(SR*0.05)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep2v4.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
