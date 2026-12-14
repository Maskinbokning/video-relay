import cairo,sys
pre=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]; W,H=216,384; cols=min(len(ts),6); rows=(len(ts)+5)//6
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*cols,H*rows);c=cairo.Context(s)
for i,t in enumerate(ts):
    im=cairo.ImageSurface.create_from_png(f"out/{pre}_{t:05.2f}.png")
    c.save();c.translate((i%6)*W,(i//6)*H);c.scale(0.2,0.2);c.set_source_surface(im);c.paint();c.restore()
s.write_to_png(f"out/{pre}_sheet.png")
