import cairo, math, hero
from hero import *
def font(c,size,bold=True,fam="Inter"):
    c.select_font_face(fam,0,1 if bold else 0); c.set_font_size(size)
def ctext(c,x,y,t,size,col,bold=True,spacing=0):
    font(c,size,bold)
    if spacing:
        w=sum(c.text_extents(ch).x_advance for ch in t)+spacing*(len(t)-1)
        cx=x-w/2
        for ch in t:
            c.move_to(cx,y); c.set_source_rgb(*col); c.show_text(ch); cx+=c.text_extents(ch).x_advance+spacing
    else:
        e=c.text_extents(t); c.move_to(x-e.width/2-e.x_bearing,y); c.set_source_rgb(*col); c.show_text(t)
def bg(c,W,H,cx,cy,r):
    g=cairo.RadialGradient(cx,cy,0,cx,cy,r)
    g.add_color_stop_rgb(0,0.42,0.08,0.12); g.add_color_stop_rgb(0.55,0.20,0.05,0.07); g.add_color_stop_rgb(1,0.07,0.05,0.05)
    c.set_source(g); c.paint()
    # subtle city-light dots / grain
    import random; random.seed(7)
    for _ in range(int(W*H/9000)):
        x=random.random()*W; y=random.random()*H
        c.arc(x,y,random.random()*1.6,0,6.3); c.set_source_rgba(1,0.85,0.7,random.random()*0.06); c.fill()

# AVATAR 800x800
W=800; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,W); c=cairo.Context(s)
bg(c,W,W,400,330,560)
c.save(); c.arc(400,400,400,0,6.3); c.clip()
hero.figure(c,390,2370,sc=2.3,view="q",expr="signature",aU=-6,aF=-2,bU=6,bF=4)
c.restore()
s.write_to_png("out/truett_avatar.png")

# BANNER 2560x1440, safe area x507-2053 y509-932
W,H=2560,1440; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
bg(c,W,H,950,700,1500)
# stage light beam
g=cairo.LinearGradient(1700,0,1700,1440); g.add_color_stop_rgba(0,1,0.9,0.8,0.10); g.add_color_stop_rgba(1,1,0.9,0.8,0)
c.move_to(780,0); c.line_to(1140,0); c.line_to(1420,1440); c.line_to(500,1440); c.close_path(); c.set_source(g); c.fill()
# figure: head/torso inside safe area on right
c.save(); c.rectangle(0,0,W,H); c.clip()
hero.figure(c,930,2125,sc=1.6,view="q",expr="signature",aU=-6,aF=-2,bU=6,bF=4)
c.restore()
# text left in safe area
ctext(c,1620,720,"TRUETT",190,(0.97,0.94,0.89),spacing=14)
c.set_source_rgb(0.95,0.76,0.32); c.rectangle(1390,760,460,6); c.fill()
ctext(c,1620,840,"“Say it plain.”",58,(0.95,0.76,0.32),bold=False)
ctext(c,1620,905,"AN ORIGINAL ANIMATED SERIES",26,(0.85,0.80,0.75),spacing=4)
s.write_to_png("out/truett_banner.png")
# preview with safe-area box
s2=cairo.ImageSurface.create_from_png("out/truett_banner.png"); c2=cairo.Context(s2)
c2.set_source_rgba(0,1,0,0.8); c2.set_line_width(4); c2.rectangle(507,509,1546,423); c2.stroke()
s2.write_to_png("out/truett_banner_safe.png")
