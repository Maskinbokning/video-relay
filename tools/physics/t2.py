import cairo
from rig2 import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,2000,1100); c=cairo.Context(s); c.set_source_rgb(0.96,0.93,0.88); c.paint()
z=Char("zig",1.0); m=Char("mia",1.0)
P=[dict(x=150,eyes="open",mouth="smile",look=0.5),
   dict(x=380,view="front",eyes="wide",mouth="o",curl="excl",brow=-0.6,browY=1,handL="open",handR="open",aLs=40,aRs=40),
   dict(x=610,view="back",hview="over",face=1,aLs=120,aLe=10,aRs=120,aRe=10,handL="flat",handR="flat",mouth="grin",sweat=1),
   dict(x=840,eyes="smug",mouth="smug",brow=0.5,browR=-0.8,aLs=150,aLe=80,handL="point"),
   dict(x=1070,view="front",eyes="open",mouth="wavy",sweat=1,curl="question",blush=1,aLs=-60,aLe=-70,aRs=-60,aRe=-70),
   dict(x=1300,eyes="twitch",mouth="grin",curl="droop",aLs=60,aLe=110,handL="thumb"),
   dict(x=1530,view="front",eyes="open",mouth="flat",lid=0.5,curl="droop3",look=0.0)]
for k in P: z.draw(c,k,520,t=1.0)
m.draw(c,dict(x=1780,face=-1,eyes="open",look=-0.4,lookY=0.4,mouth="smile",propR="phone",aRs=60,aRe=90,handR="relax"),520,1.0)
z.draw(c,dict(x=200,face=1,eyes="open",mouth="smile",handL="grab",aLs=70,aLe=10),1050,1.0)
m.draw(c,dict(x=450,face=-1,eyes="happy",mouth="big",pom="heart",handL="wave",aLs=150,aLe=30,propR="cup",aRs=70,aRe=80),1050,1.0)
m.draw(c,dict(x=700,view="front",eyes="open",mouth="smile",browL=-0.6,browY=0.5,look=-0.6),1050,1.0)
s.write_to_png("out/t2.png")
