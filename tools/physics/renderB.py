import numpy as np, math
from common import *
from simB import *
frames,bounces,full=sim(0,5.5)
T=len(frames)/FPS
ev=[]; last=-1; i=0
for bt in bounces:
    if bt-last<0.055: continue
    m=MELODY[i%len(MELODY)]+12*min(2,i//len(MELODY)); i+=1; last=bt
    ev.append((bt,pluck(midi_hz(m),0.4,0.5)))
for m in [59,66,71,74,78,83]: ev.append((full,pluck(midi_hz(m),2.0,0.3)))
nz=np.random.default_rng(2).normal(0,1,int(SR*0.8)).astype(np.float32)*np.exp(-np.arange(int(SR*0.8))/SR*5).astype(np.float32)*0.3
ev.append((full,nz))
write_wav(mix(ev,T),'B.wav')
enc=Enc('B_v.mp4'); rng=np.random.default_rng(3); parts=None; trail=[]
for (p,r,t) in frames:
    c=enc.ctx(); c.set_source_rgb(0.04,0.04,0.07); c.paint()
    nb=sum(1 for b in bounces if b<=t); since=min([t-b for b in bounces if b<=t],default=9)
    hue=(nb*0.03)%1; pulse=max(0,1-since*6)
    pct=min(100,(r/R)**2*100)
    if not(full and t>=full):
        col=hsv(hue+0.5)
        for w,al in [(46,0.10+0.15*pulse),(28,0.22+0.2*pulse),(12,1.0)]:
            c.set_line_width(w); c.set_source_rgba(*col,al); c.new_path(); c.arc(CX,CY,R,0,2*np.pi); c.stroke()
        trail.append((p.copy(),r)); trail=trail[-10:]
        bc=hsv(hue)
        for k,(tp,tr) in enumerate(trail[:-1]):
            c.set_source_rgba(*bc,(k+1)/len(trail)*0.3); c.arc(tp[0],tp[1],tr,0,2*np.pi); c.fill()
        c.set_source_rgb(*bc); c.arc(p[0],p[1],r,0,2*np.pi); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke()
        text(c,"WILL IT FILL THE CIRCLE?",W/2,260,84,(1,1,1),12)
        text(c,"It grows with every bounce...",W/2,355,50,(1,0.87,0.2),8)
        text(c,f"{pct:.1f}% FULL",W/2,1540,84,(1,1,1),12)
    else:
        dt_=t-full
        if parts is None:
            k=400; ang=rng.uniform(0,2*np.pi,k); rr=np.sqrt(rng.uniform(0,1,k))*R
            pos=np.stack([CX+np.cos(ang)*rr,CY+np.sin(ang)*rr],1); sp=rng.uniform(300,1300,k)
            parts=[pos,np.stack([np.cos(ang)*sp,np.sin(ang)*sp],1),rng.uniform(0,1,k)]
        if dt_<0.15:
            c.set_source_rgba(1,1,1,1-dt_/0.15); c.paint()
        parts[1][:,1]+=1200/FPS; parts[0]+=parts[1]/FPS
        for (x,y),h in zip(parts[0],parts[2]):
            c.set_source_rgb(*hsv(h)); c.arc(x,y,9,0,2*np.pi); c.fill()
        text(c,"100% FULL!",W/2,300,120,(1,0.87,0.2),14)
        text(c,f"{nb} bounces",W/2,410,60,(1,1,1),8)
    enc.push()
enc.close(); mux('B_v.mp4','B.wav','B.mp4'); print(T,full,len(bounces))
