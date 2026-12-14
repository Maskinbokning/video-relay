"""ZIG ep18 (VUXEN 4.0): 'Does this button even DO anything?' — the crosswalk button. ZIG opens the panel and finds a
tiny office worker asleep inside, who hands him a queue ticket. REX walks up and gets green instantly.
Clear staging, calm pace. 1080x1920 @30, 17.5 s (15 s story + 2.5 s follow card)."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import scene9 as S9
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = S9.FLOOR
POLE = 860
BOX = (POLE - 70, FLOOR - 560, 140, 190)      # button box x, y, w, h
ZX = 640
zig = Char("zig", 1.6); rex = Char("rex", 1.6)
tiny = Char("rex", 0.42)

def light_state(t):
    if 10.0 <= t < 11.15: return "green"
    return "red"

def press_times():
    ts = [0.35, 1.6]
    ts += [2.7 + i * 0.13 for i in range(10)]
    return ts
PRESSES = press_times()

# ---------------- ZIG ----------------
def zig_pose(t):
    p = dict(DEFAULT); p.update(dict(x=ZX, face=1, eyes="open", mouth="flat"))
    pressing = any(pt <= t < pt + 0.12 for pt in PRESSES)
    if t < 2.6:
        if t < 0.6 or 1.4 <= t < 1.9:
            p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (BOX[0] + 6 + (0 if pressing else -14), BOX[1] + 110)); p["handR"] = "point"
        else:
            p["aRs"], p["aRe"] = 20, -15; p["look"] = 0.0; p["eyes"] = "smug"; p["lid"] = 0.35
            p["lRh"] = 6 * abs(math.sin(t * 9)) if 0.8 < t < 1.4 or 2.0 < t < 2.6 else 0     # tapping foot
    elif t < 4.0:   # angry rapid pressing
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (BOX[0] + 6 + (0 if pressing else -14), BOX[1] + 110)); p["handR"] = "point"
        p.update(dict(eyes="squeeze", mouth="gape", mopen=0.4)); p["lean"] = 8
    elif t < 5.2:   # opens the panel
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (BOX[0] + BOX[2] * (0.1 + 0.9 * seg(t, 4.3, 4.9)), BOX[1] + 30)); p["handR"] = "grab"
        p.update(dict(eyes="smug", lid=0.4, mouth="flat"))
    elif t < 9.6:   # peeks in / holds ticket
        p.update(dict(eyes="wide", esc=1.3, mouth="o")); p["lean"] = 18 if t < 8.2 else 0
        if t >= 7.6: p["aRs"], p["aRe"], p["handR"] = 120, -60, "grab"; p.update(dict(eyes="squeeze", esc=1.0, mouth="flat"))
    elif t < 11.0:
        p.update(dict(eyes="wide", esc=1.2, mouth="o")); p["aRs"], p["aRe"], p["handR"] = 60, -90, "grab"; p["face"] = 1
    elif t < 12.4:   # steps forward… red
        k = seg(t, 11.0, 11.3); p["x"] = ZX + 70 * ease_out(k)
        p["lLh"], p["lLk"] = 40 * math.sin(k * math.pi * 0.5), -30 * math.sin(k * math.pi * 0.5)
        if t >= 11.15: p.update(dict(eyes="wide", esc=1.4, mouth="gape", mopen=0.5, curl="excl", curl_t=11.2))
        p["aRs"], p["aRe"], p["handR"] = 60, -90, "grab"
    else:   # unfolds a camping chair and settles in
        p["x"] = ZX - 40; p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-110))
        p.update(dict(eyes="smug", lid=0.45, mouth="flat")); p["aRs"], p["aRe"], p["handR"] = 70, -100, "grab"
    return p

def rex_pose(t):
    p = dict(DEFAULT); p.update(dict(face=1, eyes="smug", mouth="smile", lid=0.3))
    if t < 9.6: p["x"] = -600
    elif t < 10.0: p["x"] = lerp(-200, 380, seg(t, 9.6, 10.0)); walk(p, t * 14, 26, swagger=0.5)
    else: p["x"] = lerp(380, 1700, seg(t, 10.0, 11.4)); walk(p, t * 14, 26, swagger=0.6); p["aLs"], p["aLe"], p["handL"] = 150, -30, "wave" if False else "open"
    return p

# ---------------- set ----------------
def car(c, x, y, col):
    rounded(c, x - 160, y - 110, 320, 90, 30); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, x - 90, y - 170, 170, 70, 24); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.stroke()
    for wx in (-90, 90): c.arc(x + wx, y - 20, 32, 0, 6.28); rgb(c, INK); c.fill()

def scene_bg(c, t):
    S9.street(c, t)
    # background road lane with passing cars
    for t0, col, d in ((1.0, (0.9, 0.3, 0.3), 1), (2.2, (0.3, 0.55, 0.9), -1), (5.0, (0.95, 0.75, 0.2), 1), (12.6, (0.4, 0.75, 0.45), -1)):
        u = seg(t, t0, t0 + 0.9)
        if 0 < u < 1: car(c, lerp(-600, 1900, u) if d > 0 else lerp(1900, -600, u), FLOOR + 300, col)

def pole(c, t):
    c.rectangle(POLE - 14, FLOOR - 1200, 28, 1200); rgb(c, (0.5, 0.52, 0.56)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # pedestrian light
    lx, ly = POLE - 80, FLOOR - 1180
    rounded(c, lx, ly, 160, 260, 18); rgb(c, (0.15, 0.15, 0.18)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    st = light_state(t)
    for i, (on, col) in enumerate(((st == "red", (0.95, 0.2, 0.2)), (st == "green", (0.25, 0.9, 0.4)))):
        cy = ly + 65 + i * 130
        c.arc(lx + 80, cy, 50, 0, 6.28); rgb(c, col if on else (0.25, 0.25, 0.28)); c.fill()
        if on:   # little standing/walking man
            rgb(c, (0.1, 0.1, 0.1)); c.arc(lx + 80, cy - 26, 9, 0, 6.28); c.fill()
            c.move_to(lx + 80, cy - 16); c.line_to(lx + 80, cy + 10); c.set_line_width(7); c.stroke()
            spread = 10 if i == 1 else 0
            c.move_to(lx + 80, cy + 10); c.line_to(lx + 80 - 8 - spread, cy + 34); c.move_to(lx + 80, cy + 10); c.line_to(lx + 80 + 8 + spread, cy + 34); c.stroke()
    # button box
    x, y, w, h = BOX
    rounded(c, x, y, w, h, 14); rgb(c, (0.98, 0.82, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    zfx.font(c, 22); c.move_to(x + 18, y + 40); rgb(c, INK); c.show_text("PUSH")
    c.move_to(x + 18, y + 64); c.show_text("BUTTON")
    pressed = any(pt <= t < pt + 0.12 for pt in PRESSES)
    c.arc(x + w / 2, y + 115, 30 if not pressed else 25, 0, 6.28); rgb(c, (0.9, 0.9, 0.92)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # open panel (door swings left) from 4.6 until 12.8
    op = smooth(seg(t, 4.5, 4.9)) - smooth(seg(t, 12.6, 12.9))
    if op > 0.02:
        c.rectangle(x + 8, y + 8, w - 16, h - 16); rgb(c, (0.98, 0.95, 0.85)); c.fill()
        # tiny desk lamp glow
        c.arc(x + w / 2, y + 40, 40, 0, 6.28); c.set_source_rgba(1, 0.9, 0.5, 0.5); c.fill()
        c.save(); c.translate(x, y); c.scale(1 - op * 0.85, 1)
        rounded(c, 0, 0, w, h, 14); rgb(c, (0.98, 0.82, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke(); c.restore()

def tiny_office(c, t):
    """screen-space close-up into the button box (5.2–8.4)"""
    k = min(smooth(seg(t, 5.0, 5.4)), 1 - smooth(seg(t, 8.0, 8.4)))
    if k <= 0: return
    c.save(); c.translate(W / 2, 1020); c.scale(lerp(0.2, 1.0, k), lerp(0.2, 1.0, k))
    rounded(c, -440, -560, 880, 1120, 40); rgb(c, (0.98, 0.82, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(12); c.stroke()
    rounded(c, -400, -520, 800, 1040, 26); rgb(c, (0.98, 0.95, 0.86)); c.fill()
    c.save(); rounded(c, -400, -520, 800, 1040, 26); c.clip()
    # wall: sign + clock
    rounded(c, -330, -470, 420, 110, 12); rgb(c, (0.2, 0.3, 0.45)); c.fill()
    zfx.font(c, 40); c.move_to(-310, -400); rgb(c, WHITE); c.show_text("PEDESTRIAN DEPT.")
    c.arc(250, -400, 60, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(250, -400); c.line_to(250, -445); c.move_to(250, -400); c.line_to(285, -400); c.stroke()
    # "NOW SERVING 3"
    rounded(c, 120, -270, 240, 120, 12); rgb(c, (0.1, 0.1, 0.12)); c.fill()
    zfx.font(c, 26); c.move_to(140, -225); rgb(c, (1, 0.4, 0.3)); c.show_text("NOW SERVING")
    zfx.font(c, 50); c.move_to(215, -170); c.show_text("3")
    # desk
    c.rectangle(-360, 240, 520, 40); rgb(c, (0.6, 0.42, 0.28)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.rectangle(-340, 280, 30, 240); c.rectangle(110, 280, 30, 240); rgb(c, (0.6, 0.42, 0.28)); c.fill()
    # coffee mug + stack of tickets
    rounded(c, -320, 180, 60, 60, 10); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # the tiny worker (scaled-up drawing of the 0.42 char)
    awake = t >= 6.9
    p = dict(DEFAULT); p.update(dict(x=0, face=1, view="front" if awake else "side", eyes="squeeze" if not awake else ("wide" if t < 7.3 else "smug"),
                                     mouth="o" if not awake else ("gape" if t < 7.3 else "flat"), mopen=0.5, lid=0.4 if t >= 7.3 else 0))
    if not awake: p["lean"] = 40; p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80)); p["face"] = -1
    else: p.update(dict(lLh=80, lLk=-10, lRh=70, lRk=-20, lift=-80))
    if t >= 7.3: p["aRs"], p["aRe"], p["handR"] = 100, -20, "grab"
    c.save(); c.translate(-80, 260); c.scale(2.4, 2.4); c.translate(0, -FLOOR)
    tiny.draw(c, p, FLOOR, t)
    c.restore()
    # tie
    if not awake:
        for i in range(3):
            u = ((t * 0.8 + i * 0.33) % 1)
            zfx.font(c, 50 + 30 * u); c.move_to(60 + u * 120, -40 - u * 200); c.set_source_rgba(0.1, 0.1, 0.15, 1 - u); c.show_text("z")
        rounded(c, -200, 60, 280, 70, 10); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        zfx.font(c, 28); c.move_to(-188, 105); rgb(c, (0.85, 0.15, 0.2)); c.show_text("DO NOT DISTURB")
    if t >= 7.3:   # ticket coming out
        u = ease_out(seg(t, 7.3, 7.7))
        rounded(c, 100 + u * 160, -60 - u * 60, 170, 90, 6); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        zfx.font(c, 42); c.move_to(118 + u * 160, 0 - u * 60); rgb(c, INK); c.show_text("#482")
    # ZIG's huge eye peeking in from the right edge
    if t < 6.9:
        c.arc(440, -40, 160, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(10); c.stroke()
        c.arc(400, -40, 60, 0, 6.28); rgb(c, INK); c.fill()
    else:   # knuckle that knocked
        c.arc(440, -60, 70, 0, 6.28); rgb(c, INK); c.fill()
    c.restore()
    c.restore()

def ticket_in_hand(c, t, zi):
    if not (7.6 <= t < 12.4): return
    hx, hy = zi["handR"]
    c.save(); c.translate(hx + 6, hy - 40); c.rotate(-0.1)
    rounded(c, -40, -22, 80, 44, 5); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    zfx.font(c, 24); c.move_to(-30, 9); rgb(c, INK); c.show_text("#482"); c.restore()

def camping(c, t):
    if t < 12.4: return
    k = max(0.05, back_out(seg(t, 12.4, 12.7), 1.5))
    x = ZX - 40
    c.save(); c.translate(x, FLOOR); c.scale(k, k)
    # folding chair
    c.move_to(-90, 0); c.line_to(80, -230); c.move_to(80, 0); c.line_to(-90, -230); rgb(c, INK); c.set_line_width(8); c.stroke()
    c.rectangle(-100, -250, 200, 30); rgb(c, (0.2, 0.55, 0.4)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.rectangle(-110, -460, 30, 230); rgb(c, (0.2, 0.55, 0.4)); c.fill_preserve(); rgb(c, INK); c.stroke()
    c.restore()

def camping_front(c, t, zi):
    if t < 12.6: return
    hx, hy = zi["handR"]   # thermos mug
    rounded(c, hx - 6, hy - 60, 40, 64, 8); rgb(c, (0.85, 0.25, 0.25)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    for i in range(2):
        u = ((t * 0.7 + i * 0.5) % 1)
        c.move_to(hx + 14, hy - 70 - u * 60); c.curve_to(hx + 4, hy - 90 - u * 60, hx + 24, hy - 100 - u * 60, hx + 14, hy - 120 - u * 60)
        c.set_source_rgba(0.5, 0.5, 0.55, 0.6 * (1 - u)); c.set_line_width(4); c.stroke()

# ---------------- camera ----------------
SHOTS = [
    (0.0, 4.0, (1.18, 700, 1110), (1.2, 700, 1110)),
    (4.0, 9.6, (1.2, 720, 1110), (1.22, 720, 1110)),
    (9.6, 12.4, (1.0, 640, 1060), (1.02, 660, 1060)),
    (12.4, 99.0, (1.16, 680, 1110), (1.2, 680, 1110)),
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
    scene_bg(c, t)
    camping(c, t)
    pole(c, t)
    rp = rex_pose(t); ri = rex.draw(c, rp, FLOOR, t)
    zp = zig_pose(t); zi = zig.draw(c, zp, FLOOR, t)
    ticket_in_hand(c, t, zi); camping_front(c, t, zi)
    zx, zy = zi["head"]
    zfx.bubble(c, zx - 40, zy - 220, "TAP TAP TAP", t, 2.7, 3.9, 50)
    zfx.bubble(c, zx - 40, zy - 220, "…", t, 8.4, 9.5, 70)
    zfx.bubble(c, POLE + 60, FLOOR - 1300, "♪ beep beep", t, 10.0, 11.0, 44, (0.8, 1.0, 0.8))
    if 12.6 <= t < 13.4:   # the tiny worker waves bye
        x, y = BOX[0] + BOX[2] / 2, BOX[1] + 70
        c.arc(x, y, 14, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
        c.move_to(x + 10, y + 10); c.line_to(x + 26, y - 10 + math.sin(t * 20) * 6); c.set_line_width(4); c.stroke()
    if t >= 13.0: zfx.bubble(c, BOX[0] + BOX[2] / 2, BOX[1] - 120, "NOW SERVING: 4", t, 13.0, 15.0, 40, (1, 0.9, 0.8))
    c.restore()
    tiny_office(c, t)
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Does this button", "even DO anything?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e18_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
