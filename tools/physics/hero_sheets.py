import cairo, math, hero
from hero import *
PAPER=(0.955,0.94,0.905); INK=(0.12,0.10,0.09); ACC=(0.50,0.09,0.14)
def canvas(W,H,title,sub):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*PAPER); c.paint()
    c.set_source_rgba(0,0,0,0.035); c.set_line_width(1)
    for x in range(0,W,40): c.move_to(x,0); c.line_to(x,H)
    for y in range(0,H,40): c.move_to(0,y); c.line_to(W,y)
    c.stroke()
    c.set_source_rgb(*ACC); c.rectangle(60,58,10,64); c.fill()
    txt(c,90,104,title,46,True); txt(c,92,140,sub,22,False,(0.4,0.36,0.33))
    return s,c
def txt(c,x,y,t,size,bold=False,col=INK,center=False):
    c.select_font_face("Inter",0,1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
    if center:
        e=c.text_extents(t); x-=e.width/2+e.x_bearing
    c.move_to(x,y); c.show_text(t)
def label(c,x,y,t): txt(c,x,y,t.upper(),22,True,(0.35,0.3,0.28),center=True)
def ground(c,x0,x1,y):
    c.set_source_rgba(0,0,0,0.12); c.set_line_width(2); c.move_to(x0,y); c.line_to(x1,y); c.stroke()
def shadow(c,x,y,w):
    c.save(); c.translate(x,y); c.scale(w,10); c.arc(0,0,1,0,6.3); c.restore(); c.set_source_rgba(0,0,0,0.12); c.fill()

TAG="Original character · premium flat 2D adult animation · design blueprint v1"
# 1 TURNAROUND
s,c=canvas(2600,1500,"PROTAGONIST — TURNAROUND","Front · 3/4 · Profile · Key light top-left, cel shadow bottom-right · ~7 heads tall")
G=1400
for i in range(8):
    y=G-i*(1000/7); c.set_source_rgba(0,0,0,0.07); c.set_line_width(1.5); c.move_to(90,y); c.line_to(2510,y); c.stroke()
    txt(c,60,y+6,str(i),16,False,(0.55,0.5,0.47))
ground(c,90,2510,G)
for x,v,kw in ((520,"front",{}),(1250,"q",dict(aU=-6,aF=-2,bU=6,bF=4)),(1950,"side",dict(aU=2,aF=6,bU=-2,bF=2,aT=0,aS=0,bT=0,bS=0))):
    shadow(c,x+20,G+4,130); hero.figure(c,x,G-4,view=v,**kw)
label(c,520,G+60,"Front"); label(c,1270,G+60,"3/4"); label(c,1980,G+60,"Profile")
txt(c,2150,300,"Silhouette keys",24,True)
for k,t in enumerate(["Open bomber, burgundy lining","Burgundy band on RIGHT forearm","Sleeves pushed to the elbow","Open-padlock pendant (gold)","Line-up + shaved part (right)","Split LEFT eyebrow (scar)","Off-white sneakers, gum sole"]):
    txt(c,2150,340+k*34,"• "+t,19,False,(0.3,0.27,0.25))
txt(c,90,1475,TAG,16,False,(0.5,0.46,0.43))
s.write_to_png("out/hero_sheet1_turnaround.png")

# 2 FACE
s,c=canvas(2600,1500,"PROTAGONIST — PORTRAIT & 8 EXPRESSIONS","Face acting range · eye-lines and brows carry the performance · the split brow is visible in every front / 3/4 shot")
# portrait: crop figure
c.save(); c.rectangle(90,190,760,1190); c.clip()
c.set_source_rgb(0.90,0.87,0.82); c.paint()
hero.figure(c,470,2560,sc=2.35,view="q",expr="signature",aU=-6,aF=-2,bU=6,bF=4)
c.restore()
c.set_source_rgb(*INK); c.set_line_width(3); c.rectangle(90,190,760,1190); c.stroke()
label(c,470,1420,"Close-up portrait — signature look")
names=[("neutral","Neutral / listening","front"),("signature","Signature: half-smile + raised split brow","q"),
       ("laugh","Real laugh","front"),("anger","Controlled anger","front"),
       ("sad","Hurt / grief","q"),("surprise","Surprise","front"),
       ("skeptic","Skeptical — 'say that again'","q"),("speak","Speaking with conviction","front")]
for i,(e,t,v) in enumerate(names):
    col=i%4; row=i//4
    x=1050+col*380; y=470+row*560
    c.set_source_rgb(0.91,0.88,0.83); c.rectangle(x-170,y-250,340,450); c.fill()
    hero.head(c,(x,y-20),v,hero.E(e),sc=2.25)
    txt(c,x,y+245,f"{i+1}. {t}",17,True,(0.3,0.27,0.25),center=True)
txt(c,90,1475,TAG,16,False,(0.5,0.46,0.43))
s.write_to_png("out/hero_sheet2_faces.png")

# 3 POSES
s,c=canvas(3100,1500,"PROTAGONIST — POSES & BODY LANGUAGE","He moves economically: weight low, shoulders square, gestures land on the beat. Never flails.")
G=1330; ground(c,80,3020,G)
poses=[
 ("Neutral — weight shift",dict(view="front",hipx=8,tilt=-4,expr="signature",aU=-6,bU=5,aT=-2,bT=4)),
 ("Walk",dict(view="side",lean=3,hipy=6,aU=-24,aF=-12,bU=22,bF=34,aT=22,aS=8,bT=-20,bS=-34,bFootA=-24,expr="neutral")),
 ("Run",dict(view="side",lean=15,hipy=-30,aU=-50,aF=35,bU=45,bF=125,aT=62,aS=6,bT=-34,bS=-75,bFootA=-45,aFootA=10,aHand="fist",bHand="fist",expr="anger")),
 ("Speaking — open hand",dict(view="q",aU=40,aF=150,aHand="flat",bU=8,bF=6,expr="speak",tilt=-4)),
 ("Confrontation — stands his ground",dict(view="q",lean=5,aU=-14,aF=22,aHand="fist",bU=14,bF=-10,bHand="fist",aT=-12,aS=-6,bT=14,bS=8,expr="anger")),
 ("Pointing — 'You.'",dict(view="front",bU=78,bF=86,bHand="point",aU=-8,aF=-4,expr="skeptic",tilt=3)),
]
for i,(t,kw) in enumerate(poses):
    x=280+i*470
    shadow(c,x+20,G+4,120); hero.figure(c,x,G-4,sc=0.92,**kw); label(c,x+20,G+60,t)
txt(c,80,1475,TAG,16,False,(0.5,0.46,0.43))
s.write_to_png("out/hero_sheet3_poses.png")

# 4 DETAILS
s,c=canvas(2600,1500,"PROTAGONIST — WARDROBE, PROPS & PALETTE","Every accessory has a meaning. Nothing is borrowed from a real person's look.")
def panel(x,y,w,h,t):
    c.set_source_rgb(0.91,0.88,0.83); c.rectangle(x,y,w,h); c.fill(); txt(c,x+20,y+40,t,22,True)
panel(80,190,560,560,"Open-padlock pendant")
padlock(c,360,500,8.0)
txt(c,100,720,"Gold, one chain only. Open shackle = a free mind.",17,False,(0.3,0.27,0.25))
panel(680,190,760,560,"Burgundy band — right forearm")
c.save(); c.translate(0,0)
e=(760,420); w=(1330,520)
group(c,[(lambda k: capsule(k,e,w,48,40),SKIN,SKIN_SH,(-8,-6))])
ang=math.atan2(w[1]-e[1],w[0]-e[0]); nx,ny=-math.sin(ang),math.cos(ang)
def band(k):
    q1=lerp_p(e,w,0.42); q2=lerp_p(e,w,0.60)
    k.move_to(q1[0]+nx*50,q1[1]+ny*50); k.line_to(q2[0]+nx*47,q2[1]+ny*47); k.line_to(q2[0]-nx*47,q2[1]-ny*47); k.line_to(q1[0]-nx*50,q1[1]-ny*50); k.close_path()
group(c,[(band,BURG,BURG_SH,(-6,-5))])
m=lerp_p(e,w,0.51); kx,ky=m[0]+nx*48,m[1]+ny*48
group(c,[(lambda k:(k.new_sub_path(),k.arc(kx,ky,13,0,6.3)),BURG,BURG_SH,(-3,-3)),
         (lambda k:poly(k,[(kx,ky),(kx-30,ky+60),(kx-6,ky+66)]),BURG,BURG_SH,(-3,-3)),
         (lambda k:poly(k,[(kx,ky),(kx+34,ky+52),(kx+46,ky+36)]),BURG,BURG_SH,(-3,-3))])
for t in (0.46,0.51,0.56):
    for o in (-25,0,25):
        q=lerp_p(e,w,t); c.new_path(); c.arc(q[0]-nx*o,q[1]-ny*o,3,0,6.3); c.set_source_rgba(1,0.93,0.85,0.8); c.fill()
c.restore()
txt(c,700,720,"Never on the head. Tied on the arm he gestures with.",17,False,(0.3,0.27,0.25))
panel(1480,190,1040,560,"Sneaker — off-white, gum sole, burgundy heel tab")
c.save(); c.translate(1760,520); c.scale(3.2,3.2); hero._shoe(c,(0,0),"side",0,False); c.restore()
txt(c,1500,720,"No logos, no brand marks. Clean and worn-in.",17,False,(0.3,0.27,0.25))
panel(80,790,1360,600,"Hands — gesture vocabulary")
for i,(k,t) in enumerate([("relax","Relaxed"),("fist","Fist"),("point","Point"),("open","Open"),("flat","Flat / explain")]):
    x=200+i*260
    c.save(); c.translate(x,900); c.scale(2.4,2.4); hero._hand(c,(0,0),0,k,1,SKIN,SKIN_SH); c.restore()
    label(c,x,1340,t)
panel(1480,790,1040,600,"Palette")
pal=[("Skin",SKIN),("Skin shadow",SKIN_SH),("Bomber charcoal-olive",JACK),("Lining burgundy",BURG),
     ("Shirt black",SHIRT),("Trousers charcoal",PANTS),("Sneaker off-white",SNEAK),("Gum sole",GUM),("Gold",GOLD),("Line ink",OUT)]
for i,(n,col) in enumerate(pal):
    x=1510+(i%2)*500; y=850+(i//2)*100
    c.set_source_rgb(*col); c.rectangle(x,y,80,70); c.fill(); c.set_source_rgb(*INK); c.set_line_width(2); c.rectangle(x,y,80,70); c.stroke()
    hx="#%02X%02X%02X"%tuple(int(v*255) for v in col)
    txt(c,x+100,y+32,n,20,True); txt(c,x+100,y+60,hx,18,False,(0.4,0.36,0.33))
txt(c,80,1475,TAG,16,False,(0.5,0.46,0.43))
s.write_to_png("out/hero_sheet4_details.png")
print("done")
