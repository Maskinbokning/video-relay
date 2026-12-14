import os; os.environ['DUR']='22.0'
exec(open('sfxlib.py').read())
exec(open('sfx2.py').read())
def thud():
    d=0.5; t=T(d); return np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*7)*1.2+lp_fast(noise(d),8)*np.exp(-t*20)*0.5
def lowbat(t0):
    for k in range(3): add(tone(880,0.09)*0.25,t0+k*0.18,1.0)
def plugin(t0):
    add(click(),t0,0.9); add(tone(1320,0.12)*0.2*np.exp(-T(0.12)*20),t0+0.05,1.0)
def charge_up(t0,d):
    t=T(d); f=400+1400*(t/d)**0.8; add(tone(f,d)*0.16*np.minimum(1,t/0.05),t0,1.0)
def zapsnd(t0,d):
    t=T(d); s=np.sign(np.sin(2*np.pi*(60+30*np.sin(2*np.pi*7*t))*t))*0.3+noise(d)*0.5*(np.sin(2*np.pi*23*t)>0)
    add(lp_fast(s,3)*0.7,t0,1.0)
add(lp_fast(noise(22.0),80)*2.5*0.07,0.0,0.5)
# hook: alarm + low battery beeps
add(sting(),0.0,0.6); lowbat(0.1); lowbat(0.8)
add(errbeep(),0.45,0.4)
# sprint + slide
add(whoosh(0.5),1.3,0.7)
for k in np.arange(1.35,2.4,0.11): add(step(),k,0.5)
add(slide_whistle(0.3,900,500),2.35,0.5); add(thud(),2.65,0.6)
plugin(2.75); add(okchime(),2.85,0.5)
music(2.9,4.2,mel1,0.25,True)
# REX steals the outlet
for k in np.arange(4.0,4.9,0.3): add(step(),k,0.4)
add(boing(300,0.35),5.25,0.6); add(fwip(),5.25,0.6); plugin(5.35)
add(trombone(185,0.25),5.6,0.5); add(trombone(155,0.6,0.05,True),5.85,0.5)
# phone dies, faint
lowbat(6.0); add(tone(220,0.6)*0.25*np.exp(-T(0.6)*3),6.45,1.0)
add(slide_whistle(0.5,900,250),6.9,0.6); add(thud(),7.4,0.9)
cricket(7.5,0.5)
# MIA arrives with power bank
for k in np.arange(8.0,9.0,0.3): add(step(),k,0.4)
add(boing(800,0.2),8.6,0.6); add(choir(1.1),9.0,0.5); chime_gliss(9.4)
plugin(10.65); charge_up(10.7,1.6); add(ding(),12.3,0.7)
music(12.3,13.3,mel2,0.25,True)
# zap
zapsnd(13.3,0.9); add(thud(),13.3,0.6); add(sting(),13.32,0.4)
add(lp_fast(noise(1.2),40)*0.4*np.exp(-T(1.2)*2),13.75,0.6)
add(trombone(165,0.6,0.05,True),14.3,0.5)
# happy end
chime_gliss(15.4); add(choir(1.0),15.45,0.5)
music(15.4,18.6,mel1,0.28,True)
add(ding(),18.75,0.6); add(boing(700,0.2),19.0,0.5)
jingle(19.0)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.ones(N); fade[-int(SR*0.4):]=np.linspace(1,0,int(SR*0.4)); mix*=fade
mix=mix/np.max(np.abs(mix))*0.89
with wave.open('out/ep9s.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
