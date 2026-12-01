import sys, json, random
sys.path.insert(0,'/home/claude/angry')
from perf import *
# Episode 04 - When The Printer Jams... (template: ep02, the 14 s winner)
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
            big='PRINT' in txt; sz=104 if big else 66
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1600*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
F0=STATES
POSES.update({
 "tug":    dict(lean=-10,el=[(40,-372),(62,-392)], ha=[(92,-402),(104,-392)], kn=[(-52,-122),(30,-125)], ft=[(-90,0),(40,0)],point=0,cross=0),
 "tugb":   dict(lean=-18,el=[(30,-368),(50,-388)], ha=[(78,-398),(90,-388)], kn=[(-60,-120),(26,-125)], ft=[(-96,0),(36,0)],point=0,cross=0),
 "scrap":  dict(lean=-8, el=[(-58,-335),(70,-350)], ha=[(-70,-255),(60,-430)], kn=[(-44,-125),(36,-125)], ft=[(-70,0),(50,0)],point=0,cross=0),
 "toss":   dict(lean=6, el=[(-58,-335),(40,-505)], ha=[(-70,-255),(-40,-575)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "press":  dict(lean=6, el=[(-58,-335),(70,-440)], ha=[(-70,-255),(122,-468)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "smackup":dict(lean=-4,el=[(-58,-335),(60,-540)], ha=[(-70,-255),(90,-650)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "smack":  dict(lean=10,el=[(-58,-335),(90,-500)], ha=[(-70,-255),(170,-545)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hips":   dict(lean=0, el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "crouchc":dict(lean=0, el=[(-92,-330),(92,-330)], ha=[(-66,-262),(66,-262)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
 "guard":  dict(lean=-10,el=[(-60,-390),(60,-390)], ha=[(-30,-470),(40,-470)], kn=[(-44,-125),(40,-125)], ft=[(-72,0),(52,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
CAM0=dict(zoom=2.85,cx=108,cy=-470)
ANNOY=dict(bR=0.7,bL=0.2,mt=0.5,mc=-0.1,lx=6,ly=1,scl=0,pr=6)
BASE=dict(pose=copy.deepcopy(POSES["tug"]),F=fs("annoyed"),face=face(**ANNOY),sq=1.0,fill=WHITE,x=0,**CAM0)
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
RIP=0.68
key(0); key(RIP-0.02)
cut(RIP,pose="scrap",x=-22,sq=0.94,fc=dict(bR=-0.6,bL=-0.6,scl=0.7,pr=4,mo=0.3,mw=9,lx=4,ly=-4,mt=0),F=fs("annoyed",h=55))
key(0.9,sq=1.0,fc=dict(scl=0,pr=6,lx=6,ly=-6,mo=0,mc=-0.2,bR=0.9,bL=0.3,mt=0.4))
key(1.55,F=fs("annoyed",h=68))
key(1.72,pose="toss",fc=dict(lx=-6,ly=-4))
key(1.9,pose="hips",x=0,fc=dict(lx=6,ly=2,bR=0.5,bL=0.2,mt=0.3))
key(2.05,pose="press")
key(2.25,pose="hips",fc=dict(mc=0.3,mt=0,bR=0.1,bL=0.1))
key(2.55,fc=dict(lx=6,ly=4,scl=0.4,pr=5))
cut(2.72,sq=0.9,x=-14,fc=dict(closed=1,mc=-0.4,mw=10,bR=-0.4,bL=-0.4,mo=0),F=fs("annoyed",h=50))
key(2.95,sq=1.0,x=0)
key(3.15,fc=dict(closed=0,scl=0,pr=6,lx=0,ly=0,mc=-0.3,mt=0.6,bR=1.0,bL=0.5),F=fs("angry",h=80))
key(3.5,pose="smackup")
key(3.72,pose="smack",sq=0.96)
key(3.9,sq=1.0,fc=dict(lx=6,ly=2,mc=0.2,mt=0.1,bR=0.3,bL=0.1),F=fs("annoyed",h=66))
key(4.15,pose="hips",fc=dict(mc=0.5,mt=0,bR=0,bL=0))
key(4.3,fc=dict(mc=0,scl=0.6,pr=4,bR=-0.6,bL=-0.6))
key(4.5,fc=dict(scl=0,pr=6,mc=-0.2,mt=0.5,bR=1.1,bL=0.6,lx=0,ly=0),F=fs("angry",h=92),zoom=3.1,cx=50,cy=-490)
key(5.55,zoom=3.4,cx=25,cy=-505)
key(5.75,pose="crouchc",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),F=fs("angry",h=42,w=24,heat=1.0),zoom=3.6,cy=-520)
key(6.38)
key(6.42,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=1.95,cx=0,cy=-420)
key(7.9,sq=1.0)
cut(7.95,pose="hips",sq=1.0,face=face(closed=1,mc=0.85,mw=12),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,**CAM0)
key(8.15)
key(8.35,pose="pinch")
key(8.55,F=fs("calm",flick=0.05,h=36))
key(8.8,pose="hips")
key(9.45)
key(9.6,fc=dict(closed=0,eo=1,lx=6,ly=0,mc=0.6,mw=14))
key(9.78,fc=dict(scl=1.0,pr=3,mo=0.4,mw=9,mc=0,bR=-1.0,bL=-1.0),F=fs("shocked",h=90),zoom=1.9,cx=60,cy=-390,pose="guard")
key(10.6,x=-10)
key(11.3,x=-6)
key(11.45,pose="hips",fc=dict(scl=0.5,pr=4,mo=0,mc=0,bR=-0.4,bL=-0.4,lx=6))
key(11.9,fc=dict(scl=0,pr=6,eo=0.55,mt=0.35,bR=0.2,bL=0.0),F=fs("calm",h=40),zoom=2.85,cx=108,cy=-470,x=0)
key(12.25)
key(12.35,fc=dict(eo=1,**ANNOY),F="annoyed")
key(12.75,pose="tug")
DUR=13.2
key(DUR+0.1)
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
PAPER=(252,252,248); PLINE=(170,180,200)
PX0,PX1,PY0,PY1=95,300,-330,-535   # printer body
SLOT=(95,-398)
def disp(t):
    if 3.75<=t<4.25: return "PRINTING...",(70,190,110),False
    if 9.45<=t<9.72: return "READY :)",(70,190,110),False
    if 9.72<=t<11.35: return "PRINTING...",(70,190,110),False
    if 1.95<=t<2.6: return "PRINTING...",(70,190,110),False
    return "PAPER JAM",(226,48,32),True
def sheet(d,x,y,w,h,ang,Z,crumple=0):
    c,s_=math.cos(ang),math.sin(ang)
    pts=[]
    for (a,b) in ((-w,-h),(w,-h),(w,h),(-w,h)):
        pts.append((x+(a*c-b*s_)*Z,y+(a*s_+b*c)*Z))
    if crumple>0:
        pts=[]; n=12
        for j in range(n):
            aa=j/n*math.tau; rr=(w if j%2 else w*0.72)*(1+0.15*math.sin(j*3.1))
            pts.append((x+math.cos(aa+ang)*rr*Z,y+math.sin(aa+ang)*rr*Z))
        d.polygon([(a*SS,b*SS) for a,b in pts],fill=PAPER,outline=INK)
        for j in range(3):
            aa=ang+j*2.1; d.line([((x+math.cos(aa)*w*0.2*Z))*SS,((y+math.sin(aa)*w*0.2*Z))*SS,((x+math.cos(aa)*w*0.65*Z))*SS,((y+math.sin(aa)*w*0.65*Z))*SS],fill=PLINE,width=int(2*Z*SS))
        d.line([(a*SS,b*SS) for a,b in pts+[pts[0]]],fill=INK,width=int(3*Z*SS))
        return
    d.polygon([(a*SS,b*SS) for a,b in pts],fill=PAPER)
    d.line([(a*SS,b*SS) for a,b in pts+[pts[0]]],fill=INK,width=int(3*Z*SS))
    for j in range(1,4):
        u=-h+j*h*0.5; a0=(-w*0.7,u); a1=(w*0.6,u)
        P=lambda p:(x+(p[0]*c-p[1]*s_)*Z,y+(p[0]*s_+p[1]*c)*Z)
        p0=P(a0); p1=P(a1); d.line([(p0[0]*SS,p0[1]*SS),(p1[0]*SS,p1[1]*SS)],fill=PLINE,width=int(2.5*Z*SS))
def jam_paper(d,S2,Z,hands,t,held):
    # accordion-crumpled sheet half out of the slot, end held in hands while tugging
    sx,sy=S2(*SLOT)
    if held: ex,ey=(hands[0][0]+hands[1][0])/2,(hands[0][1]+hands[1][1])/2
    else: ex,ey=S2(SLOT[0]-42,SLOT[1]-6)
    n=7; pts_t=[]; pts_b=[]
    for j in range(n+1):
        u=j/n; x=lerp(sx,ex,u); y=lerp(sy,ey,u)
        zz=(18 if j%2 else -18)*Z*(0.4+0.6*u)
        pts_t.append((x,y-50*Z+zz*0.6)); pts_b.append((x+zz*0.3,y+50*Z+zz*0.6))
    poly=pts_t+pts_b[::-1]
    d.polygon([(a*SS,b*SS) for a,b in poly],fill=PAPER)
    d.line([(a*SS,b*SS) for a,b in poly+[poly[0]]],fill=INK,width=int(3*Z*SS))
    for j in range(1,n): d.line([(pts_t[j][0]*SS,pts_t[j][1]*SS),(pts_b[j][0]*SS,pts_b[j][1]*SS)],fill=PLINE,width=int(2*Z*SS))
    # crumpled bunch bulging out of the slot
    mx,my=S2(SLOT[0]-14,SLOT[1]-58)
    sheet(d,mx,my,34,0,t*0.5 if held else 0.3,Z,crumple=1)
    mx,my=S2(SLOT[0]-8,SLOT[1]+52)
    sheet(d,mx,my,26,0,1.1,Z,crumple=1)
def room(d,S2,Z,t):
    d.rectangle([0,0,W*SS,H*SS],fill=(236,228,246))
    # window + poster
    wx,wy=S2(-330,-820); ww,wh=210*Z,180*Z
    d.rectangle([wx*SS,wy*SS,(wx+ww)*SS,(wy+wh)*SS],fill=(170,214,248),outline=INK,width=int(5*Z*SS))
    d.line([((wx+ww/2))*SS,wy*SS,((wx+ww/2))*SS,(wy+wh)*SS],fill=INK,width=int(4*Z*SS))
    a=S2(360,-860); b=S2(470,-700); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=(250,246,236),outline=INK,width=int(5*Z*SS))
    a=S2(375,-845); b=S2(455,-715); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=(250,200,90))
    fx,fy=S2(0,0)
    if fy<H: d.rectangle([0,fy*SS,W*SS,H*SS],fill=(150,160,186)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
def R(d,S2,Z,x0,y0,x1,y1,c,r=14,w=5):
    a=S2(x0,y0); b=S2(x1,y1); d.rounded_rectangle([min(a[0],b[0])*SS,min(a[1],b[1])*SS,max(a[0],b[0])*SS,max(a[1],b[1])*SS],radius=int(r*Z*SS),fill=c,outline=INK,width=int(w*Z*SS))
def printer(d,S2,Z,t,shake=0):
    # table
    R(d,S2,Z,70,-330,420,-305,(176,124,84),6); R(d,S2,Z,90,-305,112,0,(150,104,70),4); R(d,S2,Z,378,-305,400,0,(150,104,70),4)
    dx=math.sin(t*90)*shake
    def S3(x,y): return S2(x+dx,y)
    # paper tray behind (input)
    a=S3(170,-535); b=S3(250,-640); c_=S3(290,-625); e=S3(220,-535)
    d.polygon([(a[0]*SS,a[1]*SS),(b[0]*SS,b[1]*SS),(c_[0]*SS,c_[1]*SS),(e[0]*SS,e[1]*SS)],fill=PAPER,outline=INK,width=int(4*Z*SS))
    R(d,S3,Z,PX0,PY1,PX1,PY0,(214,218,228),16)
    R(d,S3,Z,PX0+8,PY1+8,PX1-8,PY1+40,(186,192,206),10,4)
    # slot on the left face
    a=S3(PX0-4,SLOT[1]-44); b=S3(PX0+10,SLOT[1]+44); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=INK)
    # display
    txt,col,blink=disp(t)
    on = (not blink) or (int(t*4)%2==0)
    R(d,S3,Z,148,-498,290,-430,col if on else (120,40,34),8,4)
    x,y=S3(219,-464)
    d.text((x*SS,y*SS),txt,font=font(24*Z,SS),fill=WHITE,anchor="mm")
    # button
    x,y=S3(122,-468); r=12*Z
    d.ellipse([(x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS],fill=(80,200,120) if not (2.0<=t<2.12) else (40,120,70),outline=INK,width=int(3*Z*SS))
    # warning triangle popup
    if blink and on:
        x,y=S3(225,-655); r=44*Z
        pts=[(x,y-r),(x+r*0.95,y+r*0.7),(x-r*0.95,y+r*0.7)]
        d.polygon([(a*SS,b*SS) for a,b in pts],fill=(255,206,40),outline=INK,width=int(5*Z*SS))
        d.text((x*SS,(y+r*0.15)*SS),"!",font=font(56*Z,SS),fill=INK,anchor="mm")
# burst sheets (9.72-11.3)
rnd=random.Random(4)
BURST=[]
for i in range(18):
    t0=9.75+i*0.085
    tx=rnd.uniform(-170,60); ty=rnd.uniform(-720,-200)
    if i in (3,11): tx,ty=-4,-505        # face hits
    if i==7: tx,ty=-6,-640               # into the flame -> burns
    BURST.append((t0,tx,ty,rnd.uniform(-1,1),i))
def burst(d,S2,Z,t,hx,hy,hr):
    pile=[]
    for t0,tx,ty,spin,i in BURST:
        u=(t-t0)
        if u<0: continue
        sx,sy=SLOT[0]-10,SLOT[1]
        fl=0.22
        if u<fl:
            v=u/fl; x=lerp(sx,tx,v); y=lerp(sy,ty,v)-math.sin(v*math.pi)*60
            X,Y=S2(x,y); sheet(d,X,Y,26,34,spin*v*3,Z)
            continue
        if i==7:
            v=(u-fl)/0.45
            if v<1:
                X,Y=S2(tx,ty)
                for j in range(7):
                    a=j*0.9; rr=(10+30*v)*Z; px=X+math.cos(a)*v*60*Z; py=Y-v*70*Z+math.sin(a)*20*Z
                    col=lc((255,120,20),(150,150,150),v*v)
                    d.ellipse([(px-rr)*SS,(py-rr)*SS,(px+rr)*SS,(py+rr)*SS],fill=col)
            continue
        stick=0.35 if i in (3,11) else 0
        if u<fl+stick:
            X,Y=S2(tx,ty); sheet(d,X,Y,28,36,spin*0.2,Z); continue
        v=(u-fl-stick)/0.4
        py=-12-(i%6)*7
        if v<1:
            x=lerp(tx,tx*0.7,v); y=lerp(ty,py,v*v); X,Y=S2(x,y); sheet(d,X,Y,26,34,spin*3+v*2,Z)
        else: pile.append((tx*0.7,py,spin))
    return pile
def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*3
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    tug = t<RIP or t>=12.75
    if tug:   # jerky tugging (same at start and end -> loop)
        jj=abs(math.sin(t*15)); pose=copy.deepcopy(POSES["tug"] if jj<0.5 else POSES["tugb"])
    for bt in (1.3,4.0,9.2,12.1):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=min(fc["eo"],0.1)
    if t<RIP or t>=12.35: fc["byR"]-=5*abs(math.sin(t*38))*(1 if int(t*6)%3 else 0)
    if 3.15<=t<3.5: fc["byR"]-=6*abs(math.sin(t*42))
    if 4.5<=t<5.75: fc["byR"]-=(4+6*(t-4.5)/1.25)*abs(math.sin(t*45)); fc["byL"]-=3*abs(math.sin(t*39))
    if 5.75<=t<6.42: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    if 12.0<=t<12.35: fc["byR"]-=9*abs(math.sin(t*50))
    tremble=0
    if 4.9<=t<5.75: tremble=1.2
    if 5.75<=t<6.42: tremble=4.5
    if 9.78<=t<11.3: tremble=1.5
    if 12.25<=t<12.45: F["h"]*=1+0.5*math.sin((t-12.25)/0.2*math.pi)
    if 3.15<=t<3.35: F["h"]*=1+0.4*math.sin((t-3.15)/0.2*math.pi)
    shake=0
    if 6.42<=t<7.95:
        pose=copy.deepcopy(POSES["stompR" if int((t-6.42)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-6.42)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-6.42)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='print': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        elif sp=='never': fc['mo']=0.12+0.35*e if e>0.05 else 0.05; fc['mw']=10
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
        pshake=0
        if 1.95<=t<2.6 or 3.75<=t<4.25: pshake=2.5
        if 9.72<=t<11.35: pshake=4
        if 3.72<=t<3.85: pshake=8
        printer(d,S2,Z,t,pshake)
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,0)
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    if not expl:
        if tug: jam_paper(d,S2,Z,hands,t,True)
        elif t>=11.35: jam_paper(d,S2,Z,hands,t,False)
        if RIP<=t<1.72:   # torn scrap in right hand
            x,y=hands[1]; sheet(d,x,y-20*Z,22,28,-0.3+0.1*math.sin(t*8),Z)
        if 1.72<=t<2.3:
            u=(t-1.72)/0.58; X,Y=S2(lerp(-20,-420,u),lerp(-640,-300,u)-200*math.sin(u*math.pi)); sheet(d,X,Y,22,28,u*8,Z)
        # paper ball shot at his face
        if 2.55<=t<2.72:
            u=(t-2.55)/0.17; X,Y=S2(lerp(SLOT[0],-2,u),lerp(SLOT[1],-500,u)); sheet(d,X,Y,26,0,t*20,Z,crumple=1)
        if 2.72<=t<3.4:
            u=(t-2.72)/0.68; X,Y=S2(lerp(-2,-70,u),lerp(-500,-30,u*u)-math.sin(u*math.pi)*80); sheet(d,X,Y,26,0,t*12,Z,crumple=1)
            if u<0.35:
                for j in range(5):
                    a=j*1.25; d.line([((hx+math.cos(a)*hr*1.15))*SS,((hy+math.sin(a)*hr*1.15))*SS,((hx+math.cos(a)*hr*1.5))*SS,((hy+math.sin(a)*hr*1.5))*SS],fill=INK,width=int(4*Z*SS))
        if 3.4<=t<9.72:
            X,Y=S2(-70,-24); sheet(d,X,Y,26,0,0.4,Z,crumple=1)
        if 9.72<=t:
            pile=burst(d,S2,Z,t,hx,hy,hr)
            for (x,y,spin) in pile:
                X,Y=S2(x,y); sheet(d,X,Y,26,34,1.5+spin*0.3,Z)
        # smack impact lines
        if 3.72<=t<3.95:
            X,Y=S2(170,-540)
            for j in range(6):
                a=-math.pi*(0.1+0.8*j/5); d.line([((X+math.cos(a)*30*Z))*SS,((Y+math.sin(a)*30*Z))*SS,((X+math.cos(a)*65*Z))*SS,((Y+math.sin(a)*65*Z))*SS],fill=INK,width=int(4*Z*SS))
        # "beep" tags
        for bt in (0.0,0.4,4.25,4.55,11.42,11.72,12.95):
            if bt<=t<bt+0.22:
                X,Y=S2(150,-600); d.text((X*SS,Y*SS),"BEEP!",font=font(26*Z,SS),fill=(226,48,32),anchor="mm",stroke_width=int(3*SS),stroke_fill=WHITE)
    if 8.15<=t<8.8:   # hand over flame for pinch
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
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep04_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
