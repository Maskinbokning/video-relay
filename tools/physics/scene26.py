"""ZIG ep20 (VUXEN 4.0): 'Was I on MUTE?' — home office video call. ZIG gives a passionate pitch; MIA holds up
'YOU'RE ON MUTE'. He unmutes and ten minutes of stored speech blast out of the monitor as word-bubbles and roll his
chair across the room. One last bubble: '…and that's why I deserve a RAISE.' MIA unmutes: a tiny 'no.' bonks him.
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
MX0, MX1, MY0, MY1 = 100, 620, FLOOR - 880, FLOOR - 400     # monitor screen
DESK = FLOOR - 330
MOUSE = (670, DESK - 8)
SPK = ((MX0 + MX1) / 2, (MY0 + MY1) / 2 + 40)                # where the words come out
zig = Char("zig", 1.6); mia = Char("mia", 1.6); rex = Char("rex", 1.6)
WORDS = ["SO…", "AS I WAS SAYING", "SYNERGY!", "NEXT SLIDE", "Q3!!", "BIG IDEA", "TRUST ME", "GROWTH",
         "CAN YOU SEE MY SCREEN?", "BLAH BLAH", "VISION", "PASSION!", "SLIDE 47", "ANY QUESTIONS?", "WIN-WIN",
         "GAME CHANGER", "LET ME FINISH", "DISRUPT!", "PIVOT", "THE FUTURE", "ROI", "BOOM."]

def unmuted(t): return t >= 4.0

def chair_x(t):
    if t < 4.6: return 800
    if t < 5.6: return lerp(800, 940, ease_out(seg(t, 4.6, 5.6)))
    if t < 10.0: return 940 + (math.sin(t * 40) * 4 if t < 7.6 else 0)
    if t < 10.9: return lerp(940, 800, smooth(seg(t, 10.0, 10.9)))
    return 800

# ---------------- set ----------------
def room(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.86, 0.9, 0.84)); c.fill()
    # shelf with plant + mug on the wall behind ZIG
    c.rectangle(760, FLOOR - 1180, 360, 22); rgb(c, (0.75, 0.58, 0.4)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, 800, FLOOR - 1290, 90, 110, 12); rgb(c, (0.85, 0.45, 0.3)); c.fill_preserve(); rgb(c, INK); c.stroke()
    for a in (-0.5, 0, 0.5):
        c.move_to(845, FLOOR - 1290); c.curve_to(845 + a * 80, FLOOR - 1360, 845 + a * 150, FLOOR - 1400, 845 + a * 170, FLOOR - 1380)
        rgb(c, (0.3, 0.65, 0.35)); c.set_line_width(14); c.stroke()
    # framed "#1 EMPLOYEE" poster (self-printed)
    c.rectangle(930, FLOOR - 1100 + 160, 150, 120); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    zfx.font(c, 40); c.move_to(950, FLOOR - 1100 + 235); c.show_text("#1")
    c.rectangle(-3000, FLOOR - 50, 9000, 50); rgb(c, (0.7, 0.74, 0.68)); c.fill()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.62, 0.48, 0.36)); c.fill()
    for x in range(-3000, 6000, 160):
        c.move_to(x, FLOOR); c.line_to(x - 70, FLOOR + 700); c.set_source_rgba(0, 0, 0, 0.08); c.set_line_width(4); c.stroke()
    # desk
    c.rectangle(50, DESK, 690, 30); rgb(c, (0.72, 0.55, 0.38)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    for x in (80, 690): c.rectangle(x, DESK + 30, 26, FLOOR - DESK - 30); rgb(c, (0.6, 0.45, 0.3)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # mug
    rounded(c, 600, DESK - 70, 56, 70, 8); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.arc(656, DESK - 38, 16, -1.4, 1.4); c.stroke()

def mic_icon(c, x, y, r, on, t):
    pulse = 1 + (0.08 * math.sin(t * 8) if not on else 0)
    c.save(); c.translate(x, y); c.scale(pulse, pulse)
    c.arc(0, 0, r, 0, 6.28); rgb(c, (0.25, 0.8, 0.4) if on else (0.92, 0.22, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(r * 0.1); c.stroke()
    k = r / 60
    rounded(c, -14 * k, -34 * k, 28 * k, 44 * k, 14 * k); rgb(c, WHITE); c.fill()
    c.arc(0, -2 * k, 24 * k, 0.15, math.pi - 0.15); c.set_source_rgb(1, 1, 1); c.set_line_width(6 * k); c.stroke()
    c.move_to(0, 22 * k); c.line_to(0, 34 * k); c.stroke()
    if not on:
        c.move_to(-36 * k, -36 * k); c.line_to(36 * k, 36 * k); c.set_line_width(9 * k); c.stroke()
    c.restore()

def tile(c, x0, y0, w, h, ch, pose, t, name, mic_on, left=False):
    c.save(); rounded(c, x0, y0, w, h, 14); c.clip()
    if left:
        c.rectangle(x0, y0, w, h); rgb(c, (0.12, 0.13, 0.16)); c.fill()
        zfx.font(c, 30); s = "%s left" % name; e = c.text_extents(s)
        c.move_to(x0 + w / 2 - e.width / 2, y0 + h / 2 + 10); rgb(c, (0.7, 0.72, 0.76)); c.show_text(s)
        c.restore(); return
    c.rectangle(x0, y0, w, h); rgb(c, (0.93, 0.85, 0.7) if ch.kind == "mia" else (0.75, 0.84, 0.95)); c.fill()
    c.rectangle(x0 + 30, y0 + 30, 70, 90); rgb(c, (0.98, 0.98, 1)); c.fill()   # little window behind them
    c.save(); c.translate(x0 + w / 2, y0 + h + 150); c.scale(0.5, 0.5)
    ch.draw(c, pose, 0, t); c.restore()
    c.restore()
    rounded(c, x0, y0, w, h, 14); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, x0 + 10, y0 + h - 44, 90, 34, 10); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
    zfx.font(c, 22); c.move_to(x0 + 22, y0 + h - 19); rgb(c, WHITE); c.show_text(name)
    mic_icon(c, x0 + w - 32, y0 + h - 30, 20, mic_on, 0)

def sign(c, x, y, lines, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rounded(c, -105, -58, 210, 116, 10); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    zfx.font(c, 36)
    for i, l in enumerate(lines):
        e = c.text_extents(l); c.move_to(-e.width / 2 - e.x_bearing, -10 + i * 44); rgb(c, (0.85, 0.15, 0.15)); c.show_text(l)
    c.restore()

def mia_pose(t):
    p = dict(DEFAULT); p.update(dict(view="front", x=0, eyes="smug", lid=0.3, mouth="flat", aLs=25, aLe=125, aRs=25, aRe=125, handL="grab", handR="grab"))
    if 4.6 <= t < 9.0: p.update(dict(eyes="squeeze", mouth="gape", mopen=0.5, aLs=150, aLe=40, aRs=150, aRe=40, handL="open", handR="open", lean=0))
    elif 9.0 <= t < 11.2: p.update(dict(eyes="open", mouth="flat", aLs=10, aLe=8, aRs=10, aRe=8, handL="relax", handR="relax"))
    elif t >= 11.2: p.update(dict(eyes="smug", lid=0.45, mouth="o" if 11.9 <= t < 12.5 else "flat", aLs=10, aLe=8, aRs=60, aRe=60, handR="point"))
    return p

def rex_pose(t):
    p = dict(DEFAULT); p.update(dict(view="front", x=0, eyes="wide", mouth="o"))
    w = math.sin(t * 9) * 25
    if t < 4.0: p.update(dict(aLs=150 + w, aLe=20, aRs=150 - w, aRe=20, handL="wave", handR="wave"))
    elif t < 4.6: p.update(dict(eyes="happy", mouth="big", aLs=150, aLe=10, aRs=150, aRe=10, handL="thumb", handR="thumb"))
    elif t < 9.0: p.update(dict(eyes="squeeze", mouth="gape", mopen=0.6, aLs=150, aLe=40, aRs=150, aRe=40, handL="open", handR="open", tilt=8 * math.sin(t * 30)))
    elif t < 12.6: p.update(dict(eyes="wide", mouth="o", aLs=10, aLe=8, aRs=10, aRe=8))
    else: p.update(dict(eyes="wide", mouth="gape", mopen=0.3, aLs=40, aLe=110, aRs=40, aRe=110, handL="open", handR="open"))
    return p

def monitor(c, t):
    shake = math.sin(t * 70) * 5 if (4.2 <= t < 7.6) else 0
    c.save(); c.translate(shake, 0)
    # stand
    c.rectangle((MX0 + MX1) / 2 - 30, MY1, 60, DESK - MY1); rgb(c, (0.3, 0.32, 0.36)); c.fill()
    rounded(c, (MX0 + MX1) / 2 - 110, DESK - 18, 220, 18, 6); c.fill()
    rounded(c, MX0 - 18, MY0 - 18, MX1 - MX0 + 36, MY1 - MY0 + 36, 22); rgb(c, (0.18, 0.19, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); rgb(c, (0.24, 0.26, 0.3)); c.fill()
    tw, th = (MX1 - MX0 - 30) / 2, 300
    ended = t >= 14.1
    tile(c, MX0 + 10, MY0 + 12, tw, th, mia, mia_pose(t), t, "MIA (boss)", t >= 11.6, left=t >= 13.7)
    tile(c, MX0 + 20 + tw, MY0 + 12, tw, th, rex, rex_pose(t), t, "REX", True, left=t >= 13.9)
    if not (t >= 13.7) and t < 4.6:   # MIA's sign
        sign(c, MX0 + 10 + tw / 2, MY0 + 12 + th - 95, ["YOU'RE", "ON MUTE"], math.sin(t * 3) * 0.04)
    # toolbar
    by = MY0 + 12 + th + 14
    c.rectangle(MX0, by, MX1 - MX0, MY1 - by); rgb(c, (0.14, 0.15, 0.18)); c.fill()
    mic_icon(c, MX0 + 150, (by + MY1) / 2, 50, unmuted(t), t)
    zfx.font(c, 30); c.move_to(MX0 + 215, (by + MY1) / 2 + 11); rgb(c, WHITE)
    c.show_text("Unmute" if not unmuted(t) else "Mute")
    rounded(c, MX1 - 150, (by + MY1) / 2 - 30, 120, 60, 30); rgb(c, (0.92, 0.22, 0.2)); c.fill()
    zfx.font(c, 26); c.move_to(MX1 - 125, (by + MY1) / 2 + 9); rgb(c, WHITE); c.show_text("Leave")
    if ended:
        k = smooth(seg(t, 14.1, 14.4))
        c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.set_source_rgba(0.08, 0.09, 0.11, k); c.fill()
        zfx.font(c, 54); s = "Meeting ended"; e = c.text_extents(s)
        c.move_to((MX0 + MX1) / 2 - e.width / 2, (MY0 + MY1) / 2 + 18); c.set_source_rgba(1, 1, 1, k); c.show_text(s)
    c.restore()
    # click highlight on the mute button
    if 3.9 <= t < 4.4:
        k = seg(t, 3.9, 4.4); c.arc(MX0 + 150, (by + MY1) / 2, 50 + 60 * k, 0, 6.28); c.set_source_rgba(1, 1, 1, 0.8 * (1 - k)); c.set_line_width(8); c.stroke()

def chair(c, x):
    c.save(); c.translate(x, FLOOR)
    rgb(c, (0.25, 0.27, 0.3))
    rounded(c, 50, -340 - 130, 40, 260, 14); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()   # back
    rgb(c, (0.25, 0.27, 0.3)); rounded(c, -110, -175, 170, 30, 12); c.fill_preserve(); rgb(c, INK); c.stroke()  # seat
    c.rectangle(-22, -145, 14, 90); rgb(c, (0.45, 0.47, 0.5)); c.fill()
    c.move_to(-100, -50); c.line_to(70, -50); rgb(c, INK); c.set_line_width(12); c.stroke()
    for wx in (-100, -15, 70): c.arc(wx, -22, 20, 0, 6.28); rgb(c, (0.2, 0.2, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.restore()

def zig_pose(t):
    x = chair_x(t)
    p = dict(DEFAULT); p.update(dict(x=x - 30, face=-1, lLh=86, lLk=-84, lRh=82, lRk=-80, eyes="happy", mouth="big"))
    if t < 2.6:   # the big pitch – arms going, mouth going
        g = math.sin(t * 5.5)
        p.update(dict(mouth="big" if math.sin(t * 17) > 0 else "o", mopen=0.5 + 0.4 * abs(math.sin(t * 17)), eyes="happy" if g > 0 else "open",
                      aRs=110 + 50 * g, aRe=-30 - 20 * g, handR="point" if g > 0.3 else "open",
                      aLs=60 - 30 * g, aLe=40, handL="fist", lean=6 + 4 * g))
    elif t < 3.4:   # freezes – reads the sign
        p.update(dict(eyes="wide", esc=1.35, mouth="o", aRs=120, aRe=-40, handR="open", aLs=40, aLe=30, lean=-4))
    elif t < 4.4:   # clicks unmute on the mouse
        tgt = (MOUSE[0], MOUSE[1] - 8 + (6 if 3.9 <= t < 4.05 else 0))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", tgt); p["handR"] = "flat"
        p.update(dict(eyes="squeeze" if t < 3.9 else "wide", mouth="flat", lean=18))
    elif t < 7.6:   # blast – pinned back by the words
        j = math.sin(t * 38)
        p.update(dict(eyes="squeeze", mouth="gape", mopen=0.8, lean=-24 + j * 3, tilt=-10, aRs=160 + j * 10, aRe=30, aLs=150 - j * 10, aLe=30, handR="open", handL="open",
                      lLh=70, lRh=65, curl="excl", curl_t=4.6))
    elif t < 9.0:
        p.update(dict(eyes="dizzy", mouth="wavy", lean=-14, aRs=10, aRe=10, aLs=10, aLe=10))
    elif t < 11.0:   # hopeful – rolls back to the desk
        p.update(dict(eyes="happy", mouth="smile", blush=0.6, aRs=40, aRe=60, handR="thumb", aLs=30, aLe=60, lean=6))
    elif t < 13.2:   # waits for the answer
        p.update(dict(eyes="open", mouth="smile", blush=0.5, aRs=40, aRe=60, handR="thumb", aLs=30, aLe=60, lean=8))
    else:   # bonked
        k = seg(t, 13.2, 13.5)
        p.update(dict(eyes="squeeze", esc=1.0, mouth="flat", lean=lerp(8, 30, k), tilt=lerp(0, 14, k), curl="droop", curl_t=13.25,
                      aRs=0, aRe=5, aLs=0, aLe=5, zs=1 - 0.05 * k))
    return p

def wordbub(c, x, y, text, size, alpha=1.0, ang=0.0, s=1.0, col=WHITE):
    if alpha <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    zfx.font(c, size); e = c.text_extents(text)
    w, h = e.width + size * 0.9, size * 1.55
    c.push_group()
    rounded(c, -w / 2, -h / 2, w, h, h / 2); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); rgb(c, INK); c.show_text(text)
    c.pop_group_to_source(); c.paint_with_alpha(alpha)
    c.restore()

def blast(c, t):
    if not (4.6 <= t < 9.2): return
    rnd = random.Random(7)
    n = 22
    for i in range(n):
        t0 = 4.6 + i * 0.13
        if t < t0: break
        u = t - t0
        vy = rnd.uniform(-1, 1); sz = rnd.choice((44, 50, 56)); spin = rnd.uniform(-0.25, 0.25)
        d = 1400 * (1 - math.exp(-u * 2.2)) / 2.2 * 1.5
        x = SPK[0] + 60 + d
        y = SPK[1] - 80 + vy * (120 + d * 0.35) - max(0, u - 1.2) * 60
        a = 1 - seg(t, 8.4, 9.2)
        s = min(1, 0.3 + u * 4)
        wordbub(c, x, y, WORDS[i % len(WORDS)], sz, a, spin * min(1, u), s)
    # wind lines
    if t < 7.6:
        for i in range(7):
            ph = (t * 3 + i * 0.37) % 1
            y = SPK[1] - 260 + i * 80; x = SPK[0] + 100 + ph * 800
            c.move_to(x, y); c.line_to(x + 120, y); c.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); c.set_line_width(6); c.stroke()

def raise_bub(c, t):
    if not (9.0 <= t < 11.6): return
    u = smooth(seg(t, 9.0, 10.0))
    x = lerp(SPK[0] + 40, 540, u); y = lerp(SPK[1], MY0 + 120, u) + math.sin(t * 2) * 8
    a = 1 - seg(t, 11.3, 11.6)
    c.save(); c.translate(x, y); s = 0.3 + 0.7 * u; c.scale(s, s)
    for i, l in enumerate(("…and that's why", "I deserve a RAISE.")):
        pass
    zfx.font(c, 58); w = 640; h = 170
    c.push_group()
    rounded(c, -w / 2, -h / 2, w, h, 50); rgb(c, (1.0, 0.95, 0.7)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for i, l in enumerate(("…and that's why", "I deserve a RAISE.")):
        e = c.text_extents(l); c.move_to(-e.width / 2 - e.x_bearing, -12 + i * 66); rgb(c, INK); c.show_text(l)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()

def no_bub_pos(t, zi):
    if t < 12.4: return None
    hx, hy = zi["head"]
    if t < 13.2:
        u = seg(t, 12.4, 13.2)
        sx, sy = MX0 + 160, MY0 + 230
        return (lerp(sx, hx - 10, u), lerp(sy, hy - 90, u) - math.sin(u * math.pi) * 220, u * 0.6)
    if t < 13.8:
        u = seg(t, 13.2, 13.8); return (hx - 10 - u * 140, hy - 90 - math.sin(u * math.pi) * 120 + u * 260, 0.6 + u * 2)
    return (hx - 150, FLOOR - 30, 0.0)

SHOTS = [  # (t0, t1, z, cx, cy)
    (0.0, (1.22, 520, 1050)), (0.7, (1.6, 370, 920)), (2.2, (1.6, 370, 920)), (2.8, (1.22, 520, 1050)),
    (4.4, (1.22, 520, 1050)), (4.9, (1.12, 570, 1050)), (8.6, (1.12, 570, 1050)), (9.4, (1.22, 520, 1050)),
    (11.2, (1.22, 520, 1050)), (11.7, (1.7, 250, 900)), (12.4, (1.7, 250, 900)), (12.9, (1.25, 520, 1050)), (99, (1.25, 520, 1050))]
def cam(t):
    for (a, A), (b, B) in zip(SHOTS, SHOTS[1:]):
        if a <= t < b:
            k = smooth(seg(t, a, b)); return tuple(lerp(x, y, k) for x, y in zip(A, B))
    return SHOTS[-1][1]
def world(c, z, cx, cy): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def frame(c, t):
    z, cx, cy = cam(t)
    sh = 0
    if 4.6 <= t < 5.2: sh = (1 - seg(t, 4.6, 5.2)) * 14
    if 13.2 <= t < 13.45: sh = 8
    c.save(); world(c, z, cx + math.sin(t * 90) * sh, cy)
    room(c, t); monitor(c, t)
    # mouse
    rounded(c, MOUSE[0] - 26, MOUSE[1] - 14, 52, 22, 11); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    chair(c, chair_x(t))
    zi = zig.draw(c, zig_pose(t), FLOOR, t)
    # motion lines while pitching (shows he is talking, but nobody hears)
    if t < 2.6:
        hx, hy = zi["head"]
        for i in range(3):
            ph = (t * 2.5 + i / 3) % 1
            c.arc(hx - 80, hy + 20, 30 + ph * 70, math.pi * 0.75, math.pi * 1.25); c.set_source_rgba(0.1, 0.1, 0.12, 0.6 * (1 - ph)); c.set_line_width(6); c.stroke()
    if 4.6 <= t < 5.6:  # chair skid lines
        x = chair_x(t)
        for i in range(3): c.move_to(x - 120 - i * 60, FLOOR - 20 + i * 6); c.line_to(x - 200 - i * 60, FLOOR - 20 + i * 6); rgb(c, INK, 0.5); c.set_line_width(5); c.stroke()
    blast(c, t)
    raise_bub(c, t)
    nb = no_bub_pos(t, zi)
    if nb and t < 14.6: wordbub(c, nb[0], nb[1], "no.", 54, 1 - seg(t, 14.3, 14.6), nb[2], max(0.05, min(1, (t - 12.4) * 5)))
    zx, zy = zi["head"]
    zfx.bubble(c, zx + 10, zy - 200, "!!", t, 2.7, 3.5, 80)
    zfx.bubble(c, zx + 40, zy - 170, "BONK", t, 13.2, 13.9, 44, (1, 0.9, 0.5))
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["10 minutes into", "my big pitch…"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e20_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
