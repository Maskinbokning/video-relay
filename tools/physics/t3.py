import cairo
from rig2 import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1800,560); c=cairo.Context(s); c.set_source_rgb(0.96,0.93,0.88); c.paint()
z=Char("zig",1.0)
P=[dict(x=120,eyes="wide",esc=1.6,hsq=0.25,mouth="gape",mopen=1,curl="heart",browY=1.5),
   dict(x=340,eyes="heart",mouth="big",curl="heart",blush=1),
   dict(x=560,view="front",eyes="open",mouth="flat",lid=0.45,palm=0.5),
   dict(x=780,view="front",eyes="open",mouth="flat",lid=0.45,palm=1.0,coffee=1),
   dict(x=1000,eyes="twitch",mouth="grin",knot=1,sweat=1),
   dict(x=1220,eyes="open",palm=1.0),
   dict(x=1440,view="front",eyes="dizzy",mouth="wavy",lLh=72,lRh=72,aLs=30,aRs=30),
   dict(x=1640,hsq=-0.25,eyes="closed",mouth="frown",squash=0.15)]
for k in P: z.draw(c,k,520,t=1.3)
s.write_to_png("out/t3.png")
