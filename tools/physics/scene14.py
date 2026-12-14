"""ZIG ep8 v2: 'Who gets the LAST slice?' — new storytelling: flash-forward hook, a beat every ~1.5 s, 3 escalating twists.
1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene10 as S10
import scene12 as S12

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S12.FLOOR; TOP = S12.TOP
FAN = (560, 300)
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
CATC = (0.98, 0.66, 0.3)
def K(t, **d): return (t, d)

# ---------------- slice path ----------------
def slice_state(t):
    """returns (x, y, ang, owner) ; owner in table/zig/rex/air/cat/mia"""
    if t < 1.9: return (540, TOP - 40, 0.0, "table")
    if t < 4.2: return (None, None, 0.0, "tug")
    if t < 4.7:
        k = ease_out(seg(t, 4.2, 4.7)); return (lerp(470, FAN[0] + 120, k), lerp(TOP - 200, FAN[1] + 30, k), t * 14, "air")
    if t < 6.0:
        a = (t - 4.7) * 13; return (FAN[0] + math.cos(a) * 150, FAN[1] + 30 + math.sin(a) * 26, a + 1.6, "air")
    if t < 6.9:
        k = seg(t, 6.0, 6.9); return (lerp(FAN[0] + 150, 1190, k), lerp(FAN[1] + 40, FLOOR - 600, k) - math.sin(k * math.pi) * 80, t * 10, "air")
    if t < 8.1: return (None, None, 0.0, "zig")
    if t < 10.2: return (None, None, 0.0, "cat")
    if t < 10.9:
        k = seg(t, 10.2, 10.9); return (lerp(280, 200, k), lerp(FLOOR - 120, FLOOR - 560, k) - math.sin(k * math.pi) * 380, t * 16, "air")
    return (None, None, 0.0, "mia")

# ---------------- cat ----------------
FRIDGE_TOP = (1240, FLOOR - 900)
def cat_xy(t):
    """position of cat feet; returns (x, y, face, running) or None"""
    if t < 7.55: return (FRIDGE_TOP[0], FRIDGE_TOP[1], -1, False)        # waiting on the fridge the whole time
    if t < 8.1:   # leaps at ZIG's raised hand
        k = seg(t, 7.55, 8.1); return (lerp(FRIDGE_TOP[0], 1080, k), lerp(FRIDGE_TOP[1], FLOOR - 820, k) - math.sin(k * math.pi) * 160, -1, False)
    if t < 8.4:
        k = seg(t, 8.1, 8.4); return (lerp(1080, 860, k), lerp(FLOOR - 820, FLOOR, ease_in(k)), -1, False)
    if t < 9.8: return (lerp(860, 300, seg(t, 8.4, 9.8)), FLOOR, -1, True)
    return (300, FLOOR, -1, False)
def cat(c, x, y, face, t, running, holding):
    c.save(); c.translate(x, y); c.scale(face * 1.35, 1.35)
    c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, INK); c.set_line_width(7)
    ph = t * 26 if running else 0
    for i, lx in enumerate((-28, -14, 18, 32)):
        sw = math.sin(ph + i * 1.6) * (16 if running else 0)
        c.move_to(lx, -30); c.line_to(lx + sw, 0); c.stroke()
    c.move_to(-40, -44); c.curve_to(-70, -60, -78, -100 + math.sin(t * 8) * 8, -60, -110); c.stroke()   # tail
    c.save(); c.translate(0, -44); c.scale(1, 0.55); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
    rgb(c, CATC); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    hx, hy = 46, -70
    for ex in (-14, 14):
        c.move_to(hx + ex - 10, hy - 16); c.line_to(hx + ex, hy - 40); c.line_to(hx + ex + 10, hy - 16); c.close_path()
        rgb(c, CATC); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.arc(hx, hy, 26, 0, 2 * math.pi); rgb(c, CATC); c.fill_preserve(); rgb(c, INK); c.stroke()
    for ex in (-8, 10):
        c.arc(hx + ex, hy - 4, 4.5, 0, 6.28); rgb(c, INK); c.fill()
    c.move_to(hx + 26, hy + 4); c.line_to(hx + 46, hy); c.move_to(hx + 26, hy + 8); c.line_to(hx + 46, hy + 10); c.set_line_width(2.5); c.stroke()
    c.restore()
    if holding: S12.slice_(c, x + face * 100, y - 80, 1.4 * face, 0.7)

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=330, face=1, eyes="smug", mouth="flat", lid=0.4),
    K(1.9, eyes="wide", esc=1.3, mouth="o", lid=0, curl="excl", curl_t=1.9),
    K(2.3, eyes="smug", esc=1.0, mouth="flat", lid=0.45, curl="spiral"),
    K(3.0, eyes="squeeze", mouth="gape", mopen=0.5),
    K(4.2, eyes="wide", esc=1.3, mouth="o", lid=0, lookY=-1, look=0.3, curl="excl", curl_t=4.2),
    K(6.0, eyes="wide", mouth="gape", mopen=0.8, lookY=-0.3, look=1),
    K(7.4, eyes="happy", esc=1.0, mouth="big", mopen=0, lookY=0, look=0, curl="heart", curl_t=7.4),
    K(8.1, eyes="wide", esc=1.4, mouth="gape", mopen=0.9, curl="excl", curl_t=8.1),
    K(8.4, eyes="squeeze", esc=1.0, mouth="gape", face=-1),
    K(10.2, eyes="wide", esc=1.3, mouth="o", curl="heart", curl_t=10.2),
    K(10.4, eyes="squeeze", esc=1.0, mouth="o"),
    K(12.2, eyes="wide", esc=1.3, mouth="gape", mopen=0.9, face=-1, look=0),
    K(13.4, eyes="squeeze", esc=1.0, mouth="o", mopen=0.4),
]
def zig_air(t):
    """(x, floor_y, rot) — ZIG's feet position while diving over REX and the table"""
    if 6.0 <= t < 6.9:
        k = seg(t, 6.0, 6.9); return lerp(330, 470, k), FLOOR - math.sin(min(k * 1.3, 1) * math.pi * 0.5) * 520, 68 * smooth(seg(t, 6.0, 6.35))
    if 6.9 <= t < 7.4:
        k = smooth(seg(t, 6.9, 7.4)); return lerp(470, 1000, k), FLOOR - (1 - k) * 520, 68 * (1 - k)
    return None
def zig_x(t):
    if t < 6.0: return 330
    if t < 8.4: return 1000
    if t < 10.3: return lerp(1000, 400, seg(t, 8.4, 10.3))
    return lerp(400, 360, seg(t, 10.4, 10.7))
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = zig_x(t) or 330
    p["handR"] = "grab"; p["handL"] = "relax"
    if 1.6 <= t < 1.9:   # hand shoots to the slice
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (lerp(420, 512, seg(t, 1.6, 1.9)), TOP - 30))
    elif 1.9 <= t < 3.0:
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (512, TOP - 30)); p["bob"] = math.sin(t * 40) * 2
    elif 3.0 <= t < 4.2:   # tug of war
        k = smooth(seg(t, 3.0, 4.1)); p["lean"] = -18 * k
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (lerp(512, 450, k) + math.sin(t * 30) * 4, TOP - 30 - 40 * k))
    elif 4.2 <= t < 6.0:
        p["lean"] = -10 if t < 4.5 else 0; p["aRs"], p["aRe"], p["handR"] = 150, -20, "open"
    elif 6.0 <= t < 7.4:   # the dive (flash-forward moment)
        p["aRs"], p["aRe"], p["handR"] = 175, 0, "grab"; p["aLs"], p["aLe"] = 165, 0
        p["lLh"], p["lLk"], p["lRh"], p["lRk"] = -10, -40, -25, -20
    elif 7.4 <= t < 8.1:   # triumphant, slice held high
        p["aRs"], p["aRe"], p["handR"] = 165, -10, "grab"
    if 8.4 <= t < 10.2: walk(p, t * 16, 30); p["lean"] = 14
    if 10.2 <= t < 10.4: p["lean"] = -20
    if 10.4 <= t < 12.2:   # bonk -> sitting dazed
        p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80, lean=-10)); p["rot"] = math.sin(t * 6) * 4
    if 12.2 <= t < 13.4: p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80, lean=-10))
    if t >= 13.4:   # faints backwards
        p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)); p["rot"] = 70 * ease_out(seg(t, 13.4, 13.8))
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = -150, 0, -150, 0
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=750, face=-1, eyes="smug", mouth="flat", lid=0.4),
    K(1.9, eyes="wide", esc=1.3, mouth="o", lid=0),
    K(2.3, eyes="smug", esc=1.0, mouth="flat", lid=0.45),
    K(3.0, eyes="squeeze", mouth="gape", mopen=0.5),
    K(4.2, eyes="wide", esc=1.3, mouth="o", lid=0, lookY=-1, look=0.3),
    K(6.0, eyes="wide", mouth="gape", mopen=0.8, lookY=0, look=0),
    K(7.0, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(8.7, eyes="squeeze", mouth="gape", face=-1),
    K(12.2, eyes="wide", esc=1.3, mouth="gape", mopen=0.9),
    K(13.4, eyes="squeeze", esc=1.0, mouth="o", mopen=0.4),
]
def rex_x(t):
    if t < 8.7: return 750 + (math.sin(t * 7) * 30 if t >= 7.3 else 0)
    if t < 10.4: return lerp(750, 470, seg(t, 8.7, 10.4))
    return 470
def rex_pose(t):
    p = pose_at(RK, t); p["x"] = rex_x(t); p["handL"] = "grab"
    if 1.6 <= t < 1.9:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (lerp(660, 568, seg(t, 1.6, 1.9)), TOP - 30))
    elif 1.9 <= t < 3.0:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (568, TOP - 30)); p["bob"] = math.sin(t * 40 + 1) * 2
    elif 3.0 <= t < 4.2:
        k = smooth(seg(t, 3.0, 4.1)); p["lean"] = -18 * k
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (lerp(568, 640, k) - math.sin(t * 30) * 4, TOP - 30 - 40 * k))
    elif 4.2 <= t < 6.2:
        p["aLs"], p["aLe"], p["handL"] = 150, -20, "open"
    elif 6.2 <= t < 7.0:   # jumps up after the slice as ZIG flies over him
        k = seg(t, 6.2, 7.0); p["face"] = 1; p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 160, 0; p["handL"] = p["handR"] = "open"
        p["lift"] = math.sin(k * math.pi) * 200; p["lLk"] = p["lRk"] = -40 * math.sin(k * math.pi)
    elif 7.0 <= t < 8.7:   # box on head, stumbling blind
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 80, 10, 70, 20; p["handL"] = p["handR"] = "open"; p["rot"] = math.sin(t * 7) * 6
        walk(p, t * 8, 10)
    if 8.7 <= t < 10.4: walk(p, t * 16 + 1, 30); p["lean"] = 14
    if t >= 10.4:
        p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80, lean=-10)); p["rot"] = math.sin(t * 6 + 1) * 4
    if t >= 13.4: p["rot"] = 70 * ease_out(seg(t, 13.4, 13.8)); p["aLs"], p["aLe"], p["aRs"], p["aRe"] = -150, 0, -150, 0
    return p
def rex_box_on_head(t): return t >= 7.3

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-400, face=1, eyes="open", mouth="smile"),
    K(9.6, x=-400),
    K(10.2, x=140, eyes="wide", esc=1.2, mouth="o"),
    K(10.9, eyes="happy", esc=1.0, mouth="big"),
    K(11.2, curl="heart", curl_t=11.2, blush=0.6),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 9.6 <= t < 10.2: walk(p, (t - 9.6) * 10, 18)
    if t >= 10.85: p["aRs"], p["aRe"], p["handR"] = 55, -75, "grab"
    if 11.3 <= t < 12.5: p["mouth"] = "o"; p["mopen"] = 0.3 + 0.3 * abs(math.sin(t * 14))
    return p

# ---------------- set pieces ----------------
def fan(c, t):
    x, y = FAN
    c.rectangle(x - 6, -400, 12, y + 400); rgb(c, INK); c.fill()
    spd = 6 + 30 * seg(t, 4.2, 4.7) - 20 * seg(t, 6.0, 7.0)
    a0 = t * spd
    for i in range(4):
        a = a0 + i * math.pi / 2
        c.save(); c.translate(x, y); c.scale(1, 0.22); c.rotate(a)
        rounded(c, 20, -24, 230, 48, 22); rgb(c, (0.55, 0.38, 0.26)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.restore()
    c.arc(x, y, 30, 0, 2 * math.pi); rgb(c, (0.85, 0.85, 0.88)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
def lightning(c, a, b, t):
    if not (2.0 <= t < 3.0): return
    c.save(); c.set_line_width(7)
    pts = [a]; rnd = random.Random(int(t * 15))
    for j in range(1, 8): pts.append((lerp(a[0], b[0], j / 8), lerp(a[1], b[1], j / 8) + rnd.uniform(-26, 26)))
    pts.append(b); c.move_to(*pts[0])
    for q in pts[1:]: c.line_to(*q)
    c.set_source_rgba(1, 0.9, 0.2, 1); c.stroke(); c.restore()
def speedlines(c, x, y, dirx=1, n=7):
    c.set_source_rgba(0, 0, 0, 0.32); c.set_line_width(6)
    for i in range(n):
        yy = y - 240 + i * 70; c.move_to(x + dirx * 120, yy); c.line_to(x + dirx * (420 + (i % 3) * 80), yy); c.stroke()
def dust(c, t, x, t0):
    k = seg(t, t0, t0 + 0.6)
    if not (0 < k < 1): return
    for i in range(6):
        c.arc(x + (i - 2.5) * 50 * (0.5 + k), FLOOR - 20 - k * 40, 24 * (1 - k * 0.5), 0, 6.28); c.set_source_rgba(0.6, 0.55, 0.5, 0.6 * (1 - k)); c.fill()

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.00, (1.9, 540, 1010), (2.2, 540, 1030)),
    (2.00, 3.00, (1.45, 540, 860), (1.55, 540, 860)),
    (3.00, 4.20, (1.25, 540, 980), (1.15, 540, 960)),
    (4.20, 6.00, (0.95, 700, 760), (1.0, 700, 740)),
    (6.00, 7.40, (0.85, 720, 980), (0.88, 760, 980)),
    (7.40, 8.40, (1.3, 1060, 960), (1.38, 1060, 960)),
    (8.40, 10.20, (0.85, 620, 1100), (0.88, 520, 1100)),
    (10.20, 11.20, (1.1, 320, 1080), (1.15, 300, 1080)),
    (11.20, 12.40, (1.9, 170, 900), (2.0, 170, 890)),
    (12.40, 13.40, (1.15, 330, 1080), (1.2, 320, 1080)),
    (13.40, 15.00, (1.0, 330, 1100), (1.0, 330, 1100)),
    (15.00, 99.0, (0.9, 480, 1100), (0.9, 480, 1100)),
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
    for w_, amp in ((1.9, 14), (4.2, 10), (7.0, 16), (10.2, 18), (13.75, 12)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def scene(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    S12.kitchen(c, t)
    fan(c, t)
    S12.box(c, 540, TOP, 240) if t < 6.85 else None
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    # REX
    rp = rex_pose(t); ri = rex.draw(c, rp, FLOOR, t)
    # ZIG (in the air during the dive)
    zp = zig_pose(t); air = zig_air(t)
    if air: zp["x"] = air[0]; zp["rot"] = air[2]; zi = zig.draw(c, zp, air[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    S12.table_front(c)
    if t < 6.85: S12.box_base(c, 540, TOP, 240)
    if rex_box_on_head(t):
        hp = ri["head"]; k = seg(t, 7.0, 7.3)
        c.save(); c.translate(hp[0], hp[1] - 30); c.rotate(math.sin(t * 5) * 0.08)
        c.rectangle(-120, -80, 240, 150); rgb(c, S12.BOX); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.arc(0, -5, 34, 0, 6.28); rgb(c, (0.85, 0.2, 0.2)); c.fill(); c.restore()
    elif 6.85 <= t < 7.3:
        k = seg(t, 6.85, 7.3); hp = ri["head"]
        c.save(); c.translate(lerp(540, hp[0], k), lerp(TOP - 60, hp[1] - 30, k) - math.sin(k * math.pi) * 260); c.rotate(k * 6)
        c.rectangle(-120, -80, 240, 150); rgb(c, S12.BOX); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke(); c.restore()
    # slice
    x, y, ang, own = slice_state(t)
    if own == "table": S12.slice_(c, x, y, 0.0, 0.9)
    elif own == "tug":
        hz, hr = zi["handR"], ri["handL"]
        if t >= 3.0:
            S12.slice_(c, hz[0] + 20, hz[1] - 20, -1.3, 0.9); S12.cheese(c, (hz[0] + 60, hz[1] - 20), (hr[0] - 10, hr[1] - 10), t)
        else: S12.slice_(c, 540, TOP - 40, 0.0, 0.9)
    elif own == "air": S12.slice_(c, x, y, ang, 0.9)
    elif own == "zig":
        h = zi["handR"]; S12.slice_(c, h[0], h[1] - 40, -0.3 if t >= 7.35 else -1.6, 0.9)
    elif own == "mia":
        h = mi["handR"]; S12.slice_(c, h[0] + 10, h[1] - 40, -0.3, 0.9, bite=0 if t < 11.5 else (1 if t < 12.0 else 2))
    cp = cat_xy(t)
    if cp: cat(c, cp[0], cp[1], cp[2], t, cp[3], 8.1 <= t < 10.2)
    # fx
    lightning(c, (zi["head"][0] + 50, zi["head"][1]), (ri["head"][0] - 50, ri["head"][1]), t)
    if 6.0 <= t < 6.95: speedlines(c, zi["hip"][0], zi["hip"][1] + 40, -1)
    if 8.4 <= t < 9.8 and cp: speedlines(c, cp[0], FLOOR - 160, 1, 4)
    if 8.4 <= t < 10.2: speedlines(c, zi["head"][0], zi["head"][1] + 100, 1, 4)
    if 7.4 <= t < 8.1: S4.heart_burst(c, t, (zi["head"][0], zi["head"][1] - 80), 7.4, 6)
    if 11.2 <= t < 12.4: S4.heart_burst(c, t, (mi["head"][0], mi["head"][1] - 80), 11.2, 8)
    if 10.4 <= t < 11.6:
        S10.stars(c, t, (zi["head"][0], zi["head"][1] - 110), 10.4); S10.stars(c, t, (ri["head"][0], ri["head"][1] - 130), 10.4)
    dust(c, t, 1000, 7.35); dust(c, t, 420, 10.4); dust(c, t, 420, 13.75)
    c.restore()

def banner(c, t, text, t0, t1):
    if not (t0 <= t < t1): return
    k = max(0.05, back_out(seg(t, t0, t0 + 0.2), 1.6))
    c.save(); c.translate(W / 2, 960); c.scale(k, k); c.rotate(-0.04)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(96)
    e = c.text_extents(text)
    rounded(c, -e.width / 2 - 50, -90, e.width + 100, 150, 30); rgb(c, YEL); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, 20); rgb(c, INK); c.show_text(text); c.restore()

def frame(c, t):
    if t < 1.6:   # FLASH-FORWARD: the dive in slow motion, then rewind
        if t < 1.2: ts = 6.5 + t * 0.32; z, cx, cy = 0.95 - t * 0.03, 790, 900
        else:       ts = 6.87 - (t - 1.2) / 0.4 * 6.87 * 0.98; z, cx, cy = 0.92, 790, 900   # fast rewind
        scene(c, ts, z, cx, cy)
        if t >= 1.2:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.12, 0.2, 0.35); c.fill()
            c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.5)
            for i in range(0, H, 34): c.move_to(0, i + (t * 900) % 34); c.line_to(W, i + (t * 900) % 34); c.stroke()
            banner(c, t, "10 SECONDS EARLIER…", 1.2, 1.6)
    else:
        s = shot_at(t); z, cx, cy = cam(t, s); dx, dy = shake(t)
        scene(c, t, z, cx + dx / z, cy + dy / z)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Who gets the", "LAST slice? 🍕".replace(" 🍕", "")], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e8b_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
