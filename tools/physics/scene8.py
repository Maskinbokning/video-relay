"""ZIG ep4: 'When someone closes the elevator on you' — building cross-section (stairs | elevator). 1080x1920 @30, 22 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FH = 1150
def FY(i): return 1500 - i * FH
WALL0, WALL1 = 880, 960          # wall with landing doors
CAR0, CAR1 = 980, 1700           # car interior x
CARH = 1000
DOORH = 820
PANEL = (1015, -560)             # button panel (relative to car floor)
zig = Char("zig", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

# ---------------- elevator ----------------
def car_level(t):
    if t < 3.2: return 0.0
    if t < 11.0:
        k = seg(t, 3.2, 11.0); return 7 * (k * 0.92 + 0.08 * smooth(k)) if k < 1 else 7.0
    if t < 13.95: return 7.0
    k = seg(t, 13.95, 14.75); return 7 * (1 - k ** 1.6)
def car_y(t): return 1500 - car_level(t) * FH
def car_door_open(t):
    """opening of the car/landing door at the floor the car is at (0..1)."""
    o = 0.0
    o = max(o, 1 - smooth(seg(t, 2.35, 2.72)))                       # closes on ZIG at F1
    o = max(o, smooth(seg(t, 11.1, 11.4)) * (1 - smooth(seg(t, 13.5, 13.85))))
    return o
def display_num(t):
    return int(round(car_level(t))) + 1

# ---------------- stairs path ----------------
def zig_race_u(t):
    return 7 * smooth(seg(t, 4.55, 9.95)) * 0.15 + 7 * seg(t, 4.55, 9.95) * 0.85
def stair_pos(u):
    k = int(min(u, 6.999)); f = u - k
    y0 = FY(k); ym = y0 - FH / 2; y1 = FY(k + 1)
    if f < 0.5:
        g = f * 2; return lerp(650, 70, g), lerp(y0, ym, g), -1
    g = (f - 0.5) * 2; return lerp(70, 650, g), lerp(ym, y1, g), 1

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=-260, face=1, eyes="open", mouth="smile", curl="spiral", propR="cup", look=0.2),
    K(1.35, x=380),
    K(1.5, look=1, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=1.5),
    K(1.75, esc=1.0, eyes="open", mouth="big", lean=14),
    K(2.25, x=380),
    K(2.78, x=800, lean=20, aLs=120, aLe=10, handL="open"),
    K(2.8, squash=0.22, hsq=-0.35, eyes="squeeze", mouth="squish", lean=0, curl="zigzag", curl_t=2.8),
    K(3.15, squash=0.0, hsq=0.0),
    K(3.3, x=800), K(3.7, x=720, eyes="open", mouth="flat", look=0.8, lookY=-0.8, aLs=10, aLe=8, handL="relax", lean=-4),
    K(4.05, eyes="smug", lid=0.5, brow=-0.8, curl="flame", curl_t=4.05, mouth="flat"),
    K(4.3, face=-1, lean=18, squash=0.08, lid=0.2),
    K(4.5, squash=0),
]
def zig_pose(t):
    if 4.55 <= t < 10.0:      # race
        u = zig_race_u(t); x, y, f = stair_pos(u)
        p = dict(DEFAULT); p.update(dict(x=x, face=f, eyes="open", esc=1.15, brow=-0.9, mouth="grin", curl="flame",
                                         curl_t=4.05, propR="cup", lean=22, sweat=0.6 * seg(t, 6, 9.9)))
        walk(p, t * 26, 40); p["lean"] = 24; p["bob"] -= 10
        if t > 8.4: p["mouth"] = "gape"; p["mopen"] = 0.6
        return p, y
    if t < 4.55:
        p = pose_at(ZK, t)
        if t < 1.35: walk(p, t * 9, 22)
        if 1.75 <= t < 2.78: walk(p, (t - 1.75) * 18, 36); p["lean"] = 18
        if 3.3 <= t < 3.7: p["lean"] = -6
        return p, FY(0)
    # top floor
    return zig_top(t), FY(7) - 14 * smooth(seg(t, 15.9, 16.35))

ZT = [
    K(10.0, x=650, face=1, eyes="dizzy", mouth="gape", mopen=0.8, lean=30, sweat=1.0, curl="droop", curl_t=10.0, propR="cup",
      lLh=20, lLk=-30, lRh=-10, lRk=-20, bob=-30),
    K(10.55, lean=36, bob=-60, tilt=12),
    K(10.62, eyes="open", mouth="flat", curl="spiral", curl_t=10.62, sweat=0.4),
    K(10.85, x=700, lean=-6, bob=0, tilt=0, eyes="smug", lid=0.35, mouth="smug", lLh=-12, lLk=-30, lRh=8, lRk=0,
      aRs=150, aRe=120, aLs=-10, aLe=6),
    K(11.3, sweat=0.4),
    K(11.6, look=0.6),
    K(12.0, aRs=10, aRe=8),
    K(12.4, x=700, lean=0, eyes="happy", mouth="smile"),
    K(12.75, x=800, lean=16),
    K(13.45, lean=4, eyes="wink", mouth="smug", tilt=-6),
    K(13.7, x=720, eyes="smug", tilt=0, lean=0),
    K(14.2, eyes="happy", mouth="big", curl="heart", curl_t=14.2, aLs=160, aLe=10, aRs=-160, aRe=-10, handL="open", handR="open", bob=-30, squash=-0.08),
    K(14.5, bob=0, squash=0.06),
    K(14.65, bob=-24, squash=-0.06), K(14.95, bob=0, squash=0),
    K(15.5, eyes="dizzy", mouth="wavy", curl="droop2", curl_t=15.5, aLs=20, aLe=20, aRs=-20, aRe=-20, handL="relax", handR="relax"),
    K(15.9, rot=0, lean=0, bob=0),
    K(16.35, rot=-86, squash=0.1, curl="droop3", curl_t=16.35),
    K(16.5, squash=0),
    K(17.3, aRs=150, aRe=0, handR="point", mouth="smile", eyes="happy"),
]
def zig_top(t):
    p = pose_at(ZT, t)
    if 10.85 <= t < 11.9:   # casual sip
        p["coffee"] = 0
    if 12.4 <= t < 12.75: walk(p, (t - 12.4) * 10, 18)
    if 12.75 <= t < 13.45:
        sk_p = dict(DEFAULT); sk_p.update(p)
        tgt = (PANEL[0] + 6, FY(7) + PANEL[1] + (40 if t < 13.1 else 90) + (-12 if (t % 0.25) < 0.12 else 0))
        a, e = zig.arm_ik(sk_p, FY(7), "L", tgt); p["aLs"], p["aLe"] = a, e; p["handL"] = "point"
    if 13.45 <= t < 13.7: p["aLs"], p["aLe"] = 30, 30
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1300, face=-1, mouth="flat", propL="phone", aLs=60, aLe=90),
    K(1.55, mouth="smug", look=-1),
    K(1.8, x=1150),
    K(2.25, aLs=8, aLe=4, propL=None),
    K(2.5, aRs=30, aRe=40, handR="open"),
    K(2.9, aRs=150, aRe=30), K(3.05, aRs=120, aRe=40), K(3.2, aRs=150, aRe=30), K(3.35, aRs=120, aRe=40), K(3.6, aRs=-8, aRe=-8, handR="relax"),
    K(3.8, x=1300, propL="phone", aLs=60, aLe=90),
    K(10.9, propL=None, aLs=8, aLe=4, x=1300),
    K(11.3, x=1120, mouth="smug"),
    K(11.45, mouth="gape", mopen=1.0, hsq=0.3, squash=-0.12, bob=-60, lean=-20, aLs=150, aLe=40, aRs=-150, aRe=-40, handL="open", handR="open"),
    K(11.75, hsq=0, squash=0, bob=0, lean=-8),
    K(12.2, mouth="o", mopen=0.5, aLs=40, aLe=60, aRs=-40, aRe=-60),
    K(13.45, mouth="gape", mopen=1.0, hsq=0.15),
    K(13.9, hsq=0),
]
def rex_pose(t):
    p = pose_at(RK, t)
    if 1.55 <= t < 2.25:
        sk_p = dict(DEFAULT); sk_p.update(p)
        tgt = (PANEL[0] + 10, car_y(t) + PANEL[1] + 150 + (-14 if 2.1 < t < 2.2 else 0))
        a, e = rex.arm_ik(sk_p, car_y(t), "R", tgt); p["aRs"], p["aRe"] = a, e; p["handR"] = "point"
    if 1.6 <= t < 1.8: walk(p, (t - 1.6) * 10, 14)
    if 11.15 <= t < 11.3: walk(p, (t - 11.15) * 10, 14)
    if 13.95 <= t < 14.75: p["bob"] = -120 * seg(t, 13.95, 14.4)
    return p

# ---------------- set ----------------
def stair_flights(c, k):
    y0 = FY(k); ym = y0 - FH / 2; y1 = FY(k + 1)
    rgb(c, (0.62, 0.62, 0.66))
    # flight A: from right landing (650,y0) up-left to mid landing (70,ym)
    for (xa, ya, xb, yb) in ((650, y0, 70, ym), (70, ym, 650, y1)):
        steps = 12; c.move_to(xa, ya + 60)
        for s in range(steps + 1):
            x = lerp(xa, xb, s / steps); y = lerp(ya, yb, s / steps)
            c.line_to(x, y)
            if s < steps:
                c.line_to(lerp(xa, xb, (s + 1) / steps), y)
        c.line_to(xb, yb + 60); c.close_path(); rgb(c, (0.66, 0.66, 0.7)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # mid landing slab
    c.rectangle(-120, ym, 210, 60); rgb(c, (0.6, 0.6, 0.64)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # handrail
    c.set_source_rgba(0.85, 0.3, 0.2, 1); c.set_line_width(8)
    c.move_to(650, y0 - 180); c.line_to(70, ym - 180); c.line_to(650, y1 - 180); c.stroke()

def building(c, t, lo=0, hi=7):
    # stair shaft wall
    c.rectangle(-600, FY(hi) - FH, WALL0 + 600, FY(lo) - FY(hi) + FH + 600); rgb(c, (0.93, 0.88, 0.80)); c.fill()
    # shaft bg
    c.rectangle(WALL1, FY(hi) - FH, 1200, FY(lo) - FY(hi) + FH + 600); rgb(c, (0.32, 0.34, 0.38)); c.fill()
    for x in (1050, 1610):
        c.rectangle(x, FY(hi) - FH, 14, FY(lo) - FY(hi) + FH + 600); rgb(c, (0.22, 0.24, 0.27)); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k in range(lo, hi + 1):
        y = FY(k)
        # floor slab both sides
        c.rectangle(-600, y, WALL0 + 600, 70); rgb(c, (0.55, 0.55, 0.6)); c.fill()
        c.rectangle(WALL1, y - 6, 1200, 18); rgb(c, (0.25, 0.26, 0.3)); c.fill()
        # big painted floor number on stair wall
        c.set_font_size(260); s_ = str(k + 1); e = c.text_extents(s_)
        c.move_to(300 - e.width / 2 - e.x_bearing, y - 420); c.set_source_rgba(0.85, 0.35, 0.2, 0.35); c.show_text(s_)
        if k < 7: stair_flights(c, k)
        # wall + landing door frame
        c.rectangle(WALL0, y - FH, WALL1 - WALL0, FH - DOORH); rgb(c, (0.75, 0.72, 0.68)); c.fill()
        # floor indicator + call button
        rounded(c, WALL0 - 120, y - DOORH - 110, 150, 80, 10); rgb(c, (0.1, 0.1, 0.12)); c.fill()
        c.set_font_size(54); s_ = str(display_num(t)); e = c.text_extents(s_)
        up = car_level(t) > 0.05 and 3.2 < t < 11.0
        dn = 13.95 < t < 14.8
        c.move_to(WALL0 - 45 - e.width / 2 - e.x_bearing, y - DOORH - 48); rgb(c, (1, 0.6, 0.15)); c.show_text(s_)
        if up or dn:
            c.save(); c.translate(WALL0 + 2, y - DOORH - 70); c.scale(1, -1 if dn else 1)
            c.move_to(-14, 10); c.line_to(0, -12); c.line_to(14, 10); c.close_path(); rgb(c, (1, 0.6, 0.15)); c.fill(); c.restore()
        rounded(c, WALL0 - 60, y - 520, 40, 70, 8); rgb(c, (0.7, 0.72, 0.76)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
        c.arc(WALL0 - 40, y - 485, 9, 0, 2 * math.pi); rgb(c, (1, 0.7, 0.2) if (k == 0 and 1.55 < t < 2.5) else (0.9, 0.9, 0.9)); c.fill()
        # landing door panel (slides up when the car is here and open)
        here = abs(car_level(t) - k) < 0.02
        o = car_door_open(t) if here else 0.0
        hgt = DOORH * (1 - o)
        if hgt > 3:
            c.rectangle(WALL0 + 8, y - DOORH, WALL1 - WALL0 - 16, hgt); rgb(c, (0.68, 0.71, 0.76)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            c.rectangle(WALL0 + 28, y - DOORH + 20, 8, max(0, hgt - 40)); c.set_source_rgba(1, 1, 1, 0.35); c.fill()

def car(c, t, inside_fn=None):
    y = car_y(t)
    # cables
    rgb(c, (0.15, 0.15, 0.17)); c.set_line_width(6)
    for x in (1280, 1400): c.move_to(x, FY(7) - FH - 400); c.line_to(x, y - CARH); c.stroke()
    # cabin
    c.rectangle(CAR0 - 10, y - CARH - 30, CAR1 - CAR0 + 20, CARH + 60); rgb(c, (0.45, 0.4, 0.36)); c.fill()
    c.rectangle(CAR0, y - CARH, CAR1 - CAR0, CARH); rgb(c, (0.86, 0.78, 0.62)); c.fill()
    for x in range(CAR0 + 60, CAR1, 140):
        c.rectangle(x, y - CARH + 40, 6, CARH - 80); c.set_source_rgba(0, 0, 0, 0.06); c.fill()
    c.rectangle(CAR0, y - 380, CAR1 - CAR0, 12); rgb(c, (0.75, 0.62, 0.35)); c.fill()  # rail
    lg = cairo.LinearGradient(0, y - CARH, 0, y - CARH + 300); lg.add_color_stop_rgba(0, 1, 1, 0.85, 0.6); lg.add_color_stop_rgba(1, 1, 1, 0.85, 0)
    c.rectangle(CAR0, y - CARH, CAR1 - CAR0, 300); c.set_source(lg); c.fill()
    # mirror-ish back panel
    rounded(c, 1250, y - 860, 300, 420, 14); c.set_source_rgba(0.75, 0.85, 0.9, 0.5); c.fill()
    # button panel
    px, py = PANEL[0], y + PANEL[1]
    rounded(c, px - 26, py, 56, 300, 10); rgb(c, (0.78, 0.8, 0.84)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(18)
    for i in range(8):
        bx, by = px + 2, py + 252 - i * 28
        lit = (i == 0 and 13.1 <= t < 14.8) or (i == 7 and 3.0 <= t < 11.0)
        c.arc(bx, by, 10, 0, 2 * math.pi); rgb(c, (1, 0.75, 0.25) if lit else (0.95, 0.95, 0.97)); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
        s_ = str(i + 1); e = c.text_extents(s_); c.move_to(bx - e.width / 2 - e.x_bearing, by + e.height / 2); rgb(c, INK); c.show_text(s_)
    # close button  ▶◀
    by = py + 30; lit = (2.05 < t < 2.4) or (13.35 < t < 13.6)
    c.arc(px + 2, by, 13, 0, 2 * math.pi); rgb(c, (1, 0.35, 0.25) if lit else (0.95, 0.95, 0.97)); c.fill_preserve(); rgb(c, INK); c.set_line_width(2); c.stroke()
    rgb(c, INK)
    c.move_to(px - 8, by - 6); c.line_to(px, by); c.line_to(px - 8, by + 6); c.close_path(); c.fill()
    c.move_to(px + 12, by - 6); c.line_to(px + 4, by); c.line_to(px + 12, by + 6); c.close_path(); c.fill()
    if inside_fn: inside_fn()
    # car frame lines
    c.rectangle(CAR0, y - CARH, CAR1 - CAR0, CARH); rgb(c, INK); c.set_line_width(6); c.stroke()

# ---------------- fx ----------------
def speed_lines(c, t, x, y, f):
    rnd = random.Random(int(t * 15))
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7):
        yy = y - rnd.uniform(80, 700); L = rnd.uniform(80, 200)
        c.move_to(x - f * 120, yy); c.line_to(x - f * (120 + L), yy + 60); c.stroke()
def coffee_trail(c, t, hand):
    if not (6.2 <= t < 9.9): return
    rnd = random.Random(int(t * 30))
    for i in range(6):
        c.arc(hand[0] + rnd.uniform(-60, 60), hand[1] + rnd.uniform(20, 200), rnd.uniform(5, 11), 0, 2 * math.pi)
        rgb(c, (0.45, 0.28, 0.15)); c.fill()
def coffee_splash(c, t, src, t0):
    k = seg(t, t0, t0 + 0.6)
    if not 0 < k < 1: return
    rnd = random.Random(5)
    for i in range(18):
        a = rnd.uniform(-math.pi, 0); sp = rnd.uniform(100, 320)
        c.arc(src[0] + math.cos(a) * sp * k, src[1] + math.sin(a) * sp * k + 500 * k * k, 9 * (1 - k) + 3, 0, 2 * math.pi)
        rgb(c, (0.45, 0.28, 0.15)); c.fill()
def drip(c, t, hand):
    if not (10.95 <= t < 11.9): return
    k = (t - 10.95) % 0.8 / 0.8
    S7.S4_drop(c, 8, 1 - k) if False else None
    c.save(); c.translate(hand[0] + 10, hand[1] - 40 + k * 120); c.arc(0, 0, 7, 0, 2 * math.pi); rgb(c, (0.45, 0.28, 0.15), 1 - k); c.fill(); c.restore()
def dust_puff(c, t, x, y, t0):
    k = seg(t, t0, t0 + 0.6)
    if not 0 < k < 1: return
    for i in range(7):
        a = i / 6 * math.pi; r = 40 + k * 140
        c.arc(x + math.cos(a) * r * 1.6 - 0, y - math.sin(a) * r * 0.35, 30 * (1 - k) + 10, 0, 2 * math.pi)
        c.set_source_rgba(0.85, 0.82, 0.78, 0.7 * (1 - k)); c.fill()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.50, (0.80, 720, 1050), (0.84, 760, 1050), 0),
    (1.50, 2.30, (2.4, 1080, 1060), (2.6, 1070, 1050), 0.3),
    (2.30, 3.00, (1.15, 760, 1080), (1.2, 780, 1080), 0),
    (3.00, 4.55, (0.95, 900, 1000), (0.92, 880, 900), 0),
    (4.55, 10.0, None, None, 0),
    (10.0, 11.45, (1.05, 860, FY(7) - 450), (1.1, 880, FY(7) - 440), 0),
    (11.45, 12.4, (2.0, 1110, FY(7) - 640), (2.15, 1100, FY(7) - 640), 0.3),
    (12.4, 13.0, (1.15, 880, FY(7) - 450), (1.2, 900, FY(7) - 450), 0),
    (13.0, 13.45, (3.0, 1010, FY(7) - 470), (3.2, 1010, FY(7) - 470), 0.4),
    (13.45, 14.9, (0.85, 950, FY(7) - 350), (0.62, 1000, FY(7) + 150), 0),
    (14.9, 18.6, (1.1, 700, FY(7) - 420), (1.05, 440, FY(7) - 300), 0),
    (18.6, 22.0, (1.05, 440, FY(7) - 300), (1.07, 440, FY(7) - 300), 0),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    if s[2] is None:   # race: follow ZIG
        u = zig_race_u(t); x, y, f = stair_pos(u)
        z = 0.6 + 0.04 * math.sin(t * 2)
        return z, 860, y - 330 + 140
    k = smooth(seg(t, s[0], s[1]))
    z, cx, cy = (lerp(a, b, k) for a, b in zip(s[2], s[3]))
    return z, cx + math.sin(t * 1.3) * 2.5, cy + math.cos(t * 1.1) * 2
def shake(t):
    sh = 0
    for w_, amp in ((2.8, 16), (11.45, 10), (13.95, 10), (16.35, 12)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    if 4.55 <= t < 10.0: sh += 2.5
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

_BG = {}
def frame_one(c, t):
    s = shot_at(t); c.set_source_rgb(0, 0, 0); c.paint()
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    if "bg" not in _BG: _BG["bg"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    bg = _BG["bg"]; bc = cairo.Context(bg); bc.set_source_rgb(0, 0, 0); bc.paint()
    lo = max(0, int((1500 - (cy + H / z / 2)) / FH) - 1); hi = min(7, int((1500 - (cy - H / z / 2)) / FH) + 1)
    bc.save(); world(bc, z, cx, cy); building(bc, t, lo, hi); bc.restore()
    c.set_source_surface(S4.blur_surface(bg, s[4]), 0, 0); c.paint()
    c.save(); world(c, z, cx, cy)
    # car + REX
    def draw_rex():
        rp = rex_pose(t)
        rex.draw(c, rp, car_y(t) + rp.get("bob", 0) * 0, t)
    car(c, t, draw_rex)
    # ZIG
    zp, zy = zig_pose(t)
    if t < 18.6:
        c.save(); c.translate(zp["x"], zy + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        zi = zig.draw(c, zp, zy, t)
        if 4.55 <= t < 10.0:
            speed_lines(c, t, zp["x"], zy, zp["face"]); coffee_trail(c, t, zi["handR"])
        coffee_splash(c, t, zi["head"], 2.8)
        S4.impact(c, t, 2.8, (zi["head"][0] + 60, zi["head"][1]), (1, 1, 1))
        drip(c, t, zi["handR"])
        dust_puff(c, t, zp["x"], zy, 10.0); dust_puff(c, t, zp["x"] - 300, zy, 16.35)
    S4.impact(c, t, 11.45, (1150, FY(7) - 760), (1, 0.85, 0.3))
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.35)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When someone closes", "the elevator on you"], y0=130)

BLUR_WINDOWS = [(2.75, 2.85), (13.95, 14.6)]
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e4_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
