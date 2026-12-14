import numpy as np, math
COLS=[(0.95,0.2,0.25),(0.2,0.5,1.0),(0.2,0.9,0.35),(1.0,0.85,0.1)]
NAMES=['RED','BLUE','GREEN','YELLOW']
X0,X1=60,1020; TOP=430; FIN=1600; RB=36; RP=13; G=900
pegs=[]
for row in range(11):
    y=TOP+90+row*98; off=0 if row%2==0 else 68
    for x in np.arange(X0+60+off,X1-30,136): pegs.append((x,y))
PEGS=np.array(pegs,float)
def sim(seed,fps=30,sub=10,tmax=30):
    rng=np.random.default_rng(seed)
    P=np.array([[540-195+i*130+rng.uniform(-8,8),TOP-40] for i in range(4)],float)
    V=np.zeros((4,2)); V[:,0]=rng.uniform(-60,60,4)
    fin=[None]*4; frames=[]; hits=[]; t=0; dt=1/(fps*sub)
    for f in range(int(tmax*fps)):
        for s in range(sub):
            t+=dt
            act=np.array([fi is None for fi in fin])
            V[act,1]+=G*dt; P[act]+=V[act]*dt
            for i in np.where(act)[0]:
                d=P[i]-PEGS; dist=np.hypot(d[:,0],d[:,1]); j=np.argmin(dist)
                if dist[j]<RB+RP:
                    n=d[j]/dist[j]; vn=V[i]@n
                    if vn<0:
                        V[i]-=1.55*vn*n; V[i,0]+=rng.normal(0,25); hits.append((t,i))
                    P[i]=PEGS[j]+n*(RB+RP)
                if P[i,0]<X0+RB: P[i,0]=X0+RB; V[i,0]=abs(V[i,0])*0.7
                if P[i,0]>X1-RB: P[i,0]=X1-RB; V[i,0]=-abs(V[i,0])*0.7
                if P[i,1]>=FIN: fin[i]=t
            for i in range(4):
                for k in range(i+1,4):
                    if not(act[i] and act[k]): continue
                    d=P[i]-P[k]; dd=np.hypot(*d)
                    if 0<dd<2*RB:
                        n=d/dd; rel=(V[i]-V[k])@n
                        if rel<0: V[i]-=rel*n; V[k]+=rel*n
                        ov=2*RB-dd; P[i]+=n*ov/2; P[k]-=n*ov/2
        frames.append((P.copy(),list(fin),t))
        if all(fin) and t>max(fin)+2.5: break
    return frames,hits,fin
if __name__=='__main__':
    out=[]
    for s in range(120):
        fr,h,fin=sim(s)
        if not all(fin): continue
        order=np.argsort(fin); gap=fin[order[1]]-fin[order[0]]
        # leader changes: who is lowest over time
        leads=[int(np.argmax(f[0][:,1])) for f in fr if not any(x is not None for x in f[1])]
        ch=sum(1 for a,b in zip(leads,leads[1:]) if a!=b)
        out.append((s,round(min(fin),1),round(gap,2),ch,NAMES[order[0]]))
    for o in sorted(out,key=lambda o:(-(o[3]>=4 and 9<o[1]<15), o[2]))[:10]: print(o)
