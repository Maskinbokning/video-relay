"""ZIG ep10: 'ONE remote. Who gets it?' — living room. Flash-forward hook, beat every ~1.3 s, cat steals it, MIA wins.
1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene10 as S10
import scene13 as S13
import scene14 as S14

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S13.FLOOR
TVX, TVY = 1000, FLOOR - 560          # TV screen centre (on a low cabinet)
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)
SOFA_CAT = (120, FLOOR - 470)

# ---------------- remote path ----------------
def remote_state(t):
    """(x, y, ang, owner) owner: floor/tug/air/cat/mia"""
    if t < 3.8: return (700, FLOOR - 14, 0.0, "floor")
    if t < 5.0: return (None, None, 0.0, "tug")
    if t < 5.8:
        k = seg(t, 5.0, 5.8)
        return (lerp(700, SOFA_CAT[0] + 30, k), lerp(FLOOR - 420, SOFA_CAT[1] - 40, k) - math.sin(k * math.pi) * 520, t * 16, "air")
    if t < 10.0: return (None, None, 0.0, "cat")
    if t < 10.6:
        k = seg(t, 10.0, 10.6); return (lerp(TVX - 40, 520, k), lerp(TVY - 260, FLOOR - 14, ease_in(k)) - math.sin(k * math.pi) * 120, t * 12, "air")
    if t < 11.0: return (520, FLOOR - 14, 0.3, "floor")
    return (None, None, 0.0, "mia")

def remote(c, x, y, ang, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rounded(c, -18, -62, 36, 124, 12); rgb(c, (0.18, 0.18, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.arc(0, -42, 8, 0, 6.28); rgb(c, (0.95, 0.25, 0.25)); c.fill()
    for i in range(3):
        for j in (-1, 1):
            c.arc(j * 8, -14 + i * 18, 4.5, 0, 6.28); rgb(c, (0.75, 0.78, 0.85)); c.fill()
    c.restore()

# ---------------- cat ----------------
def cat_xy(t):
    """(x, y, face, running, holding) — sleeps on the sofa back from frame 1"""
    if t < 5.8: return (SOFA_CAT[0], SOFA_CAT[1], 1, False, False)
    if t < 6.3:   # remote lands on it: jumps straight up
        k = seg(t, 5.8, 6.3); return (SOFA_CAT[0], SOFA_CAT[1] - math.sin(k * math.pi) * 260, 1, False, True)
    if t < 6.6:
        k = seg(t, 6.3, 6.6); return (lerp(SOFA_CAT[0], 300, k), lerp(SOFA_CAT[1], FLOOR, ease_in(k)), 1, False, True)
    if t < 7.7: return (lerp(300, 820, seg(t, 6.6, 7.7)), FLOOR, 1, True, True)
    if t < 8.2:   # leaps onto the TV
        k = seg(t, 7.7, 8.2); return (lerp(820, TVX, k), lerp(FLOOR, TVY - 250, k) - math.sin(k * math.pi) * 200, 1, False, True)
    if t < 9.0: return (TVX, TVY - 250, -1, False, True)
    if t < 9.6:   # dodges the dive: hops to the lamp-side
        k = seg(t, 9.0, 9.6); return (lerp(TVX, TVX - 40, k), TVY - 250 - math.sin(k * math.pi) * 240, -1, False, k < 0.8)
    if t < 12.0: return (TVX - 40, TVY - 250, -1, False, False)
    if t < 12.8:   # walks to MIA's lap
        k = seg(t, 12.0, 12.8); return (lerp(TVX - 40, 260, k), lerp(TVY - 250, FLOOR - 300, k) - math.sin(k * math.pi) * 200, -1, False, False)
    return (260, FLOOR - 300, -1, False, False)

def cat(c, t):
    x, y, f, run, hold = cat_xy(t)
    if t < 5.8:   # curled up asleep
        c.save(); c.translate(x, y); c.scale(1.35, 1.35)
        c.save(); c.translate(0, -30); c.scale(1, 0.6); c.arc(0, 0, 50, 0, 6.28); c.restore()
        rgb(c, S14.CATC); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.arc(36, -36, 22, 0, 6.28); rgb(c, S14.CATC); c.fill_preserve(); rgb(c, INK); c.stroke()
        for ex in (30, 44):
            c.move_to(ex - 5, -38); c.line_to(ex + 5, -38); c.set_line_width(3); c.stroke()
        c.restore()
        for i in range(2):   # zzz
            k = ((t * 0.7 + i * 0.5) % 1)
            c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(40 + 20 * k)
            c.move_to(x + 60 + k * 60, y - 100 - k * 120); c.set_source_rgba(0.1, 0.1, 0.15, 1 - k); c.show_text("z")
        return
    S14.cat(c, x, y, f, t, run, False)
    if hold: remote(c, x + f * 105, y - 74, 1.5 * f, 0.8)
    if 5.8 <= t < 6.3:   # startled !
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(110)
        c.move_to(x + 30, y - 170); rgb(c, (0.95, 0.2, 0.2)); c.show_text("!")

# ---------------- TV ----------------
def tv_screen(t):
    """returns ('off'|'static'|'chan'|'romance', colour)"""
    if t < 3.8: return "off", (0.1, 0.1, 0.13)
    if t < 5.0:
        cols = [(0.95, 0.35, 0.3), (0.3, 0.75, 0.4), (0.3, 0.55, 0.95), (0.98, 0.8, 0.2)]
        return "chan", cols[int(t * 6) % 4]
    if t < 9.4: return "off", (0.1, 0.1, 0.13)
    if t < 11.6: return "static", (0.7, 0.7, 0.72)
    return "romance", (1.0, 0.65, 0.78)

def tv(c, t):
    wob = 0.0
    if 9.4 <= t < 10.4: wob = math.sin((t - 9.4) * 22) * 0.06 * (1 - seg(t, 9.4, 10.4))
    # cabinet
    rounded(c, TVX - 260, FLOOR - 260, 520, 260, 14); rgb(c, (0.62, 0.45, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(TVX, FLOOR - 250); c.line_to(TVX, FLOOR - 10); c.stroke()
    c.save(); c.translate(TVX, FLOOR - 260); c.rotate(wob); c.translate(-TVX, -(FLOOR - 260))
    c.rectangle(TVX - 30, FLOOR - 300, 60, 40); rgb(c, INK); c.fill()
    rounded(c, TVX - 240, TVY - 200, 480, 300, 16); rgb(c, (0.12, 0.12, 0.15)); c.fill()
    mode, col = tv_screen(t)
    c.rectangle(TVX - 220, TVY - 180, 440, 260); rgb(c, col); c.fill()
    if mode == "static":
        rnd = random.Random(int(t * 30))
        for i in range(120):
            g = rnd.random(); c.rectangle(TVX - 220 + rnd.random() * 430, TVY - 180 + rnd.random() * 250, 12, 6); c.set_source_rgba(g, g, g, 0.9); c.fill()
    if mode == "chan":
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(60)
        s_ = "CH %d" % (int(t * 6) % 90 + 2); e = c.text_extents(s_); c.move_to(TVX + 200 - e.width, TVY - 120); rgb(c, WHITE); c.show_text(s_)
    if mode == "romance":
        for i, (dx, dy) in enumerate(((-90, -30), (90, -30))):   # two hearts beating
            s = 1 + 0.12 * math.sin(t * 9 + i)
            c.save(); c.translate(TVX + dx, TVY + dy); c.scale(s, s)
            c.move_to(0, 40); c.curve_to(-90, -20, -40, -90, 0, -40); c.curve_to(40, -90, 90, -20, 0, 40)
            rgb(c, (0.92, 0.2, 0.35)); c.fill(); c.restore()
    if mode != "off":
        c.rectangle(TVX - 220, TVY - 180, 440, 260); c.set_source_rgba(1, 1, 1, 0.08); c.fill()
    c.restore()

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=280, face=1, eyes="smug", mouth="flat", lid=0.4),
    K(1.6, eyes="wide", esc=1.3, mouth="o", lid=0, curl="excl", curl_t=1.7),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", lid=0.45, curl="spiral"),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(3.9, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=5.0),
    K(6.4, eyes="wide", esc=1.2, mouth="gape", mopen=0.6),
    K(8.4, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(9.4, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5, curl="droop", curl_t=9.5),
    K(11.6, eyes="wide", esc=1.2, mouth="o"),
    K(12.6, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.4),
]
def zig_x(t):
    if t < 2.8: return 280
    if t < 3.8: return lerp(280, 610, ease_in(seg(t, 2.8, 3.8)))
    if t < 5.0: return 610
    if t < 6.4: return 610
    if t < 8.4: return lerp(610, 640, seg(t, 6.4, 8.4))
    return 640
def zig_dive(t):
    if 8.4 <= t < 9.4:
        k = seg(t, 8.4, 9.4); return lerp(640, 740, k), FLOOR - math.sin(k * math.pi * 0.9) * 540, 42 * smooth(seg(t, 8.4, 8.7))
    return None
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = zig_x(t); p["face"] = 1
    if 2.8 <= t < 3.8: walk(p, t * 22, 34); p["lean"] = 24
    if 3.8 <= t < 5.0:
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (690 + math.sin(t * 28) * 18, FLOOR - 330)); p["handR"] = "grab"
        p["lean"] = -16 + math.sin(t * 28) * 4; p.update(dict(lLh=-24, lRh=30, lLk=-10, lRk=0))
    if 5.0 <= t < 6.4:
        p["aRs"], p["aRe"], p["handR"] = 170, -10, "open"; p["lean"] = -10; p["rot"] = -12 * math.sin(seg(t, 5.0, 5.6) * math.pi)
    if 6.4 <= t < 8.4: walk(p, t * 24, 30); p["lean"] = 18
    if 8.4 <= t < 9.4: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 9.4: p.update(SIT); p["x"] = 760; p["rot"] = -18; p["lean"] = -10
    if t >= 12.6: p["rot"] = -18 + math.sin(t * 3) * 3
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1450, face=-1, eyes="smug", mouth="flat", lid=0.4),
    K(1.6, eyes="wide", esc=1.3, mouth="o", lid=0),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", lid=0.45),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(3.9, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o"),
    K(6.4, eyes="wide", esc=1.2, mouth="gape", mopen=0.6),
    K(8.5, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(9.4, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(11.6, eyes="wide", esc=1.2, mouth="o"),
    K(12.6, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.4),
]
def rex_x(t):
    if t < 2.8: return 1450
    if t < 3.8: return lerp(1450, 790, ease_in(seg(t, 2.8, 3.8)))
    if t < 6.4: return 790
    if t < 8.5: return lerp(790, 560, seg(t, 6.4, 7.3)) if t < 7.3 else lerp(560, 520, seg(t, 7.3, 8.5))
    return 520
def rex_dive(t):
    if 8.5 <= t < 9.4:
        k = seg(t, 8.5, 9.4); return lerp(520, 680, k), FLOOR - math.sin(k * math.pi * 0.9) * 360, 58 * smooth(seg(t, 8.5, 8.8))
    return None
def rex_pose(t):
    p = pose_at(RK, t); p["x"] = rex_x(t); p["face"] = -1
    if 2.8 <= t < 3.8: walk(p, t * 22 + 1, 34); p["lean"] = 24
    if 3.8 <= t < 5.0:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (710 + math.sin(t * 28) * 18, FLOOR - 330)); p["handL"] = "grab"
        p["lean"] = -16 + math.sin(t * 28 + 1) * 4; p.update(dict(lLh=-24, lRh=30, lLk=-10, lRk=0))
    if 5.0 <= t < 6.4:
        p["aLs"], p["aLe"], p["handL"] = 170, -10, "open"; p["lean"] = -10; p["rot"] = 12 * math.sin(seg(t, 5.0, 5.6) * math.pi)
    if 6.4 <= t < 7.3: p["face"] = -1; walk(p, t * 24 + 1, 30); p["lean"] = 18
    if 7.3 <= t < 8.5: p["face"] = 1; walk(p, t * 24 + 1, 30); p["lean"] = 18
    if 8.5 <= t < 9.4: p["face"] = 1; p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 9.4: p.update(SIT); p["x"] = 880; p["rot"] = 22; p["lean"] = -10; p["face"] = -1
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-500, face=1, eyes="happy", mouth="smile"),
    K(9.8, x=-500),
    K(10.8, x=470),
    K(11.1, x=470, eyes="happy", mouth="big"),
    K(11.6, x=470),
    K(12.2, x=230),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 9.8 <= t < 10.8: walk(p, t * 10, 18)
    if 10.8 <= t < 11.3:   # bends to pick it up
        k = math.sin(seg(t, 10.8, 11.3) * math.pi); p["lean"] = 40 * k; p["aRs"], p["aRe"] = lerp(10, 40, k), -10
    if 11.6 <= t < 12.2: walk(p, t * 10, 16); p["face"] = -1
    if t >= 12.2:
        p.update(SIT); p["x"] = 200; p["face"] = 1; p["lift"] = -80 + 130 * seg(t, 12.2, 12.4)
        p["aRs"], p["aRe"], p["handR"] = 80, -60, "grab"
    elif t >= 11.3:
        p["aRs"], p["aRe"], p["handR"] = 60, -70, "grab"
    return p

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.80, (0.82, 840, 1050), (0.86, 840, 1050)),
    (2.80, 3.80, (0.86, 820, 1070), (0.9, 760, 1070)),
    (3.80, 5.00, (1.3, 700, 1030), (1.4, 700, 1040)),
    (5.00, 6.40, (0.9, 420, 970), (0.92, 340, 970)),
    (6.40, 8.40, (0.86, 600, 1020), (0.88, 760, 1010)),
    (8.40, 9.40, (0.92, 820, 1000), (0.96, 850, 1000)),
    (9.40, 10.80, (1.1, 780, 1090), (1.15, 720, 1090)),
    (10.80, 12.60, (0.95, 500, 1050), (1.0, 480, 1050)),
    (12.60, 15.00, (0.92, 560, 1050), (0.96, 560, 1050)),
    (15.00, 99.0, (0.9, 560, 1070), (0.9, 560, 1070)),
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
    for w_, amp in ((3.8, 18), (5.0, 10), (5.8, 12), (9.4, 24), (13.6, 8)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def scene(c, t, z, cx, cy):
    c.save(); S14.world(c, z, cx, cy)
    S13.room(c, 0)
    tv(c, t)
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); d = rex_dive(t)
    if d: rp["x"], rp["rot"] = d[0], d[2]; ri = rex.draw(c, rp, d[1], t)
    else: ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); d = zig_dive(t)
    if d: zp["x"], zp["rot"] = d[0], d[2]; zi = zig.draw(c, zp, d[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    cat(c, t)
    x, y, a, own = remote_state(t)
    if own in ("floor", "air"): remote(c, x, y, a if own == "air" else 1.57)
    if own == "tug":
        hz, hr = zi["handR"], ri["handL"]; remote(c, (hz[0] + hr[0]) / 2, (hz[1] + hr[1]) / 2, 1.57 + math.sin(t * 28) * 0.15)
        if int(t * 8) % 2:   # IR beam to TV
            c.move_to((hz[0] + hr[0]) / 2 + 60, (hz[1] + hr[1]) / 2); c.line_to(TVX - 220, TVY - 50); c.set_source_rgba(1, 0.2, 0.2, 0.5); c.set_line_width(6); c.stroke()
    if own == "mia":
        hm = mi["handR"]; remote(c, hm[0] + 10, hm[1] - 20, -0.3, 0.9)
        if 11.6 <= t < 11.8 or 12.4 <= t < 12.6:
            c.move_to(hm[0] + 30, hm[1] - 60); c.line_to(TVX - 220, TVY - 50); c.set_source_rgba(1, 0.2, 0.2, 0.6); c.set_line_width(6); c.stroke()
    if 2.0 <= t < 2.8: S14.lightning(c, (zi["head"][0] + 50, zi["head"][1]), (ri["head"][0] - 50, ri["head"][1]), t)
    if 2.8 <= t < 3.8:
        S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 5); S14.speedlines(c, ri["hip"][0], ri["hip"][1], 1, 5)
    if 6.6 <= t < 7.7: S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 4)
    if 8.4 <= t < 9.4: S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 5); S14.speedlines(c, ri["hip"][0], ri["hip"][1], -1, 5)
    if 9.4 <= t < 11.0:
        S10.stars(c, t, (zi["head"][0], zi["head"][1] - 110), 9.4); S10.stars(c, t, (ri["head"][0], ri["head"][1] - 110), 9.4)
    if 11.7 <= t < 12.9: S4.heart_burst(c, t, (TVX, TVY - 220), 11.7, 6)
    S14.dust(c, t, 700, 3.8); S14.dust(c, t, 820, 9.4)
    c.restore()
    return zi, ri, mi

def frame(c, t):
    if t < 1.6:   # FLASH-FORWARD: the double dive at the TV, slow motion, then rewind
        if t < 1.2: ts = 8.75 + t * 0.4; z, cx, cy = 0.92 + t * 0.05, 860, 1000
        else: ts = 9.23 - (t - 1.2) / 0.4 * 7.6; z, cx, cy = 0.9, 760, 1000
        scene(c, ts, z, cx, cy)
        if t >= 1.2:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.12, 0.2, 0.35); c.fill()
            c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.5)
            for i in range(0, H, 34): c.move_to(0, i + (t * 900) % 34); c.line_to(W, i + (t * 900) % 34); c.stroke()
            S14.banner(c, t, "10 SECONDS EARLIER…", 1.2, 1.6)
    else:
        s = shot_at(t); z, cx, cy = cam(t, s); dx, dy = shake(t)
        scene(c, t, z, cx + dx / z, cy + dy / z)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["ONE remote.", "Who gets it?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e10_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
