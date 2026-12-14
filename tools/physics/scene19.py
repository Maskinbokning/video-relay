"""ZIG ep13: 'The parrot ruined EVERYTHING' — frisbee in the street; PICKLES the parrot mimics a whistle and a car horn,
steals the frisbee and FREEZES ZIG & REX mid-air with a referee whistle. LEK & DJUR 3.0. 1080x1920 @30, 17.5 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene9 as S9
import scene10 as S10
import scene14 as S14
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S9.FLOOR; POLE = S10.POLE
PERCH = (POLE - 230, FLOOR - 1205)
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)
FREEZE = (8.6, 9.4)

def arc_pt(a, b, k, h):
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k) - math.sin(k * math.pi) * h)

# ---------------- parrot ----------------
def parrot_state(t):
    """(x, y, face, flying, beak_open)"""
    beak = 0.0
    for t0 in (3.0, 4.2, 8.6, 13.2):
        if t0 <= t < t0 + 0.5: beak = 1.0
    if t < 4.6: return (PERCH[0], PERCH[1], -1, False, beak)
    if t < 5.3:
        k = ease_out(seg(t, 4.6, 5.3)); return (lerp(PERCH[0], 820, k), lerp(PERCH[1], FLOOR - 820, k), -1, True, beak)
    if t < 7.6:   # flies a loop low over the street, they chase
        u = seg(t, 5.3, 7.6); a = u * math.pi * 1.6
        return (650 + math.cos(a) * 330, FLOOR - 700 - math.sin(a * 2) * 120, -1 if math.sin(a) > 0 else 1, True, beak)
    if t < 8.4:
        k = seg(t, 7.6, 8.4); return (lerp(650 + math.cos(math.pi * 1.6) * 330, 1000, k), lerp(FLOOR - 700, FLOOR - 1000, k), -1, True, beak)
    if t < 9.8: return (1000, FLOOR - 1000 + math.sin(t * 4) * 20, -1, True, beak)     # hovering referee
    if t < 10.3:
        k = seg(t, 9.8, 10.3); return (lerp(1000, 650, k), lerp(FLOOR - 1000, FLOOR - 40, k), -1, True, beak)
    if t < 10.9:
        k = seg(t, 10.3, 10.9); return (lerp(650, 400, k), lerp(FLOOR - 40, FLOOR - 420, k), -1, True, beak)
    if t < 11.6: return (370, FLOOR - 440, 1, False, beak)      # on MIA's shoulder
    if t < 12.4:
        k = seg(t, 11.6, 12.4); return (lerp(370, 860, k), FLOOR - 440 - math.sin(k * math.pi) * 300, 1, True, beak)
    if t < 13.1:
        k = seg(t, 12.4, 13.1); return (lerp(860, 370, k), FLOOR - 440 - math.sin(k * math.pi) * 150, -1, True, beak)
    return (370, FLOOR - 440, 1, False, beak)

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=250, face=1, eyes="happy", mouth="big"),
    K(3.0, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=3.0),
    K(3.4, eyes="squeeze", esc=1.0, mouth="gape", mopen=0.6),
    K(3.8, eyes="smug", mouth="flat", lid=0.4, curl="spiral"),
    K(4.6, eyes="wide", lid=0, esc=1.3, mouth="gape", mopen=0.7),
    K(5.4, eyes="wide", esc=1.2, mouth="gape", mopen=0.6),
    K(8.0, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(8.7, eyes="wide", esc=1.5, mouth="o", mopen=0.3, curl="excl", curl_t=8.7),
    K(9.7, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5, curl="droop", curl_t=9.7),
    K(12.4, eyes="wide", esc=1.2, mouth="o"),
    K(13.3, eyes="squeeze", esc=1.0, mouth="flat", curl="droop", curl_t=13.3),
]
def zig_x(t):
    if t < 5.4: return 250
    if t < 6.4: return lerp(250, 150, seg(t, 5.4, 6.4))
    if t < 7.6: return lerp(150, 400, seg(t, 6.4, 7.6))
    if t < 8.0: return 400
    return 400
def zig_air(t):
    if 6.7 <= t < 7.3:
        k = seg(t, 6.7, 7.3); return zig_x(t), FLOOR - math.sin(k * math.pi) * 300, 0
    if 8.0 <= t < 8.6:
        k = seg(t, 8.0, 8.6); return lerp(400, 520, k), FLOOR - math.sin(k * math.pi * 0.55) * 420, 50 * smooth(seg(t, 8.0, 8.3))
    if 8.6 <= t < 9.4: return 520 + math.sin(t * 40) * 3 * seg(t, 8.9, 9.4), FLOOR - math.sin(math.pi * 0.55) * 420, 50
    if 9.4 <= t < 9.7:
        k = ease_in(seg(t, 9.4, 9.7)); return 520, lerp(FLOOR - math.sin(math.pi * 0.55) * 420, FLOOR, k), lerp(50, 80, k)
    return None
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = zig_x(t); p["face"] = 1
    if 1.4 <= t < 1.7: p["aRs"], p["aRe"] = lerp(-60, 120, seg(t, 1.4, 1.7)), -10     # throw
    if 2.6 <= t < 3.4: p["aRs"], p["aRe"], p["handR"] = 120, -30, "open"
    if 3.0 <= t < 3.4: p.update(dict(aLs=0, aLe=0, aRs=0, aRe=0)); p["lean"] = 0          # frozen at attention by the whistle
    if 3.4 <= t < 3.8: p["lean"] = -25 * math.sin(seg(t, 3.4, 3.8) * math.pi); p["rot"] = -8 * math.sin(seg(t, 3.4, 3.8) * math.pi)
    if 3.8 <= t < 4.3: k = seg(t, 3.8, 4.1); p["aRs"], p["aRe"] = lerp(-80, 140, k), -10; p["lean"] = lerp(-10, 18, k)
    if 4.6 <= t < 5.4: p["aRs"], p["aRe"], p["handR"] = 160, 0, "point"
    if 5.4 <= t < 6.4: p["face"] = -1; walk(p, t * 22, 32); p["lean"] = 18
    if 6.4 <= t < 7.6: walk(p, t * 22, 32); p["lean"] = 18
    if 6.7 <= t < 7.3: p["aRs"], p["aRe"], p["aLs"], p["aLe"] = 170, 0, 160, 0; p["handR"] = "open"
    if 8.0 <= t < 9.7: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if 8.6 <= t < 9.4: p["look"] = math.sin(t * 6) * 0.8; p["sweat"] = 1
    if t >= 9.7: p.update(SIT); p["x"] = 520; p["rot"] = 20; p["lean"] = -10
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1050, face=-1, eyes="smug", mouth="smile", lid=0.3),
    K(2.4, eyes="happy", lid=0, mouth="big"),
    K(4.2, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(4.9, eyes="wide", esc=1.2, mouth="gape", mopen=0.6),
    K(8.0, eyes="wide", esc=1.4, mouth="gape", mopen=0.9),
    K(9.7, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(12.4, eyes="wide", esc=1.2, mouth="o"),
    K(13.3, eyes="squeeze", esc=1.0, mouth="flat"),
]
def rex_x(t):
    if t < 5.4: return 1050
    if t < 6.4: return lerp(1050, 900, seg(t, 5.4, 6.4))
    if t < 7.6: return lerp(900, 880, seg(t, 6.4, 7.6))
    return 880
def rex_air(t):
    if 4.25 <= t < 4.85:   # jumps in panic at the HONK
        k = seg(t, 4.25, 4.85); return 1050, FLOOR - math.sin(k * math.pi) * 260, 0
    if 6.8 <= t < 7.4:
        k = seg(t, 6.8, 7.4); return rex_x(t), FLOOR - math.sin(k * math.pi) * 280, 0
    if 8.05 <= t < 8.6:
        k = seg(t, 8.05, 8.6); return lerp(880, 760, k), FLOOR - math.sin(k * math.pi * 0.55) * 330, -55 * smooth(seg(t, 8.05, 8.35))
    if 8.6 <= t < 9.4: return 760 + math.sin(t * 44) * 3 * seg(t, 8.9, 9.4), FLOOR - math.sin(math.pi * 0.55) * 330, -55
    if 9.4 <= t < 9.7:
        k = ease_in(seg(t, 9.4, 9.7)); return 760, lerp(FLOOR - math.sin(math.pi * 0.55) * 330, FLOOR, k), lerp(-55, -80, k)
    return None
def rex_pose(t):
    p = pose_at(RK, t); p["x"] = rex_x(t); p["face"] = -1
    if 2.2 <= t < 2.7: p["aLs"], p["aLe"], p["handL"] = 120, -30, "open"
    if 2.6 <= t < 2.9: p["aLs"], p["aLe"] = lerp(-60, 120, seg(t, 2.6, 2.9)), -10
    if 4.25 <= t < 4.85: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 170, 0; p.update(dict(lLk=-50, lRk=-50))
    if 5.4 <= t < 7.6: walk(p, t * 22 + 1, 32); p["lean"] = 18
    if 6.8 <= t < 7.4: p["aLs"], p["aLe"] = 170, 0; p["handL"] = "open"
    if 8.05 <= t < 9.7: p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0; p["handL"] = p["handR"] = "open"
    if 8.6 <= t < 9.4: p["sweat"] = 1
    if t >= 9.7: p.update(SIT); p["x"] = 740; p["rot"] = -20; p["lean"] = -10
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-500, face=1, eyes="happy", mouth="smile"),
    K(9.8, x=-500),
    K(10.8, x=300),
    K(11.0, eyes="happy", mouth="big"),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 9.8 <= t < 10.8: walk(p, t * 10, 18)
    if 10.8 <= t < 11.4: p["aRs"], p["aRe"], p["handR"] = 120, -40, "grab"
    if 11.4 <= t < 11.7: p["aRs"], p["aRe"] = lerp(-60, 130, seg(t, 11.4, 11.7)), -10
    if 13.0 <= t: p["aRs"], p["aRe"], p["handR"] = 120, -40, "grab"
    return p

# ---------------- frisbee ----------------
def frisbee_state(t, zi, ri, mi, par):
    hz, hr = zi["handR"], ri["handL"]
    if t < 1.6: return (hz[0] + 20, hz[1] - 10, 0)
    if t < 2.4:
        k = seg(t, 1.6, 2.4); p = arc_pt((hz[0], hz[1]), (hr[0], hr[1]), k, 260); return (p[0], p[1], t * 20)
    if t < 2.85: return (hr[0] - 20, hr[1] - 10, 0)
    if t < 3.4:
        k = seg(t, 2.85, 3.4); p = arc_pt((1000, FLOOR - 520), (zi["head"][0] + 40, zi["head"][1]), k, 150); return (p[0], p[1], t * 20)
    if t < 3.8: return (zi["head"][0] + 30 - 200 * seg(t, 3.4, 3.8), zi["head"][1] + 100 * seg(t, 3.4, 3.8) ** 2 + 40, t * 6)
    if t < 4.1: return (hz[0] + 20, hz[1] - 10, 0)
    if t < 5.3:
        k = seg(t, 4.1, 5.3); p = arc_pt((hz[0], hz[1]), (820, FLOOR - 820), k, 300); return (p[0], p[1], t * 20)
    if t < 7.6: return (par[0], par[1] + 4, 0)
    if t < 8.0:
        k = ease_in(seg(t, 7.6, 8.0)); return (lerp(par[0], 640, k), lerp(par[1], FLOOR - 20, k), t * 10)
    if t < 9.8: return (640, FLOOR - 20, 0)
    if t < 10.9: return (par[0], par[1] + 4, 0)
    if t < 11.6: hm = mi["handR"]; return (hm[0] + 10, hm[1] - 10, 0)
    if t < 12.4:
        k = seg(t, 11.6, 12.4); p = arc_pt((mi["handR"][0], mi["handR"][1]), (860, FLOOR - 440), k, 300); return (p[0], p[1], t * 20)
    if t < 13.1: return (par[0], par[1] + 4, 0)
    hm = mi["handR"]; return (hm[0] + 10, hm[1] - 10, 0)

# ---------------- camera ----------------
SHOTS = [
    (1.60, 2.80, (0.78, 660, 1030), (0.8, 680, 1030)),
    (2.80, 3.80, (1.0, 450, 1060), (1.05, 380, 1060)),
    (3.80, 4.60, (0.8, 700, 980), (0.82, 760, 980)),
    (4.60, 5.40, (0.8, 820, 880), (0.82, 820, 860)),
    (5.40, 7.60, (0.75, 620, 960), (0.78, 620, 950)),
    (7.60, 8.60, (0.72, 660, 980), (0.72, 660, 970)),
    (8.60, 9.40, (0.7, 660, 950), (0.75, 660, 940)),
    (9.40, 11.00, (0.8, 560, 1060), (0.82, 520, 1060)),
    (11.00, 15.00, (0.75, 560, 1000), (0.78, 560, 1000)),
    (15.00, 99.0, (0.78, 560, 1020), (0.78, 560, 1020)),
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
    for w_, amp in ((3.0, 8), (3.4, 18), (4.2, 14), (8.6, 10), (9.7, 26), (13.3, 6)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def scene(c, t, z, cx, cy):
    c.save(); S14.world(c, z, cx, cy)
    S9.street(c, t if not (FREEZE[0] <= t < FREEZE[1]) else FREEZE[0])
    S10.lamppost(c, t)
    mp = mia_pose(t); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); d = rex_air(t)
    if d: rp["x"], rp["rot"] = d[0], d[2]; ri = rex.draw(c, rp, d[1], t)
    else: ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); d = zig_air(t)
    if d: zp["x"], zp["rot"] = d[0], d[2]; zi = zig.draw(c, zp, d[1], t)
    else: zi = zig.draw(c, zp, FLOOR, t)
    par = parrot_state(t)
    fx, fy, fa = frisbee_state(t, zi, ri, mi, par)
    zfx.frisbee(c, fx, fy, 0.15 * math.sin(fa) if fa else 0)
    zfx.parrot(c, par[0], par[1], par[2], t, par[3], par[4], s=1.9)
    # sound bubbles from PICKLES
    bx, by = par[0] + 40, par[1] - 230
    zfx.bubble(c, bx, by, "TWEET!", t, 3.0, 3.6, 60, YEL)
    zfx.bubble(c, bx, by, "HONK! HONK!", t, 4.2, 4.8, 56, YEL)
    zfx.bubble(c, bx, by, "TWEEEET!", t, 8.6, 9.4, 64, YEL)
    zfx.bubble(c, bx, by, "WAAAH 😭" if False else "WAAAH!", t, 13.2, 14.4, 58, YEL)
    zfx.bubble(c, zi["head"][0] + 20, zi["head"][1] - 220, "!?", t, 4.6, 5.2, 70)
    if 8.6 <= t < 9.4:   # time freeze: blue tint rings + pause sign
        c.restore(); c.save()
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.4, 0.6, 1.0, 0.12); c.fill()
        c.save(); c.translate(W / 2, 700); k = back_out(seg(t, 8.6, 8.8), 1.6); c.scale(max(0.05, k), max(0.05, k))
        for dx in (-40, 20):
            rounded(c, dx, -70, 34, 140, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.restore(); c.restore()
        c.save(); S14.world(c, z, cx, cy)
    if 2.0 <= t < 2.4: S14.speedlines(c, fx, fy, -1, 3)
    if 4.1 <= t < 4.6: S14.speedlines(c, fx, fy, -1, 3)
    if 5.4 <= t < 7.6: S14.speedlines(c, zi["hip"][0], zi["hip"][1], -1 if t < 6.4 else 1, 4); S14.speedlines(c, ri["hip"][0], ri["hip"][1], 1, 4)
    if 3.4 <= t < 4.4: S10.stars(c, t, (zi["head"][0], zi["head"][1] - 100), 3.4)
    if 9.7 <= t < 11.0:
        S10.stars(c, t, (zi["head"][0], zi["head"][1] - 110), 9.7); S10.stars(c, t, (ri["head"][0], ri["head"][1] - 110), 9.7)
    if 11.0 <= t < 12.0: S4.heart_burst(c, t, (mi["head"][0], mi["head"][1] - 90), 11.0, 5)
    if 13.0 <= t < 14.0: S4.heart_burst(c, t, (par[0], par[1] - 160), 13.0, 4)
    S14.dust(c, t, 640, 9.7)
    c.restore()

def frame(c, t):
    if t < 1.6:   # FLASH-FORWARD: both frozen mid-air by the parrot's whistle
        if t < 1.2: ts = 8.75 + t * 0.4; z, cx, cy = 0.7 + t * 0.04, 660, 950
        else: ts = 9.23 - (t - 1.2) / 0.4 * 7.6; z, cx, cy = 0.72, 660, 980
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
    if t < STORY: zfx.scoreboard(c, t, 13.8, "ZIG", "PICKLES", 0, 1)
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["The parrot", "ruined EVERYTHING"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e13_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
