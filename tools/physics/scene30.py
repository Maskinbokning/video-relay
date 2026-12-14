"""ZIG ep24: "When the waiter says 'Enjoy your meal' and you say 'You too!'…" — restaurant.
Frame 0: MIA (waiter) has just put the plate down ("Enjoy your meal!") and ZIG is mid-"You too!", hand up, blushing.
He freezes, sweats, the floor opens and ZIG + chair sink out of sight. MIA leans over the hole: "Sir?". ZIG pops back up
with a napkin on, composed. MIA brings cake: "Enjoy!" — ZIG, lips pressed shut, only a proud thumbs up. MIA leaves:
"Have a great day!" — ZIG: "You too!"… correct this time, proud – then she adds "…it's my birthday!" ZIG: "You too!" → sinks
again = loop. 1080x1920 @30, 12 s story + 2 s FOLLOW."""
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
TT = FLOOR - 330
ZX = 330          # ZIG seated, faces right (towards MIA)
MX = 820          # MIA standing, faces left
zig = Char("zig", 1.6)
mia = Char("mia", 1.6)
RED = (0.85, 0.2, 0.2)

def sink(t):
    """how far (px) ZIG + chair have dropped through the floor"""
    if t < 2.2: return 0
    if t < 3.2: return 760 * ease_in(seg(t, 2.2, 3.2))
    if t < 4.6: return 760
    if t < 5.0: return 760 * (1 - back_out(seg(t, 4.6, 5.0), 1.4))
    if t < 11.0: return 0
    return 760 * ease_in(seg(t, 11.0, 11.9))

def hole(t):
    """trapdoor opening 0..1"""
    if 1.9 <= t < 5.2: return smooth(seg(t, 1.9, 2.2)) * (1 - smooth(seg(t, 5.0, 5.2)))
    if t >= 10.8: return smooth(seg(t, 10.8, 11.1))
    return 0

def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.96, 0.9, 0.8)); c.fill()
    # wainscot + stripes
    c.rectangle(-3000, FLOOR - 420, 9000, 420); rgb(c, (0.62, 0.22, 0.2)); c.fill()
    c.rectangle(-3000, FLOOR - 430, 9000, 14); rgb(c, (0.4, 0.14, 0.12)); c.fill()
    # framed picture + lamp
    rounded(c, 430, FLOOR - 1150, 260, 190, 6); rgb(c, (0.85, 0.7, 0.35)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.rectangle(455, FLOOR - 1125, 210, 140); rgb(c, (0.55, 0.75, 0.85)); c.fill()
    c.move_to(455, FLOOR - 985); c.line_to(530, FLOOR - 1070); c.line_to(590, FLOOR - 1010); c.line_to(665, FLOOR - 1090); c.line_to(665, FLOOR - 985); c.close_path(); rgb(c, (0.3, 0.55, 0.35)); c.fill()
    c.move_to(110, FLOOR - 1500); c.line_to(110, FLOOR - 1180); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.move_to(40, FLOOR - 1120); c.line_to(180, FLOOR - 1120); c.line_to(140, FLOOR - 1190); c.line_to(80, FLOOR - 1190); c.close_path(); rgb(c, (0.95, 0.75, 0.3)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # floor
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.55, 0.38, 0.26)); c.fill()
    for x in range(-900, 2000, 140):
        c.move_to(x, FLOOR); c.line_to(x - 60, FLOOR + 600); c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(3); c.stroke()

def floor_front(c, t):
    """floor drawn again in front of the sinking ZIG; with the dark hole under him"""
    h = hole(t)
    c.save()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.55, 0.38, 0.26)); c.fill()
    for x in range(-900, 2000, 140):
        c.move_to(x, FLOOR); c.line_to(x - 60, FLOOR + 600); c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(3); c.stroke()
    if h > 0:
        c.save(); c.translate(ZX - 10, FLOOR + 30); c.scale(1, 0.22)
        c.arc(0, 0, 230 * h, 0, 6.28); rgb(c, (0.05, 0.04, 0.06)); c.fill_preserve(); rgb(c, INK); c.set_line_width(10); c.stroke()
        c.restore()
    c.restore()

def table(c, t):
    # tablecloth table between them
    c.rectangle(470, TT, 300, 30); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.move_to(470, TT + 30); c.line_to(450, TT + 190); c.line_to(790, TT + 190); c.line_to(770, TT + 30); c.close_path()
    rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.rectangle(605, TT + 190, 30, FLOOR - TT - 190); rgb(c, (0.3, 0.2, 0.15)); c.fill()
    # plate with spaghetti
    c.save(); c.translate(560, TT - 8); c.scale(1, 0.28); c.arc(0, 0, 70, 0, 6.28); c.restore(); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.save(); c.translate(560, TT - 22); c.scale(1, 0.5); c.arc(0, 0, 40, math.pi, 0); c.restore(); rgb(c, (0.98, 0.82, 0.45)); c.fill()
    c.arc(552, TT - 36, 9, 0, 6.28); rgb(c, (0.85, 0.2, 0.15)); c.fill()
    # cake (arrives at 6.4)
    if t >= 6.6:
        cake(c, 700, TT - 6)
    # candle glass
    c.rectangle(660, TT - 70, 26, 64); c.set_source_rgba(0.8, 0.9, 1, 0.6); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()

def cake(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-46, -70, 92, 70); rgb(c, (0.98, 0.85, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.rectangle(-46, -70, 92, 16); rgb(c, (0.95, 0.4, 0.55)); c.fill()
    c.move_to(0, -70); c.line_to(0, -96); rgb(c, (0.3, 0.5, 0.9)); c.set_line_width(6); c.stroke()
    c.arc(0, -104, 7, 0, 6.28); rgb(c, (1, 0.75, 0.2)); c.fill()
    c.restore()

def chair(c, x, y):
    c.rectangle(x - 96, y - 560, 26, 400); rgb(c, (0.45, 0.28, 0.18)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, x - 96, y - 185, 180, 26, 8); rgb(c, (0.55, 0.34, 0.22)); c.fill_preserve(); rgb(c, INK); c.stroke()
    for xx in (x - 86, x + 56): c.rectangle(xx, y - 160, 18, 160); rgb(c, (0.45, 0.28, 0.18)); c.fill()

def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=ZX, face=1, lLh=86, lLk=-84, lRh=82, lRk=-80))
    if t < 0.45:
        p.update(dict(eyes="happy", mouth="smile", aRs=60, aRe=40, lean=4))
    elif t < 1.5:          # "You too!" – waving, cheerful
        p.update(dict(eyes="happy", mouth="gape", mopen=0.6, aRs=150, aRe=20, handR="open" if False else "relax", lean=4))
    elif t < 2.3:        # realises
        p.update(dict(eyes="wide", esc=1.5, mouth="o", sweat=1, blush=1, aRs=40, aRe=60, lean=-4))
    elif t < 5.0:        # sinking – arms up
        p.update(dict(eyes="squeeze", mouth="gape", mopen=0.8, aRs=170, aRe=10, aLs=160, aLe=10, blush=1))
    elif t < 6.4:        # back up, napkin on, composed
        p.update(dict(eyes="smug", lid=0.5, mouth="flat", aRs=30, aRe=50, lean=2))
    elif t < 8.0:        # cake – lips pressed, proud thumbs up
        p.update(dict(eyes="squeeze" if t < 7.0 else "smug", mouth="flat", aRs=110, aRe=60, handR="fist", sweat=1 if t < 7.0 else 0, lean=4))
    elif t < 9.6:        # "You too!" to "Have a great day!" – correct! proud
        p.update(dict(eyes="happy", mouth="smile", aRs=160, aRe=20, handR="fist", aLs=40, aLe=40))
    elif t < 10.8:       # "…it's my birthday!" → "You too!"
        p.update(dict(eyes="happy", mouth="gape", mopen=0.6, aRs=150, aRe=20))
    else:                # sinks again
        p.update(dict(eyes="wide", esc=1.5, mouth="o", blush=1, sweat=1, aRs=170, aRe=10, aLs=160, aLe=10))
    return p

def mia_pose(t):
    p = dict(DEFAULT); p.update(dict(x=MX, face=-1))
    if t < 1.6:
        p.update(dict(eyes="happy", mouth="smile", aRs=60, aRe=60, lean=6))
    elif t < 3.6:
        p.update(dict(eyes="open", mouth="flat", brow=-0.5, lean=0))
    elif t < 5.2:        # leans over the hole
        p.update(dict(eyes="wide", mouth="o", lean=34, aRs=50, aRe=30))
    elif t < 6.0:
        p.update(dict(eyes="open", mouth="flat", lean=6))
    elif t < 8.0:        # brings the cake
        k = smooth(seg(t, 6.0, 6.6)); p["x"] = MX - 40 * k
        p.update(dict(eyes="happy", mouth="smile", aRs=70, aRe=50, lean=8))
    elif t < 11.0:       # waving goodbye
        p.update(dict(eyes="happy", mouth="smile", aRs=150, aRe=20))
    else:
        p.update(dict(eyes="wide", mouth="o", lean=20))
    return p

SHOTS = [(0.0, (1.5, 560, 1040)), (1.7, (1.5, 560, 1040)), (2.3, (1.3, 560, 1080)), (5.4, (1.3, 560, 1080)),
         (6.0, (1.5, 560, 1040)), (11.0, (1.5, 560, 1040)), (11.6, (1.35, 560, 1070)), (99, (1.35, 560, 1070))]
def cam(t):
    for (a, A), (b, B) in zip(SHOTS, SHOTS[1:]):
        if a <= t < b:
            k = smooth(seg(t, a, b)); return tuple(lerp(x, y, k) for x, y in zip(A, B))
    return SHOTS[-1][1]

def frame(c, t):
    z, cx, cy = cam(t)
    sh = 7 if (2.2 <= t < 2.6 or 4.6 <= t < 4.9 or 11.0 <= t < 11.3) else 0
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx + math.sin(t * 90) * sh, -cy)
    room(c, t)
    mi = mia.draw(c, mia_pose(t), FLOOR, t)
    # ZIG + chair (sink)
    d = sink(t)
    c.save(); c.translate(0, d)
    chair(c, ZX, FLOOR)
    zi = zig.draw(c, zig_pose(t), FLOOR, t)
    if 5.0 <= t < 6.6:   # napkin bib
        hx, hy = zi["head"]
        c.move_to(hx - 10, hy + 70); c.line_to(hx + 70, hy + 70); c.line_to(hx + 30, hy + 170); c.close_path(); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.restore()
    floor_front(c, t)
    table(c, t)
    hx, hy = zi["head"]; hy += d
    mx_, my_ = mi["head"]
    zfx.bubble(c, mx_ - 190, my_ - 200, "Enjoy your meal!", t, -0.3, 1.3, 44)
    zfx.bubble(c, hx + 40, hy - 210, "You too!", t, 0.45, 1.7, 64, (1, 0.9, 0.5))
    zfx.bubble(c, hx + 60, hy - 200, "…", t, 1.7, 2.2, 60)
    zfx.bubble(c, mx_ - 120, my_ - 180, "Sir…?", t, 3.4, 4.6, 56)
    zfx.bubble(c, hx + 60, hy - 200, "Ahem.", t, 5.1, 6.0, 54)
    zfx.bubble(c, mx_ - 120, my_ - 200, "Enjoy!", t, 6.4, 7.2, 56)
    zfx.bubble(c, hx + 80, hy - 200, "👍", t, 7.2, 8.0, 60) if False else zfx.bubble(c, hx + 80, hy - 200, "…!", t, 7.2, 8.0, 56)
    zfx.bubble(c, mx_ - 190, my_ - 200, "Have a great day!", t, 8.0, 8.9, 42)
    zfx.bubble(c, hx + 40, hy - 210, "You too!", t, 8.6, 9.6, 60, (0.7, 0.95, 0.6))
    zfx.bubble(c, mx_ - 190, my_ - 200, "It's my birthday!", t, 9.6, 10.4, 42)
    zfx.bubble(c, hx + 40, hy - 210, "You too!", t, 10.2, 11.2, 64, (1, 0.9, 0.5))
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["When the waiter says", "'enjoy' and you say…"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e24_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
