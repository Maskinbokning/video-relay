import cairo, math
from rig2 import *
def text(c,s,x,y,size,col=INK,bold=True):
    c.select_font_face("Inter",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e=c.text_extents(s); rgb(c,col); c.move_to(x-e.width/2-e.x_bearing,y); c.show_text(s)
# avatar 800x800: big ZIG head, front view
s=cairo.ImageSurface(cairo.FORMAT_RGB24,800,800); c=cairo.Context(s)
rg=cairo.RadialGradient(400,380,60,400,400,580); rg.add_color_stop_rgb(0,1,0.66,0.32); rg.add_color_stop_rgb(1,1,0.42,0.1); c.set_source(rg); c.paint()
z=Char("zig",3.5)
z.draw(c,dict(view="front",x=400,eyes="open",look=0.15,lookY=-0.1,mouth="smile",curl="spiral",blink=False,browY=0.2),470+407*3.5,t=0.4)
s.write_to_png("out/zig_avatar_v2.png")
# banner 2560x1440 (safe area 1546x423 centered)
s=cairo.ImageSurface(cairo.FORMAT_RGB24,2560,1440); c=cairo.Context(s)
g=cairo.LinearGradient(0,0,0,1440); g.add_color_stop_rgb(0,0.55,0.75,0.98); g.add_color_stop_rgb(1,0.9,0.95,1); c.set_source(g); c.paint()
c.rectangle(1280,0,1280,1440); g=cairo.LinearGradient(0,0,0,1440); g.add_color_stop_rgb(0,0.99,0.86,0.62); g.add_color_stop_rgb(1,0.95,0.68,0.45); c.set_source(g); c.fill()
c.rectangle(1262,0,36,1440); c.set_source_rgb(0.66,0.3,0.22); c.fill()
zb=Char("zig",0.7)
for k,(x,P) in enumerate(((700,dict(eyes="smug",mouth="smug",curl="spiral",browR=-0.8)),(900,dict(eyes="wide",esc=1.5,hsq=0.2,mouth="gape",mopen=0.7,curl="heart")),(1100,dict(eyes="heart",mouth="big",curl="heart",blush=1)))):
    P.update(x=x,blink=False); zb.draw(c,P,905,t=1.0+k)
text(c,"ZIG",1660,690,150)
text(c,"The curl never lies.",1660,775,52,(0.3,0.25,0.25),False)
text(c,"New wordless short every day",1660,840,38,(0.85,0.35,0.08))
c.set_source_rgba(1,0,0,0.0); c.rectangle(507,509,1546,423); c.stroke()
s.write_to_png("out/zig_banner_v2.png")
