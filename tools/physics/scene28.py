"""ZIG ep22 (VUXEN 4.0 + 'When you…' + loop): 'When the seat in front of you reclines…' — airplane.
Frame 0: REX (asleep, mask) is fully reclined into ZIG, ZIG's laptop pinched. ZIG taps the seat: REX reclines even
more. ZIG reclines his own seat in revenge… CRUNCH behind him: it's MIA (his boss) — her laptop shows
'ZIG – PERFORMANCE REVIEW'. She types 'NEEDS IMPROVEMENT'. ZIG snaps upright with a stiff thumbs-up, and is
squished again exactly like frame 0 (loop). 1080x1920 @30, 17.5 s."""
import cairo, math, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
CUSH = FLOOR - 170
BL = 470                      # backrest length
SEATS = {"rex": 300, "zig": 720, "mia": 1140}   # hip x; pivot = x + 55
zig = Char("zig", 1.6); rex = Char("rex", 1.6); mia = Char("mia", 1.6)
SEATCOL = (0.2, 0.33, 0.58)

def rex_rec(t):
    r = 38
    if 2.0 <= t < 2.9: r += 9 * math.sin(seg(t, 2.0, 2.9) * math.pi)   # snore-shuffle: even MORE
    return r

def zig_rec(t):
    if t < 4.4: return 0
    if t < 5.1: return 30 * ease_out(seg(t, 4.4, 5.1))
    if t < 9.3: return 30
    if t < 9.6: return 30 * (1 - seg(t, 9.3, 9.6))
    return 0

def pivot(name): return (SEATS[name] + 55, CUSH)
def back_top(name, rec, frac=1.0):
    px, py = pivot(name); a = math.radians(rec)
    return (px + math.sin(a) * BL * frac, py - math.cos(a) * BL * frac)

# ---------------- set ----------------
def cabin(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.9, 0.91, 0.93)); c.fill()
    # overhead bins
    c.rectangle(-3000, FLOOR - 1060, 9000, 170); rgb(c, (0.82, 0.84, 0.88)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for x in range(-200, 2400, 360):
        c.move_to(x, FLOOR - 1060); c.line_to(x, FLOOR - 890); c.stroke()
        rounded(c, x + 150, FLOOR - 930, 60, 14, 6); rgb(c, (0.6, 0.62, 0.66)); c.fill(); rgb(c, INK)
    # windows
    for x in range(-120, 2400, 360):
        c.save(); c.translate(x + 200, FLOOR - 640); c.scale(1, 1.35)
        c.arc(0, 0, 52, 0, 6.28); c.restore(); rgb(c, (0.55, 0.78, 0.95)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.save(); c.translate(x + 200, FLOOR - 640); c.scale(1, 1.35)
        c.move_to(-30, 20); c.curve_to(-10, 0, 10, 10, 34, -6); c.restore(); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10); c.stroke()
    c.rectangle(-3000, FLOOR - 30, 9000, 30); rgb(c, (0.75, 0.77, 0.8)); c.fill()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.25, 0.3, 0.45)); c.fill()

def backrest(c, name, rec):
    px, py = pivot(name)
    c.save(); c.translate(px, py); c.rotate(math.radians(rec))
    rounded(c, -34, -BL, 68, BL + 20, 28); rgb(c, SEATCOL); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    rounded(c, -40, -BL - 10, 80, 90, 26); rgb(c, (0.95, 0.95, 0.97)); c.fill_preserve(); rgb(c, INK); c.stroke()   # headrest cover
    c.restore()

def cushion(c, name):
    x = SEATS[name]
    rounded(c, x - 120, CUSH - 6, 210, 44, 16); rgb(c, SEATCOL); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.rectangle(x - 40, CUSH + 38, 24, FLOOR - CUSH - 38); rgb(c, (0.45, 0.47, 0.52)); c.fill()
    c.move_to(x - 110, FLOOR - 4); c.line_to(x + 60, FLOOR - 4); rgb(c, INK); c.set_line_width(10); c.stroke()

def armrest(c, name, t, button=False):
    x = SEATS[name]
    rounded(c, x - 20, CUSH - 110, 110, 26, 12); rgb(c, (0.5, 0.53, 0.58)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.rectangle(x + 60, CUSH - 90, 18, 90); rgb(c, (0.5, 0.53, 0.58)); c.fill()
    if button:
        c.arc(x + 70, CUSH - 112, 9, 0, 6.28); rgb(c, (0.95, 0.8, 0.2) if 4.1 <= t < 4.6 else (0.85, 0.85, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()

def tray_and_laptop(c, owner, rec, lid_deg, screen=None, sub=None, crushed=0.0):
    """tray hangs from the BACK of `owner`'s backrest; laptop on it, screen facing right."""
    a = math.radians(rec)
    px, py = pivot(owner)
    hx = px + math.sin(a) * BL * 0.42 + math.cos(a) * 34; hy = py - math.cos(a) * BL * 0.42 + math.sin(a) * 34
    c.save(); c.translate(hx, hy); c.rotate(a * 0.55)
    rounded(c, 0, -6, 200, 16, 5); rgb(c, (0.6, 0.62, 0.66)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # laptop base
    rounded(c, 18, -24, 165, 18, 4); rgb(c, (0.82, 0.84, 0.88)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # lid hinged at (24,-20), angle measured from the base toward +x … lid_deg 0 = closed flat
    c.save(); c.translate(22, -24); c.rotate(-math.radians(lid_deg))
    L = 160 * (1 - 0.15 * crushed)
    rounded(c, 0, -14, L, 14, 3); rgb(c, (0.82, 0.84, 0.88)); c.fill_preserve(); rgb(c, INK); c.stroke()
    if lid_deg > 15:
        c.rectangle(8, 0, L - 16, 6); rgb(c, (0.45, 0.75, 1.0)); c.fill()
    if screen and lid_deg > 40:
        # screen surface (faces the reader on the right): draw readable panel perpendicular-ish
        c.restore(); c.restore()
        return (hx, hy, a)
    c.restore(); c.restore()
    return (hx, hy, a)

def mia_screen(c, t, hx, hy):
    """big readable laptop screen shown as an inset bubble next to MIA's laptop"""
    k = smooth(seg(t, 6.3, 6.7)) * (1 - smooth(seg(t, 9.0, 9.3)))
    if k <= 0: return
    c.save(); c.translate(hx - 160, hy + 90); c.scale(k, k)
    rounded(c, -10, -10, 330, 220, 18); rgb(c, (0.2, 0.21, 0.24)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, 6, 6, 298, 160, 8); rgb(c, WHITE); c.fill()
    zfx.font(c, 30); rgb(c, INK); c.move_to(20, 46); c.show_text("ZIG –")
    c.move_to(20, 84); c.show_text("PERFORMANCE")
    c.move_to(20, 122); c.show_text("REVIEW")
    if t >= 7.6:
        txt = "NEEDS IMPROVEMENT"[:int((t - 7.6) * 14)]
        zfx.font(c, 24); c.move_to(20, 156); rgb(c, (0.85, 0.15, 0.15)); c.show_text(txt)
    # crack across the screen (ZIG's seat crunched it)
    c.move_to(200, 6); c.line_to(176, 60); c.line_to(214, 92); c.line_to(186, 166); rgb(c, INK, 0.7); c.set_line_width(3); c.stroke()
    c.restore()

# ---------------- characters ----------------
def rex_pose(t):
    p = dict(DEFAULT); p.update(dict(x=SEATS["rex"], face=-1, lLh=86, lLk=-84, lRh=82, lRk=-80, eyes="closed", mouth="o" if math.sin(t * 3) > 0 else "flat",
                                     lean=-rex_rec(t) * 0.92, aLs=20, aLe=60, aRs=10, aRe=70))
    return p

def zig_pose(t):
    zr = zig_rec(t)
    squish = 1.0 if (t < 4.4 or t >= 12.2) else 0.0
    p = dict(DEFAULT); p.update(dict(x=SEATS["zig"], face=-1, lLh=86, lLk=-84, lRh=82, lRk=-80, eyes="squeeze", mouth="squish",
                                     lean=-zr * 0.92 - 6 * squish, tilt=-8 * squish, aRs=70, aRe=40, aLs=60, aLe=50, handR="flat", handL="flat"))
    if 1.3 <= t < 3.0:   # polite tap on REX's seat
        tx, ty = back_top("rex", rex_rec(t), 0.75)
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (tx + 30, ty)); p["handR"] = "point"
        p.update(dict(eyes="open", mouth="flat", browY=-4))
        if t >= 2.0: p.update(dict(eyes="squeeze", mouth="squish"))
    elif 3.0 <= t < 4.4:   # idea – the recline button
        p.update(dict(eyes="smug", lid=0.35, mouth="smug", look=0.6, lookY=0.6))
        if t >= 3.8:
            p["aLs"], p["aLe"] = zig.arm_ik(p, FLOOR, "L", (SEATS["zig"] + 70, CUSH - 120)); p["handL"] = "point"
    elif 4.4 <= t < 5.6:   # aaah
        p.update(dict(eyes="happy", mouth="big", aRs=150, aRe=30, aLs=150, aLe=30, handR="open", handL="open"))
    elif 5.6 <= t < 6.2:   # CRUNCH – freezes
        p.update(dict(eyes="wide", esc=1.35, mouth="o", aRs=20, aRe=20, aLs=20, aLe=20, curl="excl", curl_t=5.6))
    elif 6.2 <= t < 9.3:   # looks back over the seat at MIA, sweating
        p.update(dict(face=-1, hview="front", eyes="wide", esc=1.3, mouth="gape", mopen=0.4, sweat=0.8, aRs=20, aRe=20, aLs=20, aLe=20))
    elif 9.3 <= t < 12.2:   # snaps upright – stiff thumbs up backwards
        p.update(dict(hview="front", eyes="wide", mouth="grin", sweat=0.6, aRs=-120, aRe=10, handR="thumb", aLs=20, aLe=40, lean=0))
    else:   # squished again = frame 0
        pass
    return p

def mia_pose(t):
    p = dict(DEFAULT); p.update(dict(x=SEATS["mia"], face=-1, lLh=86, lLk=-84, lRh=82, lRk=-80, eyes="open", mouth="flat",
                                     aRs=70, aRe=40, aLs=60, aLe=50, handR="flat", handL="flat", lean=4))
    if t >= 5.6: p.update(dict(eyes="wide", mouth="o"))
    if t >= 6.4: p.update(dict(eyes="smug", lid=0.55, mouth="flat", browY=6))
    if 7.5 <= t < 9.0:   # types the verdict
        k = math.sin(t * 30) * 8; p.update(dict(aRs=70 + k, aLs=60 - k))
    return p

def sleep_mask(c, info):
    hx, hy = info["head"]
    c.save(); c.translate(hx - 6, hy - 6); c.rotate(math.radians(-rex_rec(0) * 0.0))
    rounded(c, -62, -22, 124, 40, 18); rgb(c, (0.95, 0.55, 0.7)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.restore()

# ---------------- camera ----------------
SHOTS = [(0.0, (1.4, 570, 1085)), (5.4, (1.4, 570, 1085)), (6.2, (1.4, 960, 1085)), (8.8, (1.4, 960, 1085)),
         (9.4, (1.4, 570, 1085)), (99, (1.4, 570, 1085))]
def cam(t):
    for (a, A), (b, B) in zip(SHOTS, SHOTS[1:]):
        if a <= t < b:
            k = smooth(seg(t, a, b)); return tuple(lerp(x, y, k) for x, y in zip(A, B))
    return SHOTS[-1][1]

def frame(c, t):
    z, cx, cy = cam(t)
    sh = 9 if (5.6 <= t < 5.85 or 9.3 <= t < 9.45) else 0
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx + math.sin(t * 90) * sh, -cy)
    cabin(c, t)
    rr, zr = rex_rec(t), zig_rec(t)
    # back to front: MIA's seat, ZIG's seat, REX's seat (each backrest behind its passenger)
    backrest(c, "mia", 0); cushion(c, "mia")
    mi = mia.draw(c, mia_pose(t), FLOOR, t)
    backrest(c, "zig", zr); cushion(c, "zig")
    # MIA's laptop: on the tray hanging from ZIG's seat back
    lid_m = 100 - 75 * smooth(seg(zr, 18, 30))
    if t >= 4.4: tray_and_laptop(c, "zig", zr, lid_m, crushed=smooth(seg(zr, 18, 30)))
    armrest(c, "mia", t)
    zi = zig.draw(c, zig_pose(t), FLOOR, t)
    backrest(c, "rex", rr); cushion(c, "rex")
    ri = rex.draw(c, rex_pose(t), FLOOR, t)
    sleep_mask(c, ri)
    # ZIG's laptop on the tray hanging from REX's seat back – pinched
    lid_z = max(4, 70 - (rr - 30) * 4.5)
    if 9.3 <= t < 12.2: lid_z = 70
    if t >= 12.2: lid_z = lerp(70, max(4, 70 - (rr - 30) * 4.5), smooth(seg(t, 12.2, 12.6)))
    armrest(c, "zig", t, button=True); armrest(c, "rex", t)
    # bubbles
    rx, ry = ri["head"]; zx, zy = zi["head"]; mx, my = mi["head"]
    zfx.bubble(c, rx + 30, ry - 150, "Zzz", t, 0.2, 4.0, 52, (0.85, 0.92, 1.0))
    zfx.bubble(c, zx + 40, zy - 170, "…?", t, 1.4, 2.0, 60)
    zfx.bubble(c, zx + 20, zy - 170, "aaah ☺" if False else "aaah", t, 4.7, 5.5, 56, (1.0, 0.95, 0.7))
    zfx.bubble(c, 820, 860, "CRUNCH", t, 5.6, 6.3, 58, (1, 0.85, 0.5))
    zfx.bubble(c, rx + 30, ry - 150, "Zzz", t, 12.8, 15.0, 52, (0.85, 0.92, 1.0))
    mia_screen(c, t, mx, my)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["When the seat in front", "of you reclines…"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e22_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
