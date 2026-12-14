import numpy as np, math
CX,CY,R=540,1000,400
G=1500.0; OMEGA=1.0; GAP=0.40; R0=16; GROW=1.5
def sim(seed,tmax=45,sub=10,fps=30):
    rng=np.random.default_rng(seed)
    p=np.array([CX+rng.uniform(-60,60),CY-rng.uniform(0,150)]); ang=rng.uniform(0,2*np.pi)
    v=np.array([math.cos(ang),math.sin(ang)])*rng.uniform(500,800)
    r=R0; dt=1/(fps*sub); frames=[]; bounces=[]; esc=None; t=0
    for f in range(int(tmax*fps)):
        for s in range(sub):
            t+=dt; v[1]+=G*dt; p=p+v*dt
            d=p-[CX,CY]; dist=np.hypot(*d)
            if esc is None and dist+r>=R:
                a=math.atan2(d[1],d[0]); gapc=(OMEGA*t)%(2*np.pi)  # gap centre angle
                da=(a-gapc+np.pi)%(2*np.pi)-np.pi
                half=GAP/2 - math.asin(min(1,r/R))
                if abs(da)<half:  # inside gap -> passes
                    if dist>R+r: esc=t
                    continue
                n=d/dist; vn=v@n
                if vn>0:
                    v=v-2*vn*n
                    sp=np.hypot(*v); 
                    if sp<650: v*=650/sp
                    r+=GROW; bounces.append(t)
                p=[CX,CY]+n*(R-r-0.01)
        frames.append((p.copy(),r,t))
        if esc and t>esc+3.2: break
    return frames,bounces,esc
if __name__=='__main__':
    res=[]
    for s in range(400):
        fr,b,e=sim(s)
        if e and 21<e<30:
            res.append((s,round(e,2),len(b),round(R0+GROW*len(b),1)))
    maxr=(GAP/2)*400  # approx
    for x in sorted(res,key=lambda x:-x[3])[:12]: print(x)
