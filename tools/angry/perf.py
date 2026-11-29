import math, sys, copy, subprocess
from fuse import *
W,H,FPS=1080,1920,30
SS=2
def sm(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def interp(a,b,u):
    if isinstance(a,(int,float)) and isinstance(b,(int,float)): return a+(b-a)*u
    if isinstance(a,dict): return {k:interp(a[k],b.get(k,a[k]),u) for k in a}
    if isinstance(a,(list,tuple)) and len(a)==len(b) and not isinstance(a[0],str):
        r=[interp(x,y,u) for x,y in zip(a,b)]; return tuple(r) if isinstance(a,tuple) else r
    return b if u>0.5 else a
POSES.update({
 "zen":   dict(lean=0, el=[(-62,-345),(62,-345)], ha=[(-10,-392),(10,-392)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)]),
 "tense": dict(lean=0, el=[(-74,-352),(74,-352)], ha=[(-62,-278),(62,-278)], kn=[(-46,-122),(46,-122)], ft=[(-70,0),(70,0)]),
 "crouch":dict(lean=0, el=[(-92,-330),(92,-330)], ha=[(-66,-262),(66,-262)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)]),
 "dust":  dict(lean=4, el=[(-58,-335),(40,-352)], ha=[(-70,-255),(-34,-420)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)]),
 "stompR":dict(lean=8, el=[(-100,-470),(100,-470)],ha=[(-118,-560),(118,-560)],kn=[(-70,-122),(80,-205)],ft=[(-95,0),(70,-118)]),
 "stompL":dict(lean=-8,el=[(-100,-470),(100,-470)],ha=[(-118,-560),(118,-560)],kn=[(-80,-205),(70,-122)],ft=[(-70,-118),(95,0)]),
})
for p in POSES.values(): p.setdefault("point",0); p.setdefault("cross",0)
FACE0=dict(lick=0,bL=0,bR=0,byL=0,byR=0,bw=8,eo=1,pr=6.5,scl=0,lx=0,ly=0,mw=13,mo=0,mc=0,mt=0,teeth=0,closed=0,vein=0,tongue=0)
def char2(d,x,gy,k,pose,F,fc,t,sq=1.0,fill=WHITE,flip=1):
    P=pose
    def T(p):
        return (x+flip*p[0]*k/ math.sqrt(sq), gy+p[1]*k*sq)
    lw=11*k
    def ln(pts,w=lw): d.line([(a*SS,b*SS) for a,b in pts],fill=INK,width=max(1,int(w*SS)),joint="curve")
    def circ(cx,cy,r,f=INK,ol=INK,w=0): d.ellipse([(cx-r)*SS,(cy-r)*SS,(cx+r)*SS,(cy+r)*SS],fill=f,outline=ol,width=int(w*SS))
    lean=P["lean"]*k*flip
    head=(x+lean, gy-505*k*sq); neck=(x+lean*0.6,gy-447*k*sq); hip=(x,gy-250*k*sq); sh=(x+lean*0.5,gy-412*k*sq)
    for i in (0,1):
        kn=T(P["kn"][i]); ft=T(P["ft"][i]); ln([hip,kn,ft])
        dirn=flip*(-1 if i==0 else 1); fx,fy=ft
        d.chord([(fx-20*k+dirn*10*k)*SS,(fy-18*k)*SS,(fx+20*k+dirn*22*k)*SS,(fy+14*k)*SS],180,360,fill=INK)
        d.rectangle([(fx-20*k+dirn*10*k)*SS,(fy-2*k)*SS,(fx+20*k+dirn*22*k)*SS,(fy+4*k)*SS],fill=INK)
    ln([neck,hip],12*k)
    for i in (0,1):
        el=T(P["el"][i]); ha=T(P["ha"][i]); ln([sh,el,ha]); circ(*ha,15*k)
    hx,hy=head; r=55*k
    circ(hx,hy,r,tuple(int(c) for c in fill),INK,8*k)
    ln([(hx,hy-r+2*k),(hx-3*k,hy-r-12*k)],7*k)
    flame(d,hx-3*k,hy-r-10*k,F,t,k,SS)
    face2(d,hx,hy,k,fc)
    return (hx,hy,r,[T(P['ha'][0]),T(P['ha'][1])])
def face2(d,cx,cy,k,f):
    def ln(pts,w): d.line([((cx+a*k)*SS,(cy+b*k)*SS) for a,b in pts],fill=INK,width=max(1,int(w*k*SS)),joint="curve")
    def circ(x,y,r,fl=INK,ol=INK,w=0): d.ellipse([((cx+(x-r)*k))*SS,((cy+(y-r)*k))*SS,((cx+(x+r)*k))*SS,((cy+(y+r)*k))*SS],fill=fl,outline=ol,width=int(w*k*SS))
    for s,b,by in ((-1,f["bL"],f["byL"]),(1,f["bR"],f["byR"])):
        ex=s*21
        if f["closed"]>0.5:
            d.arc([((cx+(ex-11)*k))*SS,((cy-6*k))*SS,((cx+(ex+11)*k))*SS,((cy+14*k))*SS],200,340,fill=INK,width=int(5*k*SS))
        else:
            sr=6+9*f["scl"]
            if f["scl"]>0.05: circ(ex,2,sr*max(0.15,f["eo"]) if False else sr,WHITE,INK,3.5)
            ry=max(0.6,f["pr"]*f["eo"])
            d.ellipse([((cx+(ex+f["lx"]-f["pr"])*k))*SS,((cy+(3+f["ly"]-ry)*k))*SS,((cx+(ex+f["lx"]+f["pr"])*k))*SS,((cy+(3+f["ly"]+ry)*k))*SS],fill=INK)
        ln([(s*36,-24+by-b*4),(s*9,-20+by+b*12)],f["bw"])
    # mouth
    mw=f["mw"]; mo=f["mo"]; mt=f["mt"]; my=30
    if f["teeth"]>0.5 and mo<0.35:
        pts=[(-mw,my-8+mt*4),(mw,my-8-mt*4),(mw,my+8-mt*4),(-mw,my+8+mt*4)]
        d.polygon([((cx+a*k))*SS for a,b in pts] and [(((cx+a*k))*SS,((cy+b*k))*SS) for a,b in pts],fill=WHITE,outline=INK,width=int(4*k*SS))
        ln([(-mw,my+mt*4),(mw,my-mt*4)],2.5)
        for i in range(-2,3): xx=i*mw/3; ln([(xx,my-8-mt*4*xx/mw),(xx,my+8-mt*4*xx/mw)],2.5)
    elif mo>0.12:
        h=mo*30; top=my-h*0.5
        pts=[(-mw,top+mt*4),(mw,top-mt*4),(mw*0.7,top+h),(-mw*0.7,top+h)]
        d.polygon([(((cx+a*k))*SS,((cy+b*k))*SS) for a,b in pts],fill=INK)
        if f["teeth"]>0.5:
            tp=[(-mw*0.9,top+2+mt*4),(mw*0.9,top+2-mt*4),(mw*0.86,top+8-mt*4),(-mw*0.86,top+8+mt*4)]
            d.polygon([(((cx+a*k))*SS,((cy+b*k))*SS) for a,b in tp],fill=WHITE)
        if f["tongue"]>0.5: circ(0,top+h-5,mw*0.26,RED,RED)
    else:
        c=f["mc"]; ln([(-mw,my-c*7+mt*5),(-mw*0.4,my+c*3),(mw*0.4,my+c*3),(mw,my-c*7-mt*5)],6)
    if f.get('lick',0)>0.5:
        d.ellipse([((cx+(mw*0.2)*k))*SS,((cy+(my-2)*k))*SS,((cx+(mw*0.2+22)*k))*SS,((cy+(my+14)*k))*SS],fill=(236,80,90),outline=INK,width=int(3*k*SS))
    if f["vein"]>0.3:
        vx,vy=32,-36
        for a in (0.6,2.2,3.8,5.4): ln([(vx,vy),(vx+10*math.cos(a)*f["vein"],vy+10*math.sin(a)*f["vein"])],4)
