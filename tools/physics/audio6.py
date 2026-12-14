import os; os.environ['DUR']='20.0'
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


def alarm(d, g=1.0, muffled=False):
    t=T(d); s=tone(2400,d,'sq')*((t*8)%1<0.5)*((t*2)%1<0.75)*0.1
    if muffled: s=lp_fast(s,18)*2.2
    return s*g
def snore(t0,d):
    t=T(d); n=noise(d); s=lp_fast(n,40)*3*(0.5+0.5*np.sin(2*np.pi*0.7*t))**2+tone(70+20*np.sin(2*np.pi*0.7*t),d)*0.08*(0.5+0.5*np.sin(2*np.pi*0.7*t))
    add(s*0.25*np.minimum(1,t/0.3)*np.minimum(1,(d-t)/0.3),t0)
def slam(g=1.0):
    d=0.5; t=T(d); return (np.sin(2*np.pi*(80*np.exp(-t*4)+40)*t)*np.exp(-t/0.1)*1.2+lp_fast(noise(d),5)*np.exp(-t/0.05))*0.6*g
def clank():
    d=0.4; t=T(d); return (sum(np.sin(2*np.pi*f*t)*a for f,a in ((900,1),(1340,0.6),(2100,0.4)))*np.exp(-t/0.12)*0.2+lp_fast(noise(d),3)*np.exp(-t/0.03)*0.4)
def birds(t0,d):
    k=0.0
    while k<d:
        f=2600+400*np.sin(k*7); dd=0.08; tt=T(dd)
        add(tone(f+900*np.sin(2*np.pi*14*tt),dd)*0.05*np.sin(np.pi*tt/dd),t0+k); k+=0.14 if int(k*7)%3 else 0.45
def rustle(d):
    n=noise(d); t=T(d); return (n-lp_fast(n,4))*0.12*np.sin(np.pi*t/d)
def stretch(d):
    t=T(d); f=200*(3**(t/d)); return tone(f+20*np.sin(2*np.pi*30*t),d,'sq')*0.05*np.minimum(1,t/0.05)
def twang():
    d=0.6; t=T(d); return tone(110*(1+0.3*np.exp(-t*8)),d,'sq')*np.exp(-t/0.2)*0.18
add(alarm(0.55),0.0); add(slam(0.5),0.52)
snore(0.8,1.4)
add(alarm(0.18),2.2); add(slam(0.5),2.32); add(rustle(0.6),2.55)
add(alarm(0.18),3.6); add(whoosh(0.25),3.62,0.6); add(lp_fast(noise(0.15),10)*np.exp(-T(0.15)/0.04)*0.6,3.76)
add(alarm(0.65,1.0,True),3.95); add(alarm(0.2,1.3),4.6)
add(whoosh(0.3),4.72,0.7); add(clank(),5.15); add(clank()*0.5,5.32)
add(tick(),5.45); add(tick(),5.6); add(plip(),5.78)
add(boing(500,0.35),6.12,1.0); add(slide_whistle(0.35,400,1300),6.15,0.8)
for k in np.arange(6.7,8.4,0.12): add(whoosh(0.15),k,0.35)
for k in (6.9,7.2,7.5,7.8,8.0): add(clank()*0.5,k)
for k in np.arange(8.45,9.0,0.09): add(step(),k,1.0)
add(slam(1.2),9.05)
birds(9.4,1.9)
add(creak(0.5),10.3,1.0)
for k in np.arange(10.5,11.2,0.32): add(step(),k,0.6)
chime_gliss(11.55); add(ding(),11.55,0.6); add(lp_fast(noise(0.12),8)*np.exp(-T(0.12)/0.03)*0.4,11.98)
add(slide_whistle(0.7,1100,300),12.25,0.7); add(lp_fast(noise(0.35),20)*np.exp(-T(0.35)/0.1)*1.2,13.0)
snore(13.3,0.9); birds(13.3,0.8)
add(wind(1.0),14.0); add(rustle(0.6),14.35)
add(sting(),14.95,1.0)
add(boing(520,0.35),15.65,1.0); add(slide_whistle(0.3,400,1300),15.68,0.8)
add(stretch(0.45),15.95)
add(twang(),16.4); add(whoosh(0.45),16.42,1.0); add(slam(1.2),16.98)
add(alarm(0.9,0.9),18.3)
add(creak(0.3),18.6,0.8); add(ding(),18.95,0.7)
for k in range(6): add(tone(2600,0.05)*0.05*np.sin(np.pi*T(0.05)/0.05),19.0+k*0.07)
bpm=120; beat=60/bpm
music(0.8,2.2,mel2,0.25)
music(6.7,9.05,mel1,0.5,True)
music(11.55,14.0,mel2,0.4)
music(18.9,20.0,mel1,0.45,True)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.05):]=np.linspace(1,0,int(SR*0.05)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep3.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
