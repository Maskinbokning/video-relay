"""ZIG ep6: 'When you try to look cool in front of your crush' — street. 1080x1920 @30, 22 s."""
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
POLE = 1185
WALLX = 1740
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
GREEN = (0.25, 0.78, 0.35)
def K(t, **d): return (t, d)

# ---------------- props ----------------
def lamppost(c, t):
    c.rectangle(POLE - 16, FLOOR - 1150, 32, 1150); rgb(c, (0.25, 0.27, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.move_to(POLE, FLOOR - 1150); c.curve_to(POLE, FLOOR - 1260, POLE - 200, FLOOR - 1260, POLE - 230, FLOOR - 1190)
    rgb(c, (0.25, 0.27, 0.32)); c.set_line_width(26); c.stroke()
    rounded(c, POLE - 290, FLOOR - 1205, 120, 50, 18); rgb(c, (1, 0.95, 0.7)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    rounded(c, POLE - 40, FLOOR - 40, 80, 40, 8); rgb(c, (0.25, 0.27, 0.32)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # wobble ring when ZIG falls
    k = seg(t, 6.55, 7.3)
    if 0 < k < 1:
        for i in range(3):
            c.arc(POLE, FLOOR - 600, 30 + k * 90 + i * 30, -0.6, 0.6); c.set_source_rgba(0, 0, 0, 0.5 * (1 - k)); c.set_line_width(5); c.stroke()

def paint_wall(c, t):
    # fresh green kiosk wall with WET PAINT sign
    c.rectangle(WALLX, FLOOR - 820, 520, 820); rgb(c, GREEN); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for y in range(int(FLOOR - 800), int(FLOOR), 70):
        c.move_to(WALLX, y); c.line_to(WALLX + 520, y); c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(4); c.stroke()
    # gloss
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(12)
    for k in range(3):
        c.move_to(WALLX + 60 + k * 140, FLOOR - 760); c.line_to(WALLX + 20 + k * 140, FLOOR - 640); c.stroke()
    c.rectangle(WALLX - 20, FLOOR - 860, 560, 50); rgb(c, (0.18, 0.55, 0.25)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # drips
    for k in range(6):
        x = WALLX + 40 + k * 85; L = 30 + (k * 37) % 50 + 10 * math.sin(t * 2 + k)
        c.move_to(x, FLOOR - 810); c.line_to(x, FLOOR - 810 + L); rgb(c, GREEN); c.set_line_width(10); c.stroke()
    # sign on a stick, in front of the wall's left corner
    sx = WALLX + 300
    c.rectangle(sx - 6, FLOOR - 470, 12, 470); rgb(c, (0.55, 0.4, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.save(); c.translate(sx, FLOOR - 520); c.rotate(-0.06)
    rounded(c, -150, -70, 300, 130, 14); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(50)
    for i, s_ in enumerate(("WET", "PAINT")):
        e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing, -16 + i * 58); rgb(c, (0.85, 0.1, 0.1)); c.show_text(s_)
    c.restore()

# ---------------- ZIG ----------------
ZK = [
    K(0.0, x=1560, face=-1, eyes="open", mouth="smile", curl="spiral", look=0.0),
    K(0.75, eyes="wide", esc=1.3, mouth="o", curl="excl", curl_t=0.75),
    K(1.05, esc=1.0, eyes="happy", mouth="big", curl="heart", curl_t=1.05, blush=0.7),
    K(1.6, x=1300),
    K(2.4, x=1300, eyes="open", mouth="smile", blush=0.3, curl="spiral", curl_t=2.4),
    K(2.55, aRs=170, aRe=60, handR="open", lookY=-0.8),
    K(3.0, aRs=-10, aRe=-8, handR="relax", lookY=0, eyes="smug", mouth="smug", lid=0.3),
    K(3.4, x=1075, lean=0),
    K(3.75, lean=-14, aRs=165, aRe=110, handR="relax", aLs=-25, aLe=-60, lLh=10, lRh=-16, lRk=-6, eyes="smug", mouth="smug", look=-1),
    K(4.55, lean=-14, mouth="smug", bob=0),
    K(4.65, mouth="o", mopen=0.6, bob=-8),
    K(4.85, mouth="smug", mopen=0, bob=0),
    K(5.05, mouth="o", mopen=0.6, bob=-8),
    K(5.25, mouth="flat", mopen=0, bob=0, eyes="open", lid=0.3),
    K(5.6, lean=-14, eyes="smug", mouth="smug"),
    K(6.2, lean=-38, eyes="smug"),
    K(6.3, eyes="wide", esc=1.35, mouth="gape", mopen=0.8, curl="excl", curl_t=6.3, aLs=120, aLe=20, handL="open", aRs=150, aRe=10, handR="open"),
    K(7.3, esc=1.0),
    K(7.45, eyes="squeeze", mouth="flat", mopen=0),
    K(7.85, eyes="open", aLs=170, aLe=10, aRs=-170, aRe=-10, handL="open", handR="open", lean=0, mouth="smile", sweat=0.8, blush=0.9, lLh=3, lRh=-3, lRk=0),
    K(8.6, aLs=10, aLe=8, aRs=-10, aRe=-8, handL="relax", handR="relax", mouth="flat", blush=0.4),
    K(9.6, look=1, mouth="flat", eyes="open", lid=0.4, brow=-1, curl="droop", curl_t=9.6),
    K(10.9, eyes="wide", esc=1.3, curl="excl", curl_t=10.9, lid=0, brow=0, mouth="o"),
    K(11.25, esc=1.0, eyes="smug", mouth="smug", lid=0.35, look=1),
    K(12.9, eyes="happy", mouth="big", look=0, curl="spiral", curl_t=12.9),
    K(15.6, x=1075, eyes="happy", mouth="big"),
    K(15.7, face=-1, look=0, eyes="happy", mouth="smile"),
    K(16.4, x=540, curl="heart", curl_t=16.4, blush=0.7),
    K(18.6, x=-150),
]
def zig_pose(t):
    p = pose_at(ZK, t)
    if t < 1.6: walk(p, t * 9, 22)
    if 1.6 <= t < 2.4: p["x"] = 1300
    if 3.0 <= t < 3.4: walk(p, (t - 3.0) * 10, 18)
    # fall backwards (head toward +x)
    if 6.3 <= t < 7.45:
        k = ease_in(seg(t, 6.3, 6.65)); p["rot"] = 88 * k; p["x"] = 1075 + 40 * k
    if 7.45 <= t < 7.8:
        k = back_out(seg(t, 7.45, 7.8)); p["rot"] = 88 * (1 - k); p["x"] = 1115 - 40 * k
    if 12.9 <= t < 15.6:   # laughing + pointing at REX
        p["bob"] = -abs(math.sin(t * 14)) * 14; p["aLs"] = -100; p["aLe"] = -10; p["handL"] = "point"; p["face"] = 1
        p["aRs"] = -40 + math.sin(t * 14) * 10; p["aRe"] = -70
    if 15.7 <= t < 18.6: walk(p, (t - 15.7) * 9, 20)
    if 16.4 <= t < 18.6: p["aLs"], p["aLe"], p["handL"] = 45, 30, "grab"
    return p

# ---------------- MIA ----------------
MK = [
    K(0.0, x=330, face=1, eyes="open", mouth="smile", lookY=0.9, look=0.3, propR="phone", aRs=40, aRe=-80),
    K(6.55, eyes="open", lookY=0.9),
    K(6.7, eyes="wide", esc=1.3, mouth="o", lookY=0, look=1, curl="excl", curl_t=6.7),
    K(7.0, esc=1.0),
    K(7.9, eyes="happy", mouth="big"),
    K(8.9, eyes="open", mouth="smile"),
    K(9.5, eyes="open", mouth="o", look=1, lid=0, blush=0.4),
    K(12.9, eyes="happy", mouth="big", blush=0),
    K(15.6, x=330, eyes="happy", mouth="smile"),
    K(16.4, x=420, curl="heart", curl_t=16.4, blush=0.6),
    K(18.6, x=-380),
]
def mia_pose(t):
    p = pose_at(MK, t)
    if 7.9 <= t < 8.9 or 12.9 <= t < 15.6:   # giggle
        p["bob"] = -abs(math.sin(t * 13)) * 10; p["aLs"] = 30; p["aLe"] = -120; p["handL"] = "relax"
    if 15.6 <= t < 16.4: walk(p, (t - 15.6) * 9, 18)
    if 16.4 <= t < 18.6: walk(p, (t - 16.4) * 9, 20); p["face"] = -1; p["propR"] = None
    return p

# ---------------- REX ----------------
RK = [
    K(8.6, x=2300, face=-1, mouth="smile", eyes="open"),
    K(9.5, x=1620, mouth="smug", eyes="smug", lid=0.3),
    K(9.85, x=1650, lean=-14, aRs=40, aRe=-110, aLs=-40, aLe=110, lLh=10, lRh=-16, eyes="smug", mouth="smug", look=-1),
    K(11.9, lean=-14),
    K(12.25, lean=0, aRs=-10, aRe=-8, aLs=10, aLe=8, lLh=3, lRh=-3),
    K(12.4, x=1650),
    K(13.6, x=1350, eyes="smug", mouth="smug"),
    K(13.75, eyes="open", mouth="flat", look=0),
    K(14.0, face=1, eyes="wide", esc=1.3, mouth="gape", mopen=0.8, curl="excl", curl_t=14.0),
    K(14.3, esc=1.0),
    K(15.8, x=1350, eyes="open", mouth="flat", lid=0.5),
    K(16.4, aRs=-150, aRe=-60, handR="open"),
    K(17.0, aRs=-10, aRe=-8, handR="relax", eyes="open", mouth="smile", lid=0.3),
]
def rex_pose(t):
    p = pose_at(RK, t)
    if t < 9.5: walk(p, (t - 8.6) * 10, 22, swagger=0.7)
    if 12.4 <= t < 13.6: walk(p, (t - 12.4) * 9, 22, swagger=0.8)
    if 14.3 <= t < 15.8:   # spins trying to see his back
        p["face"] = 1 if int((t - 14.3) * 6) % 2 == 0 else -1; p["bob"] = -abs(math.sin(t * 18)) * 12
        p["look"] = -p["face"]
    return p
def rex_paint(c, info, t, p):
    if t < 12.25: return
    f = p["face"]
    hd, nk, hp = info["head"], info["neck"], info["hip"]
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # back of the body is on the -face side
    off = -f * 16
    c.move_to(nk[0] + off, nk[1] + 10); c.line_to(hp[0] + off, hp[1] - 5); rgb(c, GREEN); c.set_line_width(26); c.stroke()
    c.arc(hd[0] - f * 70, hd[1] + 5, 38, 0, 2 * math.pi); rgb(c, GREEN, 0.95); c.fill()
    for k in range(4):
        c.arc(hd[0] - f * 60 + k * 6 * f, hd[1] - 40 + k * 26, 12, 0, 2 * math.pi); rgb(c, GREEN); c.fill()
    if t > 16.4:   # wiped face -> green moustache
        m = (hd[0] + f * 50, hd[1] + 40)
        c.save(); c.translate(*m); c.scale(1.6, 0.6); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore(); rgb(c, GREEN); c.fill()
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.60, (2.2, 1420, 760), (2.4, 1320, 740)),
    (1.60, 2.40, (2.2, 360, 780), (2.4, 360, 770)),
    (2.40, 3.40, (1.9, 1250, 800), (2.0, 1200, 800)),
    (3.40, 5.60, (0.8, 760, 1180), (0.84, 760, 1170)),
    (5.60, 6.45, (2.0, 1140, 820), (2.2, 1150, 810)),
    (6.45, 7.45, (1.1, 1050, 1150), (1.12, 1050, 1150)),
    (7.45, 8.60, (0.8, 760, 1180), (0.82, 760, 1180)),
    (8.60, 10.60, (0.7, 1150, 1200), (0.72, 1250, 1200)),
    (10.60, 11.30, (2.6, 1170, 760), (2.8, 1170, 750)),
    (11.30, 12.30, (1.5, 1900, 1000), (1.6, 1900, 990)),
    (12.30, 14.00, (0.8, 1150, 1180), (0.82, 1000, 1180)),
    (14.00, 15.80, (1.5, 1350, 1000), (1.6, 1350, 990)),
    (15.80, 17.00, (0.78, 760, 1180), (0.8, 560, 1180)),
    (17.00, 18.60, (2.3, 1380, 790), (2.5, 1380, 780)),
    (18.60, 22.0, (0.78, 800, 1180), (0.78, 800, 1180)),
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
    for w_, amp in ((6.62, 16),):
        k = seg(t, w_, w_ + 0.4)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def shadow(c, x):
    c.save(); c.translate(x, FLOOR + 6); c.scale(1, 0.16); c.arc(0, 0, 88, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
def stars(c, t, pos, t0):
    k = seg(t, t0, t0 + 1.2)
    if not (0 < k < 1): return
    for i in range(4):
        a = t * 6 + i * math.pi / 2
        x = pos[0] + math.cos(a) * 80; y = pos[1] - 30 + math.sin(a) * 26
        c.save(); c.translate(x, y); c.rotate(t * 5)
        for j in range(5):
            r = 22 if j % 2 == 0 else 9
        c.move_to(0, -22)
        for j in range(10):
            r = 22 if j % 2 == 0 else 9; an = j * math.pi / 5 - math.pi / 2
            c.line_to(math.cos(an) * r, math.sin(an) * r)
        c.close_path(); rgb(c, (1, 0.85, 0.2), 1 - k * 0.3); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke(); c.restore()

def frame_one(c, t):
    s = shot_at(t)
    z, cx, cy = cam(t, s); dx, dy = shake(t); cx += dx / z; cy += dy / z
    c.save(); world(c, z, cx, cy)
    S9.street(c, t)
    paint_wall(c, t)
    lamppost(c, t)
    mp = mia_pose(t); shadow(c, mp["x"]); mia.draw(c, mp, FLOOR, t)
    if t >= 8.6:
        rp = rex_pose(t); shadow(c, rp["x"]); ri = rex.draw(c, rp, FLOOR, t); rex_paint(c, ri, t, rp)
    zp = zig_pose(t); shadow(c, zp["x"]); zi = zig.draw(c, zp, FLOOR, t)
    stars(c, t, zi["head"], 6.65)
    S9.sweat_drop(c, zi["head"], t, 7.85)
    if 16.4 <= t < 18.6: S4.heart_burst(c, t, ((zp["x"] + mp["x"]) / 2, FLOOR - 620), 16.4, 10)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t)
    caption(c, t, ["When you try to look cool", "in front of your crush"], y0=130)

BLUR_WINDOWS = [(6.3, 6.65)]
def frame(c, t):
    if any(a <= t <= b for a, b in BLUR_WINDOWS):
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tmp)
        c.set_source_rgb(0, 0, 0); c.paint()
        for i in range(3):
            frame_one(tc, t + i / (FPS * 3)); c.set_source_surface(tmp, 0, 0); c.paint_with_alpha(1.0 / (i + 1))
    else: frame_one(c, t)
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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e6_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
