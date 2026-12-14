"""Episode 2 v3: 'Push or Pull' — animation + storytelling pass. 1080x1920 @30fps, 20.7 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene3 as S3

W, H, FPS = 1080, 1920, 30
DUR = 20.7
FLOOR = S3.FLOOR
zig = Char("zig", 1.6); mia = Char("mia", 1.6)

def K(t, **d): return (t, d)

# ======================= set state =======================
def door_theta(t):
    th = 0.0
    for q, amp in ((4.05, 0.6), (4.3, 1.5), (6.6, 1.0), (6.9, 1.2), (7.2, 1.5), (8.95, 1.4), (10.86, 3.5), (18.25, 2.5)):
        k = seg(t, q, q + 0.3)
        if 0 < k < 1: th = math.sin(k * math.pi * 5) * amp * (1 - k)
    if 12.35 <= t < 13.4: th = 102 * smooth(seg(t, 12.35, 12.8))
    if 13.4 <= t < 15.2: th = 102 * (1 - smooth(seg(t, 13.4, 15.2)))
    return th

def auto_open(t):
    o = smooth(seg(t, 10.3, 10.6)) * (1 - smooth(seg(t, 11.1, 11.45)))
    o = max(o, smooth(seg(t, 14.75, 15.05)) * (1 - smooth(seg(t, 15.8, 16.2))))
    return o

S3.door_theta = door_theta; S3.auto_open = auto_open

# ======================= ZIG keys =======================
SIT = dict(view="front", hview=None, lLh=118, lLk=-92, lRh=118, lRk=-92, lift=-38, aLs=40, aLe=20, aRs=40, aRe=20)
ZK = [
    K(-0.3, x=-90, view="side", face=1, eyes="open", mouth="smile", curl="spiral", look=0.3),
    K(0.50, look=1),
    K(0.56, x=230),
    # the take
    K(0.62, eyes="wide", esc=1.75, hsq=0.32, mouth="gape", mopen=1.0, browY=1.6, curl="heart", curl_t=0.62, lean=-12, tilt=-8, aLs=60, aLe=40, aRs=-50, aRe=30, handL="open", handR="open"),
    K(0.90, esc=1.6, hsq=0.25),
    K(1.00, eyes="open", esc=1.0, hsq=-0.12, mouth="o", mopen=0.2, browY=0.6, lean=-2, tilt=0),
    K(1.08, hsq=0.0, tilt=10), K(1.16, tilt=-10), K(1.22, tilt=0),
    K(1.30, aLs=168, aLe=60, handL="relax", aRs=-8, aRe=-8, handR="relax", mouth="smile"),
    K(1.42, aLs=150, aLe=100, curl="spiral", curl_t=1.40),
    K(1.55, aLs=10, aLe=8, lean=-9, eyes="smug", mouth="smug", brow=0.2, browR=-0.8, browY=0),
    K(2.2, lean=-9, eyes="smug"),
    K(2.25, x=230),
    K(3.0, tilt=0), K(3.12, tilt=14, eyes="wink", handL="point", aLs=60, aLe=30), K(3.35, tilt=0, eyes="smug", handL="relax", aLs=10, aLe=8),
    K(3.80, x=585, lean=-5),
    # casual one-hand push, looking at Mia
    K(3.849, view="side"),
    K(3.85, view="back", hview="over", face=1, lean=0, tilt=0, aLs=8, aLe=6, aRs=60, aRe=75, handR="flat", lLh=4, lRh=4, lLk=0, lRk=0, eyes="smug", mouth="smug"),
    K(4.05, aRs=60, aRe=75),
    K(4.18, aRs=40, aRe=118, eyes="wide", esc=1.3, mouth="o", hsq=0.1),
    K(4.30, squash=0.12, hview="back", hsq=-0.2),
    K(4.45, squash=0, hsq=0, esc=1.0),
    # peel off, glance back
    K(5.35, view="back", hview="back", aLs=10, aLe=8, aRs=10, aRe=8, handR="relax", zs=1.0),
    K(5.55, zs=1.04, hview="over", eyes="open", mouth="grin", sweat=0.7, blush=0.4, look=1),
    K(5.95, zs=1.04),
    # two-hand push, legs scrambling
    K(6.45, zs=1.0, hview="back", aLs=100, aLe=62, aRs=100, aRe=62, handL="flat", handR="flat", sweat=1),
    K(7.5, aLs=100, aLe=62),
    # casual act (front view)
    K(7.549, view="back"),
    K(7.55, view="front", hview=None, aLs=-25, aLe=-70, aRs=-25, aRe=-70, handL="relax", handR="relax", lLh=-9, lLk=0, lRh=15, lRk=-6,
      eyes="smug", mouth="whistle", look=0.8, tilt=-7, sweat=0.4, blush=0, lookY=0),
    K(8.25, aRs=-25, aRe=-70, mouth="whistle"),
    K(8.40, aRs=30, aRe=-120, handR="fist", lookY=0.85, look=0.3, mouth="flat", tilt=0),
    K(8.75, aRs=-25, aRe=-70, lookY=0, look=0.9, mouth="smile", eyes="open"),
    K(8.9, bob=0), K(8.97, bob=-14, squash=-0.05), K(9.1, bob=0, squash=0), K(9.2, mouth="grin"),
    K(9.55, eyes="twitch", sweat=1, knot=0.0, blush=0.6, look=0.9, mouth="grin"),
    K(10.3, knot=1.0),
    # charge
    K(10.35, view="back", hview="back", knot=0, curl="spiral", curl_t=10.35, aLs=10, aLe=8, aRs=10, aRe=8, lLh=4, lRh=4, lLk=0, lRk=0, sweat=0.5, zs=1.0, lift=0),
    K(10.58, zs=1.13, squash=0.0),
    K(10.70, squash=0.16, aLs=-30, aLe=20, aRs=-30, aRe=20, lLk=-30, lRk=-30),
    K(10.86, zs=0.9, lift=70, squash=-0.12, aLs=150, aLe=10, aRs=150, aRe=10, lLh=30, lRh=30, lLk=0, lRk=0),
    K(10.87, flat=0.0, squash=0.18, lift=40),
    K(11.0, squash=0.18, lift=40, zs=0.9),
    K(11.2, zs=1.2, lift=140, rot=-14, squash=-0.05, aLs=120, aRs=120),
    K(11.3, zs=1.18, lift=-38, rot=0, squash=0.2, **{k: v for k, v in SIT.items() if k not in ("lift",)}),
    K(11.301, view="front", eyes="dizzy", mouth="wavy", curl="droop", curl_t=11.3),
    K(11.45, squash=0, zs=1.18),
    # realisation (low angle)
    K(11.6, eyes="open", lookY=-1, look=0, mouth="flat"),
    K(11.85, eyes="wide", esc=1.6, hsq=0.25, mouth="gape", mopen=0.6, curl="excl", curl_t=11.85, browY=1.4),
    K(12.1, esc=1.25, hsq=0.05),
    K(12.14, x=585),
    # stands, one-finger pull (side view, IK)
    K(12.15, view="side", face=1, hview=None, x=330, zs=1.0, lift=0, rot=0, lLh=3, lLk=0, lRh=-3, lRk=0, eyes="open", esc=1.0, hsq=0,
      mouth="flat", browY=0.3, handL="point", curl="excl", look=0.4, lookY=0, aRs=-8, aRe=-8),
    K(12.45, handL="relax"),
    K(12.6, eyes="open", lid=0.35, mouth="flat", look=0.8, browY=0),
    K(12.95, lid=0.0), K(13.05, lid=0.35),
    K(13.2, blush=0.9),
    # cool again + after-you
    K(13.35, curl="spiral", curl_t=13.35, eyes="smug", lid=0, mouth="smug", blush=0.4, browR=-0.8, aLs=-10, aLe=120, handL="relax", lean=-6),
    K(13.5, aLs=-10, aLe=120), K(13.6, aLs=-5, aLe=110), K(13.7, aLs=-10, aLe=120),
    K(13.85, aLs=75, aLe=8, handL="open", tilt=10, look=1, lean=6),
    K(14.75, aLs=75, aLe=8, eyes="smug"),
    K(14.9, eyes="wide", esc=1.35, mouth="o", mopen=0.3, browY=1, aLs=10, aLe=8, lean=0, tilt=0),
    K(15.3, esc=1.0, eyes="open", mouth="smile"),
    K(15.85, handL="relax"), K(16.05, propL="cup", handL="relax"),
    K(16.06, curl="heart", curl_t=16.06, eyes="heart", mouth="big", blush=1, esc=1.25, hsq=0.15),
    K(16.3, esc=1.0, hsq=0),
    K(17.3, eyes="heart"),
    K(17.34, x=330),
    # dreamy push into PULL door again
    K(17.35, x=560, view="side", aLs=55, aLe=60),
    K(17.75, x=585),
    K(17.799, view="side"),
    K(17.8, view="back", hview="over", face=1, aLs=60, aLe=75, aRs=8, aRe=6, handL="relax", eyes="heart", mouth="big", lean=0, tilt=0),
    K(18.15, aLs=60, aLe=75),
    K(18.25, aLs=40, aLe=118, squash=0.1, eyes="wide", mouth="o"),
    K(18.4, squash=0),
    # final stare
    K(18.549, view="back"),
    K(18.55, view="front", hview=None, eyes="open", lid=0.5, mouth="flat", look=0, lookY=0, coffee=1, blush=0, aLs=10, aLe=8, aRs=10, aRe=8,
      curl="heart", propL=None, esc=1.0, sweat=0),
    K(18.95, curl="spiral", curl_t=18.95),
    K(19.15, palm=0.0), K(19.75, palm=1.0),
    K(20.7, palm=1.0),
]

CUTS = [0.6, 1.65, 2.25, 3.85, 4.45, 5.35, 5.95, 6.45, 7.55, 9.55, 10.35, 11.45, 12.15, 12.55, 13.35, 14.15, 14.75, 16.35, 17.35, 18.55]

def zig_base(t):
    p = pose_at(ZK, t)
    if -0.3 <= t <= 0.56: walk(p, (t + 0.3) * 11.0, 24)
    if 2.25 <= t <= 3.8: walk(p, (t - 2.25) * 2 * math.pi, 27, swagger=1.0)
    if 6.45 <= t <= 7.5:   # running in place against the door
        ph = t * 30
        p["lLk"] = -70 * max(0, math.sin(ph)); p["lRk"] = -70 * max(0, -math.sin(ph))
        p["lLh"] = 10 + 14 * max(0, math.sin(ph)); p["lRh"] = 10 + 14 * max(0, -math.sin(ph))
        p["x"] = 585 + math.sin(t * 45) * 4; p["bob"] = -abs(math.sin(ph)) * 8
    if 15.0 <= t <= 16.3:
        pass
    if 16.3 <= t <= 17.35:  # dreamy sway + weak knees
        p["tilt"] = math.sin(t * 3.2) * 9; p["squash"] = 0.04 + 0.03 * math.sin(t * 9)
        p["lLk"] = -10 - 8 * math.sin(t * 4); p["lRk"] = -10 - 8 * math.sin(t * 4 + 1)
    if 17.35 <= t <= 17.75: walk(p, (t - 17.35) * 9, 18)
    if p.get("eyes") == "twitch": p["x"] = p.get("x", 585) + math.sin(t * 55) * 1.5
    return p

# ---------------- springs (secondary motion) ----------------
SR_ = 120
def _spring(target, freq, zeta, resets):
    n = len(target); y = target[0]; v = 0.0; out = [0.0] * n
    w = 2 * math.pi * freq; dt = 1 / SR_
    ri = 0
    for i in range(n):
        t = i / SR_
        while ri < len(resets) and t >= resets[ri]:
            y = target[i]; v = 0.0; ri += 1
        a = w * w * (target[i] - y) - 2 * zeta * w * v
        v += a * dt; y += v * dt; out[i] = y
    return out

def _build():
    n = int(DUR * SR_) + 4
    base = [zig_base(i / SR_) for i in range(n)]
    xs = [b.get("x", 0) for b in base]; tl = [b.get("tilt", 0) for b in base]
    acc = [0.0] * n
    for i in range(1, n - 1):
        acc[i] = max(-6000, min(6000, (xs[i + 1] - 2 * xs[i] + xs[i - 1]) * SR_ * SR_))
    resets = sorted(CUTS + [0.62, 4.3, 10.86, 11.3, 18.25])
    lean_t = [-a * 0.0016 for a in acc]
    lean_s = _spring(lean_t, 2.6, 0.45, resets)
    tilt_s = _spring(tl, 4.5, 0.42, resets)
    dt_ = [0.0] + [(tl[i] - tl[i - 1]) * SR_ for i in range(1, n)]
    curl_t = [max(-1.2, min(1.2, -d * 0.006 - a * 0.00025)) for d, a in zip(dt_, acc)]
    curl_s = _spring(curl_t, 2.2, 0.22, [])
    arms = {}
    for k in ("aLs", "aRs", "aLe", "aRe"):
        arms[k] = _spring([b.get(k, 0) for b in base], 5.0, 0.55, resets)
    return dict(lean=lean_s, tilt=tilt_s, curl=curl_s, arms=arms, n=n)

_SP = None
def zig_pose(t):
    global _SP
    if _SP is None: _SP = _build()
    p = zig_base(t)
    i = min(_SP["n"] - 2, max(0, int(t * SR_))); fr = clamp(t * SR_ - i)
    L = lambda arr: arr[i] * (1 - fr) + arr[i + 1] * fr
    if p.get("view", "side") == "side":
        p["lean"] = p.get("lean", 0) + max(-14, min(14, L(_SP["lean"])))
    p["tilt"] = L(_SP["tilt"])
    p["spin"] = L(_SP["curl"])
    for k in ("aLs", "aRs", "aLe", "aRe"): p[k] = L(_SP["arms"][k])
    # IK moments
    if 12.15 <= t < 12.5:
        tgt = S3.HANDLE if t < 12.35 else S3.door_handle_pos(t)
        p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", tgt)
    if 15.7 <= t < 16.06:
        k = smooth(seg(t, 15.7, 16.0))
        mp = mia_pose(t); hand = mia_hand(mp)
        a, e = zig.arm_ik(p, FLOOR, "L", hand)
        p["aLs"] = lerp(p["aLs"], a, k); p["aLe"] = lerp(p["aLe"], e, k)
    return p

# ======================= MIA =======================
MK = [
    K(0.0, x=1150, face=-1, view="side", eyes="open", look=0, lookY=0.7, mouth="smile", aLs=55, aLe=95, propL="phone", handL="relax", aRs=-6, aRe=-6),
    K(1.75, lookY=0.7), K(1.85, look=1, lookY=0, mouth="smile"), K(2.1, look=1, lookY=0), K(2.2, look=0, lookY=0.7),
    K(3.05, lookY=0.7), K(3.2, look=1, lookY=0, browY=0.3),
    K(4.3, eyes="wide", mouth="o", browY=1),
    K(4.7, eyes="open", mouth="smile", browY=0.2),
    K(6.0, aLs=55, aLe=95), K(6.2, aLs=20, aLe=30, browL=-0.8, browY=0.5, mouth="smug"),
    K(7.6, mouth="smile", browL=0),
    K(9.0, eyes="open"), K(9.1, eyes="happy", mouth="big"), K(9.5, eyes="open", mouth="smile"),
    K(10.0, aLs=20, aLe=30), K(10.2, aLs=4, aLe=4, propL=None, look=0.5),
    K(10.35, x=1150), K(10.95, x=905),
    # out with two coffees
    K(14.74, x=905, propL="cup", propR="cup", aLs=60, aLe=95, aRs=50, aRe=95, look=1, eyes="open", mouth="smile", lookY=0, face=-1),
    K(15.7, x=575),
    K(15.85, aLs=70, aLe=10),
    K(16.06, propL=None, aLs=10, aLe=8, eyes="happy", mouth="big", pom="heart"),
    K(16.5, eyes="wink", mouth="smug"),
    K(16.8, eyes="open", mouth="smile"),
    K(16.85, face=1),
    K(16.86, x=575), K(17.6, x=1300),
]

def mia_pose(t):
    p = pose_at(MK, t)
    if 10.35 <= t <= 10.95: walk(p, (t - 10.35) * 10, 22)
    if 14.9 <= t <= 15.7: walk(p, (t - 14.9) * 10, 22)
    if 16.86 <= t <= 17.6: walk(p, (t - 16.86) * 10, 22)
    if 9.1 <= t <= 9.5: p["bob"] = -abs(math.sin(t * 16)) * 5
    return p

def mia_hand(mp):
    sk = mia.skeleton({**DEFAULT, **mp})
    return mia.to_world({**DEFAULT, **mp}, FLOOR, sk["arms"]["L"][2])

def mia_outside(t): return not (10.95 < t < 14.85)

# ======================= effects =======================
def heart_burst(c, t, src, t0, n=10):
    k = seg(t, t0, t0 + 1.1)
    if not (0 < k < 1): return
    rnd = random.Random(int(t0 * 100))
    for i in range(n):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); sp = rnd.uniform(160, 330)
        x = src[0] + math.cos(a) * sp * k; y = src[1] - 40 + math.sin(a) * sp * k + 140 * k * k
        s_ = rnd.uniform(0.6, 1.1) * (1 - k * 0.6)
        c.save(); c.translate(x, y); c.scale(s_, s_)
        c.move_to(0, 14); c.curve_to(-26, -4, -14, -26, 0, -11); c.curve_to(14, -26, 26, -4, 0, 14); c.close_path()
        c.set_source_rgba(1, 0.3, 0.45, 1 - k * 0.5); c.fill_preserve(); c.set_source_rgba(0.1, 0.1, 0.12, 1 - k * 0.5); c.set_line_width(3); c.stroke()
        c.restore()

def splash(c, t, src, t0):
    k = seg(t, t0, t0 + 0.6)
    if not (0 < k < 1): return
    rnd = random.Random(7)
    for i in range(22):
        a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(120, 380)
        x = src[0] + math.cos(a) * sp * k; y = src[1] + math.sin(a) * sp * k + 600 * k * k
        r = rnd.uniform(6, 14) * (1 - k * 0.5)
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.42, 0.24, 0.12, 1 - k * 0.6); c.fill()

def dust(c, t, x, t0, t1):
    if not (t0 <= t <= t1): return
    rnd = random.Random(3)
    for i in range(10):
        st = t0 + i * (t1 - t0) / 10; a = seg(t, st, st + 0.4)
        if 0 < a < 1:
            sx = x + rnd.uniform(-60, 60) - a * 80 * (1 if i % 2 else -1)
            c.arc(sx, FLOOR - 4 - a * 30, 10 + a * 26, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.85, 0.78, 0.6 * (1 - a)); c.fill()

def birds(c, t, head, t0, t1):
    if not (t0 <= t <= t1): return
    for i in range(3):
        a = t * 5 + i * 2.09
        x = head[0] + math.cos(a) * 120; y = head[1] - 150 + math.sin(a) * 26
        c.save(); c.translate(x, y)
        for j in range(5):
            r = 15 if j % 2 == 0 else 7; an = -math.pi / 2 + j * 2 * math.pi / 5
        c.move_to(0, -15)
        for j in range(1, 10):
            r = 15 if j % 2 == 0 else 6.5; an = -math.pi / 2 + j * math.pi / 5; c.line_to(math.cos(an) * r, math.sin(an) * r)
        c.close_path(); c.set_source_rgb(1, 0.82, 0.15); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(3); c.stroke(); c.restore()

def notes(c, t, head):
    if not (7.6 <= t <= 8.35): return
    for i in range(3):
        st = 7.6 + i * 0.22; a = seg(t, st, st + 0.6)
        if 0 < a < 1:
            x = head[0] + 110 + a * 60 + i * 10; y = head[1] - 30 - a * 120
            c.set_source_rgba(0.1, 0.1, 0.12, 1 - a)
            c.save(); c.translate(x, y); c.scale(1.2, 1); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.fill()
            c.set_line_width(5); c.move_to(x + 11, y); c.line_to(x + 11, y - 40); c.line_to(x + 28, y - 30); c.stroke()

def impact(c, t, at, pos, col=(1, 1, 1)):
    k = seg(t, at, at + 0.25)
    if 0 < k < 1:
        c.set_source_rgba(*col, 1 - k); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(8):
            an = i * math.pi / 4 + 0.2; r0 = 30 + k * 60; r1 = r0 + 40
            c.move_to(pos[0] + math.cos(an) * r0, pos[1] + math.sin(an) * r0); c.line_to(pos[0] + math.cos(an) * r1, pos[1] + math.sin(an) * r1); c.stroke()

def leaf(c, t):
    if not (14.15 <= t <= 15.0): return
    k = seg(t, 14.15, 15.0)
    x = lerp(1430, 1060, k) + math.sin(t * 5) * 30; y = lerp(900, 1250, k) + math.sin(t * 7) * 20
    c.save(); c.translate(x, y); c.rotate(t * 4)
    c.move_to(0, -18); c.curve_to(14, -6, 14, 10, 0, 18); c.curve_to(-14, 10, -14, -6, 0, -18)
    c.set_source_rgb(0.9, 0.5, 0.15); c.fill(); c.restore()

# ======================= camera =======================
# (t0, t1, kind, start(z,cx,cy), end(z,cx,cy), dof, ease)
SHOTS = [
    (0.00, 0.60, "street", (1.0, 600, 1090), (1.05, 560, 1085), 0, "lin"),
    (0.60, 1.65, "street", (1.25, 330, 1000), (2.3, 270, 860), 0.8, "crash"),
    (1.65, 2.25, "street", (2.15, 1150, 920), (2.3, 1150, 915), 0.8, "io"),
    (2.25, 3.85, "track", (1.5, 0, 1035), (1.5, 0, 1035), 0, "lin"),
    (3.85, 4.45, "street", (1.55, 640, 990), (2.0, 600, 920), 0.3, "in"),
    (4.45, 5.35, "inside1", None, None, 0, ""),
    (5.35, 5.95, "street", (1.75, 600, 960), (1.85, 600, 950), 0.5, "io"),
    (5.95, 6.45, "street", (2.2, 1150, 915), (2.35, 1150, 910), 0.8, "io"),
    (6.45, 7.55, "street", (1.35, 660, 1040), (1.5, 640, 1030), 0, "io"),
    (7.55, 9.55, "street", (1.25, 760, 1050), (1.35, 730, 1045), 0, "io"),
    (9.55, 10.35, "street", (2.4, 590, 850), (2.65, 590, 840), 0.9, "io"),
    (10.35, 11.45, "street", (1.1, 640, 1060), (1.2, 610, 1090), 0, "io"),
    (11.45, 12.15, "dolly", (1.6, 590, 1180), (2.6, 590, 1220), 0.6, "io"),
    (12.15, 12.55, "street", (2.9, 470, 1080), (3.05, 480, 1080), 0.3, "io"),
    (12.55, 13.35, "street", (1.35, 520, 1060), (1.25, 540, 1060), 0, "io"),
    (13.35, 14.15, "street", (1.8, 400, 950), (1.95, 410, 940), 0.6, "io"),
    (14.15, 14.75, "street", (2.0, 1310, 950), (2.05, 1310, 950), 0, "io"),
    (14.75, 16.35, "street", (1.3, 760, 1050), (1.6, 460, 990), 0, "io"),
    (16.35, 17.35, "street", (2.0, 460, 920), (2.15, 465, 915), 0.8, "io"),
    (17.35, 18.55, "street", (1.5, 600, 1010), (1.8, 600, 960), 0.3, "in"),
    (18.55, 20.70, "street", (2.4, 585, 860), (2.75, 585, 850), 0.9, "io"),
]

def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]

def cam(t, s):
    t0, t1, kind, a, b, dof, ease = s
    u = seg(t, t0, t1)
    if kind == "track":
        x = zig_pose(t)["x"] + 40
        return a[0], x, a[2]
    if ease == "crash": k = back_out(seg(t, t0, t0 + 0.16), 1.2)
    elif ease == "in": k = ease_in(u) * 0.5 + u * 0.5
    elif ease == "lin": k = u
    else: k = smooth(u)
    z = lerp(a[0], b[0], k); cx = lerp(a[1], b[1], k); cy = lerp(a[2], b[2], k)
    # gentle handheld drift
    cx += math.sin(t * 1.3) * 3 + math.sin(t * 2.9) * 1.5; cy += math.cos(t * 1.1) * 2.5
    return z, cx, cy

def shake(t):
    sh = 0
    for w_, amp in ((4.3, 16), (7.0, 5), (10.86, 22), (11.3, 14), (18.25, 14)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

# ======================= layers =======================
def blur_surface(src, amount):
    if amount <= 0.01: return src
    w, h = src.get_width(), src.get_height()
    f = 1.0 / (1.0 + amount * 7)
    sw, sh_ = max(1, int(w * f)), max(1, int(h * f))
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh_); sc = cairo.Context(small)
    sc.scale(sw / w, sh_ / h); sc.set_source_surface(src, 0, 0); sc.get_source().set_filter(cairo.FILTER_GOOD); sc.paint()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); oc = cairo.Context(out)
    oc.scale(w / sw, h / sh_); oc.set_source_surface(small, 0, 0); oc.get_source().set_filter(cairo.FILTER_BILINEAR); oc.paint()
    return out

def world(c, z, cx, cy):
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def draw_bg(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    S3.interior(c, t)
    if not mia_outside(t): mia.draw(c, mia_pose(t), FLOOR - 40, t)
    S3.facade(c, t); S3.window_glass(c); S3.auto_door(c, t); S3.sidewalk(c, t); S3.pull_door(c, t)
    leaf(c, t)
    c.restore()

def draw_chars(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    zp = zig_pose(t); mp = mia_pose(t); mi = None
    if mia_outside(t):
        S3.shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    S3.shadow(c, zp["x"], 90 * zp.get("zs", 1), 0.22 if zp.get("lift", 0) < 30 else 0.1)
    if 6.45 <= t <= 7.5: dust(c, t, zp["x"], 6.45, 7.5)
    zi = zig.draw(c, zp, FLOOR, t)
    notes(c, t, zi["head"])
    impact(c, t, 4.3, (zi["head"][0], zi["head"][1] - 30))
    impact(c, t, 10.86, (zi["head"][0], zi["head"][1]))
    birds(c, t, zi["head"], 11.3, 11.6)
    heart_burst(c, t, zi["curl"], 0.62, 8)
    heart_burst(c, t, zi["curl"], 16.06, 14)
    splash(c, t, zi["handL"], 18.25)
    S3.sparkle_ring(c, t, zi["curl"], 11.85, (1, 0.6, 0.2))
    c.restore()
    return zi

def draw_fg(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy); S3.aframe(c); c.restore()
    S3.foreground(c, t, cx, cy, z)

def draw_inside(c, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.98, 0.62, 0.42); g.add_color_stop_rgb(0.45, 0.85, 0.55, 0.45); g.add_color_stop_rgb(0.62, 0.6, 0.55, 0.55); g.add_color_stop_rgb(1, 0.45, 0.42, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for x, h_, col in ((80, 700, (0.55, 0.35, 0.4)), (420, 860, (0.45, 0.3, 0.38)), (760, 620, (0.6, 0.4, 0.42))):
        c.rectangle(x, 1150 - h_, 300, h_); c.set_source_rgba(*col, 0.6); c.fill()
        for k in range(3):
            c.rectangle(x + 40 + k * 85, 1150 - h_ + 80, 50, 70); c.set_source_rgba(1, 0.85, 0.5, 0.5); c.fill()
    u = seg(t, 4.7, 5.3)
    squash_in = back_out(seg(t, 4.45, 4.6), 2.0)
    P = dict(view="front", x=540, eyes="squeeze", mouth="squish", flat=-0.3 * squash_in, aLs=150, aLe=-15, aRs=150, aRe=-15,
             handL="flat", handR="flat", curl="excl", curl_t=4.5, browY=0.7, brow=0.7, blink=False, hsq=-0.1 * squash_in)
    fy = 2290 + smooth(u) * 80
    zi = Char("zig", 3.3).draw(c, P, fy, t)
    hx, hy = zi["head"]
    c.save(); c.translate(hx, hy + 20); c.scale(1.45, 1); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.22); c.fill()
    if u > 0:
        c.rectangle(hx - 90, hy - 160, 180, smooth(u) * 80); c.set_source_rgba(1, 1, 1, 0.2); c.fill()
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.7, 0.85, 0.95, 0.16); c.fill()
    c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(60)
    c.move_to(150, H); c.line_to(700, 0); c.stroke(); c.set_line_width(20); c.move_to(330, H); c.line_to(880, 0); c.stroke()
    c.save(); c.translate(540, 1420); rounded(c, -150, -62, 300, 124, 14); c.set_source_rgb(0.97, 0.97, 0.97); c.fill_preserve()
    c.set_source_rgb(0.85, 0.15, 0.15); c.set_line_width(8); c.stroke()
    c.scale(-1, 1); c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(96)
    e = c.text_extents("PULL"); c.move_to(-e.width / 2 - e.x_bearing, 34); c.set_source_rgb(0.85, 0.12, 0.12); c.show_text("PULL"); c.restore()
    c.rectangle(0, 0, 70, H); c.rectangle(W - 70, 0, 70, H); c.set_source_rgb(0.1, 0.18, 0.2); c.fill()
    rounded(c, 60, 1640, 960, 46, 20); c.set_source_rgb(0.75, 0.75, 0.78); c.fill_preserve(); c.set_source_rgb(0.2, 0.2, 0.22); c.set_line_width(6); c.stroke()

_BG = {}
def frame_one(c, t):
    s = shot_at(t); kind = s[2]
    c.set_source_rgb(0, 0, 0); c.paint()
    if kind == "inside1":
        draw_inside(c, t)
    else:
        z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
        dof = s[5]
        zb = z
        if kind == "dolly":  # vertigo: character zooms in, background pulls away
            u = smooth(seg(t, s[0], s[1])); zb = z * lerp(1.0, 0.55, u)
        if "bg" not in _BG: _BG["bg"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        bg = _BG["bg"]; bc = cairo.Context(bg); bc.set_source_rgb(0, 0, 0); bc.paint()
        draw_bg(bc, t, zb, cx, cy + (z - zb) * 0)
        bg2 = blur_surface(bg, dof)
        c.set_source_surface(bg2, 0, 0); c.paint()
        draw_chars(c, t, z, cx, cy)
        if dof > 0.2:
            fgS = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fc = cairo.Context(fgS)
            draw_fg(fc, t, z, cx, cy); c.set_source_surface(blur_surface(fgS, dof * 1.2), 0, 0); c.paint()
        else:
            draw_fg(c, t, z, cx, cy)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.12, 0.04, 0.02, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    caption(c, t, ["When you push a PULL door", "in front of your crush"])

BLUR_WINDOWS = [(0.60, 0.72), (4.2, 4.35), (10.7, 11.3), (12.35, 12.6), (18.18, 18.32)]

def frame(c, t):
    if any(a <= t <= b for a, b in BLUR_WINDOWS):
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp)
        n = 3; c.set_source_rgb(0, 0, 0); c.paint()
        for i in range(n):
            frame_one(tc, t + i / (FPS * n)); c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(1.0 / (i + 1))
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/k_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
