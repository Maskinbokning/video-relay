import sys, json, random
sys.path.insert(0,'/home/claude/angry')
from perf import *
# Episode 08 - When You Spill Hot Coffee On Yourself... (template: ep07/ep02, the short winners)
# Hook: frame 0 = coffee already splashing onto his face from the mug (SPLASH!), top caption explains it without sound.
# Escalations: sip splash -> blows too hard, splash back -> shakes the mug, it flips onto his head (TSSS, flame out).
# Explosion relights the flame and rockets the mug into the sky. Calm "Never mind."
# Twist/loop: the mug falls back, he catches it full of coffee, proud... careful sip -> SPLASH = frame 0.
VJ=json.load(open('voice.json')); ENV=VJ['env']; SEGS=VJ['segs']
SUBS=[(a-0.05,min(b+0.45,(SEGS[i+1][1]-0.06) if i+1<len(SEGS) else b+0.6),txt) for i,(k,a,b,txt) in enumerate(SEGS)]
DUR=12.0
def speaking(t):
    for k,a,b,txt in SEGS:
        if a-0.04<=t<b+0.04: return k
def envf(t):
    i=int(t*30); return ENV[i] if 0<=i<len(ENV) else 0
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            big='COFFEE' in txt; sz=104 if big else 70
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1600*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
CAPTION="When you spill hot coffee\non yourself"
def topcap(d):
    # rule 9: situation readable without sound, from frame 0
    d.rounded_rectangle([90*SS,170*SS,990*SS,370*SS],radius=int(34*SS),fill=INK)
    d.multiline_text((540*SS,270*SS),CAPTION,font=font(62,SS),fill=WHITE,anchor='mm',align='center',spacing=int(8*SS))
F0=STATES
POSES.update({
 "sip":    dict(lean=-4, el=[(-90,-330),(118,-388)], ha=[(-62,-268),(62,-458)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hold":   dict(lean=0,  el=[(-90,-330),(112,-336)], ha=[(-62,-268),(84,-392)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "blow":   dict(lean=-3, el=[(-90,-330),(114,-372)], ha=[(-62,-268),(70,-428)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "glare":  dict(lean=4,  el=[(-92,-332),(138,-392)], ha=[(-80,-276),(196,-430)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "fists":  dict(lean=0,  el=[(-100,-345),(100,-345)], ha=[(-84,-282),(84,-282)], kn=[(-44,-125),(44,-125)], ft=[(-60,0),(60,0)],point=0,cross=0),
 "catch":  dict(lean=2,  el=[(-90,-330),(132,-452)], ha=[(-62,-268),(102,-548)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hips":   dict(lean=0, el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "crouchc":dict(lean=0, el=[(-92,-330),(92,-330)], ha=[(-66,-262),(66,-262)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
CAM0=dict(zoom=2.8,cx=0,cy=-470)
SHOCK=dict(closed=0,eo=1,scl=1.0,pr=3,mo=0.7,mw=16,mc=0,mt=0,teeth=0,bR=-1.0,bL=-1.0,lx=0,ly=4)
PAIN=dict(closed=0,eo=0.08,scl=0,pr=6,mo=0,mw=22,mc=-0.7,teeth=1,mt=0,bR=-1.3,bL=-1.3,lx=0,ly=0)
ANNOY=dict(closed=0,eo=1,scl=0,pr=6,mo=0,mw=13,teeth=0,bR=0.8,bL=0.3,mt=0.5,mc=-0.2,lx=0,ly=0)
SMILE=dict(closed=1,mc=0.85,mw=12,eo=1,scl=0,pr=6,mo=0,teeth=0,bR=0,bL=0,mt=0)
BLOW=dict(closed=0,eo=0.55,scl=0,pr=6,mo=0.45,mw=7,mc=0,teeth=0,bR=0.5,bL=0.5,mt=0,lx=4,ly=4)
CARE=dict(closed=0,eo=0.6,scl=0,pr=6,mo=0,mw=9,mc=0.15,teeth=0,bR=-0.5,bL=-0.5,mt=0,lx=5,ly=5)
SIP=dict(closed=1,eo=1,scl=0,pr=6,mo=0.15,mw=8,mc=0.2,teeth=0,bR=-0.3,bL=-0.3,mt=0)
BASE=dict(pose=copy.deepcopy(POSES["sip"]),F=fs("shocked",h=110),face=face(**PAIN),sq=0.94,fill=WHITE,x=0,y=0,**CAM0)
KEYS=[]
def key(t,**ch):
    prev=copy.deepcopy(KEYS[-1][1] if KEYS else BASE)
    for k,v in ch.items():
        if k=="pose": prev["pose"]=copy.deepcopy(POSES[v])
        elif k=="F": prev["F"]=v if isinstance(v,dict) else fs(v)
        elif k=="face": prev["face"]=v
        elif k=="fc": prev["face"].update(v)
        else: prev[k]=v
    KEYS.append((t,prev))
def cut(t,**ch): key(t-0.001); key(t,**ch)
# splash 1 (frame 0)
key(0); key(0.3)
key(0.65,pose="hold",sq=1.0,face=face(**SHOCK),F=fs("annoyed",h=70))
key(1.2,face=face(**ANNOY))
key(1.45,pose="blow",face=face(**BLOW))
key(1.72,fc=dict(mo=0.6,mw=6))
# splash 2: blew too hard
key(1.75,face=face(**PAIN),F=fs("shocked",h=135),sq=0.94)
key(2.1)
key(2.4,pose="glare",sq=1.0,face=face(**dict(ANNOY,bR=1.2,bL=0.9,lx=7,ly=2)),F=fs("angry",h=85))
key(2.9)
# mug slips out of the shaking hand and flips onto his head
key(3.05,pose="fists",face=face(**dict(SHOCK,scl=1.2,mo=0.9,ly=-6)))
key(3.25,face=face(**PAIN),F=fs("exhausted",h=14),sq=0.9)
key(3.5)
key(3.7,sq=1.0,face=face(**dict(ANNOY,eo=0.55,bR=1.2,bL=1.0,mt=0.3)),zoom=3.1,cy=-500)
key(4.6,fc=dict(eo=0.9,mc=-0.3,mt=0.6,bR=1.4,bL=1.2),zoom=3.5,cy=-510)
key(5.0,zoom=3.7,cy=-515)
key(5.2,pose="crouchc",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),zoom=3.8,cy=-520)
key(5.52)
key(5.56,pose="stompR",sq=1.15,face=face(**dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0,ly=0,lx=0)),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=2.1,cx=0,cy=-420)
key(7.05,sq=1.0)
cut(7.1,pose="hips",sq=1.0,face=face(**SMILE),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,**CAM0)
key(7.28)
key(7.42,pose="pinch")
key(7.6,F=fs("calm",flick=0.05,h=36))
key(7.85,pose="hips")
key(8.2)
key(8.35,face=face(**dict(SHOCK,scl=0.4,mo=0.3,ly=-6)))   # whistle from above: eyes up
key(8.6,pose="catch")
key(8.8,sq=0.93,face=face(**dict(SHOCK,scl=0.6,mo=0.5,ly=-3)))   # catches it
key(8.95,sq=1.0)
key(9.15,face=face(**SMILE))                                # proud grin
key(9.7)
key(10.0,pose="hold",face=face(**CARE))                     # looks at the full mug
key(10.7)
key(11.84,pose="sip",face=face(**SIP))                      # very careful sip...
key(11.9,face=face(**PAIN),F=fs("shocked",h=110),sq=0.94)   # SPLASH -> frame 0
key(DUR)
key(DUR+0.1)
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
SPL=[-0.12,1.75,DUR-0.12]          # splash moments (the first is 0.12 s before frame 0 so frame 0 is mid-splash)
HITS=[(-0.12,"SPLASH!"),(1.75,"SPLASH!"),(3.25,"TSSS!"),(DUR-0.12,"SPLASH!")]
STAINS=[(-0.12,-40,-30,10),(1.75,30,30,15),(1.75,-36,30,10),(3.25,30,-34,14)]
MUGROT=[(-0.12,-78),(0.3,-78),(0.65,0),(1.45,0),(1.6,-12),(1.75,-40),(2.1,0),(2.9,0),
        (8.8,0),(10.7,0),(11.84,-55),(11.9,-78),(DUR+0.2,-78)]
def lin(P,t):
    for i in range(len(P)-1):
        t0,a=P[i]; t1,b=P[i+1]
        if t0<=t<t1: return a+(b-a)*sm((t-t0)/(t1-t0))
    return P[-1][1]
def mugstate(t,hand,hx,hy,k):
    """(X,Y,rot_deg,mode) mode: hand/fly/head/rocket/fall"""
    hxm,hym=hand[0]+4*k,hand[1]-24*k
    headpos=(hx-3*k,hy-55*k-27*k)
    if t<2.9 or t>=8.8:
        r=lin(MUGROT,t)
        if 2.4<=t<2.9: hxm+=math.sin(t*60)*5*k*(t-2.4)/0.5          # angry shaking hand
        return hxm,hym,r,"hand"
    if t<3.05:   # slips upward out of the hand
        u=(t-2.9)/0.15; return hxm-10*k*u,hym-60*k*u,-60*u,"fly"
    if t<3.25:
        u=sm((t-3.05)/0.2); sx,sy=hxm-10*k,hym-60*k
        return sx+(headpos[0]-sx)*u, sy+(headpos[1]-sy)*u-140*k*math.sin(math.pi*u), -60-300*u, "fly"
    if t<5.56:
        jig=0
        if t>=4.5: jig=math.sin(t*50)*(2+6*(t-4.5))
        bob=math.sin(t*3)*1.5 if t<4.5 else 0
        return headpos[0]+jig*k*0.6, headpos[1]+bob*k, 180+jig*0.8, "head"
    if t<6.3:
        u=t-5.56; return headpos[0]+u*60*k, headpos[1]-u*u*5200-u*600, 180+u*900, "rocket"
    if t<8.3: return None
    # 8.3 -> 8.8 falls back from the sky, spinning, lands upright in the hand
    u=(t-8.3)/0.5; return hxm, -200+(hym+200)*u*u, 360*(1-u)*2, "fall"
def draw_mug(d,X,Y,k,rot,mode,t):
    s=k*1.25; a=math.radians(rot); c,sn=math.cos(a),math.sin(a)
    def R(px,py): return ((X+(px*c-py*sn)*s)*SS,(Y+(px*sn+py*c)*s)*SS)
    lw=max(1,int(4*s*SS))
    # handle
    hp=[R(19+11*math.cos(b),-4+13*math.sin(b)) for b in [math.pi*(-0.5+j/12) for j in range(13)]]
    d.line(hp,fill=INK,width=int(10*s*SS),joint="curve"); d.line(hp,fill=(222,66,52),width=int(4.5*s*SS),joint="curve")
    body=[R(-20,-24),R(20,-24),R(17,24),R(-17,24)]
    d.polygon(body,fill=(222,66,52),outline=INK,width=lw)
    d.polygon([R(-19.2,-8),R(19.2,-8),R(18.6,0),R(-18.6,0)],fill=WHITE)
    d.polygon(body,outline=INK,width=lw)
    rim=[R(20*math.cos(b),-24+5.5*math.sin(b)) for b in [j/20*math.tau for j in range(20)]]
    inner=[R(17*math.cos(b),-23+4*math.sin(b)) for b in [j/20*math.tau for j in range(20)]]
    d.polygon(rim,fill=(250,238,226),outline=INK,width=lw)
    d.polygon(inner,fill=(112,62,30))
def steam(d,X,Y,k,t,n=3,big=1.0,spread=14):
    for j in range(n):
        ph=(t*0.9+j/n)%1
        x0=X+(j-(n-1)/2)*spread*k; pts=[]
        for q in range(9):
            v=q/8; yy=Y-(18+70*big*v+40*big*ph)*k; xx=x0+math.sin(v*6+t*5+j)*6*k*big
            pts.append((xx*SS,yy*SS))
        w=int((7*big)*k*SS*(1-ph*0.6))
        d.line(pts,fill=(205,205,205),width=w+int(3*SS),joint="curve"); d.line(pts,fill=(255,255,255),width=max(1,w-int(1*SS)),joint="curve")
def drops(d,t,t0,ox,oy,k,dirx,diry,n=16,seed=1):
    u=t-t0
    if not (0<=u<0.5): return
    rnd=random.Random(seed)
    for j in range(n):
        vx=dirx*rnd.uniform(260,700)+rnd.uniform(-90,90); vy=diry*rnd.uniform(220,600)+rnd.uniform(-120,120)
        x=ox+vx*u*k; y=oy+(vy*u+700*u*u)*k; r=rnd.uniform(5,11)*k*(1-u*0.8)
        d.ellipse([(x-r)*SS,(y-r*1.2)*SS,(x+r)*SS,(y+r*1.2)*SS],fill=(120,68,32),outline=INK,width=max(1,int(1.5*k*SS)))
def stain(d,X,Y,r,k,seed):
    rnd=random.Random(seed)
    for j in range(5):
        a=rnd.uniform(0,math.tau); rr=r*rnd.uniform(0.45,0.75); cx=X+math.cos(a)*r*0.45; cy=Y+math.sin(a)*r*0.45
        d.ellipse([(cx-rr)*SS,(cy-rr)*SS,(cx+rr)*SS,(cy+rr)*SS],fill=(150,92,48))
def room(d,S2,Z):
    d.rectangle([0,0,W*SS,H*SS],fill=(214,236,232))
    # window
    d.rectangle([*P2(S2,-300,-780),*P2(S2,-120,-590)],fill=(120,196,250),outline=INK,width=int(6*Z*SS))
    d.ellipse([*P2(S2,-190,-760),*P2(S2,-150,-720)],fill=(255,226,90))
    d.line([P2(S2,-210,-780),P2(S2,-210,-590)],fill=INK,width=int(5*Z*SS)); d.line([P2(S2,-300,-685),P2(S2,-120,-685)],fill=INK,width=int(5*Z*SS))
    # kitchen shelf with a coffee machine
    d.rectangle([*P2(S2,110,-640),*P2(S2,290,-626)],fill=(170,120,80),outline=INK,width=int(4*Z*SS))
    d.rectangle([*P2(S2,150,-740),*P2(S2,230,-640)],fill=(70,70,78),outline=INK,width=int(4*Z*SS))
    d.rectangle([*P2(S2,170,-725),*P2(S2,210,-705)],fill=(160,220,250),outline=INK,width=int(3*Z*SS))
    d.rectangle([*P2(S2,-900,-30),*P2(S2,900,0)],fill=(190,214,210))
    fx,fy=S2(0,0)
    if fy<H:
        d.rectangle([0,fy*SS,W*SS,H*SS],fill=(196,150,110)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
def P2(S2,a,b): p=S2(a,b); return (p[0]*SS,p[1]*SS)
def burst(d,X,Y,Z,u,col=(255,236,90)):
    n=12; pts=[]
    for j in range(n*2):
        a=j*math.pi/n; r=(118 if j%2==0 else 58)*Z*(0.8+0.4*u)
        pts.append((X+math.cos(a)*r,Y+math.sin(a)*r*0.8))
    d.polygon([(a*SS,b*SS) for a,b in pts],fill=col,outline=INK,width=int(4*Z*SS))
def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*3
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    for bt in (1.3,4.25,9.5):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=min(fc["eo"],0.1)
    if 2.4<=t<2.9: fc["byR"]-=5*abs(math.sin(t*40))
    if 3.7<=t<4.6: fc["byR"]-=6*abs(math.sin(t*40))*(1 if int(t*6)%3 else 0)
    if 4.6<=t<5.2: fc["byR"]-=(4+6*(t-4.6)/0.6)*abs(math.sin(t*45)); fc["byL"]-=3*abs(math.sin(t*39))
    if 5.2<=t<5.56: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    tremble=0
    if 4.5<=t<5.2: tremble=1.4
    if 5.2<=t<5.56: tremble=4.5
    shake=0
    for ht,_ in HITS:
        if ht<=t<ht+0.25: shake=max(shake,11*(1-(t-ht)/0.25))
    if t<0.13: shake=max(shake,11*(1-(t+0.12)/0.25))
    if 5.56<=t<7.1:
        pose=copy.deepcopy(POSES["stompR" if int((t-5.56)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-5.56)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-5.56)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='coffee': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        elif sp=='never': fc['mo']=0.12+0.35*e if e>0.05 else 0.05; fc['mw']=10
        elif sp=='ow': fc['mo']=0.2+0.6*e if e>0.05 else 0.08; fc['mw']=16; fc['teeth']=1
        else: fc['mo']=0.08+0.3*e if e>0.05 else 0.04; fc['mw']=max(fc['mw'],10); fc['teeth']=1
    ox=540+math.sin(t*71)*shake+math.sin(t*53)*shake*0.6; oy=960+math.cos(t*67)*shake
    def S2(wx,wy): return (ox+(wx-cxw)*Z, oy+(wy-cyw)*Z)
    im=Image.new("RGB",(W*SS,H*SS)); d=ImageDraw.Draw(im)
    expl = 5.56<=t<7.1
    if expl:
        d.rectangle([0,0,W*SS,H*SS],fill=(255,214,170))
        cx_,cy_=S2(s["x"],-560)
        for j in range(28):
            a=j*math.tau/28+t*0.6
            pts=[(cx_+math.cos(a)*250,cy_+math.sin(a)*250),(cx_+math.cos(a+0.05)*2400,cy_+math.sin(a+0.05)*2400),(cx_+math.cos(a-0.05)*2400,cy_+math.sin(a-0.05)*2400)]
            d.polygon([(x*SS,y*SS) for x,y in pts],fill=(255,186,120))
    else:
        room(d,S2,Z)
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,s["y"])
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    k=Z
    # coffee stains on his face (burnt off by the explosion)
    for st,bx,by,r in STAINS:
        tt=t if t<11.5 else t-DUR      # loop: only the first stain exists at the end
        if tt>=st and not (t>=5.9 and t<11.5):
            u=min(1,(tt-st)/0.15); rr=r*k*u
            if 5.56<=t<5.9: rr*=1-(t-5.56)/0.34
            stain(d,hx+bx*k,hy+by*k,rr,k,int(bx*7+by))
    # coffee pouring down from the mug on his head
    if 3.25<=t<5.56:
        for j,sx in enumerate((-34,-12,14,36)):
            ph=((t-3.25)*1.4+j*0.27)%1
            y0=hy-48*k; y1=hy+(-20+70*ph)*k
            d.line([((hx+sx*k)*SS,y0*SS),((hx+sx*k*1.05)*SS,y1*SS)],fill=(130,76,36),width=int(6*k*SS))
            d.ellipse([(hx+sx*k*1.05-5*k)*SS,(y1-3*k)*SS,(hx+sx*k*1.05+5*k)*SS,(y1+9*k)*SS],fill=(130,76,36))
    m=mugstate(t,hands[1],hx,hy,k)
    if m:
        X,Y,rot,mode=m
        if mode=="rocket":
            for j in range(3 if Y<hy-260*k else 0):
                u=j/3; rr=(10+14*u)*k
                d.ellipse([(X-rr)*SS,(Y+(40+50*j)*k-rr)*SS,(X+rr)*SS,(Y+(40+50*j)*k+rr)*SS],fill=(255,170-15*j,60))
        if mode=="head":
            steam(d,X,Y+30*k,k,t,n=4,big=1.3,spread=22)
        draw_mug(d,X,Y,k,rot,mode,t)
        if mode=="hand" and abs(rot)<20 and not (1.45<=t<1.75): steam(d,X,Y-26*k,k,t)
        if mode=="fall":
            for j in (-1,1):
                d.line([((X+j*26*k)*SS,(Y-40*k)*SS),((X+j*26*k)*SS,(Y-110*k)*SS)],fill=INK,width=int(3*k*SS))
        if mode=="hand":   # fist over the handle
            x,y=hands[1]; d.ellipse([(x-15*k)*SS,(y-15*k)*SS,(x+15*k)*SS,(y+15*k)*SS],fill=INK)
    # blow lines
    if 1.45<=t<1.75:
        for j in (-1,0,1):
            u=((t-1.45)*4+j*0.3)%1
            x0=hx+(10+50*u)*k; y0=hy+(24+j*8)*k
            d.line([(x0*SS,y0*SS),((x0+18*k)*SS,(y0+4*k*j)*SS)],fill=(120,150,200),width=int(3*k*SS))
    # splash drops
    for st in SPL:
        if st==1.75: drops(d,t,st,hx+40*k,hy+10*k,k,-1,-1,seed=3)
        else: drops(d,t,st,hx+24*k,hy+20*k,k,-1,-1,seed=5)
    # hit texts
    for ht,txt in HITS:
        if ht<=t<ht+0.6:
            u=(t-ht)/0.6; sz=int(150*(1.3-0.3*min(1,u*4)))
            col=(255,214,40) if txt!="TSSS!" else (255,255,255)
            d.text((540*SS,1380*SS),txt,font=font(sz,SS),fill=col,anchor="mm",stroke_width=int(10*SS),stroke_fill=INK)
    subs(d,t)
    topcap(d)
    return im.resize((W,H),Image.LANCZOS)
if __name__=="__main__":
    if sys.argv[1]=="frames":
        ts=[float(x) for x in sys.argv[2:]]
        ims=[render(t).resize((270,480)) for t in ts]
        sh=Image.new("RGB",(270*len(ims),480)); [sh.paste(im,(i*270,0)) for i,im in enumerate(ims)]; sh.save("/tmp/sheet.png")
    elif sys.argv[1]=="one":
        render(float(sys.argv[2])).save("/tmp/one.png")
    else:
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep08_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
