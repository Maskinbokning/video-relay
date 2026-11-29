import sys
sys.path.insert(0,"/home/claude/angry"); sys.path.insert(0,"/home/claude/angry/ep01")
from perf import *
import perf
DARK=(38,38,50)
def head(d,cx,cy,k,expr_face,F,t=0.9,S=1):
    r=55*k
    d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=WHITE,outline=INK,width=int(8*k*S))
    d.line([(cx*S,(cy-r+2*k)*S),((cx-3*k)*S,(cy-r-12*k)*S)],fill=INK,width=int(7*k*S))
    flame(d,cx-3*k,cy-r-10*k,F,t,k,S)
    perf.SS=S; face2(d,cx,cy,k,expr_face)
def F(**kw): f=dict(FACE0); f.update(kw); return f
# ---------- banner 2560x1440 ----------
S=1; W_,H_=2560,1440
b=Image.new("RGB",(W_,H_),DARK); d=ImageDraw.Draw(b)
for j in range(40):
    a=j*math.tau/40
    cx,cy=W_/2,H_/2+40
    pts=[(cx+math.cos(a)*200,cy+math.sin(a)*200),(cx+math.cos(a+0.04)*2200,cy+math.sin(a+0.04)*2200),(cx+math.cos(a-0.04)*2200,cy+math.sin(a-0.04)*2200)]
    d.polygon(pts,fill=(48,46,60))
# six heads across (flame states) small on sides, big angry in centre
states=[("calm",F(mc=0.6)),("annoyed",F(bR=0.9,bL=0.3,mt=0.6)),("angry",F(bR=1.1,bL=1.1,teeth=1,mw=22)),("furious",F(bR=1.6,bL=1.6,bw=13,mo=0.9,mw=30,teeth=1,tongue=1,pr=4)),("shocked",F(scl=0.9,pr=3.5,bR=-1,bL=-1,mo=0.4,mw=9)),("exhausted",F(eo=0.45,bR=-0.4,bL=-0.4,mc=-0.3))]
# centre big furious-ish
perf.SS=S
head(d,1280-430,790,2.0,F(bR=1.2,bL=1.2,teeth=1,mw=24),dict(STATES["angry"],h=95))
fnt=font(150); d.text((1280+150,615),"ANGRY",font=fnt,fill=WHITE,anchor="mm",stroke_width=6,stroke_fill=INK)
d.text((1280+150,760),"STICKMAN",font=fnt,fill=(255,128,24),anchor="mm",stroke_width=6,stroke_fill=INK)
d.text((1280+150,880),"SMALL PROBLEMS. BIG REACTIONS.",font=font(44),fill=(230,225,215),anchor="mm")
# small heads row outside safe area (visible on TV/desktop)
for i,(st,fc) in enumerate(states):
    x=170+i*(2220/5); y=1250
    if 700<x<1860: continue
    head(d,x,y,1.0,fc,STATES[st])
for i,(st,fc) in enumerate(states):
    x=[160,420,2140,2400,160,2400][i]; y=[360,560,360,560,1050,1050][i]
    head(d,x,y,1.15,fc,STATES[st])
b.save("fuse_banner.png")
# safe-area check overlay
c=b.copy(); cd=ImageDraw.Draw(c)
cd.rectangle([(2560-1546)/2,(1440-423)/2,(2560+1546)/2,(1440+423)/2],outline=(0,255,0),width=6)
c.resize((1280,720)).save("/tmp/banner_check.png")
# ---------- profile 800 ----------
p=Image.new("RGB",(800,800),DARK); d=ImageDraw.Draw(p)
head(d,400,545,3.7,F(bR=1.15,bL=1.15,teeth=1,mw=22,mt=0.25),dict(STATES["angry"],h=72,w=30,spark=0))
p.save("fuse_profilbild.png")
# ---------- watermark 150 (transparent) ----------
wm=Image.new("RGBA",(600,600),(0,0,0,0)); d=ImageDraw.Draw(wm)
head(d,300,380,3.2,F(bR=1.1,bL=1.1,teeth=1,mw=22),dict(STATES["angry"],h=110,spark=0))
wm.resize((150,150),Image.LANCZOS).save("fuse_watermark.png")
print("ok")
