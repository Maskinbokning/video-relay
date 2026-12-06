"""Stick Life Daily – Episode 43: 'When you open the fridge for the 5th time…' – FORMAT B (dela med en vän), 7 dec 2026.
Stick-version of the (never published) ZIG fridge idea. Kitchen at night. Frame 0 = fridge already swinging open, cold mist,
tiny butler inside: "Still nothing, sir."
 0.0-1.6  open: empty fridge, butler holds one lettuce leaf. "Still nothing, sir."
 1.6-3.4  closes, walks away… stops… comes straight back.
 3.4-5.0  opens: butler holds a sign "SAME AS 1 MIN AGO".
 5.0-7.0  closes, opens again fast: light dimmed, butler asleep, sign "CLOSED zzz". Stick: "Just ONE snack?"
 7.0-7.6  the butler SLAMS the door from inside, Stick is blown back, the "BUY FOOD (!!!)" note lands on his face.
 7.6-10.2 Grandma walks in, opens: fridge is FULL and glowing, the butler bows "Madam." She takes the cake and leaves.
10.2-12.3 Stick peels off the note, jaw drops, marches back and yanks it open → LOOP to frame 0.
"""
import math, random
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, lerp2, head_pos, shadow_for, walk_to, room, rest_hands
from stick import title_band

DUR = 12.3
LOOP = 11.8
TITLE = "When you open the fridge for the 5th time…"
ST = stick(K * 1.1); GM = grandma(K * 0.9 * 1.1)
WHITE = (255, 255, 255); RED = (230, 50, 60); GOLD = (255, 205, 60); GREEN = (80, 180, 90)
FX0, FX1 = 380, 660            # fridge body
FTOP = GB - 780
SX = 265                      # Stick at the fridge
BACKX = 160                    # Stick after the slam
GX = 300                      # Grandma at the fridge
NOTE = (470, GB - 470)        # the BUY FOOD note on the closed door

# ------------------------------------------------------------------ timeline helpers
def door_open(t):
    """0 closed .. 1 open"""
    ks = [(-0.2, 0), (0.12, 1), (1.6, 1), (1.95, 0), (3.05, 0), (3.4, 1), (5.0, 1), (5.3, 0), (5.45, 0), (5.7, 1),
          (7.0, 1), (7.12, 0), (8.05, 0), (8.4, 1), (9.6, 1), (9.9, 0), (11.35, 0), (11.85, 1), (99, 1)]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, seg(t, t0, t1))
    return 0.0

def state(t):
    if t < 3.0 or t >= 11.3: return "leaf"
    if t < 5.2: return "sign"
    if t < 7.6: return "sleep"
    return "full"

def stick_x(t):
    if t < 1.9: return SX
    if t < 2.5: return lerp(SX, SX - 130, seg(t, 1.9, 2.5))        # walks away
    if t < 2.8: return SX - 130                                     # stops
    if t < 3.15: return lerp(SX - 130, SX, seg(t, 2.8, 3.15))       # straight back
    if t < 7.0: return SX
    if t < 7.45: return lerp(SX, BACKX, seg(t, 7.0, 7.45))          # blown back
    if t < 10.6: return BACKX
    return lerp(BACKX, SX, seg(t, 10.6, 11.6))

# ------------------------------------------------------------------ props
def mist(pen, t, amt):
    if amt <= 0: return
    rnd = random.Random(7)
    for i in range(9):
        ph = (t * 0.6 + rnd.random()) % 1
        x = FX0 + 40 + rnd.random() * 220 - 90 * ph
        y = GB - 40 - rnd.random() * 160 + 30 * ph
        r = (14 + 16 * rnd.random()) * (0.6 + ph) * amt
        c = int(235 - 20 * ph)
        pen.circ(x, y, r, (c, c + 8, 255) if c + 8 <= 255 else (c, 250, 255), w=0)

def food(pen, t):
    # top shelf: cake + bottles
    pen.rect(400, FTOP + 150, 520, FTOP + 250, (255, 190, 210), r=10, w=5)
    pen.rect(400, FTOP + 140, 520, FTOP + 165, WHITE, r=8, w=4)
    pen.circ(460, FTOP + 125, 14, RED, w=4)
    for k, col in enumerate(((120, 200, 120), (250, 170, 60), (110, 160, 240))):
        x = 545 + k * 32
        pen.rect(x, FTOP + 140, x + 24, FTOP + 250, col, r=6, w=4)
    # middle: chicken + grapes + pizza
    pen.ell(400, FTOP + 360, 520, FTOP + 440, (205, 130, 60), w=5)
    pen.line([(515, FTOP + 390), (545, FTOP + 375)], fill=(250, 245, 230), w=12)
    for k in range(7): pen.circ(565 + (k % 3) * 18, FTOP + 380 + (k // 3) * 18, 11, (150, 80, 180), w=3)
    # bottom: watermelon, eggs, cheese
    pen.chord(400, FTOP + 520, 520, FTOP + 640, 0, 180, (230, 70, 80), w=5)
    for k in range(4): pen.ell(545 + k * 22, FTOP + 560, 563 + k * 22, FTOP + 585, (255, 250, 235), w=3)
    pen.rect(545, FTOP + 600, 630, FTOP + 640, GOLD, r=4, w=4)

def butler(pen, x, y, mode, t, push=0.0, k=1.5):
    """tiny stick butler standing on a shelf at foot point (x, y). Faces left (toward Stick)."""
    bow = 0.0
    if mode == "bow": bow = 0.6 * math.sin(min(1, max(0, (t - 8.45) / 0.5)) * math.pi * 0.5)
    shrug = 0.0
    if mode == "leaf": shrug = max(0.0, math.sin(max(0.0, t - 0.15) * 4.0)) if (t < 1.6 or t > 11.5) else 0.0
    def P(dx, dy): return (x + dx * k, y + dy * k)
    hx, hy = P(-30 * bow, -120 + 22 * bow - 6 * shrug)
    pen.line([P(-14, 0), P(0, -50), P(14, 0)], w=7)
    pen.line([P(0, -50), (hx, hy + 22 * k)], w=7)
    pen.poly([(hx - 12 * k, hy + 30 * k), (hx, hy + 36 * k), (hx - 12 * k, hy + 42 * k)], OL, w=0)
    pen.poly([(hx + 12 * k, hy + 30 * k), (hx, hy + 36 * k), (hx + 12 * k, hy + 42 * k)], OL, w=0)
    pen.circ(hx, hy, 22 * k, WHITE, w=5)
    if mode == "sleep":
        for ex in (-8, 6): pen.arc(hx + (ex - 6) * k, hy - 6 * k, hx + (ex + 6) * k, hy + 4 * k, 20, 160, w=3)
        z = (t * 1.2) % 1
        txt(pen, hx + (26 + 14 * z) * k, hy - (50 + 30 * z) * k, "z", 30, (90, 90, 120))
    else:
        for ex in (-8, 6): pen.circ(hx + ex * k, hy - 3 * k, 3.5 * k, OL, w=0)
        if mode == "leaf":
            pen.line([(hx - 9 * k, hy + 8 * k), (hx + 7 * k, hy + 8 * k)], w=3)   # deadpan
        else:
            pen.arc(hx - 9 * k, hy, hx + 7 * k, hy + 12 * k, 20, 160, w=3)
    sh = P(0, -70 - 6 * shrug)
    if mode == "leaf":
        hand = P(-30, -92 - 14 * shrug)
        pen.line([sh, hand], w=6); pen.line([sh, P(26, -88 - 14 * shrug)], w=6)
        pen.poly([hand, (hand[0] - 14 * k, hand[1] - 34 * k), (hand[0] + 6 * k, hand[1] - 52 * k), (hand[0] + 12 * k, hand[1] - 20 * k)], GREEN, w=4)
    elif mode in ("sign", "sleep"):
        pen.line([sh, P(-34, -112)], w=6); pen.line([sh, P(34, -112)], w=6)
        if mode == "sign":
            pen.rect(x - 110, y - 112 * k - 125, x + 110, y - 112 * k, WHITE, r=6, w=5)
            txt(pen, x, y - 112 * k - 110, "SAME AS", 30, OL); txt(pen, x, y - 112 * k - 70, "1 MIN AGO", 30, OL)
        else:
            pen.rect(x - 95, y - 112 * k - 115, x + 95, y - 112 * k, (255, 205, 210), r=6, w=5)
            txt(pen, x, y - 112 * k - 100, "CLOSED", 32, (200, 30, 40)); txt(pen, x, y - 112 * k - 60, "zzz", 28, (200, 30, 40))
    elif mode == "bow":
        pen.line([(hx + 4 * k, hy + 30 * k), (hx - 30 * k, hy + 50 * k)], w=6); pen.line([(hx + 4 * k, hy + 30 * k), (hx + 30 * k, hy + 60 * k)], w=6)
    elif mode == "push":
        tip = (x - (40 + 140 * push) * k, y - 80 * k)
        pen.line([sh, tip], w=8); pen.line([sh, P(18, -38)], w=6)

def fridge(pen, t):
    o = door_open(t); st = state(t)
    dim = 0.45 if st == "sleep" and t > 5.8 else 1.0
    glow = st == "full" and o > 0.2
    # glow halo on the wall/floor
    if False:
        a = o * (1.6 if glow else 1.0) * dim
        for r, c in ((300, (255, 248, 200)), (220, (255, 252, 220))):
            col = tuple(int(lerp(bc, cc, min(1, 0.35 * a))) for bc, cc in zip((120, 126, 160), c))
            pen.ell(FX0 - r * 0.7, GB - 420 - r, FX1 + r * 0.7, GB + 60, col, w=0)
    # body
    pen.rect(FX0 - 10, FTOP - 10, FX1 + 10, GB + 2, (236, 240, 246), r=18, w=6)
    # interior
    lit = tuple(int(c * dim) for c in ((255, 250, 205) if not glow else (255, 252, 225)))
    pen.rect(FX0 + 12, FTOP + 14, FX1 - 12, GB - 18, lit, r=10, w=5)
    for sy in (FTOP + 255, FTOP + 450, FTOP + 645):
        pen.line([(FX0 + 16, sy), (FX1 - 16, sy)], fill=(170, 190, 215), w=6)
    if st == "full": food(pen, t)
    else:
        pen.rect(FX0 + 60, FTOP + 580, FX0 + 100, FTOP + 640, (240, 200, 60), r=4, w=4)   # one sad cheese
    # butler on the middle shelf
    bm = {"leaf": "leaf", "sign": "sign", "sleep": "sleep", "full": "bow"}[st]
    push = 0.0
    if 6.95 < t < 7.2: bm, push = "push", seg(t, 6.95, 7.12)
    if o > 0.15 or bm == "push": butler(pen, 560, FTOP + 450, bm, t, push)
    # door
    ex = lerp(FX0, FX1 + 110, o)                     # free edge x
    sp = 34 * math.sin(math.pi * min(o, 1) * 0.5)    # perspective spread of the free edge
    if o < 0.97:
        pen.poly([(FX1 + 4, FTOP - 6), (ex, FTOP - 6 - sp), (ex, GB + 2 + sp * 0.3), (FX1 + 4, GB + 2)], (244, 247, 252), w=6)
    else:
        pen.poly([(FX1 + 4, FTOP - 6), (ex, FTOP - 6 - sp), (ex, GB + 2 + sp * 0.3), (FX1 + 4, GB + 2)], (226, 232, 240), w=6)
        for k in range(3):                            # door shelves (inside of the door)
            yy = FTOP + 200 + k * 200
            pen.line([(FX1 + 16, yy), (ex - 12, yy - sp * 0.4)], fill=(190, 200, 215), w=5)
    # handle + note on the door front (only visible while mostly closed)
    if o < 0.5:
        hx = lerp(FX0 + 30, FX1, o * 2)
        pen.rect(hx - 8, GB - 560, hx + 8, GB - 400, (180, 186, 196), r=6, w=4)
        note_on = 0 <= t < 7.12
        if note_on:
            nx = lerp(NOTE[0], FX1, o * 2)
            pen.rect(nx - 50, NOTE[1] - 50, nx + 50, NOTE[1] + 50, (255, 236, 120), r=4, w=4)
            txt(pen, nx, NOTE[1] - 34, "BUY FOOD", 20, OL); txt(pen, nx, NOTE[1] - 6, "(!!!)", 20, (200, 30, 40))
    return o, ex

def handle_pos(t):
    o = door_open(t)
    return (lerp(FX0 + 30, FX1 + 110, o), GB - 480)

# ------------------------------------------------------------------ room
def decorate(pen, im):
    pen.rect(-20, GB - 520, FX0 - 30, GB - 470, (110, 90, 80), w=5)            # counter top (left)
    pen.rect(-20, GB - 470, FX0 - 30, GB, (150, 120, 100), w=5)
    for x in (40, 200): pen.rect(x, GB - 440, x + 130, GB - 40, (165, 135, 112), r=6, w=4)
    pen.rect(760, 420, 1000, 700, (30, 36, 70), r=6, w=6)                      # night window
    pen.circ(930, 480, 26, (250, 245, 210), w=3)                                # moon
    pen.line([(880, 420), (880, 700)], w=6); pen.line([(760, 560), (1000, 560)], w=6)
    pen.rect(820, 790, 900, 870, WHITE, r=40, w=5)                              # wall clock
    pen.line([(860, 830), (860, 800)], w=5); pen.line([(860, 830), (884, 840)], w=4)

BG = None
def bg():
    global BG
    if BG is None:
        BG = room(wall=((150, 160, 196), (118, 126, 162)), stripe=(140, 150, 186), floor=(120, 110, 130), board=(100, 92, 112),
                  tiles=True, decorate=decorate)
    return BG.copy()

def V(z, cx, gfrac=0.86):
    ze = max(1.0, z * 0.84); ch = H / ze
    cy = GB - (gfrac - 0.5) * ch
    return z, cx - 80 / z, cy - 150 / z

def cam_at(t):
    keys = [(-1, 1.84, 280), (1.5, 1.84, 280), (2.2, 1.75, 250), (3.2, 1.84, 280), (5.0, 1.84, 280), (5.6, 1.84, 300),
            (6.9, 1.84, 300), (7.4, 1.71, 260), (8.0, 1.71, 260), (8.6, 1.8, 280), (10.2, 1.8, 280), (10.6, 1.94, 230),
            (11.1, 1.94, 230), (11.8, 1.84, 280), (99, 1.84, 280)]
    for (t0, z0, c0), (t1, z1, c1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = seg(t, t0, t1); return lerp(z0, z1, u), lerp(c0, c1, u)
    return 1.85, 280

# ------------------------------------------------------------------ frame
def stick_pose(t):
    x = stick_x(t)
    if 1.9 <= t < 2.5:
        sp = walk_to(ST, SX, SX - 130, 1.9, 2.5, t, expr="sad")
    elif 2.8 <= t < 3.15:
        sp = walk_to(ST, SX - 130, SX, 2.8, 3.15, t, expr="confused")
    elif 10.6 <= t < 11.6:
        sp = walk_to(ST, BACKX, SX, 10.6, 11.6, t, expr="angry")
    else:
        face = -1 if 2.5 <= t < 2.8 and t < 2.62 else 1
        if t < 1.6: e = "sad"
        elif t < 2.8: e = "sad"
        elif t < 5.0: e = "sad"
        elif t < 7.0: e = "angry"
        elif t < 8.2: e = "scared"
        elif t < 10.6: e = "surprised"
        else: e = "angry"
        sp = ST.standing(x, GB, face, expr=e)
    if 5.8 < t < 7.0: sp.mouth_open = 1.0; sp.lean = 12
    if 7.0 <= t < 7.6:                                   # blown back
        sp.lean = -28 * (1 - seg(t, 7.4, 7.8)); sp.mouth_open = 1.0
    if 8.6 < t < 10.4: sp.mouth_open = 1.0               # jaw drop
    # hands: reach the handle while the door is near
    hp = handle_pos(t)
    reach = abs(hp[0] - sp.hip[0]) < 175 and (t < 7.0 or t > 11.2)
    if reach and (door_open(t) < 0.99 or t < 0.2 or (3.0 < t < 3.6) or (5.2 < t < 5.9) or t > 11.2):
        sp.hands = [rest_hands(ST, sp)[0], (hp[0] - 6, hp[1])]
    return sp

def frame_core(t):
    im = bg(); pen = Pen(im); pen._t = t
    z, cx = cam_at(t); fx = []
    o, ex = fridge(pen, t)
    mist(pen, t, min(1.0, o * 1.3) * (1 - seg(t, 7.0, 7.2) if 6.9 < t < 7.6 else 1))
    # Grandma
    gp = None
    if 7.5 <= t < 10.9:
        if t < 8.1: gp = walk_to(GM, -170, GX, 7.5, 8.1, t, expr="happy")
        elif t < 9.9: gp = GM.standing(GX, GB, 1, expr="happy")
        else: gp = walk_to(GM, GX, -200, 9.9, 10.9, t, expr="happy")
        if 8.0 < t < 8.45:
            gp.hands = [rest_hands(GM, gp)[0], handle_pos(t)]
        if 9.0 < t < 9.9:                                  # takes the cake
            gp.hands = [rest_hands(GM, gp)[0], lerp2((440, FTOP + 200), (GX + 60, GB - 330), seg(t, 9.1, 9.6))]
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    ST.draw(pen, sp, t)
    # note flies onto Stick's face, then he peels it off
    hs = head_pos(ST, sp)
    if 7.12 <= t < 10.9:
        if t < 7.5:
            u = seg(t, 7.12, 7.5); p = (lerp(NOTE[0], hs[0] + 18, u), lerp(NOTE[1], hs[1], u) - 120 * math.sin(math.pi * u))
            ang = u
        elif t < 8.5: p = (hs[0] + 18, hs[1])
        else:
            u = seg(t, 8.5, 9.0); p = (lerp(hs[0] + 18, hs[0] + 70, u), lerp(hs[1], GB - 30, u));
        pen.rect(p[0] - 46, p[1] - 46, p[0] + 46, p[1] + 46, (255, 236, 120), r=4, w=4)
        txt(pen, p[0], p[1] - 30, "BUY FOOD", 18, OL); txt(pen, p[0], p[1] - 4, "(!!!)", 18, (200, 30, 40))
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        if t >= 9.35:                                      # cake in her hand
            h = gp.hands[1] if gp.hands else (gp.hip[0] + 40, gp.hip[1] + 40)
            if t >= 9.9: h = (gp.hip[0] - 40, gp.hip[1] - 10)
            pen.rect(h[0] - 50, h[1] - 60, h[0] + 50, h[1] + 10, (255, 190, 210), r=10, w=5)
            pen.rect(h[0] - 50, h[1] - 68, h[0] + 50, h[1] - 48, WHITE, r=8, w=4)
            pen.circ(h[0], h[1] - 80, 12, RED, w=4)
    # --- texts (one at a time)
    def bubble(s, x, y, sz=40, col=OL):
        f = sz * 0.6 * len(s)
        pen.rect(x - f / 2 - 20, y - 12, x + f / 2 + 20, y + sz + 18, WHITE, r=24, w=5)
        pen.poly([(x + 10, y + sz + 14), (x + 30, y + sz + 46), (x + 40, y + sz + 14)], WHITE, w=0)
        pen.line([(x + 10, y + sz + 18), (x + 30, y + sz + 46), (x + 42, y + sz + 18)], w=5)
        txt(pen, x, y, s, sz, col)
    if (-0.1 < t < 1.6) or t >= 11.55: bubble("Still nothing, sir.", 500, FTOP + 150, 34)
    if 2.4 < t < 2.95: fx.append(("…", SX - 130, GB - 560, 60, WHITE))
    if 6.0 < t < 7.0: bubble("Just ONE snack?", SX + 40, GB - 640, 36)
    if 7.0 <= t < 7.7: fx.append(("SLAM!", 470, FTOP + 60, 76, (255, 120, 90)))
    if 8.5 < t < 9.4: bubble("Madam.", 560, FTOP + 150, 36)
    if 9.5 < t < 10.4: fx.append(("…?!", BACKX + 40, GB - 600, 60, WHITE))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    shake = 9 if 7.0 < t < 7.3 else 0
    zz, fxx, fyy = V(z, cx)
    return camera(im, zz, fxx, fyy, shake)

def frame(t):
    img = frame_core(t - DUR if t >= LOOP else t)
    title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=4343)
    def hum(t0, d, v=0.05): m.add(t0, m.tone(120, d, 0.2) + 0.5 * m.tone(240, d, 0.2), v)
    def opn(t0): m.add(t0, m.lp(m.noise(0.35, 6), 0.25) * 3, 0.25); m.add(t0, m.tone(700, 0.12, 20, 500), 0.08); hum(t0, 1.0)
    def cls(t0, v=0.35): m.thud(t0, v, 110); m.add(t0, m.tone(300, 0.08, 30), 0.1)
    opn(-0.0 + 0.0); m.add(0.15, m.tone(660, 0.18, 8), 0.12); m.add(0.4, m.tone(523, 0.25, 8), 0.12)   # "still nothing" ta-da (flat)
    cls(1.85)
    for k in range(3): m.add(1.95 + k * 0.2, m.tone(180, 0.08, 30), 0.12)                               # steps
    for k in range(2): m.add(2.85 + k * 0.15, m.tone(200, 0.08, 30), 0.12)
    opn(3.15); m.add(3.5, m.tone(392, 0.4, 6), 0.1)
    cls(5.2, 0.25); opn(5.5)
    m.add(5.9, m.tone(220, 0.8, 3, 180), 0.05)                                                           # dim light buzz
    m.add(6.1, m.tone(500, 0.5, 4, 700), 0.08)                                                           # pleading
    m.thud(7.05, 0.8, 70); m.add(7.05, m.lp(m.noise(0.5, 6), 0.4) * 4, 0.35)                             # SLAM
    m.add(7.15, m.tone(900, 0.4, 5, 300), 0.12)                                                          # whoosh back
    m.add(7.45, m.tone(1200, 0.08, 30), 0.12)                                                            # note slap
    for k in range(3): m.add(7.55 + k * 0.18, m.tone(170, 0.08, 30), 0.1)                                # Grandma steps
    opn(8.15)
    m.jingle(8.35, (784, 988, 1175, 1568), 0.08, 0.2)                                                    # heavenly glow
    m.add(8.35, m.tone(1046, 1.6, 1.2), 0.08); m.add(8.35, m.tone(1318, 1.6, 1.2), 0.06)
    m.add(9.4, m.tone(880, 0.2, 8), 0.1); cls(9.85, 0.25)
    for k in range(4): m.add(10.0 + k * 0.2, m.tone(170, 0.08, 30), 0.1)
    m.add(9.5, m.tone(300, 0.6, 3, 150), 0.12)                                                            # Stick: ?!
    for k in range(4): m.add(10.7 + k * 0.22, m.tone(200, 0.08, 30), 0.14)                               # stomps back
    opn(11.4); m.add(11.85, m.tone(660, 0.18, 8), 0.12)
    # sneaky late-night bass bed
    tt = 0.0; notes = [110, 0, 131, 0, 147, 0, 131, 0, 110, 0, 98, 0, 110, 123, 131, 0]; i = 0
    while tt < DUR:
        n = notes[i % len(notes)]
        if n and not (6.95 < tt < 7.5) and not (8.3 < tt < 9.0):
            m.add(tt, m.tone(n, 0.22, 7), 0.11); m.add(tt, m.tone(n * 2, 0.12, 14), 0.03)
        if i % 4 == 2 and not (6.95 < tt < 7.5): m.add(tt, m.lp(m.noise(0.05, 60), 0.6) * 2, 0.05)
        tt += 0.19; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep43_fridge_5th_time.mp4")
