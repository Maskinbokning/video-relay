"""Stick Life Daily – Episode 119: 'Build the bridge… or take the shortcut?' (2 jan 2027).
Karma-format (analys 2 jan): två motsatser i frame 0. Stick bygger en bro planka för planka; Ben skrattar och hoppar
på en 'stock' som genväg. Stocken öppnar ögonen – det är en krokodil. Ben flyr, Stick går lugnt över. 'Shortcuts have teeth.'
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, walk_to, run_pose, sweat
from rig import Pose, Char, soft_shadow
from stick import title_band

DUR = 11.6
LOOP = DUR
TITLE = "Build the bridge… or take the shortcut?"
WHITE = (255, 255, 255); YEL = (255, 214, 60)
ST = stick(K * 1.0)
BEN2 = Char("Ben2", K * 1.0, shirt=(80, 180, 100), shirt_dark=(60, 146, 80), pants=(250, 250, 250), shoes=(40, 40, 50), hair="tuft", hair_col=(110, 70, 40))
BEN = Char("Ben", K * 1.0, shirt=(80, 180, 100), shirt_dark=(60, 146, 80), pants=(70, 64, 60), shoes=(40, 40, 50), hair="tuft", hair_col=(110, 70, 40))
WL, WR = 300, 900                # water from x=WL to x=WR
WY = GB + 40                     # water surface
PL = 60                          # plank width

def lerp2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))

def build_bg():
    im = Image.new("RGB", (W * S, H * S), (0, 0, 0)); pen = Pen(im)
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (120, 190, 245)); g.putpixel((0, 1), (225, 242, 250))
    im.paste(g.resize((W * S, GB * S), Image.BILINEAR), (0, 0))
    pen.circ(880, 470, 70, (255, 236, 150), w=0)
    for (cx, cy, r) in ((200, 520, 60), (280, 500, 80), (360, 530, 55), (700, 600, 50), (770, 580, 70)):
        pen.circ(cx, cy, r, WHITE, w=0)
    # far hills + trees
    pen.poly([(-10, GB - 120), (200, GB - 300), (420, GB - 160), (650, GB - 330), (900, GB - 180), (1090, GB - 260), (1090, GB), (-10, GB)], (130, 190, 120), w=0)
    rnd = random.Random(3)
    for x in range(20, 1080, 110):
        h = rnd.randint(120, 200)
        pen.rect(x - 8, GB - h, x + 8, GB - 20, (110, 80, 50), w=3); pen.circ(x, GB - h - 30, 60, (80, 160, 90), w=4)
    # banks + water
    pen.rect(-10, GB, WL, H, (120, 180, 90), w=0); pen.rect(WR, GB, W + 10, H, (120, 180, 90), w=0)
    pen.rect(-10, GB, WL, GB + 30, (150, 110, 70), w=0); pen.rect(WR, GB, W + 10, GB + 30, (150, 110, 70), w=0)
    pen.poly([(WL, GB), (WR, GB), (WR + 30, H), (WL - 30, H)], (70, 140, 200), w=0)
    pen.line([(WL, GB), (WL, GB + 30)], w=5); pen.line([(WR, GB), (WR, GB + 30)], w=5)
    pen.line([(-10, GB), (WL, GB)], w=5); pen.line([(WR, GB), (W + 10, GB)], w=5)
    # sign on the left bank
    pen.rect(230, GB - 230, 246, GB, (110, 80, 50), w=4)
    pen.rect(150, GB - 300, 330, GB - 220, (240, 220, 170), r=8, w=5)
    txt(pen, 240, GB - 294, "RIVER", 40, OL)
    return im

def water_fx(pen, t):
    for i in range(7):
        x = WL + 30 + ((i * 70 + t * 40) % (WR - WL - 60)); y = WY + 60 + (i % 3) * 90
        pen.arc(x - 30, y - 8, x + 30, y + 8, 200, 340, w=4, fill=(200, 230, 250))

def planks(pen, t):
    n = int(1 + 4 * min(1, t / 5.5)) if t < 5.5 else int(5 + 5 * min(1, (t - 5.5) / 2.1))
    if t >= 7.6: n = 10
    for i in range(n):
        x = WL + i * PL
        pen.rect(x, GB - 14, x + PL - 4, GB + 6, (186, 132, 88), r=3, w=4)
        pen.rect(x + PL / 2 - 6, GB + 6, x + PL / 2 + 6, WY + 90, (150, 104, 70), w=3) if i % 3 == 1 else None
    return WL + n * PL

# ------------------------------------------------------------------ crocodile
def croc_state(t):
    """x-centre, y, eyes (0..1), jaw (0..1), visible"""
    if t < 2.4: x = 780
    elif t < 4.4: x = 780 + 15 * math.sin(t * 1.5)
    elif t < 5.6: x = 780
    elif t < 6.8: x = lerp(780, 830, ease(seg(t, 5.9, 6.8)))
    else: x = 830
    eyes = max(ease(seg(t, 4.4, 4.7)), 0.9 * math.sin(math.pi * seg(t, 1.45, 1.85)) if 1.45 <= t < 1.85 else 0.0)
    jaw = ease(seg(t, 5.05, 5.25)) * (1 - ease(seg(t, 5.35, 5.5))) + (0.6 * abs(math.sin(t * 10)) if 5.9 <= t < 6.6 else 0)
    return x, WY + 20 + 4 * math.sin(t * 3), eyes, jaw

def croc(pen, t):
    x, y, eyes, jaw = croc_state(t)
    if x > W + 300: return
    if t >= 5.75:                                                             # submerged: just the eyes, watching him
        ex0 = 780 + 110 + 10 * math.sin(t * 1.3)
        for ex in (ex0, ex0 + 44):
            pen.chord(ex - 24, WY - 30, ex + 24, WY + 14, 180, 360, (80, 130, 70), w=4)
            pen.ell(ex - 14, WY - 20, ex + 14, WY + 4, (255, 220, 60), w=3)
            pen.ell(ex - 3, WY - 18, ex + 3, WY + 2, OL, w=0)
        pen.line([(ex0 - 40, WY + 6), (ex0 + 90, WY + 6)], fill=(200, 230, 250), w=4)
        return
    brown = (lerp(130, 80, eyes), lerp(96, 130, eyes), lerp(60, 70, eyes))
    brown = tuple(int(c) for c in brown)
    pen.ell(x - 180, y - 40, x + 170, y + 40, brown, w=6)                       # body / log
    if eyes < 0.5:
        pen.ell(x - 200, y - 40, x - 140, y + 40, (200, 160, 110), w=5); pen.ell(x - 185, y - 22, x - 155, y + 22, None, w=3)
    for i in range(6):
        bx = x - 130 + i * 50
        if eyes < 0.5: pen.line([(bx, y - 20), (bx + 30, y - 18)], fill=(100, 70, 40), w=4)    # bark lines
        else: pen.chord(bx - 14, y - 52, bx + 14, y - 24, 180, 360, brown, w=4)                  # scutes
    # head at the right end (faces right)
    hx = x + 150
    a = jaw * 0.9
    up = [(hx, y - 20), (hx + 150 * math.cos(a), y - 20 - 150 * math.sin(a)), (hx + 140 * math.cos(a) + 12 * math.sin(a), y - 20 - 140 * math.sin(a) + 30 * math.cos(a)), (hx, y + 6)]
    lo = [(hx, y + 6), (hx + 150, y + 10), (hx + 140, y + 34), (hx, y + 34)]
    pen.poly(lo, brown, w=5)
    if jaw > 0.05:
        for i in range(4):                                                        # teeth
            tx = hx + 30 + i * 28
            pen.poly([(tx, y + 10), (tx + 14, y + 10), (tx + 7, y - 6)], WHITE, w=2)
            ux, uy = hx + (30 + i * 28) * math.cos(a), y - 20 - (30 + i * 28) * math.sin(a)
            pen.poly([(ux, uy), (ux + 14 * math.cos(a), uy - 14 * math.sin(a)), (ux + 7 * math.cos(a) + 14 * math.sin(a), uy - 7 * math.sin(a) + 14 * math.cos(a))], WHITE, w=2)
        pen.poly([(hx, y - 14), (hx + 140 * math.cos(a), y - 14 - 140 * math.sin(a)), (hx + 140, y + 10), (hx, y + 6)], (200, 70, 80), w=0)
    pen.poly(up, brown, w=5)
    if eyes > 0.02:
        for ex in (hx + 20, hx + 60):
            r = 22 * eyes
            pen.chord(ex - 24, y - 62, ex + 24, y - 14, 180, 360, brown, w=4)
            pen.ell(ex - 16, y - 50, ex + 16, y - 50 + 28 * eyes, (255, 220, 60), w=3)
            pen.ell(ex - 3, y - 48, ex + 3, y - 48 + 24 * eyes, OL, w=0)
    if t >= 6.1:                                                              # Ben's trousers in the jaws
        px, py = hx + 110, y - 4
        pen.poly([(px - 20, py - 10), (px + 30, py - 10), (px + 40, py + 60), (px + 14, py + 60), (px + 6, py + 20), (px - 4, py + 60), (px - 30, py + 60)], (70, 64, 60), w=4)
    # water line over the bottom of the body
    pen.rect(x - 200, y + 18, x + 320, y + 60, (70, 140, 200), w=0)
    pen.line([(x - 200, y + 18), (x + 320, y + 18)], fill=(200, 230, 250), w=4)

# ------------------------------------------------------------------ people
def stick_pose(t, bridge_end):
    if t < 7.9:                                                               # kneeling + hammering at the bridge end
        x = min(bridge_end - 40, WR - 60)
        x = max(x, WL - 60)
        p = ST.standing(x, GB, 1, expr="happy" if t < 4.6 else ("surprised" if t < 6.0 else "happy"), mouth_open=0.0)
        p.hip = (x, GB - ST.stand_h * 0.55); p.feet = [(x - 60, GB), (x + 40, GB)]; p.lean = 25
        hit = abs(math.sin(t * 9))
        sh = (x + 30, p.hip[1] - ST.torso + 20)
        p.hands = [(x + 70, GB - 20), (x + 60 + 40 * hit, GB - 120 + 90 * hit)]
        if 4.6 <= t < 6.0: p.hands = [(x + 70, GB - 20), (x + 60, GB - 140)]; p.lean = 5
        return p, (x + 60 + 40 * hit, GB - 120 + 90 * hit) if not (4.6 <= t < 6.0) else None
    p = walk_to(ST, 560, 860, 7.9, 9.2, t, expr="happy")
    return p, None

def ben_pose(t):
    cx, cy, eyes, jaw = croc_state(t)
    if t < 1.9:                                                               # laughing and pointing at the 'log'
        x = 120
        p = BEN.standing(x, GB, 1, expr="happy", mouth_open=0.6 + 0.4 * abs(math.sin(t * 12)))
        sh = (x + 4, GB - BEN.stand_h - BEN.torso + 14)
        p.hands = [(x - 10, GB - BEN.stand_h + 40 + 10 * math.sin(t * 12)), (sh[0] + 130, sh[1] + 20)]
        p.lean = -6 + 4 * math.sin(t * 12)
        return p
    if t < 2.4:                                                               # jumps onto the log
        u = ease(seg(t, 1.9, 2.4))
        x = lerp(120, cx - 60, u); y = lerp(GB, cy - 38, u) - 160 * math.sin(math.pi * u)
        p = BEN.standing(x, y, 1, expr="happy", mouth_open=1.0); p.lean = 10
        return p
    if t < 5.5:                                                               # rides the log, arms crossed; looks down at 4.8
        x = cx - 60; y = cy - 38
        p = BEN.standing(x, y, -1 if t < 4.8 else 1, expr="happy" if t < 4.8 else "scared", mouth_open=0.3 if t < 4.8 else 1.0)
        sh = (x + 4, y - BEN.stand_h - BEN.torso + 14)
        if t < 4.8: p.hands = [(x - 30, sh[1] + 80), (x + 20, sh[1] + 70)]
        else: p.hands = [(sh[0] - 110, sh[1] - 80), (sh[0] + 110, sh[1] - 80)]
        if t >= 4.8: p.look = 0.0
        return p
    # the 'log' sinks: he ends up in the water, only his head sticking out, the croc's eyes right next to him
    u = ease(seg(t, 5.5, 5.9))
    x = 720
    y = lerp(cy - 38, WY + BEN.stand_h + BEN.torso - 10, u) + 6 * math.sin(t * 4)
    p = BEN.standing(x, y, 1, expr="scared", mouth_open=0.8 if t < 7.5 else 0.2, look=1)
    p.hands = [(x - 60, y - BEN.stand_h - BEN.torso - 20 - 60 * (1 - u)), (x + 60, y - BEN.stand_h - BEN.torso - 20 - 60 * (1 - u))]
    return p

# ------------------------------------------------------------------ render
def cam(t):
    if t < 1.9: return 330, GB - 320, 1.7
    if t < 4.4:
        u = ease(seg(t, 1.9, 2.5)); return lerp(330, 560, u), GB - 320, 1.7
    if t < 5.6:
        u = ease(seg(t, 4.4, 4.7)); return lerp(560, 860, u), lerp(GB - 320, GB - 180, u), lerp(1.7, 2.4, u)   # zoom on the eyes
    if t < 7.9:
        u = ease(seg(t, 5.6, 5.9)); return lerp(860, 790, u), lerp(GB - 180, GB - 120, u), lerp(2.4, 2.3, u)  # his head + the eyes
    u = ease(seg(t, 7.9, 8.2)); return lerp(790, 720, u), lerp(GB - 120, GB - 280, u), lerp(2.3, 1.7, u)

BG = None
def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    water_fx(pen, t)
    be = planks(pen, t)
    croc(pen, t)
    sp, ham = stick_pose(t, be)
    bp = ben_pose(t)
    for ch, p in ((ST, sp), (BEN, bp)):
        if max(f[1] for f in p.feet) <= GB + 2: soft_shadow(im, p.hip[0], GB + 2, 60 * ch.k, 90)
    pen = Pen(im); pen._t = t
    si = ST.draw(pen, sp, t)
    if ham:                                                                   # hammer in hand
        hx, hy = ham
        pen.line([(hx, hy), (hx + 10, hy - 60)], fill=(120, 80, 50), w=10)
        pen.rect(hx - 10, hy - 80, hx + 34, hy - 56, (120, 120, 130), r=4, w=4)
    if t >= 5.5:
        from scene2 import clip_draw
        clip_draw(im, BEN, bp, t, (0, 0, W, WY + 8)); pen = Pen(im); pen._t = t
        bi = {"head": (bp.hip[0], bp.hip[1] - BEN.torso - BEN.neck - BEN.R)}
        pen.line([(bp.hip[0] - 90, WY + 8), (bp.hip[0] + 90, WY + 8)], fill=(200, 230, 250), w=4)
    else:
        bi = BEN.draw(pen, bp, t)
    if 5.5 <= t < 6.0:
        for i in range(6):                                                    # splash
            a_ = i * math.pi / 5
            pen.circ(720 + math.cos(a_) * 90 * seg(t, 5.5, 6.0), WY - math.sin(a_) * 120 * seg(t, 5.5, 6.0), 14, (200, 230, 250), w=3)
    fx, fy, z = cam(t)
    sk = 10 if 5.05 <= t < 5.3 else 0
    return camera(im, z, fx, fy, sk)

def frame(t):
    img = frame_core(t)
    title_band(img, TITLE)
    pen = Pen(img)
    def T(y, s_, sz, col): txt(pen, W / 2 / S, y / S, s_, sz / S, col, outline=OL)
    if 1.2 <= t < 2.4: T(380, "“Shortcut!”", 120, YEL)
    if 2.6 <= t < 4.3: T(380, "“Bye, slowpoke!”", 100, WHITE)
    if 4.7 <= t < 5.05: T(380, "…", 180, WHITE)
    if 5.05 <= t < 5.6: T(370, "SNAP!", 190, YEL)
    if 6.2 <= t < 7.9: T(380, "“…help?”", 110, WHITE)
    if 8.0 <= t < DUR: T(380, "Shortcuts have teeth.", 96, YEL)
    if 8.6 <= t < DUR:
        T(1405, "Tag someone who", 66, WHITE)
        T(1490, "always takes shortcuts", 66, YEL)
    return img

def audio():
    m = Mix(DUR, seed=11901)
    t0 = 0.1
    while t0 < 4.4: m.add(t0, m.tone(900, 0.06, 40), 0.08); m.add(t0, m.lp(m.noise(0.05, 50), 0.5) * 2, 0.06); t0 += 0.35   # hammering
    for k in range(5): m.add(0.2 + k * 0.18, m.tone(500 + 40 * (k % 2), 0.1, 18), 0.05)                                       # laugh
    m.add(1.9, m.tone(400, 0.4, 4, 900), 0.08); m.add(2.4, m.lp(m.noise(0.3, 8), 0.5) * 2, 0.1)                            # jump + splash
    m.add(4.4, m.tone(120, 0.8, 2, 100), 0.12)                                                                                  # eyes open rumble
    m.dun(4.7, 0.3)
    m.add(5.05, m.lp(m.noise(0.1, 40), 0.8) * 4, 0.3); m.thud(5.05, 0.5, 120)                                                  # SNAP
    t0 = 5.5
    while t0 < 7.2: m.add(t0, m.lp(m.noise(0.08, 20), 0.5) * 2, 0.08); t0 += 0.12                                             # splashing run
    t0 = 6.0
    while t0 < 7.4: m.add(t0, m.lp(m.noise(0.05, 50), 0.8) * 3, 0.1); t0 += 0.2                                               # croc snaps
    m.add(7.6, m.tone(900, 0.06, 40), 0.08); m.add(7.9, m.tone(900, 0.06, 40), 0.08)
    m.jingle(8.0, notes=(523, 659, 784, 1046), step=0.1, v=0.1)
    notes = [392, 440, 494, 523, 494, 440, 392, 330]; i = 0; t0 = 0.05
    while t0 < DUR - 0.1:
        if not (4.5 < t0 < 5.5):
            fast = 5.5 <= t0 < 7.4
            m.add(t0, m.tone(notes[i % 8] * (1.2 if fast else 1), 0.16, 10), 0.03)
            if i % 2 == 0: m.add(t0, m.tone(notes[(i // 2) % 8] / 2, 0.4, 5), 0.04)
        t0 += 0.18 if 5.5 <= t0 < 7.4 else 0.27; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "1_shortcut.mp4")
