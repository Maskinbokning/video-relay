"""ZIG ep7: 'ZIG vs REX: the ice cream' — street. 1080x1920 @30, 22 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene9 as S9

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FLOOR = S9.FLOOR
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
PINK = (1.0, 0.62, 0.75); MINT = (0.6, 0.92, 0.78); CHOC = (0.55, 0.33, 0.2)
def K(t, **d): return (t, d)

def scoop(c, x, y, col, r=30):
    c.arc(x, y, r, 0, 2 * math.pi); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
def cone(c, x, y, scoops, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(-30, -10); c.line_to(30, -10); c.line_to(0, 80); c.close_path()
    rgb(c, (0.92, 0.72, 0.42)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.set_line_width(2.5)
    for k in range(-2, 3):
        c.move_to(-25 + k * 6, -5); c.line_to(k * 10, 60); c.stroke()
    for i, col in enumerate(scoops):
        scoop(c, 0, -32 - i * 46, col)
    c.restore()

# ---------------- flying scoop ----------------
FLY0, FLY1 = 4.45, 7.0
def fly_pos(t, start, end):
    u = seg(t, FLY0, FLY1)
    x = lerp(start[0], end[0], u); y = lerp(start[1], end[1], u) - math.sin(u * math.pi) * 900
    return x, y

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=1500, face=-1, eyes="happy", mouth="big", curl="spiral", aLs=-60, aLe=-50, aRs=-60, aRe=-50, handL="grab", handR="grab"),
    K(2.4, x=1180),
    K(4.4, x=1000),
    K(4.45, eyes="wide", esc=1.35, mouth="gape", mopen=0.8, curl="excl", curl_t=4.45, lookY=-1, look=0.3),
    K(4.9, esc=1.0, aRs=-150, aRe=-10),
    K(5.3, x=1000),
    K(5.8, x=820),
    K(6.3, x=1060),
    K(6.85, x=880, lean=20),
    K(7.0, x=880, eyes="happy", mouth="big", lookY=0, look=0, curl="heart", curl_t=7.0, lean=0, aRs=-150, aRe=-10),
    K(7.5, eyes="smug", mouth="smug", lid=0.3, aRs=-60, aRe=-50),
    K(8.6, x=520, eyes="happy", mouth="smile", lid=0),
    K(8.9, aLs=-80, aLe=-20),
    K(9.4, aLs=-60, aLe=-50),
    K(11.2, x=520, face=1, look=0),
    K(11.6, x=520, look=0.5),
    K(12.05, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=12.05),
    K(12.4, esc=1.0, eyes="open", mouth="flat", lookY=0.6, look=0.4),
    K(13.2, curl="droop", curl_t=13.2, lid=0.4),
    K(14.6, face=-1, eyes="open", lid=0, lookY=0, look=0),
    K(15.2, eyes="happy", mouth="big", curl="heart", curl_t=15.2, blush=0.8),
    K(16.6, eyes="wide", esc=1.2, mouth="o", look=1),
    K(17.0, esc=1.0, eyes="happy", mouth="big"),
]
def zig_pose(t):
    p = pose_at(ZK, t)
    if t < 4.4: walk(p, t * 8, 18); p["aLs"], p["aLe"], p["aRs"], p["aRe"] = -60, -50, -60, -50
    if 4.45 <= t < 4.9: p["rot"] = math.sin((t - 4.45) * 30) * 6
    if 5.3 <= t < 6.85:
        walk(p, t * 14, 26); p["face"] = -1 if (t < 5.8 or t >= 6.3) else 1
        p["aRs"], p["aRe"] = -150, -10; p["aLs"], p["aLe"] = -60, -50; p["lookY"] = -1
        if t >= 6.3: p["face"] = -1
    if 7.5 <= t < 8.6: walk(p, (t - 7.5) * 9, 20); p["aLs"], p["aLe"], p["aRs"], p["aRe"] = -60, -50, -60, -50
    if 12.4 <= t < 14.6: p["aRs"], p["aRe"], p["handR"] = -60, -60, "grab"
    return p
def zig_cones(t):
    """returns (left cone scoops, right cone scoops) ZIG holds"""
    L = [MINT, CHOC]; R = [PINK, PINK]
    if t >= FLY0: R = [PINK]
    if t >= FLY1: R = [PINK, PINK]
    if t >= 8.9: R = None           # gave the pink one to MIA
    if t >= 12.05: L = []           # smashed into REX's face (empty cone)
    return L, R

# ---------------- MIA ----------------
MK = [
    K(0.0, x=300, face=1, eyes="open", mouth="smile"),
    K(1.4, eyes="happy", mouth="big"),
    K(4.45, eyes="wide", esc=1.2, mouth="o"),
    K(4.9, esc=1.0),
    K(7.0, eyes="happy", mouth="big"),
    K(8.9, curl="heart", curl_t=8.9, blush=0.7),
    K(12.05, eyes="wide", esc=1.2, mouth="o", curl="excl", curl_t=12.05),
    K(12.4, esc=1.0, eyes="open", mouth="flat"),
    K(14.2, x=300, eyes="open", mouth="smile"),
    K(14.6, x=380, face=1),
    K(15.2, eyes="happy", mouth="big", curl="heart", curl_t=15.2, blush=0.7),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 1.4 <= t < 4.4: S9.wave(p, t, "R", 13)
    if t >= 8.9: p["aRs"], p["aRe"], p["handR"] = -60, -60, "grab"
    if 14.2 <= t < 14.6: walk(p, (t - 14.2) * 9, 16)
    if 14.6 <= t < 16.6: p["aRs"], p["aRe"] = -85, -30
    return p

# ---------------- REX + skateboard ----------------
def rex_x(t):
    if t < 3.6: return 3000
    if t < 5.2: return lerp(2600, -700, seg(t, 3.6, 5.2))
    if t < 9.0: return -900
    if t < 11.6: return lerp(2600, 820, ease_out(seg(t, 9.0, 11.6)))
    if t < 12.05: return lerp(820, 1000, seg(t, 11.6, 12.05))
    return 1000
def rex_pose(t):
    p = dict(x=rex_x(t), face=-1 if t < 12.05 else 1, eyes="smug", mouth="smug", lid=0.3, lLh=20, lLk=-30, lRh=-25, lRk=-20,
             aLs=60, aLe=20, aRs=-60, aRe=-20, handL="open", handR="open", lean=8)
    if 4.2 < t < 4.7: p["eyes"] = "open"; p["mouth"] = "big"; p["lid"] = 0
    if 9.0 <= t < 10.6: p["eyes"] = "smug"; p["look"] = 0; p["aRs"] = -150 + math.sin(t * 10) * 15; p["handR"] = "open"
    if 10.6 <= t < 11.6:   # ollie
        k = seg(t, 10.6, 11.6); p["bob"] = -math.sin(k * math.pi) * 320; p["eyes"] = "happy"; p["mouth"] = "big"
        if t > 11.1: p["rot"] = (t - 11.1) * 220; p["eyes"] = "wide"; p["mouth"] = "gape"; p["mopen"] = 0.8; p["esc"] = 1.3
    if 11.6 <= t:
        p["rot"] = 0; p["bob"] = 0
        p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lean=-30, aLs=40, aLe=20, aRs=-40, aRe=-20, eyes="squeeze", mouth="flat"))
        if t > 12.6: p.update(dict(eyes="happy", mouth="big"))
        if 13.2 <= t < 14.4: p["mouth"] = "o"; p["mopen"] = 0.5 + 0.3 * math.sin(t * 20)
        if 16.9 <= t: p.update(dict(eyes="squeeze", mouth="o", mopen=0.6))
        if 17.4 <= t: p.update(dict(eyes="open", mouth="smile", lid=0.5))
        p["lift"] = -80
    return p
def board_pos(t):
    if t < 11.1:
        rp = rex_pose(t); return rp["x"], FLOOR - 18 + rp.get("bob", 0) * (1 if t < 10.6 else 1), 0
    if t < 16.9:   # board flies away up and comes back down at 16.9 on REX's head
        u = seg(t, 11.1, 16.9)
        x = lerp(820, 1020, u); y = FLOOR - 340 - math.sin(min(u * 1.2, 1) * math.pi) * 0 - (1 - u) * 300 - 1400 * math.sin(u * math.pi) ** 0.6 * (1 - u)
        if u > 0.75: y = lerp(FLOOR - 2400, FLOOR - 300, ease_in(seg(t, 16.3, 16.9)))
        return x, y, t * 6
    return 1020, FLOOR - 290 + 6 * math.sin(t * 10), 0.15
def board(c, x, y, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    rounded(c, -120, -18, 240, 22, 11); rgb(c, (0.85, 0.2, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    for wx in (-80, 80):
        c.arc(wx, 16, 14, 0, 2 * math.pi); rgb(c, (0.95, 0.9, 0.3)); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.40, (2.3, 1460, 760), (2.45, 1400, 750)),
    (1.40, 2.40, (0.85, 800, 1170), (0.87, 760, 1170)),
    (2.40, 4.35, (1.25, 1180, 1010), (1.3, 1050, 1000)),
    (4.35, 5.30, (0.75, 1000, 1000), (0.7, 1000, 900)),
    (5.30, 6.70, (0.85, 950, 1000), (0.85, 950, 1010)),
    (6.70, 7.50, (2.2, 880, 760), (2.4, 880, 750)),
    (7.50, 9.40, (0.95, 620, 1120), (1.0, 480, 1120)),
    (9.40, 11.20, (0.8, 1300, 1060), (0.75, 900, 1000)),
    (11.20, 12.50, (1.15, 660, 1060), (1.2, 660, 1060)),
    (12.50, 13.40, (2.0, 840, 1130), (2.15, 840, 1125)),
    (13.40, 14.40, (2.3, 520, 770), (2.4, 520, 765)),
    (14.40, 16.30, (1.2, 520, 1050), (1.3, 470, 1040)),
    (16.30, 18.60, (1.2, 720, 1110), (1.3, 760, 1110)),
    (18.60, 22.0, (0.85, 550, 1170), (0.85, 550, 1170)),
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
    for w_, amp in ((4.45, 10), (12.05, 16), (16.9, 12)):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def shadow(c, x):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
def splat(c, x, y, t, t0):
    k = seg(t, t0, t0 + 0.3)
    if k <= 0: return
    rnd = random.Random(7)
    for i in range(9):
        a = rnd.random() * 6.28; r = (30 + rnd.random() * 50) * k
        c.arc(x + math.cos(a) * r, y + math.sin(a) * r * 0.8, 18 + rnd.random() * 14, 0, 2 * math.pi); rgb(c, MINT if i % 2 else CHOC); c.fill()
    c.arc(x, y, 42 * k, 0, 2 * math.pi); rgb(c, MINT); c.fill()
def speedlines(c, x, y, t):
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(5)
    for i in range(6):
        yy = y - 300 + i * 70; c.move_to(x + 160, yy); c.line_to(x + 420 + (i % 3) * 60, yy); c.stroke()

def frame_one(c, t):
    s = shot_at(t)
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    c.save(); world(c, z, cx, cy)
    S9.street(c, t)
    mp = mia_pose(t); shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    zp = zig_pose(t); shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    # REX
    if 3.6 <= t < 5.2 or t >= 9.0:
        rp = rex_pose(t); shadow(c, rp["x"])
        bx, by, ba = board_pos(t)
        if t < 11.1: board(c, bx, by, ba)
        ri = rex.draw(c, rp, FLOOR - 40 if t < 11.6 else FLOOR, t)
        if (3.6 <= t < 5.2) or (9.0 <= t < 10.6): speedlines(c, rp["x"] - (0 if t < 9 else 560), FLOOR - 200, t) if t < 5.2 else None
        if t >= 12.05: splat(c, ri["head"][0] + 30, ri["head"][1] + 10, t, 12.05)
        if t >= 11.1: board(c, *board_pos(t))
    # cones
    L, R = zig_cones(t)
    hl, hr = zi["handL"], zi["handR"]
    if L is not None and t < 12.05: cone(c, hl[0], hl[1] - 10, L)
    if L is not None and t >= 12.05: cone(c, hr[0], hr[1] - 10, [])
    if R is not None: cone(c, hr[0], hr[1] - 10, R)
    if t >= 8.9:
        h = mi["handR"]; cone(c, h[0], h[1] - 10, [PINK, PINK] if t < 15.2 else [PINK])
    if FLY0 <= t < FLY1:
        start = (1000 - 60, FLOOR - 560); end = (880 - 100, FLOOR - 640)
        x, y = fly_pos(t, start, end); scoop(c, x, y, PINK, 32)
        if t < 5.0:
            for i in range(3): c.arc(x + 20 * i, y + 40 + i * 30, 6, 0, 6.28); rgb(c, PINK); c.fill()
    if 7.0 <= t < 7.6: S4.heart_burst(c, t, (hr[0], hr[1] - 120), 7.0, 6)
    if 15.2 <= t < 16.8: S4.heart_burst(c, t, ((zp["x"] + mp["x"]) / 2, FLOOR - 620), 15.2, 10)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When you finally buy", "ice cream for your crush"], y0=130)

SLOWMO = (6.55, 7.0)
def frame(c, t):
    frame_one(c, t)
render_png = lambda t, path: (lambda s: (frame(cairo.Context(s), t), s.write_to_png(path)))(cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H))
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e7_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
