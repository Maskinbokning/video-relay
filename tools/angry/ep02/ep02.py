import sys, json
sys.path.insert(0,'/home/claude/angry')
from perf import *
VJ=json.load(open('voice.json')); ENV=VJ['env']; SEGS=VJ['segs']
SUBS=[(a-0.05,min(b+0.4,(SEGS[i+1][1]-0.06) if i+1<len(SEGS) else b+0.6),txt) for i,(k,a,b,txt) in enumerate(SEGS)]
def speaking(t):
    for k,a,b,txt in SEGS:
        if a-0.04<=t<b+0.04: return k
def envf(t):
    i=int(t*30); return ENV[i] if 0<=i<len(ENV) else 0
def subs(d,t):
    for a,b,txt in SUBS:
        if a<=t<b:
            big='WHY' in txt; sz=96 if big else 66
            if big: sz=int(sz*(1+0.25*max(0,1-(t-a)/0.2)))
            d.multiline_text((540*SS,1600*SS),txt,font=font(sz,SS),fill=(255,230,60) if big else WHITE,anchor='mm',align='center',stroke_width=int(8*SS),stroke_fill=INK)

F0=STATES
POSES.update({
 "lick":   dict(lean=0, el=[(-58,-335),(88,-375)], ha=[(-70,-255),(86,-430)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "holdout":dict(lean=-16,el=[(-60,-335),(110,-410)], ha=[(-72,-258),(195,-425)], kn=[(-42,-125),(34,-125)], ft=[(-64,0),(54,0)],point=0,cross=0),
 "crouchc":dict(lean=-10,el=[(-92,-330),(110,-380)], ha=[(-66,-262),(190,-400)], kn=[(-78,-112),(78,-112)], ft=[(-100,0),(100,0)],point=0,cross=0),
 "pinch":  dict(lean=0, el=[(-82,-520),(70,-345)], ha=[(-12,-612),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "hold":   dict(lean=0, el=[(-58,-335),(70,-345)], ha=[(-70,-255),(95,-300)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
 "toss":   dict(lean=6, el=[(-58,-335),(40,-505)], ha=[(-70,-255),(-40,-575)], kn=[(-38,-125),(38,-125)], ft=[(-58,0),(58,0)],point=0,cross=0),
})
def fs(name,**kw): f=dict(F0[name]); f.update(kw); return f
def face(**kw): f=dict(FACE0); f.update(kw); return f
BASE=dict(pose=copy.deepcopy(POSES["lick"]),F=fs("calm"),face=face(mc=0.5,mo=0.3,lick=1),zoom=3.1,cx=20,cy=-470,sq=1.0,fill=WHITE)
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
key(0); key(0.82)
key(0.95,fc=dict(lick=0,mo=0.15,mc=0,lx=4,ly=-5))
key(1.12,fc=dict(ly=7,lx=5,scl=0.6,pr=4,mo=0.4,mw=9,bR=-0.5,bL=-0.5),zoom=2.3,cy=-330,cx=0)
key(1.6)
key(1.78,zoom=3.3,cy=-490,fc=dict(scl=0,pr=6,lx=0,ly=0,mo=0,mc=-0.1,mt=0.6,mw=13,bR=0.5,bL=0.1),F="annoyed")
key(2.35)
key(2.55,zoom=2.7,cy=-400,sq=1.05,fc=dict(closed=1,mt=0,bR=0,bL=0,mc=0.1),F=fs("annoyed",h=55))
key(2.95,sq=0.98,fc=dict(mo=0.25,mw=7))
key(3.15,sq=1.0,fc=dict(closed=0,mo=0,mw=16,mc=0.9),F=fs("calm",flick=0.3))
key(3.4,fc=dict(lick=1,mo=0.3,mc=0.4,mw=13,lx=3))
key(3.75,fc=dict(lick=0,mo=0,mc=0,lx=5,ly=3,bR=0.6,bL=0.2),F=fs("annoyed",h=72,heat=0.4),zoom=2.9,cy=-470)
key(4.15,fc=dict(ly=-8,lx=0,scl=0.5,pr=4,mo=0.2,bR=-0.5,bL=-0.5))
key(4.4,fc=dict(ly=2,lx=6,scl=0.7))
key(4.6,pose="holdout",fc=dict(mo=0.5,teeth=1,mw=16,scl=0.8,bR=-0.7,bL=-0.7),F="angry",cx=40)
key(5.0,fc=dict(mo=0,teeth=0,mc=-0.3,mw=10,scl=0.8,pr=3.5,lx=7,ly=1),F=fs("angry",h=85),zoom=3.0,cy=-460,cx=90)
key(5.95,zoom=3.25,cy=-470,cx=95)
key(6.1); key(6.17,fc=dict(mc=0.5,mw=13,scl=0.4))
key(6.27,fc=dict(mc=0,mo=0.45,mw=9,scl=1.0,pr=3,ly=6,bR=-1.0,bL=-1.0))
key(6.42)
key(6.58,pose="crouchc",sq=0.86,fc=dict(scl=0,pr=5,ly=0,lx=0,bR=1.5,bL=1.5,bw=12,teeth=1,mo=0,mw=24,mt=0.2),F=fs("angry",h=42,w=24,heat=1.0),zoom=3.0,cy=-450,cx=30)
key(6.72,pose="stompR",sq=1.15,fc=dict(mo=1.0,mw=32,teeth=1,tongue=1,pr=4,bw=14,bR=1.6,bL=1.6,vein=1),F=fs("furious",h=190,w=52),fill=(255,196,186),zoom=2.0,cy=-390,cx=0)
key(7.85,sq=1.0)
key(7.88,pose="hold",sq=1.0,face=face(closed=1,mc=0.85,mw=12),F=fs("furious",h=170,flick=0.2,spark=0),fill=WHITE,zoom=2.4,cy=-360)
key(8.1)
key(8.35,pose="pinch")
key(8.6,F=fs("calm",flick=0.05,h=40))
key(8.9,pose="hold")
key(9.15,fc=dict(closed=0,eo=1,mc=0.3,lx=6,ly=4))
key(9.4,pose="toss",fc=dict(mc=0.6,lx=0,ly=0))
key(9.65,pose="stand")
key(9.95,fc=dict(ly=-8,mc=0,scl=0.4,pr=5))
key(10.45)
key(10.55,sq=0.9,fc=dict(eo=0.15,scl=0),F=fs("exhausted",h=4,w=6,smoke=1))
key(10.8,sq=1.0,fc=dict(eo=0.55,ly=0,mc=0,mt=0.35,bR=0.2,bL=0.0),zoom=3.0,cy=-500)
key(11.9)
key(12.05,fc=dict(bR=0.9,bL=0.3,mt=0.6))
key(12.3,fc=dict(eo=1,teeth=1,mw=18,bR=1.2,bL=0.6),F=fs("angry",h=100))
key(13.2)
DUR=13.2
def at(t):
    for i in range(len(KEYS)-1):
        t0,a=KEYS[i]; t1,b=KEYS[i+1]
        if t0<=t<t1: return interp(a,b,sm((t-t0)/(t1-t0)))
    return copy.deepcopy(KEYS[-1][1])
PINK=(255,150,185); MINT=(150,228,196); CONE=(226,172,98); CHAR=(46,40,38)
def scoop(d,x,y,r,col,squash=1.0):
    d.ellipse([(x-r)*SS,(y-r*squash)*SS,(x+r)*SS,(y+r*squash)*SS],fill=col,outline=INK,width=int(max(2,r*0.16)*SS))
    # wavy bottom rim
    for j in range(4):
        bx=x-r*0.75+j*r*0.5
        d.ellipse([(bx-r*0.28)*SS,(y+r*squash*0.55)*SS,(bx+r*0.28)*SS,(y+r*squash*0.95)*SS],fill=col)
    d.ellipse([(x-r*0.45)*SS,(y-r*0.6*squash)*SS,(x-r*0.1)*SS,(y-r*0.3*squash)*SS],fill=(255,255,255))
def cone(d,x,y,Z,col):
    top=y-100*Z; w=32*Z
    pts=[(x,y),(x-w,top),(x+w,top)]
    d.polygon([(a*SS,b*SS) for a,b in pts],fill=col,outline=INK,width=int(3*Z*SS))
    if col!=CHAR:
        for j in range(1,4):
            u=j/4
            d.line([((x-w*u)*SS,(y-(y-top)*u)*SS),((x+w*(u*0.4))*SS,(top+ (y-top)*0)*SS)],fill=(190,130,70),width=int(1.5*Z*SS))
    return top
def render(t):
    s=at(t); fc=s["face"]; F=dict(s["F"]); pose=copy.deepcopy(s["pose"])
    Z=s["zoom"]; cxw,cyw=s["cx"],s["cy"]
    breath=math.sin(t*2.4); pose["lean"]+=math.sin(t*1.3)*3
    pose["el"]=[(x,y+breath*3) for x,y in pose["el"]]; pose["ha"]=[(x,y+breath*3) for x,y in pose["ha"]]
    if t<0.85 or 3.4<=t<3.7:  # licking bob
        b=math.sin(t*14)*6; pose["lean"]+=b*0.5; fc["lick"]=1 if math.sin(t*14)>-0.3 else 0
    for bt in (0.45,2.25,5.2,9.75,11.2):
        if bt<=t<bt+0.12 and fc["closed"]<0.5: fc["eo"]=0.1
    if 1.78<=t<2.5: fc["byR"]-=5*abs(math.sin(t*38))*(1 if int(t*6)%3 else 0)
    if 3.75<=t<6.27: fc["byR"]-=(3+4*(t-3.75)/2.5)*abs(math.sin(t*40))
    if 6.42<=t<6.72: fc["byR"]-=10*abs(math.sin(t*55)); fc["byL"]-=5*abs(math.sin(t*47))
    if 12.05<=t: fc["byR"]-=7*abs(math.sin(t*45))
    tremble=0
    if 5.0<=t<6.27: tremble=1.2
    if 6.42<=t<6.72: tremble=4
    shake=0
    if 6.72<=t<7.88:
        pose=copy.deepcopy(POSES["stompR" if int((t-6.72)/0.16)%2==0 else "stompL"]); pose["lean"]+=math.sin(t*20)*6
        shake=16*(1-0.4*(t-6.72)/1.2); s["sq"]=1.0+0.07*math.sin(t*36)+0.12*(1-min(1,(t-6.72)/0.25))
        fc["mo"]=0.85+0.15*math.sin(t*30)
    sp=speaking(t)
    if sp:
        e=min(1,envf(t)*7); fc['lick']=0
        if sp=='why': fc['mo']=0.5+0.5*e; fc['mw']=32; fc['teeth']=1
        else: fc['mo']=0.12+0.55*e if e>0.05 else 0.05; fc['mw']=max(fc['mw'],12)
    if 12.3<=t<12.6: F["h"]*=1+0.6*math.sin((t-12.3)/0.3*math.pi)
    ox=540+math.sin(t*71)*shake+math.sin(t*53)*shake*0.6; oy=960+math.cos(t*67)*shake
    def S2(wx,wy): return (ox+(wx-cxw)*Z, oy+(wy-cyw)*Z)
    def W2(sx,sy): return ((sx-ox)/Z+cxw,(sy-oy)/Z+cyw)
    im=Image.new("RGB",(W*SS,H*SS)); d=ImageDraw.Draw(im)
    if 6.72<=t<7.88:
        d.rectangle([0,0,W*SS,H*SS],fill=(255,214,170))
        cx_,cy_=S2(0,-560)
        for j in range(28):
            a=j*math.tau/28+t*0.6
            pts=[(cx_+math.cos(a)*250,cy_+math.sin(a)*250),(cx_+math.cos(a+0.05)*2400,cy_+math.sin(a+0.05)*2400),(cx_+math.cos(a-0.05)*2400,cy_+math.sin(a-0.05)*2400)]
            d.polygon([(x*SS,y*SS) for x,y in pts],fill=(255,186,120))
    else:
        for yy in range(0,H,8):
            u=yy/H; c=lc((120,196,250),(214,238,255),u)
            d.rectangle([0,yy*SS,W*SS,(yy+8)*SS],fill=c)
        sx_,sy_=S2(-260,-820)
        for j in range(12):
            a=j*math.tau/12+t*0.4
            d.line([((sx_+math.cos(a)*70*Z/2.4))*SS,((sy_+math.sin(a)*70*Z/2.4))*SS,((sx_+math.cos(a)*105*Z/2.4))*SS,((sy_+math.sin(a)*105*Z/2.4))*SS],fill=(255,206,60),width=int(8*SS))
        r=55*Z/2.4; d.ellipse([(sx_-r)*SS,(sy_-r)*SS,(sx_+r)*SS,(sy_+r)*SS],fill=(255,214,70),outline=(240,170,40),width=int(5*SS))
        for (wx,wy,ww) in ((280,-760,70),(-120,-950,55)):
            bx,by=S2(wx+math.sin(t*0.3)*10,wy); ww*=Z/2.4
            for dx,dy,rr in ((-ww,0,ww*0.6),(0,-ww*0.3,ww*0.8),(ww,0,ww*0.6)):
                d.ellipse([(bx+dx-rr)*SS,(by+dy-rr)*SS,(bx+dx+rr)*SS,(by+dy+rr)*SS],fill=WHITE)
    fy=S2(0,0)[1]+16*Z
    if fy<H:
        d.rectangle([0,fy*SS,W*SS,H*SS],fill=(126,200,100)); d.line([(0,fy*SS),(W*SS,fy*SS)],fill=(70,140,60),width=int(6*SS))
    # floor splats
    splat=[]
    if 1.3<=t<6.78: splat.append((95,PINK))
    if 6.45<=t: splat.append((165,MINT))
    for wx,col in splat:
        x,y=S2(wx,-4); rr=32*Z
        d.ellipse([(x-rr*1.4)*SS,(y-rr*0.45)*SS,(x+rr*1.4)*SS,(y+rr*0.45)*SS],fill=col,outline=INK,width=int(3*Z*SS))
        for j in (-1,1): d.ellipse([(x+j*rr*1.7-rr*0.25)*SS,(y-rr*0.2)*SS,(x+j*rr*1.7+rr*0.25)*SS,(y+rr*0.2)*SS],fill=col)
    # character
    gx,gy=S2(math.sin(t*90)*tremble,0)
    hx,hy,hr,hands=char2(d,gx,gy,Z,pose,F,fc,t,s["sq"],s["fill"])
    hand=hands[1]
    # cone + scoops
    if t<9.5:
        ccol=CONE if t<6.75 else lc(CONE,CHAR,sm((t-6.75)/0.5))
        if t<9.4: cx_,cy_=hand
        else:
            u=(t-9.4)/0.1; cx_,cy_=hand[0]+u*-60*Z,hand[1]-u*80*Z
        if t<9.5 and not (9.4<=t):
            top=cone(d,cx_,cy_,Z,ccol)
            d.ellipse([(cx_-15*Z)*SS,(cy_-15*Z)*SS,(cx_+15*Z)*SS,(cy_+15*Z)*SS],fill=INK)
            if t>=6.9:
                for j in range(3):
                    u=((t*0.8+j*0.33)%1); g=int(150+90*u)
                    sx2=cx_+math.sin(t*3+j)*10*Z; sy2=top-u*90*Z; rr=(6+10*u)*Z
                    d.ellipse([(sx2-rr)*SS,(sy2-rr)*SS,(sx2+rr)*SS,(sy2+rr)*SS],fill=(g,g,g))
            # mint
            melt=0 if t<3.6 else min(1,(t-3.6)/2.6)
            mr=34*Z*(1-0.25*melt)
            if t<6.2:
                sl=0
                for t0,t1,a0,a1 in ((5.0,5.4,0,7),(5.4,5.6,7,7),(5.6,5.95,7,15),(5.95,6.2,15,17)):
                    if t0<=t<t1: sl=lerp(a0,a1,sm((t-t0)/(t1-t0)))
                mx,my=cx_+sl*Z,top-mr*0.55+abs(sl)*0.3*Z
                if melt>0:
                    for j,(dx,ln_) in enumerate(((-0.6,0.5),(0.2,0.9),(0.7,0.35))):
                        L=ln_*melt*70*Z
                        d.rounded_rectangle([(mx+dx*mr-4*Z)*SS,(my)*SS,(mx+dx*mr+4*Z)*SS,(my+mr*0.6+L)*SS],radius=int(4*Z*SS),fill=MINT,outline=INK,width=int(2*SS))
                        d.ellipse([(mx+dx*mr-6*Z)*SS,(my+mr*0.6+L-6*Z)*SS,(mx+dx*mr+6*Z)*SS,(my+mr*0.6+L+6*Z)*SS],fill=MINT,outline=INK,width=int(2*SS))
                scoop(d,mx,my,mr,MINT)
                if 3.6<=t<6.2:
                    for j in range(3):
                        u=((t*1.3+j*0.33)%1); xx=mx+(j-1)*mr*0.6; yy=my-mr-u*50*Z
                        pts=[(xx+math.sin(u*9+j+q*0.8)*5*Z, yy-q*6*Z) for q in range(6)]
                        d.line([(a*SS,b*SS) for a,b in pts],fill=(255,140,40),width=int(3*Z*SS),joint="curve")
            elif t<6.45:
                u=(t-6.2)/0.25; sx3,sy3=S2(*W2(cx_+17*Z,top-mr*0.5)); wx,wy=W2(cx_+17*Z,top)
                x,y=S2(lerp(wx,165,u),lerp(wy,-10,u*u)); scoop(d,x,y,mr,MINT)
            # pink on top
            if t<0.9:
                wob=math.sin(t*10)*4*Z*(0.3+t)
                scoop(d,cx_+wob,top-mr*1.25-20*Z,32*Z,PINK)
    if 0.9<=t<1.3:
        u=(t-0.9)/0.4; wx,wy=W2(*hands[1]) if True else (0,0)
        x,y=S2(lerp(wx+5,95,u),lerp(wy-140,-10,u*u)); scoop(d,x,y,32*Z,PINK)
    if 6.78<=t<7.2:
        u=(t-6.78)/0.42; x,y=S2(95,lerp(-20,-1600,1-(1-u)**2)); scoop(d,x,y,32*Z,PINK)
        # little "boing" lines
    if 9.95<=t<10.55:
        u=(t-9.95)/0.6; hw=W2(hx,hy-hr)
        x,y=S2(lerp(hw[0]+30,hw[0],u),lerp(-1500,hw[1]-16,u*u)); scoop(d,x,y,32*Z,PINK)
        # whistle lines
        for j in range(3): d.line([((x-10*Z+j*10*Z))*SS,(y-30*Z-j*4*Z)*SS,((x-10*Z+j*10*Z))*SS,(y-70*Z-j*4*Z)*SS],fill=(255,255,255),width=int(3*SS))
    if t>=10.55:
        pop=0
        if t>=12.3: pop=-90*Z*math.sin(min(1,(t-12.3)/0.45)*math.pi*0.5)
        x,y=hx,hy-hr-12*Z+pop
        sq=0.75 if t<10.7 else 0.88
        # drips on face
        if pop>-5:
            for dx,L in ((-0.7,0.35),(0.45,0.55),(0.85,0.25)):
                LL=min(1,(t-10.55)/1.2)*L*hr
                d.rounded_rectangle([(hx+dx*hr*0.8-5*Z)*SS,(hy-hr*0.8)*SS,(hx+dx*hr*0.8+5*Z)*SS,(hy-hr*0.8+LL+8*Z)*SS],radius=int(5*Z*SS),fill=PINK,outline=INK,width=int(2*SS))
        scoop(d,x,y,34*Z,PINK,sq)
        if t>=12.3:
            Fx=dict(F); flame(d,hx-3*Z,hy-hr-10*Z,Fx,t,Z,SS)
        if 10.55<=t<11.3:
            u=(t-10.55)/0.75
            for j in range(4):
                rr=(5+12*u)*Z; px=x+(j-1.5)*26*Z; py=y-30*Z-u*80*Z
                d.ellipse([(px-rr)*SS,(py-rr)*SS,(px+rr)*SS,(py+rr)*SS],fill=(240,240,240))
    if 8.1<=t<8.9:   # hand over flame for pinch
        x,y=hands[0]; d.ellipse([(x-15*Z)*SS,(y-15*Z)*SS,(x+15*Z)*SS,(y+15*Z)*SS],fill=INK)
    if 9.4<=t<10.2:  # thrown cone flying
        u=(t-9.4)/0.8; x,y=S2(lerp(-30,-700,u),lerp(-600,-1100,u)-300*math.sin(u*math.pi))
        cone(d,x,y,Z*0.8,CHAR)
    subs(d,t)
    return im.resize((W,H),Image.LANCZOS)
if __name__=="__main__":
    if sys.argv[1]=="frames":
        ts=[float(x) for x in sys.argv[2:]]
        ims=[render(t).resize((270,480)) for t in ts]
        sh=Image.new("RGB",(270*len(ims),480)); [sh.paste(im,(i*270,0)) for i,im in enumerate(ims)]; sh.save("/tmp/sheet.png")
    else:
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","ep02_v.mp4"],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): ff.stdin.write(render(n/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print("video ok")
