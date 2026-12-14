"""ZIG ep25: "When you open the fridge for the 5th time…" — kitchen at night.
Frame 0: the fridge door is swinging open, cold mist, ZIG staring in. A tiny butler lives in the fridge: "Still nothing, sir."
(holds up one sad pickle). ZIG slams it, walks off, comes straight back — butler holds a sign "SAME AS 1 MIN AGO". Slam, walk,
back — butler in a nightcap: "CLOSED". ZIG: "Just ONE snack?" → the butler slams the door from the inside. ZIG stares… and opens
it again = frame 0 (loop). 1080x1920 @30, 12 s story + 2 s FOLLOW."""
import cairo, math, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 12.0
DUR = 14.0
FLOOR = 1500
FX0, FX1, FY0 = 560, 930, FLOOR - 1060      # fridge body
zig = Char("zig", 1.6)
ZHOME = 400

OPEN = [(0.0, 1.0), (2.0, 1.0), (2.25, 0.0), (4.0, 0.0), (4.3, 1.0), (6.0, 1.0), (6.25, 0.0), (7.4, 0.0), (7.7, 1.0),
        (10.2, 1.0), (10.4, 0.0), (11.3, 0.0), (11.7, 1.0), (99, 1.0)]
def door(t):
    for (a, A), (b, B) in zip(OPEN, OPEN[1:]):
        if a <= t < b: return lerp(A, B, smooth(seg(t, a, b)))
    return 1.0

def zig_x(t):
    if 2.4 <= t < 4.0:   # walks off and straight back
        k = seg(t, 2.4, 4.0); return ZHOME - 150 * math.sin(k * math.pi)
    if 6.4 <= t < 7.5:
        k = seg(t, 6.4, 7.5); return ZHOME - 130 * math.sin(k * math.pi)
    return ZHOME

def kitchen(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.2, 0.22, 0.32)); c.fill()      # night kitchen
    for x in range(-600, 1500, 120):   # tiles
        c.rectangle(x, FLOOR - 700, 116, 116); c.set_source_rgba(1, 1, 1, 0.04); c.fill()
    # counter on the left
    c.rectangle(-700, FLOOR - 420, 1180, 420); rgb(c, (0.32, 0.3, 0.38)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.rectangle(-720, FLOOR - 440, 1220, 30); rgb(c, (0.5, 0.48, 0.56)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # wall clock
    cxk, cyk = -2000, FLOOR - 1150
    c.arc(cxk, cyk, 80, 0, 6.28); rgb(c, (0.85, 0.85, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    a = 0.6 + t * 0.35
    c.move_to(cxk, cyk); c.line_to(cxk + math.sin(a) * 60, cyk - math.cos(a) * 60); c.set_line_width(5); c.stroke()
    c.move_to(cxk, cyk); c.line_to(cxk + math.sin(2.1) * 38, cyk - math.cos(2.1) * 38); c.set_line_width(8); c.stroke()
    zfx.font(c, 30); c.move_to(cxk - 50, cyk + 130); rgb(c, (0.8, 0.8, 0.9)); c.show_text("2:47 AM")
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.28, 0.25, 0.3)); c.fill()

def butler(c, x, y, s, mode, t):
    """tiny butler standing on the middle shelf; mode: pickle / sign / closed"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, INK); c.set_line_width(7)
    c.move_to(-14, 0); c.line_to(0, -60); c.line_to(14, 0); c.stroke()            # legs
    c.move_to(0, -60); c.line_to(0, -130); c.stroke()                              # body
    c.move_to(-16, -126); c.line_to(16, -118); c.line_to(16, -132); c.line_to(-16, -120); c.close_path(); c.fill()   # bow tie
    c.arc(0, -165, 32, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    if mode == "closed":
        c.move_to(-34, -180); c.line_to(0, -250); c.line_to(30, -182); c.close_path(); rgb(c, (0.4, 0.5, 0.9)); c.fill_preserve(); rgb(c, INK); c.stroke()
        c.arc(0, -252, 10, 0, 6.28); rgb(c, WHITE); c.fill()
        c.move_to(-16, -165); c.line_to(-4, -165); c.move_to(6, -165); c.line_to(18, -165); rgb(c, INK); c.set_line_width(4); c.stroke()
        c.arc(2, -146, 7, 0, 6.28); c.fill()       # yawn
    else:
        for ex in (-10, 10): c.arc(ex, -168, 4, 0, 6.28); rgb(c, INK); c.fill()
        c.move_to(-10, -150); c.line_to(10, -150); c.set_line_width(4); c.stroke()
        # mustache
        c.move_to(-14, -158); c.curve_to(-6, -152, 6, -152, 14, -158); c.set_line_width(5); c.stroke()
    # arms + prop
    rgb(c, INK); c.set_line_width(6)
    if mode == "pickle":
        c.move_to(0, -112); c.line_to(42, -150); c.stroke()
        c.save(); c.translate(52, -176); c.rotate(0.3); c.scale(0.45, 1)
        c.arc(0, 0, 30, 0, 6.28); c.restore(); rgb(c, (0.45, 0.65, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
        c.move_to(0, -112); c.line_to(-30, -80); rgb(c, INK); c.set_line_width(6); c.stroke()
    else:
        c.move_to(0, -112); c.line_to(-46, -170); c.move_to(0, -112); c.line_to(46, -170); c.stroke()
        txt = ["SAME AS", "1 MIN AGO"] if mode == "sign" else ["CLOSED", "zzz"]
        rounded(c, -110, -290, 220, 130, 10); rgb(c, WHITE if mode == "sign" else (1, 0.85, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        zfx.font(c, 34); rgb(c, INK if mode == "sign" else (0.8, 0.1, 0.1))
        for i, l in enumerate(txt):
            e = c.text_extents(l); c.move_to(-e.width / 2 - e.x_bearing, -240 + i * 46); c.show_text(l)
    c.restore()

def fridge(c, t):
    o = door(t)
    # body / interior
    rounded(c, FX0, FY0, FX1 - FX0, FLOOR - FY0, 24); rgb(c, (0.86, 0.88, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    if o > 0.02:
        lit = 1.0 if not (7.7 <= t < 10.4) else 0.55
        c.rectangle(FX0 + 22, FY0 + 22, FX1 - FX0 - 44, FLOOR - FY0 - 60); rgb(c, (0.98 * lit, 0.98 * lit, 0.88 * lit)); c.fill()
        for sy in (FY0 + 330, FY0 + 640, FY0 + 880):
            c.rectangle(FX0 + 22, sy, FX1 - FX0 - 44, 12); rgb(c, (0.75, 0.82, 0.88)); c.fill()
        # the only things in it: a jar of mustard + ice
        c.rectangle(FX0 + 60, FY0 + 870 - 90, 60, 90); rgb(c, (0.95, 0.8, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        mode = "pickle" if t < 2.3 or t >= 11.4 else ("sign" if t < 6.3 else "closed")
        butler(c, (FX0 + FX1) / 2 + 30, FY0 + 640, 1.25, mode, t)
        # light bulb glow
        c.arc((FX0 + FX1) / 2, FY0 + 60, 26, 0, 6.28); rgb(c, (1, 1, 0.8)); c.fill()
    # door: hinged on the right edge, swings towards the camera-right
    dw = (FX1 - FX0) * (1 - o * 0.78)
    x0 = FX1 - dw
    c.move_to(x0 if o < 0.5 else FX1, FY0)
    if o < 0.02:
        rounded(c, FX0, FY0, FX1 - FX0, FLOOR - FY0, 24)
    else:
        c.new_path(); c.move_to(FX1, FY0); c.line_to(FX1 + o * 230, FY0 - o * 50); c.line_to(FX1 + o * 230, FLOOR + o * 40); c.line_to(FX1, FLOOR); c.close_path()
    rgb(c, (0.92, 0.93, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    if o < 0.02:
        c.move_to(FX0 + 40, FY0 + 300); c.line_to(FX0 + 40, FY0 + 460); c.set_line_width(14); c.stroke()   # handle
        c.move_to(FX0, FY0 + 330); c.line_to(FX1, FY0 + 330); c.set_line_width(6); c.stroke()
        # magnet note
        rounded(c, FX0 + 150, FY0 + 520, 150, 120, 6); rgb(c, (1, 0.95, 0.6)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
        zfx.font(c, 24); c.move_to(FX0 + 166, FY0 + 570); rgb(c, INK); c.show_text("BUY FOOD"); c.move_to(FX0 + 186, FY0 + 610); c.show_text("(!!!)")
    # cold mist when opening
    for k0 in (0.0, 4.3, 7.7, 11.7):
        if k0 - 0.2 <= t < k0 + 1.3:
            ph = clamp((t - k0 + 0.2) / 1.5)
            for i in range(6):
                rx = FX0 + 40 + i * 60 - ph * 240; ry = FLOOR - 120 - (i % 3) * 60
                c.arc(rx, ry, 60 + ph * 40, 0, 6.28); c.set_source_rgba(0.85, 0.92, 1, 0.45 * (1 - ph)); c.fill()

def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=zig_x(t), face=1))
    walking = (2.4 <= t < 4.0) or (6.4 <= t < 7.5)
    if walking:
        mid = 3.2 if t < 4.0 else 6.95
        p = walk(p, t * 9, 20); p["face"] = -1 if t < mid else 1
        p.update(dict(eyes="tiny", mouth="frown"))
        return p
    if t < 2.0 or t >= 11.4:      # staring in, hungry
        p.update(dict(eyes="wide", mouth="o", lean=12, aRs=70, aRe=20, lookY=-0.2, blink=False))
    elif t < 2.4 or 6.0 <= t < 6.4 or 10.2 <= t < 10.6:   # slam
        p.update(dict(eyes="squeeze", mouth="flat", aRs=90, aRe=10, lean=6))
    elif t < 6.0:
        p.update(dict(eyes="smug", lid=0.6, mouth="frown", lean=8, aRs=60, aRe=30))
    elif t < 9.4:
        p.update(dict(eyes="wide", mouth="o", lean=8))
    elif t < 10.2:               # begging
        p.update(dict(eyes="wide", esc=1.3, mouth="gape", mopen=0.5, aRs=110, aRe=50, aLs=100, aLe=50, lean=14, brow=0.6))
    else:                        # door slammed in his face – stares
        p.update(dict(eyes="tiny", mouth="flat", lean=-4))
    return p

SHOTS = [(0.0, (1.35, 640, 1000)), (2.1, (1.35, 640, 1000)), (2.6, (1.2, 560, 1040)), (3.9, (1.2, 560, 1040)),
         (4.3, (1.45, 700, 980)), (6.1, (1.45, 700, 980)), (6.5, (1.2, 560, 1040)), (7.5, (1.2, 560, 1040)),
         (7.9, (1.45, 700, 980)), (10.8, (1.45, 700, 980)), (11.4, (1.35, 640, 1000)), (99, (1.35, 640, 1000))]
def cam(t):
    for (a, A), (b, B) in zip(SHOTS, SHOTS[1:]):
        if a <= t < b:
            k = smooth(seg(t, a, b)); return tuple(lerp(x, y, k) for x, y in zip(A, B))
    return SHOTS[-1][1]

def frame(c, t):
    z, cx, cy = cam(t)
    sh = 9 if (2.2 <= t < 2.45 or 6.2 <= t < 6.45 or 10.35 <= t < 10.6) else 0
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx + math.sin(t * 90) * sh, -cy)
    kitchen(c, t)
    fridge(c, t)
    zi = zig.draw(c, zig_pose(t), FLOOR, t)
    # fridge light on ZIG's face
    if door(t) > 0.3 and abs(zig_x(t) - ZHOME) < 20:
        hx, hy = zi["head"]
        g = cairo.RadialGradient(hx + 60, hy, 10, hx + 60, hy, 260); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.35 * door(t)); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        c.arc(hx + 60, hy, 260, 0, 6.28); c.set_source(g); c.fill()
    hx, hy = zi["head"]
    bx, by = (FX0 + FX1) / 2 + 30, FY0 + 640 - 260
    zfx.bubble(c, bx - 40, by - 220, "Still nothing, sir.", t, -0.3, 1.9, 42)
    zfx.bubble(c, hx + 20, hy - 200, "…", t, 4.6, 5.8, 60)
    zfx.bubble(c, hx + 120, hy - 210, "Just ONE snack?", t, 9.3, 10.3, 44, (1, 0.9, 0.5))
    zfx.bubble(c, FX0 + 160, FY0 + 200, "SLAM!", t, 10.35, 10.9, 58, (1, 0.6, 0.5))
    zfx.bubble(c, bx - 40, by - 220, "Still nothing, sir.", t, 11.7, 12.5, 42)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.02, 0.03, 0.06, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["When you open the fridge", "for the 5th time…"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e25_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
