import math
from PIL import Image, ImageDraw, ImageFont
INK=(30,30,36); WHITE=(255,255,255); RED=(226,48,32); ORA=(255,128,24); YEL=(255,210,50); CORE=(255,246,200)
FONT="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def lerp(a,b,t): return a+(b-a)*t
def lc(a,b,t): return tuple(int(lerp(a[i],b[i],t)) for i in range(3))
# ---------- flame states ----------
STATES={
 "calm":     dict(h=46, w=17, side=0.0, bend=0.0,  flick=0.08,fs=2.0, heat=0.0, spark=0, smoke=0, dim=0),
 "annoyed":  dict(h=62, w=20, side=0.25,bend=0.0,  flick=0.55,fs=9.0, heat=0.3, spark=0, smoke=0, dim=0),
 "angry":    dict(h=95, w=28, side=0.6, bend=0.0,  flick=0.3, fs=7.0, heat=0.7, spark=2, smoke=0, dim=0),
 "furious":  dict(h=175,w=46, side=1.0, bend=0.0,  flick=0.35,fs=11.,heat=1.0, spark=8, smoke=0, dim=0),
 "shocked":  dict(h=110,w=15, side=0.0, bend=-0.55,flick=0.0, fs=0.0, heat=0.4, spark=0, smoke=0, dim=0),
 "exhausted":dict(h=20, w=10, side=0.0, bend=0.25, flick=0.15,fs=3.0, heat=0.0, spark=0, smoke=1, dim=1),
}
def mix(a,b,t): return {k:lerp(a[k],b[k],t) for k in a}
def tongue(cx,by,h,w,bend,flick,fs,t,ph=0.0):
    L=[];R=[]
    n=18
    for i in range(n+1):
        u=i/n
        mx=cx+bend*h*u*u + flick*w*0.6*math.sin(t*fs+u*5+ph)*u
        my=by-h*u
        hw=w*(1-u)**0.9*min(1,(u+0.06)/0.3)**0.55
        L.append((mx-hw,my)); R.append((mx+hw,my))
    bot=[(cx+w*0.62*math.cos(a),by+w*0.35*math.sin(a)) for a in [math.pi*j/8 for j in range(1,8)]]
    return L+R[::-1]+bot
def flame(d,cx,by,F,t,k=1.0,S=1):
    h=F["h"]*k; w=F["w"]*k
    heat=F["heat"]; dim=F["dim"]
    outer=lc(lc(ORA,RED,heat),(150,110,90),dim*0.6)
    mid=lc(lc(YEL,ORA,heat*0.3),(180,150,110),dim*0.6)
    core=lc(CORE,(220,200,170),dim*0.6)
    shapes=[(0,1.0,0.0)]
    if F["side"]>0.02:
        s=F["side"]; shapes=[(-1,0.55*s,-0.35),(1,0.55*s,0.35)]+shapes
    lay=[]
    for side,sc,bd in shapes:
        ox=side*w*0.55
        lay.append(dict(cx=cx+ox,h=h*(sc if side else 1),w=w*(0.6 if side else 1),bend=F["bend"]+bd,ph=side*1.7))
    def poly(l,f): return tongue(l["cx"],by,l["h"]*f,l["w"]*f,l["bend"],F["flick"],F["fs"],t,l["ph"])
    P=lambda pts:[(x*S,y*S) for x,y in pts]
    for l in lay: d.polygon(P(poly(l,1.0)),fill=INK,outline=INK,width=int(9*k*S))
    for l in lay: d.polygon(P(poly(l,1.0)),fill=outer)
    for l in lay: d.polygon(P([(x,by-(by-y)*1.0) for x,y in poly(l,0.62)]),fill=mid)
    d.polygon(P(poly(lay[-1],0.3)),fill=core)
    for i in range(int(F["spark"])):
        a=i*2.4+t*3; rr=(h*0.5+((t*120*k+i*37*k)%(h*0.8)))
        sx=cx+math.cos(a)*rr*0.55; sy=by-h*0.4-abs(math.sin(a))*rr*0.7
        d.ellipse([(sx-4*k)*S,(sy-4*k)*S,(sx+4*k)*S,(sy+4*k)*S],fill=YEL)
    if F["smoke"]>0.05:
        g=lc((235,235,235),(170,170,170),F["smoke"])
        pts=[(cx+10*k*math.sin(t*2+j*0.6)+j*2*k,by-h-8*k-j*7*k) for j in range(9)]
        d.line([(x*S,y*S) for x,y in pts],fill=g,width=int(6*k*S),joint="curve")
# ---------- poses (dx,dy from ground centre; y up negative) ----------
POSES={
 "stand":  dict(lean=0, el=[(-58,-335),(58,-335)], ha=[(-70,-255),(70,-255)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)]),
 "clench": dict(lean=0, el=[(-82,-370),(82,-370)], ha=[(-66,-290),(66,-290)], kn=[(-62,-125),(62,-125)], ft=[(-92,0),(92,0)]),
 "stomp":  dict(lean=-8,el=[(-80,-430),(80,-430)], ha=[(-60,-500),(60,-500)], kn=[(-75,-205),(40,-125)], ft=[(-70,-120),(60,0)]),
 "point":  dict(lean=10,el=[(-70,-350),(95,-425)], ha=[(-55,-280),(185,-440)],kn=[(-45,-125),(50,-125)], ft=[(-70,0),(80,0)],point=1),
 "explode":dict(lean=0, el=[(-100,-480),(100,-480)],ha=[(-120,-570),(120,-570)],kn=[(-70,-120),(70,-120)],ft=[(-110,0),(110,0)]),
 "sulk":   dict(lean=-6,el=[(-62,-355),(62,-355)], ha=[(40,-375),(-40,-385)], kn=[(-30,-125),(30,-125)], ft=[(-50,0),(50,0)],cross=1),
 "slump":  dict(lean=28,el=[(-30,-315),(45,-315)], ha=[(-25,-225),(55,-225)], kn=[(-38,-118),(42,-118)], ft=[(-55,0),(60,0)]),
 "shock":  dict(lean=-14,el=[(-90,-400),(90,-400)],ha=[(-115,-470),(115,-470)],kn=[(-40,-125),(40,-125)],ft=[(-62,0),(62,0)]),
}
def mixpose(a,b,t):
    r={"lean":lerp(a["lean"],b["lean"],t)}
    for key in ("el","ha","kn","ft"): r[key]=[(lerp(p[0],q[0],t),lerp(p[1],q[1],t)) for p,q in zip(a[key],b[key])]
    r["point"]=b.get("point",0) if t>0.5 else a.get("point",0); r["cross"]=b.get("cross",0) if t>0.5 else a.get("cross",0)
    return r
VIEW={"front":(1.0,0.0),"34":(0.72,0.36),"side":(0.32,0.5),"back":(1.0,None)}
def character(d,x,gy,k=1.0,view="front",expr="calm",F=None,pose="stand",t=0.0,S=1,shake=0.0,flip=1):
    P=POSES[pose] if isinstance(pose,str) else pose
    if F is None: F=STATES[expr]
    xs,fo=VIEW[view]
    sx=x+shake*math.sin(t*60)*k
    def T(p): return (sx+flip*p[0]*xs*k, gy+p[1]*k)
    lw=11*k
    def ln(pts,w=lw): d.line([(a*S,b*S) for a,b in pts],fill=INK,width=int(w*S),joint="curve")
    def circ(cx,cy,r,fill=INK,ol=INK,w=0): d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=fill,outline=ol,width=int(w*S))
    lean=P["lean"]*k*flip
    head=(sx+lean,gy-505*k); neck=(sx+lean*0.6,gy-447*k); hip=(sx,gy-250*k); sh=(sx+lean*0.5,gy-412*k)
    # legs + feet
    for i in (0,1):
        kn=T(P["kn"][i]); ft=T(P["ft"][i]); ln([hip,kn,ft])
        dirn = flip*(1 if view=="side" else (-1 if i==0 else 1))
        fx,fy=ft
        d.chord([(fx-20*k+dirn*10*k)*S,(fy-18*k)*S,(fx+20*k+dirn*22*k)*S,(fy+14*k)*S],180,360,fill=INK)
        d.rectangle([(fx-20*k+dirn*10*k)*S,(fy-2*k)*S,(fx+20*k+dirn*22*k)*S,(fy+4*k)*S],fill=INK)
    ln([neck,hip],12*k)
    order=(0,1)
    for i in order:
        el=T(P["el"][i]); ha=T(P["ha"][i]); ln([sh,el,ha])
        if P.get("point") and i==1:
            circ(*ha,13*k); ln([ha,(ha[0]+flip*28*k,ha[1]-4*k)],8*k)
        else: circ(*ha,15*k)
    # head
    hx,hy=head; r=55*k
    circ(hx,hy,r,WHITE,INK,8*k)
    # fuse wick + flame
    ln([(hx,hy-r+2*k),(hx-flip*3*k,hy-r-12*k)],7*k)
    Fv=dict(F)
    if view=="side": Fv["bend"]=F["bend"]-0.12*flip
    flame(d,hx-flip*3*k,hy-r-10*k,Fv,t,k,S)
    if fo is not None: face(d,hx+flip*fo*r,hy,k,expr,view,t,S,flip)
def face(d,cx,cy,k,expr,view,t,S,flip=1):
    def ln(pts,w): d.line([(a*S,b*S) for a,b in pts],fill=INK,width=int(w*k*S),joint="curve")
    def circ(x,y,r,fill=INK,ol=INK,w=0): d.ellipse([(x-r*k)*S,(y-r*k)*S,(x+r*k)*S,(y+r*k)*S],fill=fill,outline=ol,width=int(w*k*S))
    sp={"front":21,"34":17,"side":0}[view]
    eyes=[-1,1] if view!="side" else [0]
    sc=lambda s:(0.82 if (view=="34" and s*flip<0) else 1.0)
    E=lambda s,dx,dy:(cx+(s*sp+dx)*k*sc(s)*(1 if view!="side" else 1)+ (6*k*flip if view=="side" else 0), cy+dy*k)
    for s in eyes:
        ss=s if s else 1
        if expr=="calm":
            circ(*E(s,0,2),6); ln([E(s,-ss*13,-22),E(s,ss*13,-20)],7)
        elif expr=="annoyed":
            circ(*E(s,5*flip,4),6); ln([E(s,-12,-4),E(s,12,-4)],5)
            if ss<0: ln([E(s,-13,-20),E(s,13,-14)],7)
            else: ln([E(s,-13,-18),E(s,13,-20)],7)
        elif expr=="angry":
            circ(*E(s,0,4),7); ln([E(s,ss*16,-28),E(s,-ss*10,-12)],9)
        elif expr=="furious":
            circ(*E(s,0,4),4.5); ln([E(s,ss*18,-34),E(s,-ss*14,-10)],12)
        elif expr=="shocked":
            circ(*E(s,0,0),14,WHITE,INK,4); circ(*E(s,0,1),4.5); ln([E(s,-12,-34),E(s,0,-40),E(s,12,-34)],6)
        elif expr=="exhausted":
            circ(*E(s,0,6),5); ln([E(s,-12,0),E(s,12,0)],5); ln([E(s,-ss*14,-14),E(s,ss*12,-22)],6)
    mx=cx+(6*k*flip if view=="side" else 0); my=cy+30*k
    M=lambda dx,dy:(mx+dx*k*(0.7 if view=="side" else 1),my+dy*k)
    if expr=="calm": ln([M(-13,0),M(13,0)],6)
    elif expr=="annoyed": ln([M(-14,4),M(0,-1),M(14,2)],6)
    elif expr=="angry":
        pts=[M(-26,-2),M(24,-10),M(26,10),M(-26,14)]
        d.polygon([(a*S,b*S) for a,b in pts],fill=WHITE,outline=INK,width=int(5*k*S))
        ln([M(-26,6),M(25,0)],3)
        for i in (-12,0,12): ln([M(i,-6-i*0.3),M(i,12)],3)
    elif expr=="furious":
        pts=[M(-28,-6),M(28,-6),M(18,22),M(-18,22)]
        d.polygon([(a*S,b*S) for a,b in pts],fill=INK)
        d.polygon([(a*S,b*S) for a,b in [M(-24,-4),M(24,-4),M(22,3),M(-22,3)]],fill=WHITE)
        vx,vy=cx+30*k*flip,cy-34*k
        for a in (0.6,2.2,3.8,5.4): ln([(vx,vy),(vx+9*k*math.cos(a),vy+9*k*math.sin(a))],4) 
    elif expr=="shocked": circ(*M(0,4),11)
    elif expr=="exhausted":
        ln([M(-14,2),M(-5,-2),M(5,2),M(14,-2)],5)
        drop=(cx+46*k*flip,cy-10*k)
        d.polygon([(drop[0]*S,(drop[1]-12*k)*S),((drop[0]-7*k)*S,(drop[1]+3*k)*S),((drop[0]+7*k)*S,(drop[1]+3*k)*S)],fill=(120,190,240))
        circ(drop[0],drop[1]+4*k,7,(120,190,240),(120,190,240))
def font(sz,S=1): return ImageFont.truetype(FONT,int(sz*S))
