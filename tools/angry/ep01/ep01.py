import sys, json
sys.path.insert(0,"/home/claude/angry")
from perf import *
VJ=json.load(open("voice.json")); ENV=VJ["env"]; SEGS=VJ["segs"]
F0=STATES
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
def P_(lean,el,ha,kn,ft): return dict(lean=lean,el=el,ha=ha,kn=kn,ft=ft,point=0,cross=0)
POSES.update({
 "sit":     P_(0,[(-60,-335),(92,-300)],[(-78,-262),(58,-372)],[(-62,-240),(62,-240)],[(-78,-85),(78,-85)]),
 "sittap":  P_(4,[(-30,-300),(92,-300)],[(40,-360),(58,-372)],[(-62,-240),(62,-240)],[(-78,-85),(78,-85)]),
 "standph": P_(0,[(-58,-335),(66,-350)],[(-70,-255),(42,-420)],[(-38,-125),(38,-125)],[(-58,0),(58,0)]),
 "holdup":  P_(-6,[(-58,-335),(72,-520)],[(-70,-255),(88,-640)],[(-38,-125),(38,-125)],[(-58,0),(58,0)]),
 "crouchlow":P_(10,[(-80,-320),(110,-290)],[(-60,-240),(190,-215)],[(-80,-130),(80,-130)],[(-100,0),(100,0)]),
 "oneleg":  P_(16,[(-95,-430),(115,-455)],[(-150,-480),(210,-500)],[(-38,-125),(55,-175)],[(-58,0),(10,-150)]),
 "grab":    P_(6,[(30,-330),(140,-340)],[(82,-290),(128,-290)],[(-42,-125),(42,-125)],[(-62,0),(62,0)]),
 "lift":    P_(-14,[(40,-470),(140,-470)],[(125,-600),(185,-590)],[(-50,-125),(50,-125)],[(-75,0),(75,0)]),
 "pat":     P_(8,[(-58,-335),(110,-330)],[(-70,-255),(108,-300)],[(-38,-125),(38,-125)],[(-58,0),(58,0)]),
 "pickup":  P_(18,[(-60,-300),(-20,-250)],[(-75,-225),(-60,-140)],[(-62,-120),(52,-120)],[(-80,0),(70,0)]),
 "crouchA": P_(0,[(-92,-330),(92,-330)],[(-66,-262),(66,-262)],[(-78,-112),(78,-112)],[(-100,0),(100,0)]),
})
BASE=dict(pose=copy.deepcopy(POSES["sit"]),F=fs("calm"),face=face(mc=0.9,mw=15,closed=1,lx=3,ly=-2),zoom=3.0,cx=-140,cy=-350,sq=1.0,fill=WHITE,x=-160,gy=80,carry=0.0)
KEYS=[]
def key(t,**ch):
    prev=copy.deepcopy(KEYS[-1][1] if KEYS else BASE)
    for k,v in ch.items():
        if k=="pose": prev["pose"]=copy.deepcopy(POSES[v])
        elif k=="F": prev["F"]=v if isinstance(v,dict) else fs(v)
        elif k=="face": prev["face"]=v
        elif k=="fc": prev["face"].update(v)
        else: prev[k]=v
    KEYS.append((t,prev))
def cut(t,**ch): key(t-0.001); key(t,**ch)
CLOSE=dict(zoom=4.3,cx=-160,cy=-440)
# S1 hook
key(0); key(0.6,fc=dict(closed=0,mc=0.7,mo=0.3,lx=4,ly=3))
key(0.78)
key(0.88,fc=dict(mc=0,mo=0.0,closed=0))
cut(1.0,**CLOSE,fc=dict(mc=0,lx=3,ly=-2,eo=1))
key(1.45,fc=dict(bR=0.1,bL=0.1)); key(1.75,fc=dict(scl=0.6,pr=4,bR=-0.5,bL=-0.5,lx=0,ly=0))
key(2.3,fc=dict(scl=0.9,pr=3.5,bR=-0.9,bL=-0.9))
key(2.9)
# S2 insert 3.0-4.6 (handled in render)
cut(4.6,zoom=3.6,cx=-150,cy=-420,pose="sittap",fc=dict(scl=0,pr=6,bR=0.0,bL=0.0,lx=3,ly=-2,mc=-0.1),F="annoyed")
key(5.0,fc=dict(bR=-0.9,bL=0.5,mt=0.5,lx=0,ly=0))
key(6.6); key(6.95,fc=dict(bR=0.6,bL=0.6,mt=0.3),F=fs("annoyed",h=70,heat=0.45))
# S3 wide physical
cut(7.0,zoom=1.85,cx=40,cy=-360,pose="sittap")
key(7.45,pose="standph",gy=0,x=-150,fc=dict(lx=6,ly=0))
key(8.45,x=200,pose="standph",cx=150)
key(8.95,pose="holdup",fc=dict(ly=-8,lx=3,mc=0.2,bR=0.3,bL=0.3),F=fs("annoyed",h=78,heat=0.5))
key(9.4)
key(9.75,pose="crouchlow",sq=0.85,fc=dict(ly=5,lx=6,mc=-0.2,mt=0.5,bR=0.8,bL=0.4),F=fs("angry",h=80))
key(10.05)
key(10.45,pose="oneleg",sq=1.0,fc=dict(closed=1,mc=0.3,mt=0,mw=10,bR=0.2,bL=0.2),F=fs("angry",h=92,flick=0.6),zoom=2.0,cx=170,cy=-380)
key(11.5,fc=dict(closed=1,mc=0.5,mw=12),F=fs("angry",h=100,flick=0.7))
# S4 router insert 11.9-12.55 ; face close
cut(12.55,zoom=4.0,cx=210,cy=-470,pose="standph",fc=dict(closed=0,eo=1,scl=0.6,pr=4,lx=6,ly=0,mc=0,mo=0,bR=-0.6,bL=-0.6),F=fs("angry",h=95))
key(12.85,fc=dict(scl=1.0,pr=3,bR=-1.1,bL=-1.1))
key(13.15,pose="crouchA",sq=0.86,fc=dict(scl=0,pr=5,lx=0,bR=1.5,bL=1.5,bw=12,teeth=1,mw=24,mt=0.2),F=fs("angry",h=40,w=24,heat=1.0),zoom=3.4,cy=-440)
cut(13.4,pose="stompR",sq=1.15,zoom=1.75,cx=230,cy=-400,fc=dict(mo=0.4,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1),F=fs("furious",h=185,w=52),fill=(255,196,186))
key(16.5,sq=1.0)
key(16.9,pose="grab",fc=dict(mo=0,mw=24,tongue=0,teeth=1,lx=6,ly=4),F=fs("furious",h=170,w=48))
key(17.15,carry=1.0)
key(17.7,pose="lift",fc=dict(ly=-6,lx=0,teeth=1,mw=26,mo=0.3),zoom=1.9,cy=-430)
key(18.45)
key(18.75,fc=dict(mo=0,teeth=0,mw=10,lx=-4,ly=8,scl=0.6,pr=4,bR=-0.4,bL=-0.4,vein=0))
cut(19.15,F=fs("calm",h=26,flick=0.05),fill=WHITE,fc=dict(scl=0,pr=6,bR=0,bL=0,bw=8,mc=0.2),zoom=2.6,cy=-400,cx=230)
key(19.5,fc=dict(lx=6,ly=4,mc=0.4))
key(20.0,pose="grab"); key(20.35,carry=0.0)
key(20.55,pose="pat"); key(20.7,pose="grab"); key(20.85,pose="pat",fc=dict(lx=0,ly=0,mc=0.8,mw=13,closed=1))
cut(20.9,zoom=3.6,cx=230,cy=-450)
key(21.8)
key(22.15,pose="pickup",sq=0.92,fc=dict(closed=0,mc=0.5,lx=-5,ly=6),zoom=2.4,cy=-360,cx=200)
key(22.55,pose="standph",sq=1.0,fc=dict(mc=0.7,lx=3,ly=-2))
key(22.95)
# S6 insert 23.0-23.6 ; face
cut(23.6,zoom=4.2,cx=230,cy=-470,fc=dict(mc=0,lx=-3,ly=-2,eo=1),F=fs("calm",h=26))
key(23.75,fc=dict(lx=-3,ly=-2))
key(24.35,fc=dict(lx=8,ly=0,bR=0.7,bL=0.2,mt=0.5),F=fs("annoyed",h=40))
key(24.6,F=fs("angry",h=90,heat=0.9))
key(25.0)
DUR=25.0
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
ROUTER=(330,-232)  # bottom centre on table top
def speaking(t):
    for k,a,b,txt in SEGS:
        if a-0.05<=t<b+0.05: return k
    return None
def env(t):
    i=int(t*30); return ENV[i] if 0<=i<len(ENV) else 0
def router_draw(d,x,y,Z,light,t):
    w=120*Z; h=46*Z
    for s in (-1,1):
        d.line([((x+s*w*0.35))*SS,(y-h)*SS,((x+s*w*0.45))*SS,(y-h-80*Z)*SS],fill=INK,width=int(7*Z*SS))
    d.rounded_rectangle([(x-w/2)*SS,(y-h)*SS,(x+w/2)*SS,y*SS],radius=int(10*Z*SS),fill=(236,238,242),outline=INK,width=int(4*Z*SS))
    for j in range(4):
        lx=x-w*0.3+j*w*0.2; on=light[j] if isinstance(light,list) else light
        c=(70,220,90) if on=="g" else ((235,50,40) if on=="r" else (190,190,190))
        d.ellipse([(lx-6*Z)*SS,(y-h*0.45-6*Z)*SS,(lx+6*Z)*SS,(y-h*0.45+6*Z)*SS],fill=c)
def router_lights(t):
    if t<11.95:
        blink="g" if int(t*6)%2 else "o"
        return ["g","g",blink,"g"] if t<0.8 or t>=18.5 else ["g","g","o","o"]
    if t<12.2: return ["g","g","o","o"]
    if t<18.5: return ["r","r","r","r"] if int(t*3)%2==0 or t<13 else ["r","o","r","o"]
    if t<23.0: return ["g","g","g" if int(t*6)%2 else "o","g"]
    return ["g","g","o","o"]
def room(d,S2,Z,t):
    d.rectangle([0,0,W*SS,H*SS],fill=(244,232,214))
    # window
    wx,wy=S2(-20,-760); ww,wh=260*Z,200*Z
    d.rectangle([wx*SS,wy*SS,(wx+ww)*SS,(wy+wh)*SS],fill=(170,214,248),outline=INK,width=int(5*Z*SS))
    d.line([((wx+ww/2))*SS,wy*SS,((wx+ww/2))*SS,(wy+wh)*SS],fill=INK,width=int(4*Z*SS))
    # floor
    fx,fy=S2(0,0)
    if fy<H: d.rectangle([0,fy*SS,W*SS,H*SS],fill=(196,150,108)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=INK,width=int(4*Z*SS))
    # rug
    rx,ry=S2(40,8); d.ellipse([(rx-330*Z)*SS,(ry-22*Z)*SS,(rx+330*Z)*SS,(ry+30*Z)*SS],fill=(210,90,70))
    # sofa
    def R(x0,y0,x1,y1,c,r=18):
        a=S2(x0,y0); b=S2(x1,y1); d.rounded_rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],radius=int(r*Z*SS),fill=c,outline=INK,width=int(5*Z*SS))
    R(-360,-440,40,-150,(78,120,190),26)
    R(-400,-260,-320,-20,(66,104,170)); R(0,-260,80,-20,(66,104,170))
    R(-330,-200,10,-20,(90,136,206))
    # side table
    R(250,-232,410,-210,(150,100,60),6); R(270,-210,290,0,(150,100,60),4); R(370,-210,390,0,(150,100,60),4)
    # lamp
    R(-470,-520,-430,0,(120,120,130),6); a=S2(-520,-640); b=S2(-380,-520)
    d.polygon([(a[0]*SS,b[1]*SS),(b[0]*SS,b[1]*SS),((b[0]-30*Z)*SS,a[1]*SS),((a[0]+30*Z)*SS,a[1]*SS)],fill=(255,220,140),outline=INK,width=int(4*Z*SS))
def phone_back(d,x,y,Z,ang=0,glow=True):
    w,h=26*Z,48*Z
    d.rounded_rectangle([(x-w/2)*SS,(y-h)*SS,(x+w/2)*SS,y*SS],radius=int(6*Z*SS),fill=(44,46,58),outline=INK,width=int(3*Z*SS))
    d.ellipse([(x-w*0.25-3*Z)*SS,(y-h*0.85-3*Z)*SS,(x-w*0.25+3*Z)*SS,(y-h*0.85+3*Z)*SS],fill=(120,120,130))
def phone_screen(d,t,state,tap=None):
    # big phone insert, screen coords
    d.rectangle([0,0,W*SS,H*SS],fill=(244,232,214))
    x0,y0,x1,y1=170,260,910,1560
    d.rounded_rectangle([x0*SS,y0*SS,x1*SS,y1*SS],radius=70*SS,fill=(30,30,36))
    sx0,sy0,sx1,sy1=200,340,880,1480
    d.rounded_rectangle([sx0*SS,sy0*SS,sx1*SS,sy1*SS],radius=40*SS,fill=(250,250,252))
    # status bar wifi icon
    wx,wy=800,395
    for j,r in enumerate((36,24,12)):
        col=INK if state=="ok" else (200,200,200)
        d.arc([(wx-r)*SS,(wy-r)*SS,(wx+r)*SS,(wy+r)*SS],225,315,fill=col,width=7*SS)
    d.ellipse([(wx-5)*SS,(wy-5)*SS,(wx+5)*SS,(wy+5)*SS],fill=INK if state=="ok" else (200,200,200))
    if state!="ok":
        d.line([((wx-34))*SS,(wy-34)*SS,((wx+20))*SS,(wy+10)*SS],fill=RED,width=8*SS)
    d.text((240*SS,375*SS),"9:41",font=font(36,SS),fill=INK)
    # video area
    vx0,vy0,vx1,vy1=220,470,860,830
    d.rectangle([vx0*SS,vy0*SS,vx1*SS,vy1*SS],fill=(120,190,255))
    d.rectangle([vx0*SS,(vy1-90)*SS,vx1*SS,vy1*SS],fill=(110,200,110))
    frz = state!="ok"
    tt= min(t,0.85) if frz else t
    bx=vx0+80+((tt*240)%480); by=vy1-90-abs(math.sin(tt*5))*170
    d.ellipse([(bx-34)*SS,(by-68)*SS,(bx+34)*SS,by*SS],fill=(255,120,60),outline=INK,width=4*SS)
    # progress
    d.rectangle([vx0*SS,(vy1+20)*SS,vx1*SS,(vy1+30)*SS],fill=(220,220,225))
    d.rectangle([vx0*SS,(vy1+20)*SS,(vx0+180+(0 if frz else (t%10)*8))*SS,(vy1+30)*SS],fill=RED)
    d.text((vx0*SS,(vy1+60)*SS),"Funniest ball bounces 2026",font=font(36,SS),fill=INK)
    d.text((vx0*SS,(vy1+110)*SS),"12M views",font=font(28,SS),fill=(130,130,140))
    if frz:
        d.rectangle([vx0*SS,vy0*SS,vx1*SS,vy1*SS],fill=None)
        cx,cy=(vx0+vx1)/2,(vy0+vy1)/2
        ov=Image.new("RGBA",(W*SS,H*SS),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.rectangle([vx0*SS,vy0*SS,vx1*SS,vy1*SS],fill=(0,0,0,110))
        return_ov=ov
        for j in range(8):
            a=j*math.tau/8+t*6; r=50
            g=int(255*(0.3+0.7*j/8))
            od.ellipse([(cx+math.cos(a)*r-10)*SS,(cy+math.sin(a)*r-10)*SS,(cx+math.cos(a)*r+10)*SS,(cy+math.sin(a)*r+10)*SS],fill=(255,255,255,g))
        if state=="nocon":
            od.rounded_rectangle([240*SS,1080*SS,840*SS,1260*SS],radius=30*SS,fill=(255,235,235,255),outline=(230,60,50,255),width=5*SS)
            od.text((540*SS,1140*SS),"No connection",font=font(50,SS),fill=(200,40,30,255),anchor="mm")
            od.text((540*SS,1205*SS),"Check your Wi-Fi",font=font(32,SS),fill=(120,60,60,255),anchor="mm")
        return ov
    return None
def finger(d,x,y,press):
    # stick arm from bottom to fingertip
    d.line([(W+80)*SS,(y+260)*SS,(x+160)*SS,(y+120)*SS],fill=INK,width=32*SS)
    d.line([(x+160)*SS,(y+120)*SS,x*SS,(y+10)*SS],fill=INK,width=28*SS)
    r=34 if not press else 30
    d.ellipse([(x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS],fill=INK)
SUBS=[(1.85,2.9,"Wait... WHAT?"),(5.0,6.7,"Come on.\nDon't do this to me."),(9.9,11.6,"(stay calm... stay calm...)"),(13.45,15.0,"ARE YOU SERIOUS?!"),(20.95,22.0,"Never mind.")]
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            big="SERIOUS" in txt
            sz=96 if big else 64
            if big:  # pop scale
                sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1610*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor="mm",align="center",stroke_width=int(8*SS),stroke_fill=INK,spacing=10*SS)
def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    im=Image.new("RGB",(W*SS,H*SS)); d=ImageDraw.Draw(im)
    # ---------- inserts ----------
    if 3.0<=t<4.6 or 23.0<=t<23.6 or 0.0<=t<0 :
        st="nocon" if (t>=3.5 or t>=23.0) else "frozen"
        if 23.0<=t: st="nocon"
        ov=phone_screen(d,t-3.0+0.9 if t<23 else 1.0,st)
        if ov: im.paste(ov,(0,0),ov); d=ImageDraw.Draw(im)
        if t<4.6:
            taps=[3.35,3.75,4.0,4.2,4.35]
            press=any(a<=t<a+0.08 for a in taps)
            fx=560+math.sin(t*3)*30; fy=700+(10 if press else 60)
            if t>=3.2: finger(d,fx,fy,press)
            for a in taps:
                if a<=t<a+0.3:
                    u=(t-a)/0.3; r=20+60*u
                    d.ellipse([(fx-r)*SS,(fy-10-r)*SS,(fx+r)*SS,(fy-10+r)*SS],outline=(140,140,150),width=int(5*(1-u)*SS)+1)
        subs(d,t); return im.resize((W,H),Image.LANCZOS)
    if 11.9<=t<12.55:
        d.rectangle([0,0,W*SS,H*SS],fill=(244,232,214))
        Zr=6.0
        d.rectangle([0,1250*SS,W*SS,H*SS],fill=(150,100,60))
        lights=router_lights(t)
        router_draw(d,540,1250,Zr,lights,t)
        if t>=12.2:
            u=(t-12.2)/0.35
            for j in range(8):
                a=j*math.tau/8; r1=330+40*u; r2=380+60*u
                d.line([((540+math.cos(a)*r1))*SS,((1110+math.sin(a)*r1*0.5))*SS,((540+math.cos(a)*r2))*SS,((1110+math.sin(a)*r2*0.5))*SS],fill=RED,width=10*SS)
        return im.resize((W,H),Image.LANCZOS)
    # ---------- procedural ----------
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*2.5
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    for bt in (0.5,6.3,9.0,19.8,22.6):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=0.1
    if t<0.78:
        b=abs(math.sin(t*16)); pose['lean']+=b*4; fc['mo']=0.2+0.4*b if t>0.1 else fc['mo']
    if 1.0<=t<1.45: fc["eo"]=1.0
    if 1.0<=t<1.25: F["h"]*=1+0.5*math.sin((t-1.0)/0.25*math.pi)   # single flicker
    if 4.6<=t<7.0:
        fc["byR"]-=4*abs(math.sin(t*36))*(1 if int(t*5)%3 else 0)
        if pose["ha"][0][0]>0: pose["ha"][0]=(pose["ha"][0][0],pose["ha"][0][1]+ (8 if int(t*8)%2 else 0))
    if 7.45<=t<8.45:   # walk
        ph=(t-7.45)*11
        for i,sg in ((0,1),(1,-1)):
            k_=pose["kn"][i]; f_=pose["ft"][i]
            pose["kn"][i]=(k_[0]+sg*22*math.sin(ph),k_[1]-max(0,sg*math.sin(ph))*22)
            pose["ft"][i]=(f_[0]+sg*40*math.sin(ph),f_[1]-max(0,sg*math.sin(ph))*30)
        pose["el"][0]=(pose["el"][0][0]-18*math.sin(ph),pose["el"][0][1])
        pose["lean"]+=6
    tremble=0
    if 8.95<=t<11.9: tremble=1.0+2*(t-8.95)/3
    if 10.45<=t<11.9:
        fc["byR"]-=5*abs(math.sin(t*40)); fc["byL"]-=2*abs(math.sin(t*33))
    if 12.85<=t<13.4: fc["byR"]-=9*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47)); tremble=3.5
    shake=0
    if 13.4<=t<16.5:
        pose=copy.deepcopy(POSES["stompR" if int((t-13.4)/0.17)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=15*(1-0.5*(t-13.4)/3.1); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-13.4)/0.25))
        fc["mo"]=0.75+0.25*math.sin(t*30)
    if 17.7<=t<18.75: tremble=3; shake=4
    if 23.75<=t<24.6:
        fc["byR"]-=6*abs(math.sin(t*44))*min(1,(t-23.9)/0.3) if t>23.9 else 0
    # lip sync
    sp=speaking(t)
    if sp:
        e=min(1,env(t)*7)
        if sp=="serious": fc["mo"]=0.5+0.5*e; fc["mw"]=32; fc["teeth"]=1
        elif sp=="calm": fc["mo"]=0.15+0.35*e if e>0.05 else fc["mo"]; fc["mw"]=9
        else: fc["mo"]=0.12+0.6*e if e>0.05 else 0.05; fc["mw"]=max(fc["mw"],12) if sp!="ww" else 12
    # ---------- camera ----------
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    ox=540+math.sin(t*71)*shake+math.sin(t*53)*shake*0.6; oy=960+math.cos(t*67)*shake
    def S2(wx,wy): return (ox+(wx-cxw)*Z, oy+(wy-cyw)*Z)
    def W2(sx,sy): return ((sx-ox)/Z+cxw,(sy-oy)/Z+cyw)
    if 13.4<=t<18.75:
        d.rectangle([0,0,W*SS,H*SS],fill=(255,214,170))
        cx_,cy_=S2(s["x"],-560)
        for j in range(28):
            a=j*math.tau/28+t*0.6
            pts=[(cx_+math.cos(a)*250,cy_+math.sin(a)*250),(cx_+math.cos(a+0.05)*2600,cy_+math.sin(a+0.05)*2600),(cx_+math.cos(a-0.05)*2600,cy_+math.sin(a-0.05)*2600)]
            d.polygon([(x*SS,y*SS) for x,y in pts],fill=(255,186,120))
        fx_,fy_=S2(0,0)
        d.rectangle([0,fy_*SS,W*SS,H*SS],fill=(196,150,108)); d.line([(0,fy_*SS),(W*SS,fy_*SS)],fill=INK,width=int(4*Z*SS))
        a=S2(250,-232); b=S2(410,-210); d.rounded_rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],radius=6,fill=(150,100,60),outline=INK,width=int(5*Z*SS))
        for lx_ in (270,370):
            a=S2(lx_,-210); b=S2(lx_+20,0); d.rectangle([a[0]*SS,a[1]*SS,b[0]*SS,b[1]*SS],fill=(150,100,60),outline=INK,width=int(4*Z*SS))
    else:
        room(d,S2,Z,t)
    # phone on floor
    PH_FLOOR=(140,-6)
    if 13.4<=t<22.35:
        u=min(1,(t-13.4)/0.45); hx0,hy0=200+40,-640
        wx=lerp(hx0,PH_FLOOR[0],u); wy=lerp(hy0,PH_FLOOR[1],u*u)-math.sin(u*math.pi)*120
        x,y=S2(wx,wy)
        if u<1: phone_back(d,x,y+24*Z,Z)
        else:
            w,h=48*Z,14*Z
            glow= t>=18.5
            if glow:
                rr=(60+10*math.sin(t*8))*Z
                d.ellipse([(x-rr)*SS,(y-rr*0.5)*SS,(x+rr)*SS,(y+rr*0.5)*SS],fill=(200,236,255))
            d.rounded_rectangle([(x-w/2)*SS,(y-h/2)*SS,(x+w/2)*SS,(y+h/2)*SS],radius=int(4*Z*SS),fill=(44,46,58),outline=INK,width=int(3*Z*SS))
            if 18.5<=t<20.5:
                bx,by=x,y-70*Z-(t-18.5)*10*Z
                d.rounded_rectangle([(bx-45*Z)*SS,(by-40*Z)*SS,(bx+45*Z)*SS,(by+25*Z)*SS],radius=int(14*Z*SS),fill=WHITE,outline=INK,width=int(3*Z*SS))
                for j,r in enumerate((26,17,8)):
                    d.arc([(bx-r*Z)*SS,(by+8*Z-r*Z)*SS,(bx+r*Z)*SS,(by+8*Z+r*Z)*SS],225,315,fill=(40,170,70),width=int(5*Z*SS))
    # router (on table or carried)
    rl=router_lights(t)
    gx,gy=S2(s["x"]+math.sin(t*90)*tremble,s["gy"])
    # character
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    rt=S2(*ROUTER)
    if s["carry"]>0.01:
        mx=(hands[0][0]+hands[1][0])/2; my=(hands[0][1]+hands[1][1])/2+20*Z
        rx,ry=lerp(rt[0],mx,s["carry"]),lerp(rt[1],my,s["carry"])
    else: rx,ry=rt
    router_draw(d,rx,ry,Z,rl,t)
    if s["carry"]>0.5:
        for h_ in hands: d.ellipse([(h_[0]-15*Z)*SS,(h_[1]-15*Z)*SS,(h_[0]+15*Z)*SS,(h_[1]+15*Z)*SS],fill=INK)
    # phone in hand
    if t<13.4 or t>=22.35:
        hx_,hy_=hands[1]; phone_back(d,hx_,hy_+10*Z,Z)
        if t<0.85 or t>=22.6 and t<23.0:
            pass
    # cut to black at end
    if t>=24.62:
        d.rectangle([0,0,W*SS,H*SS],fill=(0,0,0))
    subs(d,t)
    return im.resize((W,H),Image.LANCZOS)
if __name__=="__main__":
    if sys.argv[1]=="frames":
        ts=[float(x) for x in sys.argv[2:]]
        ims=[render(t).resize((270,480)) for t in ts]
        sh=Image.new("RGB",(270*len(ims),480)); [sh.paste(im,(i*270,0)) for i,im in enumerate(ims)]; sh.save("/tmp/sheet.png")
    else:
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p","ep01_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
