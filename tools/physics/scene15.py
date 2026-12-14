"""ZIG ep9 v2: 'Who charges FIRST?' — new storytelling. Flash-forward hook, beat every ~1.3 s, blackout twist, MIA + cat payoff.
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
FLOOR = S13.FLOOR; OUT = S13.OUT
LAMPX = 1188
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=300, face=1, eyes="wide", esc=1.3, mouth="gape", mopen=0.8, curl="excl", curl_t=1.6),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", mopen=0, lid=0.45, curl="spiral"),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(4.0, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=5.0),
    K(6.4, eyes="wide", esc=1.4, mouth="o"),
    K(8.2, eyes="wide", esc=1.3, mouth="big", mopen=0, curl="heart", curl_t=8.3, blush=0.8),
    K(9.0, eyes="happy", mouth="big"),
    K(10.2, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5, blush=0, curl="droop", curl_t=10.3),
    K(13.5, eyes="wide", esc=1.3, mouth="gape", mopen=0.6),
]
def zig_x(t):
    if t < 2.8: return 300
    if t < 3.8: return lerp(300, 780, ease_in(seg(t, 2.8, 3.8)))
    if t < 5.0: return 780
    if t < 5.5: return lerp(780, 560, ease_out(seg(t, 5.0, 5.5)))
    if t < 9.0: return 560
    return 560
def zig_dive(t):
    """dive toward MIA at the door (flash-forward moment): (x, floor_y, rot)"""
    if 9.0 <= t < 10.2:
        k = seg(t, 9.0, 10.2); return lerp(560, 470, k), FLOOR - math.sin(k * math.pi * 0.9) * 420, -70 * smooth(seg(t, 9.0, 9.35))
    return None
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = zig_x(t); p["face"] = 1 if t < 8.2 else -1
    p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"
    if 2.8 <= t < 3.8: walk(p, t * 22, 34); p["lean"] = 22; p["aRs"], p["aRe"] = 60, -95
    if 3.8 <= t < 5.0:   # jammed at the outlet, tugging
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (OUT[0] - 20, OUT[1] + 10)); p["lean"] = -14 + math.sin(t * 30) * 4; p["handR"] = "grab"
        p.update(dict(lLh=-20, lRh=30, lLk=-10, lRk=0))
    if 5.0 <= t < 5.5: p["rot"] = -30 * math.sin(seg(t, 5.0, 5.5) * math.pi); p["spin"] = 0
    if 5.5 <= t < 8.2: p["rot"] = math.sin(t * 10) * 6       # tangled, wobbling
    if 8.2 <= t < 9.0: p["aLs"], p["aLe"], p["handL"] = 150, -10, "open"
    if 9.0 <= t < 10.2: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 10.2:   # crashed in a heap
        p.update(SIT); p["x"] = 470; p["rot"] = -20; p["lean"] = -10
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1500, face=-1, eyes="wide", esc=1.3, mouth="gape", mopen=0.8),
    K(2.2, eyes="smug", esc=1.0, mouth="flat", mopen=0, lid=0.45),
    K(2.8, eyes="wide", lid=0, mouth="gape", mopen=0.7),
    K(4.0, eyes="squeeze", mouth="gape"),
    K(5.0, eyes="wide", esc=1.3, mouth="o"),
    K(8.2, eyes="wide", esc=1.3, mouth="big", mopen=0),
    K(10.2, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(13.5, eyes="wide", esc=1.3, mouth="gape", mopen=0.6),
]
def rex_x(t):
    if t < 2.8: return 1500
    if t < 3.8: return lerp(1500, 980, ease_in(seg(t, 2.8, 3.8)))
    if t < 5.0: return 980
    if t < 5.5: return lerp(980, 760, ease_out(seg(t, 5.0, 5.5)))
    return 760
def rex_dive(t):
    if 9.15 <= t < 10.2:
        k = seg(t, 9.15, 10.2); return lerp(760, 640, k), FLOOR - math.sin(k * math.pi * 0.9) * 380, -72 * smooth(seg(t, 9.15, 9.5))
    return None
def rex_pose(t):
    p = pose_at(RK, t); p["x"] = rex_x(t); p["face"] = -1
    p["aLs"], p["aLe"], p["handL"] = 70, -95, "grab"
    if 2.8 <= t < 3.8: walk(p, t * 22 + 1, 34); p["lean"] = 22; p["aLs"], p["aLe"] = 70, -95
    if 3.8 <= t < 5.0:
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (OUT[0] + 20, OUT[1] + 10)); p["lean"] = -14 + math.sin(t * 30 + 1) * 4
        p.update(dict(lLh=-20, lRh=30, lLk=-10, lRk=0))
    if 5.0 <= t < 5.5: p["rot"] = 30 * math.sin(seg(t, 5.0, 5.5) * math.pi)
    if 5.5 <= t < 8.2: p["rot"] = math.sin(t * 10 + 2) * 6
    if 9.15 <= t < 10.2: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 10.2: p.update(SIT); p["x"] = 640; p["rot"] = 25; p["lean"] = -10; p["face"] = -1
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-500, face=1, eyes="happy", mouth="smile"),
    K(7.8, x=-500),
    K(8.2, x=150),
    K(9.6, eyes="wide", esc=1.3, mouth="o"),
    K(10.4, eyes="happy", esc=1.0, mouth="big"),
    K(11.0, x=150),
    K(11.6, x=300),
    K(12.6, x=300, eyes="happy", mouth="big"),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 7.8 <= t < 8.2 or 11.0 <= t < 11.6: walk(p, t * 10, 18)
    p["aRs"], p["aRe"], p["handR"] = 55, -75, "grab"
    if 12.6 <= t: p["aRs"], p["aRe"], p["handR"] = 120, -40, "grab"    # selfie phone up
    return p

# ---------------- props ----------------
def lamp(c, t):
    k = ease_in(seg(t, 5.6, 6.4))
    ang = k * 1.35
    c.save(); c.translate(LAMPX, FLOOR); c.rotate(ang)
    c.rectangle(-8, -900, 16, 900); rgb(c, INK); c.fill()
    c.move_to(-78, -900); c.line_to(82, -900); c.line_to(42, -1050); c.line_to(-38, -1050); c.close_path()
    on = t < 6.4 or t >= 8.2
    rgb(c, (1, 0.9, 0.55) if on else (0.5, 0.48, 0.4)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.restore()

def tangle(c, a, b, t):
    """messy tangled cable between two hands"""
    rnd = random.Random(5)
    c.move_to(*a)
    for i in range(1, 7):
        u = i / 7
        x = lerp(a[0], b[0], u) + rnd.uniform(-60, 60) + math.sin(t * 6 + i) * 8
        y = lerp(a[1], b[1], u) + rnd.uniform(-70, 70)
        c.line_to(x, y)
    c.line_to(*b); rgb(c, (0.15, 0.15, 0.18)); c.set_line_width(7); c.stroke()

def blackout(c, t, zi, ri, z, cx, cy):
    if not (6.4 <= t < 8.2): return
    a = 0.95 if t >= 6.5 else 0.95 * seg(t, 6.4, 6.5)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.02, 0.02, 0.05, a); c.fill()
    # only eyes and dying phone screens in the dark
    c.save(); S14.world(c, z, cx, cy)
    for info, ph in ((zi, zi["handR"]), (ri, ri["handL"])):
        hx, hy = info["head"]
        blink = int(t * 3 + hx) % 5 == 0
        for dx in (-22, 22):
            if blink: c.move_to(hx + dx - 14, hy); c.line_to(hx + dx + 14, hy); rgb(c, WHITE); c.set_line_width(5); c.stroke()
            else:
                c.arc(hx + dx, hy - 4, 15, 0, 6.28); rgb(c, WHITE); c.fill(); c.arc(hx + dx + 3, hy - 2, 6, 0, 6.28); rgb(c, INK); c.fill()
        if t < 7.3:
            g = cairo.RadialGradient(ph[0], ph[1] - 30, 10, ph[0], ph[1] - 30, 160); g.add_color_stop_rgba(0, 0.5, 0.8, 1, 0.5); g.add_color_stop_rgba(1, 0.5, 0.8, 1, 0)
            c.arc(ph[0], ph[1] - 30, 160, 0, 6.28); c.set_source(g); c.fill()
            S13.big_phone(c, ph[0], ph[1] - 30, 0, (0.5, 0.8, 1.0))
    c.restore()

def flash(c, t):
    k = seg(t, 13.5, 13.9)
    if 0 < k < 1: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, (1 - k) * 0.95); c.fill()

def polaroid(c, t, snap):
    if t < 13.6: return
    k = back_out(seg(t, 13.6, 14.0), 1.5)
    c.save(); c.translate(W / 2, 1180); c.rotate(0.06); c.scale(max(0.05, k), max(0.05, k))
    rounded(c, -330, -330, 660, 760, 16); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    c.save(); c.rectangle(-290, -290, 580, 580); c.clip(); c.translate(-290, -290); c.scale(580 / W, 580 / W); c.translate(0, -(H - W) / 2)
    c.set_source_surface(snap, 0, 0); c.paint(); c.restore()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52)
    s_ = "my boys ❤"; s_ = "my boys <3"
    e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing, 370); rgb(c, INK); c.show_text(s_)
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.80, (0.78, 880, 1000), (0.8, 880, 1000)),
    (2.80, 3.80, (0.8, 900, 1080), (0.85, 880, 1080)),
    (3.80, 5.00, (1.3, 880, 1050), (1.4, 880, 1060)),
    (5.00, 6.40, (0.85, 820, 900), (0.88, 840, 880)),
    (6.40, 8.20, (1.1, 700, 1000), (1.15, 700, 1000)),
    (8.20, 9.00, (1.0, 400, 1050), (1.0, 380, 1050)),
    (9.00, 10.40, (0.9, 440, 1000), (0.95, 400, 1000)),
    (10.40, 12.60, (1.15, 420, 1080), (1.2, 430, 1080)),
    (12.60, 15.00, (1.05, 440, 1080), (1.05, 440, 1080)),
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
    for w_, amp in ((3.8, 18), (5.0, 10), (6.4, 20), (10.2, 22)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def scene(c, t, z, cx, cy):
    c.save(); S14.world(c, z, cx, cy)
    S13.room(c, t)
    lamp(c, t)
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); d = rex_dive(t)
    if d: rp["x"], rp["rot"] = d[0], d[2]; ri = rex.draw(c, rp, d[1], t)
    else: ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); d = zig_dive(t)
    if d: zp["x"], zp["rot"] = d[0], d[2]; zi = zig.draw(c, zp, d[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    hz, hr = zi["handR"], ri["handL"]
    S13.big_phone(c, hz[0] + 8, hz[1] - 30, 0.15, (0.08, 0.08, 0.1) if 7.3 <= t else (0.5, 0.8, 1.0))
    S13.big_phone(c, hr[0] - 8, hr[1] - 30, -0.15, (0.08, 0.08, 0.1) if 7.3 <= t else (0.95, 0.6, 0.3))
    if 3.8 <= t < 5.0:
        S13.cable(c, (hz[0], hz[1] + 10), (OUT[0] - 6, OUT[1] + 20), 10); S13.cable(c, (hr[0], hr[1] + 10), (OUT[0] + 6, OUT[1] + 20), 10)
        if int(t * 12) % 2: S13.sparks.__wrapped__(c, t, OUT) if hasattr(S13.sparks, "__wrapped__") else None
    if t >= 5.0: tangle(c, (hz[0], hz[1] + 10), (hr[0], hr[1] + 10), t)
    if 5.2 <= t < 6.4:   # cable snags the lamp
        tangle(c, (hr[0], hr[1] + 10), (LAMPX + 300 * seg(t, 5.6, 6.4), FLOOR - 500 + 300 * seg(t, 5.6, 6.4)), t)
    # MIA's power bank + her phone
    if t >= 8.2:
        hm = mi["handR"]
        if t < 12.6: S13.powerbank(c, hm[0] + 10, hm[1] - 10)
        else:
            S13.big_phone(c, hm[0] + 6, hm[1] - 30, -0.2, (1, 1, 1) if 13.5 <= t < 13.7 else (0.5, 0.8, 1.0))
            S13.powerbank(c, hm[0] - 40, FLOOR - 560 + 200)
    # cat on top of the heap (callback)
    if t >= 11.2:
        k = seg(t, 11.2, 11.7); S14.cat(c, lerp(1300, 560, k), FLOOR - 150 - math.sin(k * math.pi) * 200 if k < 1 else FLOOR - 150, -1, t, k < 1, False)
    # battery bubbles
    if 1.6 <= t < 6.4:
        for info, pct in ((zi, 1), (ri, 1)):
            hd = info["head"]; S13.battery(c, hd[0], hd[1] - 230, pct, t, 0.7)
    if 12.0 <= t < 13.5:
        hd = mi["head"]; S13.battery(c, hd[0], hd[1] - 230, min(100, 40 + 60 * seg(t, 12.0, 12.6)), t, 0.7, charging=True)
    if 2.0 <= t < 2.8: S14.lightning(c, (zi["head"][0] + 50, zi["head"][1]), (ri["head"][0] - 50, ri["head"][1]), t)
    if 2.8 <= t < 3.8:
        S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 5); S14.speedlines(c, ri["hip"][0], ri["hip"][1], 1, 5)
    if 9.0 <= t < 10.2: S14.speedlines(c, zi["hip"][0], zi["hip"][1], 1, 5)
    if 10.2 <= t < 11.6:
        S10.stars(c, t, (zi["head"][0], zi["head"][1] - 110), 10.2); S10.stars(c, t, (ri["head"][0], ri["head"][1] - 110), 10.2)
    if 8.3 <= t < 9.2: S4.heart_burst(c, t, (zi["head"][0], zi["head"][1] - 80), 8.3, 6)
    S14.dust(c, t, 880, 3.8); S14.dust(c, t, 560, 10.2); S14.dust(c, t, 1500, 6.4)
    c.restore()
    return zi, ri

_snap = None
def frame(c, t):
    global _snap
    if t < 1.6:
        if t < 1.2: ts = 9.35 + t * 0.4; z, cx, cy = 0.8, 400, 950
        else: ts = 10.0 - (t - 1.2) / 0.4 * 8.4; z, cx, cy = 0.85, 520, 950
        zi, ri = scene(c, ts, z, cx, cy)
        if t >= 1.2:
            c.rectangle(0, 0, W, H); c.set_source_rgba(0.1, 0.12, 0.2, 0.35); c.fill()
            c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.5)
            for i in range(0, H, 34): c.move_to(0, i + (t * 900) % 34); c.line_to(W, i + (t * 900) % 34); c.stroke()
            S14.banner(c, t, "10 SECONDS EARLIER…", 1.2, 1.6)
    else:
        s = shot_at(t); z, cx, cy = cam(t, s); dx, dy = shake(t)
        z_, cx_, cy_ = z, cx + dx / z, cy + dy / z
        zi, ri = scene(c, t, z_, cx_, cy_)
        blackout(c, t, zi, ri, z_, cx_, cy_)
        flash(c, t)
        if t >= 13.6:
            if _snap is None:
                _snap = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); scene(cairo.Context(_snap), 13.5, 1.6, 520, 1250)
            polaroid(c, t, _snap)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Both at 1%.", "Only ONE outlet."], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e9b_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
