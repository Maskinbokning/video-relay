"""ZIG ep11: '$20 on the ground. Who grabs it?' — street. Flash-forward hook, wind, human tower, cat swat, MIA buys ice cream.
1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene9 as S9
import scene10 as S10
import scene11 as S11
import scene14 as S14

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S9.FLOOR; POLE = S10.POLE
LAMP = (POLE - 230, FLOOR - 1180)
CATP = (POLE - 230, FLOOR - 1205)
STACK = FLOOR - 560        # ZIG's floor when standing on REX's shoulders
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
GREEN = (0.55, 0.82, 0.5)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)

def bill(c, x, y, ang, s=1.0, stretch=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * stretch, s)
    rounded(c, -70, -34, 140, 68, 6); rgb(c, GREEN); c.fill_preserve(); rgb(c, (0.15, 0.4, 0.15)); c.set_line_width(5); c.stroke()
    c.arc(0, 0, 20, 0, 6.28); rgb(c, (0.85, 0.95, 0.8)); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(28)
    e = c.text_extents("20"); c.move_to(-e.width / 2 - e.x_bearing, 10); rgb(c, (0.15, 0.4, 0.15)); c.show_text("20")
    for sx in (-1, 1):
        c.move_to(sx * 48 - 8, -18); c.show_text("$")
    c.restore()

def bill_state(t):
    """(x, y, ang, owner)"""
    if t < 1.6: return (760, FLOOR - 900, 0.4, "air")
    if t < 2.1:
        k = seg(t, 1.6, 2.1); return (760 + math.sin(k * 9) * 60, lerp(FLOOR - 700, FLOOR - 10, ease_in(k)), math.sin(k * 9) * 0.6, "air")
    if t < 3.8: return (760, FLOOR - 10, 0.0, "ground")
    if t < 5.0: return (None, None, 0, "tug")
    if t < 6.2:
        k = seg(t, 5.0, 6.2)
        return (lerp(760, LAMP[0] + 20, k) + math.sin(k * 14) * 90, lerp(FLOOR - 330, LAMP[1] + 30, ease_out(k)), t * 7, "air")
    if t < 8.2: return (LAMP[0] + 20, LAMP[1] + 40 + math.sin(t * 6) * 4, 0.25 + math.sin(t * 5) * 0.1, "lamp")
    if t < 10.0:
        k = seg(t, 8.2, 10.0)
        return (lerp(LAMP[0] + 20, 360, k) + math.sin(k * 11) * 110, lerp(LAMP[1] + 40, FLOOR - 340, k), math.sin(k * 11) * 0.8, "air")
    return (None, None, 0, "mia")

# ---------------- cat ----------------
def cat_xy(t):
    if t < 12.0: return (CATP[0], CATP[1], 1 if t < 7.6 else -1)
    if t < 12.6:
        k = seg(t, 12.0, 12.6); return (lerp(CATP[0], 460, k), lerp(CATP[1], FLOOR, ease_in(k)) - math.sin(k * math.pi) * 150, -1)
    return (460, FLOOR, -1)
def cat(c, t):
    x, y, f = cat_xy(t)
    S14.cat(c, x, y, f, t, 12.0 <= t < 12.6, False)
    if 8.0 <= t < 8.5:   # swat!
        k = math.sin(seg(t, 8.0, 8.5) * math.pi)
        c.move_to(x - 40, y - 60); c.line_to(x - 40 - 90 * k, y - 40 + 40 * k); rgb(c, INK); c.set_line_width(8); c.stroke()
        c.arc(x - 40 - 90 * k, y - 40 + 40 * k, 13, 0, 6.28); rgb(c, S14.CATC); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=260, face=1, eyes="smug", mouth="flat", lid=0.4),
    K(1.7, eyes="wide", esc=1.3, mouth="o", lid=0, curl="excl", curl_t=1.7),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", lid=0.45, curl="spiral"),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(3.9, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=5.0),
    K(5.7, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.5),
    K(6.6, eyes="smug", esc=1.0, mouth="smile", lid=0.3),
    K(7.6, eyes="wide", esc=1.2, mouth="o", lid=0),
    K(8.3, eyes="wide", esc=1.4, mouth="gape", mopen=0.9, curl="excl", curl_t=8.3),
    K(9.6, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5, curl="droop", curl_t=9.7),
    K(11.6, eyes="happy", esc=1.0, mouth="big", blush=0.7),
    K(12.8, eyes="wide", esc=1.3, mouth="gape", mopen=0.6, blush=0),
    K(13.5, eyes="squeeze", esc=1.0, mouth="flat", curl="droop", curl_t=13.6),
]
def zig_air(t):
    """(x, floor_y, rot) overrides"""
    if 5.1 <= t < 6.2:
        k = seg(t, 5.1, 6.2); return 700, FLOOR - math.sin(k * math.pi) * 330, 0
    if 6.2 <= t < 6.8:   # climbs onto REX
        k = ease_out(seg(t, 6.2, 6.8)); return lerp(700, 1000, k), lerp(FLOOR, STACK, k) - math.sin(k * math.pi) * 120, 0
    if 6.8 <= t < 8.4: return 1000 + math.sin(t * 7) * 14 * seg(t, 7.0, 8.3), STACK, math.sin(t * 7) * 9 * seg(t, 7.0, 8.3)
    if 8.4 <= t < 9.6:
        k = seg(t, 8.4, 9.6); return lerp(1000, 560, k), lerp(STACK, FLOOR, k) - math.sin(k * math.pi) * 260, -55 * smooth(seg(t, 8.4, 8.8))
    return None
def zig_pose(t):
    p = pose_at(ZK, t)
    p["x"] = 260 if t < 2.8 else (lerp(260, 650, ease_in(seg(t, 2.8, 3.8))) if t < 3.8 else 650)
    p["face"] = 1 if t < 8.4 else -1
    if 2.8 <= t < 3.8: walk(p, t * 22, 34); p["lean"] = 24
    if 3.8 <= t < 5.0:
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (705 - 40 * seg(t, 4.0, 4.9), FLOOR - 300)); p["handR"] = "grab"
        p["lean"] = -22 + math.sin(t * 28) * 4; p.update(dict(lLh=-28, lRh=34, lLk=-10, lRk=0))
    if 5.1 <= t < 6.2: p["aRs"], p["aRe"], p["aLs"], p["aLe"] = 170, 0, 160, 0; p["handR"] = "open"; p.update(dict(lLk=-40, lRk=-40))
    if 6.8 <= t < 8.4:
        p["aRs"], p["aRe"] = 172, 0; p["handR"] = "open"
    if 8.4 <= t < 9.6: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 9.6:
        p.update(SIT); p["x"] = 560; p["rot"] = -18; p["lean"] = -10; p["face"] = -1
        if 11.6 <= t < 12.8: p["aRs"], p["aRe"], p["handR"] = 120, -10, "open"; p["lean"] = 8
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1500, face=-1, eyes="smug", mouth="flat", lid=0.4),
    K(1.7, eyes="wide", esc=1.3, mouth="o", lid=0),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", lid=0.45),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(3.9, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o"),
    K(5.7, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.5),
    K(6.8, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.4),
    K(8.3, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(9.6, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(11.6, eyes="happy", esc=1.0, mouth="big"),
    K(12.8, eyes="wide", esc=1.3, mouth="gape", mopen=0.6),
    K(13.5, eyes="squeeze", esc=1.0, mouth="flat"),
]
def rex_air(t):
    if 5.1 <= t < 6.2:
        k = seg(t, 5.1, 6.2); return 820, FLOOR - math.sin(k * math.pi) * 330, 0
    if 6.2 <= t < 6.6:
        k = seg(t, 6.2, 6.6); return lerp(820, 1000, k), FLOOR, 0
    if 6.6 <= t < 8.4: return 1000, FLOOR, math.sin(t * 7 + 0.5) * 6 * seg(t, 7.0, 8.3)
    if 8.4 <= t < 9.6:
        k = seg(t, 8.5, 9.6); return lerp(1000, 690, k), FLOOR - math.sin(k * math.pi) * 200, -62 * smooth(seg(t, 8.5, 8.9))
    return None
def rex_pose(t):
    p = pose_at(RK, t)
    p["x"] = 1500 if t < 2.8 else (lerp(1500, 860, ease_in(seg(t, 2.8, 3.8))) if t < 3.8 else 860)
    p["face"] = -1
    if 2.8 <= t < 3.8: walk(p, t * 22 + 1, 34); p["lean"] = 24
    if 3.8 <= t < 5.0:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (815 + 40 * seg(t, 4.0, 4.9), FLOOR - 300)); p["handL"] = "grab"
        p["lean"] = -22 + math.sin(t * 28 + 1) * 4; p.update(dict(lLh=-28, lRh=34, lLk=-10, lRk=0))
    if 5.1 <= t < 6.2: p["aRs"], p["aRe"], p["aLs"], p["aLe"] = 160, 0, 170, 0; p["handL"] = "open"; p.update(dict(lLk=-40, lRk=-40))
    if 6.6 <= t < 8.4:   # holding ZIG's ankles, knees buckling
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 165, -20, 160, -20; p["handL"] = p["handR"] = "grab"
        b = seg(t, 7.0, 8.3); p.update(dict(lLh=-12 * b, lRh=14 * b, lLk=-30 * b, lRk=-30 * b))
    if 8.4 <= t < 9.6: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 9.6:
        p.update(SIT); p["x"] = 690; p["rot"] = 20; p["lean"] = -10; p["face"] = -1
        if 11.6 <= t < 12.8: p["aLs"], p["aLe"], p["handL"] = 120, -10, "open"; p["lean"] = 8
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-500, face=1, eyes="happy", mouth="smile"),
    K(9.0, x=-500),
    K(10.0, x=300),
    K(10.2, eyes="wide", esc=1.3, mouth="o"),
    K(10.5, eyes="happy", esc=1.0, mouth="big"),
    K(13.4, mouth="o", eyes="happy"),
]
def mia_pose(t):
    p = pose_at(MK, t); p["face"] = 1
    if 9.0 <= t < 10.0: walk(p, t * 10, 18)
    if 9.7 <= t < 11.0: p["aRs"], p["aRe"], p["handR"] = 140, -30, "grab"
    if t >= 11.0:
        p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"
        p["aLs"], p["aLe"], p["handL"] = 70, -60, "grab"
        if t >= 12.8:
            k = seg(t, 12.8, 13.2); p["aLs"], p["aLe"] = lerp(70, 40, k), lerp(-60, -10, k)
    return p

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.80, (0.8, 860, 1050), (0.82, 860, 1050)),
    (2.80, 3.80, (0.82, 840, 1080), (0.86, 760, 1080)),
    (3.80, 5.00, (1.3, 760, 1150), (1.4, 760, 1160)),
    (5.00, 6.60, (0.78, 880, 900), (0.8, 900, 880)),
    (6.60, 8.40, (0.8, 960, 900), (0.84, 960, 880)),
    (8.40, 9.60, (0.85, 780, 1000), (0.88, 700, 1020)),
    (9.60, 11.00, (0.95, 520, 1120), (1.0, 480, 1120)),
    (11.00, 15.00, (0.9, 520, 1080), (0.95, 520, 1080)),
    (15.00, 99.0, (0.88, 540, 1100), (0.88, 540, 1100)),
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
    for w_, amp in ((3.8, 20), (5.0, 8), (5.65, 18), (8.2, 8), (9.6, 26), (13.6, 8)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def wind(c, t):
    k = seg(t, 5.0, 6.4)
    if not (0 < k < 1): return
    rnd = random.Random(3)
    for i in range(14):
        y = FLOOR - 200 - rnd.random() * 900; x0 = -400 + (k * 2600 + rnd.random() * 700) % 2600
        c.move_to(x0, y); c.curve_to(x0 + 120, y - 30, x0 + 240, y + 30, x0 + 380, y)
        c.set_source_rgba(1, 1, 1, 0.75 * math.sin(k * math.pi)); c.set_line_width(7); c.stroke()
    for i in range(6):   # leaves
        lx = -200 + (k * 2200 + i * 330) % 2000; ly = FLOOR - 300 - i * 120 + math.sin(t * 9 + i) * 60
        c.save(); c.translate(lx, ly); c.rotate(t * 8 + i); c.scale(1, 0.5); c.arc(0, 0, 22, 0, 6.28); c.restore()
        rgb(c, (0.42, 0.72, 0.38)); c.fill()

def scene(c, t, z, cx, cy):
    c.save(); S14.world(c, z, cx, cy)
    S9.street(c, t)
    S10.lamppost(c, t)
    cat(c, t)
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); d = rex_air(t)
    if d: rp["x"], rp["rot"] = d[0], d[2]; ri = rex.draw(c, rp, d[1], t)
    else: ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); d = zig_air(t)
    if d: zp["x"], zp["rot"] = d[0], d[2]; zi = zig.draw(c, zp, d[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    x, y, a, own = bill_state(t)
    if own in ("air", "ground", "lamp"): bill(c, x, y, a)
    if own == "tug":
        hz, hr = zi["handR"], ri["handL"]; mx, my = (hz[0] + hr[0]) / 2, (hz[1] + hr[1]) / 2
        bill(c, mx, my, 0, 1.0, max(0.8, abs(hr[0] - hz[0]) / 140))
    if own == "mia" and t < 11.0:
        hm = mi["handR"]; bill(c, hm[0], hm[1] - 20, -0.3, 0.9)
    if t >= 11.0:   # two ice creams pop in
        k = back_out(seg(t, 11.0, 11.3), 1.6)
        hr_, hl_ = mi["handR"], mi["handL"]
        S11.cone(c, hr_[0], hr_[1] - 30 * k, [S11.PINK, S11.MINT], -0.1) if k > 0.3 else None
        if t < 12.8: S11.cone(c, hl_[0] + 10, hl_[1] - 30, [S11.CHOC], 0.1) if k > 0.3 else None
        else:
            kk = seg(t, 12.8, 13.2); cx_, cy_, _ = cat_xy(t)
            S11.cone(c, lerp(hl_[0] + 10, cx_ + 20, kk), lerp(hl_[1] - 30, cy_ - 150, kk), [S11.CHOC], lerp(0.1, -0.5, kk))
        if 11.0 <= t < 11.5:
            for i in range(8):
                aa = i * math.pi / 4; r = 60 + 80 * seg(t, 11.0, 11.5)
                c.move_to(hr_[0] + math.cos(aa) * r, hr_[1] - 60 + math.sin(aa) * r); c.line_to(hr_[0] + math.cos(aa) * (r + 30), hr_[1] - 60 + math.sin(aa) * (r + 30))
                rgb(c, YEL); c.set_line_width(6); c.stroke()
    if 2.0 <= t < 2.8: S14.lightning(c, (zi["head"][0] + 50, zi["head"][1]), (ri["head"][0] - 50, ri["head"][1]), t)
    if 2.8 <= t < 3.8:
        S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 5); S14.speedlines(c, ri["hip"][0], ri["hip"][1], 1, 5)
    if 8.4 <= t < 9.6: S14.speedlines(c, zi["hip"][0], zi["hip"][1], 1, 5)
    if 5.65 <= t < 6.6: S10.stars(c, t, ((zi["head"][0] + ri["head"][0]) / 2, zi["head"][1] - 120), 5.65)
    if 9.6 <= t < 11.0:
        S10.stars(c, t, (zi["head"][0], zi["head"][1] - 110), 9.6); S10.stars(c, t, (ri["head"][0], ri["head"][1] - 110), 9.6)
    if 10.1 <= t < 11.0: S4.heart_burst(c, t, (mi["head"][0], mi["head"][1] - 100), 10.1, 5)
    if 11.7 <= t < 12.6:
        S4.heart_burst(c, t, (zi["head"][0], zi["head"][1] - 90), 11.7, 4); S4.heart_burst(c, t, (ri["head"][0], ri["head"][1] - 90), 11.75, 4)
    wind(c, t)
    S14.dust(c, t, 760, 3.8); S14.dust(c, t, 620, 9.6)
    c.restore()
    return zi, ri, mi

def frame(c, t):
    if t < 1.6:   # FLASH-FORWARD: the tower collapses, both dive, slow motion, then rewind
        if t < 1.2: ts = 8.95 + t * 0.3; z, cx, cy = 0.86 + t * 0.05, 600, 1000
        else: ts = 9.31 - (t - 1.2) / 0.4 * 7.6; z, cx, cy = 0.82, 680, 1020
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
    caption(c, t, ["$20 on the ground.", "Who grabs it?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e11_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
