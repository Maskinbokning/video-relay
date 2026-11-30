import sys, json
sys.path.insert(0,'/home/claude/angry')
from perf import *
VJ=json.load(open('voice.json')); ENV=VJ['env']; SEGS=VJ['segs']
SUBS=[(a-0.05,min(b+0.4,(SEGS[i+1][1]-0.06) if i+1<len(SEGS) else b+0.6),txt) for i,(k,a,b,txt) in enumerate(SEGS)]
def speaking(t):
    for k,a,b,txt in SEGS:
        if a-0.04<=t<b+0.04: return k
def envf(t):
    i=int(t*30); return ENV[i] if 0<=i<len(ENV) else 0
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            big='STOP' in txt; sz=92 if big else 66
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1600*SS),txt.replace('DRIPPING ','DRIPPING\n'),font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
F0=STATES
POSES.update({
 "umb":    dict(lean=0, el=[(-58,-335),(95,-420)], ha=[(-70,-255),(78,-515)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "umbcr":  dict(lean=0, el=[(-92,-330),(100,-400)], ha=[(-66,-262),(78,-480)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hips":   dict(lean=0, el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "dodge":  dict(lean=-14,el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-70,0),(48,0)],point=0,cross=0),
 "shrug":  dict(lean=0, el=[(-95,-360),(95,-360)], ha=[(-140,-420),(140,-420)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
X0=60; X1=290; X2=180
BASE=dict(pose=copy.deepcopy(POSES["hips"]),F=fs("calm"),face=face(closed=1,mc=0.8,mw=13),zoom=2.9,cx=X0,cy=-520,sq=1.0,fill=WHITE,x=X0)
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
SNUFF=lambda: fs("exhausted",h=12,w=9,smoke=1,dim=0.6)
# hook: drop already falling, hits flame at 0.30
key(0); key(0.1)
cut(0.12,F=SNUFF(),fc=dict(closed=0,eo=1,scl=0.8,pr=3.5,mc=0,mo=0.3,mw=9,bR=-0.8,bL=-0.8),sq=0.94)
key(0.45,sq=1.0)
key(0.75,fc=dict(scl=0.3,pr=5,ly=-8,lx=0,mo=0,mc=-0.2,bR=-0.2,bL=-0.2))
key(1.05,F=fs("annoyed",h=50),fc=dict(scl=0,pr=6,ly=0,lx=-6,bR=0.7,bL=0.1,mt=0.5,mc=0))
key(1.9)
# sidestep
key(2.0,fc=dict(lx=6,bR=0.4,bL=0.4,mt=0.2))
key(2.5,x=X1,cx=X1,zoom=2.7,pose="hips",fc=dict(closed=1,mc=0.6,mt=0,bR=0,bL=0),F=fs("calm",h=46,flick=0.2))
key(2.62,fc=dict(closed=0,ly=-8,lx=-6,mc=0,scl=0.4,pr=5))   # hears creak, looks up
key(3.0,fc=dict(lx=0,ly=-8,scl=0.6,pr=4,bR=-0.5,bL=-0.5))
key(3.3)
cut(3.33,F=SNUFF(),fc=dict(scl=0.9,pr=3,mo=0.35,mw=9,bR=-1.0,bL=-1.0),sq=0.93)
key(3.5,sq=1.0)
key(3.8,F=fs("angry",h=70),fc=dict(scl=0,pr=6,ly=0,lx=0,mo=0,mw=13,mc=-0.2,mt=0.4,bR=1.0,bL=0.6))
key(4.05,pose="hips")
key(4.2,pose="umb",fc=dict(mc=0.7,mt=0,bR=-0.2,bL=0.5,ly=-4),F=fs("annoyed",h=58))
key(5.05,fc=dict(mc=0.7,closed=1),F=fs("annoyed",h=72,heat=0.5))
key(5.35,fc=dict(closed=0,mc=0,ly=-8,lx=0,scl=0.3,pr=5))     # smells smoke
key(5.7,fc=dict(scl=0.8,pr=3.5,bR=-0.8,bL=-0.8,mo=0.3,mw=9))
key(6.1)
cut(6.13,F=SNUFF(),fc=dict(scl=1.0,pr=3,mo=0,mc=-0.4,mw=10,bR=-1.1,bL=-1.1),sq=0.93,zoom=3.5,cy=-560)
key(6.3,sq=1.0)
key(6.55,fc=dict(scl=0,pr=4.5,ly=0,mc=0,mt=0.6,mw=14,bR=1.3,bL=1.3,bw=11),F=fs("angry",h=45,w=24,heat=1.0),pose="umbcr",zoom=3.7,cy=-565)
key(6.85,pose="umbcr",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),F=fs("angry",h=38,w=22,heat=1.0))
key(7.02,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=1.95,cy=-420)
key(8.55,sq=1.0)
cut(8.6,pose="hips",sq=1.0,face=face(closed=1,mc=0.85,mw=12),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,zoom=2.6,cy=-500,cx=X1)
key(8.85)
key(9.1,pose="pinch")
key(9.35,F=fs("calm",flick=0.05,h=36))
key(9.6,pose="hips")
key(9.75,fc=dict(closed=0,ly=-8,lx=6,mc=0.3))
key(9.95,x=X2,pose="dodge",fc=dict(lx=8,ly=-4,mc=0.5))
key(10.25,fc=dict(lx=8,ly=6,mc=0.9,mw=15,bR=-0.3,bL=0.4))
key(11.05,pose="shrug",fc=dict(closed=1,mc=0.9))
key(11.15)
key(11.35,fc=dict(closed=0,ly=-8,lx=0,mc=0,mo=0,scl=0.5,pr=4.5),zoom=2.35,cy=-580,cx=X2,pose="hips")
key(11.75,fc=dict(scl=1.0,pr=3,mo=0.35,mw=8,bR=-1.1,bL=-1.1),F=fs("shocked",h=60,w=10))
key(12.1)
DUR=13.4
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
WATER=(120,196,250); WDARK=(60,130,200)
CEIL=-800; PIPE_Y=-772
def joint_x(t):
    if t<2.62: return X0
    if t<3.0: return lerp(X0,X1,sm((t-2.62)/0.38))
    return X1
G=3700.0
# drops: (start time, x, end y, kind)
DROPS=[(-0.12,X0,-602,"hit"),(3.06,X1,-602,"hit"),(4.55,X1,-690,"umb"),(4.95,X1,-690,"umb"),(5.4,X1,-690,"umb"),(5.86,X1,-602,"hit"),
       (7.15,X1,-700,"steam"),(7.85,X1,-700,"steam"),(9.98,X1,0,"floor")]
def drop_shape(d,x,y,r,Z):
    d.polygon([(x*SS,(y-r*2.0)*SS),((x-r*0.85)*SS,(y-r*0.2)*SS),((x+r*0.85)*SS,(y-r*0.2)*SS)],fill=WATER)
    d.ellipse([(x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS],fill=WATER,outline=INK,width=int(max(2,r*0.18)*SS))
    d.line([((x-r*0.4))*SS,(y-r*0.3)*SS,((x-r*0.3))*SS,(y+r*0.2)*SS],fill=WHITE,width=int(max(2,r*0.2)*SS))
def steam(d,x,y,u,Z,n=5,sz=1.0):
    for j in range(n):
        a=j*2.1; rr=(8+18*u)*Z*sz; px=x+math.cos(a)*u*40*Z*sz; py=y-u*90*Z*sz-j*6*Z
        g=int(235-40*u)
        d.ellipse([(px-rr)*SS,(py-rr)*SS,(px+rr)*SS,(py+rr)*SS],fill=(g,g,g))
def splash_small(d,x,y,u,Z):
    for j in range(6):
        a=math.pi*(0.15+0.7*j/5); r=(10+40*u)*Z
        px=x+math.cos(a)*r; py=y-math.sin(a)*r*1.1+u*u*30*Z
        rr=(5-3*u)*Z
        d.ellipse([(px-rr)*SS,(py-rr)*SS,(px+rr)*SS,(py+rr)*SS],fill=WATER)
def umbrella(d,cx,top,Z,hand,hole,t,burn):
    # canopy: half ellipse; cx,top in screen px; width 150 world
    w=150*Z; h=70*Z
    col=lc((214,60,70),(90,40,40),burn*0.4)
    bb=[(cx-w)*SS,(top)*SS,(cx+w)*SS,(top+2*h)*SS]
    d.pieslice(bb,180,360,fill=col,outline=INK,width=int(5*Z*SS))
    for j in (-0.5,0,0.5):
        d.line([(cx*SS,top*SS),((cx+j*w*1.2)*SS,(top+h)*SS)],fill=INK,width=int(3*Z*SS))
    # scallop rim
    for j in range(4):
        bx=cx-w+w/4+j*w/2
        d.arc([(bx-w/4)*SS,(top+h-14*Z)*SS,(bx+w/4)*SS,(top+h+14*Z)*SS],0,180,fill=INK,width=int(4*Z*SS))
    d.line([(cx*SS,(top-14*Z)*SS),(cx*SS,top*SS)],fill=INK,width=int(6*Z*SS))
    # pole to hand
    d.line([(cx*SS,(top+h)*SS),(hand[0]*SS,hand[1]*SS),],fill=INK,width=int(6*Z*SS))
    if hole>0.01:
        hx_=cx-4*Z; hy_=top+h-26*Z; r=hole*26*Z
        d.ellipse([(hx_-r-5*Z)*SS,(hy_-r*0.6-5*Z)*SS,(hx_+r+5*Z)*SS,(hy_+r*0.6+5*Z)*SS],fill=(255,150,40))
        d.ellipse([(hx_-r)*SS,(hy_-r*0.6)*SS,(hx_+r)*SS,(hy_+r*0.6)*SS],fill=(244,232,214))
    if burn>0.01 and t<6.4:
        for j in range(3):
            u=((t*1.1+j*0.33)%1); xx=cx+(j-1)*14*Z; yy=top+h-30*Z-u*120*Z
            pts=[(xx+math.sin(u*9+j+q*0.8)*6*Z, yy-q*7*Z) for q in range(6)]
            g=int(120+100*u)
            d.line([(a*SS,b*SS) for a,b in pts],fill=(g,g,g),width=int(5*Z*SS),joint="curve")
def room(d,S2,Z,t,bulge=0):
    d.rectangle([0,0,W*SS,H*SS],fill=(244,232,214))
    wx,wy=S2(-380,-700); ww,wh=200*Z,170*Z
    d.rectangle([wx*SS,wy*SS,(wx+ww)*SS,(wy+wh)*SS],fill=(170,214,248),outline=INK,width=int(5*Z*SS))
    d.line([((wx+ww/2))*SS,wy*SS,((wx+ww/2))*SS,(wy+wh)*SS],fill=INK,width=int(4*Z*SS))
    a=S2(-900,-300); b=S2(900,-290); d.rectangle([0,a[1]*SS,W*SS,b[1]*SS],fill=(214,196,170))
    for (px,py,pw,ph,c) in ((-120,-690,130,100,(120,190,140)),(420,-700,110,140,(240,170,90))):
        a=S2(px,py); b=S2(px+pw,py+ph); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=(250,246,236),outline=INK,width=int(5*Z*SS))
        a=S2(px+15,py+15); b=S2(px+pw-15,py+ph-15); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=c)
    fx,fy=S2(0,0)
    if fy<H: d.rectangle([0,fy*SS,W*SS,H*SS],fill=(196,150,108)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
    def R(x0,y0,x1,y1,c,r=18):
        a=S2(x0,y0); b=S2(x1,y1); d.rounded_rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],radius=int(r*Z*SS),fill=c,outline=INK,width=int(5*Z*SS))
    R(-560,-440,-160,-150,(78,120,190),26); R(-600,-260,-520,-20,(66,104,170)); R(-200,-260,-120,-20,(66,104,170))
    R(-530,-200,-190,-20,(90,136,206))
    # lamp
    R(560,-520,600,0,(120,120,130),6); a=S2(510,-640); b=S2(650,-520)
    d.polygon([(a[0]*SS,b[1]*SS),(b[0]*SS,b[1]*SS),((b[0]-30*Z)*SS,a[1]*SS),((a[0]+30*Z)*SS,a[1]*SS)],fill=(255,220,140),outline=INK,width=int(4*Z*SS))
    # ceiling
    _,cy_=S2(0,CEIL)
    if cy_>0:
        d.rectangle([0,0,W*SS,cy_*SS],fill=(226,214,198)); d.line([(0,cy_*SS),(W*SS,cy_*SS)],fill=INK,width=int(4*Z*SS))
    jx0,jy0=S2(joint_x(t),CEIL)
    d.ellipse([(jx0-70*Z)*SS,(jy0-12*Z)*SS,(jx0+70*Z)*SS,(jy0+16*Z)*SS],fill=(196,190,186))
    # pipe
    pl=S2(-900,PIPE_Y); pr_=S2(900,PIPE_Y)
    d.rectangle([pl[0]*SS,(pl[1]-14*Z)*SS,pr_[0]*SS,(pl[1]+14*Z)*SS],fill=(150,156,168),outline=INK,width=int(4*Z*SS))
    jx,jy=S2(joint_x(t),PIPE_Y)
    d.rounded_rectangle([(jx-22*Z)*SS,(jy-20*Z)*SS,(jx+22*Z)*SS,(jy+20*Z)*SS],radius=int(5*Z*SS),fill=(120,126,140),outline=INK,width=int(4*Z*SS))
    for q in (-1,1): d.ellipse([(jx+q*12*Z-3*Z)*SS,(jy-3*Z)*SS,(jx+q*12*Z+3*Z)*SS,(jy+3*Z)*SS],fill=INK)
    if 2.62<=t<3.0:   # sliding lines
        for q in range(3):
            d.line([((jx-40*Z-q*18*Z))*SS,(jy-10*Z+q*10*Z)*SS,((jx-80*Z-q*18*Z))*SS,(jy-10*Z+q*10*Z)*SS],fill=INK,width=int(3*Z*SS))
    # forming drop under joint
    nxt=[s for s,_,_,_ in DROPS if s>t]
    if nxt and t<11.0:
        u=max(0,1-(nxt[0]-t)/0.6)
        r=4*Z+5*Z*u
        drop_shape(d,jx,jy+20*Z+r,r/Z*Z,Z)
    if bulge>0.01:
        bx,by=S2(X2+10,CEIL); bw=240*Z; bh=bulge*170*Z
        d.pieslice([(bx-bw)*SS,(by-bh)*SS,(bx+bw)*SS,(by+bh)*SS],0,180,fill=(208,196,182),outline=INK,width=int(4*Z*SS))
        d.chord([(bx-bw*0.7)*SS,(by-bh*0.5)*SS,(bx+bw*0.7)*SS,(by+bh*0.8)*SS],0,180,fill=(150,180,200))
        for a0 in (-0.6,0.1,0.7):
            pts=[(bx+a0*bw*0.8+q*12*Z*math.sin(q+a0*5),by+bh*0.3+q*bh*0.14) for q in range(5)]
            d.line([(a*SS,b*SS) for a,b in pts],fill=INK,width=int(3*Z*SS))

def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*3
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    if t<0.3:  # humming bob
        pose["lean"]+=math.sin(t*12)*4
    for bt in (1.5,4.7,9.8,10.9):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=0.1
    if 1.05<=t<1.95: fc["byR"]-=5*abs(math.sin(t*38))*(1 if int(t*6)%3 else 0)
    if 3.8<=t<4.2: fc["byR"]-=7*abs(math.sin(t*42))
    if 6.3<=t<7.02: fc["byR"]-=(6+6*(t-6.3)/0.7)*abs(math.sin(t*55)); fc["byL"]-=4*abs(math.sin(t*47))
    tremble=0
    if 6.3<=t<6.55: tremble=1.0
    if 6.55<=t<7.02: tremble=4
    if 11.75<=t<12.1: tremble=2.5
    if 0.3<=t<1.05 or 3.33<=t<3.8 or 6.13<=t<6.55:   # sizzle shrink flicker
        F["h"]*=1+0.25*math.sin(t*40)
    if 0.95<=t<1.15: F["h"]*=1+0.5*math.sin((t-0.95)/0.2*math.pi)
    if 2.0<=t<2.5:   # walk
        ph=(t-2.0)*14
        for i,sg in ((0,1),(1,-1)):
            k_=pose["kn"][i]; f_=pose["ft"][i]
            pose["kn"][i]=(k_[0]+sg*22*math.sin(ph),k_[1]-max(0,sg*math.sin(ph))*22)
            pose["ft"][i]=(f_[0]+sg*40*math.sin(ph),f_[1]-max(0,sg*math.sin(ph))*30)
        pose["lean"]+=6
    shake=0
    if 7.02<=t<8.55:
        pose=copy.deepcopy(POSES["stompR" if int((t-7.02)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-7.02)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-7.02)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='stop': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        elif sp=='never': fc['mo']=0.12+0.35*e if e>0.05 else 0.05; fc['mw']=10
        else: fc['mo']=0.12+0.55*e if e>0.05 else 0.05; fc['mw']=max(fc['mw'],12)
    ox=540+math.sin(t*71)*shake+math.sin(t*53)*shake*0.6; oy=960+math.cos(t*67)*shake
    def S2(wx,wy): return (ox+(wx-cxw)*Z, oy+(wy-cyw)*Z)
    im=Image.new("RGB",(W*SS,H*SS)); d=ImageDraw.Draw(im)
    if t>=12.35:   # ending: black + steam
        d.rectangle([0,0,W*SS,H*SS],fill=(0,0,0))
        if t<12.55:
            u=(t-12.35)/0.2; d.rectangle([0,0,W*SS,H*SS],fill=lc(WATER,(0,0,0),u))
        u=min(1,(t-12.5)/0.8)
        if t>=12.5:
            for j in range(4):
                xx=540+(j-1.5)*28; yy=1100-u*260-j*30
                pts=[(xx+math.sin(u*7+j+q*0.9)*14,yy-q*22) for q in range(7)]
                g=int(200-60*u)
                d.line([(a*SS,b*SS) for a,b in pts],fill=(g,g,g),width=10*SS,joint="curve")
            if t>=12.7:
                d.text((540*SS,1500*SS),"tsss...",font=font(54,SS),fill=(200,200,200),anchor="mm")
        return im.resize((W,H),Image.LANCZOS)
    if 7.02<=t<8.6:
        d.rectangle([0,0,W*SS,H*SS],fill=(255,214,170))
        cx_,cy_=S2(s["x"],-560)
        for j in range(28):
            a=j*math.tau/28+t*0.6
            pts=[(cx_+math.cos(a)*250,cy_+math.sin(a)*250),(cx_+math.cos(a+0.05)*2400,cy_+math.sin(a+0.05)*2400),(cx_+math.cos(a-0.05)*2400,cy_+math.sin(a-0.05)*2400)]
            d.polygon([(x*SS,y*SS) for x,y in pts],fill=(255,186,120))
        fy=S2(0,0)[1]
        if fy<H: d.rectangle([0,fy*SS,W*SS,H*SS],fill=(196,150,108)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
    else:
        bulge=0 if t<11.1 else min(1,(t-11.1)/0.9)
        room(d,S2,Z,t,bulge)
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,0)
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    # umbrella
    if 4.1<=t<6.75:
        hand=hands[1]
        top=hy-hr-128*Z
        cxu=hx-4*Z
        if t>=6.5:
            u=(t-6.5)/0.25; top+=u*u*500*Z; cxu+=u*120*Z
        pop=min(1,(t-4.1)/0.12)
        hole=0 if t<5.05 else min(1,(t-5.05)/0.7)
        burn=0 if t<4.85 else min(1,(t-4.85)/0.4)
        if pop>0.99: umbrella(d,cxu,top,Z,hand if t<6.5 else (cxu,top+200*Z),hole,t,burn)
        else:
            r=pop*60*Z; d.ellipse([(cxu-r)*SS,(top+40*Z-r)*SS,(cxu+r)*SS,(top+40*Z+r)*SS],fill=(214,60,70))
    # drops
    flame_y=hy-hr-10*Z
    for st,x,ey,kind in DROPS:
        jx,jy=S2(x,PIPE_Y+30)
        if kind=="floor": ey_screen=S2(0,-4)[1]
        else: ey_screen=S2(0,ey)[1] if kind!="hit" else flame_y-30*Z
        tau=t-st
        if tau<0: continue
        y=jy+0.5*G*Z*tau*tau
        if kind=="floor": xd=jx
        else: xd=hx-4*Z if kind=="hit" else jx
        if y<ey_screen:
            if kind=="steam" and y>S2(0,-700)[1]: continue
            drop_shape(d,xd,y,12*Z,Z)
        else:
            th=math.sqrt(max(0,2*(ey_screen-jy)/(G*Z)))+st; u=(t-th)/0.5
            if u<1:
                if kind=="hit": steam(d,xd,ey_screen,u,Z)
                elif kind=="umb": splash_small(d,xd+30*Z,ey_screen-6*Z,u,Z)
                elif kind=="steam": steam(d,xd,S2(0,-700)[1],u,Z,6,1.3)
                elif kind=="floor":
                    splash_small(d,xd,ey_screen,u,Z)
    # floor puddle after miss
    if t>=10.15:
        x,y=S2(X1,-2); rr=26*Z*min(1,(t-10.15)/0.3)
        d.ellipse([(x-rr*1.5)*SS,(y-rr*0.3)*SS,(x+rr*1.5)*SS,(y+rr*0.3)*SS],fill=WATER,outline=INK,width=int(2*Z*SS))
    if 9.0<=t<9.6:   # hand over flame for pinch
        x,y=hands[0]; d.ellipse([(x-15*Z)*SS,(y-15*Z)*SS,(x+15*Z)*SS,(y+15*Z)*SS],fill=INK)
    # big water dump
    if t>=12.1:
        u=(t-12.1)/0.25; bx,by=S2(X2+10,CEIL)
        yb=by+u*u*1800
        d.rectangle([(bx-260*Z)*SS,0,(bx+260*Z)*SS,yb*SS],fill=WATER)
        for j in range(9):
            xx=bx-240*Z+j*60*Z
            d.ellipse([(xx-34*Z)*SS,(yb-30*Z)*SS,(xx+34*Z)*SS,(yb+30*Z)*SS],fill=WATER)
            d.line([((xx-10*Z))*SS,(yb-200*Z)*SS,((xx-10*Z))*SS,(yb-90*Z)*SS],fill=WHITE,width=int(4*Z*SS))
    subs(d,t)
    return im.resize((W,H),Image.LANCZOS)
if __name__=="__main__":
    if sys.argv[1]=="frames":
        ts=[float(x) for x in sys.argv[2:]]
        ims=[render(t).resize((270,480)) for t in ts]
        sh=Image.new("RGB",(270*len(ims),480)); [sh.paste(im,(i*270,0)) for i,im in enumerate(ims)]; sh.save("/tmp/sheet.png")
    else:
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep03_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
