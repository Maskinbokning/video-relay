"""Episode 2 v4: 'Push or Pull' — cross-section staging for clarity. OUTSIDE = left (cool), INSIDE = right (warm)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4   # reuse effects, blur, springs helpers

W, H, FPS = 1080, 1920, 30
DUR = 19.6
FLOOR = 1500
WALLX = 600; DOOR_TOP = 660; DOORW = 300; WALL_T = 26
HANDLE_OUT = (WALLX - 26, 1100)
zig = Char("zig", 1.6); mia = Char("mia", 1.6)
def K(t, **d): return (t, d)

# ======================= door =======================
def door_angle(t):
    a = 0.0
    for q, amp in ((3.25, 1.2), (3.45, 2.0), (5.2, 1.4), (5.55, 1.6), (5.9, 2.0), (7.55, 1.8), (10.0, 3.5), (16.55, 2.5)):
        k = seg(t, q, q + 0.3)
        if 0 < k < 1: a = math.sin(k * math.pi * 5) * amp * (1 - k)
    if 11.85 <= t < 14.9: a = 95 * smooth(seg(t, 11.85, 12.35))
    if 14.9 <= t < 15.8: a = 95 * (1 - smooth(seg(t, 14.9, 15.7)))
    return a

def handle_pos(t):
    a = math.radians(max(0, door_angle(t)))
    return (WALLX - 14 - (DOORW - 30) * math.sin(a), HANDLE_OUT[1])

# ======================= ZIG =======================
ZK = [
    K(-0.3, x=-80, view="side", face=1, eyes="smug", mouth="smile", curl="spiral", look=0.2),
    K(0.45, look=1, eyes="open"),
    K(0.55, x=300),
    # take (CU)
    K(0.85, eyes="wide", esc=1.75, hsq=0.32, mouth="gape", mopen=1.0, browY=1.6, curl="heart", curl_t=0.85, lean=-12, tilt=-8,
      aLs=60, aLe=40, aRs=-50, aRe=30, handL="open", handR="open"),
    K(1.1, esc=1.6, hsq=0.25),
    K(1.2, eyes="open", esc=1.0, hsq=-0.12, mouth="o", mopen=0.2, browY=0.6, lean=-2, tilt=0),
    K(1.28, hsq=0.0, tilt=10), K(1.36, tilt=-10), K(1.42, tilt=0),
    K(1.48, aLs=168, aLe=60, handL="relax", aRs=-8, aRe=-8, handR="relax", mouth="smile"),
    K(1.6, aLs=150, aLe=100, curl="spiral", curl_t=1.58),
    K(1.75, aLs=10, aLe=8, lean=-9, eyes="smug", mouth="smug", brow=0.2, browR=-0.8, browY=0),
    K(2.3, x=300, lean=-9),
    K(2.75, tilt=0), K(2.85, tilt=14, eyes="wink"), K(3.0, tilt=0, eyes="smug"),
    K(3.05, x=430, lean=-4),
    # casual one-hand push (IK) without looking → faceplant
    K(3.1, look=1, eyes="smug", mouth="smug"),
    K(3.3, eyes="wide", esc=1.3, mouth="o", hsq=0.1),
    K(3.45, x=478, lean=26, squash=0.08, hsq=-0.25, eyes="squeeze", mouth="squish", curl="excl", curl_t=3.45, esc=1.0),
    K(3.6, squash=0.0),
    K(4.3, lLk=-35, lRk=-35, lift=-30, hsq=-0.25),
    # Mia CU 4.4-4.9 ; two-hand push
    K(4.85, x=478, lean=26, lLk=-35, lRk=-35, lift=-30),
    K(4.9, x=440, lean=32, lift=0, lLk=0, lRk=0, hsq=0, eyes="closed", mouth="grin", curl="spiral", curl_t=4.9, sweat=1, handL="flat", handR="flat"),
    K(6.35, x=440, lean=32),
    # pretend casual: back against door, facing left
    K(6.4, x=505, face=-1, lean=-10, eyes="smug", mouth="whistle", aLs=-25, aLe=-110, aRs=-25, aRe=-110, handL="relax", handR="relax",
      lLh=14, lLk=0, lRh=-6, lRk=0, sweat=0.4, look=-0.8, tilt=6),
    K(7.0, aLs=-25, aLe=-110, mouth="whistle", look=-0.8),
    K(7.15, aLs=95, aLe=-100, handL="fist", look=0.5, lookY=0.8, mouth="flat", tilt=0),
    K(7.45, aLs=-25, aLe=-110, lookY=0, look=-1, mouth="smile", eyes="open"),
    K(7.5, x=505), K(7.55, x=528, lean=-16), K(7.7, x=505, lean=-10), K(7.85, mouth="grin"),
    K(8.2, eyes="twitch", sweat=1, blush=0.6, knot=0.0, look=-1),
    K(8.95, knot=1.0),
    # charge: back up, crouch, sprint, splat, fall back, sit
    K(9.0, face=-1, knot=0, curl="spiral", curl_t=9.0, eyes="smug", mouth="flat", sweat=0.5, aLs=10, aLe=8, aRs=-10, aRe=-8, lean=0, tilt=0, lLh=3, lRh=-3, blush=0),
    K(9.35, x=200),
    K(9.4, face=1, eyes="open", brow=-0.8, mouth="grin", lean=0),
    K(9.55, squash=0.15, lean=-10, lLk=-40, lRk=-40, aLs=-40, aRs=40),
    K(9.6, squash=0.0, lLk=0, lRk=0),
    K(9.98, x=470, lean=28),
    K(10.0, x=482, flat=-0.0, squash=0.0, lean=8, hsq=-0.3, eyes="squeeze", mouth="squish", aLs=95, aLe=0, aRs=95, aRe=0, handL="flat", handR="flat", lLh=10, lRh=-10, lLk=0, lRk=0),
    K(10.25, x=482, lean=8, hsq=-0.3),
    K(10.55, x=330, lean=-30, rot=-20, lift=60, hsq=0, eyes="dizzy", mouth="wavy", aLs=150, aRs=150),
    K(10.7, x=320, rot=0, lift=-10, lean=-8, lLh=86, lLk=-10, lRh=80, lRk=-10, aLs=40, aLe=30, aRs=-30, aRe=30, curl="droop", curl_t=10.7, squash=0.15),
    K(10.85, squash=0.0),
    # realisation
    K(11.0, eyes="open", look=0.5, lookY=-1, mouth="flat"),
    K(11.25, eyes="wide", esc=1.6, hsq=0.25, mouth="gape", mopen=0.6, curl="excl", curl_t=11.25, browY=1.4),
    K(11.45, esc=1.2, hsq=0.05),
    # stand & one-finger pull, step back with the door
    K(11.5, x=320, lLh=3, lLk=0, lRh=-3, lRk=0, lift=0, lean=0, eyes="open", esc=1.0, hsq=0, mouth="flat", browY=0.3, handL="point", look=0.6, lookY=0, aRs=-8, aRe=-8),
    K(11.6, x=400),
    K(11.85, x=400, lean=0),
    K(12.25, x=250, lean=-8, handL="relax"),
    K(12.4, eyes="open", lid=0.35, mouth="flat", look=0.6, aLs=10, aLe=8, lean=0),
    K(12.75, lid=0.0), K(12.85, lid=0.35), K(13.0, blush=0.9),
    # Mia hands coffee
    K(13.25, eyes="wide", esc=1.35, mouth="o", mopen=0.3, browY=1, lid=0),
    K(13.6, esc=1.0, eyes="open", mouth="smile"),
    K(13.65, x=250), K(13.95, x=400),
    K(14.2, propL="cup", curl="heart", curl_t=14.2, eyes="heart", mouth="big", blush=1, esc=1.2, hsq=0.15),
    K(14.45, esc=1.0, hsq=0),
    K(15.55, eyes="heart"),
    # dreamy: push the PULL door again (habit) with the coffee hand
    K(15.6, x=400),
    K(16.2, x=430),
    K(16.3, aLs=70, aLe=40),
    K(16.55, x=455, lean=18, squash=0.08, hsq=-0.2, eyes="wide", mouth="o"),
    K(16.7, squash=0.0, hsq=0),
    # final stare at camera
    K(16.999, view="side"),
    K(17.0, view="front", eyes="open", lid=0.5, mouth="flat", look=0, lookY=0, coffee=1, blush=0, aLs=10, aLe=8, aRs=10, aRe=8,
      curl="heart", propL=None, esc=1.0, sweat=0, lean=0, tilt=0),
    K(17.35, curl="spiral", curl_t=17.35),
    K(17.75, palm=0.0), K(18.35, palm=1.0), K(19.6, palm=1.0),
]
CUTS = [0.8, 1.85, 2.3, 3.6, 4.4, 4.9, 6.4, 8.2, 9.0, 10.85, 11.5, 12.4, 13.15, 15.6, 17.0]

def zig_base(t):
    p = pose_at(ZK, t)
    if -0.3 <= t <= 0.55: walk(p, (t + 0.3) * 11.0, 24)
    if 2.3 <= t <= 3.05: walk(p, (t - 2.3) * 2 * math.pi, 26, swagger=1.0)
    if 9.0 <= t <= 9.35: walk(p, (t - 9.0) * 12, 20)
    if 9.6 <= t <= 9.98: walk(p, (t - 9.6) * 22, 34); p["lean"] = 22
    if 4.9 <= t <= 6.35:
        ph = t * 28
        p["lLh"] = -10 + 30 * math.sin(ph); p["lRh"] = -10 - 30 * math.sin(ph)
        p["lLk"] = -60 * max(0, math.cos(ph)); p["lRk"] = -60 * max(0, -math.cos(ph))
        p["x"] = 440 + math.sin(t * 45) * 3; p["bob"] = -abs(math.sin(ph)) * 6
    if 13.65 <= t <= 13.95: walk(p, (t - 13.65) * 10, 18)
    if 14.45 <= t <= 15.6:
        p["squash"] = 0.04 + 0.03 * math.sin(t * 9); p["lLk"] = -10 - 8 * math.sin(t * 4); p["lRk"] = -10 - 8 * math.sin(t * 4 + 1)
    if 15.6 <= t <= 16.2: walk(p, (t - 15.6) * 9, 16)
    if p.get("eyes") == "twitch": p["x"] = p.get("x", 505) + math.sin(t * 55) * 1.5
    return p

SR_ = 120
def _build():
    n = int(DUR * SR_) + 4
    base = [zig_base(i / SR_) for i in range(n)]
    xs = [b.get("x", 0) for b in base]; tl = [b.get("tilt", 0) for b in base]
    acc = [0.0] * n
    for i in range(1, n - 1): acc[i] = max(-6000, min(6000, (xs[i + 1] - 2 * xs[i] + xs[i - 1]) * SR_ * SR_))
    resets = sorted(CUTS + [0.85, 3.45, 10.0, 10.7, 16.55])
    sp = S4._spring
    lean_s = sp([-a * 0.0016 for a in acc], 2.6, 0.45, resets)
    tilt_s = sp(tl, 4.5, 0.42, resets)
    dt_ = [0.0] + [(tl[i] - tl[i - 1]) * SR_ for i in range(1, n)]
    curl_s = sp([max(-1.2, min(1.2, -d * 0.006 - a * 0.00025)) for d, a in zip(dt_, acc)], 2.2, 0.22, [])
    arms = {k: sp([b.get(k, 0) for b in base], 5.0, 0.55, resets) for k in ("aLs", "aRs", "aLe", "aRe")}
    return dict(lean=lean_s, tilt=tilt_s, curl=curl_s, arms=arms, n=n)

_SP = None
def zig_pose(t):
    global _SP
    if _SP is None: _SP = _build()
    p = zig_base(t)
    i = min(_SP["n"] - 2, max(0, int(t * SR_))); fr = clamp(t * SR_ - i)
    L = lambda arr: arr[i] * (1 - fr) + arr[i + 1] * fr
    if p.get("view", "side") == "side": p["lean"] = p.get("lean", 0) + max(-14, min(14, L(_SP["lean"])))
    p["tilt"] = L(_SP["tilt"]); p["spin"] = L(_SP["curl"])
    for k in ("aLs", "aRs", "aLe", "aRe"): p[k] = L(_SP["arms"][k])
    # IK: hands on the door / handle / cup
    if 3.05 <= t < 3.6:
        p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", (WALLX - 14, 1060 + (t - 3.05) * 60)); p["handL"] = "flat"
    if 4.9 <= t < 6.35:
        p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", (WALLX - 14, 1010))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (WALLX - 14, 1110))
    if 11.6 <= t < 12.1:
        p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", handle_pos(t))
    if 13.95 <= t < 14.2:
        k = smooth(seg(t, 13.95, 14.15)); a, e = zig.arm_ik(p, FLOOR, "L", mia_hand(mia_pose(t)))
        p["aLs"] = lerp(p["aLs"], a, k); p["aLe"] = lerp(p["aLe"], e, k)
    if 16.3 <= t < 16.7:
        p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", (WALLX - 30, 1080)); p["propL"] = "cup"
    return p

# ======================= MIA (inside) =======================
SITM = dict(lLh=85, lLk=-85, lRh=78, lRk=-78)
MK = [
    K(0.0, x=950, face=-1, view="side", eyes="open", look=0, lookY=0.5, mouth="smile", aLs=60, aLe=95, propL="cup", handL="relax", aRs=40, aRe=40, **SITM),
    K(0.6, lookY=0.5), K(0.8, look=1, lookY=0),
    K(1.95, look=1, lookY=0, mouth="smile", blush=0.5), K(2.2, look=1, eyes="happy"), K(2.3, eyes="open"),
    K(3.4, eyes="wide", mouth="o", browY=1, aRs=140, aRe=80),
    K(3.9, eyes="open", mouth="smile", browY=0.2, aRs=40, aRe=40),
    K(4.45, browL=-0.8, browY=0.5, mouth="smug"),
    K(5.5, eyes="happy", mouth="big"), K(6.2, eyes="open", mouth="smile", browL=0, browY=0),
    K(7.6, eyes="happy", mouth="big"), K(8.0, eyes="open", mouth="smile"),
    K(9.4, eyes="wide", mouth="o", browY=1),
    K(10.0, eyes="closed", mouth="flat"), K(10.3, eyes="open", mouth="o"),
    # stands, picks up second coffee, walks to the door
    K(10.6, lLh=4, lLk=0, lRh=-4, lRk=0, x=950, propR="cup", aRs=50, aRe=95, aLs=60, aLe=95, browY=0, mouth="smile"),
    K(11.6, x=950), K(12.2, x=690),
    K(13.2, x=690),
    K(13.3, aLs=70, aLe=15, eyes="happy", mouth="big"),
    K(14.2, propL=None, aLs=10, aLe=8, pom="heart"),
    K(14.45, eyes="wink", mouth="smug"),
    K(14.75, eyes="open", mouth="smile", face=1),
    K(14.76, x=690), K(15.5, x=950), K(15.6, face=-1, x=950, aRs=50, aRe=95),
    K(16.6, eyes="wide", mouth="o", browY=1),
    K(16.9, eyes="happy", mouth="big", aLs=140, aLe=60),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 11.6 <= t <= 12.2: walk(p, (t - 11.6) * 10, 22)
    if 14.76 <= t <= 15.5: walk(p, (t - 14.76) * 10, 22)
    if 5.5 <= t <= 6.2 or 7.6 <= t <= 8.0 or t >= 16.9: p["bob"] = -abs(math.sin(t * 16)) * 5
    return p
def mia_hand(mp):
    pp = {**DEFAULT, **mp}; sk = mia.skeleton(pp); return mia.to_world(pp, FLOOR, sk["arms"]["L"][2])

# ======================= SET (cross-section) =======================
def outside(c, t):
    g = cairo.LinearGradient(0, -400, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.45, 0.68, 0.95); g.add_color_stop_rgb(1, 0.86, 0.93, 1.0)
    c.rectangle(-700, -600, WALLX + 700, FLOOR + 600); c.set_source(g); c.fill()
    for i, (cx_, cy_) in enumerate(((-120, 260), (300, 160))):
        x = cx_ + (t * 10 + i * 60) % 160 - 80
        for dx, dy, r in ((0, 0, 44), (46, -16, 54), (96, 0, 40)):
            c.arc(x + dx, cy_ + dy, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    rnd = random.Random(4)
    for x, w_, h_ in ((-650, 180, 520), (-470, 140, 700), (-330, 200, 420), (-130, 160, 600), (30, 220, 480), (250, 160, 640), (410, 140, 380)):
        c.rectangle(x, FLOOR - 20 - h_, w_, h_); c.set_source_rgb(0.74, 0.81, 0.9); c.fill()
        for k in range(int(h_ / 80)):
            for j in range(int(w_ / 55)):
                c.rectangle(x + 16 + j * 55, FLOOR - h_ + 14 + k * 80, 22, 32); c.set_source_rgb(0.86, 0.91, 0.97); c.fill()
    # tree
    c.set_source_rgb(0.45, 0.32, 0.22); c.rectangle(92, 1180, 22, FLOOR - 1180); c.fill()
    for dx, dy, r in ((0, 0, 80), (-60, 40, 62), (60, 40, 62), (0, 80, 70)):
        c.arc(103 + dx, 1110 + dy, r, 0, 2 * math.pi); c.set_source_rgb(0.42, 0.72, 0.42); c.fill()
    # sidewalk
    c.rectangle(-700, FLOOR, WALLX + 700, 800); c.set_source_rgb(0.76, 0.78, 0.82); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3)
    for x in range(-700, WALLX, 140): c.move_to(x, FLOOR); c.line_to(x - 110, FLOOR + 800); c.stroke()

def inside(c, t):
    g = cairo.LinearGradient(0, 300, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.99, 0.86, 0.62); g.add_color_stop_rgb(1, 0.95, 0.68, 0.45)
    c.rectangle(WALLX, -600, 1400, FLOOR + 600); c.set_source(g); c.fill()
    c.rectangle(WALLX, -600, 1400, 900); c.set_source_rgb(0.86, 0.66, 0.5); c.fill()   # ceiling area
    c.rectangle(WALLX, 296, 1400, 10); c.set_source_rgb(0.6, 0.42, 0.3); c.fill()
    c.rectangle(WALLX, 1300, 1400, FLOOR - 1300); c.set_source_rgb(0.72, 0.42, 0.3); c.fill()   # wainscot
    c.rectangle(WALLX, 1292, 1400, 10); c.set_source_rgb(0.55, 0.3, 0.2); c.fill()
    c.rectangle(WALLX, FLOOR, 1400, 800); c.set_source_rgb(0.55, 0.36, 0.24); c.fill()
    c.set_source_rgba(0, 0, 0, 0.14); c.set_line_width(3)
    for x in range(WALLX, 2000, 110): c.move_to(x, FLOOR); c.line_to(x + 90, FLOOR + 800); c.stroke()
    # pendant lamps + glow
    for lx in (780, 1060):
        rg = cairo.RadialGradient(lx, 470, 10, lx, 470, 320)
        rg.add_color_stop_rgba(0, 1, 0.92, 0.65, 0.6); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.arc(lx, 470, 320, 0, 2 * math.pi); c.set_source(rg); c.fill()
        c.set_source_rgb(0.3, 0.2, 0.15); c.set_line_width(4); c.move_to(lx, 306); c.line_to(lx, 430); c.stroke()
        c.move_to(lx - 50, 470); c.curve_to(lx - 46, 420, lx + 46, 420, lx + 50, 470); c.close_path()
        c.set_source_rgb(0.2, 0.42, 0.38); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.arc(lx, 472, 12, 0, math.pi); c.set_source_rgb(1, 0.95, 0.75); c.fill()
    # shelf with mugs + plant
    c.rectangle(900, 760, 300, 12); c.set_source_rgb(0.45, 0.28, 0.2); c.fill()
    for k in range(4):
        x = 920 + k * 70; c.move_to(x, 760); c.line_to(x + 40, 760); c.line_to(x + 36, 712); c.line_to(x + 4, 712); c.close_path()
        c.set_source_rgb(*((0.95, 0.95, 0.92) if k % 2 else (0.2, 0.42, 0.38))); c.fill()
    # framed picture
    rounded(c, 700, 640, 150, 120, 8); c.set_source_rgb(0.45, 0.28, 0.2); c.fill()
    rounded(c, 712, 652, 126, 96, 4); c.set_source_rgb(1, 0.86, 0.55); c.fill()
    c.arc(775, 700, 24, 0, 2 * math.pi); c.set_source_rgb(1, 0.5, 0.35); c.fill()
    # chair (behind Mia)
    c.set_source_rgb(0.42, 0.26, 0.18); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(930, 1258); c.line_to(1040, 1258); c.stroke(); c.move_to(1035, 1258); c.line_to(1055, 1060); c.stroke()
    c.move_to(940, 1258); c.line_to(935, FLOOR); c.stroke(); c.move_to(1030, 1258); c.line_to(1038, FLOOR); c.stroke()

def table(c):
    c.set_source_rgb(0.42, 0.26, 0.18); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(760, 1190); c.line_to(890, 1190); c.stroke(); c.move_to(825, 1190); c.line_to(825, FLOOR - 8); c.stroke()
    c.move_to(780, FLOOR - 5); c.line_to(870, FLOOR - 5); c.stroke()

def sign(c, x, y, word, big=True):
    w_ = 190 if big else 150; h_ = 86 if big else 66
    c.set_source_rgb(0.3, 0.3, 0.32); c.set_line_width(4)
    for dx in (34, w_ - 34): c.move_to(x + dx, y - 14); c.line_to(x + dx, y); c.stroke()
    rounded(c, x, y, w_, h_, 12); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0.85, 0.15, 0.15) if big else c.set_source_rgb(*INK)
    c.set_line_width(6); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(48 if big else 36)
    e = c.text_extents(word)
    c.move_to(x + w_ * 0.62 - e.width / 2 - e.x_bearing, y + h_ * 0.7)
    c.set_source_rgb(0.85, 0.12, 0.12) if big else c.set_source_rgb(*INK); c.show_text(word)
    ax, ay = x + 36, y + h_ / 2
    c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(ax + 18, ay); c.line_to(ax - 14, ay); c.stroke()
    c.move_to(ax - 2, ay - 12); c.line_to(ax - 16, ay); c.line_to(ax - 2, ay + 12); c.stroke()

def wall(c, t):
    # brick wall section above the door
    x0, x1 = WALLX - WALL_T, WALLX + WALL_T
    c.rectangle(x0, -600, x1 - x0, DOOR_TOP + 600); c.set_source_rgb(0.66, 0.3, 0.22); c.fill()
    c.set_source_rgba(0.35, 0.15, 0.1, 0.6); c.set_line_width(3)
    y = -600; r = 0
    while y < DOOR_TOP:
        c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        xx = x0 + (13 if r % 2 else 0)
        while xx < x1: c.move_to(xx, y); c.line_to(xx, min(y + 30, DOOR_TOP)); c.stroke(); xx += 26
        y += 30; r += 1
    c.rectangle(x0 - 6, DOOR_TOP - 18, x1 - x0 + 12, 20); c.set_source_rgb(0.25, 0.22, 0.22); c.fill()
    c.rectangle(x0, FLOOR - 4, x1 - x0, 14); c.set_source_rgb(0.25, 0.22, 0.22); c.fill()
    # awning on the outside
    c.move_to(x0, 380); c.line_to(x0 - 260, 455); c.line_to(x0 - 260, 495); c.line_to(x0, 430); c.close_path()
    c.set_source_rgb(0.85, 0.3, 0.25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i in range(6):
        x = x0 - i * 44
        c.move_to(x, 380 + i * 12.7); c.line_to(x - 22, 386 + i * 12.7); c.line_to(x - 22, 423 + i * 12.7); c.line_to(x, 417 + i * 12.7); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    # blade sign "CAFÉ" outside
    c.set_source_rgb(0.2, 0.2, 0.22); c.set_line_width(6); c.move_to(x0, 230); c.line_to(x0 - 170, 230); c.stroke()
    rounded(c, x0 - 175, 245, 150, 80, 12); c.set_source_rgb(0.12, 0.25, 0.27); c.fill_preserve(); c.set_source_rgb(0.95, 0.88, 0.75); c.set_line_width(5); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(38); c.set_source_rgb(1, 0.85, 0.55)
    e = c.text_extents("CAFÉ"); c.move_to(x0 - 100 - e.width / 2 - e.x_bearing, 298); c.show_text("CAFÉ")
    # signs
    sign(c, x0 - 225, 560, "PULL", True)
    sign(c, x1 + 14, 575, "PUSH", False)

def door(c, t):
    a = math.radians(door_angle(t)); s = math.sin(abs(a))
    y0, y1 = DOOR_TOP + 2, FLOOR - 2
    if s < 0.08:
        x0, x1 = WALLX - 10 + math.sin(a) * 0, WALLX + 10
        c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgba(0.62, 0.86, 1.0, 0.75); c.fill_preserve()
        c.set_source_rgb(0.16, 0.2, 0.24); c.set_line_width(6); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(3); c.move_to(WALLX - 2, y0 + 30); c.line_to(WALLX - 2, y1 - 120); c.stroke()
        # outside pull handle (big, brass) + inside push bar
        hx, hy = HANDLE_OUT
        c.set_source_rgb(0.3, 0.22, 0.08); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(hx, hy - 90); c.line_to(hx, hy + 90); c.stroke()
        c.set_source_rgb(0.98, 0.78, 0.3); c.set_line_width(13); c.move_to(hx, hy - 90); c.line_to(hx, hy + 90); c.stroke()
        c.set_source_rgb(0.55, 0.42, 0.15); c.set_line_width(8)
        for yy in (hy - 75, hy + 75): c.move_to(hx, yy); c.line_to(WALLX - 10, yy); c.stroke()
        c.set_source_rgb(0.6, 0.62, 0.66); c.set_line_width(12); c.move_to(WALLX + 10, 1130); c.line_to(WALLX + 34, 1130); c.stroke()
        return
    # open (projected as the door face, behind the characters)
    w = (DOORW - 10) * s
    persp = 22 * s
    xL = WALLX - w
    c.move_to(WALLX, y0); c.line_to(xL, y0 - persp); c.line_to(xL, y1 + persp); c.line_to(WALLX, y1); c.close_path()
    c.set_source_rgba(0.62, 0.86, 1.0, 0.45 - 0.25 * s); c.fill_preserve(); c.set_source_rgba(0.16, 0.2, 0.24, 1 - 0.5 * s); c.set_line_width(12 - 5 * s); c.stroke()
    c.save(); c.move_to(WALLX, y0); c.line_to(xL, y0 - persp); c.line_to(xL, y1 + persp); c.line_to(WALLX, y1); c.close_path(); c.clip()
    c.set_source_rgba(1, 1, 1, 0.35 - 0.2 * s); c.set_line_width(26)
    for k in (0.25, 0.6):
        xa = lerp(WALLX, xL, k); c.move_to(xa, y1); c.line_to(xa - 0.3 * w, y0); c.stroke()
    c.restore()
    hx = lerp(WALLX, xL, 0.9)
    c.set_source_rgb(0.98, 0.78, 0.3); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(hx, 1010); c.line_to(hx, 1190); c.stroke()
    # doorway seen through (warm light spilling out)
    g = cairo.LinearGradient(WALLX, 0, WALLX - 260, 0); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35 * s); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.move_to(WALLX, FLOOR); c.line_to(WALLX - 300, FLOOR + 140); c.line_to(WALLX, FLOOR + 140); c.close_path(); c.set_source(g); c.fill()

def shadow(c, x, w=88, a=0.25):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.05, 0.02, 0.05, a); c.fill()

def label_strip(c, t):
    pass

# ======================= camera =======================
SHOTS = [
    (0.00, 0.80, (1.0, 600, 1010), (1.04, 590, 1010), 0, "lin"),
    (0.80, 1.85, (1.3, 470, 950), (1.75, 450, 900), 0.25, "crash"),
    (1.85, 2.30, (1.7, 760, 930), (1.8, 760, 925), 0.25, "io"),
    (2.30, 3.60, (1.12, 600, 1000), (1.3, 590, 980), 0, "io"),
    (3.60, 4.90, (1.75, 610, 900), (1.85, 610, 895), 0.15, "io"),
    (4.90, 6.40, (1.12, 620, 1000), (1.2, 620, 995), 0, "io"),
    (6.40, 8.20, (1.15, 640, 1000), (1.22, 640, 995), 0, "io"),
    (8.20, 9.00, (1.8, 560, 890), (1.95, 560, 885), 0.3, "io"),
    (9.00, 10.85, (1.0, 560, 1010), (1.06, 560, 1010), 0, "io"),
    (10.85, 11.50, (1.3, 480, 1020), (1.8, 470, 1000), 0.2, "dolly"),
    (11.50, 12.40, (1.12, 540, 1000), (1.1, 530, 1000), 0, "io"),
    (12.40, 13.15, (1.7, 420, 900), (1.8, 420, 895), 0.25, "io"),
    (13.15, 15.60, (1.3, 500, 990), (1.4, 500, 980), 0, "io"),
    (15.60, 17.00, (1.2, 600, 1000), (1.45, 580, 970), 0, "in"),
    (17.00, 19.60, (2.1, 500, 880), (2.4, 500, 870), 0.4, "io"),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    t0, t1, a, b, dof, ease = s; u = seg(t, t0, t1)
    if ease == "crash": k = back_out(seg(t, t0, t0 + 0.16), 1.2)
    elif ease == "in": k = ease_in(u) * 0.5 + u * 0.5
    elif ease == "lin": k = u
    else: k = smooth(u)
    z, cx, cy = (lerp(p_, q_, k) for p_, q_ in zip(a, b))
    return z, cx + math.sin(t * 1.3) * 3, cy + math.cos(t * 1.1) * 2.5
def shake(t):
    sh = 0
    for w_, amp in ((3.45, 16), (5.9, 5), (10.0, 22), (10.7, 12), (16.55, 14)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def draw_bg(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    outside(c, t); inside(c, t); wall(c, t); door(c, t)
    c.restore()

def draw_chars(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    mp = mia_pose(t); zp = zig_pose(t)
    shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    table(c)
    shadow(c, zp["x"], 88 * zp.get("zs", 1), 0.25 if zp.get("lift", 0) < 30 else 0.1)
    if 4.9 <= t <= 6.35: S4.dust(c, t, zp["x"] - 60, 4.9, 6.35)
    zi = zig.draw(c, zp, FLOOR, t)
    # notes while whistling
    if 6.45 <= t <= 7.1:
        for i in range(3):
            st = 6.45 + i * 0.2; a = seg(t, st, st + 0.6)
            if 0 < a < 1:
                x = zi["head"][0] - 110 - a * 60 - i * 10; y = zi["head"][1] - 30 - a * 120
                c.set_source_rgba(0.1, 0.1, 0.12, 1 - a); c.save(); c.translate(x, y); c.scale(1.2, 1); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.fill()
                c.set_line_width(5); c.move_to(x + 11, y); c.line_to(x + 11, y - 40); c.line_to(x + 28, y - 30); c.stroke()
    S4.impact(c, t, 3.45, (WALLX - 30, zi["head"][1]), (1, 0.9, 0.3))
    S4.impact(c, t, 10.0, (WALLX - 30, zi["head"][1]), (1, 0.9, 0.3))
    S4.birds(c, t, zi["head"], 10.7, 11.0)
    S4.heart_burst(c, t, zi["curl"], 0.85, 8)
    S4.heart_burst(c, t, zi["curl"], 14.2, 14)
    S4.splash(c, t, (WALLX - 30, 1080), 16.55)
    S3_sparkle(c, t, zi["curl"], 11.25)
    c.restore()

def S3_sparkle(c, t, src, t0):
    k = seg(t, t0, t0 + 0.8)
    if not (0 < k < 1): return
    for i in range(6):
        a = i / 6 * 2 * math.pi; r = 40 + k * 90
        x, y = src[0] + math.cos(a) * r, src[1] - 40 + math.sin(a) * r * 0.8; s = 10 * (1 - k)
        c.move_to(x, y - s * 2); c.line_to(x + s * 0.5, y - s * 0.5); c.line_to(x + s * 2, y); c.line_to(x + s * 0.5, y + s * 0.5)
        c.line_to(x, y + s * 2); c.line_to(x - s * 0.5, y + s * 0.5); c.line_to(x - s * 2, y); c.line_to(x - s * 0.5, y - s * 0.5); c.close_path()
        c.set_source_rgb(1, 0.6, 0.2); c.fill()

_BG = {}
def frame_one(c, t):
    s = shot_at(t); c.set_source_rgb(0, 0, 0); c.paint()
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    zb = z
    if s[5] == "dolly": zb = z * lerp(1.0, 0.6, smooth(seg(t, s[0], s[1])))
    if "bg" not in _BG: _BG["bg"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    bg = _BG["bg"]; bc = cairo.Context(bg); bc.set_source_rgb(0, 0, 0); bc.paint()
    draw_bg(bc, t, zb, cx, cy)
    c.set_source_surface(S4.blur_surface(bg, s[4]), 0, 0); c.paint()
    draw_chars(c, t, z, cx, cy)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.08, 0.04, 0.06, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When you push a PULL door", "in front of your crush"], y0=130)

BLUR_WINDOWS = [(0.82, 0.95), (3.35, 3.5), (9.6, 10.0), (10.25, 10.7), (11.85, 12.1), (16.45, 16.6)]
def frame(c, t):
    if any(a <= t <= b for a, b in BLUR_WINDOWS):
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp)
        c.set_source_rgb(0, 0, 0); c.paint()
        for i in range(3):
            frame_one(tc, t + i / (FPS * 3)); c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(1.0 / (i + 1))
    else: frame_one(c, t)

def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); frame(c, t); s.write_to_png(path)
def render_video(path, t0=0, t1=DUR):
    tmp = path.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    for i in range(int(round((t1 - t0) * FPS))):
        frame(c, t0 + i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, path)
    return rc
if __name__ == "__main__":
    if sys.argv[1] == "frames":
        for t in map(float, sys.argv[2:]): render_png(t, f"out/m_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
