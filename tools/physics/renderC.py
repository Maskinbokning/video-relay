# Every bounce = +1 ball (no gravity), ring breaks at 1000
import numpy as np, math
from common import *
CX,CY,R=540,1000,420; rng=np.random.default_rng(11)
P=np.array([[CX,CY]],float); a=rng.uniform(0,2*np.pi); V=np.array([[math.cos(a),math.sin(a)]])*520; HUE=np.array([0.0])
r=9; LIMIT=1000; sub=4; dt=1/(FPS*sub); t=0; bounces=[]; brk=None; frames=0
enc=Enc('C_v.mp4'); parts=None
while True:
    if brk is None:
        for s in range(sub):
            t+=dt; P+=V*dt
            d=P-[CX,CY]; dist=np.hypot(d[:,0],d[:,1]); hit=(dist+r>=R)&((V*d).sum(1)>0)
            idx=np.where(hit)[0]
            if len(idx):
                n=d[idx]/dist[idx,None]; vn=(V[idx]*n).sum(1)
                V[idx]-=2*vn[:,None]*n; P[idx]=[CX,CY]+n*(R-r-0.5)
                k=min(len(idx),LIMIT-len(P))
                if k>0:
                    ang=rng.uniform(0,2*np.pi,k)
                    P=np.vstack([P,np.repeat([[CX,CY]],k,0)+rng.normal(0,4,(k,2))]); V=np.vstack([V,np.stack([np.cos(ang),np.sin(ang)],1)*rng.uniform(450,600,k)[:,None]])
                    HUE=np.concatenate([HUE,rng.uniform(0,1,k)])
                for _ in idx[:3]: bounces.append(t)
                if len(P)>=LIMIT and brk is None: brk=t
    else:
        t+=1/FPS; P+=V/FPS
    c=enc.ctx(); c.set_source_rgb(0.04,0.04,0.07); c.paint()
    n=len(P)
    if brk is None or t-brk<0.05:
        hue=(n/300)%1
        for w,al in [(40,0.12),(24,0.25),(10,1)]:
            c.set_line_width(w); c.set_source_rgba(*hsv(hue+0.5),al); c.new_path(); c.arc(CX,CY,R,0,2*np.pi); c.stroke()
    else:
        if parts is None:
            k=60; ang=np.linspace(0,2*np.pi,k,endpoint=False)
            parts=[np.stack([CX+np.cos(ang)*R,CY+np.sin(ang)*R],1),np.stack([np.cos(ang),np.sin(ang)],1)*rng.uniform(200,600,(k,1)),ang]
        parts[0]+=parts[1]/FPS
        for (x,y),ag in zip(parts[0],parts[2]):
            c.set_source_rgb(*hsv((n/300)%1+0.5)); c.set_line_width(10); c.move_to(x-math.sin(ag)*22,y+math.cos(ag)*22); c.line_to(x+math.sin(ag)*22,y-math.cos(ag)*22); c.stroke()
    for (x,y),h in zip(P,HUE):
        c.set_source_rgb(*hsv(h)); c.arc(x,y,r,0,2*np.pi); c.fill()
    if brk is None:
        text(c,"EVERY BOUNCE = +1 BALL",W/2,250,84,(1,1,1),12)
        text(c,"Can the circle hold 1000?",W/2,345,52,(1,0.87,0.2),8)
    else:
        text(c,"THE CIRCLE BROKE!",W/2,280,96,(1,0.87,0.2),14)
    text(c,f"BALLS: {n}",W/2,1560,96,(1,1,1),14)
    enc.push(); frames+=1
    if brk and t>brk+2.6: break
    if t>40: break
enc.close(); T=frames/FPS
ev=[]; last=-1; i=0
for bt in bounces:
    if bt-last<0.07: continue
    m=MELODY[i%len(MELODY)]+12*min(2,i//len(MELODY)); i+=1; last=bt
    ev.append((bt,pluck(midi_hz(m),0.35,0.45)))
if brk:
    for m in [59,66,71,78,83]: ev.append((brk,pluck(midi_hz(m),1.8,0.3)))
    nz=np.random.default_rng(2).normal(0,1,int(SR*0.8)).astype(np.float32)*np.exp(-np.arange(int(SR*0.8))/SR*5).astype(np.float32)*0.35
    ev.append((brk,nz))
write_wav(mix(ev,T),'C.wav'); mux('C_v.mp4','C.wav','C.mp4'); print('T',round(T,1),'break',brk and round(brk,1))
