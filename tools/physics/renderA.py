import numpy as np, math, cairo
from common import *
from simA import *
SEED=294
frames,bounces,esc=sim(SEED,tmax=40)
T=len(frames)/FPS
# audio
ev=[]
for i,bt in enumerate(bounces):
    m=MELODY[i%len(MELODY)]+(12 if i>=len(MELODY) else 0)
    ev.append((bt,pluck(midi_hz(m),0.45,0.55)))
for m in [71,74,78,83]: ev.append((esc,pluck(midi_hz(m),1.6,0.35)))
n=np.random.default_rng(1).normal(0,1,int(SR*0.6)).astype(np.float32)*np.exp(-np.arange(int(SR*0.6))/SR*6).astype(np.float32)*0.25
ev.append((esc,n))
write_wav(mix(ev,T),'A.wav')
enc=Enc('A_v.mp4'); trail=[]
rng=np.random.default_rng(7); parts=None
for fi,(p,r,t) in enumerate(frames):
    c=enc.ctx(); c.set_source_rgb(0.04,0.04,0.07); c.paint()
    nb=sum(1 for b in bounces if b<=t)
    hue=(nb*0.045)%1
    since=min([t-b for b in bounces if b<=t],default=9)
    gapc=(OMEGA*t)%(2*np.pi)
    col=hsv(hue+0.5)
    # ring glow + ring
    a0=gapc+GAP/2; a1=gapc-GAP/2+2*np.pi
    pulse=max(0,1-since*5)
    for w,al in [(46,0.10+0.15*pulse),(28,0.22+0.2*pulse),(12,1.0)]:
        c.set_line_width(w); c.set_source_rgba(*col,al); c.new_path(); c.arc(CX,CY,R,a0,a1); c.stroke()
    # trail
    trail.append((p.copy(),r)); trail=trail[-14:]
    bc=hsv(hue)
    for k,(tp,tr) in enumerate(trail[:-1]):
        al=(k+1)/len(trail)*0.35
        c.set_source_rgba(*bc,al); c.arc(tp[0],tp[1],tr*(0.6+0.4*(k+1)/len(trail)),0,2*np.pi); c.fill()
    # ball
    c.set_source_rgba(*bc,0.25); c.arc(p[0],p[1],r+10,0,2*np.pi); c.fill()
    c.set_source_rgb(*bc); c.arc(p[0],p[1],r,0,2*np.pi); c.fill_preserve()
    c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke()
    # particles after escape
    if esc and t>=esc:
        if parts is None:
            k=160; ang=rng.uniform(0,2*np.pi,k); sp=rng.uniform(200,900,k)
            parts=[np.repeat(p[None],k,0).astype(float),np.stack([np.cos(ang)*sp,np.sin(ang)*sp],1),rng.uniform(0,1,k)]
        parts[1][:,1]+=900/FPS; parts[0]+=parts[1]/FPS
        life=max(0,1-(t-esc)/2.5)
        for (x,y),h in zip(parts[0],parts[2]):
            c.set_source_rgba(*hsv(h),life); c.arc(x,y,7,0,2*np.pi); c.fill()
    # texts
    if esc and t>=esc:
        s=min(1,(t-esc)*4)
        text(c,"IT ESCAPED!",W/2,300,int(110*(0.7+0.3*s)),(1,0.87,0.2),14)
        text(c,f"after {nb} bounces",W/2,400,56,(1,1,1),8)
    else:
        text(c,"WILL IT ESCAPE?",W/2,260,104,(1,1,1),14)
        text(c,"It grows with every bounce...",W/2,360,50,(1,0.87,0.2),8)
    text(c,f"BOUNCES: {nb}",W/2,1530,70,(1,1,1),10)
    fit=max(0,(400*math.sin(GAP/2)-r))
    text(c,f"BALL SIZE: {int(r*2)}   GAP: {int(2*400*math.sin(GAP/2))}",W/2,1610,44,(0.8,0.8,0.85),6)
    enc.push()
enc.close(); mux('A_v.mp4','A.wav','A.mp4'); print('T',T,'esc',esc,len(bounces))
