import sys, json, random
sys.path.insert(0,'/home/claude/angry')
from perf import *
# Episode 07 - When A Mosquito Won't Leave You Alone... (template: ep06/ep02, the short winners)
# Hook: frame 0 = he SLAPS his own face, mosquito zips away unharmed.
# Twist: mosquito flies into his calm flame (zzt), he smiles... a NEW mosquito lands -> SLAP = frame 0 (loop).
VJ=json.load(open('voice.json')); ENV=VJ['env']; SEGS=VJ['segs']
SUBS=[(a-0.05,min(b+0.45,(SEGS[i+1][1]-0.06) if i+1<len(SEGS) else b+0.6),txt) for i,(k,a,b,txt) in enumerate(SEGS)]
def speaking(t):
    for k,a,b,txt in SEGS:
        if a-0.04<=t<b+0.04: return k
def envf(t):
    i=int(t*30); return ENV[i] if 0<=i<len(ENV) else 0
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            big='BUG' in txt; sz=104 if big else 70
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1600*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
F0=STATES
POSES.update({
 "slapR":  dict(lean=-6, el=[(-74,-352),(112,-430)], ha=[(-62,-278),(50,-492)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "slapL":  dict(lean=6,  el=[(-112,-430),(74,-352)], ha=[(-50,-492),(62,-278)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "slapTop":dict(lean=0,  el=[(-100,-480),(100,-480)], ha=[(-22,-548),(22,-548)], kn=[(-46,-125),(46,-125)], ft=[(-62,0),(62,0)],point=0,cross=0),
 "ready":  dict(lean=0,  el=[(-100,-395),(100,-395)], ha=[(-92,-478),(92,-478)], kn=[(-44,-125),(44,-130)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "wind":   dict(lean=-4, el=[(-74,-352),(150,-470)], ha=[(-62,-278),(170,-560)], kn=[(-40,-125),(40,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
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
SIDE=dict(closed=0,eo=0.42,scl=0,pr=6,mo=0,mw=10,mc=0.3,bR=0.9,bL=-0.2,lx=6,ly=0)
BASE=dict(pose=copy.deepcopy(POSES["slapR"]),F=fs("shocked",h=110),face=face(**PAIN),sq=0.94,fill=WHITE,x=0,y=0,**CAM0)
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
# slap 1 (frame 0)
key(0); key(0.4)
key(0.7,pose="ready",sq=1.0,face=face(**SHOCK),F=fs("annoyed",h=70))
key(1.5,face=face(**ANNOY))
key(1.62,pose="ready")
# slap 2
key(1.75,pose="slapL",sq=0.94,face=face(**PAIN),F=fs("shocked",h=135))
key(2.15)
key(2.4,pose="ready",sq=1.0,face=face(**dict(SHOCK,scl=1.15,mo=0.85)),F=fs("angry",h=85))
key(2.82,face=face(**dict(ANNOY,bR=1.1,bL=0.7)))
# slap 3, both hands on the forehead
key(2.95,pose="slapTop",sq=0.9,face=face(**PAIN),F=fs("shocked",h=160))
key(3.35)
key(3.6,pose="ready",sq=1.0,face=face(**dict(ANNOY,eo=0.7,bR=1.2,bL=1.0)),F=fs("angry",h=80),zoom=3.1,cy=-490)
key(4.6,fc=dict(eo=1,mc=-0.3,mt=0.6,bR=1.3,bL=1.1),F=fs("angry",h=98),zoom=3.5,cy=-500)
key(5.0,zoom=3.7,cy=-505)
key(5.2,pose="crouchc",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),F=fs("angry",h=42,w=24,heat=1.0),zoom=3.8,cy=-515)
key(5.52)
key(5.56,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0,ly=0,lx=0),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=2.1,cx=0,cy=-420)
key(7.05,sq=1.0)
cut(7.1,pose="hips",sq=1.0,face=face(**SMILE),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,**CAM0)
key(7.28)
key(7.42,pose="pinch")
key(7.6,F=fs("calm",flick=0.05,h=36))
key(7.85,pose="hips")
key(9.3)
key(9.5,face=face(**dict(SHOCK,scl=0.4,mo=0.3,ly=-6)))     # eyes up: something near the flame
key(9.75)
key(10.3,face=face(**dict(SHOCK,scl=0.2,mo=0.2,ly=7)))     # watches it fall
key(10.6,face=face(**SMILE))                               # proud grin
key(11.2)
key(11.45,face=face(**SIDE))                               # new buzz... side-eye
key(11.95,pose="hips")
key(12.2,pose="wind",face=face(**dict(SIDE,bR=1.3,bL=1.0,mc=-0.3)),F=fs("angry",h=70))
DUR=12.4
key(DUR,pose="slapR",sq=0.94,face=face(**PAIN),F=fs("shocked",h=110))  # SLAP -> frame 0
key(DUR+0.1)
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
HITS=[(0.0,"SLAP!"),(1.75,"SLAP!"),(2.95,"SLAP!!")]
HITPOS={0.0:(52,12),1.75:(-52,12),2.95:(0,-42)}
BUMPS=[(0.2,30,24),(1.95,-30,24),(3.15,0,-38)]
# mosquito path, head-relative pose units (head r=55)
MP=[(0.0,92,-12),(0.35,170,-120),(0.7,-130,-70),(1.0,110,40),(1.3,-150,10),(1.6,-58,14),(1.75,-58,14),
    (2.0,-160,-110),(2.3,130,-130),(2.6,-70,-160),(2.85,0,-40),(2.95,0,-40),
    (3.2,120,-170),(3.6,-120,-50),(4.05,95,-20),(4.5,6,-50),(5.25,6,-50),(5.5,170,-210),
    (6.2,230,-170),(7.0,-230,-150),(7.6,-260,-240),(8.6,-230,-200),(9.2,-80,-190),(9.65,-3,-105)]
MP2=[(11.0,420,-160),(11.4,180,-80),(11.7,110,30),(12.0,80,-6),(12.4,80,-6)]
def path(P,t):
    for i in range(len(P)-1):
        t0,x0,y0=P[i]; t1,x1,y1=P[i+1]
        if t0<=t<t1: u=sm((t-t0)/(t1-t0)); return x0+(x1-x0)*u,y0+(y1-y0)*u,(x0==x1 and y0==y1)
    return None
def mosq(t):
    """returns (dx,dy,landed,dead,rot) or None"""
    if t<9.65:
        p=path(MP,t)
        if p is None: return None
        x,y,landed=p
        if not landed: x+=math.sin(t*23)*9; y+=math.cos(t*17)*7
        return x,y,landed,False,0
    if t<11.0:
        u=(t-9.65); return -3+u*30, -105+u*u*520, False, True, u*9
    p=path(MP2,min(t,12.39))
    if p is None: return None
    x,y,landed=p
    if not landed: x+=math.sin(t*23)*9; y+=math.cos(t*17)*7
    return x,y,landed,False,0
def mosquito(d,X,Y,k,t,landed,dead,rot):
    s=k*1.6
    def R(px,py):
        c,sn=math.cos(rot),math.sin(rot); return ((X+(px*c-py*sn)*s)*SS,(Y+(px*sn+py*c)*s)*SS)
    flap=0 if (landed or dead) else math.sin(t*140)
    # wings
    for side in (-1,1):
        a=-0.9+0.5*flap if side<0 else 0.9-0.5*flap
        if landed or dead: a=-0.35*side if False else (side*0.25)
        cx,cy=side*10-2,-10
        poly=[]
        for j in range(16):
            b=j/16*math.tau; ex,ey=22*math.cos(b),9*math.sin(b)
            ang=(-1.2 if side<0 else -1.94)+(0.45*flap*side if not(landed or dead) else 0)
            wx=ex*math.cos(ang)-ey*math.sin(ang); wy=ex*math.sin(ang)+ey*math.cos(ang)
            poly.append(R(side*3+wx*1.0+side*14*0,-6+wy-12))
        d.polygon(poly,fill=(205,228,245) if not dead else (150,150,150),outline=INK,width=max(1,int(2*s*SS)))
    # legs
    for side in (-1,1):
        for j,(ly0) in enumerate((-2,4,10)):
            d.line([R(side*3,ly0),R(side*16,ly0+8),R(side*20,ly0+20)],fill=INK,width=max(1,int(1.6*s*SS)))
    # abdomen + thorax + head
    for (x0,y0,x1,y1,col) in ((-6,0,6,30,(70,62,60)),(-7,-10,7,4,(50,46,46)),(-5,-18,5,-9,(40,38,38))):
        p0=R(x0,y0); p1=R(x1,y1); c=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2); rx=abs(x1-x0)/2*s*SS; ry=abs(y1-y0)/2*s*SS
        d.ellipse([c[0]-rx,c[1]-ry,c[0]+rx,c[1]+ry],fill=col,outline=INK,width=max(1,int(1.5*s*SS)))
    # stripes
    for yy in (8,15,22):
        d.line([R(-5,yy),R(5,yy)],fill=(200,190,180),width=max(1,int(1.3*s*SS)))
    # proboscis (needle)
    d.line([R(0,-17),R(0,-34)],fill=INK,width=max(1,int(1.8*s*SS)))
    # eyes
    if dead:
        for sx in (-2.5,2.5):
            d.line([R(sx-1.5,-15),R(sx+1.5,-12)],fill=WHITE,width=max(1,int(1*s*SS))); d.line([R(sx+1.5,-15),R(sx-1.5,-12)],fill=WHITE,width=max(1,int(1*s*SS)))
    else:
        for sx in (-2.5,2.5):
            p=R(sx,-14); r=1.6*s*SS; d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=(200,40,40))
def room(d,S2,Z):
    d.rectangle([0,0,W*SS,H*SS],fill=(244,232,214))
    # window with blue sky
    d.rectangle([*P2(S2,-300,-780),*P2(S2,-120,-590)],fill=(120,196,250),outline=INK,width=int(6*Z*SS))
    d.ellipse([*P2(S2,-190,-760),*P2(S2,-150,-720)],fill=(255,226,90))
    d.line([P2(S2,-210,-780),P2(S2,-210,-590)],fill=INK,width=int(5*Z*SS)); d.line([P2(S2,-300,-685),P2(S2,-120,-685)],fill=INK,width=int(5*Z*SS))
    # picture frame
    d.rectangle([*P2(S2,120,-760),*P2(S2,260,-650)],fill=(255,210,120),outline=INK,width=int(6*Z*SS))
    d.polygon([P2(S2,132,-662),P2(S2,175,-725),P2(S2,210,-680),P2(S2,228,-700),P2(S2,250,-662)],fill=(120,170,90))
    # skirting board
    d.rectangle([*P2(S2,-900,-30),*P2(S2,900,0)],fill=(230,214,190))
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
    m=mosq(t)
    # eyes track the mosquito while awake and not in pain/explosion
    if m and fc["closed"]<0.5 and fc["eo"]>0.5 and not (5.56<=t<7.1) and not m[3]:
        fc["lx"]=max(-7,min(7,m[0]/14)); fc["ly"]=max(-6,min(7,(m[1]-3)/10))
    for bt in (1.35,4.3,8.6):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=min(fc["eo"],0.1)
    if 3.6<=t<4.6: fc["byR"]-=6*abs(math.sin(t*40))*(1 if int(t*6)%3 else 0)
    if 4.6<=t<5.2: fc["byR"]-=(4+6*(t-4.6)/0.6)*abs(math.sin(t*45)); fc["byL"]-=3*abs(math.sin(t*39))
    if 5.2<=t<5.56: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    tremble=0
    if 4.5<=t<5.2: tremble=1.4
    if 5.2<=t<5.56: tremble=4.5
    shake=0
    for ht,_ in HITS:
        if ht<=t<ht+0.25: shake=max(shake,13*(1-(t-ht)/0.25))
    if t>=DUR-0.08: shake=0
    if 5.56<=t<7.1:
        pose=copy.deepcopy(POSES["stompR" if int((t-5.56)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-5.56)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-5.56)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='bug': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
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
    # bite bumps
    for bt,bx,by in BUMPS:
        if t>=bt:
            u=min(1,(t-bt)/0.25); r=(5+5*u)*k*(1+0.08*math.sin(t*9+bx))
            X=hx+bx*k; Y=hy+by*k
            d.ellipse([(X-r)*SS,(Y-r)*SS,(X+r)*SS,(Y+r)*SS],fill=(255,120,120),outline=(200,60,60),width=int(2*k*SS))
    # fists that are in front of the head (slaps)
    for x,y in hands:
        if (x-hx)**2+(y-hy)**2<(hr+18*k)**2 and not (7.28<=t<7.85):
            d.ellipse([(x-16*k)*SS,(y-16*k)*SS,(x+16*k)*SS,(y+16*k)*SS],fill=INK)
    if 7.28<=t<7.85:
        x,y=hands[0]; d.ellipse([(x-15*k)*SS,(y-15*k)*SS,(x+15*k)*SS,(y+15*k)*SS],fill=INK)
    # slap fx
    for ht,txt in HITS:
        if ht<=t<ht+0.3:
            bx,by=HITPOS[ht]; burst(d,hx+bx*k*1.5,hy+by*k*1.2,Z*0.32,(t-ht)/0.3)
    if t>=DUR-0.1:
        burst(d,hx+52*k*1.5,hy+12*k*1.2,Z*0.32,0.0,(255,250,200))
    # mosquito
    if m:
        x,y,landed,dead,rot=m
        MX=hx+x*k; MY=hy+y*k
        if dead:
            for j in range(5):   # smoke trail
                u=j/5; rr=(6+8*u)*k
                sx=MX-30*k*u*0.3; sy=MY-60*k*u
                d.ellipse([(sx-rr)*SS,(sy-rr)*SS,(sx+rr)*SS,(sy+rr)*SS],fill=(150,150,150))
        mosquito(d,MX,MY,k,t,landed,dead,rot)
        if not landed and not dead and not expl and int(t*8)%2==0:   # buzz lines
            for j in (-1,1):
                d.arc([(MX+j*34*k-10*k)*SS,(MY-10*k)*SS,(MX+j*34*k+10*k)*SS,(MY+10*k)*SS],-60 if j>0 else 120,60 if j>0 else 240,fill=INK,width=int(2*k*SS))
    # zzt flash when it hits the flame
    if 9.62<=t<9.95:
        u=(t-9.62)/0.33; burst(d,hx-3*k,hy-105*k,Z*0.28*(1+u),u,(255,250,180))
        d.text(((hx+80*k)*SS,(hy-150*k)*SS),"ZZT!",font=font(int(46*k),SS),fill=(255,214,40),anchor="mm",stroke_width=int(4*k*SS),stroke_fill=INK)
    for ht,txt in HITS:
        if ht<=t<ht+0.6:
            u=(t-ht)/0.6; sz=int(150*(1.3-0.3*min(1,u*4)))
            d.text((540*SS,1380*SS),txt,font=font(sz,SS),fill=(255,214,40),anchor="mm",stroke_width=int(10*SS),stroke_fill=INK)
    subs(d,t)
    return im.resize((W,H),Image.LANCZOS)
if __name__=="__main__":
    if sys.argv[1]=="frames":
        ts=[float(x) for x in sys.argv[2:]]
        ims=[render(t).resize((270,480)) for t in ts]
        sh=Image.new("RGB",(270*len(ims),480)); [sh.paste(im,(i*270,0)) for i,im in enumerate(ims)]; sh.save("/tmp/sheet.png")
    elif sys.argv[1]=="one":
        render(float(sys.argv[2])).save("/tmp/one.png")
    else:
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep07_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
