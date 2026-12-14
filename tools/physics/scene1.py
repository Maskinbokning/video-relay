"""Episode 1: 'The Line Cutter' — ZIG. Renders 1080x1920 @30fps."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(__file__))
from rig import *
from caption import caption

W, H, FPS = 1080, 1920, 30
DUR = 19.8
FLOOR = 1480
COUNTER_X, COUNTER_TOP = 640, 1150
SPRINK = (590, 238)
DETECT = (300, 240)

zig = Char("zig", 1.6); rex = Char("rex", 1.6); bar = Char("barista", 1.6)

COINS = [3.3, 3.85, 4.3, 4.7, 5.05, 5.35, 5.6, 5.8, 6.7]

# ---------------- camera ----------------
CAM = [(0.0, 1.22, 470, 1060), (0.9, 1.12, 540, 1040), (1.30, 1.12, 540, 1040), (1.42, 1.9, 330, 800),
       (2.6, 1.98, 330, 800), (3.0, 1.12, 540, 1040), (6.8, 1.16, 520, 1040), (9.6, 1.38, 400, 960),
       (10.25, 1.45, 380, 600), (11.05, 1.45, 380, 600), (11.22, 1.45, 590, 600), (11.5, 1.45, 590, 600),
       (11.95, 1.12, 540, 1040), (14.4, 1.12, 540, 1040), (16.0, 1.15, 480, 1040), (16.9, 1.22, 640, 1020),
       (18.30, 1.22, 640, 1020), (18.34, 1.9, 300, 420), (18.78, 1.9, 300, 420), (18.82, 1.95, 600, 800),
       (19.8, 2.05, 600, 790)]

def cam_at(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for a, b in zip(CAM, CAM[1:]):
        if a[0] <= t <= b[0]:
            k = smooth((t - a[0]) / (b[0] - a[0]))
            return tuple(lerp(x, y, k) for x, y in zip(a[1:], b[1:]))
    return CAM[-1][1:]

# ---------------- flame size ----------------
def flame_at(t):
    if t < 1.3: return 0
    f = 0.38 + 0.07 * sum(1 for c in COINS if t > c + 0.15)
    if t > 6.9: f += 0.75 * smooth(seg(t, 6.9, 9.8))
    if t > 9.8: f += 0.25 * smooth(seg(t, 9.8, 11.3))
    if t > 12.2: f *= 1 - smooth(seg(t, 12.2, 13.05))
    if t > 13.1: f = 0
    if t > 18.95: f = 0.5 * back_out(seg(t, 18.95, 19.2))
    return f

# ---------------- poses ----------------
ZK = [
    (0.0, dict(x=300, eyes="open", mouth="smile", curl="spiral", lean=6, lLh=18, lRh=-14, aLs=-14, aRs=14)),
    (0.42, dict(eyes="wide", mouth="o", curl="excl", curl_t=0.42, lean=-7, lLh=8, lRh=-6, aLs=20, aRs=-20, aLe=20, aRe=20)),
    (0.95, dict(eyes="happy", mouth="forced", lean=0, tilt=6, aLs=60, aLe=115, aRs=-6, aRe=-4, thumb=True, lLh=4, lRh=-4)),
    (1.30, dict(curl="flame", curl_t=1.30)),
    (2.75, dict(aLs=60, aLe=115)),
    (3.05, dict(aLs=6, aLe=4, thumb=False, tilt=3)),
    (7.8, dict(eyes="twitch")),
    (9.5, dict(lean=-3, tilt=0)),
    (11.55, dict(eyes="wide", mouth="o", lean=-5)),
    (12.4, dict(eyes="happy", mouth="smile", lean=0)),
    (13.15, dict(curl="heart", curl_t=13.15, mouth="bigsmile")),
    (14.9, dict(lean=0)), (15.3, dict(lean=-10)), (15.9, dict(lean=0)),
    (16.2, dict(x=300)), (17.0, dict(x=560, aLs=6, aLe=4)),
    (17.05, dict(aLs=70, aLe=25)),
    (17.25, dict(prop_l="bigcup")),
    (17.55, dict(aLs=100, aLe=152, tilt=-8)),
    (18.15, dict(aLs=100, aLe=152, tilt=-8)),
    (18.35, dict(aLs=55, aLe=70, tilt=0)),
    (18.80, dict(eyes="wide", mouth="flat", curl="excl", curl_t=18.80)),
    (18.95, dict(curl="flame", curl_t=18.95)),
    (19.12, dict(eyes="happy", mouth="forced")),
]

RK = [
    (-0.12, dict(x=-170, lean=12, lLh=34, lRh=-34, aLs=-50, aRs=60, aLe=10, aRe=10, mouth="smirk", face=1)),
    (0.60, dict(x=590, lean=-6, lLh=10, lRh=-10, aLs=-10, aRs=10)),
    (0.95, dict(lean=0, lLh=4, lRh=-4, aLs=8, aRs=-8, aLe=4, aRe=-4)),
    (3.0, dict(aLs=8, tilt=0)), (3.2, dict(aLs=72, aLe=12, tilt=10)),
    (6.85, dict(aLs=72, aLe=12, tilt=10)),
    (7.05, dict(tilt=0)),
    (7.25, dict(aRs=120, aRe=80, prop_r="phone", aLs=78, aLe=55, prop_l="finger", mouth="talk")),
    (11.5, dict(mouth="o")),
    (11.9, dict(wet=1)),
    (12.0, dict(capdroop=0, lean=0)),
    (12.8, dict(capdroop=1, lean=12, aLs=4, aLe=0, aRs=6, aRe=0, prop_l=None, mouth="sad", tilt=8)),
    (14.5, dict(face=1)),
    (14.6, dict(face=-1, x=590)),
    (16.8, dict(x=-260)),
]

BK = [
    (0.0, dict(x=910, face=-1, eyes="open", mouth="smile", aLs=50, aLe=40, aRs=-10, aRe=10)),
    (3.0, dict(mouth="flat")),
    (7.4, dict(brow=0.8)),
    (11.55, dict(eyes="wide", mouth="o", brow=0)),
    (12.4, dict(eyes="happy", mouth="bigsmile")),
    (15.6, dict(eyes="open", mouth="smile", aLs=50, aLe=40)),
    (16.3, dict(aLs=-40, aLe=80, prop_l="bigcup")),
    (16.75, dict(aLs=86, aLe=4)),
    (17.25, dict(prop_l=None, eyes="wink", mouth="smirk")),
    (17.5, dict(aLs=50, aLe=40)),
    (18.0, dict(eyes="open", mouth="smile")),
]

def walk_mod(p, t, t0, t1, rate=9.5, amp=26):
    if t0 <= t <= t1:
        walk_legs(p, (t - t0) * rate, amp)
    return p

def zig_pose(t):
    p = pose_at(ZK, t)
    p["flame"] = flame_at(t)
    if p.get("curl") == "flame" and p["flame"] <= 0.01 and t < 13.15: p["curl"] = "spiral"
    if 8.5 < t < 11.4:
        p["x"] = p.get("x", 300) + math.sin(t * 70) * 1.6 * smooth(seg(t, 8.5, 10))
    walk_mod(p, t, 16.2, 17.0, 11, 22)
    if 3.05 < t < 7.0: p["bob"] = math.sin(t * 3) * 1.5
    return p

def rex_pose(t):
    p = pose_at(RK, t)
    if 3.2 < t < 6.9:  # coin drops: hand dips
        for c in COINS:
            k = seg(t, c - 0.12, c + 0.08)
            if 0 < k < 1: p["aLe"] = p.get("aLe", 12) + math.sin(k * math.pi) * 18
    if 7.25 < t < 11.5:
        p["tilt"] = math.sin(t * 5) * 6 + 4; p["bob"] = abs(math.sin(t * 5)) * -4
        if 8.6 < t < 9.4: p["lean"] = -6 * math.sin(seg(t, 8.6, 9.4) * math.pi)  # laughs
    if t >= 14.6: walk_mod(p, t, 14.6, 16.8, 9, 24)
    return p

def bar_pose(t):
    p = pose_at(BK, t)
    if 4.0 < t < 6.6:  # tapping fingers
        p["aLe"] = 40 + abs(math.sin(t * 22)) * 10
    return p

# ---------------- background ----------------
def background(c, t):
    # wall
    g = cairo.LinearGradient(0, 230, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.98, 0.88, 0.74); g.add_color_stop_rgb(1, 0.96, 0.78, 0.62)
    c.rectangle(-400, 230, W + 800, FLOOR - 230); c.set_source(g); c.fill()
    # wainscot
    c.rectangle(-400, 1260, W + 800, FLOOR - 1260); c.set_source_rgb(0.80, 0.52, 0.38); c.fill()
    c.rectangle(-400, 1252, W + 800, 14); c.set_source_rgb(0.62, 0.38, 0.27); c.fill()
    # ceiling
    c.rectangle(-400, -600, W + 800, 830); c.set_source_rgb(0.93, 0.86, 0.78); c.fill()
    c.rectangle(-400, 222, W + 800, 12); c.set_source_rgb(0.78, 0.66, 0.56); c.fill()
    # window
    c.save(); rounded(c, 60, 520, 230, 360, 20); c.set_source_rgb(0.55, 0.38, 0.28); c.fill()
    g = cairo.LinearGradient(0, 540, 0, 860); g.add_color_stop_rgb(0, 0.55, 0.8, 0.98); g.add_color_stop_rgb(1, 0.85, 0.93, 1)
    rounded(c, 78, 538, 194, 324, 12); c.set_source(g); c.fill()
    for cx_, cy_, r_ in ((140, 640, 26), (175, 630, 32), (210, 645, 24)):
        c.arc(cx_ + (t * 6) % 300 - 40, cy_, r_, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.rectangle(170, 538, 10, 324); c.rectangle(78, 695, 194, 10); c.set_source_rgb(0.55, 0.38, 0.28); c.fill()
    c.restore()
    # menu board
    rounded(c, 640, 430, 400, 300, 16); c.set_source_rgb(0.45, 0.3, 0.22); c.fill()
    rounded(c, 654, 444, 372, 272, 10); c.set_source_rgb(0.16, 0.19, 0.18); c.fill()
    c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(5)
    for i in range(4):
        y = 495 + i * 58
        cup_icon(c, 690, y, 0.55)
        c.move_to(730, y); c.line_to(880 - (i % 2) * 40, y); c.stroke()
        c.arc(975, y, 10, 0, 2 * math.pi); c.stroke()
    # lamps
    for lx in (160, 820):
        c.set_source_rgb(0.3, 0.25, 0.22); c.set_line_width(4); c.move_to(lx, 234); c.line_to(lx, 330); c.stroke()
        rg = cairo.RadialGradient(lx, 360, 10, lx, 360, 260)
        rg.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.35); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.arc(lx, 360, 260, 0, 2 * math.pi); c.set_source(rg); c.fill()
        c.move_to(lx - 55, 370); c.curve_to(lx - 50, 320, lx + 50, 320, lx + 55, 370); c.close_path()
        c.set_source_rgb(0.95, 0.55, 0.25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.arc(lx, 372, 14, 0, math.pi); c.set_source_rgb(1, 0.95, 0.75); c.fill()
    # plant
    c.save(); c.translate(110, FLOOR)
    c.move_to(-45, 0); c.line_to(-55, -110); c.line_to(55, -110); c.line_to(45, 0); c.close_path()
    c.set_source_rgb(0.85, 0.45, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for a in range(-3, 4):
        sw = math.sin(t * 1.5 + a) * 3
        c.save(); c.translate(0, -110); c.rotate(math.radians(a * 22 + sw))
        c.move_to(0, 0); c.curve_to(-25, -60, -8, -130, 0, -150 + abs(a) * 15); c.curve_to(14, -110, 22, -50, 0, 0)
        c.set_source_rgb(0.3, 0.62, 0.4); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    c.restore()
    # floor
    c.rectangle(-400, FLOOR, W + 800, 900); c.set_source_rgb(0.62, 0.42, 0.3); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3)
    for i in range(-6, 14):
        c.move_to(540 + i * 140 - 300, FLOOR); c.line_to(540 + (i * 140 - 300) * 2.2, FLOOR + 900); c.stroke()
    c.rectangle(-400, FLOOR, W + 800, 10); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
    # ceiling fixtures
    sprinkler(c); detector(c, t)

def cup_icon(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-18, -20); c.line_to(18, -20); c.line_to(14, 20); c.line_to(-14, 20); c.close_path(); c.stroke()
    c.arc(22, -2, 9, -1.4, 1.4); c.stroke(); c.restore()

def sprinkler(c):
    x, y = SPRINK
    c.set_source_rgb(0.55, 0.57, 0.6); c.rectangle(x - 8, y - 6, 16, 22); c.fill()
    c.move_to(x - 26, y + 26); c.line_to(x + 26, y + 26); c.line_to(x + 12, y + 16); c.line_to(x - 12, y + 16); c.close_path()
    c.set_source_rgb(0.7, 0.72, 0.75); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.arc(x, y + 12, 7, 0, 2 * math.pi); c.set_source_rgb(0.9, 0.25, 0.2); c.fill()

def detector(c, t):
    x, y = DETECT
    c.save(); c.translate(x, y); c.scale(1, 0.45)
    c.arc(0, 20, 40, 0, math.pi); c.close_path(); c.restore()
    c.set_source_rgb(0.97, 0.97, 0.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    on = (10.3 < t < 11.4 and (t * 6) % 1 < 0.5) or (18.38 < t < 18.62)
    c.arc(x, y + 22, 7, 0, 2 * math.pi)
    c.set_source_rgb(1, 0.1, 0.1) if on else c.set_source_rgb(0.45, 0.15, 0.15); c.fill()
    if on:
        rg = cairo.RadialGradient(x, y + 22, 2, x, y + 22, 45)
        rg.add_color_stop_rgba(0, 1, 0.2, 0.2, 0.6); rg.add_color_stop_rgba(1, 1, 0.2, 0.2, 0)
        c.arc(x, y + 22, 45, 0, 2 * math.pi); c.set_source(rg); c.fill()

def counter(c, t):
    # espresso machine
    c.save(); c.translate(965, COUNTER_TOP)
    rounded(c, -75, -150, 150, 150, 14); c.set_source_rgb(0.78, 0.8, 0.84); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.rectangle(-55, -125, 110, 40); c.set_source_rgb(0.25, 0.27, 0.3); c.fill()
    c.arc(-25, -105, 8, 0, 2 * math.pi); c.set_source_rgb(0.4, 0.9, 0.5); c.fill()
    c.restore()
    # counter body
    c.rectangle(COUNTER_X, COUNTER_TOP + 18, W - COUNTER_X + 400, FLOOR - COUNTER_TOP)
    g = cairo.LinearGradient(COUNTER_X, 0, W, 0); g.add_color_stop_rgb(0, 0.42, 0.26, 0.18); g.add_color_stop_rgb(1, 0.52, 0.33, 0.22)
    c.set_source(g); c.fill()
    for i in range(6):
        c.rectangle(COUNTER_X + 20 + i * 80, COUNTER_TOP + 40, 8, FLOOR - COUNTER_TOP - 60); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    rounded(c, COUNTER_X - 20, COUNTER_TOP - 4, W - COUNTER_X + 420, 28, 8)
    c.set_source_rgb(0.92, 0.9, 0.86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # register
    c.save(); c.translate(760, COUNTER_TOP - 4)
    c.move_to(-40, 0); c.line_to(40, 0); c.line_to(30, -60); c.line_to(-30, -60); c.close_path()
    c.set_source_rgb(0.3, 0.32, 0.36); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    rounded(c, -24, -54, 48, 22, 4); c.set_source_rgb(0.6, 0.95, 0.7); c.fill()
    c.restore()

def coins(c, t, hand):
    n = 0
    for i, ct in enumerate(COINS):
        if t < ct - 0.15: continue
        tx, ty = 730 + (i % 2) * 3, COUNTER_TOP - 10 - n * 9
        if t < ct:
            k = ease_in(seg(t, ct - 0.15, ct))
            x, y = lerp(hand[0], tx, k), lerp(hand[1], ty, k)
        else:
            x, y = tx, ty
            if t < ct + 0.15: y -= math.sin(seg(t, ct, ct + 0.15) * math.pi) * 6
        if t > 16.3 and t < 16.8: pass
        c.save(); c.translate(x, y); c.scale(1, 0.4)
        c.arc(0, 0, 16, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(1, 0.78, 0.15); c.fill_preserve(); c.set_source_rgb(0.55, 0.38, 0.05); c.set_line_width(3); c.stroke()
        n += 1

def shadow(c, x, w=80):
    c.save(); c.translate(x, FLOOR + 4); c.scale(1, 0.18); c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, 0.16); c.fill()

def smoke(c, t, src):
    rnd = random.Random(3)
    k = 0; ts = 7.3
    while ts < 11.5:
        age = t - ts
        jit = rnd.uniform(-1, 1); jr = rnd.uniform(0.8, 1.2)
        if 0 < age < 2.8:
            y = src[1] - 40 - age * 300
            y = max(y, DETECT[1] + 30 + k % 5 * 12)
            x = src[0] + jit * 25 + math.sin(age * 2 + k) * 18 + (DETECT[0] - src[0]) * smooth(age / 2)
            r = (22 + age * 30) * jr
            a = 0.5 * (1 - age / 2.8)
            c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.42, 0.42, 0.45, a); c.fill()
        ts += 0.11; k += 1
    # ceiling haze
    h = smooth(seg(t, 8.8, 11.0)) * (1 - smooth(seg(t, 12.5, 14.5)))
    if h > 0:
        g = cairo.LinearGradient(0, 230, 0, 520)
        g.add_color_stop_rgba(0, 0.4, 0.4, 0.43, 0.55 * h); g.add_color_stop_rgba(1, 0.4, 0.4, 0.43, 0)
        c.rectangle(-400, 230, W + 800, 290); c.set_source(g); c.fill()

def water(c, t):
    if not (11.5 < t < 14.0): return
    inten = smooth(seg(t, 11.5, 11.7)) * (1 - smooth(seg(t, 13.4, 13.9)))
    rnd = random.Random(11)
    sx, sy = SPRINK[0], SPRINK[1] + 26
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(170):
        ang = rnd.uniform(-1, 1); spd = rnd.uniform(1500, 2100); ph = rnd.uniform(0, 1)
        life = (FLOOR - sy) / spd
        u = ((t * 1.0 + ph * life) % life) / life
        if t - 11.5 < u * life: continue
        y = sy + u * (FLOOR - sy)
        x = sx + ang * (25 + u * 135)
        c.move_to(x, y); c.line_to(x - ang * 6, y - 38)
        c.set_source_rgba(0.45, 0.72, 1.0, 0.75 * inten); c.set_line_width(4); c.stroke()
    # mist at head
    rg = cairo.RadialGradient(sx, 830, 20, sx, 830, 210)
    rg.add_color_stop_rgba(0, 0.7, 0.85, 1, 0.35 * inten); rg.add_color_stop_rgba(1, 0.7, 0.85, 1, 0)
    c.arc(sx, 830, 210, 0, 2 * math.pi); c.set_source(rg); c.fill()

def puddle(c, t):
    a = smooth(seg(t, 11.8, 13.4)) * (1 - smooth(seg(t, 15.5, 16.5)))
    if a <= 0: return
    c.save(); c.translate(590, FLOOR + 10); c.scale(1, 0.16); c.arc(0, 0, 40 + 120 * a, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.45, 0.7, 0.95, 0.55 * a); c.fill()

def steam(c, t, src):
    if not (12.2 < t < 13.6): return
    rnd = random.Random(5)
    for i in range(10):
        st = 12.2 + i * 0.09; age = t - st
        if 0 < age < 0.9:
            x = src[0] + rnd.uniform(-30, 30); y = src[1] - 20 - age * 160
            c.arc(x, y, 14 + age * 40, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.75 * (1 - age / 0.9)); c.fill()

def speedlines(c, t, x, y):
    if t > 0.65: return
    a = 1 - seg(t, 0.35, 0.65)
    c.set_source_rgba(0.1, 0.1, 0.12, 0.45 * a); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, dy in enumerate((-180, -90, 0, 80, 170)):
        c.move_to(x - 90 - i % 2 * 30, y + dy); c.line_to(x - 260 - i * 20, y + dy); c.stroke()

def sparkles(c, t, src):
    if not (13.15 < t < 14.2): return
    k = seg(t, 13.15, 14.2)
    for i in range(6):
        a = i / 6 * 2 * math.pi
        r = 40 + k * 90
        x, y = src[0] + math.cos(a) * r, src[1] - 40 + math.sin(a) * r * 0.8
        s = 10 * (1 - k)
        c.move_to(x, y - s * 2); c.line_to(x + s * 0.5, y - s * 0.5); c.line_to(x + s * 2, y); c.line_to(x + s * 0.5, y + s * 0.5)
        c.line_to(x, y + s * 2); c.line_to(x - s * 0.5, y + s * 0.5); c.line_to(x - s * 2, y); c.line_to(x - s * 0.5, y - s * 0.5); c.close_path()
        c.set_source_rgba(1, 0.85, 0.3, 1); c.fill()

def ring_lines(c, t, hip):
    if not (6.9 < t < 7.3): return
    c.set_source_rgb(*INK); c.set_line_width(5)
    for s_ in (-1, 1):
        for i in range(3):
            x = hip[0] + s_ * (40 + i * 14); y = hip[1] - 10 + i * 4
            c.move_to(x, y - 12 + math.sin(t * 60) * 3); c.line_to(x, y + 12); c.stroke()

def beep_waves(c, t):
    for bt in (10.4, 10.7, 11.0, 18.40):
        k = seg(t, bt, bt + 0.3)
        if 0 < k < 1:
            for i in range(2):
                r = 50 + k * 70 + i * 22
                c.arc(DETECT[0], DETECT[1] + 18, r, 0.15 * math.pi, 0.85 * math.pi)
                c.set_source_rgba(0.9, 0.15, 0.15, 1 - k); c.set_line_width(6); c.stroke()

# ---------------- frame ----------------
def frame(c, t):
    z, cx, cy = cam_at(t)
    c.save()
    c.set_source_rgb(0, 0, 0); c.paint()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    background(c, t)
    smoke_src = None
    bp = bar_pose(t); zp = zig_pose(t); rp = rex_pose(t)
    # barista behind counter
    bar.draw(c, bp, FLOOR, t)
    counter(c, t)
    shadow(c, zp["x"]); shadow(c, rp["x"]) if rp["x"] > -200 else None
    puddle(c, t)
    zinfo = zig.draw(c, zp, FLOOR, t)
    rinfo = rex.draw(c, rp, FLOOR, t)
    coins(c, t, rinfo["handL"])
    smoke(c, t, zinfo["curl"])
    steam(c, t, zinfo["curl"])
    sparkles(c, t, zinfo["curl"])
    water(c, t)
    speedlines(c, t, rp["x"], 1100)
    ring_lines(c, t, rinfo["hip"])
    beep_waves(c, t)
    c.restore()
    # vignette (screen space)
    rg = cairo.RadialGradient(W / 2, H * 0.48, H * 0.3, W / 2, H * 0.48, H * 0.75)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.15, 0.05, 0, 0.35)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When someone cuts the line", "and you're too polite"])

def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    frame(c, t); s.write_to_png(path)

def render_video(path, t0=0, t1=DUR):
    tmp = path.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    n = int(round((t1 - t0) * FPS))
    for i in range(n):
        frame(c, t0 + i / FPS); s.flush()
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, path)
    return rc

if __name__ == "__main__":
    if sys.argv[1] == "frames":
        for t in map(float, sys.argv[2:]):
            render_png(t, f"out/f_{t:05.2f}.png")
    else:
        print(render_video(sys.argv[2]))
