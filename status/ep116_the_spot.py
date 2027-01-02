"""Stick Life Daily – Episode 116: 'Tripping on NOTHING' (2 jan 2027).
Alla har snubblat på ingenting och sedan stirrat på golvet. Här eskalerar det: kon → avspärrning → nyhetsteam → reportern snubblar.
  0.0-0.7  FRAME 0: Stick mitt i ett snubbel på ett helt tomt golv, armarna snurrar.
  0.7-1.6  vänder sig om, stirrar på golvet, pekar. Zoom på den tomma fläcken.
  1.6-2.4  KLIPP: en orange kon på fläcken.
  2.4-3.2  KLIPP: polistejp runt fläcken + skylt.
  3.2-5.0  KLIPP: nyhetsteam. 'BREAKING: THE SPOT'. Reportern: 'It's just a flat floor…' och kliver över tejpen
  5.0-5.6  …och snubblar STORT. Mikrofonen flyger.
  5.6-7.6  Stick med armarna i kors: 'Told you.' + delningstext.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, room, walk_to, stars, speed
from rig import Pose, Char, soft_shadow
from stick import title_band

DUR = 7.6
LOOP = DUR
TITLE = "Tripping on NOTHING"
WHITE = (255, 255, 255); YEL = (255, 214, 60); RED = (220, 50, 50); ORANGE = (250, 130, 40)
ST = stick(K * 1.25)
REP = Char("Reporter", K * 1.2, shirt=(200, 50, 60), shirt_dark=(160, 36, 46), pants=(40, 40, 56), shoes=(30, 30, 40),
           hair="bun", hair_col=(230, 190, 90), extra=dict(skirt=(40, 40, 56)))
CAM = Char("Camera", K * 1.25, shirt=(90, 96, 110), shirt_dark=(70, 74, 86), pants=(60, 64, 80), shoes=(30, 30, 30), hair="tuft", hair_col=(60, 40, 30))
SPOT = 560
C1, C2, C3 = 1.6, 2.4, 3.2     # hard cuts

def lerp2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))

def deco(pen, im):
    # mall: shop windows + plant + bench
    for x0, col in ((60, (190, 220, 240)), (560, (240, 220, 190))):
        pen.rect(x0, 520, x0 + 420, GB - 80, col, r=10, w=7)
        pen.line([(x0 + 210, 520), (x0 + 210, GB - 80)], fill=(150, 150, 160), w=6)
        pen.rect(x0 + 40, 430, x0 + 380, 500, (70, 80, 120), r=10, w=5)
    txt(pen, 270, 438, "SHOES", 44, WHITE); txt(pen, 770, 438, "COFFEE", 44, WHITE)

BG = None
def bg():
    global BG
    if BG is None: BG = room(wall=((238, 236, 246), (214, 212, 226)), stripe=None, floor=(226, 222, 214), board=(206, 202, 194), tiles=True, decorate=deco)
    return BG

# ------------------------------------------------------------------ props
def cone(pen, x, y=GB, k=1.0):
    pen.poly([(x - 40 * k, y - 4), (x + 40 * k, y - 4), (x + 14 * k, y - 150 * k), (x - 14 * k, y - 150 * k)], ORANGE, w=5)
    pen.poly([(x - 30 * k, y - 50 * k), (x + 30 * k, y - 50 * k), (x + 24 * k, y - 80 * k), (x - 24 * k, y - 80 * k)], WHITE, w=0)
    pen.rect(x - 60 * k, y - 14, x + 60 * k, y + 6, ORANGE, r=4, w=5)

def tape(pen, t):
    for px in (SPOT - 230, SPOT + 230):
        pen.rect(px - 10, GB - 230, px + 10, GB, (60, 60, 70), w=4); pen.rect(px - 30, GB - 14, px + 30, GB + 4, (60, 60, 70), w=4)
    sag = 14 * math.sin(t * 3)
    pts = [(SPOT - 230 + i * 46, GB - 200 + 30 * math.sin(math.pi * i / 10) + sag * math.sin(math.pi * i / 10)) for i in range(11)]
    pen.line(pts, fill=OL, w=26); pen.line(pts, fill=(250, 220, 40), w=18)
    for i in range(0, 10, 2):
        x, y = pts[i]; pen.line([(x + 8, y - 6), (x + 26, y + 8)], fill=OL, w=8)
    # sign
    pen.line([(SPOT - 60, GB - 230), (SPOT - 40, GB - 330)], fill=(60, 60, 70), w=4); pen.line([(SPOT + 230, GB - 230), (SPOT + 180, GB - 330)], fill=(60, 60, 70), w=4)
    pen.rect(SPOT - 70, GB - 440, SPOT + 230, GB - 300, WHITE, r=10, w=6)
    txt(pen, SPOT + 80, GB - 434, "CAUTION", 50, RED); txt(pen, SPOT + 80, GB - 374, "THE SPOT", 46, OL)

def tv_camera(pen, x, y):
    pen.rect(x - 90, y - 60, x + 70, y + 40, (50, 52, 60), r=12, w=5)
    pen.circ(x + 90, y - 10, 38, (30, 30, 36), w=5); pen.circ(x + 90, y - 10, 18, (120, 160, 220), w=3)
    pen.circ(x - 60, y - 40, 10, RED, w=2)

def mic(pen, x, y, ang=0.0):
    dx, dy = math.sin(ang), -math.cos(ang)
    pen.line([(x, y), (x + dx * 60, y + dy * 60)], fill=(40, 40, 46), w=14)
    pen.circ(x + dx * 75, y + dy * 75, 22, (90, 90, 100), w=4)
    pen.rect(x + dx * 30 - 16, y + dy * 30 - 12, x + dx * 30 + 16, y + dy * 30 + 12, (40, 110, 200), r=4, w=3)

# ------------------------------------------------------------------ poses
def trip_pose(ch, x, face, u, big=False):
    """stumble: u 0..1. body pitches forward, arms windmill, back foot catches 'nothing'"""
    k = ch.k
    pitch = (36 if not big else 44) * math.sin(math.pi * min(1, u * 1.2))
    p = ch.standing(x, GB, face)
    p.lean = pitch
    p.hip = (x, GB - ch.stand_h + 10 + 30 * math.sin(math.pi * u))
    p.feet = [(x - face * 90 * k, GB - 60 * k * math.sin(math.pi * u)), (x + face * (40 + 60 * u) * k, GB)]
    sh = (x + face * math.sin(math.radians(pitch)) * ch.torso, p.hip[1] - math.cos(math.radians(pitch)) * ch.torso)
    a = u * 18
    p.hands = [(sh[0] + 130 * k * math.cos(a), sh[1] + 130 * k * math.sin(a)), (sh[0] + 130 * k * math.cos(a + 2.6), sh[1] + 130 * k * math.sin(a + 2.6))]
    p.expr, p.mouth_open = "scared", 1.0
    return p

def stick_pose(t):
    if t < 0.9:
        u = 0.2 + 0.8 * t / 0.9
        x = lerp(SPOT - 40, SPOT + 150, ease(t / 0.9)) + 18 * abs(math.sin(t * 14))
        p = trip_pose(ST, x, 1, u)
        p.hip = (p.hip[0], p.hip[1] - 30 * abs(math.sin(t * 14)))
        return p
    if t < C1:
        x = SPOT + 160
        p = ST.standing(x, GB, -1 if t > 1.0 else 1, expr="angry", look=-0.6)
        if t > 1.1:
            sh = (x - 4, GB - ST.stand_h - ST.torso + 14)
            p.hands = [(x + 20, GB - ST.stand_h + 50), (sh[0] - 120, sh[1] + 110)]          # points at the floor
        return p
    if t < C2:                                                       # places the cone, nods
        x = SPOT + 150
        p = ST.standing(x, GB, -1, expr="angry")
        p.lean = 20 * (1 - ease(seg(t, C1, C1 + 0.35)))
        p.head_tilt = 10 * math.sin(max(0, t - 2.0) * 12) if t > 2.0 else 0
        return p
    if t < C3:                                                       # arms crossed next to the tape
        x = SPOT + 330
        p = ST.standing(x, GB, -1, expr="angry")
        sh = (x - 4, GB - ST.stand_h - ST.torso + 14)
        p.hands = [(x - 40, sh[1] + 80), (x + 10, sh[1] + 70)]
        return p
    x = 250 if t >= 5.55 else 1250                                     # after the fall: on the left, 'Told you.'
    p = ST.standing(x, GB, 1, expr="happy" if t >= 5.7 else "neutral")
    sh = (x - 4, GB - ST.stand_h - ST.torso + 14)
    p.hands = [(x - 40, sh[1] + 80), (x + 10, sh[1] + 70)]
    if t >= 5.7: p.head_tilt = 8 * math.sin((t - 5.7) * 10)
    return p

def rep_pose(t):
    """reporter: talks in front of the tape, steps over it onto the spot, trips"""
    if t < 4.3:
        x = SPOT - 330
        p = REP.standing(x, GB, 1, expr="happy", mouth_open=0.5 * abs(math.sin(t * 9)))
        sh = (x + 4, GB - REP.stand_h - REP.torso + 14)
        p.hands = [(sh[0] + 60, sh[1] + 20), (sh[0] + 110 + 20 * math.sin(t * 4), sh[1] + 40)]
        return p, 0
    if t < 5.0:
        p = walk_to(REP, SPOT - 330, SPOT - 100, 4.3, 5.0, t, expr="happy", stride=110 * REP.k)
        if 4.45 < t < 4.75:                                           # high step over the tape, INTO the empty zone
            q = math.sin(math.pi * seg(t, 4.45, 4.75))
            p.feet = [p.feet[0], (p.feet[1][0], p.feet[1][1] - 140 * q)]
        sh = (p.hip[0] + 4, p.hip[1] - REP.torso + 14)
        p.hands = [(sh[0] + 60, sh[1] + 20), (sh[0] + 120, sh[1] + 50)]
        return p, 0
    u = seg(t, 5.0, 5.45)
    p = trip_pose(REP, SPOT - 100 + 40 * u, 1, min(1, u * 0.9), big=True)
    return p, 50 * ease(seg(t, 5.2, 5.5))

def cam_pose(t):
    x = 70
    p = CAM.standing(x, GB, 1, expr="neutral")
    sh = (x + 4, GB - CAM.stand_h - CAM.torso + 14)
    p.hands = [(sh[0] + 60, sh[1] - 10), (sh[0] + 90, sh[1] + 20)]
    return p, (sh[0] + 40, sh[1] - 40)

# ------------------------------------------------------------------ camera
def cam(t):
    if t < 0.95: return SPOT + 60, GB - 330, 1.8
    if t < C1:
        u = ease(seg(t, 0.9, 1.3)); return lerp(SPOT + 60, SPOT + 60, u), lerp(GB - 330, GB - 300, u), lerp(1.8, 1.95, u)   # zoom on the empty spot
    if t < C2: return SPOT + 60, GB - 300, 2.0
    if t < C3: return SPOT + 80, GB - 330, 1.75
    if t < 5.0: return 450, GB - 340, 1.55
    if t < 5.7:
        u = ease(seg(t, 5.05, 5.35)); return lerp(450, SPOT + 20, u), lerp(GB - 340, GB - 260, u), lerp(1.55, 1.85, u)    # punch in on the fall
    u = ease(seg(t, 5.65, 5.95)); return lerp(SPOT + 20, 470, u), lerp(GB - 260, GB - 300, u), lerp(1.85, 1.55, u)

def frame_core(t):
    im = bg().copy(); pen = Pen(im); pen._t = t
    if C1 <= t < C3:
        u = min(1, (t - C1) / 0.18)
        cone(pen, SPOT, GB - 500 * (1 - u * u) + (10 * math.sin((t - C1 - 0.18) * 40) * math.exp(-(t - C1 - 0.18) * 10) if u >= 1 else 0))
    if C2 <= t: tape(pen, t)
    if C3 <= t:                                                       # news crew
        cp, cam_at = cam_pose(t)
        soft_shadow(im, cp.hip[0], GB + 2, 60 * CAM.k, 90); pen = Pen(im); pen._t = t
        CAM.draw(pen, cp, t); tv_camera(pen, *cam_at)
        rp, rang = rep_pose(t)
        if rang == 0:
            soft_shadow(im, rp.hip[0], GB + 2, 60 * REP.k, 90); pen = Pen(im); pen._t = t
            ri = REP.draw(pen, rp, t)
            hx, hy = ri["hands"][1]
            mic(pen, hx, hy, 0.3)
        else:
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); lp = Pen(lay); lp._t = t
            ri = REP.draw(lp, rp, t)
            piv = (rp.feet[1][0], GB)
            lay = lay.rotate(-rang, resample=Image.BICUBIC, center=(piv[0] * S, piv[1] * S))
            im.paste(lay.convert("RGB"), (0, int(40 * S * seg(t, 5.3, 5.5))), lay.split()[3])
            pen = Pen(im); pen._t = t
            if t >= 5.5: stars(pen, piv[0] + REP.stand_h + REP.torso + 40, GB - 30, t, n=5, r=90)
        if 5.0 <= t < 5.3:
            fx = SPOT - 100 - 90 * REP.k
            for a_ in range(8):
                ar = a_ * math.pi / 4
                pen.line([(fx + math.cos(ar) * 30, GB - 20 + math.sin(ar) * 30), (fx + math.cos(ar) * 90, GB - 20 + math.sin(ar) * 90)], fill=YEL, w=10)
        # flying mic
        if t >= 5.05:
            u = min(1, (t - 5.05) / 0.6)
            x = lerp(SPOT - 60, SPOT + 200, u); y = lerp(GB - 330, GB - 20, u) - 300 * math.sin(math.pi * u)
            mic(pen, x, y, t * 14 if u < 1 else 1.7)
    p = stick_pose(t)
    soft_shadow(im, p.hip[0], GB + 2, 60 * ST.k, 90); pen = Pen(im); pen._t = t
    si = ST.draw(pen, p, t)
    if t < 0.9:
        hx, hy = si["head"]; speed(pen, hx, hy + 100, 1, n=4, length=140)
        if t < 0.35:
            fx, fy = si["feet"][0]
            for a in range(8):
                ar = a * math.pi / 4
                pen.line([(fx + math.cos(ar) * 30, fy + math.sin(ar) * 30), (fx + math.cos(ar) * 90, fy + math.sin(ar) * 90)], fill=YEL, w=10)
    if 0.9 <= t < C1:                                                 # highlight of the empty spot
        r = 80 + 10 * math.sin(t * 10)
        pen.ell(SPOT - r * 1.6, GB - r * 0.35, SPOT + r * 1.6, GB + r * 0.35, None, w=14)
        pen.ell(SPOT - r * 1.6, GB - r * 0.35, SPOT + r * 1.6, GB + r * 0.35, None, w=8, ) if False else None
        pen.d.ellipse([*pen.p(SPOT - r * 1.6 + 4, GB - r * 0.35 + 4), *pen.p(SPOT + r * 1.6 - 4, GB + r * 0.35 - 4)], outline=(250, 70, 60), width=int(8 * S))
    fx, fy, z = cam(t)
    sk = 8 if (5.45 <= t < 5.65) else 0
    return camera(im, z, fx, fy, sk)

def frame(t):
    img = frame_core(t)
    title_band(img, TITLE)
    pen = Pen(img)
    def T(y, s_, sz, col): txt(pen, W / 2 / S, y / S, s_, sz / S, col, outline=OL)
    if 1.0 <= t < C1: T(380, "What was THAT?!", 96, WHITE)
    if C3 <= t < 5.0:                                                 # lower-third banner
        d = pen.d
        d.rectangle([40, 1100, W - 40, 1240], fill=RED)
        txt(pen, W / 2 / S, 1118 / S, "BREAKING: THE SPOT", 84 / S, WHITE)
    if 3.5 <= t < 4.9: T(380, "“It's just a flat floor…”", 76, WHITE)
    if 5.05 <= t < 5.6: T(360, "TRIP!", 170, YEL)
    if 5.7 <= t < DUR: T(380, "“Told you.”", 120, YEL)
    if 6.1 <= t < DUR:
        T(1405, "Tag someone who", 66, WHITE)
        T(1490, "trips on NOTHING", 70, YEL)
    return img

def audio():
    m = Mix(DUR, seed=11601)
    m.add(0.05, m.tone(600, 0.6, 3, 300), 0.08)                          # whoa slide
    for k in range(4): m.add(0.1 + k * 0.13, m.lp(m.noise(0.05, 50), 0.5) * 3, 0.07)
    m.dun(1.0, 0.25)
    m.add(C1, m.lp(m.noise(0.2, 10), 0.5) * 2, 0.1); m.add(C1 + 0.1, m.tone(300, 0.15, 20), 0.12)     # cut + cone thunk
    m.add(C2, m.lp(m.noise(0.2, 10), 0.5) * 2, 0.1); m.add(C2 + 0.05, m.tone(1200, 0.3, 8, 900), 0.06)  # tape zip
    m.add(C3, m.lp(m.noise(0.2, 10), 0.5) * 2, 0.1)
    m.jingle(C3 + 0.05, notes=(523, 784, 659, 1046), step=0.09, v=0.12)     # news sting
    m.add(5.05, m.tone(600, 0.4, 3, 250), 0.1); m.thud(5.45, 0.6, 80)
    m.add(5.65, m.tone(900, 0.15, 20), 0.06)                                # mic clank
    m.jingle(5.75, notes=(659, 784, 988), step=0.08, v=0.1)
    notes = [523, 587, 659, 587, 523, 440, 494, 523]; i = 0; t0 = 0.05
    while t0 < DUR - 0.1:
        if not (0.95 < t0 < 1.5 or 5.0 < t0 < 5.55):
            m.add(t0, m.tone(notes[i % 8], 0.16, 10), 0.03)
            if i % 2 == 0: m.add(t0, m.tone(notes[(i // 2) % 8] / 2, 0.4, 5), 0.04)
        t0 += 0.25; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "2_the_spot.mp4")
