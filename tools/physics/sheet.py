import cairo,sys
pre=sys.argv[1]; ts=sys.argv[2:]; W,H=270,480; n=len(ts); cols=min(n,5); rows=(n+4)//5
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*cols,H*rows);c=cairo.Context(s)
for i,t in enumerate(ts):
    im=cairo.ImageSurface.create_from_png(f"out/{pre}_{float(t):05.2f}.png")
    c.save();c.translate((i%5)*W,(i//5)*H);c.scale(0.25,0.25);c.set_source_surface(im);c.paint();c.restore()
s.write_to_png("out/sheet.png")
