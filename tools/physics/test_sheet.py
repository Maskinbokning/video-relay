import cairo, sys
sys.path.insert(0,'.')
from rig import *
W,H=1600,900
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.set_source_rgb(0.97,0.94,0.88); c.paint()
z=Char("zig",1.0)
states=[("spiral","smile","open",0),("excl","o","wide",0),("question","flat","open",0),("flame","forced","happy",0.9),("heart","bigsmile","happy",0),("droop","sad","open",0)]
for i,(cu,mo,ey,fl) in enumerate(states):
    z.draw(c,dict(x=150+i*240,curl=cu,mouth=mo,eyes=ey,flame=fl,thumb=(i==3),aLs=(150 if i==3 else 8),aLe=(30 if i==3 else 4)),700,t=1.0)
s.write_to_png("out/test_sheet.png")
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,900,700); c=cairo.Context(s); c.set_source_rgb(0.97,0.94,0.88); c.paint()
Char("rex",1.0).draw(c,dict(x=200,mouth="smirk",prop_r="phone",aRs=150,aRe=40),600,1.0)
Char("barista",1.0).draw(c,dict(x=450,mouth="smile",eyes="wink"),600,1.0)
Char("rex",1.0).draw(c,dict(x=700,mouth="sad",wet=1,capdroop=1,lean=12),600,1.0)
s.write_to_png("out/test_cast.png")
