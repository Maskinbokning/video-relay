"""ZIG ep3: 'Snooze' — bedroom cross-section. 1080x1920 @30fps, 20 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4

W, H, FPS = 1080, 1920, 30
DUR = 20.0
FLOOR = 1500; MT = 1300; FEETX = 930; BEDY = MT - 30
CLOCK0 = (395, 1040); DOOR = (960, 1100, 760)   # x0, x1, top
HANDLE = (985, 1160)
S = 1.35
zig = Char("zig", S)
def K(t, **d): return (t, d)

# ---------------- clock ----------------
def clock_time(t):
    for tt, s_ in ((18.2, "9:00"), (5.3, "8:47"), (4.6, "7:36"), (3.95, "7:27"), (3.6, "7:18"), (2.2, "7:09")):
        if t >= tt: return s_
    return "7:00"
RINGS = [(0.0, 0.55), (2.2, 2.38), (3.6, 3.78), (3.95, 4.6), (4.6, 4.8), (18.3, 19.3)]
def ringing(t): return any(a <= t < b for a, b in RINGS)
def clock_pos(t):
    if t < 4.8: return CLOCK0, 0.0
    k = seg(t, 4.8, 5.15)
    x = lerp(CLOCK0[0], 255, k); y = lerp(CLOCK0[1], FLOOR - 42, ease_in(k)) - math.sin(k * math.pi) * 60
    if t > 5.15: y = FLOOR - 42 - abs(math.sin(seg(t, 5.15, 5.4) * math.pi)) * 30 * (1 - seg(t, 5.15, 5.4))
    return (x, y), lerp(0, -0.25, k) + k * 6.28

def draw_clock(c, t):
    (x, y), rot = clock_pos(t)
    sh = math.sin(t * 70) * 5 if ringing(t) else 0
    c.save(); c.translate(x + sh, y); c.rotate(rot + (math.sin(t * 50) * 0.05 if ringing(t) else 0))
    rounded(c, -62, -46, 124, 88, 18); rgb(c, (0.95, 0.42, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, -50, -34, 100, 56, 10); rgb(c, (0.12, 0.12, 0.14)); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(40)
    s_ = clock_time(t); e = c.text_extents(s_)
    col = (1, 0.25, 0.2) if s_ in ("8:47", "9:00") else (0.4, 1, 0.5)
    if s_ in ("8:47", "9:00") and (t * 3) % 1 < 0.25: col = (0.5, 0.1, 0.1)
    c.move_to(-e.width / 2 - e.x_bearing, 8); rgb(c, col); c.show_text(s_)
    for dx in (-40, 40):
        c.arc(dx, -52, 14, math.pi, 2 * math.pi); rgb(c, (0.95, 0.75, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.set_line_width(6); rgb(c, INK); c.move_to(-46, 42); c.line_to(-54, 56); c.move_to(46, 42); c.line_to(54, 56); c.stroke()
    c.restore()
    if ringing(t):
        c.set_source_rgba(0.1, 0.1, 0.12, 0.85); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for k in range(3):
                r = 80 + k * 22 + (t * 120) % 22
                c.arc(x, y - 10, r, (-0.35 if side > 0 else math.pi - 0.35) , (0.35 if side > 0 else math.pi + 0.35)); c.stroke()

# ---------------- calendar ----------------
def calendar(c, t):
    x0, y0, w, h = 600, 700, 210, 250
    c.set_source_rgb(0.3, 0.3, 0.32); c.arc(x0 + w / 2, y0 - 12, 8, 0, 2 * math.pi); c.fill()
    def page(word, col, icon):
        rounded(c, x0, y0, w, h, 12); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.rectangle(x0 + 3, y0 + 3, w - 6, 56); rgb(c, col); c.fill()
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(78)
        e = c.text_extents(word); c.move_to(x0 + w / 2 - e.width / 2 - e.x_bearing, y0 + 150); rgb(c, INK if icon == "sun" else (0.85, 0.12, 0.12)); c.show_text(word)
        if icon == "sun":
            cx_, cy_ = x0 + w / 2, y0 + 205
            c.arc(cx_, cy_, 20, 0, 2 * math.pi); rgb(c, (1, 0.8, 0.15)); c.fill()
            c.set_line_width(5)
            for k in range(8):
                a = k * math.pi / 4; c.move_to(cx_ + math.cos(a) * 27, cy_ + math.sin(a) * 27); c.line_to(cx_ + math.cos(a) * 38, cy_ + math.sin(a) * 38); c.stroke()
        else:
            c.set_line_width(6); rgb(c, (0.85, 0.12, 0.12))
            for k in range(3): c.move_to(x0 + 40, y0 + 190 + k * 16); c.line_to(x0 + w - 40 - k * 25, y0 + 190 + k * 16); c.stroke()
    page("MON", (0.85, 0.15, 0.15), "lines")
    k = seg(t, 14.3, 15.0)
    if k < 1:
        c.save()
        if k > 0:
            c.translate(x0 + w / 2 + k * 160, y0 + ease_in(k) * 700); c.rotate(k * 1.8 + math.sin(k * 12) * 0.2)
            c.translate(-(x0 + w / 2), -y0)
        page("SAT", (0.35, 0.6, 0.95), "sun")
        c.restore()

# ---------------- room ----------------
def daylight(t): return smooth(seg(t, 0, 6.0))
def room(c, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.84, 0.86, 0.97); g.add_color_stop_rgb(1, 0.74, 0.78, 0.93)
    c.rectangle(-500, -600, 2200, FLOOR + 600); c.set_source(g); c.fill()
    c.rectangle(-500, 1380, 2200, FLOOR - 1380); c.set_source_rgb(0.62, 0.66, 0.85); c.fill()
    c.rectangle(-500, 1372, 2200, 10); c.set_source_rgb(0.5, 0.54, 0.75); c.fill()
    c.rectangle(-500, FLOOR, 2200, 800); c.set_source_rgb(0.68, 0.5, 0.36); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3)
    for x in range(-500, 1700, 120): c.move_to(x, FLOOR); c.line_to(x + 80, FLOOR + 800); c.stroke()
    # window with changing sky
    d = daylight(t)
    rounded(c, 70, 560, 230, 380, 16); c.set_source_rgb(0.95, 0.95, 0.98); c.fill()
    g = cairo.LinearGradient(0, 575, 0, 925)
    g.add_color_stop_rgb(0, lerp(0.55, 0.45, d), lerp(0.45, 0.72, d), lerp(0.7, 0.98, d)); g.add_color_stop_rgb(1, lerp(1, 0.85, d), lerp(0.65, 0.93, d), lerp(0.55, 1, d))
    rounded(c, 84, 574, 202, 352, 10); c.set_source(g); c.fill()
    c.arc(230, lerp(920, 660, d), 32, 0, 2 * math.pi); c.set_source_rgb(1, lerp(0.7, 0.9, d), lerp(0.4, 0.3, d)); c.fill()
    c.rectangle(179, 574, 12, 352); c.rectangle(84, 744, 202, 12); c.set_source_rgb(0.95, 0.95, 0.98); c.fill()
    # curtains (flutter with breeze at 14.2)
    br = math.sin(seg(t, 14.0, 15.2) * math.pi) * 40
    for sx, sgn in ((60, 1), (310, -1)):
        c.move_to(sx, 540); c.curve_to(sx + sgn * (40 + br), 710, sx + sgn * (10 - br * 0.5), 860, sx + sgn * (30 + br), 970)
        c.line_to(sx - sgn * 20, 970); c.line_to(sx - sgn * 20, 540); c.close_path(); c.set_source_rgb(0.98, 0.72, 0.45); c.fill()
    c.rectangle(40, 530, 290, 14); c.set_source_rgb(0.45, 0.3, 0.22); c.fill()
    # sunbeam on floor
    rg = cairo.LinearGradient(220, 700, 520, 1500); rg.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.28 * d); rg.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    c.move_to(84, 926); c.line_to(286, 926); c.line_to(700, FLOOR); c.line_to(330, FLOOR); c.close_path(); c.set_source(rg); c.fill()
    # poster
    rounded(c, 860, 560, 150, 170, 8); c.set_source_rgb(0.25, 0.25, 0.35); c.fill()
    c.arc(935, 640, 40, 0, 2 * math.pi); c.set_source_rgb(1, 0.55, 0.2); c.fill()
    calendar(c, t)
    # door (back wall)
    x0, x1, top = DOOR
    op = door_open(t)
    c.rectangle(x0 - 14, top - 14, x1 - x0 + 28, FLOOR - top + 14); c.set_source_rgb(0.95, 0.95, 0.98); c.fill()
    c.rectangle(x0, top, x1 - x0, FLOOR - top); c.set_source_rgb(0.2, 0.17, 0.2); c.fill()   # doorway
    wpanel = (x1 - x0) * (1 - 0.82 * op)
    c.rectangle(x0, top, wpanel, FLOOR - top); c.set_source_rgb(0.72, 0.5, 0.33); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    if op < 0.5:
        c.arc(x0 + wpanel - 22, HANDLE[1], 10, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.78, 0.3); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    # nightstand
    c.rectangle(300, 1094, 200, 16); c.set_source_rgb(0.55, 0.38, 0.27); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    for bx in (330, 470):
        c.move_to(bx, 1110); c.line_to(bx, 1150); c.line_to(bx - 20, 1110); rgb(c, INK); c.set_line_width(5); c.stroke()

def door_open(t):
    o = 0.0
    for a, b in ((8.75, 9.05), (10.3, 10.6), (16.3, 16.55), (18.6, 18.9)):
        o = max(o, smooth(seg(t, a, a + 0.12)) * (1 - smooth(seg(t, b, b + 0.12))))
    if t >= 18.9: o = max(o, 0.35)
    return o

def bed_back(c):
    c.rectangle(345, 1150, 26, FLOOR - 1150); c.set_source_rgb(0.45, 0.32, 0.5); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    rounded(c, 335, 1140, 46, 26, 10); c.fill()
    c.rectangle(1000 - 26, 1180, 26, FLOOR - 1180); c.set_source_rgb(0.45, 0.32, 0.5); c.fill_preserve(); c.stroke()
    c.rectangle(371, MT + 20, 605, 90); c.set_source_rgb(0.55, 0.42, 0.6); c.fill_preserve(); c.stroke()
    rounded(c, 371, MT - 14, 605, 40, 14); c.set_source_rgb(0.96, 0.96, 1); c.fill_preserve(); c.stroke()

def pillow(c, t):
    if 3.6 <= t:
        if t < 3.75:
            k = seg(t, 3.6, 3.75); x = lerp(440, CLOCK0[0], k); y = lerp(BEDY - 10, CLOCK0[1] - 60, k) - math.sin(k * math.pi) * 80
        else:
            (cx_, cy_), rot = clock_pos(t); x, y = cx_, cy_ - 60
            if t >= 4.6 and t < 4.8: y += math.sin(t * 60) * 4
            if t >= 16.4: return
    else:
        x, y = 430, BEDY + 6
    c.save(); c.translate(x, y); c.scale(1, 0.55); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()

def blanket(c, t, headx):
    over_head = 2.55 <= t < 3.6
    if t >= 16.4 and t < 17.0:
        k = seg(t, 16.4, 17.0); y_off = -math.sin(k * math.pi) * 160; x_off = k * 120
    else: y_off = x_off = 0
    if 6.7 <= t < 13.2 or (t >= 17.0): return draw_flat_blanket(c)
    left = (300 if over_head else headx + 70) + x_off
    c.save(); c.translate(0, y_off)
    c.move_to(left, BEDY - 40)
    c.curve_to(left + 120, BEDY - 110, 760 + x_off, BEDY - 90, 990 + x_off, BEDY - 40)
    c.line_to(1000 + x_off, MT + 70); c.line_to(left - 10, MT + 70); c.close_path()
    rgb(c, (0.4, 0.62, 0.92)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rnd = random.Random(2)
    for i in range(9):
        sx = rnd.uniform(left + 40, 960) + x_off; sy = rnd.uniform(BEDY - 50, MT + 40)
        c.save(); c.translate(sx, sy); c.move_to(0, -10)
        for j in range(1, 10):
            r = 10 if j % 2 == 0 else 4.5; an = -math.pi / 2 + j * math.pi / 5; c.line_to(math.cos(an) * r, math.sin(an) * r)
        c.close_path(); c.set_source_rgba(1, 0.95, 0.6, 0.9); c.fill(); c.restore()
    c.restore()

def draw_flat_blanket(c):
    c.move_to(470, MT - 10); c.curve_to(600, MT - 40, 800, MT - 30, 990, MT - 10); c.line_to(1000, MT + 70); c.line_to(460, MT + 70); c.close_path()
    rgb(c, (0.4, 0.62, 0.92)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()

def zzz(c, t, head):
    if not (0.8 <= t < 2.2 or 4.95 <= t < 5.6 or 13.3 <= t < 14.3): return
    for i in range(3):
        a = ((t * 0.7) + i / 3) % 1
        x = head[0] + 40 + a * 90 + i * 8; y = head[1] - 90 - a * 150
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30 + a * 30)
        c.move_to(x, y); c.set_source_rgba(0.2, 0.25, 0.5, 1 - a); c.show_text("Z")

# ---------------- ZIG ----------------
SLEEP = dict(view="side", face=1, rot=-90, x=FEETX, eyes="closed", mouth="smile", curl="droop", aLs=15, aLe=10, aRs=-5, aRe=5, lLh=3, lRh=-3, lLk=0, lRk=0)
ZK = [
    K(0.0, **SLEEP),
    K(0.4, aLs=15, aLe=10), K(0.52, aLs=108, aLe=0, handL="flat"), K(0.75, aLs=15, aLe=10, handL="relax"),
    K(2.2, aLs=15, aLe=10, mouth="smile"), K(2.32, aLs=108, aLe=0, handL="flat", mouth="flat"), K(2.5, aLs=15, aLe=10, handL="relax"),
    K(3.55, aLs=15, aLe=10), K(3.68, aLs=105, aLe=10, handL="relax"), K(3.85, aLs=15, aLe=10),
    K(4.55, aLs=15, aLe=10, mouth="frown"), K(4.75, aLs=118, aLe=-10, handL="open"), K(4.95, aLs=60, aLe=10, handL="relax", mouth="o"),
    # wake: one eye -> take
    K(5.6, eyes="closed"), K(5.75, eyes="squeeze", look=-0.7, lookY=0.6),
    K(6.05, eyes="squeeze"), K(6.15, eyes="wide", esc=1.8, hsq=0.3, mouth="gape", mopen=1.0, curl="excl", curl_t=6.15, browY=1.6),
    K(6.6, esc=1.6),
]
def zig_state(t):
    """returns (pose, floor_y, visible)"""
    p = pose_at(ZK, t); p.setdefault("view", "side")
    fy = BEDY; vis = True
    if t < 6.7:
        if t >= 0.8 and t < 2.2: p["bob"] = math.sin(t * 3) * 3
        if t >= 6.12:
            q = dict(view="side", face=1, rot=0, x=665, lLh=90, lRh=88, lLk=0, lRk=0, eyes="wide", esc=1.8 if t < 6.45 else 1.6, hsq=0.3 if t < 6.4 else 0.2,
                     mouth="gape", mopen=1.0, curl="excl", curl_t=6.12, browY=1.6, aLs=40, aLe=60, aRs=-30, aRe=60, handL="open", handR="open")
            if t < 6.25: q["squash"] = -0.12 * (1 - seg(t, 6.12, 6.25))
            return q, BEDY + 23, True
        return p, fy, vis
    if 6.7 <= t < 8.4: return p, fy, False      # whirlwind
    if 8.4 <= t < 9.05:  # dressed, sprint to door
        k = seg(t, 8.4, 9.0)
        p = dict(view="side", face=1, x=lerp(800, 1030, ease_in(k)), eyes="wide", esc=1.2, mouth="flat", toast=True, tie=True, curl="zigzag",
                 sweat=1, lean=20, rot=0)
        walk(p, t * 26, 34); return p, FLOOR, t < 8.98
    if t < 10.3: return p, FLOOR, False
    if t < 11.3:  # sneaks back in, looks at calendar
        k = seg(t, 10.5, 11.2)
        p = dict(view="side", face=-1, x=lerp(1030, 820, smooth(k)), eyes="open", mouth="flat", toast=True, tie=True, curl="question", curl_t=10.6,
                 look=0.6, lookY=-0.4, lean=0, rot=0)
        if 10.5 <= t < 11.2: walk(p, t * 9, 16)
        return p, FLOOR, t >= 10.45
    if t < 12.1:  # relief
        p = dict(view="side", face=-1, x=820, eyes="open", mouth="o", tie=True, curl="question", look=0.7, lookY=-0.6, rot=0, toast=t < 11.6)
        if t >= 11.55: p.update(eyes="happy", mouth="big", curl="heart", curl_t=11.55, squash=0.12 + 0.04 * math.sin(t * 8), blush=1, lookY=0)
        return p, FLOOR, True
    if t < 13.2:  # dreamy flop into bed
        k = seg(t, 12.2, 13.0)
        p = dict(view="side", face=-1, eyes="happy", mouth="big", tie=True, curl="heart", blush=0.6)
        if t < 12.2: p.update(x=820); return p, FLOOR, True
        sx = lerp(820, FEETX, smooth(k)); ly = lerp(FLOOR, BEDY, smooth(k)) - math.sin(k * math.pi) * 220
        p.update(x=sx, rot=lerp(0, -90, smooth(k)), face=1 if k > 0.5 else -1, aLs=lerp(10, 170, math.sin(k * math.pi)), aRs=lerp(-10, 170, math.sin(k * math.pi)))
        return p, ly, True
    if t < 16.4:
        p = dict(SLEEP); p.update(eyes="closed", mouth="big", curl="heart", tie=True, blush=0.4)
        if t >= 15.95:
            q = dict(view="side", face=1, rot=0, x=665, lLh=90, lRh=88, eyes="wide", esc=1.5, hsq=0.15, mouth="gape", mopen=0.8, curl="excl", browY=1.2,
                     tie=True, aLs=40, aLe=60, aRs=-30, aRe=60, handL="open", handR="open")
            return q, BEDY + 23, True
        if t >= 15.35: p.update(eyes="squeeze", look=0.4, lookY=-0.5, mouth="flat", curl="spiral", curl_t=15.35)
        if t >= 15.65:
            q = dict(view="side", face=1, rot=0, x=665, lLh=90, lRh=88, eyes="wide", esc=1.8 if t < 15.95 else 1.5, hsq=0.3, mouth="gape", mopen=1,
                     curl="excl", curl_t=15.65, browY=1.6, tie=True, aLs=40, aLe=60, aRs=-30, aRe=60, handL="open", handR="open")
            if t < 15.78: q["squash"] = -0.12 * (1 - seg(t, 15.65, 15.78))
            return q, BEDY + 23, True
        return p, BEDY, True
    if t < 17.0:  # yanked out by the curl
        k = seg(t, 16.4, 16.95)
        p = dict(view="side", face=1, lLh=90, lRh=88, eyes="wide", esc=1.5, mouth="gape", mopen=1, tie=True, curl="excl", rot=lerp(0, 100, k),
                 aLs=150, aRs=150, handL="open", handR="open")
        p["x"] = lerp(665, 1000, ease_in(k)); return p, lerp(BEDY + 23, FLOOR - 150, k) - math.sin(k * math.pi) * 160, True
    if t < 18.6: return p, FLOOR, False
    # follow card: peeks in at the door
    p = dict(view="side", face=-1, x=1050, eyes="open", mouth="big", tie=True, curl="spiral", curl_t=18.9, aLs=60, aLe=-40, handL="point", look=0.3, blush=0.3)
    return p, FLOOR, True

def curl_rope(c, t, head):
    if not (15.95 <= t < 16.5): return
    k = smooth(seg(t, 15.95, 16.3))
    sx, sy = head[0], head[1] - 80
    tx, ty = lerp(sx, HANDLE[0], k), lerp(sy, HANDLE[1], k)
    mx, my = (sx + tx) / 2, min(sy, ty) - 180 * k
    for w_, col in ((19, INK), (11, ORANGE)):
        c.move_to(sx, sy); c.curve_to(mx - 60, my, mx + 60, my, tx, ty); rgb(c, col); c.set_line_width(w_); c.stroke()
    if k > 0.95:
        c.arc(tx, ty, 16, 0, 2 * math.pi); rgb(c, ORANGE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()

def whirlwind(c, t):
    if not (6.7 <= t < 8.4): return
    k = seg(t, 6.7, 8.4)
    pts = [(600, 1250), (300, 1350), (520, 1380), (820, 1300), (800, 1280)]
    i = min(int(k * 4), 3); u = k * 4 - i
    x = lerp(pts[i][0], pts[i + 1][0], smooth(u)); y = lerp(pts[i][1], pts[i + 1][1], smooth(u))
    rnd = random.Random(int(t * 30))
    for j in range(9):
        a = t * 22 + j * 0.7; r = 70 + 30 * math.sin(t * 9 + j)
        c.arc(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.5, 55 + rnd.uniform(-10, 10), 0, 2 * math.pi)
        c.set_source_rgba(0.95, 0.95, 0.98, 0.95); c.fill()
    for j in range(9):
        a = t * 22 + j * 0.7; r = 70 + 30 * math.sin(t * 9 + j)
        c.arc(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.5, 55, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.12, 0.25); c.set_line_width(4); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, INK); c.set_line_width(12)
    for j in range(3):
        a = t * 30 + j * 2.1
        c.move_to(x + math.cos(a) * 60, y + math.sin(a) * 30); c.line_to(x + math.cos(a) * 150, y + math.sin(a) * 90); c.stroke()
        c.save(); c.translate(x + math.cos(a) * 155, y + math.sin(a) * 95); c.scale(1, 0.55); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); rgb(c, ORANGE); c.fill(); rgb(c, INK)
    # flying items
    items = [(6.9, (0.3, 0.6, 1.0), "shirt"), (7.2, (1, 1, 1), "sock"), (7.5, (0.3, 0.6, 1), "brush"), (7.8, (1, 0.6, 0.6), "sock"), (8.0, (0.95, 0.85, 0.3), "duck")]
    for st, col, kind in items:
        u = seg(t, st, st + 0.8)
        if 0 < u < 1:
            ix = x + (u * 380) * (1 if st * 10 % 2 < 1 else -1); iy = y - 200 * math.sin(u * math.pi) + u * 150
            c.save(); c.translate(ix, iy); c.rotate(u * 9)
            if kind == "shirt":
                c.move_to(-30, -25); c.line_to(30, -25); c.line_to(45, -5); c.line_to(25, 0); c.line_to(25, 30); c.line_to(-25, 30); c.line_to(-25, 0); c.line_to(-45, -5); c.close_path()
            elif kind == "sock":
                c.move_to(-8, -30); c.line_to(8, -30); c.line_to(8, 10); c.line_to(25, 18); c.line_to(25, 30); c.line_to(-8, 30); c.close_path()
            elif kind == "brush":
                c.rectangle(-40, -5, 80, 10)
            else:
                c.arc(0, 0, 22, 0, 2 * math.pi)
            rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke(); c.restore()

def falling_toast(c, t):
    k = seg(t, 11.6, 12.0)
    if not (0 < k <= 1) or t > 13.2: return
    x = 790; y = lerp(1000, FLOOR - 20, ease_in(k))
    c.save(); c.translate(x, y); c.rotate(k * 3)
    rounded(c, -18, -14, 36, 30, 8); rgb(c, (0.92, 0.66, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke(); c.restore()

def follow_card(c, t):
    k = back_out(seg(t, 18.95, 19.25), 1.6)
    if k <= 0: return
    c.save(); c.translate(W / 2, 1300); c.scale(k, k)
    rounded(c, -420, -120, 840, 240, 40); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    rounded(c, -430, -130, 840, 240, 40); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.move_to(330, 110); c.line_to(380, 190); c.line_to(250, 110); c.close_path(); rgb(c, WHITE); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(64); e = c.text_extents("FOLLOW"); c.move_to(-10 - e.width / 2 - e.x_bearing, -30); rgb(c, (0.95, 0.4, 0.1)); c.show_text("FOLLOW")
    c.set_font_size(42); s_ = "for a new ZIG story every day"; e = c.text_extents(s_); c.move_to(-10 - e.width / 2 - e.x_bearing, 50); rgb(c, INK); c.show_text(s_)
    # bell
    c.save(); c.translate(-330, -40); c.rotate(math.sin(t * 14) * 0.25)
    c.move_to(-26, 20); c.curve_to(-26, -30, 26, -30, 26, 20); c.line_to(34, 30); c.line_to(-34, 30); c.close_path()
    rgb(c, (1, 0.8, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke(); c.arc(0, 36, 8, 0, 2 * math.pi); c.fill(); c.restore()
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 0.80, (2.7, 410, 1080), (2.8, 410, 1075), 0.5, "io"),
    (0.80, 2.20, (1.0, 600, 1020), (1.08, 580, 1040), 0, "io"),
    (2.20, 2.55, (2.6, 410, 1080), (2.7, 410, 1075), 0.5, "io"),
    (2.55, 3.60, (1.5, 560, 1150), (1.6, 560, 1150), 0, "io"),
    (3.60, 3.95, (2.3, 420, 1100), (2.4, 420, 1095), 0.3, "io"),
    (3.95, 5.30, (1.15, 560, 1100), (1.25, 520, 1120), 0, "io"),
    (5.30, 5.70, (3.0, 270, 1420), (3.2, 270, 1420), 0.4, "io"),
    (5.70, 6.70, (1.8, 520, 1160), (2.0, 580, 1080), 0.4, "crash"),
    (6.70, 9.30, (1.0, 600, 1060), (1.05, 620, 1060), 0, "io"),
    (9.30, 10.30, (1.05, 640, 1000), (2.0, 705, 900), 0, "io"),
    (10.30, 11.30, (1.15, 800, 1030), (1.2, 790, 1030), 0, "io"),
    (11.30, 12.10, (2.1, 760, 900), (2.25, 760, 890), 0.4, "io"),
    (12.10, 14.00, (1.05, 640, 1050), (1.12, 620, 1060), 0, "io"),
    (14.00, 15.10, (2.3, 705, 860), (2.5, 705, 860), 0.3, "io"),
    (15.10, 15.95, (1.9, 560, 1120), (2.0, 580, 1100), 0.4, "io"),
    (15.95, 18.60, (1.0, 640, 1050), (1.06, 660, 1060), 0, "io"),
    (18.60, 20.00, (1.0, 640, 1040), (1.05, 640, 1040), 0, "io"),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    t0, t1, a, b, dof, ease = s; u = seg(t, t0, t1)
    k = back_out(seg(t, t0, t0 + 0.16), 1.2) if ease == "crash" else smooth(u)
    z, cx, cy = (lerp(p_, q_, k) for p_, q_ in zip(a, b))
    return z, cx + math.sin(t * 1.3) * 2.5, cy + math.cos(t * 1.1) * 2
def shake(t):
    sh = 0
    for w_, amp in ((4.8, 10), (6.15, 14), (9.05, 12), (15.65, 14), (16.4, 18), (16.98, 14)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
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
    bed_back(c)
    p, fy, vis = zig_state(t)
    zi = None
    if vis:
        if p.get("rot", 0) == 0: S4.shadow(c, p["x"]) if hasattr(S4, "shadow") else None
        if t >= 18.6:
            c.save(); c.rectangle(DOOR[0], 0, 2000, 3000); c.clip(); zi = zig.draw(c, p, fy, t); c.restore()
        else:
            zi = zig.draw(c, p, fy, t)
    pillow(c, t)
    blanket(c, t, zi["head"][0] if zi else 381)
    draw_clock(c, t)
    whirlwind(c, t); falling_toast(c, t)
    if zi:
        zzz(c, t, zi["head"]); curl_rope(c, t, zi["head"])
        S4.heart_burst(c, t, zi["curl"], 11.55, 10)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.06, 0.04, 0.1, 0.4)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When you hit snooze", "one too many times"], y0=130)
    follow_card(c, t)

BLUR_WINDOWS = [(4.75, 4.95), (6.08, 6.25), (15.62, 15.78), (8.45, 9.0), (12.3, 12.95), (16.4, 16.95)]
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/s_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
