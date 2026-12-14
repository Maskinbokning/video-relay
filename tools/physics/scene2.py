"""Episode 2: 'Push or Pull' — ZIG + MIA. 1080x1920 @30fps."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
from caption import caption

W, H, FPS = 1080, 1920, 30
DUR = 18.6
FLOOR = 1480
WALLX = 560; DOOR_TOP = 640; DOORW = 360
WHACKS = [6.38, 10.66, 16.86]
BONK = 0.9

zig = Char("zig", 1.6); mia = Char("mia", 1.6)

def door_angle(t):
    a = 0.0
    if t < BONK + 0.25: a = math.sin(seg(t, BONK, BONK + 0.25) * math.pi * 3) * 1.5 * (1 - seg(t, BONK, BONK + 0.25))
    for p_ in (2.6, 3.2, 3.8):
        k = seg(t, p_, p_ + 0.2)
        if 0 < k < 1: a = math.sin(k * math.pi * 4) * 1.2 * (1 - k)
    # whack 1
    if 6.30 <= t: a = 92 * ease_out(seg(t, 6.30, 6.40))
    if 8.4 <= t: a = 92 * (1 - smooth(seg(t, 8.4, 9.0)))
    if 10.58 <= t: a = 92 * ease_out(seg(t, 10.58, 10.68))
    if 12.2 <= t: a = 92 * (1 - smooth(seg(t, 12.2, 12.8)))
    if 16.35 <= t: a = 26 * smooth(seg(t, 16.35, 16.78))
    if 16.78 <= t: a = 26 + 68 * ease_out(seg(t, 16.78, 16.88))
    return a

def flat_at(t):
    f = 0
    for w in WHACKS:
        if t >= w: f = back_out(seg(t, w, w + 0.12), 1.2)
    if 8.55 <= t < 10.66: f = 1 - smooth(seg(t, 8.55, 8.95)) + math.sin(seg(t, 8.55, 9.4) * math.pi * 3) * 0.12 * (1 - seg(t, 8.55, 9.4))
    if 12.35 <= t < 16.86: f = 1 - smooth(seg(t, 12.35, 12.75))
    return clamp(f, -0.2, 1)

ZK = [
    (-0.3, dict(x=110, eyes="open", mouth="smile", curl="spiral", lean=5)),
    (0.30, dict(curl="heart", curl_t=0.30, eyes="happy", mouth="bigsmile")),
    (0.86, dict(x=448, lean=12)),
    (0.95, dict(x=430, lean=-14, tilt=-10, eyes="wide", mouth="o", curl="excl", curl_t=0.95)),
    (1.2, dict(x=405, eyes="dizzy")),
    (2.0, dict(x=375, lean=0, tilt=0, eyes="open", mouth="smirk", curl="spiral", curl_t=2.0, aLs=8, aLe=4)),
    (2.35, dict(aLs=45, aLe=10)),
    (3.1, dict(curl="question", curl_t=3.1, mouth="flat")),
    (4.4, dict(tilt=0)), (4.6, dict(tilt=-14)),
    (5.55, dict(curl="excl", curl_t=5.55, eyes="wide", mouth="o")),
    (5.75, dict(tilt=0, lean=0, aLs=45, aLe=10, eyes="open", mouth="flat")),
    (6.2, dict(lean=-16, aLs=40, aLe=20)),
    (6.38, dict(x=360, lean=0, eyes="wide", mouth="o", aLs=30, aLe=10, aRs=-30, aRe=-10)),
    (6.5, dict(curl="droop", curl_t=6.5)),
    (8.6, dict(eyes="dizzy", x=380, aLs=8, aLe=4, aRs=-8, aRe=-4)),
    (10.0, dict(eyes="open", mouth="flat")),
    (10.4, dict(face=1, curl="spiral", curl_t=10.3, mouth="smile")),
    (10.66, dict(x=360, eyes="wide", mouth="o", curl="excl", curl_t=10.66, aLs=30, aRs=-30)),
    (12.5, dict(eyes="dizzy", curl="droop", curl_t=12.5)),
    (12.9, dict(x=380, eyes="open", mouth="smile", aLs=8, aRs=-8)),
    (13.9, dict(curl="heart", curl_t=13.9, eyes="happy", mouth="bigsmile")),
    (15.6, dict(x=380, lean=0)),
    (15.9, dict(x=375, aLs=45, aLe=10, mouth="smirk", eyes="open")),
    (16.4, dict(lean=-10, aLs=42, aLe=16)),
    (16.86, dict(x=360, lean=0, eyes="wide", mouth="o", aLs=30, aLe=10, aRs=-30)),
    (17.3, dict(eyes="dizzy", mouth="smile")),
]

MK = [
    (0.0, dict(x=880, face=-1, lLh=85, lLk=-85, lRh=78, lRk=-78, aLs=62, aLe=26, aRs=40, aRe=40, eyes="open", mouth="smile", pom="ball")),
    (0.35, dict(eyes="happy")),
    (0.95, dict(eyes="wide", mouth="o", aRs=140, aRe=80)),
    (1.8, dict(eyes="happy", mouth="bigsmile")),
    (2.6, dict(eyes="open", mouth="smile", aRs=40, aRe=40)),
    (6.4, dict(eyes="wide", mouth="o", aRs=140, aRe=80)),
    (6.8, dict(eyes="happy", mouth="bigsmile")),
    (8.4, dict(eyes="open", mouth="o", aRs=40, aRe=40)),
    (9.0, dict(lLh=4, lLk=0, lRh=-4, lRk=0, aLs=8, aLe=4, aRs=-8, aRe=-4, x=880, mouth="smile")),
    (10.2, dict(x=745)),
    (10.45, dict(aLs=8, aLe=4)), (10.62, dict(aLs=58, aLe=6, lean=8)),
    (10.9, dict(eyes="wide", mouth="o", aLs=135, aLe=85, aRs=135, aRe=85, lean=0)),
    (12.9, dict(eyes="open", mouth="smile", aLs=8, aLe=4, aRs=-8, aRe=-4)),
    (13.6, dict(pom="heart", eyes="happy", mouth="bigsmile")),
    (16.5, dict(aLs=8, aLe=4)), (16.82, dict(aLs=58, aLe=6, lean=8, eyes="open", mouth="smile")),
    (17.0, dict(eyes="wide", mouth="o", aLs=135, aLe=85, aRs=135, aRe=85, lean=0)),
]

CAM = [(0.0, 1.2, 420, 1070), (0.85, 1.1, 560, 985), (0.95, 1.55, 480, 880), (1.9, 1.6, 480, 880),
       (2.2, 1.1, 560, 985), (4.45, 1.1, 560, 985), (4.7, 1.9, 450, 640), (5.35, 1.9, 450, 640),
       (5.6, 1.15, 520, 975), (6.35, 1.15, 520, 975), (6.55, 1.35, 430, 960), (8.3, 1.35, 430, 960),
       (8.8, 1.1, 560, 985), (13.3, 1.1, 560, 985), (13.8, 1.3, 560, 960), (15.5, 1.3, 560, 960),
       (15.9, 1.1, 560, 985), (16.9, 1.1, 560, 985), (17.25, 1.65, 410, 870), (18.6, 1.75, 410, 860)]

def cam_at(t):
    z, cx, cy = CAM[-1][1:]
    if t <= CAM[0][0]: z, cx, cy = CAM[0][1:]
    for a, b in zip(CAM, CAM[1:]):
        if a[0] <= t <= b[0]:
            k = smooth((t - a[0]) / (b[0] - a[0]))
            z, cx, cy = (lerp(x, y, k) for x, y in zip(a[1:], b[1:])); break
    sh = 0
    for w in WHACKS + [BONK]:
        k = seg(t, w, w + 0.35)
        if 0 < k < 1: sh += (1 - k) * 22
    return z, cx + math.sin(t * 90) * sh, cy + math.cos(t * 77) * sh * 0.7

def zig_pose(t):
    p = pose_at(ZK, t)
    if -0.3 <= t <= 0.86: walk_legs(p, (t + 0.3) * 10, 24)
    if 2.35 < t < 4.4:
        for q in (2.6, 3.2, 3.8):
            k = seg(t, q - 0.1, q + 0.2)
            if 0 < k < 1: p["lean"] = p.get("lean", 0) + math.sin(k * math.pi) * 12
    if p.get("eyes") == "dizzy": p["tilt"] = math.sin(t * 7) * 7
    p["flat"] = flat_at(t)
    return p

def mia_pose(t):
    p = pose_at(MK, t)
    if 9.15 <= t <= 10.2: walk_legs(p, (t - 9.15) * 10, 22)
    if p.get("mouth") == "bigsmile" and p.get("eyes") == "happy" and t < 9:
        p["bob"] = -abs(math.sin(t * 14)) * 5
    return p

# ---------------- scenery ----------------
def bricks(c, x0, y0, x1, y1):
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(0.72, 0.36, 0.26); c.fill()
    c.set_source_rgba(0.45, 0.2, 0.15, 0.6); c.set_line_width(3)
    y = y0; r = 0
    while y < y1:
        c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        off = 20 if r % 2 else 0
        x = x0 + off
        while x < x1:
            c.move_to(x, y); c.line_to(x, min(y + 34, y1)); c.stroke(); x += 40
        y += 34; r += 1

def scenery_back(c, t):
    # exterior sky
    g = cairo.LinearGradient(0, -400, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.86, 0.94, 1.0)
    c.rectangle(-500, -600, WALLX + 500, FLOOR + 600); c.set_source(g); c.fill()
    for i, (cx_, cy_) in enumerate(((120, 300), (380, 180))):
        x = cx_ + (t * 8 + i * 50) % 140 - 70
        for dx, dy, r in ((0, 0, 40), (40, -14, 48), (85, 0, 36)):
            c.arc(x + dx, cy_ + dy, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    # street lamp
    c.set_source_rgb(0.25, 0.28, 0.32); c.rectangle(52, 760, 14, FLOOR - 760); c.fill()
    c.arc(59, 750, 26, math.pi, 2 * math.pi); c.fill()
    # bush
    for dx, r in ((-10, 60), (60, 75), (140, 55)):
        c.arc(140 + dx, FLOOR - 30, r, math.pi, 2 * math.pi); c.set_source_rgb(0.32, 0.64, 0.38); c.fill()
    # sidewalk
    c.rectangle(-500, FLOOR, WALLX + 500, 900); c.set_source_rgb(0.72, 0.72, 0.74); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3)
    for x in range(-400, WALLX, 160): c.move_to(x, FLOOR); c.line_to(x - 120, FLOOR + 900); c.stroke()
    # interior
    g = cairo.LinearGradient(0, 300, 0, FLOOR)
    g.add_color_stop_rgb(0, 0.99, 0.9, 0.76); g.add_color_stop_rgb(1, 0.97, 0.8, 0.64)
    c.rectangle(WALLX, 300, 1500, FLOOR - 300); c.set_source(g); c.fill()
    c.rectangle(WALLX, -600, 1500, 900); c.set_source_rgb(0.9, 0.82, 0.74); c.fill()
    c.rectangle(WALLX, 292, 1500, 12); c.set_source_rgb(0.75, 0.62, 0.52); c.fill()
    c.rectangle(WALLX, 1280, 1500, FLOOR - 1280); c.set_source_rgb(0.82, 0.55, 0.42); c.fill()
    c.rectangle(WALLX, FLOOR, 1500, 900); c.set_source_rgb(0.62, 0.42, 0.3); c.fill()
    # lamp
    lx = 900
    rg = cairo.RadialGradient(lx, 450, 10, lx, 450, 280)
    rg.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.4); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.arc(lx, 450, 280, 0, 2 * math.pi); c.set_source(rg); c.fill()
    c.set_source_rgb(0.3, 0.25, 0.22); c.set_line_width(4); c.move_to(lx, 304); c.line_to(lx, 420); c.stroke()
    c.move_to(lx - 55, 460); c.curve_to(lx - 50, 410, lx + 50, 410, lx + 55, 460); c.close_path()
    c.set_source_rgb(0.95, 0.55, 0.25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # framed picture
    rounded(c, 760, 600, 220, 170, 10); c.set_source_rgb(0.55, 0.38, 0.28); c.fill()
    rounded(c, 774, 614, 192, 142, 6); c.set_source_rgb(1.0, 0.85, 0.55); c.fill()
    c.arc(870, 690, 34, 0, 2 * math.pi); c.set_source_rgb(1, 0.5, 0.35); c.fill()
    # chair (behind Mia)
    c.set_source_rgb(0.45, 0.28, 0.2); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(860, 1318); c.line_to(965, 1318); c.stroke()
    c.move_to(960, 1318); c.line_to(980, 1120); c.stroke()
    c.move_to(870, 1318); c.line_to(865, FLOOR); c.stroke(); c.move_to(955, 1318); c.line_to(962, FLOOR); c.stroke()

def table(c):
    c.set_source_rgb(0.45, 0.28, 0.2); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(650, 1240); c.line_to(790, 1240); c.stroke()
    c.move_to(720, 1240); c.line_to(720, FLOOR - 10); c.stroke()
    c.move_to(670, FLOOR - 6); c.line_to(770, FLOOR - 6); c.stroke()
    # cup
    c.move_to(735, 1232); c.line_to(770, 1232); c.line_to(766, 1196); c.line_to(739, 1196); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

def facade(c):
    bricks(c, WALLX - 22, -600, WALLX + 22, DOOR_TOP)
    c.rectangle(WALLX - 26, DOOR_TOP - 16, 52, 18); c.set_source_rgb(0.35, 0.3, 0.28); c.fill()
    # awning (exterior)
    c.move_to(WALLX - 22, 470); c.line_to(WALLX - 230, 540); c.line_to(WALLX - 230, 575); c.line_to(WALLX - 22, 520); c.close_path()
    c.set_source_rgb(0.9, 0.3, 0.25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i in range(5):
        x = WALLX - 22 - i * 42
        c.move_to(x, 470 + i * 14); c.line_to(x - 21, 477 + i * 14); c.line_to(x - 21, 512 + i * 14); c.line_to(x, 505 + i * 14); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    # signs
    sign(c, WALLX - 205, 590, "PULL", -1)
    sign(c, WALLX + 30, 590, "PUSH", -1)
    # threshold
    c.rectangle(WALLX - 30, FLOOR - 4, 60, 12); c.set_source_rgb(0.35, 0.3, 0.28); c.fill()

def sign(c, x, y, word, arrow):
    c.save()
    c.set_source_rgb(0.3, 0.3, 0.32); c.set_line_width(4)
    c.move_to(x + 30, y - 8); c.line_to(x + 30, y); c.move_to(x + 145, y - 8); c.line_to(x + 145, y); c.stroke()
    rounded(c, x, y, 175, 74, 12); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(40)
    e = c.text_extents(word)
    c.move_to(x + 64 - e.x_bearing, y + 52); c.show_text(word)
    # arrow
    ax, ay = x + 34, y + 37
    c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(ax + 18, ay); c.line_to(ax - 14, ay); c.stroke()
    c.move_to(ax - 2, ay - 12); c.line_to(ax - 16, ay); c.line_to(ax - 2, ay + 12); c.stroke()
    c.restore()

def door(c, t, front):
    a = door_angle(t); s = math.sin(math.radians(abs(a)))
    w = DOORW * s
    if a >= 0:
        x0 = WALLX - max(w, 8); x1 = WALLX + 8 * (1 - s)
    else:
        x0 = WALLX - 8; x1 = WALLX + max(w, 8)
    if front != (abs(a) > 20): return  # open door drawn in front of characters, closed one behind
    y0, y1 = DOOR_TOP + 4, FLOOR - 4
    persp = 18 * s
    c.move_to(WALLX, y0); c.line_to(x0, y0 - persp); c.line_to(x0, y1 + persp); c.line_to(WALLX, y1)
    c.line_to(x1, y1); c.line_to(x1, y0); c.close_path()
    c.set_source_rgba(0.6, 0.85, 1.0, 0.28 + 0.25 * (1 - s)); c.fill_preserve()
    c.set_source_rgb(0.22, 0.24, 0.28); c.set_line_width(12 if s > 0.2 else 8); c.stroke()
    if s > 0.2:
        c.set_source_rgba(1, 1, 1, 0.55 * s); c.set_line_width(10)
        for k in (0.25, 0.4):
            xa = lerp(WALLX, x0, k); xb = lerp(WALLX, x0, k + 0.18)
            c.move_to(xa, y0 + 120); c.line_to(xb, y0 + 40); c.stroke()
        hx = lerp(WALLX, x0, 0.9)
        c.set_source_rgb(0.75, 0.6, 0.2); c.set_line_width(10); c.move_to(hx, 1080); c.line_to(hx, 1180); c.stroke()
    else:
        c.set_source_rgb(0.75, 0.6, 0.2); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(WALLX - 10, 1130); c.line_to(WALLX - 34, 1130); c.stroke()
        c.move_to(WALLX - 34, 1100); c.line_to(WALLX - 34, 1160); c.stroke()

def stars(c, t, center):
    for t0 in (BONK, 8.6, 12.4, 17.2):
        k = seg(t, t0 + 0.15, t0 + 1.6)
        if 0 < k < 1:
            for i in range(3):
                a = t * 5 + i * 2.09
                x = center[0] + math.cos(a) * 85; y = center[1] - 95 + math.sin(a) * 22
                s = 15
                c.move_to(x, y - s)
                for j in range(1, 10):
                    r = s if j % 2 == 0 else s * 0.45; an = -math.pi / 2 + j * math.pi / 5
                    c.line_to(x + math.cos(an) * r, y + math.sin(an) * r)
                c.close_path(); c.set_source_rgba(1, 0.82, 0.15, 1 - k * 0.3); c.fill_preserve()
                c.set_source_rgba(0.1, 0.1, 0.12, 1 - k * 0.3); c.set_line_width(3); c.stroke()

def impact(c, t):
    for w in [BONK] + WHACKS:
        k = seg(t, w, w + 0.25)
        if 0 < k < 1:
            x, y = (WALLX - 10, 830) if w == BONK else (WALLX - 300, 900)
            c.set_source_rgba(1, 1, 1, 1 - k); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(8):
                an = i * math.pi / 4
                r0 = 30 + k * 60; r1 = r0 + 40
                c.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0); c.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1); c.stroke()

def sparkles(c, t, src, t0):
    k = seg(t, t0, t0 + 1.0)
    if not (0 < k < 1): return
    for i in range(6):
        a = i / 6 * 2 * math.pi; r = 40 + k * 90
        x, y = src[0] + math.cos(a) * r, src[1] - 40 + math.sin(a) * r * 0.8; s = 10 * (1 - k)
        c.move_to(x, y - s * 2); c.line_to(x + s * 0.5, y - s * 0.5); c.line_to(x + s * 2, y); c.line_to(x + s * 0.5, y + s * 0.5)
        c.line_to(x, y + s * 2); c.line_to(x - s * 0.5, y + s * 0.5); c.line_to(x - s * 2, y); c.line_to(x - s * 0.5, y - s * 0.5); c.close_path()
        c.set_source_rgb(1, 0.85, 0.3); c.fill()

def shadow(c, x, w=80):
    c.save(); c.translate(x, FLOOR + 4); c.scale(1, 0.18); c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, 0.16); c.fill()

def frame(c, t):
    z, cx, cy = cam_at(t)
    c.save(); c.set_source_rgb(0, 0, 0); c.paint()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    scenery_back(c, t)
    mp = mia_pose(t); zp = zig_pose(t)
    shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    table(c)
    door(c, t, front=False)
    facade(c)
    shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    door(c, t, front=True)
    impact(c, t)
    stars(c, t, zi["head"])
    sparkles(c, t, zi["curl"], 13.9); sparkles(c, t, (mi["head"][0], mi["head"][1] - 110), 13.6)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.48, H * 0.3, W / 2, H * 0.48, H * 0.75)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.1, 0.05, 0, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When you push a PULL door", "in front of your crush"])

def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); frame(c, t); s.write_to_png(path)

def render_video(path, t0=0, t1=DUR):
    tmp = path.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    for i in range(int(round((t1 - t0) * FPS))):
        frame(c, t0 + i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, path)
    return rc

if __name__ == "__main__":
    if sys.argv[1] == "frames":
        for t in map(float, sys.argv[2:]): render_png(t, f"out/g_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
