import sys, json, random
sys.path.insert(0,'/home/claude/angry')
from perf import *
# Episode 05 - When You Step On A Toy Brick... (template: ep04/ep02, the 14 s winner)
# Loop: ends falling foot-first onto the same red brick -> frame 0 is the impact.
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
            big='BRICKS' in txt; sz=104 if big else 70
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1560*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
F0=STATES
POSES.update({
 "stepR":  dict(lean=0, el=[(-100,-450),(100,-450)], ha=[(-140,-545),(140,-545)], kn=[(-52,-125),(52,-140)], ft=[(-70,0),(70,0)],point=0,cross=0),
 "stepL":  dict(lean=0, el=[(-100,-450),(100,-450)], ha=[(-140,-545),(140,-545)], kn=[(-52,-140),(52,-125)], ft=[(-58,0),(70,0)],point=0,cross=0),
 "hopL":   dict(lean=8, el=[(-20,-300),(92,-300)], ha=[(22,-212),(62,-200)], kn=[(-40,-125),(72,-222)], ft=[(-58,0),(42,-192)],point=0,cross=0),
 "hopR":   dict(lean=-8,el=[(-92,-300),(20,-300)], ha=[(-62,-200),(-22,-212)], kn=[(-72,-222),(48,-125)], ft=[(-42,-192),(70,0)],point=0,cross=0),
 "tense":  dict(lean=0, el=[(-74,-352),(74,-352)], ha=[(-62,-278),(62,-278)], kn=[(-44,-125),(44,-135)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hips":   dict(lean=0, el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "crouchc":dict(lean=0, el=[(-92,-330),(92,-330)], ha=[(-66,-262),(66,-262)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
 "sit":    dict(lean=0, el=[(-96,-330),(96,-330)], ha=[(-120,-250),(120,-250)], kn=[(-112,-212),(112,-212)], ft=[(-156,-150),(156,-150)],point=0,cross=0),
 "launch": dict(lean=0, el=[(-90,-480),(90,-480)], ha=[(-112,-585),(112,-585)], kn=[(-40,-120),(40,-120)], ft=[(-50,0),(50,0)],point=0,cross=0),
 "fallR":  dict(lean=0, el=[(-100,-470),(100,-470)], ha=[(-132,-565),(132,-565)], kn=[(-62,-150),(60,-120)], ft=[(-92,-80),(70,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
CAM0=dict(zoom=2.45,cx=0,cy=-300)
SHOCK=dict(closed=0,eo=1,scl=1.0,pr=3,mo=0.7,mw=16,mc=0,mt=0,teeth=0,bR=-1.0,bL=-1.0,lx=0,ly=4)
PAIN=dict(closed=0,eo=0.08,scl=0,pr=6,mo=0,mw=22,mc=-0.7,teeth=1,mt=0,bR=-1.3,bL=-1.3,lx=0,ly=0)
ANNOY=dict(closed=0,eo=1,scl=0,pr=6,mo=0,mw=13,teeth=0,bR=0.8,bL=0.3,mt=0.5,mc=-0.2,lx=0,ly=0)
BASE=dict(pose=copy.deepcopy(POSES["stepR"]),F=fs("shocked",h=115),face=face(**SHOCK),sq=0.9,fill=WHITE,x=0,y=0,**CAM0)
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
B1,B2,B3=70,-178,-70       # red (start + loop), blue (2nd), yellow (sit)
key(0); key(0.28,sq=1.0)
cut(0.36,pose="hopL",face=face(**PAIN),F=fs("angry",h=78))
key(1.88,x=-120)
cut(1.9,pose="stepL",face=face(**SHOCK),F=fs("shocked",h=125),sq=0.88)
key(2.08,sq=1.0)
cut(2.12,pose="hopR",face=face(**PAIN),F=fs("angry",h=88))
key(2.88,x=0)
cut(2.9,pose="stepR",face=face(**dict(SHOCK,scl=1.15,mo=0.85)),F=fs("shocked",h=140),sq=0.85)
key(3.1,sq=1.0)
key(3.35,pose="tense",face=face(**dict(ANNOY,eo=0.7)),F=fs("angry",h=70),zoom=2.7,cy=-400)
key(4.35)
key(4.5,fc=dict(eo=1,mc=-0.3,mt=0.6,bR=1.1,bL=0.6),F=fs("angry",h=92),zoom=3.1,cy=-480)
key(5.55,zoom=3.45,cy=-505)
key(5.75,pose="crouchc",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),F=fs("angry",h=42,w=24,heat=1.0),zoom=3.6,cy=-520)
key(6.38)
key(6.42,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=1.95,cx=0,cy=-420)
key(7.9,sq=1.0)
cut(7.95,pose="hips",sq=1.0,face=face(closed=1,mc=0.85,mw=12),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,**CAM0)
key(8.15)
key(8.35,pose="pinch")
key(8.55,F=fs("calm",flick=0.05,h=36))
key(8.8,pose="hips")
key(9.55)
key(9.75,pose="crouchc",y=40,x=-70)
key(10.15,pose="sit",y=150,sq=0.96)
cut(10.22,face=face(**dict(SHOCK,scl=1.2,mo=0.95,mw=20)),F=fs("shocked",h=190),sq=0.8)
key(10.32,sq=1.0)
key(10.6,pose="launch",y=-1500,sq=1.18,x=0)
key(11.1,pose="fallR",face=face(**dict(SHOCK,mo=0.3,ly=7,lx=4)),F=fs("shocked",h=95),sq=1.0)
DUR=12.3
key(DUR,y=0,sq=0.95)
key(DUR+0.1)
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
BR=[(B1,(226,52,44)),(B2,(52,110,226)),(B3,(250,196,30)),(240,(60,178,90)),(-340,(250,140,40)),(385,(52,110,226)),(-490,(226,52,44)),(530,(250,196,30))]
def brick(d,S2,Z,x,col,y=0,ang=0):
    w,h=46,28
    c,s_=math.cos(ang),math.sin(ang)
    def P(a,b): return S2(x+a*c-b*s_, y+a*s_+b*c)
    body=[P(-w,0),P(w,0),P(w,-h*2),P(-w,-h*2)]
    d.polygon([(a*SS,b*SS) for a,b in body],fill=col)
    d.line([(a*SS,b*SS) for a,b in body+[body[0]]],fill=INK,width=int(4*Z*SS),joint="curve")
    for sx in (-22,22):
        cx_,cy_=P(sx,-h*2-5); r=11*Z
        d.ellipse([(cx_-r)*SS,(cy_-r*0.8)*SS,(cx_+r)*SS,(cy_+r*0.8)*SS],fill=col,outline=INK,width=int(3*Z*SS))
    hx,hy=P(-w+8,-h*2+10); d.line([(hx*SS,hy*SS),((hx+14*Z)*SS,hy*SS)],fill=(255,255,255),width=int(4*Z*SS))
def room(d,S2,Z,t):
    d.rectangle([0,0,W*SS,H*SS],fill=(214,236,250))
    wx,wy=S2(-360,-900); ww,wh=230*Z,200*Z
    d.rectangle([wx*SS,wy*SS,(wx+ww)*SS,(wy+wh)*SS],fill=(255,236,170),outline=INK,width=int(5*Z*SS))
    d.line([((wx+ww/2))*SS,wy*SS,((wx+ww/2))*SS,(wy+wh)*SS],fill=INK,width=int(4*Z*SS))
    d.line([wx*SS,(wy+wh/2)*SS,(wx+ww)*SS,(wy+wh/2)*SS],fill=INK,width=int(4*Z*SS))
    a=S2(330,-880); b=S2(460,-720); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=(250,246,236),outline=INK,width=int(5*Z*SS))
    fx,fy=S2(0,0)
    if fy<H:
        d.rectangle([0,fy*SS,W*SS,H*SS],fill=(196,150,104)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
        for j in range(-6,7):
            a=S2(j*120,0); b=S2(j*170,400); d.line([(a[0]*SS,a[1]*SS),(b[0]*SS,b[1]*SS)],fill=(170,124,84),width=int(3*Z*SS))
def burst(d,X,Y,Z,u,col=(255,236,90)):
    n=12; pts=[]
    for j in range(n*2):
        a=j*math.pi/n; r=(118 if j%2==0 else 58)*Z*(0.8+0.4*u)
        pts.append((X+math.cos(a)*r,Y+math.sin(a)*r*0.8))
    d.polygon([(a*SS,b*SS) for a,b in pts],fill=col,outline=INK,width=int(4*Z*SS))
HITS=[(0.0,B1,"CRUNCH!"),(1.9,B2,"CRUNCH!"),(2.9,B1,"CRUNCH!!"),(10.22,B3,"CRUNCH!")]
def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*3
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    yoff=s["y"]
    hop=None
    if 0.4<=t<1.86: hop=t-0.4
    if 2.16<=t<2.86: hop=t-2.16
    if hop is not None: yoff-=abs(math.sin(math.pi*hop/0.36))*55
    if 11.1<=t<DUR:   # gravity fall
        u=(t-11.1)/(DUR-11.1); yoff=-1500*(1-u*u)
    for bt in (3.9,5.0,9.3):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=min(fc["eo"],0.1)
    if 3.35<=t<4.5: fc["byR"]-=6*abs(math.sin(t*40))*(1 if int(t*6)%3 else 0)
    if 4.5<=t<5.75: fc["byR"]-=(4+6*(t-4.5)/1.25)*abs(math.sin(t*45)); fc["byL"]-=3*abs(math.sin(t*39))
    if 5.75<=t<6.42: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    if hop is not None: fc["byR"]-=4*abs(math.sin(t*30)); fc["byL"]-=4*abs(math.sin(t*33))
    tremble=0
    if 3.1<=t<3.4: tremble=2.5
    if 4.9<=t<5.75: tremble=1.2
    if 5.75<=t<6.42: tremble=4.5
    shake=0
    for ht,bx,_ in HITS:
        if ht<=t<ht+0.25: shake=max(shake,10*(1-(t-ht)/0.25))
    if 10.75<=t<11.05: shake=max(shake,14*(1-(t-10.75)/0.3))
    if t>=DUR-0.08: shake=0
    if 6.42<=t<7.95:
        pose=copy.deepcopy(POSES["stompR" if int((t-6.42)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-6.42)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-6.42)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='bricks': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        elif sp=='never': fc['mo']=0.12+0.35*e if e>0.05 else 0.05; fc['mw']=10
        elif sp=='ow': fc['mo']=0.2+0.6*e if e>0.05 else 0.08; fc['mw']=18; fc['teeth']=1
        else: fc['mo']=0.12+0.55*e if e>0.05 else 0.05; fc['mw']=max(fc['mw'],12)
    ox=540+math.sin(t*71)*shake+math.sin(t*53)*shake*0.6; oy=960+math.cos(t*67)*shake
    def S2(wx,wy): return (ox+(wx-cxw)*Z, oy+(wy-cyw)*Z)
    im=Image.new("RGB",(W*SS,H*SS)); d=ImageDraw.Draw(im)
    expl = 6.42<=t<7.95
    if expl:
        d.rectangle([0,0,W*SS,H*SS],fill=(255,214,170))
        cx_,cy_=S2(s["x"],-560)
        for j in range(28):
            a=j*math.tau/28+t*0.6
            pts=[(cx_+math.cos(a)*250,cy_+math.sin(a)*250),(cx_+math.cos(a+0.05)*2400,cy_+math.sin(a+0.05)*2400),(cx_+math.cos(a-0.05)*2400,cy_+math.sin(a-0.05)*2400)]
            d.polygon([(x*SS,y*SS) for x,y in pts],fill=(255,186,120))
    else:
        room(d,S2,Z,t)
        for ht,bx,_ in HITS:
            if ht<=t<ht+0.32:
                X,Y=S2(bx,-20); burst(d,X,Y,Z,(t-ht)/0.32)
        if t>=DUR-0.12:   # pre-impact flash so the loop cut lands on the crunch
            X,Y=S2(B1,-20); burst(d,X,Y,Z,0.0,(255,250,200))
        for bx,col in BR:
            jig=0
            for ht,hb,_ in HITS:
                if hb==bx and ht<=t<ht+0.2: jig=math.sin((t-ht)*60)*0.12
            brick(d,S2,Z,bx,col,0,jig)
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,yoff)
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    if not expl:
        # launch: smoke puff + speed lines
        if 10.3<=t<11.0:
            u=(t-10.3)/0.7
            for j in range(6):
                X,Y=S2(B3+(j-2.5)*40,-30-u*60); r=(26+40*u)*Z
                d.ellipse([(X-r)*SS,(Y-r)*SS,(X+r)*SS,(Y+r)*SS],fill=lc((255,255,255),(214,236,250),u))
        if 10.4<=t<10.75 or 11.5<=t<DUR-0.05:
            for j in range(5):
                X=gx+(j-2)*55*Z; Y0=gy-(560 if t<11 else 760)*Z
                dy=-(80+40*(j%2))*Z
                d.line([(X*SS,(Y0)*SS),(X*SS,(Y0+dy)*SS)],fill=INK,width=int(5*Z*SS))
        for ht,bx,txt in HITS:
            if ht<=t<ht+0.55:
                u=(t-ht)/0.55; X,Y=S2(bx,-250); X=max(300,min(780,X+(-230 if bx>0 else 230)))
                sz=int(46*Z*(1.25-0.25*min(1,u*3)))
                d.text((X*SS,Y*SS),txt,font=font(sz,SS),fill=(255,214,40),anchor="mm",stroke_width=int(5*Z*SS),stroke_fill=INK)
        if 10.75<=t<11.5:   # hits the ceiling off-screen
            u=(t-10.75)/0.75; sz=int(150*(1.3-0.3*min(1,u*4)))
            d.text((540*SS,200*SS),"BONK!",font=font(sz,SS),fill=(255,214,40),anchor="mm",stroke_width=int(10*SS),stroke_fill=INK)
            rr=random.Random(5)
            for j in range(14):
                X=rr.uniform(150,930); Y=-20+u*rr.uniform(600,1100); r=rr.uniform(6,14)
                d.ellipse([(X-r)*SS,(Y-r)*SS,(X+r)*SS,(Y+r)*SS],fill=(250,246,236),outline=INK,width=int(2*SS))
        if hop is not None:   # comic tears squirting sideways
            for side in (-1,1):
                for j in range(4):
                    ph=((t*3+j*0.25)%1.0)
                    X=hx+side*(22*Z+ph*90*Z); Y=hy+2*Z-math.sin(ph*math.pi)*40*Z+ph*ph*60*Z
                    r=(9-4*ph)*Z
                    d.ellipse([(X-r)*SS,(Y-r)*SS,(X+r)*SS,(Y+r)*SS],fill=(90,170,250),outline=INK,width=int(2*Z*SS))
        if hop is not None:   # throbbing red foot
            fx,fy=hands[0] if t<1.9 else hands[1]
            fx,fy=(hands[0][0]+hands[1][0])/2,(hands[0][1]+hands[1][1])/2+12*Z
            pul=0.5+0.5*math.sin(t*25)
            for j in range(5):
                a=-math.pi*(0.15+0.7*j/4); r0=(40+6*pul)*Z; r1=(70+14*pul)*Z
                d.line([((fx+math.cos(a)*r0))*SS,((fy+math.sin(a)*r0))*SS,((fx+math.cos(a)*r1))*SS,((fy+math.sin(a)*r1))*SS],fill=(226,40,40),width=int(6*Z*SS))
    if 8.15<=t<8.8:
        x,y=hands[0]; d.ellipse([(x-15*Z)*SS,(y-15*Z)*SS,(x+15*Z)*SS,(y+15*Z)*SS],fill=INK)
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
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep05_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
