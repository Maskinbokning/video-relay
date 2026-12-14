"""ZIG ep5: 'When you wave back but it wasn't for you' — street. 1080x1920 @30, 22 s (3.4 s follow outro)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FLOOR = 1500
RG = 1760            # road (taxi wheels)
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

def wave(p, t, side="R", speed=14, big=True, phase=0.0):
    a = 150 if big else 120
    p["a%ss" % side] = a + math.sin(t * speed + phase) * 22
    p["a%se" % side] = 25 + math.sin(t * speed + phase + 1) * 25
    p["hand" + side] = "open"

# ---------------- taxi ----------------
def taxi_x(t):
    if t < 10.2: return 3000
    if t < 16.8: return lerp(2700, 1150, ease_out(seg(t, 10.2, 10.95)))
    return lerp(1150, -1700, ease_in(seg(t, 16.8, 18.6)) * 0.6 + seg(t, 16.8, 18.6) * 0.4)
def taxi_door(t):   # rear door open amount
    return smooth(seg(t, 12.75, 12.95)) * (1 - smooth(seg(t, 13.5, 13.7)))
def taxi(c, t, inside=None):
    cx = taxi_x(t)
    if cx > 2400 or cx < -1500: return
    bounce = math.sin(t * 30) * 3 if (10.2 < t < 10.95 or t > 16.8) else 0
    c.save(); c.translate(0, bounce)
    # body
    rounded(c, cx - 440, RG - 340, 880, 250, 50); rgb(c, (1.0, 0.8, 0.15)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    # cabin
    c.move_to(cx - 280, RG - 338); c.line_to(cx - 200, RG - 560); c.line_to(cx + 250, RG - 560); c.line_to(cx + 330, RG - 338); c.close_path()
    rgb(c, (1.0, 0.8, 0.15)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # windows (front = left, car drives left)
    def wf(cc): cc.move_to(cx - 255, RG - 360); cc.line_to(cx - 190, RG - 530); cc.line_to(cx + 10, RG - 530); cc.line_to(cx + 10, RG - 360); cc.close_path()
    def wr(cc): cc.move_to(cx + 40, RG - 360); cc.line_to(cx + 40, RG - 530); cc.line_to(cx + 235, RG - 530); cc.line_to(cx + 300, RG - 360); cc.close_path()
    for fn in (wf, wr):
        fn(c); rgb(c, (0.72, 0.86, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    # driver (front window)
    c.save(); wf(c); c.clip()
    c.arc(cx - 90, RG - 420, 62, 0, 2 * math.pi); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.arc(cx - 125, RG - 430, 7, 0, 2 * math.pi); rgb(c, INK); c.fill()
    c.move_to(cx - 140, RG - 395); c.line_to(cx - 110, RG - 395); c.set_line_width(5); c.stroke()
    c.rectangle(cx - 160, RG - 500, 140, 30); rgb(c, (0.15, 0.15, 0.2)); c.fill()   # flat cap
    c.restore()
    # ZIG inside (rear window)
    if inside:
        c.save(); wr(c); c.clip(); inside(cx); c.restore()
        wr(c); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(10); c.move_to(cx + 200, RG - 520); c.line_to(cx + 250, RG - 380); c.stroke()
    # door line / handle
    rgb(c, INK); c.set_line_width(4)
    c.move_to(cx + 25, RG - 338); c.line_to(cx + 25, RG - 120); c.stroke()
    c.move_to(cx + 330, RG - 338); c.line_to(cx + 330, RG - 120); c.stroke()
    rounded(c, cx + 60, RG - 300, 50, 14, 6); c.fill()
    # checker stripe + TAXI sign
    for i in range(16):
        c.rectangle(cx - 400 + i * 50, RG - 230, 25, 22); rgb(c, INK); c.fill()
        c.rectangle(cx - 375 + i * 50, RG - 208, 25, 22); c.fill()
    rounded(c, cx - 60, RG - 625, 150, 66, 14); rgb(c, (1, 0.95, 0.6)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(42)
    e = c.text_extents("TAXI"); c.move_to(cx + 15 - e.width / 2 - e.x_bearing, RG - 576); rgb(c, INK); c.show_text("TAXI")
    # open door panel swinging out (toward camera = drawn as a slab)
    o = taxi_door(t)
    if o > 0.02:
        c.rectangle(cx + 25 + 305 * (1 - o), RG - 338, 305 * o * 0.35 + 10, 240); rgb(c, (0.95, 0.75, 0.12)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # lights
    c.arc(cx - 425, RG - 250, 18, 0, 2 * math.pi); rgb(c, (1, 1, 0.8)); c.fill()
    rounded(c, cx + 415, RG - 280, 20, 50, 6); rgb(c, (0.9, 0.15, 0.1)); c.fill()
    # wheels
    for wx in (cx - 270, cx + 270):
        c.arc(wx, RG - 70, 72, 0, 2 * math.pi); rgb(c, (0.12, 0.12, 0.14)); c.fill()
        c.arc(wx, RG - 70, 34, 0, 2 * math.pi); rgb(c, (0.75, 0.75, 0.8)); c.fill()
        ang = -taxi_x(t) / 72
        c.set_line_width(6); rgb(c, (0.4, 0.4, 0.45))
        for k in range(3):
            a = ang + k * 2.09; c.move_to(wx, RG - 70); c.line_to(wx + math.cos(a) * 32, RG - 70 + math.sin(a) * 32); c.stroke()
    c.restore()
    # screech smoke
    for t0 in (10.75, 16.8):
        k = seg(t, t0, t0 + 0.7)
        if 0 < k < 1:
            for i in range(5):
                c.arc(cx + 300 + i * 60 + k * 120, RG - 40 - i * 10 - k * 60, 30 + k * 50, 0, 2 * math.pi)
                c.set_source_rgba(0.85, 0.85, 0.85, 0.6 * (1 - k)); c.fill()

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=1560, face=-1, eyes="open", mouth="smile", curl="spiral", look=0.0),
    K(1.3, x=1150),
    K(2.25, look=0.2, eyes="wide", esc=1.35, mouth="o", curl="excl", curl_t=2.25),
    K(2.55, esc=1.0, eyes="happy", mouth="big", curl="heart", curl_t=2.55),
    K(4.4, x=1150),
    K(5.45, eyes="open", mouth="big", look=-0.6, sweat=0.0),
    K(5.75, look=-1, lookY=0, mouth="flat", sweat=0.8, curl="question", curl_t=5.75),
    K(6.0, curl="droop", curl_t=6.0, blush=0.8),
    K(7.4, eyes="open", look=0.4, mouth="flat"),
    # cover 1: stretch
    K(7.55, aLs=170, aLe=10, aRs=-170, aRe=-10, handL="open", handR="open", lean=-12, tilt=8, eyes="squeeze", mouth="o", mopen=0.6),
    K(8.0, lean=12, tilt=-8),
    K(8.3, lean=0, tilt=0, aLs=10, aLe=8, aRs=-10, aRe=-8, eyes="open", mouth="smile", handL="relax", handR="relax"),
    # cover 2: hair pat (curl)
    K(8.5, aRs=170, aRe=60, handR="open", look=0.4, lookY=-0.8),
    K(9.15, aRs=-10, aRe=-8, handR="relax", lookY=0, mouth="smug", eyes="smug", lid=0.3),
    # cover 3: hail a taxi
    K(9.35, aRs=-165, aRe=-5, handR="open", face=-1, look=-0.8, lid=0, eyes="open", mouth="smile", lean=-6),
    K(10.2, aRs=-165, aRe=-5),
    K(10.55, eyes="wide", esc=1.3, mouth="gape", mopen=0.7, curl="excl", curl_t=10.55, aRs=-60, aRe=-20),
    K(11.0, esc=1.0, eyes="open", mouth="flat", aRs=-10, aRe=-8, handR="relax", sweat=0.6),
    K(11.3, look=1, lookY=0.1),          # looks at camera (side view: toward viewer)
    K(11.7, look=-1, lid=0.2),
    K(12.3, x=1150, mouth="smile", eyes="smug"),
    K(12.75, x=1330, face=1),
    K(13.15, bob=40, lean=30),
    K(13.45, bob=520, lean=40),
]
def zig_pose(t):
    p = pose_at(ZK, t)
    if t < 1.3: walk(p, t * 9, 22)
    if 2.9 <= t < 5.45:
        wave(p, t, "R", 16); wave(p, t, "L", 16, phase=1.5)
        if t < 4.4: p["bob"] = -abs(math.sin(t * 8)) * 60; p["squash"] = 0.06 * math.sin(t * 16)
    if 5.45 <= t < 7.4:   # frozen mid-wave
        p["aRs"], p["aRe"], p["handR"] = 150, 30, "open"; p["aLs"], p["aLe"], p["handL"] = 150, 10, "open"
        if t > 6.4: p["aLs"], p["aLe"] = lerp(150, 120, seg(t, 6.4, 7.4)), 10
    if 8.5 <= t < 9.15:
        p["aRs"] = 170 + math.sin(t * 22) * 10
    if 12.3 <= t < 12.75: walk(p, (t - 12.3) * 10, 18)
    return p
def zig_curl_squash(t):
    return 8.6 <= t < 9.1

def zig_in_taxi(t):
    p = dict(DEFAULT); p.update(dict(x=0, face=-1, eyes="open", mouth="flat", curl="spiral", curl_t=13.9))
    if t < 14.6: return p
    if t < 15.2:
        p["aLs"] = lerp(10, 120, seg(t, 14.7, 15.0)); p["aLe"] = 40; p["handL"] = "open"; p["eyes"] = "open"; p["mouth"] = "flat"; p["look"] = -1
        return p
    if t < 15.75:   # checks behind him
        p["face"] = 1; p["look"] = 1; p["eyes"] = "wide" if t > 15.35 else "open"; p["mouth"] = "o"; p["curl"] = "question"; p["curl_t"] = 15.2
        p["aLs"], p["aLe"] = 60, 40
        return p
    p["face"] = -1; p["eyes"] = "happy"; p["mouth"] = "big"; p["curl"] = "heart"; p["curl_t"] = 15.85; p["blush"] = 0.6
    wave(p, t, "L", 16); wave(p, t, "R", 16, phase=1.5)
    return p

# ---------------- MIA & REX ----------------
MK = [
    K(0.0, x=250, face=1, eyes="open", mouth="smile", look=0.6),
    K(1.4, eyes="happy", mouth="big"),
    K(6.4, eyes="open", mouth="smile"),
    K(7.4, x=250),
    K(11.9, eyes="open", mouth="flat", lid=0.45, look=1),
    K(13.8, eyes="happy", mouth="big", lid=0),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 1.35 <= t < 6.3: wave(p, t, "R", 13); p["lookY"] = 0
    if 7.1 <= t < 7.45: p["aRs"], p["aRe"], p["handR"] = 120, 30, "open"
    if 13.9 <= t < 22: wave(p, t, "R", 12)
    return p
RK = [
    K(4.3, x=2150, face=-1, mouth="big", eyes="open", aRs=-150, aRe=-20, handR="open"),
    K(6.0, x=1500),
    K(7.15, x=470, aRs=-120, aRe=-30),
    K(7.45, face=1, aRs=-10, aRe=-8, handR="relax", mouth="smile"),
    K(11.9, mouth="flat", look=1),
    K(14.2, mouth="smile"),
]
def rex_pose(t):
    p = pose_at(RK, t)
    if 4.3 <= t < 7.15: walk(p, (t - 4.3) * 10, 22, swagger=0.7)
    if 4.3 <= t < 6.4:
        p["aRs"] = -150 - math.sin(t * 14) * 20; p["aRe"] = -20; p["handR"] = "open"
    if 16.6 <= t: wave(p, t, "L", 12, phase=0.7); p["aLs"] = -p["aLs"]; p["aLe"] = -p["aLe"]
    return p

# ---------------- set ----------------
random.seed(4)
WINS = [(x, y, random.random()) for x in range(-1500, 3000, 260) for y in (420, 700)]
def street(c, t):
    g = cairo.LinearGradient(0, -1200, 0, 900); g.add_color_stop_rgb(0, 0.45, 0.72, 0.95); g.add_color_stop_rgb(1, 0.82, 0.92, 1.0)
    c.rectangle(-3000, -3000, 9000, 4200); c.set_source(g); c.fill()
    for i, x in enumerate(range(-1600, 3200, 640)):
        h = 900 + (i * 137) % 400; col = [(0.93, 0.78, 0.62), (0.80, 0.86, 0.80), (0.92, 0.70, 0.62), (0.78, 0.80, 0.90)][i % 4]
        c.rectangle(x, FLOOR - h - 300, 620, h + 300); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.rectangle(x, FLOOR - h - 320, 620, 30); rgb(c, tuple(v * 0.8 for v in col)); c.fill()
        for wx in range(x + 60, x + 600, 180):
            for wy in range(FLOOR - h - 200, FLOOR - 420, 230):
                c.rectangle(wx, wy, 110, 140); rgb(c, (0.62, 0.8, 0.92)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        # shop window / awning at ground
        c.rectangle(x + 40, FLOOR - 360, 540, 360); rgb(c, (0.7, 0.86, 0.95)); c.fill_preserve(); rgb(c, INK); c.stroke()
        for k in range(6):
            c.rectangle(x + 30 + k * 93, FLOOR - 430, 93, 70); rgb(c, (0.9, 0.3, 0.3) if (k + i) % 2 else (1, 1, 1)); c.fill()
        c.rectangle(x + 30, FLOOR - 430, 560, 70); rgb(c, INK); c.set_line_width(4); c.stroke()
    # trees
    for tx in (-700, 700, 1950):
        c.rectangle(tx - 18, FLOOR - 420, 36, 420); rgb(c, (0.5, 0.35, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        for dx, dy, r in ((0, -520, 150), (-110, -440, 110), (110, -440, 110)):
            sw = math.sin(t * 1.5 + tx) * 6
            c.arc(tx + dx + sw, FLOOR + dy, r, 0, 2 * math.pi); rgb(c, (0.42, 0.72, 0.38)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # sidewalk, curb, road
    c.rectangle(-3000, FLOOR, 9000, 110); rgb(c, (0.86, 0.84, 0.8)); c.fill()
    for x in range(-3000, 6000, 220):
        c.move_to(x, FLOOR); c.line_to(x - 30, FLOOR + 110); c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3); c.stroke()
    c.rectangle(-3000, FLOOR + 110, 9000, 26); rgb(c, (0.7, 0.7, 0.72)); c.fill()
    c.rectangle(-3000, FLOOR + 136, 9000, 4000); rgb(c, (0.35, 0.36, 0.4)); c.fill()
    for x in range(-3000, 6000, 360):
        c.rectangle(x, RG + 90, 180, 18); rgb(c, (0.95, 0.95, 0.9)); c.fill()

# ---------------- camera ----------------
def zc(t): return zig_pose(t)["x"]
SHOTS = [
    (0.00, 1.30, (1.25, 1350, 1000), (1.3, 1200, 1000)),
    (1.30, 2.20, (1.5, 330, 900), (1.6, 320, 880)),
    (2.20, 2.90, (2.4, 1130, 700), (2.6, 1130, 690)),
    (2.90, 4.40, (0.70, 720, 1180), (0.74, 720, 1170)),
    (4.40, 5.40, (0.72, 950, 1170), (0.74, 1380, 1170)),
    (5.40, 6.20, (2.3, 1140, 720), (2.6, 1140, 710)),
    (6.20, 7.40, (0.72, 900, 1170), (0.74, 720, 1170)),
    (7.40, 8.40, (1.3, 1150, 980), (1.35, 1150, 980)),
    (8.40, 9.25, (2.0, 1150, 760), (2.15, 1150, 750)),
    (9.25, 10.20, (1.2, 1250, 980), (1.25, 1300, 980)),
    (10.20, 11.20, (0.8, 1300, 1250), (0.84, 1220, 1250)),
    (11.20, 12.00, (2.4, 1150, 720), (2.6, 1150, 710)),
    (12.00, 12.60, (1.4, 360, 930), (1.45, 360, 920)),
    (12.60, 13.80, (0.85, 1230, 1150), (0.88, 1230, 1150)),
    (13.80, 14.60, (1.5, 330, 900), (1.55, 330, 890)),
    (14.60, 16.80, (2.0, 1260, 1290), (2.2, 1265, 1290)),
    (16.80, 18.60, (0.66, 750, 1260), (0.66, 380, 1260)),
    (18.60, 22.0, (0.66, 380, 1260), (0.67, 380, 1260)),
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
    for w_, amp in ((10.75, 12), (7.2, 6)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def sweat_drop(c, head, t, t0):
    if not (t0 <= t < t0 + 1.5): return
    k = seg(t, t0, t0 + 1.2)
    c.save(); c.translate(head[0] - 90, head[1] - 40 + k * 60); c.scale(1.4, 1.4)
    c.move_to(0, -20); c.curve_to(14, 0, 14, 14, 0, 16); c.curve_to(-14, 14, -14, 0, 0, -20)
    rgb(c, (0.55, 0.8, 1)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke(); c.restore()
def hifive(c, t, pos):
    k = seg(t, 7.2, 7.5)
    if 0 < k < 1:
        c.set_source_rgba(1, 0.85, 0.2, 1 - k); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(10):
            a = i * math.pi / 5; r0 = 30 + k * 80
            c.move_to(pos[0] + math.cos(a) * r0, pos[1] + math.sin(a) * r0); c.line_to(pos[0] + math.cos(a) * (r0 + 50), pos[1] + math.sin(a) * (r0 + 50)); c.stroke()

def frame_one(c, t):
    s = shot_at(t)
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    c.save(); world(c, z, cx, cy)
    street(c, t)
    # MIA + REX
    mp = mia_pose(t)
    for P_, ch in ((mp, mia),):
        c.save(); c.translate(P_["x"], FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        mi = ch.draw(c, P_, FLOOR, t)
    if t >= 4.3:
        rp = rex_pose(t)
        c.save(); c.translate(rp["x"], FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        ri = rex.draw(c, rp, FLOOR, t)
    # ZIG on the sidewalk
    zi = None
    if t < 13.7 and t < 18.6:
        zp = zig_pose(t)
        if zig_curl_squash(t): zp["hsq"] = 0.0
        c.save(); c.translate(zp["x"], FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
        if t >= 12.9:
            c.save(); c.rectangle(-5000, -5000, 12000, 5000 + RG - 110); c.clip()
            zi = zig.draw(c, zp, FLOOR, t); c.restore()
        else:
            zi = zig.draw(c, zp, FLOOR, t)
        sweat_drop(c, zi["head"], t, 5.75); sweat_drop(c, zi["head"], t, 11.1)
        if 8.6 <= t < 9.1:   # curl gets squashed by the pat
            k = abs(math.sin((t - 8.6) * 12))
            c.save(); c.translate(zi["curl"][0], zi["curl"][1]); c.scale(1.3, 0.6 + 0.4 * k)
            c.arc(0, 0, 26, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0); c.fill(); c.restore()
    hifive(c, t, (380, FLOOR - 980))
    # taxi (foreground lane)
    def inside(cx_):
        if t < 13.7: return
        p = zig_in_taxi(t); p["x"] = cx_ + 140
        zig.draw(c, p, RG - 440 + 640, t)
    taxi(c, t, inside)
    if mp and t >= 1.35:
        pass
    if zi is None and 15.85 <= t < 17.2:
        S4.heart_burst(c, t, (taxi_x(t) + 140, RG - 460), 15.85, 10)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When you wave back", "but it wasn't for you"], y0=130)

BLUR_WINDOWS = [(10.5, 10.75), (16.9, 17.6)]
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e5_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
