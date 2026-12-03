import sys, json, random
sys.path.insert(0,'/home/claude/angry')
from perf import *
# Episode 06 - When The Elevator Doors Close On You... (template: ep05/ep02, the short winners)
# Loop: doors wait until he is calm and smiling, then slam -> frame 0 is the clamp.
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
            big='DOORS' in txt; sz=104 if big else 70
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1560*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)
F0=STATES
POSES.update({
 "squeeze":dict(lean=0, el=[(-26,-335),(26,-335)], ha=[(-30,-258),(30,-258)], kn=[(-22,-125),(22,-125)], ft=[(-26,0),(26,0)],point=0,cross=0),
 "stagger":dict(lean=0, el=[(-100,-400),(100,-400)], ha=[(-150,-470),(150,-470)], kn=[(-46,-125),(46,-125)], ft=[(-62,0),(62,0)],point=0,cross=0),
 "tense":  dict(lean=0, el=[(-74,-352),(74,-352)], ha=[(-62,-278),(62,-278)], kn=[(-44,-125),(44,-135)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hips":   dict(lean=0, el=[(-90,-330),(90,-330)], ha=[(-40,-262),(40,-262)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "crouchc":dict(lean=0, el=[(-92,-330),(92,-330)], ha=[(-66,-262),(66,-262)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
CAM0=dict(zoom=1.9,cx=0,cy=-520)
SHOCK=dict(closed=0,eo=1,scl=1.0,pr=3,mo=0.7,mw=16,mc=0,mt=0,teeth=0,bR=-1.0,bL=-1.0,lx=0,ly=4)
PAIN=dict(closed=0,eo=0.08,scl=0,pr=6,mo=0,mw=22,mc=-0.7,teeth=1,mt=0,bR=-1.3,bL=-1.3,lx=0,ly=0)
ANNOY=dict(closed=0,eo=1,scl=0,pr=6,mo=0,mw=13,teeth=0,bR=0.8,bL=0.3,mt=0.5,mc=-0.2,lx=0,ly=0)
SMILE=dict(closed=1,mc=0.85,mw=12)
SIDE=dict(closed=0,eo=0.42,scl=0,pr=6,mo=0,mw=10,mc=0.3,bR=0.9,bL=-0.2,lx=-6,ly=0)
OPEN=480; CL1=2*55/math.sqrt(1.25)*0.92; CL3=2*55/math.sqrt(1.35)*0.9
BASE=dict(pose=copy.deepcopy(POSES["squeeze"]),F=fs("shocked",h=125),face=face(**PAIN),sq=1.25,fill=WHITE,x=0,y=0,gap=CL1,**CAM0)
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
# clamp 1 (frame 0)
key(0); key(0.85)
key(1.12,gap=OPEN,pose="stagger",sq=1.0,face=face(**SHOCK),F=fs("shocked",h=120))
key(1.55,F=fs("annoyed",h=70))
key(1.6,gap=OPEN)
# clamp 2
key(1.75,gap=CL1,pose="squeeze",sq=1.25,face=face(**PAIN),F=fs("shocked",h=140))
key(2.3)
key(2.55,gap=OPEN,pose="stagger",sq=1.0,face=face(**dict(SHOCK,scl=1.15,mo=0.85)),F=fs("shocked",h=125))
key(2.82,gap=OPEN)
# clamp 3, harder
key(2.95,gap=CL3,pose="squeeze",sq=1.35,face=face(**PAIN),F=fs("shocked",h=165))
key(3.5)
key(3.75,gap=OPEN,pose="tense",sq=1.0,face=face(**dict(ANNOY,eo=0.7)),F=fs("angry",h=72),zoom=2.4,cy=-420)
key(4.75,fc=dict(eo=1,mc=-0.3,mt=0.6,bR=1.1,bL=0.6),F=fs("angry",h=92),zoom=3.1,cy=-480)
key(5.0,zoom=3.4,cy=-505)
key(5.2,pose="crouchc",sq=0.86,fc=dict(teeth=1,mw=24,mt=0.2,bR=1.5,bL=1.5,bw=12),F=fs("angry",h=42,w=24,heat=1.0),zoom=3.6,cy=-520)
key(5.52)
key(5.56,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1,mt=0),F=fs("furious",h=195,w=54),fill=(255,196,186),zoom=1.95,cx=0,cy=-420)
key(7.05,sq=1.0)
cut(7.1,pose="hips",sq=1.0,face=face(**SMILE),F=fs("furious",h=165,flick=0.2,spark=0),fill=WHITE,**CAM0)
key(7.28)
key(7.42,pose="pinch")
key(7.6,F=fs("calm",flick=0.05,h=36))
key(7.85,pose="hips")
key(9.1)
key(9.75,gap=250)                       # doors creep in...
key(9.8,face=face(**SIDE))               # ...he side-eyes them
key(10.2,gap=250)
key(10.5,gap=OPEN)                       # doors back off innocently
key(10.75,face=face(**SMILE))
DUR=12.3
key(12.08,gap=OPEN)
key(DUR,gap=CL1,pose="squeeze",sq=1.25)  # SLAM -> loops into frame 0
key(DUR+0.1)
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
HITS=[(0.0,"BONK!"),(1.75,"BONK!"),(2.95,"BONK!!")]
def P2(S2,a,b): p=S2(a,b); return (p[0]*SS,p[1]*SS)
def hall(d,S2,Z,t,indic):
    d.rectangle([0,0,W*SS,H*SS],fill=(236,222,196))      # warm hallway wall
    fx,fy=S2(0,0)
    # elevator car interior (visible through the opening)
    d.rectangle([*P2(S2,-240,-790),*P2(S2,240,0)],fill=(150,160,172))
    d.rectangle([*P2(S2,-200,-740),*P2(S2,200,-40)],fill=(176,186,198))
    d.line([P2(S2,-200,-380),P2(S2,200,-380)],fill=(120,128,140),width=int(10*Z*SS))   # handrail
    d.rectangle([*P2(S2,-240,-40),*P2(S2,240,0)],fill=(112,118,128))
    # frame
    for x0,x1 in ((-290,-240),(240,290)):
        d.rectangle([*P2(S2,x0,-840),*P2(S2,x1,0)],fill=(196,200,208),outline=INK,width=int(5*Z*SS))
    d.rectangle([*P2(S2,-290,-840),*P2(S2,290,-790)],fill=(196,200,208),outline=INK,width=int(5*Z*SS))
    # floor indicator above: lit arrow
    d.rounded_rectangle([*P2(S2,-70,-960),*P2(S2,70,-870)],radius=int(14*Z*SS),fill=(40,40,48),outline=INK,width=int(4*Z*SS))
    on=(255,170,40) if indic else (90,70,50)
    d.polygon([P2(S2,0,-945),P2(S2,-32,-890),P2(S2,32,-890)],fill=on)
    # call buttons
    d.rounded_rectangle([*P2(S2,340,-560),*P2(S2,410,-400)],radius=int(12*Z*SS),fill=(196,200,208),outline=INK,width=int(4*Z*SS))
    for yy,up in ((-515,1),(-445,0)):
        cx_,cy_=S2(375,yy); r=22*Z
        d.ellipse([(cx_-r)*SS,(cy_-r)*SS,(cx_+r)*SS,(cy_+r)*SS],fill=(255,220,120) if up and indic else (235,235,240),outline=INK,width=int(3*Z*SS))
    if fy<H:
        d.rectangle([0,fy*SS,W*SS,H*SS],fill=(178,170,160)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
        for j in range(-6,7):
            a=S2(j*120,0); b=S2(j*170,400); d.line([(a[0]*SS,a[1]*SS),(b[0]*SS,b[1]*SS)],fill=(160,152,142),width=int(3*Z*SS))
def doors(d,S2,Z,g,jit=0):
    g=max(0,min(OPEN,g))
    for side in (-1,1):
        if OPEN/2-g/2<1: continue
        xa,xb=(-240,-g/2+jit) if side<0 else (g/2-jit,240)
        d.rectangle([*P2(S2,xa,-790),*P2(S2,xb,0)],fill=(170,178,190),outline=INK,width=int(5*Z*SS))
        # brushed-steel highlight + rubber edge
        hx=(xa+xb)/2
        d.rectangle([*P2(S2,hx-14,-770),*P2(S2,hx+6,-20)],fill=(206,212,222))
        ex=xb if side<0 else xa
        d.rectangle([*P2(S2,ex-7,-790),*P2(S2,ex+7,0)],fill=INK)
    # re-draw frame posts over door ends
    for x0,x1 in ((-290,-240),(240,290)):
        d.rectangle([*P2(S2,x0,-840),*P2(S2,x1,0)],fill=(196,200,208),outline=INK,width=int(5*Z*SS))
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
    yoff=s["y"]
    clamped = s["gap"]<CL1+8
    for bt in (1.35,4.3,8.6):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=min(fc["eo"],0.1)
    if 3.75<=t<4.75: fc["byR"]-=6*abs(math.sin(t*40))*(1 if int(t*6)%3 else 0)
    if 4.75<=t<5.2: fc["byR"]-=(4+6*(t-4.75)/0.45)*abs(math.sin(t*45)); fc["byL"]-=3*abs(math.sin(t*39))
    if 5.2<=t<5.56: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    tremble=0
    if clamped and t<4: tremble=1.6
    if 4.9<=t<5.2: tremble=1.2
    if 5.2<=t<5.56: tremble=4.5
    shake=0
    for ht,_ in HITS:
        if ht<=t<ht+0.25: shake=max(shake,12*(1-(t-ht)/0.25))
    if t>=DUR-0.08: shake=0
    if 5.56<=t<7.1:
        pose=copy.deepcopy(POSES["stompR" if int((t-5.56)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-5.56)/1.5); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-5.56)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7)
        if sp=='doors': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        elif sp=='never': fc['mo']=0.12+0.35*e if e>0.05 else 0.05; fc['mw']=10
        elif sp=='ow': fc['mo']=0.2+0.6*e if e>0.05 else 0.08; fc['mw']=16; fc['teeth']=1
        else: fc['mo']=0.12+0.55*e if e>0.05 else 0.05; fc['mw']=max(fc['mw'],12)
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
        hall(d,S2,Z,t,indic=(t<3.75 or t>=9.0))
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,yoff)
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    if not expl:
        jit=math.sin(t*80)*3 if clamped else 0
        doors(d,S2,Z,s["gap"],jit)
        for ht,txt in HITS:
            if ht<=t<ht+0.32:
                burst(d,hx-80*Z,hy+120*Z,Z*0.5,(t-ht)/0.32); burst(d,hx+80*Z,hy+120*Z,Z*0.5,(t-ht)/0.32)
        if t>=DUR-0.12:   # pre-impact flash so the loop cut lands on the clamp
            burst(d,hx-80*Z,hy+120*Z,Z*0.5,0.0,(255,250,200)); burst(d,hx+80*Z,hy+120*Z,Z*0.5,0.0,(255,250,200))
        for ht,txt in HITS:
            if ht<=t<ht+0.6:
                u=(t-ht)/0.6; sz=int(150*(1.3-0.3*min(1,u*4)))
                d.text((540*SS,1330*SS),txt,font=font(sz,SS),fill=(255,214,40),anchor="mm",stroke_width=int(10*SS),stroke_fill=INK)
        if clamped and t<4:   # squeeze stars + sweat around head
            for j in range(3):
                a=t*5+j*2.1; X=hx+math.cos(a)*95*Z; Y=hy-60*Z+math.sin(a)*22*Z; r=9*Z
                d.polygon([((X+math.cos(b)*r*(1 if k%2==0 else 0.4))*SS,(Y+math.sin(b)*r*(1 if k%2==0 else 0.4))*SS) for k,b in enumerate([i*math.pi/5 for i in range(10)])],fill=(255,220,60),outline=INK)
        if 9.6<=t<10.3:   # suspicious "?" 
            d.text(((hx+95*Z)*SS,(hy-110*Z)*SS),"?",font=font(int(60*Z),SS),fill=(255,214,40),anchor="mm",stroke_width=int(4*Z*SS),stroke_fill=INK)
    if 7.28<=t<7.85:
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
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep06_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
