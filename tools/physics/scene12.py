"""ZIG ep8: 'ZIG vs REX: the last slice' — kitchen. 1080x1920 @30, 22 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene10 as S10

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FLOOR = 1500
TOP = FLOOR - 380            # table top
TX0, TX1 = 400, 680           # table
ZX, RX = 330, 750             # ZIG / REX stand
DOORX = 40
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
CRUST = (0.93, 0.68, 0.35); CHEESE = (1.0, 0.85, 0.35); PEP = (0.8, 0.18, 0.15); BOX = (0.86, 0.72, 0.52)
def K(t, **d): return (t, d)

# ---------------- props ----------------
def slice_(c, x, y, ang=0.0, s=1.0, bite=0, half=False):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    tip = 120 if not half else 60
    c.move_to(-48, -10); c.line_to(48, -10); c.line_to(0, tip); c.close_path()
    rgb(c, CHEESE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    rounded(c, -56, -26, 112, 26, 13); rgb(c, CRUST); c.fill_preserve(); rgb(c, INK); c.stroke()
    for px, py in ((-16, 18), (14, 40), (-2, 70))[: (2 if half else 3)]:
        c.arc(px, py, 10, 0, 2 * math.pi); rgb(c, PEP); c.fill()
    if bite:
        c.set_operator(cairo.OPERATOR_CLEAR) if False else None
        rgb(c, (0.98, 0.93, 0.8))
        for k in range(bite):
            c.arc(-6 + k * 14, tip - 8, 16, 0, 2 * math.pi); c.fill()
    c.restore()

def pizza_full(c, x, y, s=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.arc(0, 0, 110, 0, 2 * math.pi); rgb(c, CRUST); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.arc(0, 0, 92, 0, 2 * math.pi); rgb(c, CHEESE); c.fill()
    rnd = random.Random(3)
    for i in range(8):
        a = rnd.random() * 6.28; r = rnd.uniform(20, 70)
        c.arc(math.cos(a) * r, math.sin(a) * r, 12, 0, 2 * math.pi); rgb(c, PEP); c.fill()
    c.set_line_width(3); rgb(c, INK, 0.4)
    for k in range(4):
        a = k * math.pi / 4; c.move_to(math.cos(a) * 92, math.sin(a) * 92); c.line_to(-math.cos(a) * 92, -math.sin(a) * 92); c.stroke()
    c.restore()

def box_base(c, x, y, w=240):
    c.rectangle(x - w / 2, y - 26, w, 26); rgb(c, BOX); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
def box(c, x, y, w=240, lid=0.0, label=True):
    """lid standing up behind (drawn before the characters so hands show in front)"""
    c.rectangle(x - w / 2, y - 26 - 150, w, 150); rgb(c, tuple(v * 0.92 for v in BOX)); c.fill_preserve(); rgb(c, INK); c.stroke()
    if label:
        c.arc(x, y - 100, 40, 0, 2 * math.pi); rgb(c, (0.85, 0.2, 0.2)); c.fill()
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30)
        e = c.text_extents("PIZZA"); c.move_to(x - e.width / 2 - e.x_bearing, y - 90); rgb(c, WHITE); c.show_text("PIZZA")

def kitchen(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.99, 0.9, 0.7)); c.fill()
    # tiles band
    for x in range(-1200, 2400, 70):
        for y in range(FLOOR - 560, FLOOR - 300, 70):
            c.rectangle(x, y, 70, 70); rgb(c, (0.85, 0.93, 0.92) if ((x + y) // 70) % 2 else (0.95, 0.98, 0.97)); c.fill()
    # counter + cabinets behind on right
    c.rectangle(860, FLOOR - 300, 1400, 300); rgb(c, (0.62, 0.45, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.rectangle(840, FLOOR - 330, 1440, 30); rgb(c, (0.9, 0.9, 0.92)); c.fill_preserve(); rgb(c, INK); c.stroke()
    for x in range(880, 2200, 200):
        c.rectangle(x, FLOOR - 270, 170, 240); rgb(c, INK); c.set_line_width(4); c.stroke()
        c.arc(x + 150, FLOOR - 160, 7, 0, 6.28); c.fill()
    # fridge right
    rounded(c, 1080, FLOOR - 900, 300, 900, 20); rgb(c, (0.92, 0.94, 0.97)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(1080, FLOOR - 560); c.line_to(1380, FLOOR - 560); c.stroke()
    # window
    rounded(c, 700, FLOOR - 1080, 300, 300, 10); rgb(c, (0.62, 0.84, 0.98)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(850, FLOOR - 1080); c.line_to(850, FLOOR - 780); c.move_to(700, FLOOR - 930); c.line_to(1000, FLOOR - 930); c.stroke()
    c.arc(780, FLOOR - 1010, 30, 0, 6.28); rgb(c, (1, 1, 1), 0.8); c.fill()
    # clock
    c.arc(330, FLOOR - 1000, 70, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for a, l in ((t * 0.6, 50), (t * 6.28, 58)):
        c.move_to(330, FLOOR - 1000); c.line_to(330 + math.sin(a) * l, FLOOR - 1000 - math.cos(a) * l); c.set_line_width(5); c.stroke()
    # door left
    c.rectangle(DOORX - 140, FLOOR - 820, 280, 820); rgb(c, (0.3, 0.22, 0.18)); c.fill()
    o = door_open(t)
    c.save(); c.translate(DOORX - 140, FLOOR - 820)
    c.rectangle(0, 0, 280 * (1 - 0.82 * o), 820); rgb(c, (0.72, 0.5, 0.33)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.arc(280 * (1 - 0.82 * o) - 34, 430, 12, 0, 6.28); rgb(c, YEL); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    c.restore()
    c.rectangle(DOORX - 140, FLOOR - 820, 280, 820); rgb(c, INK); c.set_line_width(7); c.stroke()
    # floor
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.78, 0.62, 0.48)); c.fill()
    for x in range(-3000, 6000, 160):
        c.move_to(x, FLOOR); c.line_to(x, FLOOR + 900); c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3); c.stroke()

def table_front(c):
    c.rectangle(TX0 - 30, TOP, TX1 - TX0 + 60, 34); rgb(c, (0.95, 0.55, 0.45)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for lx in (TX0, TX1 - 30):
        c.rectangle(lx, TOP + 34, 30, FLOOR - TOP - 34); rgb(c, (0.55, 0.38, 0.26)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()

def door_open(t):
    if t < 5.2: return 0
    if t < 5.6: return ease_out(seg(t, 5.2, 5.6))
    if t < 7.2: return 1
    return 1 - smooth(seg(t, 7.2, 7.8))

# ---------------- ZIG ----------------
SLICE0 = (540, TOP - 40)
ZK = [
    K(0.0, x=ZX, face=1, eyes="wide", esc=1.1, mouth="o", curl="excl", curl_t=0.0, lean=12),
    K(1.3, eyes="smug", mouth="flat", lid=0.45, esc=1.0, lean=4, curl="spiral"),
    K(2.6, look=0.6),
    K(3.2, eyes="wide", esc=1.25, lid=0, mouth="big", curl="excl", curl_t=3.2, look=1),
    K(4.4, eyes="smug", mouth="smug", lid=0.3, esc=1.0, look=0),
    K(5.2, eyes="happy", mouth="gape", mopen=0.9, lid=0),
    K(5.55, eyes="wide", esc=1.4, mouth="o", mopen=0.4, curl="excl", curl_t=5.55),
    K(6.1, face=-1, esc=1.0, eyes="happy", mouth="smile", blush=0.9, curl="heart", curl_t=6.2),
    K(6.4, x=ZX),
    K(7.3, x=200),
    K(8.6, x=200, eyes="happy", mouth="big"),
    K(9.0, eyes="open", mouth="flat", blush=0.3, curl="droop", curl_t=9.0, lid=0.35),
    K(15.6, x=200, eyes="wide", esc=1.2, mouth="o", lid=0),
    K(16.1, eyes="happy", esc=1.0, mouth="big", blush=0.9, curl="heart", curl_t=16.1),
]
def zig_pose(t):
    p = pose_at(ZK, t)
    p["handR"] = "grab"
    if t < 1.3:   # hand creeping toward slice
        tgt = (lerp(420, 505, smooth(seg(t, 0.0, 1.3))), TOP - 30)
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", tgt); p["handR"] = "open"
    elif t < 3.2:
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (505, TOP - 30)); p["handR"] = "open"
        p["bob"] = math.sin(t * 3) * 2
    elif t < 4.4:   # points at the window behind REX
        p["aRs"], p["aRe"], p["handR"] = 120, -5, "point"
        p["aLs"], p["aLe"] = -40, -30
    elif t < 5.2:   # grabs slice and lifts it to mouth
        k = smooth(seg(t, 4.4, 4.75))
        tgt = (lerp(520, 470, k), lerp(TOP - 40, TOP - 330, smooth(seg(t, 4.75, 5.2))))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", tgt)
    elif t < 6.1:
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (470, TOP - 330))
    if 6.4 <= t < 7.3: walk(p, (t - 6.4) * 9, 18)
    if 6.1 <= t < 8.4:   # offers slice to MIA
        p["aRs"], p["aRe"] = 95, 0
    if 8.4 <= t < 15.6:
        p["aRs"], p["aRe"], p["handR"] = -20, -10, "relax"
        p["aLs"], p["aLe"] = -10, -60   # hand on belly
    if 9.0 <= t < 10.0: p["squash"] = 0.04 * math.sin(t * 40)   # tummy rumble
    if t >= 16.1: p["aRs"], p["aRe"], p["handR"] = 55, -75, "grab"
    return p
def zig_has_slice(t): return 4.55 <= t < 7.75

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-300, face=1, eyes="open", mouth="smile"),
    K(5.3, x=-300),
    K(6.2, x=10),
    K(6.6, eyes="happy", mouth="big"),
    K(7.75, curl="heart", curl_t=7.75, blush=0.7),
    K(8.4, eyes="happy", mouth="o"),
    K(10.0, eyes="happy", mouth="smile"),
    K(15.2, eyes="open", mouth="smile", look=0.3),
    K(16.1, eyes="happy", mouth="big", curl="heart", curl_t=16.1),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 5.3 <= t < 6.2: walk(p, (t - 5.3) * 9, 18)
    if 7.75 <= t:
        p["aRs"], p["aRe"], p["handR"] = 55, -75, "grab"
    if 8.4 <= t < 9.6: p["mopen"] = 0.3 + 0.3 * abs(math.sin(t * 14)); p["mouth"] = "o"
    if 15.2 <= t < 16.1:   # tears slice in half and holds one out
        p["aLs"], p["aLe"], p["handL"] = -70, -70, "grab"
    if t >= 15.7: p["aLs"], p["aLe"] = 80, 5
    return p
def mia_slice(t):
    if t < 7.75: return None
    return 2 if t >= 9.6 else (1 if t >= 8.6 else 0)

# ---------------- REX ----------------
RK = [
    K(0.0, x=RX, face=-1, eyes="wide", esc=1.1, mouth="o", lean=12),
    K(1.3, eyes="smug", mouth="flat", lid=0.45, esc=1.0, lean=4),
    K(3.6, face=1, eyes="open", lid=0, mouth="o", look=0.5),
    K(9.4, face=-1, eyes="wide", esc=1.3, mouth="gape", mopen=0.7, look=0),
    K(10.1, eyes="smug", mouth="smug", lid=0.3, esc=1.0, mopen=0),
    K(12.4, eyes="happy", mouth="big", lid=0),
    K(14.6, eyes="squeeze", mouth="o", mopen=0.6),
    K(15.6, eyes="squeeze", mouth="flat", mopen=0),
]
def rex_pose(t):
    p = pose_at(RK, t)
    p["handL"] = "grab"
    if t < 1.3:
        tgt = (lerp(660, 575, smooth(seg(t, 0.0, 1.3))), TOP - 30)
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", tgt); p["handL"] = "open"
    elif t < 3.6:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (575, TOP - 30)); p["handL"] = "open"
        p["bob"] = math.sin(t * 3 + 1) * 2
    if 3.6 <= t < 9.4: p["lookY"] = -0.4
    if 10.1 <= t < 10.9:   # pulls a second box from under the table
        k = smooth(seg(t, 10.1, 10.9)); p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (lerp(640, 600, k), lerp(TOP + 200, TOP - 20, k)))
    if 10.9 <= t < 12.4:
        p["bob"] = -abs(math.sin(t * 9)) * 8; p["mouth"] = "big"; p["aRs"], p["aRe"] = -150, -20; p["handR"] = "open"
    if 12.4 <= t < 14.6:   # pulls slice up, cheese stretches
        k = smooth(seg(t, 12.4, 14.4)); p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (lerp(610, 680, k), lerp(TOP - 40, TOP - 330, k)))
        p["lean"] = -6 * k
    if t >= 14.6: p["aLs"], p["aLe"], p["handL"] = 60, 40, "open"; p["aRs"], p["aRe"], p["handR"] = -60, 40, "open"
    return p
def rex_head_pizza(t): return t >= 14.95

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.30, (1.5, 540, 1000), (1.65, 540, 1010)),
    (1.30, 3.20, (1.05, 540, 1060), (1.1, 540, 1060)),
    (3.20, 3.80, (2.2, 380, 860), (2.35, 380, 850)),
    (3.80, 4.40, (2.0, 760, 860), (2.1, 780, 860)),
    (4.40, 5.20, (1.7, 480, 1000), (1.85, 480, 980)),
    (5.20, 6.10, (1.0, 300, 1050), (1.0, 300, 1050)),
    (6.10, 8.40, (1.15, 200, 1050), (1.2, 160, 1050)),
    (8.40, 9.40, (1.9, 150, 900), (2.0, 160, 890)),
    (9.40, 10.10, (2.2, 760, 860), (2.4, 760, 850)),
    (10.10, 12.40, (1.25, 640, 1040), (1.3, 660, 1030)),
    (12.40, 14.60, (1.35, 640, 1000), (1.3, 650, 960)),
    (14.60, 15.60, (1.5, 740, 900), (1.6, 740, 890)),
    (15.60, 18.60, (0.95, 400, 1060), (1.0, 380, 1060)),
    (18.60, 22.0, (0.9, 480, 1100), (0.9, 480, 1100)),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    k = smooth(seg(t, s[0], s[1]))
    z, cx, cy = (lerp(a, b, k) for a, b in zip(s[2], s[3]))
    return z, cx + math.sin(t * 1.3) * 2.5, cy + math.cos(t * 1.1) * 2
def shake(t):
    sh = 0
    for w_, amp in ((5.55, 8), (14.95, 18)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def shadow(c, x):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
def tumbleweed(c, t):
    k = seg(t, 1.6, 3.2)
    if not (0 < k < 1): return
    x = lerp(-200, 1300, k); y = FLOOR - 40 - abs(math.sin(k * 18)) * 60
    c.save(); c.translate(x, y); c.rotate(k * 20)
    c.set_line_width(4); rgb(c, (0.6, 0.45, 0.25))
    for i in range(7):
        c.arc(math.cos(i) * 8, math.sin(i * 2) * 8, 34 - i * 2, i, i + 4); c.stroke()
    c.restore()
def glare(c, a, b, t):
    k = seg(t, 1.5, 3.1)
    if not (0 < k < 1): return
    c.save(); c.set_line_width(4)
    for i in range(3):
        y = a[1] - 20 + i * 18 + math.sin(t * 30 + i) * 4
        c.move_to(a[0] + 40, y)
        for j in range(1, 10):
            c.line_to(lerp(a[0] + 40, b[0] - 40, j / 9), y + (10 if j % 2 else -10))
        c.set_source_rgba(1, 0.2, 0.2, 0.8 * math.sin(k * math.pi)); c.stroke()
    c.restore()
def rumble(c, pos, t):
    if not (9.0 <= t < 10.0): return
    c.set_line_width(5); rgb(c, INK, 0.7)
    for i in range(3):
        r = 40 + i * 22 + (t * 120 % 22)
        c.arc(pos[0], pos[1], r, -0.6, 0.6); c.stroke(); c.arc(pos[0], pos[1], r, math.pi - 0.6, math.pi + 0.6); c.stroke()
def cheese(c, a, b, t):
    c.move_to(*a)
    mx = (a[0] + b[0]) / 2 + math.sin(t * 6) * 10
    c.curve_to(mx, a[1] - 20, mx, b[1] + 20, *b)
    rgb(c, INK); c.set_line_width(18); c.stroke_preserve(); rgb(c, CHEESE); c.set_line_width(12); c.stroke()

def frame_one(c, t):
    s = shot_at(t)
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    c.save(); world(c, z, cx, cy)
    kitchen(c, t)
    box(c, 540, TOP, 240)
    mp = mia_pose(t); shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); shadow(c, rp["x"]); ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    table_front(c)
    box_base(c, 540, TOP, 240)
    # slice on table / in ZIG hand / with MIA
    if t < 4.55: slice_(c, SLICE0[0], SLICE0[1], 0.0, 0.9)
    elif zig_has_slice(t):
        h = zi["handR"]; slice_(c, h[0] + 10, h[1] - 30, -0.4 if t < 6.1 else 1.3, 0.9)
    ms = mia_slice(t)
    if ms is not None:
        h = mi["handR"]
        if t < 15.2: slice_(c, h[0] + 10, h[1] - 40, -0.3, 0.9, bite=ms)
        else:
            slice_(c, h[0] + 10, h[1] - 40, -0.3, 0.9, half=True)
            if t >= 15.7:
                hz = mi["handL"] if t < 16.1 else zi["handR"]
                slice_(c, hz[0] + 10, hz[1] - 40, 0.3, 0.9, half=True)
    # REX's second pizza
    if t >= 10.1:
        if t < 10.9:
            k = smooth(seg(t, 10.1, 10.9)); bx, by = lerp(640, 600, k), lerp(TOP + 200, TOP - 30, k)
            c.rectangle(bx - 110, by - 30, 220, 30); rgb(c, BOX); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        elif t < 14.6:
            pizza_full(c, 610, TOP - 70, 0.9)
            if t >= 12.4:
                h = ri["handL"]; slice_(c, h[0], h[1] - 30, 0.4, 0.85); cheese(c, (610, TOP - 70), (h[0], h[1] - 10), t)
        elif t < 14.95:   # snap back: pizza flies up toward REX face
            k = ease_in(seg(t, 14.6, 14.95)); hp = ri["head"]
            pizza_full(c, lerp(610, hp[0], k), lerp(TOP - 70, hp[1], k) - math.sin(k * math.pi) * 200, 0.9, k * 8)
        else:
            hp = ri["head"]; slide = seg(t, 15.6, 18.4) * 120
            pizza_full(c, hp[0] + 6, hp[1] + slide, 0.95, 0.2)
    if 4.0 <= t < 6.1 and zig_has_slice(t) is False and False: pass
    if 6.6 <= t < 7.6: S4.heart_burst(c, t, (mp["x"], FLOOR - 650), 6.6, 7)
    if 16.1 <= t < 17.4: S4.heart_burst(c, t, ((zp["x"] + mp["x"]) / 2, FLOOR - 650), 16.1, 10)
    if 14.95 <= t < 16.2: S10.stars(c, t, (ri["head"][0], ri["head"][1] - 110), 14.95)
    rumble(c, (zi["hip"][0], zi["hip"][1] - 60), t)
    tumbleweed(c, t)
    glare(c, zi["head"], ri["head"], t)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When there's only", "one slice left"], y0=130)

def frame(c, t): frame_one(c, t)
def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); frame(cairo.Context(s), t); s.write_to_png(path)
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e8_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
