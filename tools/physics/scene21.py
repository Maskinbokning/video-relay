"""ZIG ep15 (VUXEN 4.0): 'My printer hates me.' — office. The printer refuses ZIG, REX kicks it, the printer buries REX
in paper and prints ZIG an 'Employee of the Month' certificate. Clear staging, one action at a time.
1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import scene10 as S10
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
PX, PTOP = 960, FLOOR - 560          # printer centre x, printer top
TRAY = (842, FLOOR - 410)             # paper comes out here (left side)
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

# ---------------- set ----------------
def office(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.82, 0.86, 0.9)); c.fill()
    # window with city
    c.rectangle(-60, FLOOR - 1250, 520, 520); rgb(c, (0.62, 0.8, 0.95)); c.fill()
    for i, (bx, bh) in enumerate(((-40, 300), (60, 420), (170, 260), (270, 380), (360, 300))):
        c.rectangle(bx, FLOOR - 730 - bh, 90, bh); rgb(c, (0.55, 0.62, 0.72) if i % 2 else (0.48, 0.55, 0.66)); c.fill()
    c.rectangle(-60, FLOOR - 1250, 520, 520); rgb(c, INK); c.set_line_width(10); c.stroke()
    c.move_to(200, FLOOR - 1250); c.line_to(200, FLOOR - 730); c.stroke()
    # wall clock
    c.arc(700, FLOOR - 1120, 70, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    a = t * 0.8
    c.move_to(700, FLOOR - 1120); c.line_to(700 + math.sin(a) * 50, FLOOR - 1120 - math.cos(a) * 50); c.set_line_width(5); c.stroke()
    c.move_to(700, FLOOR - 1120); c.line_to(700 + 34, FLOOR - 1120); c.stroke()
    c.rectangle(-3000, FLOOR - 60, 9000, 60); rgb(c, (0.6, 0.64, 0.7)); c.fill()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.45, 0.48, 0.55)); c.fill()
    for x in range(-3000, 6000, 200):
        c.rectangle(x, FLOOR, 4, 2000); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
    # printer cabinet
    rounded(c, PX - 150, FLOOR - 330, 300, 330, 10); rgb(c, (0.7, 0.72, 0.76)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(PX - 150, FLOOR - 170); c.line_to(PX + 150, FLOOR - 170); c.stroke()

def printer_mood(t):
    if t < 1.0: return "angry"
    if t < 3.8: return "no"
    if t < 4.6: return "soft"
    if t < 5.2: return "smug"
    if t < 6.4: return "neutral"
    if t < 7.2: return "red"
    if t < 10.6: return "rage"
    if t < 14.1: return "love"
    if t < 14.6: return "wink"
    return "love"

def printer(c, t):
    kick = seg(t, 6.4, 6.9)
    wob = math.sin(kick * math.pi * 4) * 0.05 * (1 - kick) if 0 < kick < 1 else 0
    if 7.2 <= t < 9.8: wob = math.sin(t * 40) * 0.015
    c.save(); c.translate(PX, FLOOR - 330); c.rotate(wob); c.translate(-PX, -(FLOOR - 330))
    rounded(c, PX - 130, PTOP, 260, 230, 22); rgb(c, (0.94, 0.94, 0.96)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    rounded(c, PX - 130, PTOP, 260, 60, 18); rgb(c, (0.78, 0.8, 0.85)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # output tray (left)
    c.move_to(PX - 130, FLOOR - 420); c.line_to(PX - 210, FLOOR - 400); c.line_to(PX - 130, FLOOR - 390); rgb(c, INK); c.set_line_width(7); c.stroke()
    # big button
    pressed = (1.2 <= t < 1.4) or (2.5 <= t < 2.7)
    c.arc(PX + 85, PTOP + 30, 16 if not pressed else 12, 0, 6.28); rgb(c, (0.3, 0.8, 0.4)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # LCD face
    mood = printer_mood(t)
    sx, sy, sw, sh = PX - 80, PTOP + 82, 160, 100
    bg = {"red": (0.95, 0.3, 0.3), "rage": (0.95, 0.25, 0.2), "love": (1.0, 0.75, 0.85), "wink": (1.0, 0.75, 0.85)}.get(mood, (0.6, 0.9, 0.7))
    rounded(c, sx, sy, sw, sh, 12); rgb(c, bg); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    ex, ey = PX, sy + 45
    rgb(c, INK); c.set_line_width(7)
    if mood in ("angry", "red", "rage"):
        for d in (-1, 1):
            c.move_to(ex + d * 48, ey - 18); c.line_to(ex + d * 18, ey - 4); c.stroke()
            c.arc(ex + d * 32, ey + 8, 8, 0, 6.28); c.fill()
        c.move_to(ex - 22, ey + 38); c.line_to(ex + 22, ey + 38); c.stroke()
    elif mood == "no":
        zfx.font(c, 52); e = c.text_extents("NO."); c.move_to(ex - e.width / 2 - e.x_bearing, ey + 24); c.show_text("NO.")
    elif mood == "soft":
        for d in (-1, 1): c.arc(ex + d * 32, ey, 10, 0, 6.28); c.fill()
        c.arc(ex, ey + 22, 16, 0.2, 2.9); c.stroke()
    elif mood == "smug":
        for d in (-1, 1): c.move_to(ex + d * 44, ey); c.line_to(ex + d * 20, ey); c.stroke()
        c.arc(ex + 8, ey + 18, 18, 0.3, 2.6); c.stroke()
    elif mood == "neutral":
        for d in (-1, 1): c.arc(ex + d * 32, ey, 8, 0, 6.28); c.fill()
        c.move_to(ex - 18, ey + 30); c.line_to(ex + 18, ey + 30); c.stroke()
    elif mood in ("love", "wink"):
        for d in (-1, 1):
            if mood == "wink" and d == 1: c.move_to(ex + 18, ey); c.line_to(ex + 46, ey); c.stroke(); continue
            hx_ = ex + d * 32; c.move_to(hx_, ey + 14); c.curve_to(hx_ - 22, ey - 4, hx_ - 12, ey - 22, hx_, ey - 8); c.curve_to(hx_ + 12, ey - 22, hx_ + 22, ey - 4, hx_, ey + 14)
            rgb(c, (0.9, 0.15, 0.3)); c.fill(); rgb(c, INK)
        c.arc(ex, ey + 22, 16, 0.2, 2.9); c.stroke()
    c.restore()

def page(c, x, y, ang=0.0, s=1.0, kind="blank"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rounded(c, -60, -80, 120, 160, 4); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if kind == "text":
        for i in range(5): c.move_to(-40, -50 + i * 22); c.line_to(40 - (i % 2) * 20, -50 + i * 22); rgb(c, (0.6, 0.6, 0.65)); c.set_line_width(5); c.stroke()
    c.restore()

def plane(c, x, y, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(60, 0); c.line_to(-50, -30); c.line_to(-30, 0); c.line_to(-50, 30); c.close_path()
    rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke(); c.restore()

def doodle_page(c, x, y, s=1.0):
    """printed page: a doodle of ZIG with a silly moustache + 'LOL'"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.05)
    rounded(c, -120, -160, 240, 320, 6); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.arc(0, -40, 60, 0, 6.28); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.move_to(-4, -100); c.curve_to(10, -140, 40, -120, 20, -110); rgb(c, ORANGE); c.set_line_width(7); c.stroke()
    for d in (-1, 1): c.arc(d * 20, -50, 6, 0, 6.28); rgb(c, INK); c.fill()
    c.move_to(-40, -18); c.curve_to(-20, -36, -4, -20, 0, -24); c.curve_to(4, -20, 20, -36, 40, -18); rgb(c, INK); c.set_line_width(9); c.stroke()
    zfx.font(c, 46); e = c.text_extents("LOL"); c.move_to(-e.width / 2 - e.x_bearing, 110); rgb(c, (0.85, 0.15, 0.2)); c.show_text("LOL")
    c.restore()

def certificate(c, x, y, s=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ang)
    rounded(c, -170, -120, 340, 240, 10); rgb(c, (1.0, 0.95, 0.75)); c.fill_preserve(); rgb(c, (0.85, 0.65, 0.15)); c.set_line_width(12); c.stroke()
    zfx.font(c, 30);
    for i, s_ in enumerate(("EMPLOYEE", "OF THE MONTH")):
        e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing, -60 + i * 36); rgb(c, INK); c.show_text(s_)
    zfx.font(c, 50); e = c.text_extents("ZIG"); c.move_to(-e.width / 2 - e.x_bearing, 60); rgb(c, ORANGE); c.show_text("ZIG")
    c.arc(120, 70, 26, 0, 6.28); rgb(c, (0.9, 0.2, 0.25)); c.fill()
    c.restore()

# ---------------- characters ----------------
ZK = [
    K(0.0, x=620, face=1, eyes="squeeze", mouth="gape", mopen=0.5),
    K(1.0, eyes="smug", mouth="flat", lid=0.35),
    K(2.0, eyes="wide", lid=0, esc=1.2, mouth="o"),
    K(2.4, eyes="smug", esc=1.0, mouth="flat", lid=0.4),
    K(3.0, eyes="wide", esc=1.3, mouth="gape", mopen=0.5, lid=0),
    K(3.8, eyes="happy", esc=1.0, mouth="smile"),
    K(5.0, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=5.0),
    K(5.6, eyes="squeeze", mouth="gape", mopen=0.4, curl="spiral"),
    K(7.2, eyes="wide", esc=1.3, mouth="o", mopen=0.5),
    K(10.6, eyes="wide", esc=1.2, mouth="o"),
    K(11.6, eyes="happy", esc=1.0, mouth="big", blush=0.6),
    K(14.1, eyes="happy", mouth="smile", blush=0.3),
]
def zig_pose(t):
    p = pose_at(ZK, t); p["face"] = 1
    x = 620
    if 5.6 <= t < 6.0: x = lerp(620, 470, ease_out(seg(t, 5.6, 6.0)))
    elif t >= 6.0: x = 470
    p["x"] = x
    if t < 0.6: p["lean"] = -16 * math.sin(seg(t, 0.0, 0.6) * math.pi); p["aRs"], p["aRe"] = 140, -130
    if 1.0 <= t < 1.4 or 2.3 <= t < 2.7:   # presses the button
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (PX + 85, PTOP + 30)); p["handR"] = "point"
    if 2.7 <= t < 3.8:   # holds up the doodle page
        p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"
    if 3.8 <= t < 4.6:   # please
        p["aRs"], p["aRe"], p["aLs"], p["aLe"] = 70, -110, 70, -110; p["handR"] = p["handL"] = "open"; p["lean"] = 14
    if 4.6 <= t < 5.0:   # reaches for the page
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (TRAY[0] - 40, TRAY[1] + 10)); p["handR"] = "open"; p["lean"] = 12
    if 5.6 <= t < 6.0: p["rot"] = -10 * math.sin(seg(t, 5.6, 6.0) * math.pi)
    if 7.2 <= t < 10.6: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 40, -120, 40, -120; p["lean"] = -6   # hands to mouth
    if 11.6 <= t < 14.1: p["aRs"], p["aRe"], p["aLs"], p["aLe"] = 165, -10, 165, -10; p["handR"] = p["handL"] = "grab"; p["bob"] = -abs(math.sin(t * 6)) * 14
    if t >= 14.1: p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"
    return p

RK = [
    K(0.0, x=-500, face=1, eyes="smug", mouth="smile", lid=0.3),
    K(5.0, x=-500),
    K(5.6, x=760),
    K(5.7, eyes="happy", lid=0, mouth="big"),
    K(6.4, eyes="squeeze", mouth="gape", mopen=0.6),
    K(6.7, eyes="smug", mouth="smile", lid=0.3),
    K(7.2, eyes="wide", esc=1.4, mouth="gape", mopen=0.9, lid=0),
    K(9.8, eyes="squeeze", esc=1.0, mouth="o", mopen=0.4),
    K(12.9, eyes="wide", esc=1.3, mouth="o"),
]
def rex_pose(t):
    p = pose_at(RK, t); p["face"] = 1
    if 5.0 <= t < 5.6: walk(p, t * 16 + 1, 26, swagger=0.5)
    if 5.6 <= t < 6.0: p["aLs"], p["aLe"], p["handL"] = 70, -10, "open"; p["lean"] = 10       # pushes ZIG aside
    if 6.2 <= t < 6.7:   # the kick
        k = math.sin(seg(t, 6.2, 6.7) * math.pi); p["lRh"], p["lRk"] = 75 * k, -10; p["lean"] = -12 * k
    if t < 7.2: p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"     # coffee mug
    if 7.2 <= t < 9.8: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 150 + math.sin(t * 20) * 15, -20, 150, -20; p["handL"] = p["handR"] = "open"; p["lean"] = -14
    return p

MK = [
    K(0.0, x=-600, face=1, eyes="open", mouth="flat"),
    K(12.2, x=-600),
    K(12.9, x=180),
    K(13.0, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.5),
    K(13.7, eyes="happy", mouth="big"),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 12.2 <= t < 12.9: walk(p, t * 12, 20)
    if 13.0 <= t < 13.7: p["aRs"], p["aRe"], p["handR"] = 100, -5, "point"
    if 13.7 <= t: p["aRs"], p["aRe"], p["handR"] = 120, -70, "thumb"
    return p

# ---------------- paper storm ----------------
def pile_h(t):
    return 520 * ease_out(seg(t, 7.3, 9.8))
def paper_pile(c, t):
    h = pile_h(t)
    if h <= 1: return
    rnd = random.Random(4)
    for i in range(int(18 + h / 10)):
        x = 760 + rnd.uniform(-1, 1) * (260 - 0.15 * rnd.random() * 100)
        y = FLOOR - rnd.random() ** 0.7 * h * (1 - abs(x - 760) / 320)
        page(c, x, y, rnd.uniform(-1, 1), 1.0, "blank")
def paper_stream(c, t):
    if not (7.2 <= t < 9.8): return
    for i in range(10):
        u = ((t - 7.2) * 2.6 + i * 0.1) % 1.0
        x = lerp(TRAY[0], 760 + math.sin(i * 3.7) * 120, u); y = lerp(TRAY[1], FLOOR - pile_h(t) - 60, u) - math.sin(u * math.pi) * 140
        page(c, x, y, u * 6 + i, 0.9)

# ---------------- camera ----------------
SHOTS = [
    (0.00, 2.70, (1.05, 760, 1000), (1.1, 760, 1000)),
    (2.70, 3.80, (1.3, 640, 950), (1.35, 640, 950)),
    (3.80, 5.20, (1.1, 780, 1000), (1.12, 780, 1000)),
    (5.20, 7.20, (0.95, 700, 1020), (0.98, 720, 1020)),
    (7.20, 10.60, (0.92, 700, 1020), (0.95, 700, 1010)),
    (10.60, 12.20, (1.05, 700, 1000), (1.1, 640, 990)),
    (12.20, 15.00, (0.9, 560, 1010), (0.92, 560, 1010)),
    (15.00, 99.0, (0.92, 560, 1010), (0.92, 560, 1010)),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    k = smooth(seg(t, s[0], s[1]))
    return tuple(lerp(a, b, k) for a, b in zip(s[2], s[3]))
def shake(t):
    sh = 0
    for w_, amp in ((0.45, 10), (6.4, 16), (7.2, 6)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    if 7.2 <= t < 9.8: sh += 3
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def scene(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    office(c, t)
    printer(c, t)
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); zi = zig.draw(c, zp, FLOOR, t)
    if t < 7.2:   # REX's coffee
        hx, hy = ri["handR"]; rounded(c, hx - 4, hy - 50, 44, 54, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if 7.2 <= t < 8.2:   # mug flies off
        u = seg(t, 7.2, 8.2); c.save(); c.translate(lerp(820, 1300, u), FLOOR - 500 - math.sin(u * math.pi) * 400); c.rotate(u * 9)
        rounded(c, -22, -27, 44, 54, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke(); c.restore()
    paper_pile(c, t); paper_stream(c, t)
    # paper plane hook
    if t < 0.5:
        u = seg(t, 0.0, 0.5); plane(c, lerp(TRAY[0], zi["head"][0] + 40, u), lerp(TRAY[1], zi["head"][1], u) - math.sin(u * math.pi) * 80, math.pi + 0.2)
    if 0.5 <= t < 1.2:
        u = seg(t, 0.5, 1.2); plane(c, zi["head"][0] + 30 - u * 40, zi["head"][1] + u * 400, 2.2 + u)
    # doodle page comes out and ZIG holds it
    if 2.6 <= t < 2.8:
        u = seg(t, 2.6, 2.8); page(c, lerp(TRAY[0], TRAY[0] - 60, u), TRAY[1], 0, 0.8, "text")
    if 2.8 <= t < 3.8:
        hx, hy = zi["handR"]; doodle_page(c, hx + 20, hy - 170, 1.0)
    # the 'perfect page' that gets pulled back in
    if 4.3 <= t < 5.2:
        out = seg(t, 4.3, 4.6) if t < 4.9 else 1 - seg(t, 4.9, 5.05)
        page(c, TRAY[0] - 70 * out, TRAY[1], 0, 0.85, "text")
    # certificate
    if 10.9 <= t < 11.6:
        u = seg(t, 10.9, 11.6); hx, hy = zi["handR"]
        certificate(c, lerp(TRAY[0] - 60, hx + 30, u), lerp(TRAY[1], hy - 180, u) - math.sin(u * math.pi) * 160, 0.5 + 0.4 * u, (1 - u) * 2)
    if t >= 11.6:
        hx, hy = zi["handR"]; hx2, hy2 = zi["handL"]; certificate(c, (hx + hx2) / 2, min(hy, hy2) - 110, 0.95)
    # speech/sound bubbles
    zx, zy = zi["head"]
    zfx.bubble(c, zx + 20, zy - 220, "HEY!", t, 0.5, 1.1, 60)
    zfx.bubble(c, zx + 20, zy - 220, "please…", t, 3.9, 4.6, 54)
    zfx.bubble(c, PX, PTOP - 100, "BEEP.", t, 6.8, 7.3, 54, (1, 0.85, 0.85))
    zfx.bubble(c, PX, PTOP - 100, "YOINK!", t, 4.9, 5.4, 52, YEL)
    rx, ry = ri["head"]
    zfx.bubble(c, rx, ry - 230, "HA!", t, 5.6, 6.1, 64)
    zfx.bubble(c, rx, ry - 230, "HELP!", t, 8.4, 9.6, 60)
    mx, my = mi["head"]
    zfx.bubble(c, mx + 30, my - 230, "REX!!", t, 13.0, 13.7, 60)
    if 6.4 <= t < 6.8:   # BAM
        zfx.bubble(c, PX - 40, FLOOR - 250, "BAM!", t, 6.4, 6.8, 70, YEL)
    if 11.0 <= t < 12.2:
        import scene4 as S4; S4.heart_burst(c, t, (PX, PTOP + 40), 11.0, 6)
    c.restore()

def frame(c, t):
    s = shot_at(t); z, cx, cy = cam(t, s); dx, dy = shake(t)
    scene(c, t, z, cx + dx / z, cy + dy / z)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.25)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["My printer", "HATES me."], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e15_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
