"""ZIG ep9: 'When your phone is at 1%' — living room. 1080x1920 @30, 22 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import scene10 as S10

W, H, FPS = 1080, 1920, 30
DUR = 22.0
FLOOR = 1500
OUT = (880, FLOOR - 110)       # wall outlet
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
RED = (0.92, 0.2, 0.2); GRN = (0.3, 0.82, 0.35)
def K(t, **d): return (t, d)
SIT = dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lean=-8, lift=-80)

# ---------------- set ----------------
def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.78, 0.86, 0.95)); c.fill()
    for x in range(-1200, 2400, 120):
        c.rectangle(x, -2000, 60, 2000 + FLOOR); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
    c.rectangle(-3000, FLOOR - 60, 9000, 60); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # picture frame
    rounded(c, 130, FLOOR - 1150, 300, 220, 8); rgb(c, (0.98, 0.95, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.move_to(150, FLOOR - 950); c.line_to(250, FLOOR - 1060); c.line_to(320, FLOOR - 990); c.line_to(360, FLOOR - 1030); c.line_to(410, FLOOR - 950)
    rgb(c, (0.4, 0.7, 0.45)); c.fill()
    # sofa (left)
    rounded(c, -240, FLOOR - 470, 620, 230, 40); rgb(c, (0.95, 0.5, 0.35)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, -280, FLOOR - 280, 700, 200, 40); rgb(c, (0.98, 0.58, 0.42)); c.fill_preserve(); rgb(c, INK); c.stroke()
    for lx in (-220, 360):
        c.rectangle(lx, FLOOR - 80, 30, 80); rgb(c, INK); c.fill()
    # floor lamp right
    c.rectangle(1180, FLOOR - 900, 16, 900); rgb(c, INK); c.fill()
    c.move_to(1110, FLOOR - 900); c.line_to(1270, FLOOR - 900); c.line_to(1230, FLOOR - 1050); c.line_to(1150, FLOOR - 1050); c.close_path()
    rgb(c, (1, 0.9, 0.55)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    # outlet
    ox, oy = OUT
    zap = 13.3 <= t < 14.2
    rounded(c, ox - 34, oy - 50, 68, 100, 10); rgb(c, WHITE if not t >= 13.3 else (0.5, 0.5, 0.5)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    for dy in (-20, 22):
        c.rectangle(ox - 12, oy + dy - 8, 6, 16); c.rectangle(ox + 6, oy + dy - 8, 6, 16); rgb(c, INK); c.fill()
    # floor
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.72, 0.56, 0.44)); c.fill()
    rounded(c, 380, FLOOR + 20, 700, 120, 40); rgb(c, (0.55, 0.7, 0.85)); c.fill()

def battery(c, x, y, pct, t, s=1.0, charging=False, dead=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rounded(c, -110, -60, 230, 120, 24); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(9); c.stroke()
    rounded(c, 122, -24, 20, 48, 6); rgb(c, INK); c.fill()
    col = RED if pct <= 5 else (YEL if pct < 40 else GRN)
    blink = pct <= 5 and not charging and (int(t * 4) % 2 == 0)
    w = max(10, 206 * pct / 100)
    if not blink and not dead:
        rounded(c, -98, -48, w, 96, 14); rgb(c, col); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(62)
    txt = "0%" if dead else f"{int(round(pct))}%"
    e = c.text_extents(txt); c.move_to(5 - e.width / 2 - e.x_bearing, 22); rgb(c, INK); c.show_text(txt)
    if charging:
        c.move_to(-160, -50); c.line_to(-185, 5); c.line_to(-162, 5); c.line_to(-178, 60); c.line_to(-135, -10); c.line_to(-158, -10); c.close_path()
        rgb(c, YEL); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.restore()

def big_phone(c, x, y, ang, screen=(0.5, 0.8, 1.0)):
    c.save(); c.translate(x, y); c.rotate(ang)
    rounded(c, -26, -46, 52, 92, 10); rgb(c, (0.12, 0.12, 0.16)); c.fill()
    rounded(c, -20, -38, 40, 74, 5); rgb(c, screen); c.fill(); c.restore()

def cable(c, a, b, sag=60, col=(0.15, 0.15, 0.18)):
    mx = (a[0] + b[0]) / 2; my = max(a[1], b[1]) + sag
    c.move_to(*a); c.curve_to(mx, my, mx, my, *b); rgb(c, col); c.set_line_width(7); c.stroke()

def powerbank(c, x, y):
    rounded(c, x - 40, y - 26, 80, 52, 10); rgb(c, YEL); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.move_to(x - 8, y - 16); c.line_to(x - 18, y + 2); c.line_to(x - 4, y + 2); c.line_to(x - 12, y + 18); c.line_to(x + 14, y - 4); c.line_to(x, y - 4); c.close_path()
    rgb(c, INK); c.fill()

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=300, face=1, eyes="wide", esc=1.35, mouth="gape", mopen=0.9, curl="excl", curl_t=0.0, lookY=0.6),
    K(1.3, x=300, esc=1.2),
    K(2.4, x=760),
    K(2.7, eyes="happy", esc=1.0, mouth="big", mopen=0, curl="spiral", lookY=0.4, **SIT),
    K(4.6, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=4.6, lookY=0, look=0.6),
    K(5.6, eyes="open", esc=1.0, mouth="flat", lid=0.35, curl="droop", curl_t=5.6, look=0.3, lookY=0.5),
    K(6.4, eyes="squeeze", mouth="gape", mopen=0.7, lid=0, curl="droop"),
    K(7.0, eyes="squeeze", mouth="gape"),
    K(8.6, eyes="open", mouth="o", mopen=0.3, look=-0.6),
    K(9.4, eyes="happy", mouth="big", blush=0.8, curl="heart", curl_t=9.4, look=-0.6),
    K(10.6, eyes="happy", mouth="big", lookY=0.5, look=0),
    K(12.4, eyes="happy", mouth="big", curl="spiral", curl_t=12.4, blush=0.3),
    K(13.3, eyes="wide", esc=1.25, mouth="o", look=0.7, lookY=0),
    K(14.4, eyes="smug", esc=1.0, mouth="smug", lid=0.3),
    K(15.4, face=-1, eyes="happy", mouth="big", lid=0, blush=0.8, curl="heart", curl_t=15.6, look=0),
]
def zig_pose(t):
    p = pose_at(ZK, t)
    if t < 1.3:
        p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"; p["bob"] = math.sin(t * 40) * 3   # trembling, phone in face
    elif t < 2.4:   # sprint
        walk(p, (t - 1.3) * 22, 34); p["lean"] = 20; p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"
    elif t < 2.7:   # slide-sit
        p["rot"] = 0; p["aRs"], p["aRe"], p["handR"] = 70, -40, "grab"
    else:
        p.update({k: v for k, v in SIT.items() if k != "lean"})
        p["aRs"], p["aRe"], p["handR"] = 75, -45, "grab"      # phone held out to the short cable
        p["aLs"], p["aLe"] = 30, -10
    if 6.4 <= t < 8.6:   # dramatic faint backwards when phone dies
        k = ease_out(seg(t, 6.9, 7.4)); p["rot"] = -78 * k; p["aLs"], p["aLe"] = -150, -10; p["handL"] = "open"
    if 8.6 <= t < 9.4:
        k = back_out(seg(t, 8.6, 9.1)); p["rot"] = -78 * (1 - k)
    if 9.4 <= t < 10.6:   # reaches up to MIA's power bank
        p["aLs"], p["aLe"], p["handL"] = 160, -10, "grab"
    if 10.6 <= t: p["aLs"], p["aLe"], p["handL"] = 60, -60, "grab"
    if 15.4 <= t: p["bob"] = -abs(math.sin(t * 6)) * 6
    return p
def zig_pct(t):
    if t < 2.7: return 1
    if t < 4.9: return 2
    if t < 6.4: return 1
    if t < 10.6: return 0
    return min(100, lerp(0, 100, ease_out(seg(t, 10.7, 12.3))))

# ---------------- MIA ----------------
MK = [
    K(0.0, x=-500, face=1, eyes="open", mouth="smile"),
    K(8.0, x=-500, eyes="wide", esc=1.15, mouth="o"),
    K(9.0, x=500, esc=1.0, eyes="happy", mouth="big"),
    K(15.4, x=500, curl="heart", curl_t=15.6, blush=0.7),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 8.0 <= t < 9.0: walk(p, (t - 8.0) * 11, 22)
    if 9.0 <= t < 10.6: p["aRs"], p["aRe"], p["handR"] = 75, -10, "grab"   # holds out power bank
    if 15.4 <= t: p.update(SIT); p["x"] = 560; p["face"] = 1
    return p

# ---------------- REX ----------------
RK = [
    K(0.0, x=1700, face=-1, eyes="smug", mouth="smug", lid=0.3),
    K(4.0, x=1700),
    K(4.9, x=1020),
    K(5.2, eyes="smug", mouth="smug"),
    K(5.6, x=1010, lean=-8),
    K(6.0, eyes="happy", mouth="smile", lid=0.4, lookY=0.4),
    K(13.3, eyes="wide", esc=1.4, mouth="gape", mopen=0.9, lid=0, lookY=0),
    K(14.2, eyes="squeeze", esc=1.0, mouth="o", mopen=0.5),
    K(15.0, eyes="open", mouth="flat", mopen=0, lid=0.5),
]
def rex_pose(t):
    p = pose_at(RK, t)
    if 4.0 <= t < 4.9: walk(p, (t - 4.0) * 9, 20, swagger=0.6)
    if 4.9 <= t < 5.6:   # yanks ZIG's plug and plugs his own
        p["aLs"], p["aLe"], p["handL"] = rex.arm_ik(p, FLOOR, "L", (OUT[0] + 6, OUT[1])) + ("grab",)
    if t >= 5.6:
        p["lLh"], p["lRh"], p["lLk"], p["lRk"] = 10, -14, 0, 0     # leaning on the wall, ankles crossed
        p["aLs"], p["aLe"], p["handL"] = 40, -100, "grab"
        p["aRs"], p["aRe"], p["handR"] = -30, -60, "relax"
    if 13.3 <= t < 14.2:   # electrified
        p["rot"] = math.sin(t * 60) * 6; p["aRs"], p["aRe"], p["handR"] = -160, -10, "open"
    return p
def rex_soot(t): return t >= 13.75

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.30, (2.4, 330, 760), (2.6, 330, 750)),
    (1.30, 2.70, (1.05, 560, 1060), (1.1, 620, 1060)),
    (2.70, 4.20, (1.7, 800, 1120), (1.8, 810, 1120)),
    (4.20, 5.60, (1.2, 860, 1080), (1.25, 880, 1080)),
    (5.60, 6.40, (2.3, 790, 980), (2.45, 790, 975)),
    (6.40, 8.00, (1.4, 720, 1100), (1.5, 720, 1100)),
    (8.00, 10.60, (1.0, 560, 1060), (1.05, 580, 1060)),
    (10.60, 12.40, (2.0, 760, 980), (2.2, 760, 970)),
    (12.40, 13.30, (1.35, 930, 960), (1.42, 940, 960)),
    (13.30, 15.40, (1.5, 960, 940), (1.6, 970, 930)),
    (15.40, 18.60, (1.05, 740, 1090), (1.1, 740, 1090)),
    (18.60, 22.0, (0.9, 560, 1120), (0.9, 560, 1120)),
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
    for w_, amp in ((0.0, 8), (5.25, 8), (6.9, 8), (13.3, 22)):
        k = seg(t, w_, w_ + 0.45)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def shadow(c, x):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
def speedlines(c, x, y):
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(6)
    for i in range(6):
        yy = y - 280 + i * 70; c.move_to(x - 160, yy); c.line_to(x - 420 - (i % 3) * 60, yy); c.stroke()
def sparks(c, t, pos):
    if not (13.3 <= t < 14.3): return
    rnd = random.Random(int(t * 20))
    c.set_line_width(6)
    for i in range(10):
        a = rnd.random() * 6.28; r = rnd.uniform(40, 160)
        c.move_to(pos[0], pos[1]); c.line_to(pos[0] + math.cos(a) * r * 0.5 + rnd.uniform(-20, 20), pos[1] + math.sin(a) * r * 0.5)
        c.line_to(pos[0] + math.cos(a) * r, pos[1] + math.sin(a) * r); rgb(c, YEL); c.stroke()
    if t < 13.75:
        c.arc(pos[0], pos[1], 90 * seg(t, 13.3, 13.5), 0, 6.28); c.set_source_rgba(1, 1, 0.6, 0.8); c.fill()
def smoke(c, t, pos):
    if t < 13.75: return
    for i in range(4):
        k = ((t - 13.75) * 0.6 + i * 0.25) % 1
        c.arc(pos[0] + math.sin(k * 6 + i) * 20, pos[1] - 80 - k * 220, 26 + k * 30, 0, 6.28); c.set_source_rgba(0.35, 0.35, 0.38, 0.6 * (1 - k)); c.fill()
def soot(c, head):
    c.arc(head[0], head[1], 100, 0, 6.28); c.set_source_rgba(0.12, 0.12, 0.14, 0.75); c.fill()
    for dx in (-34, 34):
        c.arc(head[0] + dx, head[1] - 6, 16, 0, 6.28); rgb(c, WHITE); c.fill()
        c.arc(head[0] + dx, head[1] - 6, 6, 0, 6.28); rgb(c, INK); c.fill()

def frame_one(c, t):
    s = shot_at(t)
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    c.save(); world(c, z, cx, cy)
    room(c, t)
    mp = mia_pose(t); shadow(c, mp["x"]); mi = mia.draw(c, mp, FLOOR, t)
    rp = rex_pose(t); shadow(c, rp["x"]); ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    # ZIG phone + cable / power bank
    hz = zi["handR"]
    zscreen = (0.08, 0.08, 0.1) if 6.4 <= t < 10.6 else (0.5, 0.8, 1.0)
    big_phone(c, hz[0] + 8, hz[1] - 30, 0.15 * (1 if zp["face"] > 0 else -1), zscreen)
    if 2.7 <= t < 5.25: cable(c, (hz[0] + 8, hz[1] + 10), (OUT[0], OUT[1] + 20), 10)
    if 5.25 <= t < 5.9:   # pulled plug flops down
        k = seg(t, 5.25, 5.9); cable(c, (hz[0] + 8, hz[1] + 10), (lerp(OUT[0], hz[0] + 60, k), lerp(OUT[1] + 20, FLOOR - 10, k)), 40)
    if t >= 5.9 and t < 10.6: cable(c, (hz[0] + 8, hz[1] + 10), (hz[0] + 70, FLOOR - 6), 20)
    if 9.0 <= t < 10.6:
        hm = mi["handR"] if t < 10.0 else zi["handL"]; powerbank(c, hm[0] + 10, hm[1] - 10)
    if t >= 10.6:
        hl = zi["handL"] if t < 15.4 else (lerp(zi["hip"][0], mi["hip"][0], 0.5), FLOOR - 40)
        pb = (hl[0] + 10, hl[1] - 10); powerbank(c, *pb); cable(c, (hz[0] + 8, hz[1] + 10), pb, 50)
        if t >= 15.4:   # MIA's phone charges from the same power bank
            hm = mi["handR"]; big_phone(c, hm[0] + 8, hm[1] - 30, 0.15); cable(c, (hm[0] + 8, hm[1] + 10), pb, 50)
    # REX phone + cable
    if t >= 4.0:
        hr = ri["handL"]
        big_phone(c, hr[0] - 8, hr[1] - 30, -0.15, (0.08, 0.08, 0.1) if t >= 13.3 else (0.95, 0.6, 0.3))
        if t >= 5.3: cable(c, (hr[0] - 8, hr[1] + 10), (OUT[0], OUT[1] + 20), 10, (0.25, 0.25, 0.25) if t < 13.3 else (0.1, 0.1, 0.1))
    sparks(c, t, OUT)
    if rex_soot(t): soot(c, ri["head"]); smoke(c, t, ri["head"])
    if 2.25 <= t < 2.6: S4.dust(c, t, zp["x"], 2.25, 2.6) if hasattr(S4, "dust") else None
    if 1.3 <= t < 2.4: speedlines(c, zp["x"], FLOOR - 300)
    if 9.4 <= t < 10.6: S4.heart_burst(c, t, (zp["x"], FLOOR - 560), 9.4, 7)
    if 15.4 <= t < 16.8: S4.heart_burst(c, t, ((zp["x"] + mp["x"]) / 2, FLOOR - 500), 15.4, 10)
    # battery bubble over ZIG / REX
    if t < 12.4 or 15.4 <= t < 18.6:
        hd = zi["head"]; bx, by = (hd[0], hd[1] - 230) if t >= 1.3 else (hd[0] + 10, hd[1] - 210)
        battery(c, bx, by, zig_pct(t), t, 0.75 if t >= 1.3 else 0.7, charging=(2.7 <= t < 4.9) or (10.6 <= t < 12.4), dead=(6.4 <= t < 10.6))
        if t >= 12.4 and t < 13.0: pass
    if 12.4 <= t < 15.4:
        hd = ri["head"]; battery(c, hd[0], hd[1] - 230, 1 if t < 13.3 else 0, t, 0.7, charging=t < 13.3, dead=t >= 13.3)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When your phone", "is at 1%"], y0=130)

def frame(c, t): frame_one(c, t)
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e9_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
