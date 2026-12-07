"""Stick Life Daily – Episode 45: 'The dog vs Stick's snowman' – FORMAT E (Stick + djur), 8 dec 2026.
No hood, no ACTION MODE, no clue card. Snowy back garden. The big moment is in frame 0 and the end loops into it.
 0.0-1.2  FRAME 0: Biscuit the dog is mid-leap THROUGH the snowman's belly (snow explodes), carrot in his mouth.
          Stick lunges after it: NOOO!
 1.2-2.6  The snowman's head drops – straight onto Stick's head. The dog sits, wagging, carrot in mouth.
 2.6-4.4  Stick creeps up and grabs – ZIP, the dog dodges left… ZIP right.
 4.4-6.2  Stick's trick: a snowball – 'FETCH!' – the dog drops the carrot and zooms off. Stick grabs it: HA!
 6.2-8.2  Speed-rebuild: pop, pop, pop – carrot, hat, scarf. DONE. Stick guards it, arms crossed.
 8.2-9.8  The dog comes back with the snowball (now HUGE), drops it, sits next to Stick. Innocent. Stick squints.
 9.8-11.6 Grandma at the gate with the leash: 'Biscuit! TREAT!' holding up a big bone – ears up, butt wiggle…
11.6-12.6 pre-roll: he launches straight through the snowman → LOOP to frame 0.
"""
import math, random
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from rig import Pose
from scene2 import GB, K, txt, stick, grandma, lerp2, head_pos, shadow_for, walk_to, sweat
from animals import biscuit
from stick import title_band

DUR = 12.6
LOOP = 11.6
TITLE = "The dog vs Stick's snowman"
ST = stick(K * 1.1); GM = grandma(K * 0.9 * 1.1)
WHITE = (255, 255, 255); RED = (222, 38, 44); GOLD = (250, 200, 60); ORANGE = (250, 140, 40)
SNOW = (246, 250, 255); SNOW_D = (206, 222, 240)
SMX = 600          # snowman
STX = 270          # Stick's spot
DS = 1.35          # dog scale
GX = 850          # Grandma at the gate

def build_bg():
    im = Image.new("RGB", (W * S, H * S))
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (140, 184, 230)); g.putpixel((0, 1), (222, 234, 248))
    im.paste(g.resize((W * S, H * S), Image.BILINEAR), (0, 0))
    pen = Pen(im)
    # far trees + house corner
    for k, tx in enumerate((-40, 180, 820, 1040)):
        pen.poly([(tx - 110, 900), (tx, 560 - 40 * (k % 2)), (tx + 110, 900)], (60, 130, 90), w=5)
        pen.poly([(tx - 60, 700), (tx, 570 - 40 * (k % 2)), (tx + 60, 700), (tx, 660)], SNOW, w=0)
    pen.rect(-40, 520, 160, GB - 160, (214, 190, 168), w=6); pen.rect(30, 640, 140, 820, (255, 226, 140), w=6)
    # wooden fence with gate
    pen.rect(-40, GB - 330, 1120, GB - 300, (170, 120, 80), w=5)
    for fx in range(-20, 1120, 70):
        if 760 < fx < 920: continue
        pen.poly([(fx, GB - 120), (fx, GB - 380), (fx + 25, GB - 410), (fx + 50, GB - 380), (fx + 50, GB - 120)], (196, 146, 100), w=5)
        pen.poly([(fx, GB - 380), (fx + 25, GB - 410), (fx + 50, GB - 380), (fx + 25, GB - 395)], SNOW, w=0)
    pen.line([(760, GB - 120), (760, GB - 420)], fill=(140, 96, 60), w=20); pen.line([(930, GB - 120), (930, GB - 420)], fill=(140, 96, 60), w=20)
    # snow ground
    pen.rect(-40, GB - 140, 1120, H + 10, SNOW, w=6)
    pen.d.rectangle([*pen.p(-40, GB + 170), *pen.p(1120, H + 10)], fill=SNOW_D)
    for bx, by in ((80, GB + 60), (850, GB + 90), (420, GB + 130)): pen.ell(bx - 90, by - 18, bx + 90, by + 18, SNOW_D, w=0)
    return im

BG = None

def snowfall(pen, t):
    rnd = random.Random(7)
    for i in range(55):
        x = rnd.uniform(-40, 1120) + 30 * math.sin(t * 1.3 + i)
        y = lerp(200, GB + 300, (rnd.random() + t * 0.07 * (0.5 + rnd.random())) % 1)
        pen.circ(x, y, rnd.uniform(3, 7), WHITE, w=0)

# ------------------------------------------------------------------ props
def hat(pen, x, y, sc=1.0):
    pen.rect(x - 62 * sc, y - 10 * sc, x + 62 * sc, y + 6 * sc, (40, 40, 50), w=4)
    pen.rect(x - 40 * sc, y - 92 * sc, x + 40 * sc, y - 8 * sc, (40, 40, 50), w=5)
    pen.rect(x - 40 * sc, y - 30 * sc, x + 40 * sc, y - 16 * sc, RED, w=0)

def carrot(pen, x, y, f=1, sc=1.0):
    pen.poly([(x, y - 14 * sc), (x, y + 14 * sc), (x + f * 90 * sc, y + 2 * sc)], ORANGE, w=4)
    pen.line([(x, y - 2 * sc), (x - f * 18 * sc, y - 22 * sc)], fill=(60, 160, 70), w=6)

def snow_head(pen, x, y, r=78, nose=True, sad=False):
    pen.circ(x, y, r, SNOW, w=6)
    for dx in (-24, 24): pen.circ(x + dx, y - 14, 9, OL, w=0)
    if sad: pen.arc(x - 26, y + 22, x + 26, y + 52, 200, 340, w=6)
    else:
        for k in range(5): pen.circ(x - 32 + k * 16, y + 32 + 6 * math.sin(k / 4 * math.pi), 5, OL, w=0)
    if nose: carrot(pen, x + 4, y + 6, -1, 0.9)
    hat(pen, x, y - r + 12, 1.0)

def snowman(pen, x, parts, t, sad=False):
    """parts: dict bottom/middle/head scale 0..1 (pop-in), nose, scarf"""
    b = parts.get("bottom", 1); m = parts.get("middle", 1); hd = parts.get("head", 1)
    if b > 0: pen.circ(x, GB - 120 * b, 130 * b, SNOW, w=6)
    if m > 0:
        my = GB - 240 - 90 * m
        pen.circ(x, my, 96 * m, SNOW, w=6)
        for k in range(3): pen.circ(x, my - 40 + k * 38, 9 * m, OL, w=0)
        if m > 0.95:
            pen.line([(x - 90, my - 10), (x - 220, my - 100), (x - 250, my - 130)], fill=(110, 70, 40), w=12)
            pen.line([(x + 90, my - 10), (x + 220, my - 90), (x + 250, my - 70)], fill=(110, 70, 40), w=12)
    if hd > 0:
        hy = GB - 420 - 80 * hd - 60
        if parts.get("scarf"): pen.rect(x - 84, hy + 58, x + 84, hy + 92, RED, r=12, w=5); pen.rect(x + 30, hy + 80, x + 66, hy + 170, RED, r=8, w=5)
        snow_head(pen, x, hy, 78 * hd, nose=parts.get("nose", True), sad=sad)
        return (x, hy)

def burst(pen, x, y, q, seed=3):
    rnd = random.Random(seed)
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi); r = lerp(60, 360, q) * rnd.uniform(0.4, 1)
        pen.circ(x + math.cos(a) * r, y + math.sin(a) * r * 0.8 + 200 * q * q, lerp(62, 22, q) * rnd.uniform(0.6, 1), SNOW, w=4)

def dog(pen, x, y, face, t, **kw):
    a = biscuit(pen, x, y, face, t, s=DS, **kw)
    return a

# ------------------------------------------------------------------ Stick
def neck_of(p):
    lean = math.radians(p.lean) * p.face
    return (p.hip[0] + math.sin(lean) * ST.torso, p.hip[1] - math.cos(lean) * ST.torso)

def lunge(x, t, k=1.0):
    p = Pose((x, GB - ST.stand_h + 40 * k), 1, lean=30 * k, expr="scared", mouth_open=1.0)
    p.feet = [(x - 140 * k, GB), (x + 90 * k, GB)]
    n = neck_of(p)
    p.hands = [(n[0] + 150, n[1] - 30), (n[0] + 170, n[1] + 20)]
    return p

def head_ball(pen, p, sad=True):
    hx, hy = head_pos(ST, p)
    snow_head(pen, hx, hy - ST.R - 50, 72, nose=False, sad=sad)

# ------------------------------------------------------------------ frame
def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fxl = []; shake = 0
    zq = 0.0                      # 0 = tight (frame 0), 1 = wide (Grandma)
    # ---------- Grandma (only at the end, off-shot at frame 0)
    if 9.6 < t < 11.6:
        gp = walk_to(GM, 1250, GX, 9.6, 10.3, t, expr="happy"); gp.face = -1
        n = head_pos(GM, gp)
        wave = 18 * math.sin(t * 10) if t > 10.2 else 0
        gp.hands = [(gp.hip[0] - 40, gp.hip[1] - 10), (gp.hip[0] - 95, gp.hip[1] - 250 + wave)]
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        bx_, by_ = gp.hands[1][0] - 10, gp.hands[1][1] - 30                                # a BIG dog bone held high
        for ex in (-55, 55):
            for ey in (-16, 16): pen.circ(bx_ + ex, by_ + ey, 22, WHITE, w=5)
        pen.rect(bx_ - 55, by_ - 14, bx_ + 55, by_ + 14, WHITE, r=6, w=0)
        pen.line([(bx_ - 50, by_ - 15), (bx_ + 50, by_ - 15)], w=5); pen.line([(bx_ - 50, by_ + 15), (bx_ + 50, by_ + 15)], w=5)
        if 10.2 < t < 11.6: fxl.append(("Biscuit! TREAT!", GX - 300, GB - 650, 50, WHITE))
    # ---------- snowman
    if t < 0:                                   # pre-roll: complete snowman (as rebuilt)
        snowman(pen, SMX, dict(scarf=True), t)
    elif t < 1.2:
        q = seg(t, 0.0, 1.0)
        snowman(pen, SMX, dict(middle=0, head=0), t)
        burst(pen, SMX, GB - 330, 0.3 + 0.7 * q)
        # head falling onto Stick
        qh = seg(t, 0.35, 1.1)
        hx = lerp(SMX, STX + 30, qh); hy = lerp(GB - 560, GB - 700, qh) - 120 * math.sin(math.pi * qh)
        snow_head(pen, hx, hy, 72, nose=False)
    elif t < 6.2:
        snowman(pen, SMX, dict(middle=0, head=0), t)
    elif t < 8.2:
        q1 = seg(t, 6.3, 6.6); q2 = seg(t, 6.7, 7.0); q3 = seg(t, 7.1, 7.4)
        snowman(pen, SMX, dict(middle=q1, head=q2, nose=t > 7.3, scarf=t > 7.45), t)
        if 7.6 < t < 8.2: fxl.append(("DONE.", SMX, GB - 830, 64, GOLD))
    else:
        snowman(pen, SMX, dict(scarf=True), t)
    # ---------- the dog
    if t < 0:                                   # pre-roll: launch from Stick's side toward the snowman
        q = (t + 1.0) / 1.0
        if q < 0.35:
            dog(pen, 420, GB, 1, t, sit=False, wag=2, ears_up=1, eye="n")
            if int(t * 12) % 2 == 0: fxl.append(("wiggle", 420, GB - 330, 40, WHITE))
        else:
            qq = (q - 0.35) / 0.65
            x = lerp(420, SMX + 10, qq); y = GB - 200 * math.sin(math.pi * qq * 0.55)
            dog(pen, x, y, 1, t, jump=1.0, ears_up=1, eye="happy")
    elif t < 1.2:                                # bursts out of the belly and lands ON the bottom ball
        q = seg(t, 0, 1.0)
        x = lerp(SMX - 20, SMX + 20, q); y = lerp(GB - 300, GB - 250, q) - 130 * math.sin(math.pi * q)
        a = dog(pen, x, y, 1, t, jump=1 - seg(t, 0.8, 1.0), ears_up=1, eye="happy", tongue=False)
        carrot(pen, a["mouth"][0] - 10, a["mouth"][1], 1, 1.0)
    elif t < 4.4:
        hop = 0.0
        if 2.9 < t < 3.4: hop = math.sin(math.pi * seg(t, 2.9, 3.35))
        if 3.6 < t < 4.1: hop = math.sin(math.pi * seg(t, 3.6, 4.05))
        a = dog(pen, SMX + 20, GB - 250 - 260 * hop, -1, t, sit=hop < 0.1, jump=hop, wag=1.5, eye="happy", tongue=False)
        carrot(pen, a["mouth"][0] + 10, a["mouth"][1], -1, 1.0)
        if 3.0 < t < 3.35 or 3.7 < t < 4.05: fxl.append(("BOING", SMX + 60, GB - 300, 56, WHITE))
    elif t < 6.2:
        if t < 5.1:
            a = dog(pen, SMX + 20, GB - 250, -1, t, sit=True, wag=3, ears_up=seg(t, 4.6, 4.8), eye="n", look=(0.0, -1))
            carrot(pen, a["mouth"][0] + 10, a["mouth"][1], -1, 1.0)
        else:
            q = seg(t, 5.1, 5.3)
            x = SMX + 20 + (t - 5.1) * 1400; y = lerp(GB - 250, GB, q)
            dog(pen, x, y, 1, t, run=(t * 3) % 1, ears_up=1, eye="happy")
            for i in range(4): pen.line([(x - 120 - i * 10, y - 60 - i * 40), (x - 300, y - 60 - i * 40)], fill=(160, 170, 190), w=5)
        if 5.1 < t < 5.6: carrot(pen, SMX - 40, GB - 262, -1, 1.0)     # dropped carrot on the ball (until Stick grabs it)
    elif t < 8.2:
        pass                                     # dog is away
    else:
        # dog returns from the right pushing a HUGE snowball, drops it, sits next to Stick
        q = seg(t, 8.2, 9.1)
        x = lerp(1250, SMX - 120, q)
        if t < 9.1:
            a = dog(pen, x, GB, -1, t, run=(t * 3) % 1, ears_up=0.5, eye="happy", tongue=False)
            pen.circ(a["mouth"][0] + 6, a["mouth"][1], 26, SNOW, w=5)
        else:
            pen.circ(SMX - 170, GB - 26, 26, SNOW, w=5)                  # the returned snowball at Stick's feet
            sitx = lerp(SMX - 120, 420, seg(t, 9.3, 9.9))
            fc = -1
            if t > 9.9: fc = 1 if t > 10.2 else -1
            ear = seg(t, 10.3, 10.5)
            dog(pen, sitx, GB, fc, t, sit=(t < 9.3 or t > 9.9) and t < 11.0, run=((t * 3) % 1) if 9.3 < t < 9.9 else 0.0,
                wag=1 + 3 * ear, ears_up=ear, eye="happy" if t < 10.3 else "n")
            if 10.9 < t < 11.6 and int(t * 12) % 2 == 0: fxl.append(("wiggle", 420, GB - 330, 40, WHITE))
    # ---------- Stick
    if t < 0:
        p = ST.standing(STX, GB, 1, expr="scared" if t > -0.3 else "angry")
        n = neck_of(p)
        if t > -0.35: p = lunge(STX, t, seg(t, -0.35, 0.0))
        else: p.hands = [(n[0] - 40, n[1] + 60), (n[0] + 40, n[1] + 70)]       # arms crossed
    elif t < 1.2:
        p = lunge(STX + 10 * seg(t, 0, 0.5), t)
        pass
    elif t < 2.6:
        p = ST.standing(STX + 20, GB, 1, expr="sad")
    elif t < 4.4:
        x = lerp(STX + 20, SMX - 200, seg(t, 2.6, 2.9))
        p = ST.standing(x, GB, 1, expr="angry" if t < 3.0 else "confused")
        n = neck_of(p)
        grab = seg(t, 2.85, 3.0) * (1 - seg(t, 3.2, 3.4)) + seg(t, 3.5, 3.65) * (1 - seg(t, 3.9, 4.1))
        p.hands = [(n[0] + 30, n[1] + 120), (n[0] + 80 + 120 * grab, n[1] + 120 - 40 * grab)]
        p.lean = 20 * grab
    elif t < 6.2:
        x = SMX - 200
        if t < 5.1:
            p = ST.standing(x, GB, 1, expr="happy")
            n = neck_of(p)
            throw = seg(t, 4.7, 4.95)
            p.hands = [(n[0] - 40, n[1] + 120), lerp2((n[0] - 120, n[1] - 120), (n[0] + 160, n[1] - 60), throw)]
            if t < 4.95: pen.circ(*p.hands[1], 28, SNOW, w=5)
            else:
                bx = n[0] + 160 + (t - 4.95) * 1600; by = n[1] - 60 - 300 * (t - 4.95) + 400 * (t - 4.95) ** 2
                pen.circ(bx, by, 28, SNOW, w=5)
            if 4.45 < t < 5.0: fxl.append(("FETCH!", x + 40, GB - 700, 64, WHITE))
        else:
            p = ST.standing(lerp(x, SMX - 150, seg(t, 5.3, 5.55)), GB, 1, expr="happy")
            n = neck_of(p); hold = t > 5.6
            p.hands = [(n[0] - 40, n[1] + 120), (n[0] + 90, n[1] - 120) if hold else (n[0] + 90, n[1] + 200)]
            if hold: carrot(pen, n[0] + 90, n[1] - 130, 1, 1.0)
            if 5.65 < t < 6.2: fxl.append(("HA!", n[0] + 20, GB - 720, 72, GOLD))
    elif t < 8.2:
        if t < 7.5:                                         # speed rebuild: zips around the snowman
            k = int(t * 9) % 3
            x = [SMX - 230, SMX + 230, SMX - 230][k]
            p = ST.standing(x, GB, 1 if k != 1 else -1, expr="angry"); p.lean = 15
            for i in range(4): pen.line([(x - 100, GB - 120 - i * 80), (x + 100, GB - 120 - i * 80)], fill=(170, 180, 200), w=5)
            if 6.4 < t < 7.4: fxl.append(("pop pop pop", SMX, GB - 900, 52, WHITE))
        else:
            p = ST.standing(lerp(SMX - 230, STX, seg(t, 7.5, 7.8)), GB, 1, expr="happy")
            n = neck_of(p); p.hands = [(n[0] - 40, n[1] + 60), (n[0] + 40, n[1] + 70)]
    else:
        p = ST.standing(STX, GB, 1, expr="happy" if t < 8.8 else "angry")
        n = neck_of(p); p.hands = [(n[0] - 40, n[1] + 60), (n[0] + 40, n[1] + 70)]
        if 9.2 < t < 9.9: fxl.append(("…", STX + 40, GB - 780, 70, WHITE))
    shadow_for(im, ST, p); pen = Pen(im); pen._t = t
    ST.draw(pen, p, t)
    if 1.2 <= t < 4.4:                                # wearing the snowman's head
        if t < 1.5: pass
        head_ball(pen, p, sad=True)
    if 0 <= t < 1.2 or 2.6 <= t < 3.0: sweat(pen, head_pos(ST, p)[0] - 80, head_pos(ST, p)[1] - 50, t)
    if 1.2 <= t < 1.6: fxl.append(("FLUMP", STX + 20, GB - 900, 56, WHITE))
    snowfall(pen, t)
    for s_, x, y, sz, col in fxl:
        txt(pen, x, y, s_, sz, col, outline=OL)
    # camera
    if t >= 0:
        zq = seg(t, 1.3, 1.9)
        zq = max(zq * (1 - seg(t, 11.3, 11.6)), 0)
    z = lerp(1.8, 1.5, zq)
    fx = lerp(440, 560, zq)
    fy = lerp(GB - 380, GB - 430, zq)
    return camera(im, z, fx, fy, shake)

def frame(t):
    img = frame_core(t - DUR if t >= LOOP else t)
    title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=4545)
    def poof(t0, v=0.3): m.add(t0, m.lp(m.noise(0.5, 6), 0.25) * 4, v)
    def pop(t0, f=700): m.add(t0, m.tone(f, 0.12, 25, f * 1.6), 0.14)
    poof(0.0, 0.45); m.thud(0.0, 0.4, 70); m.add(0.0, m.tone(900, 0.2, 10, 1400), 0.08)       # burst at 0.0
    for i in range(3): m.add(0.15 + i * 0.25, m.tone(392 - i * 40, 0.3, 6), 0.12)               # NOOO
    m.add(0.2, m.tone(880, 0.15, 12), 0.06); m.add(0.4, m.tone(990, 0.15, 12), 0.06)             # happy yips
    m.thud(1.2, 0.5, 120); poof(1.2, 0.25)                                                       # FLUMP on his head
    m.add(1.6, m.tone(330, 0.6, 3, 260), 0.07)
    for t0 in (2.95, 3.65): m.add(t0, m.tone(600, 0.2, 8, 1500), 0.14)                          # ZIP
    m.add(4.5, m.tone(660, 0.2, 8), 0.1); m.add(4.95, m.lp(m.noise(0.4, 4), 0.3) * 2, 0.2)      # FETCH + throw
    m.add(5.1, m.tone(500, 0.6, 3, 1200), 0.1)                                                   # zoom off
    m.jingle(5.65, (523, 784), 0.08, 0.14)                                                       # HA!
    for k, t0 in enumerate((6.35, 6.75, 7.15, 7.35, 7.5)): pop(t0, 600 + k * 120)              # pop pop pop
    m.ding(7.6, 0.15)                                                                            # DONE.
    tt = 8.2
    while tt < 9.1: m.add(tt, m.lp(m.noise(0.2, 6), 0.1) * 3, 0.12); tt += 0.15                  # rolling ball
    m.thud(9.1, 0.4, 90); m.add(9.3, m.tone(880, 0.12, 12), 0.06)
    m.add(10.2, m.tone(784, 0.25, 6), 0.1); m.add(10.45, m.tone(988, 0.3, 6), 0.1)              # Biscuit! WALK!
    m.add(10.35, m.tone(1200, 0.15, 10, 1600), 0.08)                                             # ears up ping
    for i in range(5): m.add(10.9 + i * 0.12, m.tone(500 + 60 * (i % 2), 0.08, 20), 0.06)       # wiggle
    m.add(11.3, m.tone(400, 0.5, 3, 1000), 0.12)                                                 # launch whoosh (loops into 0.0)
    tt = 0.0
    while tt < DUR:
        n = [523, 659, 784, 659, 587, 698, 880, 698][int(tt / 0.25) % 8]
        m.add(tt, m.tone(n, 0.2, 9), 0.035); m.add(tt, m.tone(n * 2, 0.12, 14), 0.012); tt += 0.25
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep45_dog_vs_snowman.mp4")
