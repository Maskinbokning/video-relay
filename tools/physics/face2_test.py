import cairo, face2
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,1100); c=cairo.Context(s)
c.set_source_rgb(0.86,0.83,0.78); c.paint()
face2.face(c,420,480,3.0,"front","neutral")
face2.face(c,1200,480,3.0,"q","signature")
face2.face(c,1980,480,3.0,"side","neutral")
s.write_to_png("out/face2_test.png")
