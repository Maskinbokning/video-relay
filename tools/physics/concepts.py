import cairo, math, sys
sys.path.insert(0,'.')
from rig import *
FONT="Inter"
def text(c,s,x,y,size,col=INK,bold=True,center=True):
    c.select_font_face(FONT,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e=c.text_extents(s); rgb(c,col)
    c.move_to(x-(e.width/2+e.x_bearing if center else 0),y); c.show_text(s)
# ---------- 3 concepts ----------
W,H=2400,1350
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
c.set_source_rgb(0.97,0.94,0.88); c.paint()
text(c,"3 CHARACTER CONCEPTS",W/2,110,64)
panels=[("A · ZIG","The curl never lies",(1,0.93,0.85)),("B · LUMO","Head glows with mood",(0.88,0.92,1)),("C · MR. NOPE","Deadpan square-head",(0.92,0.96,0.9))]
for i,(nm,sub,bg) in enumerate(panels):
    x0=80+i*760; rounded(c,x0,170,720,1110,30); rgb(c,bg); c.fill()
    text(c,nm,x0+360,260,56); text(c,sub,x0+360,320,34,(0.35,0.35,0.4),False)
# A: Zig, polite face with flame + small inset states
z=Char("zig",1.25)
z.draw(c,dict(x=440,curl="flame",flame=1.0,mouth="forced",eyes="happy",aLs=60,aLe=115,thumb=True),990,t=0.7)
zs=Char("zig",0.42)
for k,(cu,mo,ey) in enumerate((("spiral","smile","open"),("excl","o","wide"),("question","flat","open"),("heart","bigsmile","happy"),("droop","sad","open"))):
    zs.draw(c,dict(x=170+k*125,curl=cu,mouth=mo,eyes=ey),1250,t=0.2)
# B: Lumo
def lumo(c,x,y,col,mouth):
    c.save(); c.translate(x,y)
    rg=cairo.RadialGradient(0,-420,20,0,-420,230); rg.add_color_stop_rgba(0,*col,0.55); rg.add_color_stop_rgba(1,*col,0)
    c.arc(0,-420,230,0,2*math.pi); c.set_source(rg); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c,INK); c.set_line_width(19)
    for a,b in (((0,-330),(0,-90)),((0,-300),(-90,-180)),((0,-300),(95,-200)),((0,-90),(-60,120)),((0,-90),(55,120))): c.move_to(*a); c.line_to(*b); c.stroke()
    c.arc(0,-420,95,0,2*math.pi); rgb(c,col); c.fill_preserve(); rgb(c,INK); c.set_line_width(12); c.stroke()
    for dx in (-30,30):
        c.save(); c.translate(dx,-430); c.scale(11,18); c.arc(0,0,1,0,2*math.pi); c.restore(); rgb(c,INK); c.fill()
    c.set_line_width(8)
    if mouth=="smile": c.arc(0,-410,26,0.3,2.84); c.stroke()
    else: c.arc(0,-370,24,3.5,5.9); c.stroke()
    c.restore()
lumo(c,1200,1060,(1.0,0.82,0.25),"smile")
for k,(col,m) in enumerate((((0.4,0.7,1),"sad"),((1,0.3,0.3),"sad"),((0.5,0.9,0.5),"smile"))):
    c.save(); c.translate(960+k*240,1235); c.scale(0.28,0.28); lumo(c,0,0,col,m); c.restore()
# C: Mr Nope
def nope(c,x,y,sc,mouth="flat"):
    c.save(); c.translate(x,y); c.scale(sc,sc)
    c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c,INK); c.set_line_width(14)
    for a,b in (((0,-520),(0,-180)),((0,-480),(-60,-300)),((0,-480),(60,-300)),((0,-180),(-35,60)),((0,-180),(35,60))): c.move_to(*a); c.line_to(*b); c.stroke()
    c.move_to(0,-500); c.line_to(-14,-470); c.line_to(0,-330); c.line_to(14,-470); c.close_path(); c.set_source_rgb(0.85,0.12,0.15); c.fill()
    rounded(c,-80,-690,160,175,14); rgb(c,WHITE); c.fill_preserve(); rgb(c,INK); c.set_line_width(11); c.stroke()
    for dx in (-30,30): c.rectangle(dx-12,-625,24,8); rgb(c,INK); c.fill()
    c.set_line_width(7)
    if mouth=="flat": c.move_to(-25,-570); c.line_to(25,-570); c.stroke()
    else: c.arc(0,-590,26,0.3,2.84); c.stroke()
    c.restore()
nope(c,1960,1070,1.0)
for k in range(3): nope(c,1740+k*220,1255,0.3,"flat" if k<2 else "smile")
s.write_to_png("out/concepts.png")
# ---------- Zig model sheet ----------
s=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350); c=cairo.Context(s)
c.set_source_rgb(0.99,0.96,0.91); c.paint()
text(c,"ZIG — MODEL SHEET",1200,100,62)
text(c,"His face stays polite. His curl tells the truth.",1200,175,34,(0.35,0.35,0.4),False)
z=Char("zig",1.6); z.draw(c,dict(x=330,curl="spiral"),1180,t=0.5)
z.draw(c,dict(x=700,curl="spiral",face=-1,mouth="smirk",lean=4),1180,t=0.9)
c.set_source_rgba(0.85,0.2,0.2,0.5); c.set_line_width(3); c.set_dash([12,10])
for y,l in ((1180,"floor"),(1180-1.6*(96+94+10),"hip"),(1180-1.6*(200+150+124),"head top")):
    c.move_to(120,y); c.line_to(900,y); c.stroke()
c.set_dash([])
text(c,"Height = 4.8 heads · head r 62 · line 13px @1.0",515,1260,28,(0.3,0.3,0.35),False)
labels=[("spiral","calm","smile","open"),("excl","surprised","o","wide"),("question","confused","flat","open"),
        ("flame","angry (hidden)","forced","happy"),("heart","happy / love","bigsmile","happy"),("droop","sad","sad","open")]
zz=Char("zig",0.72)
for k,(cu,lab,mo,ey) in enumerate(labels):
    x=1130+(k%3)*400; y=660+(k//3)*500
    zz.draw(c,dict(x=x,curl=cu,mouth=mo,eyes=ey,flame=(0.9 if cu=="flame" else 0)),y,t=0.6)
    text(c,lab.upper(),x,y+55,30)
# palette
for k,(col,nm) in enumerate(((ORANGE,"#FF7319 curl + shoes"),(INK,"#1A1A1F ink"),((1,1,1),"#FFFFFF head"))):
    c.new_path(); c.arc(1180+k*400,1290,22,0,2*math.pi); rgb(c,col); c.fill_preserve(); rgb(c,INK); c.set_line_width(3); c.stroke()
    text(c,nm,1215+k*400,1300,26,(0.3,0.3,0.35),False,center=False)
s.write_to_png("out/zig_model_sheet.png")
# ---------- avatar + banner ----------
s=cairo.ImageSurface(cairo.FORMAT_RGB24,800,800); c=cairo.Context(s)
rg=cairo.RadialGradient(400,400,50,400,400,560); rg.add_color_stop_rgb(0,1,0.62,0.3); rg.add_color_stop_rgb(1,1,0.42,0.1)
c.set_source(rg); c.paint()
c.save(); c.translate(400,470); c.scale(4.2,4.2)
z1=Char("zig",1.0); p=dict(DEFAULT); 
c.arc(0,0,62,0,2*math.pi); rgb(c,WHITE); c.fill_preserve(); rgb(c,INK); c.set_line_width(9); c.stroke()
for dx in (-14,26):
    c.save(); c.translate(dx,-8); c.scale(7.5,12.5); c.arc(0,0,1,0,2*math.pi); c.restore(); rgb(c,INK); c.fill()
    rgb(c,WHITE); c.arc(dx+3,-13,3.6,0,2*math.pi); c.fill()
rgb(c,INK); c.set_line_width(6); c.arc(6,14,15,math.radians(25),math.radians(155)); c.stroke()
c.translate(0,-58); 
from rig import draw_curl
c.save(); c.translate(0,0); draw_curl(c,"spiral",0,0.3,1.0,1); c.restore()
c.restore()
s.write_to_png("out/zig_avatar_800.png")
s=cairo.ImageSurface(cairo.FORMAT_RGB24,2560,1440); c=cairo.Context(s)
c.set_source_rgb(0.99,0.93,0.84); c.paint()
# safe area 1546x423 centered
c.rectangle(0,509,2560,423); rgb(c,(1,0.88,0.74)); c.fill()
zb=Char("zig",0.8)
for k,(cu,mo,ey) in enumerate((("spiral","smile","open"),("flame","forced","happy"),("heart","bigsmile","happy"))):
    zb.draw(c,dict(x=820+k*120,curl=cu,mouth=mo,eyes=ey,flame=(0.8 if cu=="flame" else 0)),900,t=0.4+k)
text(c,"ZIG",1500,740,150)
text(c,"The curl never lies.",1500,820,52,(0.35,0.3,0.3),False)
text(c,"New short every day",1500,880,36,(0.9,0.42,0.1))
s.write_to_png("out/zig_banner_2560.png")
print("ok")
