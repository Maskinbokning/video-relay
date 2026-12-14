import cairo, hero
W,H=2400,1300
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.set_source_rgb(0.95,0.93,0.89); c.paint()
hero.figure(c,400,1200,view="front")
hero.figure(c,1000,1200,view="q",aU=-6,aF=-2,bU=6,bF=4)
hero.figure(c,1550,1200,view="side",aU=2,aF=6,bU=-2,bF=2,aT=0,aS=0,bT=0,bS=0)
for i,(v,e) in enumerate([("front","signature"),("q","laugh"),("side","anger")]):
    hero.head(c,(1900+i*170 if i<2 else 2250,200 if i<2 else 500),v,hero.E(e),sc=1.2)
s.write_to_png("out/hero_test.png")
