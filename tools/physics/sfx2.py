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

def errbeep():
    d=0.16; t=T(d); return tone(220,d,'sq')*0.07*np.minimum(1,t/0.005)*np.minimum(1,(d-t)/0.02)
def okchime():
    d=0.5; t=T(d); return (np.sin(2*np.pi*1046*t)+np.sin(2*np.pi*1568*t)*0.6)*np.exp(-t/0.18)*0.14
def waterrun(d,g=1.0):
    n=noise(d); t=T(d); s=(lp_fast(n,6)-lp_fast(n,30))*1.4; return s*g*0.35*np.minimum(1,t/0.05)*np.minimum(1,(d-t)/0.05)
def roar(d,g=1.0):
    n=noise(d); t=T(d); return lp_fast(n,14)*2.2*g*0.35*np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.03)
def buzz(d):
    t=T(d); f=230+30*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/SR; s=((ph/np.pi)%2-1)
    return lp_fast(s,4)*0.05*(0.6+0.4*np.sin(2*np.pi*13*t))
def squish():
    d=0.2; t=T(d); return (tone(300*np.exp(-t*6)+90,d)*0.3+lp_fast(noise(d),6)*0.4)*np.exp(-t/0.06)*0.6
def rub(t0,d):
    k=0
    while k<d: add(squeak(0.09)*0.8,t0+k); k+=0.14
def jingle(t0):
    seq=[('C5',0),('E5',0.18),('G4',0.36),('C5',0.54),('D5',0.9),('E5',1.08),('G4',1.26),('C5',1.62)]
    for nm,dt in seq: add(P(nm),t0+dt,0.6)
    for nm in ('C3','G3'): add(P(nm)*1.3,t0,0.8)
    for nm in ('F3',): add(P(nm)*1.3,t0+0.9,0.8)
    # final ring-out chord
    d=1.6; t=T(d); ch=sum(np.sin(2*np.pi*f*t)*a for f,a in ((261.6,1),(329.6,0.8),(392,0.7),(523.3,0.5)))*np.exp(-t/0.7)*0.12
    add(ch,t0+1.62)