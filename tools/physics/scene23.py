"""ZIG ep17 (VUXEN 4.0): 'Where do the socks GO?' — laundry room. ZIG finds the secret 'Lost Sock Club' inside his
washing machine; his missing sock has fallen in love and won't come back. Clear staging, calm pace.
1080x1920 @30, 17.5 s (15 s story + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene4 as S4
import scene7 as S7
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
WX, WY, WR = 520, FLOOR - 300, 130        # washer door centre / radius
ZX = 860
zig = Char("zig", 1.6)
RED = (0.9, 0.25, 0.25); BLUE = (0.3, 0.5, 0.9); PINK = (1.0, 0.55, 0.7)

def sock(c, x, y, s, ang, kind="stripe", expr="happy", t=0.0):
    """a sock standing up (cuff on top), with a little face. (x, y) = toe bottom"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    def path():
        c.move_to(-26, -150); c.line_to(26, -150); c.line_to(26, -40)
        c.curve_to(26, -10, 60, -4, 70, 10); c.curve_to(76, 26, 60, 34, 40, 32); c.line_to(-14, 32)
        c.curve_to(-30, 32, -26, 10, -26, -10); c.close_path()
    path(); rgb(c, WHITE if kind != "dots" else PINK); c.fill_preserve()
    c.save(); c.clip()
    if kind == "stripe":
        for yy in range(-140, 40, 34): c.rectangle(-40, yy, 130, 14); rgb(c, RED); c.fill()
    elif kind == "dots":
        for yy in range(-130, 40, 30):
            for xx in range(-20, 80, 30): c.arc(xx + (yy // 30 % 2) * 14, yy, 7, 0, 6.28); rgb(c, WHITE); c.fill()
    elif kind == "mix":
        for yy in range(-140, 40, 34): c.rectangle(-40, yy, 130, 14); rgb(c, RED); c.fill()
        for yy in range(-123, 40, 34):
            for xx in range(-20, 80, 26): c.arc(xx, yy, 5, 0, 6.28); rgb(c, PINK); c.fill()
    c.restore()
    path(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.rectangle(-26, -160, 52, 18); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # face
    for dx in (-9, 11):
        if expr == "closed": c.move_to(dx - 6, -100); c.line_to(dx + 6, -100); rgb(c, INK); c.set_line_width(4); c.stroke()
        else: c.arc(dx, -102, 6, 0, 6.28); rgb(c, INK); c.fill()
    if expr in ("happy", "closed"): c.arc(1, -88, 9, 0.2, 2.9); rgb(c, INK); c.set_line_width(4); c.stroke()
    elif expr == "no": c.move_to(-6, -82); c.line_to(8, -82); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.restore()

# ---------------- ZIG ----------------
def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=ZX, face=-1, eyes="open", mouth="flat"))
    if t < 1.6:   # holds up one sock, looking around
        p["aRs"], p["aRe"], p["handR"] = 140, -40, "grab"; p["look"] = math.sin(t * 3) * 0.8; p["eyes"] = "squeeze" if t > 1.1 else "open"
    elif t < 3.0:   # bends to look into the washer
        k = math.sin(seg(t, 1.6, 3.0) * math.pi * 0.5) if t < 2.4 else 1.0
        p["lean"] = 48 * k; p.update(dict(lLk=-20 * k, rLk=-20 * k)); p["aRs"], p["aRe"], p["handR"] = 40, -20, "grab"
    elif t < 4.2:   # startled: jumps back
        k = seg(t, 3.0, 3.3); p["x"] = ZX + 60 * ease_out(k); p["lean"] = -14; p.update(dict(eyes="wide", esc=1.4, mouth="gape", mopen=0.7, curl="excl", curl_t=3.0))
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 150, -10, 150, -10; p["handR"] = "grab"
    elif t < 9.5:
        p["x"] = ZX + 60; p.update(dict(eyes="wide", esc=1.2, mouth="o"))
    elif t < 11.0:   # washer runs by itself
        p["x"] = ZX + 60; p.update(dict(eyes="wide", esc=1.3, mouth="gape", mopen=0.5)); p["lean"] = -6
    elif t < 12.4:   # catches the baby sock
        p["x"] = ZX + 60; p.update(dict(eyes="wide", esc=1.3, mouth="o", mopen=0.3))
        p["aLs"], p["aLe"], p["handL"] = 70, -60, "open"; p["lean"] = 6
    else:   # puppet on his finger, smiles
        p["x"] = ZX + 60; p.update(dict(eyes="happy", esc=1.0, mouth="big", blush=0.5))
        p["aLs"], p["aLe"], p["handL"] = 120, -60 + math.sin(t * 8) * 10, "point"
    if 3.0 <= t < 12.4 and t >= 4.2: p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"   # still holding the lonely sock
    return p

# ---------------- set ----------------
def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.8, 0.9, 0.88)); c.fill()
    for y in range(int(FLOOR - 1400), int(FLOOR), 80):     # tiles
        c.move_to(-3000, y); c.line_to(6000, y); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3); c.stroke()
    for x in range(-1000, 2200, 80):
        c.move_to(x, FLOOR - 1400); c.line_to(x, FLOOR); c.stroke()
    # shelf with detergent
    c.rectangle(250, FLOOR - 900, 560, 18); rgb(c, (0.6, 0.45, 0.3)); c.fill()
    rounded(c, 300, FLOOR - 1040, 90, 140, 12); rgb(c, (0.3, 0.6, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    rounded(c, 420, FLOOR - 1000, 70, 100, 10); rgb(c, (0.98, 0.7, 0.3)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # clothesline with one lonely sock
    c.move_to(-200, FLOOR - 1180); c.line_to(1300, FLOOR - 1180); rgb(c, INK); c.set_line_width(3); c.stroke()
    sock(c, 120, FLOOR - 1010, 0.8, 0.0, "stripe", "closed")
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.62, 0.62, 0.66)); c.fill()
    for x in range(-3000, 6000, 160): c.rectangle(x, FLOOR, 4, 2000); c.set_source_rgba(0, 0, 0, 0.07); c.fill()
    # laundry basket
    rounded(c, -60, FLOOR - 200, 230, 200, 18); rgb(c, (0.95, 0.85, 0.55)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()

def washer(c, t):
    shake = math.sin(t * 60) * 7 if 9.6 <= t < 11.0 else 0
    c.save(); c.translate(shake, abs(shake) * 0.3)
    rounded(c, WX - 200, FLOOR - 560, 400, 560, 26); rgb(c, (0.97, 0.97, 0.98)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.move_to(WX - 200, FLOOR - 470); c.line_to(WX + 200, FLOOR - 470); c.stroke()
    for i, col in enumerate(((0.3, 0.8, 0.4), (0.95, 0.7, 0.2))):
        c.arc(WX + 90 + i * 44, FLOOR - 515, 12, 0, 6.28); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # little display "light" that winks at the end
    lit = not (14.2 <= t < 14.5)
    rounded(c, WX - 150, FLOOR - 535, 120, 40, 8); rgb(c, (0.2, 0.25, 0.3)); c.fill()
    if lit: c.arc(WX - 90, FLOOR - 515, 8, 0, 6.28); rgb(c, (0.4, 1.0, 0.6)); c.fill()
    # drum window
    c.arc(WX, WY, WR + 26, 0, 6.28); rgb(c, (0.75, 0.78, 0.82)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    inside_glow = 3.0 <= t < 9.5
    c.arc(WX, WY, WR, 0, 6.28); rgb(c, (1.0, 0.85, 0.55) if inside_glow else (0.25, 0.3, 0.38)); c.fill()
    if 9.6 <= t < 11.0:   # spinning water
        for i in range(5):
            a = t * 14 + i * 1.25; c.arc(WX + math.cos(a) * 70, WY + math.sin(a) * 70, 26, 0, 6.28); c.set_source_rgba(0.6, 0.8, 1.0, 0.8); c.fill()
    if 3.0 <= t < 4.2:   # a tiny sock waves from inside
        sock(c, WX + 20, WY + 60, 0.55, math.sin(t * 10) * 0.25, "stripe", "happy")
    # door (open = swung to the right as a ring; closed = glass on the window)
    open_ = t < 9.4 or 11.0 <= t
    if open_:
        c.save(); c.translate(WX + WR + 120, WY); c.scale(0.35, 1)
        c.arc(0, 0, WR + 20, 0, 6.28); rgb(c, (0.75, 0.78, 0.82)); c.fill_preserve(); rgb(c, INK); c.set_line_width(14); c.stroke(); c.restore()
    else:
        c.arc(WX, WY, WR + 10, 0, 6.28); c.set_source_rgba(0.6, 0.75, 0.9, 0.45); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
        c.arc(WX - 50, WY - 50, 30, 3.5, 4.6); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.stroke()
    c.restore()

def club(c, t):
    """screen-space view inside the drum: the Lost Sock Club"""
    k_in = smooth(seg(t, 4.2, 4.7)); k_out = 1 - smooth(seg(t, 9.0, 9.5))
    k = min(k_in, k_out)
    if k <= 0: return
    R = lerp(120, 1300, k)
    c.save(); c.arc(W / 2, 1000, R, 0, 6.28); c.clip()
    g = cairo.RadialGradient(W / 2, 700, 50, W / 2, 900, 1100); g.add_color_stop_rgb(0, 1, 0.9, 0.65); g.add_color_stop_rgb(1, 0.95, 0.6, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # drum holes
    for i in range(40):
        a = i * 0.7; r = 300 + (i % 5) * 140
        c.arc(W / 2 + math.cos(a) * r, 1000 + math.sin(a) * r * 1.2, 16, 0, 6.28); c.set_source_rgba(0.6, 0.35, 0.25, 0.25); c.fill()
    # disco ball + light rays
    c.move_to(W / 2, 330); c.line_to(W / 2, 420); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.arc(W / 2, 470, 55, 0, 6.28); rgb(c, (0.85, 0.88, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    for i in range(8):
        a = t * 1.5 + i * 0.785
        c.move_to(W / 2, 470); c.line_to(W / 2 + math.cos(a) * 900, 470 + math.sin(a) * 900); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(40); c.stroke()
    # sign
    rounded(c, W / 2 - 300, 560, 600, 110, 18); rgb(c, (0.25, 0.15, 0.35)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    zfx.font(c, 56); s_ = "LOST SOCK CLUB"; e = c.text_extents(s_); c.move_to(W / 2 - e.width / 2 - e.x_bearing, 635)
    rgb(c, (1, 0.85, 0.3) if int(t * 4) % 2 else (1, 0.6, 0.8)); c.show_text(s_)
    # other lost socks lounging
    for i, (x, y, kd, s) in enumerate(((150, 1500, "dots", 1.6), (930, 1480, "stripe", 1.5), (240, 1250, "plain", 1.1), (860, 1230, "plain", 1.1))):
        sock(c, x, y + math.sin(t * 4 + i) * 10, s, math.sin(t * 3 + i) * 0.12, kd if kd != "plain" else "x", "happy")
    # the couple
    ang = math.sin(t * 3) * 0.06
    expr = "no" if 6.4 <= t < 7.4 else "happy"
    sock(c, 430, 1380, 2.2, ang + (math.sin(t * 14) * 0.18 if 6.4 <= t < 7.4 else 0), "stripe", expr)
    sock(c, 650, 1380, 2.2, -ang, "dots", "closed" if t >= 7.4 else "happy")
    if t >= 6.6: S4.heart_burst(c, t, (540, 1000), 6.6, 7)
    if 7.4 <= t:   # 'JUST MARRIED' banner drops in
        u = ease_out(seg(t, 7.4, 7.8)); y = lerp(380, 820, u)
        rounded(c, W / 2 - 280, y - 50, 560, 100, 16); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        zfx.font(c, 54); s_ = "JUST MARRIED ♥"; s_ = "JUST MARRIED"; e = c.text_extents(s_); c.move_to(W / 2 - e.width / 2 - e.x_bearing, y + 20); rgb(c, (0.85, 0.2, 0.4)); c.show_text(s_)
    # ZIG's giant hand reaching in from the bottom (5.4–8.6)
    if 5.4 <= t < 8.8:
        u = smooth(seg(t, 5.4, 6.2)) - smooth(seg(t, 8.0, 8.8))
        hx, hy = 440, lerp(2100, 1520, u)
        c.move_to(hx + 40, 2200); c.line_to(hx, hy); rgb(c, INK); c.set_line_width(40); c.stroke()
        c.arc(hx, hy, 40, 0, 6.28); rgb(c, INK); c.fill()
        for i in range(4):
            a = -2.4 + i * 0.4; c.move_to(hx, hy); c.line_to(hx + math.cos(a) * 80, hy + math.sin(a) * 80); c.set_line_width(18); c.stroke()
    c.restore()
    c.arc(W / 2, 1000, R, 0, 6.28); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.set_line_width(30 * k); c.stroke()

def baby_sock(c, t, zi):
    if not (11.0 <= t): return
    hx, hy = zi["handL"]
    if t < 11.7:
        u = seg(t, 11.0, 11.7); x = lerp(WX, hx, u); y = lerp(WY, hy - 20, u) - math.sin(u * math.pi) * 300
        sock(c, x, y, 0.7, u * 8, "mix", "happy")
    else:
        sock(c, hx - 4, hy + 6, 0.7, 0.0 if t < 12.4 else math.sin(t * 8) * 0.2, "mix", "happy")

# ---------------- camera ----------------
SHOTS = [
    (0.0, 3.0, (1.2, 680, 980), (1.22, 680, 980)),
    (3.0, 4.2, (1.22, 680, 980), (1.3, 640, 1000)),
    (4.2, 9.5, (1.3, 600, 1100), (1.3, 600, 1100)),
    (9.5, 15.0, (1.18, 700, 980), (1.22, 720, 980)),
    (15.0, 99.0, (1.22, 720, 980), (1.22, 720, 980)),
]
def cam(t):
    for s in SHOTS:
        if s[0] <= t < s[1]:
            k = smooth(seg(t, s[0], s[1])); return tuple(lerp(a, b, k) for a, b in zip(s[2], s[3]))
    return SHOTS[-1][3]
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def frame(c, t):
    z, cx, cy = cam(t)
    c.save(); world(c, z, cx, cy)
    room(c, t); washer(c, t)
    zp = zig_pose(t); zi = zig.draw(c, zp, FLOOR, t)
    if t < 3.0 or (4.2 <= t < 12.4):   # the lonely sock in ZIG's right hand
        hx, hy = zi["handR"]; sock(c, hx + 6, hy + 70, 0.5, 0.0, "stripe", "closed" if t > 1.0 else "happy")
    baby_sock(c, t, zi)
    zx, zy = zi["head"]
    zfx.bubble(c, zx - 40, zy - 220, "?", t, 1.9, 2.9, 80)
    zfx.bubble(c, zx - 40, zy - 220, "!!", t, 3.05, 3.9, 80)
    zfx.bubble(c, zx - 40, zy - 220, "…a baby?", t, 11.8, 12.8, 52)
    c.restore()
    club(c, t)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Where do the", "socks GO?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e17_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
