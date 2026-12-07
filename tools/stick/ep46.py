"""Stick Life Daily – Episode 46: 'When you're on your phone at the bus stop…' – vardag, 8 dec 2026.
Rule 7 dec: frame 0 = ONE clear thing in big motion + Stick's face big; max 3 elements; understood without reading.
 0.0-0.7  FRAME 0: the bus is already rolling in right behind Stick; he grins at his phone, doesn't look up.
 0.7-2.4  PSSH – doors open, DING. Stick giggles at the phone.
 2.4-3.4  Doors close, the bus pulls away. Still scrolling.
 3.4-4.6  Phone buzzes – he looks at it… looks up: the bus is leaving. ?!
 4.6-7.2  He sprints after it ("WAIT!!") – the bus speeds off, exhaust puff in his face.
 7.2-8.6  Gone. Panting, sweat.
 8.6-10.8 Back at the stop. Checks the phone: "NEXT BUS: 40 MIN". Sigh… and he starts scrolling again, grinning.
10.8-12.6 Behind him the next bus rolls in… → LOOP to frame 0.
"""
import math, random
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, lerp2, head_pos, shadow_for, walk_to, run_pose, rest_hands, sweat
from stick import title_band

DUR = 12.6
LOOP = 11.0
TITLE = "When you're on your phone at the bus stop…"
ST = stick(K * 1.15)
WHITE = (255, 255, 255); YEL = (250, 196, 40); RED = (220, 50, 50)
SX = 300          # Stick at the stop
BUS_STOP_X = 520  # bus door lines up here
BL = 760          # bus length

# ------------------------------------------------------------------ background
def build_bg():
    im = Image.new("RGB", (W * S, H * S)); pen = Pen(im)
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (150, 196, 236)); g.putpixel((0, 1), (226, 236, 246))
    im.paste(g.resize((W * S, H * S), Image.BILINEAR), (0, 0))
    for bx, bw, bh, col in ((-40, 260, 640, (196, 170, 150)), (230, 300, 520, (170, 182, 200)), (540, 240, 700, (210, 190, 160)), (790, 330, 580, (180, 160, 170))):
        pen.rect(bx, GB - 330 - bh, bx + bw, GB - 330, col, w=6)
        for wy in range(GB - 330 - bh + 50, GB - 380, 110):
            for wx in range(bx + 35, bx + bw - 60, 85): pen.rect(wx, wy, wx + 50, wy + 64, (240, 236, 210), w=4)
    pen.rect(-40, GB - 330, W + 40, GB - 40, (110, 112, 122), w=0)                        # road
    for x in range(-20, W + 40, 160): pen.rect(x, GB - 190, x + 90, GB - 178, (240, 240, 230), w=0)
    pen.rect(-40, GB - 40, W + 40, H + 20, (196, 192, 186), w=6)                          # pavement
    for x in range(-40, W + 40, 120): pen.line([(x, GB - 40), (x - 60, H + 20)], fill=(176, 172, 166), w=3)
    # bus stop sign (left)
    pen.line([(110, GB + 10), (110, GB - 470)], fill=(90, 96, 110), w=12)
    pen.circ(110, GB - 520, 60, (40, 110, 200), w=6); txt(pen, 110, GB - 548, "BUS", 32, WHITE)
    return im

BG = None

# ------------------------------------------------------------------ the bus
def bus_x(t):
    """front-left x of the bus body (bus faces right). Returns None when off screen."""
    if t < 0:                         # pre-roll: rolling in, braking
        u = seg(t, -1.6, 0.7); return lerp(-BL - 50, BUS_STOP_X - 140, 1 - (1 - u) ** 2)
    if t < 0.7:
        return lerp(-BL - 50, BUS_STOP_X - 140, 1 - (1 - seg(t, -1.6, 0.7)) ** 2)
    if t < 2.6: return BUS_STOP_X - 140
    if t < 7.2: return BUS_STOP_X - 140 + 900 * seg(t, 2.6, 7.0) ** 1.5   # pulls away, accelerating
    if t >= 10.8: return lerp(-BL - 50, BUS_STOP_X - 140, 1 - (1 - seg(t - 10.8 - 0.9, -0.9, 0.7)) ** 2) if False else None
    return None

def door_open(t):
    if 0.75 <= t < 2.4: return seg(t, 0.75, 1.0) * (1 - seg(t, 2.15, 2.4))
    return 0.0

def draw_bus(pen, x, t):
    y0, y1 = GB - 520, GB - 70
    wob = 3 * math.sin(t * 18) if x is not None else 0
    pen.rect(x, y0 + wob, x + BL, y1 + wob, YEL, r=26, w=7)
    pen.rect(x, y1 - 70 + wob, x + BL, y1 - 40 + wob, RED, w=0)
    for wx in range(int(x) + 260, int(x) + BL - 40, 120):
        pen.rect(wx, y0 + 60 + wob, wx + 100, y0 + 200 + wob, (170, 214, 240), r=8, w=5)
    pen.rect(x + BL - 110, y0 + 40 + wob, x + BL - 20, y0 + 260 + wob, (170, 214, 240), r=10, w=5)   # windscreen (right)
    pen.rect(x + BL - 150, y0 - 50 + wob, x + BL - 40, y0 + wob, (40, 40, 50), r=6, w=4)
    txt(pen, x + BL - 95, y0 - 46 + wob, "5", 40, (255, 200, 60))
    # door (front part, sliding)
    dx0 = x + 110; o = door_open(t)
    pen.rect(dx0, y0 + 50 + wob, dx0 + 120, y1 - 20 + wob, (60, 70, 86) if o > 0.1 else (170, 214, 240), r=6, w=5)
    if o > 0:
        pen.rect(dx0 - 50 * o, y0 + 50 + wob, dx0 + 60 - 50 * o, y1 - 20 + wob, (170, 214, 240), w=4)
        pen.rect(dx0 + 60 + 50 * o, y0 + 50 + wob, dx0 + 120 + 50 * o, y1 - 20 + wob, (170, 214, 240), w=4)
    else:
        pen.line([(dx0 + 60, y0 + 50 + wob), (dx0 + 60, y1 - 20 + wob)], w=4)
    for wx in (x + 150, x + BL - 170):
        pen.circ(wx, y1 + 10, 58, (40, 40, 46), w=6); pen.circ(wx, y1 + 10, 24, (160, 160, 170), w=4)

def exhaust(pen, x, t, amt):
    if amt <= 0: return
    rnd = random.Random(5)
    for i in range(7):
        ph = (t * 1.5 + rnd.random()) % 1
        r = (30 + 40 * ph) * amt
        pen.circ(x - 40 - 160 * ph, GB - 110 - 40 * ph + rnd.uniform(-20, 20), r, (200, 200, 205), w=0)

def phone(pen, hand, glow=True, screen=None):
    hx, hy = hand
    pen.rect(hx - 34, hy - 62, hx + 34, hy + 62, (30, 30, 36), r=10, w=5)
    pen.rect(hx - 27, hy - 52, hx + 27, hy + 52, (120, 200, 255) if glow else (60, 70, 90), r=5, w=0)
    if glow:
        for k in range(3): pen.rect(hx - 18, hy - 38 + k * 30, hx + 18, hy - 22 + k * 30, (240, 250, 255), r=3, w=0)

# ------------------------------------------------------------------ Stick
def stick_pose(t):
    if 4.6 <= t < 7.2:                                   # sprint after the bus
        d = 560 * ease(seg(t, 4.6, 7.0))
        p = run_pose(ST, SX, d, 1, expr="scared"); p.mouth_open = 1.0
        return p
    if 7.2 <= t < 8.6:                                   # gives up, panting
        p = ST.standing(SX + 560, GB, 1, expr="sad"); p.lean = 22; p.mouth_open = 0.6
        return p
    if 8.6 <= t < 9.6:                                   # trudges back
        return walk_to(ST, SX + 560, SX, 8.6, 9.6, t, expr="sad")
    p = ST.standing(SX, GB, 1, expr="happy")
    p.head_tilt = -14                                    # looking down at the phone
    sh = head_pos(ST, p)
    hand = (sh[0] + 70, sh[1] + 70)
    p.hands = [hand, (hand[0] - 6, hand[1] + 14)]
    if 0.9 < t < 2.4: p.mouth_open = 0.5 + 0.5 * abs(math.sin(t * 9))   # giggles
    if 3.4 <= t < 4.6:
        if t < 3.9: p.expr = "confused"
        else: p.expr = "surprised"; p.head_tilt = 6; p.mouth_open = 1.0; p.look = 1
    if 9.6 <= t < 10.4: p.expr = "sad"
    return p

def stick_hand(p):
    return p.hands[0] if p.hands else None

# ------------------------------------------------------------------ frame
def cam_at(t):
    keys = [(-1, 2.05, 430), (3.4, 2.05, 430), (4.0, 2.2, 400), (4.6, 2.1, 430), (5.4, 1.8, 620), (7.0, 1.8, 760),
            (8.6, 1.9, 760), (9.6, 2.05, 430), (12.0, 2.05, 430), (99, 2.05, 430)]
    for (t0, z0, c0), (t1, z1, c1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); return lerp(z0, z1, u), lerp(c0, c1, u)
    return 2.05, 430

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    # the bus (first bus, or the next one rolling in at the end)
    bx = bus_x(t)
    if bx is not None and bx < W + 40:
        moving = (t < 0.6) or (2.7 < t < 7.2)
        if moving:
            for k in range(4): pen.line([(bx - 40 - 30 * k, GB - 420 + k * 80), (bx - 200 - 30 * k, GB - 420 + k * 80)], fill=(235, 235, 240), w=8)
        draw_bus(pen, bx, t)
        if t < 0.55:
            for k in range(3):
                yy = GB - 470 + k * 140
                pen.line([(bx + 40, yy), (bx + BL - 160, yy)], fill=(255, 246, 214), w=10)
        if 2.6 < t < 7.2: exhaust(pen, bx, t, min(1, seg(t, 2.6, 3.0)))
        if -0.4 < t < 0.7: fx.append(("PSSH", min(bx + BL - 200, 620), GB - 640, 44, WHITE))
    if 0.75 < t < 1.6: fx.append(("DING!", BUS_STOP_X + 30, GB - 660, 54, (255, 220, 80)))
    # exhaust puff in Stick's face at the end of the chase
    if 6.4 < t < 7.6:
        amt = 1 - seg(t, 7.2, 7.6)
        for i in range(5): pen.circ(SX + 560 + 60 + i * 40, GB - 430 + (i % 2) * 40, 60 * amt, (190, 190, 196), w=0)
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    ST.draw(pen, sp, t)
    h = stick_hand(sp)
    if h: phone(pen, h, glow=True)
    hs = head_pos(ST, sp)
    if 7.2 <= t < 8.6: sweat(pen, hs[0] + 30, hs[1] - 80, t)
    # phone screen bubble (readable, short)
    def bubble(s, x, y, sz=44, col=OL):
        w_ = sz * 0.6 * len(s)
        pen.rect(x - w_ / 2 - 22, y - 14, x + w_ / 2 + 22, y + sz + 20, WHITE, r=22, w=5)
        txt(pen, x, y, s, sz, col)
    if 0.9 < t < 2.3: fx.append(("haha", hs[0] + 70, hs[1] - 170, 46, OL))
    if 3.9 < t < 4.6: fx.append(("?!", hs[0] + 40, hs[1] - 200, 80, (255, 90, 80)))
    if 4.7 < t < 6.4: fx.append(("WAIT!!", hs[0] + 30, hs[1] - 220, 70, WHITE))
    if 9.7 < t < 10.6: bubble("NEXT BUS: 40 MIN", hs[0] + 120, hs[1] - 230, 40, (200, 40, 40))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL if col != OL else None)
    z, cx = cam_at(t)
    return camera(im, z, cx, GB - 400, 6 if 0.7 < t < 0.85 else 0)

def frame(t):
    img = frame_core(t - DUR if t >= LOOP else t)
    title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=4646)
    def engine(t0, d, f=70, v=0.06): m.add(t0, m.tone(f, d, 0.4) + 0.5 * m.tone(f * 2, d, 0.4), v)
    def pssh(t0): m.add(t0, m.lp(m.noise(0.6, 4), 0.5) * 3, 0.22)
    engine(0.0, 0.8); pssh(0.75); m.ding(0.85, 0.18)
    for k in range(4): m.add(1.0 + k * 0.32, m.tone(880 + 60 * (k % 2), 0.1, 30), 0.07)         # giggles
    pssh(2.2); engine(2.6, 2.0, 80, 0.08); m.add(2.8, m.tone(120, 2.0, 1.5, 300), 0.08)          # pull away
    m.add(3.45, m.tone(180, 0.35, 6) * (1 + 0.5 * m.tone(60, 0.35, 0)), 0.15)                     # bzz
    m.add(3.95, m.tone(500, 0.3, 6, 900), 0.12)                                                   # ?!
    for k in range(8): m.add(4.7 + k * 0.26, m.tone(170, 0.08, 30), 0.13)                         # running feet
    m.add(4.75, m.tone(600, 0.5, 4, 520), 0.1)                                                    # WAIT
    m.add(6.5, m.lp(m.noise(0.6, 3), 0.3) * 3, 0.2)                                               # exhaust puff
    for k in range(3): m.add(7.3 + k * 0.4, m.tone(300, 0.25, 8, 260), 0.07)                      # panting
    m.add(9.75, m.tone(392, 0.7, 3, 330), 0.1)                                                     # sad trombone-ish
    m.add(10.15, m.tone(330, 0.8, 3, 262), 0.1)
    engine(11.0, 1.6)
    # light bed
    tt = 0.0; notes = [196, 0, 247, 0, 294, 0, 247, 0]; i = 0
    while tt < DUR:
        n = notes[i % len(notes)]
        if n and not (4.6 < tt < 7.2): m.add(tt, m.tone(n, 0.2, 8), 0.07)
        if 4.6 < tt < 7.2 and i % 2 == 0: m.add(tt, m.tone(330 + 40 * (i % 4), 0.12, 10), 0.08)
        tt += 0.2; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep46_bus_phone.mp4")
