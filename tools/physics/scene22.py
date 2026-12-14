"""ZIG ep16 (VUXEN 4.0): 'Group photo. How hard can it be?' — park, phone on a tripod with a self-timer.
Try 1: REX blinks. Try 2: MIA looks at her phone. Try 3: ZIG trips into the shot. Try 4: STORAGE FULL.
Then REX just takes a selfie. Clear staging, calm pace. 1080x1920 @30, 17.5 s (15 s story + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import scene13 as S13
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
PHONE = (920, FLOOR - 420)            # phone on tripod (screen centre)
POSE_X = {"zig": 590, "mia": 420, "rex": 250}
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

# timeline: (press, flash, kind)
TRIES = [(0.4, 2.4, "blink"), (3.7, 5.7, "phone"), (6.9, 8.9, "trip"), (10.0, 12.0, "full")]
def try_at(t):
    for i, (p, f, k) in enumerate(TRIES):
        nxt = TRIES[i + 1][0] if i + 1 < len(TRIES) else 99
        if p <= t < nxt: return i, p, f, k
    return None

def zig_x(t):
    """ZIG walks between the phone (x 820) and his spot (520)."""
    for p, f, k in TRIES:
        if p - 0.6 <= t < p: return lerp(POSE_X["zig"], 820, smooth(seg(t, p - 0.6, p - 0.1)))
        if p <= t < p + 0.35: return 820
        if p + 0.35 <= t < f - 0.5: return lerp(820, POSE_X["zig"], smooth(seg(t, p + 0.35, f - 0.6)))
    if t < 0.4: return 820
    return POSE_X["zig"]

def snap_photo(c, t, kind, cx=None):
    """draws the group exactly as captured at a flash (world coords)"""
    draw_people(c, {"blink": 2.4, "phone": 5.7, "trip": 8.9, "full": 12.0, "selfie": 13.8}[kind], snapshot=True)

# ---------------- poses ----------------
def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=zig_x(t), face=1, eyes="happy", mouth="big"))
    tr = try_at(t)
    moving = abs(zig_x(t + 0.03) - zig_x(t)) > 0.5
    if moving:
        p["face"] = 1 if zig_x(t + 0.03) > zig_x(t) else -1; walk(p, t * 18, 30); p["lean"] = 12; p["eyes"], p["mouth"] = "open", "smile"
    if tr and tr[1] <= t < tr[1] + 0.35:   # pressing the timer button
        p["face"] = 1; p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (PHONE[0] - 20, PHONE[1])); p["handR"] = "point"; p["eyes"] = "open"
    if not moving and not (tr and tr[1] <= t < tr[1] + 0.35) and t >= 0.4:
        p["face"] = -1; p["aRs"], p["aRe"], p["handR"] = 150, -20, "thumb"; p["view"] = "front"   # posing
    # reactions after each flash
    for p0, f, k in TRIES:
        if f <= t < f + 1.2 and k != "trip":
            p.update(dict(view="side", face=-1, eyes="squeeze", mouth="flat", aRs=10, aRe=-8, handR="relax"))
            if k == "full": p.update(dict(eyes="wide", esc=1.3, mouth="gape", mopen=0.6))
    # try 3: trips on the way back and lands flat in front at the flash
    if 8.3 <= t < 10.0:
        k = seg(t, 8.3, 8.9)
        p.update(dict(view="side", face=-1, eyes="squeeze", mouth="gape", mopen=0.6))
        p["x"] = lerp(640, 470, k); p["rot"] = -85 * ease_in(k); p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 170, 0, 165, 0
        if t >= 9.2: p["rot"] = lerp(-85, 0, smooth(seg(t, 9.2, 9.7))); p["x"] = lerp(470, 560, seg(t, 9.2, 9.7))
    if 12.0 <= t < 12.9:   # walks to the phone
        p.update(dict(view="side", face=1)); p["x"] = lerp(POSE_X["zig"], 820, smooth(seg(t, 12.0, 12.8))); walk(p, t * 16, 26)
    if 12.9 <= t < 13.6:   # holds the phone up: STORAGE FULL
        p.update(dict(view="side", face=-1, x=820, eyes="squeeze", mouth="flat")); p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"
    if t >= 13.6:   # back into REX's selfie, half out of frame
        p.update(dict(view="front", face=-1, eyes="wide", esc=1.2, mouth="o")); p["x"] = lerp(820, 600, smooth(seg(t, 13.6, 13.9)))
        if t >= 14.1: p.update(dict(eyes="happy", esc=1.0, mouth="big"))
    return p

def mia_pose(t):
    p = dict(DEFAULT); p.update(dict(x=POSE_X["mia"], face=1, view="front", eyes="happy", mouth="big"))
    p["aLs"], p["aLe"], p["handL"] = 160, -30, "wave" if False else "open"
    if 3.0 <= t < 5.9:   # checks her phone right as the timer runs
        p.update(dict(view="side", face=1, eyes="open", mouth="smile", lookY=0.8)); p["aRs"], p["aRe"], p["handR"] = 70, -100, "grab"; p["lean"] = 14
    if 5.7 <= t < 6.9: p.update(dict(view="side", face=1, eyes="wide", esc=1.2, mouth="o", lookY=0, lean=0))
    if 12.0 <= t < 13.6: p.update(dict(eyes="squeeze", mouth="flat")); p["aLs"], p["aLe"] = 10, -8
    if t >= 13.6: p.update(dict(view="front", eyes="happy", mouth="big"))
    return p

def rex_pose(t):
    p = dict(DEFAULT); p.update(dict(x=POSE_X["rex"], face=1, view="front", eyes="smug", mouth="smile", lid=0.2))
    p["aRs"], p["aRe"], p["handR"] = 140, -40, "thumb"
    if 2.25 <= t < 2.6: p.update(dict(eyes="squeeze"))               # blinks exactly at the flash
    if 2.6 <= t < 3.6: p.update(dict(eyes="open", lid=0, mouth="o"))
    if 12.0 <= t < 13.0: p.update(dict(eyes="squeeze", mouth="flat")); p["aRs"], p["aRe"] = 10, -8
    if t >= 13.0:   # just takes a selfie
        p.update(dict(view="side", face=1, eyes="smug", mouth="big", lid=0.2)); p["x"] = lerp(POSE_X["rex"], 360, smooth(seg(t, 13.0, 13.4)))
        p["aRs"], p["aRe"], p["handR"] = 120, 10, "grab"
    return p

def draw_people(c, t, snapshot=False):
    infos = {}
    for name, ch, fn in (("rex", rex, rex_pose), ("mia", mia, mia_pose), ("zig", zig, zig_pose)):
        infos[name] = ch.draw(c, fn(t), FLOOR, t)
    if 3.0 <= t < 5.9:
        hx, hy = infos["mia"]["handR"]; S13.big_phone(c, hx + 6, hy - 26, 0.2, (0.6, 0.85, 1.0))
    if t >= 13.0:
        hx, hy = infos["rex"]["handR"]; S13.big_phone(c, hx + 10, hy - 10, -0.2, (0.6, 0.85, 1.0))
    return infos

# ---------------- set ----------------
def park(c, t):
    g = cairo.LinearGradient(0, -400, 0, FLOOR); g.add_color_stop_rgb(0, 0.5, 0.76, 0.98); g.add_color_stop_rgb(1, 0.85, 0.94, 1.0)
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); c.set_source(g); c.fill()
    for i, (x, w_, h) in enumerate(((-300, 700, 260), (300, 900, 200), (900, 700, 300))):   # hills
        c.save(); c.translate(x + w_ / 2, FLOOR); c.scale(w_ / 2, h); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
        rgb(c, (0.55, 0.78, 0.45) if i % 2 else (0.5, 0.74, 0.42)); c.fill()
    for tx in (-120, 1150):
        c.rectangle(tx - 22, FLOOR - 520, 44, 520); rgb(c, (0.5, 0.35, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        for dx, dy, r in ((0, -640, 190), (-130, -540, 140), (130, -540, 140)):
            c.arc(tx + dx + math.sin(t + tx) * 4, FLOOR + dy, r, 0, 6.28); rgb(c, (0.36, 0.66, 0.34)); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.42, 0.66, 0.34)); c.fill()
    rnd = random.Random(2)
    for i in range(70):
        x = rnd.uniform(-600, 1700); y = FLOOR + rnd.uniform(10, 500)
        c.move_to(x, y); c.line_to(x + 6, y - 18); c.set_source_rgba(0.2, 0.4, 0.2, 0.5); c.set_line_width(3); c.stroke()

def tripod(c, t):
    x, y = PHONE
    for dx in (-60, 0, 60):
        c.move_to(x, y + 70); c.line_to(x + dx, FLOOR); rgb(c, INK); c.set_line_width(7); c.stroke()
    # phone (side view facing left: we see its back + a red REC dot), countdown on top
    rounded(c, x - 18, y - 70, 36, 140, 8); rgb(c, (0.15, 0.15, 0.18)); c.fill()
    c.arc(x - 10, y - 50, 6, 0, 6.28); rgb(c, (0.4, 0.4, 0.45)); c.fill()

def countdown(c, t):
    tr = try_at(t)
    if not tr: return
    i, p, f, k = tr
    for n, tt in ((3, f - 1.5), (2, f - 1.0), (1, f - 0.5)):
        if tt <= t < tt + 0.5:
            if k == "full" and n == 1: pass
            zfx.bubble(c, PHONE[0], PHONE[1] - 200, str(n), t, tt, tt + 0.5, 80, YEL)

def flash(c, t):
    for p, f, k in TRIES[:3]:
        u = seg(t, f, f + 0.35)
        if 0 < u < 1: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, (1 - u) * 0.9); c.fill()
    u = seg(t, 13.8, 14.15)
    if 0 < u < 1: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, (1 - u) * 0.9); c.fill()

_snaps = {}
def photo_card(c, t):
    """screen-space photo result after each flash"""
    items = [(2.6, 3.6, "blink", "REX blinked."), (5.9, 6.9, "phone", "MIA was on her phone."), (9.0, 10.0, "trip", "…ZIG."), (14.1, 15.0, "selfie", "PERFECT.")]
    for t0, t1, kind, label in items:
        if not (t0 <= t < t1): continue
        if kind not in _snaps:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 700, 520); cc = cairo.Context(s)
            cc.translate(350, 270); cc.scale(0.62, 0.62); cc.translate(-520, -(FLOOR - 360))
            park(cc, 0); draw_people(cc, {"blink": 2.4, "phone": 5.75, "trip": 8.95, "selfie": 13.85}[kind])
            _snaps[kind] = s
        k = max(0.05, back_out(seg(t, t0, t0 + 0.25), 1.5))
        c.save(); c.translate(W / 2, 1040); c.rotate(-0.04 if kind != "selfie" else 0.03); c.scale(k, k)
        rounded(c, -380, -320, 760, 700, 14); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
        c.save(); c.translate(-350, -290); c.set_source_surface(_snaps[kind], 0, 0); c.paint(); c.restore()
        c.rectangle(-350, -290, 700, 520); rgb(c, INK); c.set_line_width(4); c.stroke()
        zfx.font(c, 52); e = c.text_extents(label); c.move_to(-e.width / 2 - e.x_bearing, 310)
        rgb(c, (0.85, 0.15, 0.2) if kind != "selfie" else (0.15, 0.6, 0.25)); c.show_text(label)
        if kind != "selfie":   # big red X
            c.move_to(250, -260); c.line_to(330, -180); c.move_to(330, -260); c.line_to(250, -180); rgb(c, (0.9, 0.15, 0.2)); c.set_line_width(16); c.stroke()
        else:
            c.save(); c.translate(290, -220)
            c.move_to(0, 24); c.curve_to(-44, -6, -24, -44, 0, -20); c.curve_to(24, -44, 44, -6, 0, 24); rgb(c, (0.9, 0.2, 0.3)); c.fill(); c.restore()
        c.restore()

def storage_full(c, t):
    if 12.0 <= t < 12.9: zfx.bubble(c, PHONE[0] - 60, PHONE[1] - 210, "STORAGE FULL", t, 12.0, 12.9, 50, (1, 0.85, 0.85))
    if not (12.9 <= t < 13.6): return
    k = max(0.05, back_out(seg(t, 12.9, 13.15), 1.5))
    c.save(); c.translate(W / 2, 1000); c.scale(k, k)
    rounded(c, -260, -420, 520, 840, 46); rgb(c, (0.1, 0.1, 0.12)); c.fill()
    rounded(c, -236, -390, 472, 780, 28); rgb(c, (0.95, 0.95, 0.97)); c.fill()
    zfx.font(c, 52);
    for i, s_ in enumerate(("Storage full.", "Delete 4,382", "photos?")):
        e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing, -60 + i * 66); rgb(c, INK if i else (0.85, 0.15, 0.2)); c.show_text(s_)
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.0, 12.0, (1.12, 590, 1110), (1.14, 590, 1110)),
    (12.0, 13.0, (1.14, 620, 1110), (1.16, 640, 1110)),
    (13.0, 99.0, (1.14, 580, 1110), (1.18, 580, 1110)),
]
def cam(t):
    for s in SHOTS:
        if s[0] <= t < s[1]:
            k = smooth(seg(t, s[0], s[1])); return tuple(lerp(a, b, k) for a, b in zip(s[2], s[3]))
    return SHOTS[-1][3]
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def frame(c, t):
    z, cx, cy = cam(t)
    sh = (1 - seg(t, 8.9, 9.25)) * 14 if 8.9 <= t < 9.25 else 0
    c.save(); world(c, z, cx + math.sin(t * 90) * sh, cy)
    park(c, t); tripod(c, t)
    draw_people(c, t)
    countdown(c, t); storage_full(c, t)
    c.restore()
    flash(c, t); photo_card(c, t)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Group photo.", "How hard can it be?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e16_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
