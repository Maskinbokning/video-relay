import numpy as np, math
from common import *
from simD import *
SEED=17
frames,hits,fin=sim(SEED); T=len(frames)/FPS
order=list(np.argsort(fin)); win=order[0]
ev=[]; last=-1; i=0
for ht,bi in hits:
    if ht-last<0.06: continue
    last=ht; m=MELODY[i%len(MELODY)]+12*(i//len(MELODY)>0); i+=1
    ev.append((ht,pluck(midi_hz(m),0.3,0.4)))
for k,idx in enumerate(order):
    ev.append((fin[idx],pluck(midi_hz([83,78,74,71][k]),0.9,0.4)))
for m in [71,75,78,83]: ev.append((fin[win],pluck(midi_hz(m),1.6,0.25)))
write_wav(mix(ev,T),'D.wav')
enc=Enc('D_v.mp4'); trails=[[] for _ in range(4)]
hit_t=np.full(len(PEGS),-9.0)
for P,fn,t in frames:
    c=enc.ctx(); c.set_source_rgb(0.04,0.04,0.07); c.paint()
    # pegs
    for j,(x,y) in enumerate(PEGS):
        d=np.hypot(*(P-[x,y]).T).min()
        if d<RB+RP+2: hit_t[j]=t
        g=max(0,1-(t-hit_t[j])*3)
        if g>0: c.set_source_rgba(1,1,1,0.35*g); c.arc(x,y,RP+12,0,2*np.pi); c.fill()
        c.set_source_rgb(0.75+0.25*g,0.75+0.25*g,0.8+0.2*g); c.arc(x,y,RP,0,2*np.pi); c.fill()
    # walls
    c.set_source_rgba(1,1,1,0.25); c.set_line_width(4)
    for x in (X0,X1): c.move_to(x,TOP-60); c.line_to(x,FIN+10); c.stroke()
    # finish line checkered
    sq=30
    for k in range(int((X1-X0)/sq)):
        for row in range(2):
            c.set_source_rgb(*((1,1,1) if (k+row)%2==0 else (0.1,0.1,0.1))); c.rectangle(X0+k*sq,FIN+row*sq/2,sq,sq/2); c.fill()
    # balls
    for i_,(x,y) in enumerate(P):
        trails[i_].append((x,y)); trails[i_]=trails[i_][-8:]
        for k,(tx,ty) in enumerate(trails[i_][:-1]):
            c.set_source_rgba(*COLS[i_],(k+1)/8*0.3); c.arc(tx,ty,RB*0.8,0,2*np.pi); c.fill()
        c.set_source_rgb(*COLS[i_]); c.arc(x,y,RB,0,2*np.pi); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke()
    done=[k for k in order if fn[k] is not None]
    if fn[win] is None:
        text(c,"PICK A COLOR!",W/2,230,110,(1,1,1),14)
        for k in range(4):
            cx=W/2-225+k*150; c.set_source_rgb(*COLS[k]); c.arc(cx,320,34,0,2*np.pi); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(5); c.stroke()
    else:
        text(c,f"{NAMES[win]} WINS!",W/2,250,120,COLS[win],14)
        text(c,f"Did you pick {NAMES[win]}?",W/2,350,58,(1,1,1),8)
    # ranking under finish
    for rk,k in enumerate(done):
        text(c,f"{rk+1}. {NAMES[k]}",W/2,1700+rk*0,1,(1,1,1),0)  # placeholder no-op
    enc.push()
enc.close(); mux('D_v.mp4','D.wav','D.mp4'); print(T,[NAMES[k] for k in order],[round(fin[k],2) for k in order])
