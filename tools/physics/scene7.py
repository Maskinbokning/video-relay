"""ZIG ep3: 'Automatic sensors don't see you' — restroom cross-section. 1080x1920 @30fps, 22 s (3.4 s follow outro)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FLOOR = 1500
WALLR = 900            # right wall face (faucet + soap)
NOZ = (760, 1022)      # faucet nozzle / sensor
SOAPN = (848, 968)
DRY = (420, 540, 1010, 1100)   # dryer box x0,x1,y0,y1 (back wall)
DRYOUT = (480, 1100)
DOORX = (60, 130); DOORTOP = 690; DSENS = (95, 668)
zig = Char("zig", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

# ---------------- device states ----------------
def water(t):
    if 3.55 <= t < 4.3: return "down"
    if 7.22 <= t < 7.6: return "face"
    if 15.6 <= t < 18.45: return "chaos"
    return None
def dryer_on(t): return (10.45 <= t < 10.95) or (15.7 <= t < 18.45)
def door_open(t):
    o = 0.0
    for a, b in ((2.5, 3.0), (4.7, 5.25), (14.35, 15.3), (17.25, 18.35)):
        o = max(o, smooth(seg(t, a, a + 0.18)) * (1 - smooth(seg(t, b, b + 0.18))))
    if 15.6 <= t < 17.25: o = max(o, 0.5 + 0.5 * math.sin(t * 9))
    return o
def sensor_green(t):
    return water(t) is not None

# ---------------- ZIG ----------------
HANDS_SINK = dict(handL="open", handR="open")
ZK = [
    K(0.0, x=560, view="side", face=1, eyes="open", mouth="smile", curl="spiral", look=0.6, lookY=0.4, **HANDS_SINK),
    K(0.9, mouth="flat", curl="question", curl_t=0.9),
    K(1.3, tilt=-14, look=0.8, lookY=-0.3, brow=0.4, browR=-0.6, lean=8),
    K(1.9, tilt=10, lean=14),
    K(2.4, tilt=0, lean=0, brow=0, browR=0),
    # bumped aside by REX
    K(2.95, x=560), K(3.15, x=330, squash=0.1, eyes="wide", mouth="o", curl="excl", curl_t=3.15, look=1),
    K(3.3, squash=0, eyes="open", mouth="flat"),
    K(3.6, eyes="wide", esc=1.4, mouth="o", browY=1, curl="excl", curl_t=3.6),
    K(4.0, esc=1.0, eyes="smug", lid=0.45, mouth="flat", browY=0, curl="question", curl_t=4.0),
    K(4.6, look=-1, lid=0.3),
    K(5.0, x=330),
    K(5.3, x=560, look=0.6, lid=0, eyes="open", brow=-0.7, mouth="grin", curl="flame", curl_t=5.3),
    K(6.8, x=560),
    # peek into sensor
    K(7.0, lean=26, tilt=-10, look=0.8, lookY=-0.6, eyes="open", brow=0, mouth="flat", curl="spiral", curl_t=7.0),
    K(7.22, eyes="squeeze", mouth="o", hsq=-0.2, lean=10, squash=0.06),
    K(7.6, hsq=0, squash=0, eyes="open", mouth="flat", lean=0, tilt=0, sweat=0, curl="droop", curl_t=7.6),
    # soap
    K(7.85, x=560), K(8.3, x=690, tilt=-22, lookY=-1, look=0.5, eyes="open"),
    K(8.85, eyes="squeeze", foam=True, mouth="o", hsq=-0.15),
    K(9.1, hsq=0, mouth="flat"),
    # dryer
    K(9.3, face=-1, tilt=0), K(9.75, x=290, face=1),
    K(9.8, face=1, lookY=0.4, look=1, mouth="flat", eyes="open"),
    K(10.45, eyes="squeeze", mouth="o", hsq=-0.2, squash=0.08),
    K(10.95, hsq=0, squash=0, eyes="open", mouth="flat"),
    K(11.0, x=290),
    # curl as towel
    K(11.05, lookY=-0.9, eyes="open", mouth="smile", curl="spiral", curl_t=11.0),
    K(11.9, curl="droop2", curl_t=11.9, mouth="smug"),
    K(12.6, x=290, curl="droop3", curl_t=12.6),
    # exit door
    K(12.65, face=-1), K(13.05, x=240), K(13.1, lookY=-0.6, look=0.6, mouth="flat", foam=True),
    K(13.6, lift=0), K(13.75, lift=60, squash=-0.08), K(13.9, lift=0, squash=0.06), K(14.0, squash=0),
    K(14.05, curl="excl", curl_t=14.05, eyes="wide", mouth="o"),
    K(14.3, eyes="smug", mouth="smug", curl="spiral", curl_t=14.3),
    K(14.75, x=240), K(15.3, x=-80),
    # peek back in
    K(17.3, x=-160, face=1, eyes="open", lid=0.5, mouth="flat", lean=18, look=1, curl="spiral", curl_t=17.3),
    K(17.55, x=-30), K(17.95, curl="droop", curl_t=17.95), K(18.2, curl="droop2", curl_t=18.2),
]

def zig_pose(t):
    p = pose_at(ZK, t)
    hands_at = None
    if t < 2.5:
        hands_at = (NOZ[0] - 10 + math.sin(t * (6 if t < 1.0 else 11)) * 30, NOZ[1] + 60 + math.cos(t * 9) * 18)
        if t > 1.3: p["aRs"] = p.get("aRs", 0)
    if 5.3 <= t < 7.0:   # increasingly crazy attempts
        ph = (t - 5.3)
        hands_at = (NOZ[0] - 20 + math.sin(ph * 14) * 50, NOZ[1] + 70 + math.cos(ph * 11) * 35)
        p["bob"] = -abs(math.sin(ph * 9)) * 14; p["lean"] = math.sin(ph * 7) * 12
        if 6.0 <= t < 6.6: p["lLh"] = 40 * max(0, math.sin(ph * 10)); p["lLk"] = -60 * max(0, math.sin(ph * 10))   # karate kick
    if 7.0 <= t < 7.22: hands_at = (NOZ[0] - 40, NOZ[1] + 110)
    if 8.3 <= t < 8.85: hands_at = (SOAPN[0] - 10, SOAPN[1] + 70)
    if 9.8 <= t < 11.0: hands_at = (DRYOUT[0] - 20, DRYOUT[1] + 40 + math.sin(t * 8) * 10)
    if 2.95 <= t < 3.3: p["handL"] = p["handR"] = "relax"
    if 11.05 <= t < 12.6:   # rubbing hands on the curl
        sk_p = dict(DEFAULT); sk_p.update(p); sk = zig.skeleton(sk_p)
        top = zig.to_world(sk_p, FLOOR, (sk["head"][0], sk["head"][1] - zig.HR - 20))
        hands_at = (top[0] + math.sin(t * 16) * 18, top[1] + math.cos(t * 16) * 8)
    if 12.6 <= t < 14.05:
        if 13.1 <= t < 14.0:  # waving at the door sensor
            p["aLs"] = 150 + math.sin(t * 14) * 25; p["aLe"] = 20; p["aRs"] = 150 + math.sin(t * 14 + 2) * 25; p["aRe"] = 20
            p["handL"] = p["handR"] = "open"
    if 14.05 <= t < 14.75:   # phone with REX's photo held up to the sensor
        p["propL"] = "phone"
        a, e = zig.arm_ik(p, FLOOR, "L", (DSENS[0] + 40, DSENS[1] + 70)); p["aLs"], p["aLe"] = a, e
    # walks
    for a, b, rate in ((4.95, 5.3, 11), (7.85, 8.3, 10), (9.3, 9.75, 10), (12.65, 13.05, 10), (14.75, 15.3, 10)):
        if a <= t < b: walk(p, (t - a) * rate, 22)
    if hands_at:
        for side in ("L", "R"):
            tgt = (hands_at[0] + (0 if side == "L" else -14), hands_at[1] + (0 if side == "L" else 10))
            a, e = zig.arm_ik(p, FLOOR, side, tgt); p["a%ss" % side], p["a%se" % side] = a, e
        p.setdefault("handL", "open"); p.setdefault("handR", "open")
    # dryer wind blows the curl
    if dryer_on(t) and 9.8 <= t < 11.0: p["spin"] = math.sin(t * 40) * 0.6
    if 11.9 <= t < 12.6: p["sweat"] = 0.0
    return p

RK = [
    K(2.5, x=-60, face=1, mouth="smug"), K(3.1, x=560),
    K(3.45, aLs=8, aLe=4), K(3.55, aLs=70, aLe=30, handL="open"), K(3.6, aLs=55, aLe=55),
    K(4.3, aLs=8, aLe=4, handL="relax"),
    K(4.35, face=-1, x=560), K(5.05, x=-80),
]
def rex_pose(t):
    p = pose_at(RK, t)
    if 2.5 <= t < 3.1: walk(p, (t - 2.5) * 10, 24, swagger=0.7)
    if 4.35 <= t < 5.05: walk(p, (t - 4.35) * 10, 24, swagger=0.7)
    if 3.6 <= t < 4.3:
        hx = NOZ[0] - 10 + math.sin(t * 20) * 14; hy = NOZ[1] + 90
        for side in ("L", "R"):
            a, e = rex.arm_ik(p, FLOOR, side, (hx - (0 if side == "L" else 14), hy)); p["a%ss" % side], p["a%se" % side] = a, e
        p["handL"] = p["handR"] = "open"
    return p
def rex_visible(t): return 2.5 <= t < 5.1

# ---------------- set ----------------
def tiles(c, x0, y0, x1, y1, col, line, size=60):
    c.rectangle(x0, y0, x1 - x0, y1 - y0); rgb(c, col); c.fill()
    c.set_source_rgba(*line, 0.5); c.set_line_width(2)
    x = x0
    while x < x1: c.move_to(x, y0); c.line_to(x, y1); c.stroke(); x += size
    y = y0
    while y < y1: c.move_to(x0, y); c.line_to(x1, y); c.stroke(); y += size

def room(c, t):
    # outside corridor (left of door)
    c.rectangle(-600, -600, 660, FLOOR + 600); rgb(c, (0.85, 0.82, 0.76)); c.fill()
    tiles(c, 60, -600, WALLR, FLOOR, (0.82, 0.93, 0.92), (0.6, 0.75, 0.75))
    tiles(c, WALLR, -600, 1600, FLOOR, (0.68, 0.82, 0.82), (0.5, 0.65, 0.65))
    # floor
    for i in range(-10, 30):
        for j in range(0, 8):
            x = -600 + i * 80; y = FLOOR + j * 80
            c.rectangle(x, y, 80, 80); rgb(c, (0.88, 0.88, 0.92) if (i + j) % 2 else (0.8, 0.82, 0.87)); c.fill()
    # ceiling light glow
    rg = cairo.RadialGradient(520, 420, 20, 520, 420, 700); rg.add_color_stop_rgba(0, 1, 1, 0.92, 0.5); rg.add_color_stop_rgba(1, 1, 1, 0.9, 0)
    c.arc(520, 420, 700, 0, 2 * math.pi); c.set_source(rg); c.fill()
    # mirror on back wall above sink area
    rounded(c, 600, 640, 260, 300, 14); rgb(c, (0.75, 0.88, 0.95)); c.fill_preserve(); rgb(c, (0.55, 0.6, 0.62)); c.set_line_width(10); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(18); c.move_to(640, 900); c.line_to(740, 680); c.stroke(); c.set_line_width(8); c.move_to(700, 910); c.line_to(790, 710); c.stroke()
    # hand dryer (back wall)
    x0, x1, y0, y1 = DRY
    rounded(c, x0, y0, x1 - x0, y1 - y0, 18); rgb(c, (0.92, 0.92, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.rectangle(x0 + 30, y1 - 8, x1 - x0 - 60, 14); rgb(c, (0.3, 0.3, 0.35)); c.fill()
    on = dryer_on(t)
    c.arc(x1 - 22, y0 + 22, 7, 0, 2 * math.pi); rgb(c, (0.2, 0.9, 0.3) if on else (0.9, 0.2, 0.2)); c.fill()
    # left wall with automatic door
    c.rectangle(-30, -600, 90, DOORTOP + 600); rgb(c, (0.55, 0.6, 0.62)); c.fill()
    c.rectangle(DOORX[0], DOORTOP - 20, DOORX[1] - DOORX[0], 20); rgb(c, (0.35, 0.38, 0.4)); c.fill()
    # EXIT sign + door sensor
    rounded(c, 70, 560, 150, 70, 10); rgb(c, (0.1, 0.65, 0.3)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    e = c.text_extents("EXIT"); c.move_to(145 - e.width / 2 - e.x_bearing, 612); rgb(c, WHITE); c.show_text("EXIT")
    rounded(c, DSENS[0] - 30, DSENS[1] - 2, 60, 20, 8); rgb(c, (0.2, 0.22, 0.25)); c.fill()
    dg = door_open(t) > 0.05
    c.arc(DSENS[0], DSENS[1] + 8, 6, 0, 2 * math.pi); rgb(c, (0.2, 1, 0.4) if dg else (1, 0.2, 0.2)); c.fill()
    # door glass panel (slides up into the header when open)
    o = door_open(t)
    hgt = (FLOOR - DOORTOP) * (1 - o)
    if hgt > 4:
        c.rectangle(DOORX[0] + 22, DOORTOP, 26, hgt); c.set_source_rgba(0.6, 0.85, 1.0, 0.7); c.fill_preserve(); rgb(c, (0.3, 0.35, 0.4)); c.set_line_width(5); c.stroke()

def counter(c, t):
    # counter + cabinet
    c.rectangle(640, 1150, WALLR - 640, 26); rgb(c, (0.95, 0.95, 0.97)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.rectangle(660, 1176, WALLR - 660, FLOOR - 1176); rgb(c, (0.55, 0.42, 0.33)); c.fill_preserve(); c.stroke()
    c.arc(780, 1320, 8, 0, 2 * math.pi); rgb(c, INK); c.fill()
    # basin
    c.move_to(690, 1150); c.curve_to(700, 1215, 840, 1215, 850, 1150); c.close_path(); rgb(c, (0.88, 0.9, 0.94)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # faucet
    rgb(c, (0.72, 0.74, 0.78)); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(WALLR, 985); c.line_to(NOZ[0] + 10, 985); c.curve_to(NOZ[0], 985, NOZ[0], 990, NOZ[0], NOZ[1] - 6); c.stroke()
    rgb(c, INK); c.set_line_width(4); c.move_to(WALLR, 974); c.line_to(NOZ[0] + 10, 974); c.stroke()
    g = sensor_green(t)
    c.arc(NOZ[0] - 12, NOZ[1] - 14, 6, 0, 2 * math.pi); rgb(c, (0.2, 1, 0.4) if g else (1, 0.2, 0.2)); c.fill()
    # soap dispenser
    rounded(c, 840, 850, 60, 110, 12); rgb(c, (0.95, 0.95, 0.98)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.rectangle(850, 880, 40, 50); rgb(c, (0.6, 0.85, 0.65)); c.fill()
    c.rectangle(SOAPN[0] - 6, 958, 12, 12); rgb(c, INK); c.fill()

def water_fx(c, t):
    w = water(t)
    if not w: return
    rnd = random.Random(int(t * 30))
    if w in ("down", "chaos"):
        g = 1.6 if w == "chaos" else 1.0
        c.move_to(NOZ[0] - 8, NOZ[1])
        for k in range(12):
            y = NOZ[1] + k * 14; c.line_to(NOZ[0] - 8 + math.sin(t * 30 + k) * 3 * g, y)
        c.set_source_rgba(0.45, 0.75, 1.0, 0.85); c.set_line_width(14 * g); c.stroke()
        if w == "chaos":
            for i in range(14):
                a = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(60, 220)
                c.arc(NOZ[0] + math.cos(a) * sp, 1150 + math.sin(a) * sp * 0.6, rnd.uniform(4, 9), 0, 2 * math.pi)
                c.set_source_rgba(0.45, 0.75, 1.0, 0.8); c.fill()
    if w == "face":
        tx, ty = 640, 860
        c.move_to(NOZ[0] - 8, NOZ[1]); c.curve_to(NOZ[0] - 40, NOZ[1] - 40, tx + 60, ty, tx, ty)
        c.set_source_rgba(0.45, 0.75, 1.0, 0.9); c.set_line_width(24); c.stroke()
        for i in range(16):
            a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(20, 120)
            c.arc(tx + math.cos(a) * sp, ty + math.sin(a) * sp, rnd.uniform(5, 10), 0, 2 * math.pi); c.set_source_rgba(0.45, 0.75, 1.0, 0.85); c.fill()

def soap_fx(c, t, head):
    shots = [8.85] + ([15.7 + k * 0.45 for k in range(6)] if True else [])
    for st in shots:
        k = seg(t, st - 0.15, st)
        if 0 < k < 1:
            if st == 8.85: tx, ty = head[0] + 20, head[1] - 10
            else: tx, ty = SOAPN[0] - 120, 1150
            x = lerp(SOAPN[0], tx, k); y = lerp(SOAPN[1], ty, k) - math.sin(k * math.pi) * 30
            c.save(); c.translate(x, y); c.scale(1.3, 1); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore(); rgb(c, (0.7, 0.95, 0.75)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    if 15.7 <= t < 18.45:   # soap puddle growing
        a = seg(t, 15.7, 18.0)
        for i in range(int(a * 12)):
            c.arc(720 + (i * 37) % 150, 1140 - (i % 3) * 10, 14, 0, 2 * math.pi); rgb(c, (0.92, 1, 0.94)); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()

def foam(c, t, head, on):
    if not on: return
    for dx, dy, r in ((16, -14, 20), (34, -2, 15), (2, -30, 13), (30, -26, 11)):
        c.arc(head[0] + dx, head[1] + dy, r, 0, 2 * math.pi); rgb(c, (0.95, 1, 0.96)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()

def dryer_fx(c, t):
    if not dryer_on(t): return
    c.set_source_rgba(0.6, 0.7, 0.9, 0.8); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        x = DRY[0] + 30 + i * 18; ph = (t * 6 + i * 0.3) % 1
        c.move_to(x + math.sin(t * 30 + i) * 6, DRY[3] + 10 + ph * 60); c.line_to(x + math.sin(t * 30 + i + 1) * 6, DRY[3] + 50 + ph * 60); c.stroke()

def fly(c, t):
    if not (10.1 <= t < 11.2): return
    k = seg(t, 10.1, 10.45)
    if t < 10.45: x = lerp(760, DRYOUT[0], k) + math.sin(t * 30) * 20; y = 860 + math.sin(t * 25) * 40 + k * 160
    else:
        u = seg(t, 10.45, 11.2); x = DRYOUT[0] + u * 600 + math.sin(t * 40) * 10; y = DRYOUT[1] + 40 + u * 300
    c.arc(x, y, 12, 0, 2 * math.pi); rgb(c, INK); c.fill()
    for s_ in (-1, 1):
        c.save(); c.translate(x, y - 10); c.rotate(s_ * (0.5 + math.sin(t * 90) * 0.4)); c.scale(1, 0.5)
        c.arc(s_ * 15, 0, 14, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.85, 0.9, 1, 0.8); c.fill()

def curl_drips(c, t, curl):
    if not (11.9 <= t < 13.2): return
    for i in range(4):
        k = ((t * 1.6) + i / 4) % 1
        c.save(); c.translate(curl[0] - 30 + i * 12, curl[1] + 10 + k * 140); c.scale(0.8, 1)
        S4_drop(c, 7, 1 - k); c.restore()
def S4_drop(c, r, a):
    c.move_to(0, -r * 1.9); c.curve_to(r, -r * 0.5, r, r, 0, r); c.curve_to(-r, r, -r, -r * 0.5, 0, -r * 1.9)
    c.set_source_rgba(0.45, 0.75, 1.0, a); c.fill()

def phone_photo(c, t, hand):
    if not (14.05 <= t < 14.75): return
    x, y = hand[0], hand[1] - 40
    c.save(); c.translate(x, y); c.scale(1.5, 1.5); c.translate(-x, -y)
    rounded(c, x - 34, y - 55, 68, 110, 10); rgb(c, (0.12, 0.12, 0.16)); c.fill()
    rounded(c, x - 28, y - 48, 56, 92, 6); rgb(c, (0.85, 0.92, 1)); c.fill()
    c.arc(x, y - 4, 20, 0, 2 * math.pi); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    c.arc(x, y - 8, 19, math.pi, 2 * math.pi); c.close_path(); rgb(c, (0.15, 0.4, 0.85)); c.fill()
    for dx in (-8, 8): rounded(c, x + dx - 7, y - 6, 14, 9, 3); rgb(c, INK); c.fill()
    c.set_line_width(2.5); c.arc(x, y - 2, 8, 0.4, 2.7); c.stroke()
    c.restore()

def follow_outro(c, t):
    if t < 18.6: return
    a = smooth(seg(t, 18.6, 19.0))
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.05, 0.08, 0.12, 0.55 * a); c.fill()
    k = back_out(seg(t, 18.75, 19.1), 1.6)
    if k <= 0: return
    c.save(); c.translate(W / 2 + 60, 900); c.scale(k, k)
    rounded(c, -400, -150, 800, 300, 44); c.set_source_rgba(0, 0, 0, 0.3); c.fill()
    rounded(c, -410, -160, 800, 300, 44); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(92); e = c.text_extents("FOLLOW"); c.move_to(40 - e.width / 2 - e.x_bearing, -30); rgb(c, (0.95, 0.42, 0.1)); c.show_text("FOLLOW")
    c.set_font_size(44); s_ = "for a new ZIG story"; e = c.text_extents(s_); c.move_to(40 - e.width / 2 - e.x_bearing, 45); rgb(c, INK); c.show_text(s_)
    s_ = "every day"; e = c.text_extents(s_); c.move_to(40 - e.width / 2 - e.x_bearing, 100); c.show_text(s_)
    c.save(); c.translate(-300, -40); c.rotate(math.sin(t * 12) * 0.3)
    c.move_to(-34, 26); c.curve_to(-34, -40, 34, -40, 34, 26); c.line_to(44, 40); c.line_to(-44, 40); c.close_path()
    rgb(c, (1, 0.8, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke(); c.arc(0, 48, 10, 0, 2 * math.pi); c.fill(); c.restore()
    c.restore()
    # ZIG pops up below the card, pointing at it
    k2 = back_out(seg(t, 19.0, 19.35), 1.8)
    if k2 > 0:
        p = dict(view="side", face=1, x=260, eyes="happy", mouth="big", curl="heart", curl_t=19.2, aLs=150, aLe=-20, handL="point",
                 aRs=-30, aRe=40, tilt=math.sin(t * 4) * 6, bob=-abs(math.sin(t * 5)) * 10, blink=False)
        c.save(); c.translate(0, (1 - k2) * 900); Char("zig", 1.55).draw(c, p, 1880, t); c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.10, (1.45, 650, 1030), (1.55, 660, 1020), 0, "io"),
    (1.10, 2.50, (2.2, 690, 960), (2.35, 690, 955), 0.3, "io"),
    (2.50, 5.20, (1.0, 480, 1050), (1.05, 500, 1050), 0, "io"),
    (5.20, 7.00, (1.4, 640, 1030), (1.5, 650, 1020), 0, "io"),
    (7.00, 7.80, (2.3, 690, 950), (2.5, 680, 940), 0.3, "io"),
    (7.80, 9.30, (1.6, 720, 980), (1.75, 730, 960), 0.2, "io"),
    (9.30, 11.00, (1.45, 400, 1030), (1.55, 400, 1020), 0, "io"),
    (11.00, 12.60, (2.0, 320, 900), (2.15, 320, 890), 0.3, "io"),
    (12.60, 14.10, (1.3, 280, 1030), (1.38, 260, 1020), 0, "io"),
    (14.10, 14.70, (2.6, 150, 760), (2.8, 150, 750), 0.3, "io"),
    (14.70, 15.40, (1.3, 220, 1030), (1.35, 200, 1030), 0, "io"),
    (15.40, 17.20, (1.0, 480, 1050), (1.06, 500, 1050), 0, "io"),
    (17.20, 18.60, (1.15, 330, 1040), (1.25, 300, 1030), 0, "io"),
    (18.60, 22.00, (1.0, 480, 1050), (1.02, 480, 1050), 0, "io"),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    t0, t1, a, b, dof, ease = s; k = smooth(seg(t, t0, t1))
    z, cx, cy = (lerp(p_, q_, k) for p_, q_ in zip(a, b))
    return z, cx + math.sin(t * 1.3) * 2.5, cy + math.cos(t * 1.1) * 2
def shake(t):
    sh = 0
    for w_, amp in ((3.15, 8), (7.22, 12), (8.85, 8), (10.45, 10), (15.6, 12)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    if 15.6 <= t < 18.45: sh += 2.5
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

_BG = {}
def frame_one(c, t):
    s = shot_at(t); c.set_source_rgb(0, 0, 0); c.paint()
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    if "bg" not in _BG: _BG["bg"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    bg = _BG["bg"]; bc = cairo.Context(bg); bc.set_source_rgb(0, 0, 0); bc.paint()
    bc.save(); world(bc, z, cx, cy); room(bc, t); bc.restore()
    c.set_source_surface(S4.blur_surface(bg, s[4]), 0, 0); c.paint()
    c.save(); world(c, z, cx, cy)
    zp = zig_pose(t)
    if rex_visible(t):
        rp = rex_pose(t); S4.shadow(c, rp["x"]) if False else None
        c.save(); c.translate(rp["x"], FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        rex.draw(c, rp, FLOOR, t)
    zi = None
    if zp["x"] > -200 and t < 18.6:
        c.save(); c.translate(zp["x"], FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        if t >= 14.9:   # outside the door: clip to corridor side when passing / peeking
            zi = zig.draw(c, zp, FLOOR, t)
        else:
            zi = zig.draw(c, zp, FLOOR, t)
        foam(c, t, zi["head"], 8.85 <= t < 13.0)
        curl_drips(c, t, zi["curl"])
        phone_photo(c, t, zi["handL"])
    counter(c, t)
    water_fx(c, t); dryer_fx(c, t); fly(c, t)
    soap_fx(c, t, zi["head"] if zi else (700, 860))
    if zi: S4.impact(c, t, 7.22, (zi["head"][0] + 50, zi["head"][1]), (0.6, 0.85, 1))
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.35)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    follow_outro(c, t)
    caption(c, t, ["When automatic sensors", "don't see you"], y0=130)

BLUR_WINDOWS = [(3.1, 3.2), (7.2, 7.3), (13.7, 13.9)]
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/r_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
