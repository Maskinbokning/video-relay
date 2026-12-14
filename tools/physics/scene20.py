"""ZIG ep14 (VUXEN 4.0): 'My reflection quit.' — getting ready for work, ZIG's mirror reflection refuses, hands in a
resignation letter, walks out of the mirror and goes on holiday. Clear staging, one action at a time.
1080x1920 @30, 17.5 s (story 15 s + 2.5 s follow card)."""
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
MX0, MX1, MY0, MY1 = 120, 620, FLOOR - 1180, FLOOR - 10     # full-length mirror
MIRROR_PLANE = 610
DOOR = (1260, 1560)
ZX = 820
zig = Char("zig", 1.6); rex = Char("rex", 1.6)
def K(t, **d): return (t, d)

# ---------------- poses ----------------
def tie_pose(p, t, x, face, char):
    """hands at the collar, tying the tie"""
    tgt = (x + face * 18 + math.sin(t * 9) * 8, FLOOR - 540)
    p["aRs"], p["aRe"] = char.arm_ik(p, FLOOR, "R", tgt); p["handR"] = "grab"
    tgt2 = (x + face * 4 - math.sin(t * 9) * 8, FLOOR - 525)
    p["aLs"], p["aLe"] = char.arm_ik(p, FLOOR, "L", tgt2); p["handL"] = "grab"

ZK = [
    K(0.0, x=ZX, face=-1, eyes="open", mouth="smile"),
    K(1.4, eyes="open", mouth="flat"),
    K(1.8, eyes="smug", lid=0.35, mouth="flat"),
    K(4.0, eyes="happy", lid=0, mouth="big"),
    K(5.4, eyes="wide", esc=1.3, mouth="gape", mopen=0.8, curl="excl", curl_t=5.5),
    K(7.0, eyes="wide", esc=1.2, mouth="o", mopen=0.4, curl="spiral"),
    K(10.6, eyes="wide", esc=1.4, mouth="gape", mopen=0.7, sweat=1),
    K(12.0, eyes="wide", esc=1.2, mouth="o", sweat=0),
    K(13.4, eyes="squeeze", esc=1.0, mouth="flat", curl="droop", curl_t=13.6),
]
def zig_pose(t):
    p = pose_at(ZK, t); p["x"] = ZX; p["face"] = -1
    if t < 1.4: tie_pose(p, t, ZX, -1, zig)
    if 1.4 <= t < 2.6:   # leans in to look closer
        k = math.sin(seg(t, 1.4, 2.6) * math.pi); p["lean"] = 18 * k
    if 2.6 <= t < 4.0:   # waves at the mirror
        p["aRs"], p["aRe"], p["handR"] = 160, -20 + math.sin(t * 14) * 25, "open"
    if 4.0 <= t < 5.4:   # jumping jacks
        k = abs(math.sin((t - 4.0) * math.pi * 1.4))
        p["aLs"], p["aLe"], p["aRs"], p["aRe"] = 20 + 150 * k, 0, 20 + 150 * k, 0; p["lLh"], p["lRh"] = -18 * k, 18 * k; p["bob"] = -30 * k
    if 9.4 <= t < 10.0: p["lean"] = -8            # gets patted on the shoulder
    if 10.6 <= t < 12.0:   # frantic waving at the empty mirror
        p["aRs"], p["aRe"], p["handR"] = 165, math.sin(t * 22) * 40, "open"; p["aLs"], p["aLe"], p["handL"] = 150, -math.sin(t * 22) * 40, "open"
    if 12.0 <= t < 13.4: p["aRs"], p["aRe"], p["handR"] = 60, -95, "grab"       # holding the phone
    if t >= 13.4:   # facepalm
        hx = ZX - 30; p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (hx, FLOOR - 650)); p["handR"] = "open"
    return p

def refl_state(t):
    """returns (pose, x, mode) — mode 'mirror' (clipped) / 'room' (stepped out) / None"""
    if t >= 10.6: return None
    zp = zig_pose(t)
    p = dict(zp); p["face"] = 1; x = 2 * MIRROR_PLANE - ZX
    q = pose_at(ZK, 0.0); q = dict(q)
    q.update(dict(face=1, x=x, eyes="open", mouth="flat", lid=0))
    if t < 2.6:   # stops, arms crossed
        q.update(dict(aLs=60, aLe=-110, aRs=60, aRe=-110, eyes="smug", lid=0.45))
        if t >= 1.4: q["lean"] = -10 * math.sin(seg(t, 1.4, 2.6) * math.pi)
    elif t < 4.0:   # yawns, ignores the wave
        q.update(dict(aLs=60, aLe=-110, aRs=60, aRe=-110, eyes="squeeze", mouth="gape", mopen=0.9 * math.sin(seg(t, 2.8, 3.8) * math.pi)))
    elif t < 5.4:   # checks his watch
        q.update(dict(aLs=95, aLe=-95, aRs=10, aRe=-8, eyes="smug", lid=0.5, mouth="flat"))
    elif t < 7.0:   # holds the resignation letter up to the glass
        q.update(dict(aLs=120, aLe=-30, aRs=120, aRe=-30, handL="grab", handR="grab", eyes="smug", lid=0.2, mouth="smile"))
    elif t < 8.6:   # sunglasses on, grabs the suitcase
        q.update(dict(aRs=10, aRe=-8, handR="grab", eyes="happy", mouth="big"))
        if t < 7.6: q["aLs"], q["aLe"] = lerp(40, 150, seg(t, 7.0, 7.4)), -40
    else:   # walks out of the mirror, past ZIG, to the door
        q.update(dict(aRs=10, aRe=-8, handR="grab", eyes="happy", mouth="big"))
        u = seg(t, 8.6, 10.2); x = lerp(x, DOOR[0] + 150, u); q["x"] = x
        walk(q, t * 12, 22, swagger=0.6)
        if 9.3 <= t < 9.8: q["aLs"], q["aLe"], q["handL"] = 120, -20, "open"   # pat on the shoulder
        if t >= 10.2: q["aLs"], q["aLe"], q["handL"] = 160, -20 + math.sin(t * 16) * 25, "open"   # bye
        return (q, x, "room" if x > MX1 - 60 else "mirror")
    return (q, x, "mirror")

# ---------------- props / set ----------------
def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.93, 0.88, 0.8)); c.fill()
    for x in range(-1200, 2600, 90):
        c.rectangle(x, -2000, 3, 2000 + FLOOR); c.set_source_rgba(0, 0, 0, 0.05); c.fill()
    c.rectangle(-3000, FLOOR - 70, 9000, 70); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    # door (opens 10.0–10.8)
    d0, d1 = DOOR; op = math.sin(seg(t, 9.9, 10.9) * math.pi)
    c.rectangle(d0, FLOOR - 1020, d1 - d0, 1020); rgb(c, (0.25, 0.22, 0.2) if op > 0 else (0.72, 0.5, 0.34)); c.fill()
    c.rectangle(d0, FLOOR - 1020, (d1 - d0) * (1 - 0.8 * op), 1020); rgb(c, (0.72, 0.5, 0.34)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.arc(d0 + 40 + (d1 - d0 - 80) * (1 - 0.8 * op), FLOOR - 500, 14, 0, 6.28); rgb(c, (0.95, 0.8, 0.3)); c.fill()
    # coat hook + small sign WORK
    c.rectangle(980, FLOOR - 1000, 160, 14); rgb(c, INK); c.fill()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.62, 0.45, 0.32)); c.fill()
    for x in range(-3000, 6000, 160):
        c.move_to(x, FLOOR); c.line_to(x - 40, FLOOR + 600); c.set_source_rgba(0, 0, 0, 0.08); c.set_line_width(4); c.stroke()

def mirror_bg(c, t):
    """inside of the mirror: the reflected room, slightly cooler"""
    c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); rgb(c, (0.84, 0.86, 0.86)); c.fill()
    c.rectangle(MX0, FLOOR - 70, MX1 - MX0, 70); rgb(c, (0.95, 0.96, 0.97)); c.fill()
    c.rectangle(MX0, FLOOR, MX1 - MX0, 40); rgb(c, (0.55, 0.45, 0.38)); c.fill()

def mirror_frame(c, t, ripple=0.0):
    g = cairo.LinearGradient(MX0, MY0, MX1, MY1); g.add_color_stop_rgba(0, 1, 1, 1, 0.0); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.22); g.add_color_stop_rgba(0.55, 1, 1, 1, 0.0)
    c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.set_source(g); c.fill()
    if ripple > 0:
        for i in range(4):
            r = 60 + i * 70 + ripple * 120
            c.save(); c.translate(MX1 - 20, FLOOR - 380); c.scale(0.35, 1); c.arc(0, 0, r, 0, 6.28); c.restore()
            c.set_source_rgba(1, 1, 1, 0.5 * (1 - ripple)); c.set_line_width(6); c.stroke()
    rounded(c, MX0 - 26, MY0 - 26, MX1 - MX0 + 52, MY1 - MY0 + 52, 18)
    c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c, (0.86, 0.68, 0.3)); c.fill_preserve(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    rgb(c, INK); c.set_line_width(7); c.stroke()

def tie(c, info, face, col=(0.85, 0.15, 0.2)):
    nx, ny = info["neck"]
    c.move_to(nx - 14, ny + 6); c.line_to(nx + 14, ny + 6); c.line_to(nx + 8, ny + 26); c.line_to(nx - 8, ny + 26); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.move_to(nx - 8, ny + 26); c.line_to(nx + 8, ny + 26); c.line_to(nx + 14, ny + 120); c.line_to(nx, ny + 140); c.line_to(nx - 14, ny + 120); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, INK); c.stroke()

def sunglasses(c, info, face):
    hx, hy = info["head"]
    for dx in (-26, 22):
        rounded(c, hx + dx * face - 22 + face * 12, hy - 24, 44, 30, 10); rgb(c, INK); c.fill()
    c.move_to(hx - 40, hy - 14); c.line_to(hx + 52, hy - 14); rgb(c, INK); c.set_line_width(6); c.stroke()

def suitcase(c, x, y):
    rounded(c, x - 70, y, 140, 110, 12); rgb(c, (0.2, 0.55, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(x - 28, y); c.line_to(x - 28, y - 22); c.line_to(x + 28, y - 22); c.line_to(x + 28, y); c.stroke()
    for sx in (-40, 20):
        rounded(c, x + sx, y + 30, 22, 22, 4); rgb(c, (1, 0.8, 0.2)); c.fill()

def letter(c, t):
    if not (5.5 <= t < 7.0): return
    k = max(0.05, back_out(seg(t, 5.5, 5.8), 1.5))
    c.save(); c.translate((MX0 + MX1) / 2, FLOOR - 760); c.scale(k, k); c.rotate(-0.04)
    rounded(c, -190, -150, 380, 300, 10); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    zfx.font(c, 72); s = "I QUIT."; e = c.text_extents(s); c.move_to(-e.width / 2 - e.x_bearing, -20); rgb(c, (0.85, 0.15, 0.2)); c.show_text(s)
    for i in range(3):
        c.move_to(-140, 40 + i * 30); c.line_to(140 - i * 50, 40 + i * 30); rgb(c, (0.6, 0.6, 0.65)); c.set_line_width(5); c.stroke()
    c.restore()

def phone_overlay(c, t):
    if not (12.0 <= t < 13.4): return
    k = max(0.05, back_out(seg(t, 12.0, 12.3), 1.5))
    c.save(); c.translate(W / 2, 980); c.scale(k, k); c.rotate(0.03)
    rounded(c, -270, -470, 540, 940, 50); rgb(c, (0.1, 0.1, 0.12)); c.fill()
    c.save(); rounded(c, -246, -430, 492, 860, 30); c.clip()
    g = cairo.LinearGradient(0, -430, 0, 430); g.add_color_stop_rgb(0, 0.35, 0.75, 1.0); g.add_color_stop_rgb(0.62, 0.7, 0.9, 1.0); g.add_color_stop_rgb(0.62, 0.98, 0.86, 0.55); g.add_color_stop_rgb(1, 0.95, 0.78, 0.45)
    c.rectangle(-246, -430, 492, 860); c.set_source(g); c.fill()
    c.arc(150, -300, 70, 0, 6.28); rgb(c, (1, 0.85, 0.25)); c.fill()
    c.rectangle(-246, 100, 492, 30); rgb(c, (0.3, 0.6, 0.9)); c.fill()
    # palm tree
    c.move_to(-170, 380); c.curve_to(-180, 200, -150, 60, -120, -40); rgb(c, (0.5, 0.35, 0.2)); c.set_line_width(22); c.stroke()
    for a in (-2.6, -2.0, -1.2, -0.5, 0.1):
        c.move_to(-120, -40); c.curve_to(-120 + math.cos(a) * 80, -40 + math.sin(a) * 80 - 40, -120 + math.cos(a) * 160, -40 + math.sin(a) * 120, -120 + math.cos(a) * 190, -40 + math.sin(a) * 160 + 40)
        rgb(c, (0.3, 0.72, 0.35)); c.set_line_width(18); c.stroke()
    # the reflection on holiday (selfie, thumbs up)
    p = pose_at(ZK, 0.0); p = dict(p); p.update(dict(face=1, x=60, eyes="happy", mouth="big", aRs=150, aRe=-40, handR="thumb", aLs=20, aLe=-10))
    c.save(); c.translate(0, -60); c.scale(0.62, 0.62); c.translate(0, -FLOOR + 560)
    info = zig.draw(c, p, FLOOR, t); sunglasses(c, info, 1)
    c.restore()
    c.restore()
    rounded(c, -230, -420, 460, 90, 22); c.set_source_rgba(1, 1, 1, 0.94); c.fill()
    zfx.font(c, 34); c.move_to(-200, -380); rgb(c, INK); c.show_text("Reflection 😎" if False else "Reflection:")
    zfx.font(c, 30, False); c.move_to(-200, -345); c.show_text("Wish you were here!")
    c.restore()

# ---------------- camera ----------------
SHOTS = [
    (0.00, 1.40, (1.12, 480, 1120), (1.16, 480, 1120)),
    (1.40, 5.40, (1.12, 480, 1120), (1.14, 480, 1120)),
    (5.40, 7.00, (1.2, 430, 1060), (1.26, 420, 1060)),
    (7.00, 8.60, (1.12, 480, 1120), (1.12, 500, 1120)),
    (8.60, 10.60, (0.95, 820, 1120), (0.95, 900, 1120)),
    (10.60, 12.00, (1.12, 480, 1120), (1.16, 480, 1120)),
    (12.00, 13.40, (1.12, 480, 1120), (1.12, 480, 1120)),
    (13.40, 15.00, (1.12, 480, 1120), (1.18, 480, 1120)),
    (15.00, 99.0, (1.15, 480, 1120), (1.15, 480, 1120)),
]
def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1]: return s
    return SHOTS[-1]
def cam(t, s):
    k = smooth(seg(t, s[0], s[1]))
    z, cx, cy = (lerp(a, b, k) for a, b in zip(s[2], s[3]))
    return z, cx, cy
def shake(t):
    sh = 0
    for w_, amp in ((5.5, 10), (8.9, 8), (10.6, 8)):
        k = seg(t, w_, w_ + 0.35)
        if 0 < k < 1: sh += (1 - k) ** 2 * amp
    return math.sin(t * 93) * sh, math.cos(t * 71) * sh

def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def scene(c, t, z, cx, cy):
    c.save(); world(c, z, cx, cy)
    room(c, t)
    mirror_bg(c, t)
    rs = refl_state(t)
    # inside the mirror
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    if rs and rs[2] == "mirror":
        info = zig.draw(c, rs[0], FLOOR, t)
        if t < 7.2: tie(c, info, 1)
        if t >= 7.2: sunglasses(c, info, 1)
        if 7.4 <= t: suitcase(c, info["handR"][0], info["handR"][1] - 10)
        if 4.0 <= t < 5.4:   # watch
            hx, hy = info["handL"]; c.arc(hx, hy + 18, 13, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if t >= 13.4:   # the new hire: REX copies ZIG, badly and too late
        p = dict(pose_at(ZK, t - 0.6)); p.update(dict(face=1, x=2 * MIRROR_PLANE - ZX, eyes="smug", mouth="smile", lid=0.3))
        p["aLs"], p["aLe"] = rex.arm_ik(p, FLOOR, "L", (2 * MIRROR_PLANE - ZX + 30, FLOOR - 650 - 80 * math.sin(t * 5))); p["handL"] = "open"
        k = seg(t, 13.4, 13.8); p["x"] = lerp(MX0 - 200, p["x"], ease_out(k))
        info = rex.draw(c, p, FLOOR, t)
        bx, by = info["neck"]
        rounded(c, bx - 10, by + 40, 90, 46, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        zfx.font(c, 22); c.move_to(bx - 2, by + 70); rgb(c, (0.85, 0.15, 0.2)); c.show_text("NEW")
    c.restore()
    mirror_frame(c, t, seg(t, 8.8, 9.6) if 8.8 <= t < 9.6 else 0)
    if rs and rs[2] == "room":
        info = zig.draw(c, rs[0], FLOOR, t); sunglasses(c, info, 1); suitcase(c, info["handR"][0], info["handR"][1] - 10)
    # real ZIG
    zp = zig_pose(t); zi = zig.draw(c, zp, FLOOR, t)
    tie(c, zi, -1)
    if 12.0 <= t < 13.4:
        hx, hy = zi["handR"]; S13.big_phone(c, hx - 6, hy - 30, 0.1, (0.6, 0.85, 1.0))
    hx, hy = zi["head"]
    zfx.bubble(c, hx - 30, hy - 220, "?", t, 1.6, 2.5, 80)
    zfx.bubble(c, hx - 30, hy - 220, "HELLO?", t, 10.8, 11.9, 60)
    zfx.bubble(c, hx + 40, hy - 200, "BZZ", t, 11.9, 12.3, 44, YEL)
    letter(c, t)
    c.restore()

def frame(c, t):
    s = shot_at(t); z, cx, cy = cam(t, s); dx, dy = shake(t)
    scene(c, t, z, cx + dx / z, cy + dy / z)
    phone_overlay(c, t)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.25)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Wait…", "my reflection stopped?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e14_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
