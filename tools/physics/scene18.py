"""ZIG ep12: 'Can ZIG find the CAT?' — hide and seek. The cat hides ON ZIG's head the whole time.
LEK & DJUR 3.0. 1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene10 as S10
import scene13 as S13
import scene14 as S14
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S13.FLOOR
SOFA_TOP = (120, FLOOR - 470)
zig = Char("zig", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)

def spin_angle(t):
    """ZIG's spin 8.4–10.0, accelerating."""
    if t < 8.4: return 0.0
    u = min(t, 10.0) - 8.4
    return 3.0 * u + 9.0 * u * u

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=300, face=-1, eyes="squeeze", mouth="smile"),
    K(2.8, eyes="wide", esc=1.2, mouth="big", curl="excl", curl_t=2.8),
    K(3.2, eyes="open", esc=1.0, mouth="o"),
    K(3.9, eyes="squeeze", mouth="gape", mopen=0.5),
    K(4.6, eyes="smug", mouth="flat", lid=0.4),
    K(5.6, eyes="wide", lid=0, mouth="o"),
    K(7.4, eyes="wide", esc=1.2, mouth="o", curl="spiral"),
    K(8.4, eyes="spiral" if False else "wide", esc=1.3, mouth="gape", mopen=0.7),
    K(10.0, eyes="squeeze", esc=1.0, mouth="o", curl="droop", curl_t=10.0),
    K(11.6, eyes="wide", esc=1.4, mouth="gape", mopen=0.8, curl="excl", curl_t=11.6),
    K(12.9, eyes="squeeze", esc=1.0, mouth="o", mopen=0.4, curl="droop", curl_t=12.9),
]
def zig_x(t):
    if t < 4.6: return 300
    if t < 5.4: return lerp(300, 980, smooth(seg(t, 4.6, 5.4)))
    if t < 7.4: return 980
    if t < 8.4: return lerp(980, 760, smooth(seg(t, 7.4, 8.2)))
    if t < 10.0: return 760
    if t < 10.6: return lerp(760, 1000, seg(t, 10.0, 10.6)) + math.sin(t * 20) * 20
    return 1000
def zig_air(t):
    if 12.2 <= t < 12.9:   # dive into the sofa
        k = seg(t, 12.2, 12.9); return lerp(920, 260, k), FLOOR - 200 - math.sin(k * math.pi) * 320, -68 * smooth(seg(t, 12.2, 12.5)), -1
    return None
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = zig_x(t)
    p["face"] = -1 if t < 2.8 else 1
    if t < 2.8:   # counting, hands over eyes
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 150, -140, 150, -140; p["lean"] = 6
    if 2.8 <= t < 3.0: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 160, 0, 160, 0
    if 3.0 <= t < 3.8: p["face"] = -1; p["lean"] = 55 * math.sin(seg(t, 3.0, 3.8) * math.pi); p.update(dict(lLk=-30, lRk=-30))
    if 3.8 <= t < 4.6:   # yanks the cushions
        p["face"] = -1; k = seg(t, 3.8, 4.1); p["aLs"], p["aLe"], p["aRs"], p["aRe"] = lerp(40, 160, k), -10, lerp(40, 150, k), -10; p["lean"] = -10
    if 4.6 <= t < 5.4: walk(p, t * 20, 30); p["lean"] = 14
    if 5.4 <= t < 6.6:   # peeks inside the lamp shade
        p["aRs"], p["aRe"], p["handR"] = 170, -10, "grab"; p["lean"] = 8
    if 6.6 <= t < 7.4: p["face"] = 1; p["aLs"], p["aLe"] = 40, -20
    if 7.4 <= t < 8.4: p["face"] = 1 if t > 7.8 else -1; walk(p, t * 18, 20) if t < 8.2 else None
    if 8.4 <= t < 10.0:
        a = spin_angle(t); p["face"] = 1 if math.cos(a) >= 0 else -1; p["view"] = "side" if abs(math.cos(a)) > 0.35 else "front"
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 95, 0, 95, 0
    if 10.0 <= t < 10.6: p["rot"] = math.sin(t * 14) * 14; walk(p, t * 14, 24)
    if 10.6 <= t < 12.2:
        p.update(SIT); p["x"] = 980; p["rot"] = -16; p["lean"] = -8; p["face"] = -1
        if t >= 11.6: p.update(dict(lift=0, lLh=3, lRh=-3, lLk=0, lRk=0)); p["rot"] = 0; p["x"] = lerp(980, 920, seg(t, 11.6, 12.2)); p["lean"] = 20
    if 12.2 <= t < 12.9: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if t >= 12.9: p.update(SIT); p["x"] = 260; p["rot"] = -80; p["lean"] = 0; p["face"] = -1
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1700, face=-1, eyes="smug", mouth="flat", lid=0.3),
    K(6.4, x=1700),
    K(7.2, x=1180),
    K(7.3, eyes="wide", esc=1.3, mouth="gape", mopen=0.7, lid=0),
    K(7.8, eyes="happy", esc=1.0, mouth="big"),
    K(10.6, eyes="squeeze", mouth="o", mopen=0.5),
    K(13.2, eyes="wide", esc=1.3, mouth="gape", mopen=0.6),
]
def rex_pose(t):
    p = pose_at(RK, t); p["face"] = -1
    if 6.4 <= t < 7.2: walk(p, t * 14 + 1, 26)
    if 7.4 <= t < 10.6:   # points and laughs, bending
        p["aLs"], p["aLe"], p["handL"] = 150, -10, "point"; p["lean"] = 10 + math.sin(t * 18) * 6
        if t >= 8.6: p["lean"] = 30 + math.sin(t * 22) * 8; p["aRs"], p["aRe"] = 40, -100
    if t >= 10.6: p.update(SIT); p["x"] = 1150; p["rot"] = 18; p["lean"] = -10
    return p

# ---------------- cat ----------------
def cat_state(t, zi, ri):
    """returns (x, y, face, running, mode) mode: draw normally / hidden"""
    hx, hy = zi["head"]
    if t < 2.3: return (SOFA_TOP[0], SOFA_TOP[1], 1, False, "sofa")
    if t < 2.8:
        k = seg(t, 2.3, 2.8); return (lerp(SOFA_TOP[0], hx, k), lerp(SOFA_TOP[1], hy - 60, k) - math.sin(k * math.pi) * 220, 1, False, "jump")
    if t < 10.6:
        f = 1 if zi["face"] >= 0 else -1
        if 8.4 <= t < 10.0:
            a = spin_angle(t); return (hx - math.sin(a) * 50, hy - 64, 1 if math.sin(a) < 0 else -1, False, "head")
        if 7.6 <= t < 8.4: return (hx - f * 70, hy - 40, f, False, "head")     # ducks behind his head
        return (hx, hy - 64, f, False, "head")
    if t < 11.2:
        k = seg(t, 10.6, 11.2); return (lerp(hx, SOFA_TOP[0] + 60, k), lerp(hy - 60, SOFA_TOP[1], k) - math.sin(k * math.pi) * 200, -1, False, "jump")
    if t < 12.6: return (SOFA_TOP[0] + 60, SOFA_TOP[1], -1, False, "sofa")
    if t < 13.2: return (0, 0, 1, False, "gone")
    rx, ry = ri["head"]
    return (rx, ry - 70, -1, False, "head")

def draw_cat(c, t, zi, ri):
    x, y, f, run, mode = cat_state(t, zi, ri)
    if mode == "gone": return
    c.save(); c.translate(x, y); s = 0.8 if mode == "head" else 1.0; c.scale(s, s); c.translate(-x, -y)
    S14.cat(c, x, y, f, t, run, False)
    if mode == "head" and 4.8 <= t < 5.6:   # waves at the camera
        k = math.sin(t * 16)
        c.move_to(x + f * 40, y - 70); c.line_to(x + f * 70 + k * 12, y - 140); rgb(c, INK); c.set_line_width(8); c.stroke()
    if mode == "head" and 13.2 <= t:   # wink
        c.move_to(x - 60, y - 75); c.line_to(x - 46, y - 75); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.restore()

def cushion(c, x, y, ang, col=(0.98, 0.58, 0.42)):
    c.save(); c.translate(x, y); c.rotate(ang)
    rounded(c, -110, -45, 220, 90, 30); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke(); c.restore()
def cushions(c, t):
    if t < 3.9: return
    for i, (vx, vy, sp) in enumerate(((-520, -900, 6), (700, -1100, -8))):
        u = min(t, 5.0) - 3.9
        x = 160 + i * 120 + vx * u; y = FLOOR - 300 + vy * u + 1500 * u * u
        y = min(y, FLOOR - 40)
        cushion(c, x, y, sp * u if y < FLOOR - 40 else 0.2 * (1 - 2 * i))

def lamp_shade_lift(c, t):
    """ZIG lifts the floor-lamp shade (drawn over room lamp)."""
    if not (5.4 <= t < 6.6): return
    k = math.sin(seg(t, 5.4, 6.6) * math.pi)
    c.rectangle(1100, FLOOR - 1070, 190, 180); rgb(c, (0.78, 0.86, 0.95)); c.fill()   # cover original
    y = FLOOR - 900 - 160 * k
    c.move_to(1110, y); c.line_to(1270, y); c.line_to(1230, y - 150); c.line_to(1150, y - 150); c.close_path()
    rgb(c, (1, 0.9, 0.55)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.arc(1188, FLOOR - 900, 26, 0, 6.28); rgb(c, (1, 1, 0.8)); c.fill()

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.80, (0.95, 300, 1040), (1.0, 300, 1030)),
    (2.80, 4.60, (0.9, 380, 1060), (0.92, 360, 1060)),
    (4.60, 6.60, (0.85, 760, 1000), (0.9, 980, 980)),
    (6.60, 8.40, (0.78, 1020, 1060), (0.8, 980, 1060)),
    (8.40, 10.00, (0.92, 800, 1000), (1.05, 780, 980)),
    (10.00, 11.60, (0.85, 950, 1100), (0.9, 980, 1100)),
    (11.60, 13.20, (0.8, 600, 1080), (0.8, 560, 1080)),
    (13.20, 15.00, (0.72, 720, 1040), (0.75, 720, 1030)),
    (15.00, 99.0, (0.75, 720, 1040), (0.75, 720, 1040)),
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
    for w_, amp in ((2.8, 8), (3.9, 16), (7.3, 8), (10.6, 26), (12.9, 22), (13.2, 10)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    if 8.8 <= t < 10.0: sh += 6 * seg(t, 8.8, 10.0)
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def scene(c, t, z, cx, cy):
    c.save(); S14.world(c, z, cx, cy)
    S13.room(c, 0)
    lamp_shade_lift(c, t)
    rp = rex_pose(t); ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); d = zig_air(t)
    if d: zp["x"], zp["rot"], zp["face"] = d[0], d[2], d[3]; zi = zig.draw(c, zp, d[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    zi["face"] = zp["face"]
    draw_cat(c, t, zi, ri)
    cushions(c, t)
    hx, hy = zi["head"]
    for i, (t0, s) in enumerate(((1.6, "1…"), (2.0, "2…"), (2.4, "3!"))):
        zfx.bubble(c, hx + 60, hy - 200, s, t, t0, t0 + 0.4, 70)
    zfx.bubble(c, hx + 40, hy - 230, "READY OR NOT!", t, 2.8, 3.4, 60)
    zfx.bubble(c, hx - 60, hy - 230, "?", t, 3.4, 3.8, 80)
    zfx.bubble(c, hx, hy - 240, "?", t, 6.0, 6.6, 80)
    rx, ry = ri["head"]
    zfx.bubble(c, rx - 40, ry - 220, "HAHAHA!", t, 7.4, 8.4, 58)
    zfx.bubble(c, rx - 40, ry - 220, "IT'S ON YOUR HEAD!", t, 8.4, 9.6, 48)
    zfx.bubble(c, hx, hy - 230, "?!", t, 7.8, 8.4, 70)
    zfx.bubble(c, hx + 60, hy - 220, "THERE!", t, 11.6, 12.2, 60)
    if 8.4 <= t < 10.0:   # spin cyclone lines
        for i in range(6):
            a = spin_angle(t) * 1.3 + i
            c.save(); c.translate(hx, hy + 160); c.scale(1, 0.35)
            c.arc(0, 0, 180 + i * 18, a, a + 1.4); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(6); c.stroke(); c.restore()
    if 4.6 <= t < 5.4: S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1, 4)
    if 12.2 <= t < 12.9: S14.speedlines(c, zi["hip"][0], zi["hip"][1], 1, 5)
    if 10.6 <= t < 12.0:
        S10.stars(c, t, (hx, hy - 110), 10.6); S10.stars(c, t, (rx, ry - 110), 10.6)
    if 12.9 <= t < 14.2: S10.stars(c, t, (hx, hy - 60), 12.9)
    zfx.puff(c, SOFA_TOP[0] + 60, SOFA_TOP[1] - 60, t, 12.6)
    zfx.puff(c, rx, ry - 120, t, 13.2, 90)
    S14.dust(c, t, 1050, 10.6); S14.dust(c, t, 260, 12.9)
    c.restore()
    return zi, ri

def frame(c, t):
    if t < 1.6:   # FLASH-FORWARD: ZIG spinning like a tornado with the cat riding his head
        if t < 1.2: ts = 9.0 + t * 0.35; z, cx, cy = 1.0 + t * 0.06, 820, 980
        else: ts = 9.42 - (t - 1.2) / 0.4 * 7.8; z, cx, cy = 0.95, 600, 1020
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
    if t < STORY: zfx.scoreboard(c, t, 13.8, "ZIG", "CAT", 0, 1)
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Can ZIG find", "the CAT? 🐱"] if False else ["Hide and seek.", "Can ZIG find the CAT?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e12_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
