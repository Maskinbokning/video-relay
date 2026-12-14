"""ZIG ep19 (VUXEN 4.0): 'One screw left over…' — ZIG finishes a flat-pack bookshelf with one screw to spare.
Every time the screw leaves, the shelf wobbles. The little man from the instruction manual climbs out and puts the
screw on top of the shelf like a trophy. ZIG adds one book… the shelf folds flat. Clear staging, calm pace.
1080x1920 @30, 17.5 s (15 s story + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
SX0, SX1, SH = 180, 520, 880        # shelf
MAN = (860, FLOOR - 8)              # manual on the floor
ZX = 700
zig = Char("zig", 1.6)

def wobble(t):
    a = 0.0
    for t0, t1, amp in ((4.5, 6.2, 0.05), (7.9, 8.8, 0.08)):
        if t0 <= t < t1: a += math.sin((t - t0) * 22) * amp * min(1, seg(t, t0, t0 + 0.3)) * (1 - seg(t, t1 - 0.3, t1))
    return a

def shelf(c, t):
    collapse = seg(t, 13.9, 14.3)
    c.save(); c.translate(SX0, FLOOR); c.rotate(wobble(t)); c.translate(-SX0, -FLOOR)
    wood = (0.85, 0.7, 0.5)
    if collapse <= 0:
        # back panel + sides + shelves
        c.rectangle(SX0, FLOOR - SH, SX1 - SX0, SH); rgb(c, (0.78, 0.62, 0.42)); c.fill()
        for x in (SX0, SX1 - 26): c.rectangle(x, FLOOR - SH, 26, SH); rgb(c, wood); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        for i in range(5):
            y = FLOOR - 24 - i * (SH - 24) / 4
            c.rectangle(SX0, y - 24 if i else y, SX1 - SX0, 24); rgb(c, wood); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.rectangle(SX0, FLOOR - SH, SX1 - SX0, SH); rgb(c, INK); c.set_line_width(6); c.stroke()
    else:
        # boards falling flat
        k = ease_in(collapse)
        for i in range(6):
            y = lerp(FLOOR - 24 - i * 160, FLOOR - 24 - i * 22, k)
            c.save(); c.translate((SX0 + SX1) / 2 + math.sin(i * 2.1) * 40 * k, y); c.rotate(math.sin(i * 1.7) * 0.1 * k)
            c.rectangle(-(SX1 - SX0) / 2, 0, SX1 - SX0, 22); rgb(c, wood); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke(); c.restore()
    c.restore()
    # trophy screw on top (11.6–13.9)
    if 11.6 <= t < 13.9:
        x, y = (SX0 + SX1) / 2, FLOOR - SH - 4
        rounded(c, x - 50, y - 30, 100, 30, 10); rgb(c, (0.8, 0.2, 0.3)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        screw(c, x, y - 40, 1.4, -1.57)
        if t < 12.4:
            for i in range(6):
                a = i * 1.05 + t * 2; r = 70 + 20 * math.sin(t * 8 + i)
                c.move_to(x + math.cos(a) * r, y - 50 + math.sin(a) * r); c.line_to(x + math.cos(a) * (r + 18), y - 50 + math.sin(a) * (r + 18)); rgb(c, YEL); c.set_line_width(5); c.stroke()

def screw(c, x, y, s=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.rectangle(-4, -14, 34, 8); rgb(c, (0.7, 0.72, 0.78)); c.fill_preserve(); rgb(c, INK); c.set_line_width(2.5); c.stroke()
    for i in range(5): c.move_to(i * 6, -14); c.line_to(i * 6 + 3, -6); c.stroke()
    c.arc(-6, -10, 9, 0, 6.28); rgb(c, (0.75, 0.77, 0.83)); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.move_to(-11, -10); c.line_to(-1, -10); c.stroke()
    c.restore()

def screw_state(t, zi):
    """where is the screw? (x, y, ang) or None"""
    hx, hy = zi["handR"]
    if t < 1.6: return (560, FLOOR - 10, 0.3)
    if t < 3.2: return (hx, hy - 10, -0.8)
    if t < 4.0:
        u = seg(t, 3.2, 4.0); return (lerp(hx, 1000, u), lerp(hy, FLOOR - 10, u) - math.sin(u * math.pi) * 300, u * 12)
    if t < 6.0: return (1000, FLOOR - 10, 0.3)
    if t < 6.4:
        u = seg(t, 6.0, 6.4); return (lerp(1000, hx, u), lerp(FLOOR - 10, hy, u), 0)
    if t < 7.9: return (hx, hy - 10, -0.8)
    if t < 8.8: return None            # in his pocket
    if t < 10.8: return (hx, hy - 10, -0.8)
    if t < 11.6:
        m = manual_man_pos(t); return (m[0] + 4, m[1] - 230, -1.57)
    return None

def manual_man_pos(t):
    """x, floor y of the little instruction-manual man"""
    if t < 9.8: return (MAN[0], MAN[1])
    if t < 10.4: return (lerp(MAN[0], 780, seg(t, 9.8, 10.4)), MAN[1])
    if t < 10.9: return (780, MAN[1])
    if t < 11.6:   # climbs the shelf (magically floats up)
        u = seg(t, 10.9, 11.6); return (lerp(780, (SX0 + SX1) / 2 + 80, u), lerp(MAN[1], FLOOR - SH - 4, u) - math.sin(u * math.pi) * 120)
    if t < 12.4: return ((SX0 + SX1) / 2 + 80, FLOOR - SH - 4)
    if t < 13.2:
        u = seg(t, 12.4, 13.2); return (lerp((SX0 + SX1) / 2 + 80, MAN[0], u), lerp(FLOOR - SH - 4, MAN[1], u) - math.sin(u * math.pi) * 200)
    return None

def manual_man(c, t):
    m = manual_man_pos(t)
    if m is None or t < 9.0: return
    x, y = m
    rise = seg(t, 9.0, 9.6) if t < 9.6 else 1.0
    if t >= 13.0: rise = 1 - seg(t, 13.0, 13.2)
    c.save(); c.translate(x, y); c.scale(1.9, 1.9 * max(0.02, rise))
    c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, INK); c.set_line_width(7)
    walking = (9.8 <= t < 10.4) or (10.9 <= t < 11.6)
    sw = math.sin(t * 16) * 18 if walking else 0
    c.move_to(0, -90); c.line_to(0, -40); c.stroke()
    c.move_to(0, -40); c.line_to(-14 + sw, 0); c.move_to(0, -40); c.line_to(14 - sw, 0); c.stroke()
    if 10.4 <= t < 12.4:   # carries the screw overhead
        c.move_to(0, -80); c.line_to(-20, -118); c.move_to(0, -80); c.line_to(22, -118); c.stroke()
    elif 12.0 <= t < 12.4:
        c.move_to(0, -80); c.line_to(30, -60); c.stroke()
    else:
        c.move_to(0, -80); c.line_to(-22, -55 - sw * 0.5); c.move_to(0, -80); c.line_to(22, -55 + sw * 0.5); c.stroke()
    c.arc(0, -110, 20, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.arc(-6, -112, 3, 0, 6.28); c.arc(8, -112, 3, 0, 6.28); c.fill()
    c.restore()
    if 12.4 <= t < 13.0:   # bows + thumbs up sticker style
        zfx.bubble(c, x, y - 330, "OK!", t, 12.4, 13.0, 44)

def manual(c, t):
    x, y = MAN
    open_ = 8.9 <= t < 13.3
    if not open_:
        c.save(); c.translate(x, y); c.rotate(-0.06)
        rounded(c, -90, -24, 180, 24, 4); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.restore(); return
    # open booklet standing on the floor (pages facing camera)
    rounded(c, x - 160, y - 200, 320, 200, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(x, y - 200); c.line_to(x, y); c.stroke()
    # step drawings: a box, an arrow, a shelf
    c.rectangle(x - 140, y - 170, 50, 40); c.set_line_width(4); c.stroke()
    c.move_to(x - 80, y - 150); c.line_to(x - 30, y - 150); c.stroke()
    c.rectangle(x + 30, y - 180, 50, 120); c.stroke()
    zfx.font(c, 26); c.move_to(x + 96, y - 40); rgb(c, INK); c.show_text("x1")
    screw(c, x + 104, y - 80, 0.9, 0.0)
    if t < 9.6:   # empty outline where the little man used to be (he is climbing out)
        c.arc(x - 90, y - 70, 10, 0, 6.28); c.set_source_rgba(0, 0, 0, 0.3); c.set_line_width(3); c.stroke()

def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.95, 0.9, 0.84)); c.fill()
    # window
    c.rectangle(620, FLOOR - 1250, 380, 460); rgb(c, (0.68, 0.85, 0.98)); c.fill_preserve(); rgb(c, INK); c.set_line_width(9); c.stroke()
    c.move_to(810, FLOOR - 1250); c.line_to(810, FLOOR - 790); c.stroke()
    # empty cardboard box + foam
    c.save(); c.translate(-40, FLOOR)
    c.rectangle(-180, -230, 260, 230); rgb(c, (0.82, 0.65, 0.42)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(-180, -230); c.line_to(-230, -290); c.move_to(80, -230); c.line_to(130, -290); c.stroke()
    c.restore()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.7, 0.52, 0.36)); c.fill()
    for x in range(-3000, 6000, 140):
        c.move_to(x, FLOOR); c.line_to(x - 60, FLOOR + 700); c.set_source_rgba(0, 0, 0, 0.08); c.set_line_width(4); c.stroke()
    # plant
    rounded(c, 1080, FLOOR - 150, 120, 150, 14); rgb(c, (0.85, 0.45, 0.3)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    for a in (-0.6, -0.2, 0.2, 0.6):
        c.move_to(1140, FLOOR - 150); c.curve_to(1140 + a * 120, FLOOR - 260, 1140 + a * 220, FLOOR - 330, 1140 + a * 260, FLOOR - 300)
        rgb(c, (0.3, 0.65, 0.35)); c.set_line_width(16); c.stroke()

def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=ZX, face=-1, eyes="happy", mouth="big"))
    if t < 0.8: p["aRs"], p["aRe"], p["handR"] = 150, -30, "thumb"
    elif t < 1.6:   # notices the screw, bends to pick it up
        k = seg(t, 1.0, 1.6); p.update(dict(eyes="wide", esc=1.2, mouth="o")); p["lean"] = 50 * math.sin(k * math.pi)
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (lerp(620, 570, k), lerp(FLOOR - 400, FLOOR - 30, math.sin(k * math.pi)))); p["handR"] = "grab"
    elif t < 3.2:   # looks at screw, then the shelf
        p.update(dict(eyes="smug", lid=0.35, mouth="flat")); p["aRs"], p["aRe"], p["handR"] = 120, -70, "grab"
        p["look"] = -0.6 if t > 2.4 else 0.4
    elif t < 4.5:   # shrug + toss over the shoulder
        k = seg(t, 3.0, 3.3); p["aRs"], p["aRe"] = lerp(120, 170, k), lerp(-70, 20, k); p.update(dict(eyes="happy", mouth="smile"))
    elif t < 6.0:   # shelf wobbles – freezes
        p.update(dict(eyes="wide", esc=1.4, mouth="gape", mopen=0.5, curl="excl", curl_t=4.6)); p["lean"] = -6
    elif t < 7.9:   # walks to get the screw back, holds it, shelf calms
        if t < 6.4: p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (lerp(1000, 760, seg(t, 6.0, 6.4)), FLOOR - 300)); p["handR"] = "grab"
        else: p["aRs"], p["aRe"], p["handR"] = 120, -70, "grab"
        p.update(dict(eyes="smug", lid=0.3, mouth="flat"))
    elif t < 8.8:   # puts it in his pocket – shelf wobbles harder
        p["aRs"], p["aRe"], p["handR"] = 20, -20, "relax"; p.update(dict(eyes="wide", esc=1.4, mouth="gape", mopen=0.6))
    elif t < 10.8:   # holds it out, watching the manual man
        p["aRs"], p["aRe"], p["handR"] = 90, -20, "grab"; p.update(dict(eyes="wide", esc=1.3, mouth="o"))
        if t >= 10.4: p["aRs"], p["aRe"], p["handR"] = 70, -10, "open"
    elif t < 13.6:
        p.update(dict(eyes="wide", esc=1.2, mouth="o")); p["look"] = -0.5
        if t >= 13.0: p.update(dict(eyes="happy", esc=1.0, mouth="big"))
    elif t < 13.95:   # places one book on the shelf
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (SX1 - 20, FLOOR - 470)); p["handR"] = "grab"; p["lean"] = 14; p.update(dict(eyes="happy", mouth="smile"))
    else:
        p.update(dict(eyes="wide", esc=1.5, mouth="gape", mopen=0.7)); p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"
        if t >= 14.4: p.update(dict(eyes="squeeze", esc=1.0, mouth="flat", curl="droop", curl_t=14.4))
    return p

def book(c, t, zi):
    if t < 13.6: return
    if t < 13.95: hx, hy = zi["handR"]; x, y = hx, hy - 60
    elif t < 14.3: u = ease_in(seg(t, 13.95, 14.3)); x, y = SX1 - 60, lerp(FLOOR - 520, FLOOR - 160, u)
    else: x, y = SX1 - 60, FLOOR - 160
    rounded(c, x - 18, y - 60, 36, 120, 4); rgb(c, (0.25, 0.45, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()

SHOTS = [(0.0, 99.0, (1.0, 560, 1010), (1.03, 560, 1010))]
def cam(t):
    s = SHOTS[0]; k = smooth(seg(t, 0, 15)); z, cx, cy = (lerp(a, b, k) for a, b in zip(s[2], s[3]))
    if 8.9 <= t < 13.3:   # gentle push toward the manual man
        u = min(smooth(seg(t, 8.9, 9.5)), 1 - smooth(seg(t, 12.8, 13.3))); z += 0.1 * u; cx += 80 * u
    return z, cx, cy
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def frame(c, t):
    z, cx, cy = cam(t)
    sh = (1 - seg(t, 14.3, 14.7)) * 16 if 14.3 <= t < 14.7 else 0
    c.save(); world(c, z, cx + math.sin(t * 90) * sh, cy)
    room(c, t); shelf(c, t); manual(c, t)
    zp = zig_pose(t); zi = zig.draw(c, zp, FLOOR, t)
    ss = screw_state(t, zi)
    if ss: screw(c, ss[0], ss[1], 1.5, ss[2])
    if 0.6 <= t < 1.2:   # glint
        k = math.sin(seg(t, 0.6, 1.2) * math.pi)
        for a in range(4): c.move_to(560, FLOOR - 20); c.line_to(560 + math.cos(a * 1.57) * 40 * k, FLOOR - 20 + math.sin(a * 1.57) * 40 * k); rgb(c, YEL); c.set_line_width(5); c.stroke()
    manual_man(c, t); book(c, t, zi)
    zx, zy = zi["head"]
    zfx.bubble(c, zx - 30, zy - 220, "?", t, 1.8, 2.8, 80)
    zfx.bubble(c, zx - 30, zy - 220, "!!", t, 4.6, 5.6, 80)
    zfx.bubble(c, (SX0 + SX1) / 2, FLOOR - SH - 160, "creeeak…", t, 4.6, 5.8, 40, (1, 0.95, 0.85))
    if 14.3 <= t < 15.0: zfx.puff(c, (SX0 + SX1) / 2, FLOOR - 60, t, 14.3, 200)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["One screw", "left over…"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e19_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
