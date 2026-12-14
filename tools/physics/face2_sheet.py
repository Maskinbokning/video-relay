import cairo, math, face2
from face2 import *
JACK=(0.19,0.20,0.18); JACK_SH=(0.12,0.13,0.12); BURG=(0.48,0.08,0.13); SHIRT=(0.08,0.08,0.09); GOLD=(0.95,0.76,0.32)
def bust(c,x,y,sc,view,ex,t=0):
    q = view=="q"; sd = view=="side"
    off = 0 if view=="front" else (-12 if q else -6)
    face(c,x,y,sc,view,ex,t)
    c.save(); c.translate(x,y); c.scale(sc,sc); c.translate(0,-22)
    tee=[(-210,320),(-210,200),(-150,168),(-50+off,148),(-30+off,170),(0+off,180),(30+off,170),(50+off,148),(150,168),(210,200),(210,320)]
    c.new_path(); smooth(c,tee); c.set_source_rgb(*SHIRT); c.fill()
    for sgn in (-1,1):
        o = 1.0 if not q else (0.85 if sgn<0 else 1.2)
        P=[(sgn*230,330),(sgn*226,204),(sgn*160,166),(sgn*70*o+off,150),(sgn*56*o+off,180),(sgn*46*o+off,330)]
        c.new_path(); c.move_to(*P[0]); smooth(c,P[1:5],False); c.line_to(*P[5]); c.close_path()
        c.set_source_rgb(*JACK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.2); c.stroke()
        # shading on jacket
        c.save(); c.new_path(); c.move_to(*P[0]); smooth(c,P[1:5],False); c.line_to(*P[5]); c.close_path(); c.clip()
        g=cairo.LinearGradient(-200,150,200,300); g.add_color_stop_rgba(0,1,1,1,0.07); g.add_color_stop_rgba(1,0,0,0,0.35)
        c.paint() if False else None; c.rectangle(-300,100,600,300); c.set_source(g); c.fill(); c.restore()
        # burgundy lining edge
        c.new_path(); c.move_to(sgn*58*o+off,176); c.line_to(sgn*48*o+off,330); c.set_source_rgb(*BURG); c.set_line_width(7); c.stroke()
        # collar rib
        cr=[(sgn*58*o+off,176),(sgn*72*o+off,148),(sgn*120,150),(sgn*165,168)]
        c.new_path(); smooth(c,cr,False); c.set_source_rgb(*JACK_SH); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.new_path(); smooth(c,cr,False); c.set_source_rgb(*BURG); c.set_line_width(2.4); c.stroke()
    cx=off
    c.new_path(); c.move_to(cx-30,164); c.curve_to(cx-28,210,cx-8,240,cx,242); c.curve_to(cx+8,240,cx+28,210,cx+30,164)
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(2.6); c.stroke()
    c.save(); c.translate(cx,260)
    c.new_path(); c.move_to(-6,-6); c.line_to(-6,-14); c.arc(1,-14,7,math.pi,0); c.line_to(8,-11); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(2.6); c.stroke()
    c.rectangle(-10,-6,20,17); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.arc(0,1,2.2,0,6.3); c.fill(); c.restore()
    c.restore()

def txt(c,x,y,t,size,col=(0.12,0.1,0.09),bold=True,center=True):
    c.select_font_face("Inter",0,1 if bold else 0); c.set_font_size(size); e=c.text_extents(t)
    c.move_to(x-(e.width/2+e.x_bearing if center else 0),y); c.set_source_rgb(*col); c.show_text(t)
def panel(c,x,y,w,h,col=(0.20,0.17,0.18)):
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,*[v*1.25 for v in col]); g.add_color_stop_rgb(1,*col)
    c.rectangle(x,y,w,h); c.set_source(g); c.fill()
    # warm key glow
    rg=cairo.RadialGradient(x+w*0.3,y+h*0.25,10,x+w*0.3,y+h*0.25,w); rg.add_color_stop_rgba(0,1,0.7,0.4,0.18); rg.add_color_stop_rgba(1,0,0,0,0)
    c.rectangle(x,y,w,h); c.set_source(rg); c.fill()

# SHEET A: turnaround + identity
W,H=2700,1500
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.set_source_rgb(0.95,0.93,0.89); c.paint()
c.set_source_rgb(0.5,0.08,0.13); c.rectangle(60,58,10,64); c.fill()
txt(c,90,104,"ISAIAH TRUETT — FACE v2  ·  TURNAROUND",46,center=False)
txt(c,92,140,"Real bone structure · deep-set intelligent eyes · broad nose · full lips · split left brow · mole under right eye · asymmetric half-smile",22,(0.4,0.36,0.33),False,False)
for i,(v,e,lab) in enumerate((("front","neutral","FRONT — resting face"),("q","signature","3/4 — signature look"),("side","serious","PROFILE — serious"))):
    x=110+i*860
    c.save(); c.rectangle(x,190,800,1180); c.clip(); panel(c,x,190,800,1180)
    bust(c,x+400,720,3.4,v,e); c.restore()
    txt(c,x+400,1420,lab,26,(0.3,0.27,0.25))
s.write_to_png("out/truett2_sheetA.png")

# SHEET B: expressions
W,H=2700,1900
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.set_source_rgb(0.95,0.93,0.89); c.paint()
c.set_source_rgb(0.5,0.08,0.13); c.rectangle(60,58,10,64); c.fill()
txt(c,90,104,"ISAIAH TRUETT — FACE v2  ·  EXPRESSION RANGE",46,center=False)
txt(c,92,140,"Same face in every emotion: brows and eyelids carry the acting, the scarred left brow and crooked smile never change",22,(0.4,0.36,0.33),False,False)
items=[("neutral","Resting face","front"),("signature","Signature: 'I see you'","q"),("serious","Serious","front"),
       ("laugh","Real laugh","q"),("anger","Controlled anger","front"),("hurt","Hurt","q"),
       ("surprise","Surprise","front"),("skeptic","Skeptical","q"),("speak","Speaking with conviction","front")]
for i,(e,lab,v) in enumerate(items):
    col=i%3; row=i//3; x=110+col*860; y=180+row*560
    c.save(); c.rectangle(x,y,800,500); c.clip(); panel(c,x,y,800,500)
    bust(c,x+400,y+250,2.05,v,e); c.restore()
    txt(c,x+400,y+535,f"{i+1}. {lab}",24,(0.3,0.27,0.25))
s.write_to_png("out/truett2_sheetB.png")
print("ok")
