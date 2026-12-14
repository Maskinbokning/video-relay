"""Episode 2 v2: 'Push or Pull' (remake). 1080x1920 @30fps, ~22.6 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption

W, H, FPS = 1080, 1920, 30
DUR = 22.6
FLOOR = 1560          # characters' feet
BASE = 1480           # façade base line
DOOR = dict(x0=450, x1=730, y0=690, y1=1480, hinge=722)
HANDLE = (497, 1110)
AUTO = dict(x0=770, x1=1080)
STICK = (612, 962)    # PULL sticker centre

zig = Char("zig", 1.6); mia = Char("mia", 1.6)

# ======================= timing helpers =======================
def K(t, **d): return (t, d)

# ---------------- door state ----------------
def door_theta(t):
    th = 0.0
    for q, amp in ((5.12, 0.8), (6.95, 1.0), (7.55, 1.4), (8.15, 2.0), (12.05, 1.2), (14.35, 1.5), (14.75, 1.5)):
        k = seg(t, q, q + 0.3)
        if 0 < k < 1: th = math.sin(k * math.pi * 5) * amp * (1 - k)
    if t >= 17.0: th = 104 * ease_out(seg(t, 17.0, 17.42))
    if t >= 20.0: th = 104 * (1 - smooth(seg(t, 20.0, 22.15)) ** 1.6)
    if t >= 22.15: th = math.sin(seg(t, 22.15, 22.35) * math.pi * 3) * 1.5 * (1 - seg(t, 22.15, 22.35))
    return th

def auto_open(t):
    o = smooth(seg(t, 14.55, 14.95)) * (1 - smooth(seg(t, 15.6, 16.0)))
    o = max(o, smooth(seg(t, 19.95, 20.3)) * (1 - smooth(seg(t, 21.3, 21.7))))
    return o

# ---------------- ZIG ----------------
ZK = [
    K(-0.2, x=-80, view="side", face=1, eyes="open", mouth="smile", curl="spiral", look=0.2),
    K(0.55, look=1, eyes="open"),
    K(0.62, x=250, eyes="wide", mouth="o", mopen=0.4, browY=1, curl="heart", curl_t=0.66, lean=-8, tilt=-6),
    K(0.95, lean=0, tilt=0, aLs=10, aLe=8),
    K(1.05, aLs=168, aLe=70, handL="relax", eyes="open", mouth="smile", browY=0.4, look=1),
    K(1.3, aLs=150, aLe=95, curl="spiral", curl_t=1.25),
    K(1.45, aLs=10, aLe=8, lean=-7, eyes="smug", mouth="smug", brow=0.2, browR=-0.7, browY=0),
    K(2.6, lean=-7),
    K(2.75, x=250),
    K(3.45, tilt=0), K(3.6, tilt=12, look=1), K(3.8, tilt=0),
    K(4.45, x=585, lean=-4),
    # turn to door, one-hand push (back view, head over shoulder)
    K(4.699, view="side"), K(4.7, view="back", hview="over", face=1, aLs=8, aLe=6, aRs=8, aRe=6, lean=0, tilt=0, lLh=4, lRh=4, lLk=0, lRk=0, eyes="smug", mouth="smug"),
    K(4.9, aRs=70, aRe=70, handR="flat"),
    K(5.1, aRs=70, aRe=70),
    K(5.2, aRs=40, aRe=110, eyes="wide", mouth="o"),
    # pushing hard (back view)
    K(6.5, hview="back", aLs=100, aLe=62, aRs=100, aRe=62, handL="flat", handR="flat", lLh=14, lRh=14, lLk=-8, lRk=-8, sweat=0),
    K(8.2, sweat=1),
    K(9.3, hview="back"),
    K(9.4, hview="over", face=1, eyes="open", look=1, mouth="grin", sweat=1, blush=0.3),
    # casual lean, front view
    K(9.999, view="back"), K(10.0, view="front", hview=None, aLs=-25, aLe=-70, aRs=-25, aRe=-70, handL="relax", handR="relax",
          lLh=-8, lLk=0, lRh=14, lRk=-6, eyes="smug", mouth="whistle", look=0.7, tilt=-6, sweat=0.6),
    K(10.9, aRs=-25, aRe=-70, look=0.7, lookY=0),
    K(11.1, aRs=30, aRe=-120, handR="fist", lookY=0.8, look=0.4, mouth="flat"),
    K(11.6, aRs=-25, aRe=-70, lookY=0, look=0.8, mouth="smile", eyes="open"),
    K(11.95, lift=0, bob=0), K(12.05, bob=-10), K(12.2, bob=0),
    K(12.3, mouth="grin", look=1),
    K(12.5, eyes="twitch", sweat=1, curl="question", curl_t=12.55, blush=0.6, look=0.9),
    K(13.2, aLs=-25, aLe=-70, aRs=-25, aRe=-70),
    K(13.3, eyes="open", mouth="grin", aLs=170, aLe=10, aRs=170, aRe=10, handL="open", handR="open", lLh=4, lRh=-4, lRk=0, lLk=0, tilt=0, look=0.6, curl="spiral", curl_t=13.3),
    K(13.6, tilt=12), K(13.9, tilt=-12), K(14.1, tilt=0),
    K(14.2, lRh=0, lRk=0), K(14.32, lRh=-10, lRk=-115), K(14.45, lRh=0, lRk=0), K(14.62, lRh=-10, lRk=-115), K(14.78, lRh=0, lRk=0),
    K(14.9, aLs=10, aLe=8, aRs=-10, aRe=-8),
    # back to door to try again → inside shot sees him
    K(15.0, view="back", hview="back", lRh=-3),
    K(15.9, view="front", hview=None, eyes="open", mouth="flat", look=-0.3, lookY=0.2, aLs=10, aLe=8, aRs=10, aRe=8, sweat=0.4, blush=0),
    K(16.05, look=-0.2, lookY=0.9),
    K(16.25, eyes="wide", curl="excl", curl_t=16.25, mouth="o", mopen=0.3, browY=1),
    # hand insert / pull (side view, IK)
    K(16.6, view="side", face=1, hview=None, x=330, eyes="open", mouth="flat", browY=0.3, handL="grab", curl="excl"),
    K(17.15, handL="relax"),
    K(17.2, eyes="wide", mouth="o", mopen=0.2, look=0.6, lookY=0),
    K(17.5, blush=0.8),
    K(18.0, curl="spiral", curl_t=18.0, eyes="smug", mouth="smug", blush=0.4, browR=-0.7, aLs=10, aLe=8, look=0.4, lean=-4),
    K(18.15, aLs=-10, aLe=120, handL="relax"),
    K(18.35, aLs=-10, aLe=120),
    K(18.5, aLs=70, aLe=10, handL="open", look=1, tilt=8),
    K(19.8, aLs=70, aLe=10, eyes="smug"),
    K(20.4, eyes="open", mouth="flat", tilt=0, look=1),
    K(21.2, eyes="open", look=1),
    K(21.25, view="front", hview=None, look=0, aLs=10, aLe=8, aRs=10, aRe=8, handL="relax", tilt=0),
    K(21.45, look=0, eyes="open", lid=0.45, mouth="flat", aLs=10, aLe=8, handL="relax", curl="droop", curl_t=21.5),
    K(21.85, curl="droop2", curl_t=21.85), K(22.15, curl="droop3", curl_t=22.15),
]

def zig_pose(t):
    p = pose_at(ZK, t)
    if -0.2 <= t <= 0.6: walk(p, (t + 0.2) * 11.2, 24)
    if 2.75 <= t <= 4.45: walk(p, (t - 2.75) * 2 * math.pi * 1.0, 26, swagger=1.0)  # 2 steps/s on the beat
    if 0.66 <= t <= 0.8: p["squash"] = math.sin(seg(t, 0.66, 0.8) * math.pi) * 0.06
    # pushing effort
    if 6.5 <= t <= 9.3:
        for q, k in ((6.95, 1), (7.55, 1.4), (8.15, 1.9)):
            u = seg(t, q - 0.15, q + 0.35)
            if 0 < u < 1: p["squash"] = math.sin(u * math.pi) * 0.05 * k; p["x"] = 585 + math.sin(t * 60) * 3 * k
        if t > 8.4: p["x"] = 585 + math.sin(t * 70) * 2.5
    if p.get("eyes") == "twitch": p["x"] = p.get("x", 585) + math.sin(t * 50) * 1.2
    if 16.6 <= t < 17.2:  # IK onto the handle
        target = HANDLE if t < 17.0 else door_handle_pos(t)
        a, e = zig.arm_ik(p, FLOOR, "L", target)
        p["aLs"], p["aLe"] = a, e
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=1150, face=-1, view="side", eyes="open", look=0, lookY=0.7, mouth="smile", aLs=55, aLe=95, propL="phone", handL="relax", aRs=-6, aRe=-6),
    K(2.05, lookY=0.7), K(2.15, look=1, lookY=0, mouth="smile"), K(2.45, look=1, lookY=0), K(2.55, look=0, lookY=0.7),
    K(4.0, lookY=0.7), K(4.2, look=1, lookY=0, browY=0.3),
    K(5.3, eyes="wide", mouth="o", browY=1),
    K(5.7, eyes="open", mouth="smile", browY=0.2),
    K(7.5, aLs=55, aLe=95), K(7.75, aLs=20, aLe=30, browL=-0.7, browY=0.4, mouth="smug"),
    K(9.4, mouth="smile", browL=0),
    K(11.0, eyes="open"), K(12.05, eyes="happy", mouth="big"), K(12.6, eyes="open", mouth="smile"),
    K(13.6, aLs=20, aLe=30), K(13.85, aLs=4, aLe=4, propL=None, look=0.4),
    K(14.35, face=-1), K(14.4, face=-1, look=1),
    K(14.55, x=1150), K(15.4, x=905),
    K(15.5, x=850, look=1, eyes="open", mouth="smile", propL="cup", aLs=70, aLe=95),
    K(19.9, aRs=-6, aRe=-6), K(20.15, aRs=160, aRe=20, handR="wave", eyes="happy", mouth="big"),
    K(21.0, aRs=160, aRe=20),
]

def mia_pose(t):
    p = pose_at(MK, t)
    if 14.55 <= t <= 15.4: walk(p, (t - 14.55) * 10, 22)
    if 12.05 <= t <= 12.6: p["bob"] = -abs(math.sin(t * 16)) * 5
    if t >= 20.15: p["aRs"] = 160 + math.sin(t * 14) * 14
    return p

# ======================= SET =======================
VP = (600, 1050); PD = 1500.0
def proj(x, y, z):
    k = PD / (PD - z); return (VP[0] + (x - VP[0]) * k, VP[1] + (y - VP[1]) * k)

def door_handle_pos(t):
    th = math.radians(door_theta(t)); hx = DOOR["hinge"]; u = (hx - HANDLE[0])
    return proj(hx - u * math.cos(th), HANDLE[1], u * math.sin(th))

def interior(c, t):
    g = cairo.LinearGradient(0, 690, 0, BASE)
    g.add_color_stop_rgb(0, 0.98, 0.82, 0.55); g.add_color_stop_rgb(1, 0.86, 0.55, 0.36)
    c.rectangle(40, 650, 1360, BASE - 650); c.set_source(g); c.fill()
    # back counter + shelves
    c.rectangle(560, 1180, 760, 300); c.set_source_rgb(0.5, 0.3, 0.2); c.fill()
    c.rectangle(560, 1170, 760, 18); c.set_source_rgb(0.92, 0.88, 0.8); c.fill()
    for y in (820, 930):
        c.rectangle(600, y, 640, 10); c.set_source_rgb(0.45, 0.28, 0.2); c.fill()
        for k in range(8):
            cx_ = 630 + k * 78; c.rectangle(cx_, y - 44, 30, 44); c.set_source_rgb(*((0.95, 0.6, 0.3) if k % 2 else (0.7, 0.85, 0.75))); c.fill()
    for lx in (230, 640, 1030):
        rg = cairo.RadialGradient(lx, 800, 5, lx, 800, 240)
        rg.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.75); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.arc(lx, 800, 240, 0, 2 * math.pi); c.set_source(rg); c.fill()
        c.arc(lx, 790, 18, 0, 2 * math.pi); c.set_source_rgb(1, 0.97, 0.85); c.fill()
    # table + silhouettes in window
    c.set_source_rgb(0.4, 0.25, 0.18); c.rectangle(130, 1250, 230, 14); c.fill(); c.rectangle(238, 1260, 14, 220); c.fill()
    for hx_, hy in ((170, 1080), (330, 1095)):
        c.arc(hx_, hy, 34, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.22, 0.16, 0.55); c.fill()
        c.rectangle(hx_ - 6, hy + 30, 12, 140); c.fill()

def glass(c, x0, y0, x1, y1, a=0.32):
    c.rectangle(x0, y0, x1 - x0, y1 - y0)
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, 0.75, 0.9, 1.0, a); g.add_color_stop_rgba(1, 0.55, 0.75, 0.9, a + 0.1)
    c.set_source(g); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_rgba(1, 1, 1, 0.28); c.set_line_width(26)
    for k in (0.15, 0.55):
        xs = lerp(x0, x1, k); c.move_to(xs, y1); c.line_to(xs + (y1 - y0) * 0.45, y0); c.stroke()
    c.set_line_width(9); xs = lerp(x0, x1, 0.4); c.move_to(xs, y1); c.line_to(xs + (y1 - y0) * 0.45, y0); c.stroke()
    c.restore()

def facade(c, t):
    # far sky band (rarely seen)
    g = cairo.LinearGradient(0, -900, 0, 0)
    g.add_color_stop_rgb(0, 0.32, 0.25, 0.55); g.add_color_stop_rgb(1, 1.0, 0.6, 0.4)
    c.rectangle(-600, -1200, 2400, 1200); c.set_source(g); c.fill()
    # wall with doorway holes (even-odd)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.rectangle(-600, 0, 2400, BASE)
    c.rectangle(60, 760, 360, 570)                  # window
    c.rectangle(DOOR["x0"], DOOR["y0"], DOOR["x1"] - DOOR["x0"], BASE - DOOR["y0"])
    c.rectangle(AUTO["x0"], DOOR["y0"], AUTO["x1"] - AUTO["x0"], BASE - DOOR["y0"])
    c.rectangle(1110, 760, 330, 570)
    g = cairo.LinearGradient(-200, 0, 1400, 0)
    g.add_color_stop_rgb(0, 0.16, 0.45, 0.47); g.add_color_stop_rgb(1, 0.10, 0.32, 0.36)
    c.set_source(g); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    # warm sunset light wash on wall
    rg = cairo.RadialGradient(-200, 300, 50, -200, 300, 1500)
    rg.add_color_stop_rgba(0, 1, 0.7, 0.4, 0.35); rg.add_color_stop_rgba(1, 1, 0.6, 0.4, 0)
    c.rectangle(-600, 0, 2400, BASE); c.set_source(rg); c.fill()
    # upper windows
    for x in (40, 340, 640, 940, 1240):
        rounded(c, x, 150, 200, 260, 14); c.set_source_rgb(0.9, 0.86, 0.78); c.fill()
        rounded(c, x + 14, 164, 172, 232, 8)
        g = cairo.LinearGradient(0, 164, 0, 396); g.add_color_stop_rgb(0, 1, 0.78, 0.45); g.add_color_stop_rgb(1, 0.95, 0.55, 0.35)
        c.set_source(g); c.fill()
        c.rectangle(x + 96, 164, 8, 232); c.rectangle(x + 14, 276, 172, 8); c.set_source_rgb(0.9, 0.86, 0.78); c.fill()
    # trim + sign
    c.rectangle(-600, 440, 2400, 18); c.set_source_rgb(0.93, 0.88, 0.8); c.fill()
    rounded(c, 250, 470, 680, 110, 20); c.set_source_rgb(0.12, 0.2, 0.22); c.fill_preserve(); c.set_source_rgb(0.93, 0.88, 0.8); c.set_line_width(6); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(66)
    c.set_source_rgb(1, 0.85, 0.55); e = c.text_extents("CAFÉ")
    c.move_to(590 - e.width / 2 - e.x_bearing + 40, 550); c.show_text("CAFÉ")
    cx_, cy_ = 430, 525
    c.set_line_width(7); c.move_to(cx_ - 26, cy_ - 22); c.line_to(cx_ + 26, cy_ - 22); c.line_to(cx_ + 20, cy_ + 26); c.line_to(cx_ - 20, cy_ + 26); c.close_path(); c.stroke()
    c.arc(cx_ + 32, cy_, 13, -1.5, 1.5); c.stroke()
    # awning
    for i in range(14):
        x = 20 + i * 76
        c.move_to(x, 600); c.line_to(x + 76, 600); c.line_to(x + 82, 690); c.line_to(x - 6, 690); c.close_path()
        c.set_source_rgb(*((0.93, 0.88, 0.8) if i % 2 else (0.85, 0.35, 0.28))); c.fill()
    c.rectangle(10, 592, 1100, 12); c.set_source_rgb(0.12, 0.2, 0.22); c.fill()
    for i in range(14):
        x = 20 + i * 76
        c.arc(x + 38, 690, 38, 0, math.pi); c.set_source_rgb(*((0.93, 0.88, 0.8) if i % 2 else (0.85, 0.35, 0.28))); c.fill()
    # window frames
    for (x0, x1) in ((60, 420), (1110, 1440)):
        c.rectangle(x0 - 14, 1330, x1 - x0 + 28, 26); c.set_source_rgb(0.93, 0.88, 0.8); c.fill()
        c.rectangle(x0, 760, x1 - x0, 570); c.set_source_rgb(0.12, 0.2, 0.22); c.set_line_width(14); c.stroke()
    # door frames
    for (x0, x1) in ((DOOR["x0"], DOOR["x1"]), (AUTO["x0"], AUTO["x1"])):
        c.rectangle(x0, DOOR["y0"], x1 - x0, BASE - DOOR["y0"]); c.set_source_rgb(0.12, 0.2, 0.22); c.set_line_width(16); c.stroke()
    # auto-door sensor
    rounded(c, 880, 668, 90, 26, 8); c.set_source_rgb(0.2, 0.22, 0.25); c.fill()
    on = auto_open(t) > 0.05
    c.arc(925, 681, 7, 0, 2 * math.pi); c.set_source_rgb(*((0.3, 1, 0.45) if on else (0.25, 0.5, 0.3))); c.fill()
    # plinth
    c.rectangle(-600, BASE - 30, 2400, 30); c.set_source_rgb(0.08, 0.22, 0.25); c.fill()

def window_glass(c):
    glass(c, 60, 760, 420, 1330); glass(c, 1110, 760, 1440, 1330)

def auto_door(c, t):
    o = auto_open(t); x0, x1 = AUTO["x0"] + 8, AUTO["x1"] - 8; mid = (x0 + x1) / 2; w = mid - x0
    c.save(); c.rectangle(x0, DOOR["y0"] + 8, x1 - x0, BASE - DOOR["y0"] - 8); c.clip()
    for sgn in (-1, 1):
        if sgn < 0: a0, a1 = x0 - o * w, mid - o * w
        else: a0, a1 = mid + o * w, x1 + o * w
        glass(c, a0, DOOR["y0"] + 8, a1, BASE, 0.3)
        c.rectangle(a0, DOOR["y0"] + 8, a1 - a0, BASE - DOOR["y0"] - 8); c.set_source_rgb(0.75, 0.78, 0.8); c.set_line_width(10); c.stroke()
    c.restore()

def pull_door(c, t):
    th = math.radians(door_theta(t)); hx = DOOR["hinge"]; Wd = hx - DOOR["x0"] - 6
    y0, y1 = DOOR["y0"] + 8, BASE
    def P(u, y): return proj(hx - u * Wd * math.cos(th), y, u * Wd * math.sin(th))
    if abs(th) > 0.01:  # dark doorway behind
        c.rectangle(DOOR["x0"] + 8, y0, Wd, y1 - y0); c.set_source_rgba(0.25, 0.14, 0.08, 0.35); c.fill()
    quad = [P(0, y0), P(1, y0), P(1, y1), P(0, y1)]
    c.move_to(*quad[0]); [c.line_to(*q) for q in quad[1:]]; c.close_path()
    g = cairo.LinearGradient(quad[1][0], 0, quad[0][0], 0)
    g.add_color_stop_rgba(0, 0.75, 0.9, 1.0, 0.34); g.add_color_stop_rgba(1, 0.55, 0.75, 0.9, 0.45)
    c.set_source(g); c.fill()
    # reflections
    c.save(); c.move_to(*quad[0]); [c.line_to(*q) for q in quad[1:]]; c.close_path(); c.clip()
    c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(24)
    for u in (0.2, 0.6):
        a = P(u, y1); b = P(min(u + 0.35, 1), y0); c.move_to(*a); c.line_to(*b); c.stroke()
    c.restore()
    # frame
    c.move_to(*quad[0]); [c.line_to(*q) for q in quad[1:]]; c.close_path()
    c.set_source_rgb(0.1, 0.18, 0.2); c.set_line_width(13); c.stroke()
    # kick plate
    kp = [P(0, y1 - 90), P(1, y1 - 90), P(1, y1), P(0, y1)]
    c.move_to(*kp[0]); [c.line_to(*q) for q in kp[1:]]; c.close_path(); c.set_source_rgb(0.72, 0.6, 0.35); c.fill()
    # sticker
    u0 = (hx - STICK[0]); su = 62
    s_pts = [P((u0 - su) / Wd, STICK[1] - 28), P((u0 + su) / Wd, STICK[1] - 28), P((u0 + su) / Wd, STICK[1] + 28), P((u0 - su) / Wd, STICK[1] + 28)]
    c.move_to(*s_pts[0]); [c.line_to(*q) for q in s_pts[1:]]; c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(0.85, 0.15, 0.15); c.set_line_width(4); c.stroke()
    if math.cos(th) > 0.3:
        c.save(); cx_, cy_ = P(u0 / Wd, STICK[1]); kx = math.cos(th) * (PD / (PD - u0 * math.sin(th)))
        c.translate(cx_, cy_); c.scale(kx, 1)
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
        e = c.text_extents("PULL"); c.move_to(-e.width / 2 - e.x_bearing, 16); c.set_source_rgb(0.85, 0.12, 0.12); c.show_text("PULL"); c.restore()
    # handle (vertical bar, offset toward viewer)
    hu = (hx - HANDLE[0]) / Wd
    a = proj(hx - hu * Wd * math.cos(th) + 0, HANDLE[1] - 95, hu * Wd * math.sin(th) + 26)
    b = proj(hx - hu * Wd * math.cos(th) + 0, HANDLE[1] + 95, hu * Wd * math.sin(th) + 26)
    for yy in (HANDLE[1] - 80, HANDLE[1] + 80):
        p1 = P(hu, yy); p2 = proj(hx - hu * Wd * math.cos(th), yy, hu * Wd * math.sin(th) + 26)
        c.move_to(*p1); c.line_to(*p2); c.set_source_rgb(0.55, 0.42, 0.15); c.set_line_width(9); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*a); c.line_to(*b); c.set_source_rgb(0.3, 0.22, 0.08); c.set_line_width(19); c.stroke()
    c.move_to(*a); c.line_to(*b); c.set_source_rgb(0.95, 0.75, 0.3); c.set_line_width(12); c.stroke()
    c.move_to(a[0] - 3, a[1] + 10); c.line_to(b[0] - 3, b[1] - 10); c.set_source_rgba(1, 1, 0.9, 0.7); c.set_line_width(3); c.stroke()

def sidewalk(c, t):
    c.rectangle(-600, BASE, 2400, 260); c.set_source_rgb(0.78, 0.7, 0.62); c.fill()
    c.set_source_rgba(0.4, 0.3, 0.25, 0.25); c.set_line_width(3)
    for x in range(-600, 1800, 120): c.move_to(x, BASE); c.line_to(VP[0] + (x - VP[0]) * 1.45, BASE + 260); c.stroke()
    for y in (BASE + 70, BASE + 160): c.move_to(-600, y); c.line_to(1800, y); c.stroke()
    c.rectangle(-600, BASE + 260, 2400, 24); c.set_source_rgb(0.85, 0.82, 0.78); c.fill()
    c.rectangle(-600, BASE + 284, 2400, 700); c.set_source_rgb(0.3, 0.3, 0.34); c.fill()
    for x in range(-560, 1800, 260): c.rectangle(x, BASE + 420, 130, 16); c.set_source_rgb(0.95, 0.85, 0.5); c.fill()
    # window light spill
    for (x0, x1) in ((60, 420), (DOOR["x0"], AUTO["x1"]), (1110, 1440)):
        c.move_to(x0, BASE); c.line_to(x1, BASE); c.line_to(x1 + 120, BASE + 250); c.line_to(x0 - 60, BASE + 250); c.close_path()
        g = cairo.LinearGradient(0, BASE, 0, BASE + 250); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        c.set_source(g); c.fill()

def aframe(c):
    c.save(); c.translate(150, FLOOR + 30)
    c.move_to(-70, 0); c.line_to(-45, -260); c.line_to(45, -260); c.line_to(70, 0)
    c.set_source_rgb(0.45, 0.3, 0.2); c.set_line_width(14); c.stroke()
    c.move_to(-58, -20); c.line_to(-40, -245); c.line_to(40, -245); c.line_to(58, -20); c.close_path()
    c.set_source_rgb(0.14, 0.17, 0.17); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5)
    c.arc(0, -180, 22, 0, 2 * math.pi); c.stroke()
    for k in range(3): c.move_to(-30, -120 + k * 28); c.line_to(30 - k * 10, -120 + k * 28); c.stroke()
    c.restore()

def shadow(c, x, w=90, a=0.22):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.15, 0.05, 0.05, a); c.fill()

def foreground(c, t, cx, cy, z):
    """Parallax foreground: lamp post + planter (depth 1.4)."""
    d = 1.4
    c.save()
    c.translate(W / 2, H / 2); c.scale(z * d, z * d)
    c.translate(-(VP[0] + (cx - VP[0]) * 1.0), -(VP[1] + (cy - VP[1]) * 1.0))
    # lamp post at world x ~ -120 and plant at 1330, slightly blurred via double draw
    for off, a in ((0, 1), (4, 0.4)):
        c.set_source_rgba(0.08, 0.1, 0.12, a)
        c.rectangle(-150 + off, 300, 30, 1500); c.fill()
        c.arc(-135 + off, 300, 50, math.pi, 2 * math.pi); c.fill()
        c.save(); c.translate(1340 + off, FLOOR + 120)
        c.move_to(-90, 0); c.line_to(-70, -160); c.line_to(70, -160); c.line_to(90, 0); c.close_path(); c.set_source_rgba(0.55, 0.3, 0.2, a); c.fill()
        for k in range(-3, 4):
            c.save(); c.translate(0, -160); c.rotate(k * 0.3 + math.sin(t + k) * 0.04)
            c.move_to(0, 0); c.curve_to(-40, -110, -10, -230, 0, -260 + abs(k) * 25); c.curve_to(18, -200, 30, -90, 0, 0)
            c.set_source_rgba(0.12, 0.35, 0.22, a); c.fill(); c.restore()
        c.restore()
    c.restore()

def leaf(c, t):
    if not (18.9 <= t <= 20.4): return
    k = seg(t, 18.9, 20.4)
    x = lerp(1420, 1000, k) + math.sin(t * 5) * 30; y = lerp(1000, 1300, k) + math.sin(t * 7) * 20
    c.save(); c.translate(x, y); c.rotate(t * 4)
    c.move_to(0, -18); c.curve_to(14, -6, 14, 10, 0, 18); c.curve_to(-14, 10, -14, -6, 0, -18)
    c.set_source_rgb(0.9, 0.5, 0.15); c.fill(); c.restore()

def notes(c, t, head):
    if not (10.0 <= t <= 11.0): return
    for i in range(3):
        st = 10.0 + i * 0.3; a = seg(t, st, st + 0.8)
        if 0 < a < 1:
            x = head[0] + 90 + a * 60 + i * 10; y = head[1] - 40 - a * 120
            c.set_source_rgba(0.1, 0.1, 0.12, 1 - a)
            c.save(); c.translate(x, y); c.scale(1.2, 1); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.fill()
            c.set_line_width(5); c.move_to(x + 11, y); c.line_to(x + 11, y - 40); c.line_to(x + 28, y - 30); c.stroke()

def impact_lines(c, t, at, pos):
    k = seg(t, at, at + 0.25)
    if 0 < k < 1:
        c.set_source_rgba(1, 1, 1, 1 - k); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(8):
            an = i * math.pi / 4; r0 = 26 + k * 50; r1 = r0 + 34
            c.move_to(pos[0] + math.cos(an) * r0, pos[1] + math.sin(an) * r0); c.line_to(pos[0] + math.cos(an) * r1, pos[1] + math.sin(an) * r1); c.stroke()

def sparkle_ring(c, t, src, t0, col=(1, 0.85, 0.3)):
    k = seg(t, t0, t0 + 0.8)
    if not (0 < k < 1): return
    for i in range(6):
        a = i / 6 * 2 * math.pi; r = 40 + k * 90
        x, y = src[0] + math.cos(a) * r, src[1] - 40 + math.sin(a) * r * 0.8; s = 10 * (1 - k)
        c.move_to(x, y - s * 2); c.line_to(x + s * 0.5, y - s * 0.5); c.line_to(x + s * 2, y); c.line_to(x + s * 0.5, y + s * 0.5)
        c.line_to(x, y + s * 2); c.line_to(x - s * 0.5, y + s * 0.5); c.line_to(x - s * 2, y); c.line_to(x - s * 0.5, y - s * 0.5); c.close_path()
        c.set_source_rgb(*col); c.fill()

def street_world(c, t):
    zp = zig_pose(t); mp = mia_pose(t)
    mia_inside = t >= 15.25
    facade(c, t)   # wall drawn first? no: interior must be behind -> handled by order below
    return zp, mp, mia_inside

def draw_street(c, t, cx, cy, z):
    zp = zig_pose(t); mp = mia_pose(t); inside = t >= 15.25
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    interior(c, t)
    if inside: mi = mia.draw(c, mp, FLOOR - 40, t)
    facade(c, t); window_glass(c); auto_door(c, t)
    sidewalk(c, t)
    aframe(c)
    pull_door(c, t)
    if not inside:
        shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    notes(c, t, zi["head"]); leaf(c, t)
    impact_lines(c, t, 5.25, (zi["head"][0] + 60, zi["head"][1] - 40))
    sparkle_ring(c, t, zi["curl"], 0.66, (1, 0.45, 0.55))
    c.restore()
    return zi

def draw_inside(c, t, variant):
    # outside street, blurred & warm, seen from inside
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.98, 0.62, 0.42); g.add_color_stop_rgb(0.45, 0.85, 0.55, 0.45); g.add_color_stop_rgb(0.62, 0.6, 0.55, 0.55); g.add_color_stop_rgb(1, 0.45, 0.42, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for x, h_, col in ((80, 700, (0.55, 0.35, 0.4)), (420, 860, (0.45, 0.3, 0.38)), (760, 620, (0.6, 0.4, 0.42))):
        c.rectangle(x, 1150 - h_, 300, h_); c.set_source_rgba(*col, 0.6); c.fill()
        for k in range(3):
            c.rectangle(x + 40 + k * 85, 1150 - h_ + 80, 50, 70); c.set_source_rgba(1, 0.85, 0.5, 0.5); c.fill()
    # ZIG front, big
    if variant == 1:
        u = seg(t, 5.7, 6.45)
        P = dict(view="front", x=540, eyes="squeeze", mouth="squish", flat=-0.28, aLs=150, aLe=-15, aRs=150, aRe=-15,
                 handL="flat", handR="flat", curl="excl", curl_t=5.48, browY=0.6, brow=0.6, blink=False)
        fy = 2290 + smooth(u) * 70
        zig2 = Char("zig", 3.3)
        zi = zig2.draw(c, P, fy, t)
        # glass contact smudge
        hx, hy = zi["head"]
        c.save(); c.translate(hx, hy + 20); c.scale(1.4, 1); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, 0.22); c.fill()
        if u > 0:
            c.rectangle(hx - 90, hy - 140, 180, smooth(u) * 70); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
    else:
        P = dict(view="front", x=540, eyes="open", mouth="flat", look=-0.15, lookY=0.15, curl="spiral", blink=False, aLs=10, aRs=10)
        if t >= 16.05: P.update(lookY=0.9, look=-0.1)
        if t >= 16.25: P.update(eyes="wide", mouth="o", mopen=0.3, curl="excl", curl_t=16.25, browY=1)
        zig2 = Char("zig", 3.0)
        zi = zig2.draw(c, P, 2260, t)
    # glass layer
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.7, 0.85, 0.95, 0.16); c.fill()
    c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(60)
    c.move_to(150, H); c.line_to(700, 0); c.stroke(); c.set_line_width(20); c.move_to(330, H); c.line_to(880, 0); c.stroke()
    # mirrored sticker
    sx, sy = (540, 1420) if variant == 1 else (470, 1400)
    c.save(); c.translate(sx, sy); rounded(c, -150, -62, 300, 124, 14); c.set_source_rgb(0.97, 0.97, 0.97); c.fill_preserve()
    c.set_source_rgb(0.85, 0.15, 0.15); c.set_line_width(8); c.stroke()
    c.scale(-1, 1); c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(96)
    e = c.text_extents("PULL"); c.move_to(-e.width / 2 - e.x_bearing, 34); c.set_source_rgb(0.85, 0.12, 0.12); c.show_text("PULL"); c.restore()
    # door frame + inside push bar
    c.rectangle(0, 0, 70, H); c.rectangle(W - 70, 0, 70, H); c.set_source_rgb(0.1, 0.18, 0.2); c.fill()
    rounded(c, 60, 1640, 960, 46, 20); c.set_source_rgb(0.75, 0.75, 0.78); c.fill_preserve(); c.set_source_rgb(0.2, 0.2, 0.22); c.set_line_width(6); c.stroke()
    # foreground interior plant (blurred)
    for off, a in ((0, 0.9), (6, 0.35)):
        c.save(); c.translate(980 + off, 1960)
        for k in range(-2, 3):
            c.save(); c.rotate(-0.4 + k * 0.25); c.move_to(0, 0); c.curve_to(-60, -150, -20, -330, 0, -380); c.curve_to(30, -300, 50, -140, 0, 0)
            c.set_source_rgba(0.1, 0.3, 0.18, a); c.fill(); c.restore()
        c.restore()
    return zi

# ======================= SHOTS =======================
def track_x(t): return zig_pose(t)["x"] + 30

SHOTS = [
    (0.00, 1.85, "street", (0.98, 640, 1090), (1.08, 520, 1080)),
    (1.85, 2.60, "street", (2.1, 1150, 930), (2.25, 1150, 925)),
    (2.60, 4.70, "track", (1.45, None, 1040), (1.45, None, 1040)),
    (4.70, 5.45, "street", (1.45, 600, 1010), (1.7, 600, 950)),
    (5.45, 6.50, "inside1", None, None),
    (6.50, 8.60, "street", (1.2, 700, 1050), (1.32, 680, 1040)),
    (8.60, 9.30, "street", (2.1, 1150, 930), (2.3, 1150, 925)),
    (9.30, 10.00, "street", (1.9, 600, 900), (2.05, 600, 890)),
    (10.00, 12.50, "street", (1.3, 720, 1050), (1.38, 700, 1040)),
    (12.50, 13.30, "street", (2.3, 590, 860), (2.45, 590, 850)),
    (13.30, 15.00, "street", (1.0, 760, 1080), (1.06, 760, 1070)),
    (15.00, 15.90, "whip", (1.2, 640, 1040), (3.6, STICK[0], STICK[1])),
    (15.90, 16.60, "inside2", None, None),
    (16.60, 17.00, "street", (2.9, 470, 1080), (3.0, 470, 1080)),
    (17.00, 18.00, "street", (1.3, 560, 1060), (1.15, 600, 1065)),
    (18.00, 18.90, "street", (1.75, 400, 950), (1.85, 400, 940)),
    (18.90, 19.80, "street", (2.0, 1250, 950), (2.05, 1250, 950)),
    (19.80, 21.20, "reveal", (2.05, 1250, 950), (1.0, 700, 1080)),
    (21.20, 22.60, "street", (2.35, 330, 870), (2.6, 330, 860)),
]

def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]

def cam(t, s):
    t0, t1, kind, a, b = s
    if kind == "track":
        return 1.45, track_x(t), 1040
    if kind == "whip":
        k = ease_in(seg(t, t0, t0 + 0.14)) if t < t0 + 0.14 else 1
        k2 = smooth(seg(t, t0, t0 + 0.2))
        z = lerp(a[0], b[0], k2); x = lerp(a[1], b[1], k2); y = lerp(a[2], b[2], k2)
        z *= 1 + 0.03 * seg(t, t0 + 0.2, t1)
        return z, x, y
    if kind == "reveal":
        k = smooth(seg(t, t0, t0 + 0.75))
        return tuple(lerp(u, v, k) for u, v in zip(a, b))
    k = smooth(seg(t, t0, t1)) * 0.85 + seg(t, t0, t1) * 0.15
    return tuple(lerp(u, v, k) for u, v in zip(a, b))

def shake(t):
    sh = 0
    for w, amp in ((5.25, 14), (8.15, 6), (17.0, 4), (22.15, 6)):
        k = seg(t, w, w + 0.3)
        if 0 < k < 1: sh += (1 - k) * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def frame_one(c, t):
    s = shot_at(t); kind = s[2]
    c.set_source_rgb(0, 0, 0); c.paint()
    if kind.startswith("inside"):
        draw_inside(c, t, 1 if kind == "inside1" else 2)
    else:
        z, cx, cy = cam(t, s); dx, dy = shake(t)
        draw_street(c, t, cx + dx / z, cy + dy / z, z)
        foreground(c, t, cx, cy, z)
        if kind == "whip" and t < s[0] + 0.2:
            k = 1 - seg(t, s[0], s[0] + 0.2)
            c.set_source_rgba(1, 1, 1, 0.5 * k); c.set_line_width(10)
            rnd = random.Random(int(t * 100))
            for i in range(24):
                y = rnd.uniform(0, H); x = rnd.uniform(0, W)
                c.move_to(x - 200, y); c.line_to(x + 200, y); c.stroke()
    # vignette + warm grade
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.32, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.12, 0.04, 0.02, 0.42)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When you push a PULL door", "in front of your crush"])

BLUR_WINDOWS = [(15.0, 15.22), (17.0, 17.45), (5.15, 5.35)]

def frame(c, t, surf_cache={}):
    if any(a <= t <= b for a, b in BLUR_WINDOWS):
        key = (c.get_target().get_width(), c.get_target().get_height())
        if key not in surf_cache: surf_cache[key] = cairo.ImageSurface(cairo.FORMAT_ARGB32, *key)
        tmp = surf_cache[key]; tc = cairo.Context(tmp)
        n = 3
        c.set_source_rgb(0, 0, 0); c.paint()
        for i in range(n):
            frame_one(tc, t + i / (FPS * n))
            c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(1.0 / (i + 1))
    else:
        frame_one(c, t)

def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); frame(c, t); s.write_to_png(path)

def render_video(path, t0=0, t1=DUR):
    tmp = path.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    for i in range(int(round((t1 - t0) * FPS))):
        frame(c, t0 + i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, path)
    return rc

if __name__ == "__main__":
    if sys.argv[1] == "frames":
        for t in map(float, sys.argv[2:]): render_png(t, f"out/h_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
