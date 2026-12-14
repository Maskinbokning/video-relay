import numpy as np, math
CX,CY,R=540,1000,400
G=1500.0
def sim(seed,grow,r0=14,tmax=60,sub=12,fps=30,vmin=700):
    rng=np.random.default_rng(seed)
    p=np.array([CX+rng.uniform(-40,40),CY-rng.uniform(50,150)]); ang=rng.uniform(0,2*np.pi)
    v=np.array([math.cos(ang),math.sin(ang)])*rng.uniform(600,800)
    r=r0; dt=1/(fps*sub); frames=[]; bounces=[]; full=None; t=0
    for f in range(int(tmax*fps)):
        for s in range(sub):
            if full: t+=dt; continue
            t+=dt; v[1]+=G*dt; p=p+v*dt
            d=p-[CX,CY]; dist=np.hypot(*d)
            if dist+r>=R:
                n=d/max(dist,1e-6); vn=v@n
                if vn>0:
                    v=v-2*vn*n; sp=np.hypot(*v)
                    if sp<vmin: v*=vmin/sp
                    r=min(R-2,r+grow); bounces.append(t)
                    if r>=R-2: full=t
                p=[CX,CY]+n*(R-r-0.01)
        frames.append((p.copy(),r,t))
        if full and t>full+3.0: break
    return frames,bounces,full
if __name__=='__main__':
    for g in [3.5,4.5,5.5]:
        for s in range(3):
            fr,b,fu=sim(s,g); print(g,s,fu and round(fu,1),len(b))
