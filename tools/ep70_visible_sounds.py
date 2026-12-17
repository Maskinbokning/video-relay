"""Stick Life Daily – Episode 70: 'When every sound you make is VISIBLE…' (18 dec 2026).
NY MEKANIK (unik, ingen 'X gör Y större'): ljud blir FYSISKA bokstäver som ramlar ned och studsar.
Relaterbart: försöka öppna en prasslig chipspåse tyst när någon sover.
 0.0-1.5  FRAME 0: Stick drar upp påsen – stora gula bokstäver C-R-I-N-K-L-E sprutar ut och studsar på golvet. ?!
 1.5-3.0  Han fångar de sista bokstäverna i famnen, tittar oroligt mot Grandmas dörr (Z Z Z svävar ut under dörren).
 3.0-4.6  Han stoppar ett chips i munnen – CRUNCH – jättebokstäver faller. Han fångar 'H' precis innan den slår i golvet.
 4.6-6.4  Han smyger med bokstäverna – varje steg gör små 'tip' 'tip' bokstäver. Lägger ned dem försiktigt i en låda. Puh.
 6.4-7.6  Zzz slutar. Dörren öppnas. Grandma kommer ut, sömnig, sträcker fram handen.
 7.6-9.0  Han ger henne ett chips. Hennes CRUNCH är ENORM – bokstäverna begraver honom (bara fötterna sticker ut).
 9.0-10.6 "Mmm." Hon tar hela påsen och går. Stick tittar upp ur högen… loop.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, room, head_pos, shadow_for, walk_to, sweat
from stick import title_band

LOOP = 10.6
DUR = LOOP
TITLE = "When every sound you make is VISIBLE…"
ST = stick(K * 1.3); GM = grandma(K * 0.9 * 1.3)
WHITE = (255, 255, 255); RED_T = (230, 60, 60)
YEL = (255, 214, 60); ORG = (255, 150, 50); BLU = (120, 190, 255)
SX = 400; DOOR = 900; BOXX = 640
BAG = (40, 160, 230)

def letter_drop(ch, t, t0, x0, y0, vx, vy, floor, col, sz, catch=None):
    """returns (x, y) of a letter thrown at t0 with simple bounce; catch=(tc, x, y) freezes it in hands"""
    if t < t0: return None
    if catch and t >= catch[0]:
        return (catch[1], catch[2])
    u = t - t0; g = 2600.0
    x = x0 + vx * u; y = y0 + vy * u + 0.5 * g * u * u
    if y > floor:                                   # bounce once then settle
        # time of first impact
        a = 0.5 * g; b = vy; c = y0 - floor
        ti = (-b + math.sqrt(max(0, b * b - 4 * a * c))) / (2 * a)
        vy2 = -(vy + g * ti) * 0.35; u2 = u - ti
        x = x0 + vx * ti + vx * 0.4 * u2
        y = floor + vy2 * u2 + 0.5 * g * u2 * u2
        if y > floor: y = floor
    return (x, y)

CRINKLE = [(c, i) for i, c in enumerate("CRINKLE")]
CRUNCH = [(c, i) for i, c in enumerate("CRUNCH")]
BIG = [(c, i) for i, c in enumerate("CRUNCH")]

def stick_pose(t):
    if t < 0:                                         # pre-roll: holding the bag, about to tug
        p = ST.standing(SX, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] + 40, n[1] + 40), (n[0] + 110, n[1] + 30)]; return p
    if t < 1.5:
        q = ease(seg(t, 0.0, 0.2))
        p = ST.standing(SX, GB, 1, expr="surprised"); p.mouth_open = 1.0; p.lean = -8 * q
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] + 10, n[1] + 40 - 40 * q), (n[0] + 140, n[1] + 10 - 40 * q)]
        return p
    if t < 3.0:                                       # catches the last letters, looks at door
        p = ST.standing(SX, GB, 1, expr="scared"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] + 20, n[1] + 70), (n[0] + 120, n[1] + 70)]; p.look = 1.0 if t > 2.0 else 0.2
        return p
    if t < 4.6:
        p = ST.standing(SX, GB, 1, expr="happy" if t < 3.3 else "scared"); n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 3.3:
            p.hands = [(n[0] + 40, n[1] + 40), (lerp(n[0] + 110, n[0] + 50, seg(t, 3.0, 3.25)), lerp(n[1] + 30, n[1] - 120, seg(t, 3.0, 3.25)))]
            p.mouth_open = 0.8
        else:
            q = seg(t, 3.5, 3.9)
            p.lean = 14 * q; p.hands = [(lerp(n[0] + 40, n[0] + 150, q), lerp(n[1] + 40, n[1] + 200, q)), (lerp(n[0] + 90, n[0] + 200, q), lerp(n[1] + 40, n[1] + 200, q))]
        return p
    if t < 6.4:                                       # tiptoe to the box
        x = lerp(SX, BOXX - 120, ease(seg(t, 4.6, 5.8)))
        p = ST.standing(x, GB - 10 * abs(math.sin(t * 9)), 1, expr="scared"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] + 40, n[1] + 60), (n[0] + 120, n[1] + 60)]
        if t > 5.9:
            p.expr = "happy"; q = seg(t, 5.9, 6.2); p.lean = 16 * q
            p.hands = [(n[0] + 80, n[1] + 60 + 120 * q), (n[0] + 150, n[1] + 60 + 120 * q)]
        return p
    if t < 7.6:
        p = ST.standing(BOXX - 120, GB, 1, expr="happy" if t < 6.6 else "surprised"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 40, n[1] + 110), (n[0] + 40, n[1] + 110)]; p.look = 0.9 if t > 6.6 else 0
        if t > 6.8: p.mouth_open = 0.7
        return p
    if t < 8.3:                                       # hands her a chip
        p = ST.standing(BOXX - 120, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        q = seg(t, 7.6, 7.9); p.hands = [(n[0] - 40, n[1] + 110), (lerp(n[0] + 40, n[0] + 190, q), lerp(n[1] + 110, n[1] + 10, q))]
        return p
    return None                                       # buried under letters (drawn as feet)

def grandma_pose(t):
    if t < 6.6 or t > 10.4: return None
    if t < 7.6: return walk_to(GM, DOOR + 40, BOXX + 140, 6.6, 7.6, t, expr="sleep")
    if t < 9.1:
        p = GM.standing(BOXX + 140, GB, -1, expr="sleep" if t < 8.0 else "happy"); n = (p.hip[0], p.hip[1] - GM.torso)
        q = seg(t, 7.6, 7.9) - seg(t, 8.0, 8.2)
        p.hands = [(n[0] - 60 - 60 * q, n[1] + 30 - 40 * q), (n[0] - 20, n[1] + 80)]
        if 8.0 < t < 8.4: p.mouth_open = 1.0
        return p
    if t < 9.5:
        p = GM.standing(BOXX + 140, GB, -1, expr="happy"); n = (p.hip[0], p.hip[1] - GM.torso)
        p.hands = [(n[0] - 70, n[1] + 40), (n[0] - 20, n[1] + 80)]; return p
    return walk_to(GM, BOXX + 140, DOOR + 40, 9.5, 10.4, t, expr="happy")

BG = None
def build_bg():
    def deco(pen, im):
        pen.rect(DOOR - 110, GB - 470, DOOR + 110, GB, (150, 110, 84), r=8, w=7)          # bedroom door
        pen.circ(DOOR - 70, GB - 230, 10, (240, 200, 80), w=3)
        pen.rect(DOOR - 70, GB - 420, DOOR + 70, GB - 360, (250, 240, 220), r=6, w=4)
        txt(pen, DOOR, GB - 418, "SHHH", 34, (120, 80, 70))
        pen.rect(130, 540, 330, 760, (196, 226, 250), r=6, w=7); pen.line([(230, 540), (230, 760)], w=6)
        pen.rect(BOXX - 60, GB - 150, BOXX + 90, GB, (196, 150, 96), r=4, w=6)            # cardboard box
        pen.line([(BOXX - 60, GB - 110), (BOXX + 90, GB - 110)], w=4)
    return room(decorate=deco)

def L(pen, ch, x, y, sz, col):
    txt(pen, x, y - sz * 0.9, ch, sz, col, outline=OL)

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    # Zzz under Grandma's door while she sleeps
    if t < 6.4 or t < 0:
        for k in range(3):
            u = (t * 0.5 + k / 3) % 1
            L(pen, "Z", DOOR + 60 + 40 * u, GB - 20 - 260 * u, int(40 + 30 * u), BLU)
    # door opening
    if 6.4 <= t < 10.5:
        o = seg(t, 6.4, 6.7) - seg(t, 10.2, 10.5)
        pen.rect(DOOR - 110, GB - 470, DOOR - 110 + 220 * (1 - 0.8 * o), GB, (90, 70, 60), r=4, w=6) if o > 0.05 else None
    sp = stick_pose(t)
    if sp:
        shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
        info = ST.draw(pen, sp, t); hs = info["head"]
        hx, hy = sp.hands[1]
        if t < 8.4:                                    # chip bag
            bx, by = (sp.hands[0][0] + hx) / 2 + 10, (sp.hands[0][1] + hy) / 2
            if 3.5 < t < 6.4: bx, by = sp.hands[0][0] - 30, sp.hands[0][1] - 10
            pen.rect(bx - 45, by - 70, bx + 45, by + 60, BAG, r=10, w=5)
            txt(pen, bx, by - 30, "CHIPS", 26, WHITE)
    else:
        hs = (BOXX - 120, GB - 300)
    # CRINKLE letters burst at t=0 (already flying in frame 0)
    for ch, i in CRINKLE:
        x0 = SX - 60 + i * 75; y0 = GB - 560
        vx = -120 + i * 55; vy = -700
        catch = None
        if i >= 4: catch = (2.0 + 0.15 * (i - 4), SX + 60 + (i - 4) * 50, GB - 420 + (i - 4) * 10)
        if t >= 4.6 and i >= 4: continue                 # carried in the bag pile later
        tt = t + 0.12
        pos = letter_drop(ch, tt, 0.0, x0, y0, vx, vy, GB - 8, YEL, 90, catch)
        if pos and t < 4.6: L(pen, ch, pos[0], pos[1], 90, YEL)
        elif pos and i < 4 and t < 6.0: L(pen, ch, pos[0], pos[1], 90, YEL)
    # CRUNCH from Stick's mouth, he catches the H
    if 3.15 <= t < 6.0:
        for ch, i in CRUNCH:
            x0 = SX + 10 + i * 80; y0 = GB - 700
            catch = (3.9, SX + 200, GB - 260) if ch == "H" else None
            pos = letter_drop(ch, t, 3.15, x0, y0, 80 + i * 30, -450, GB - 8, ORG, 110, catch)
            if pos: L(pen, ch, pos[0], pos[1], 110, ORG)
    # tip tip
    if 4.7 < t < 5.9:
        for k in range(int((t - 4.7) / 0.25) + 1):
            xx = lerp(SX, BOXX - 120, ease(seg(4.7 + k * 0.25, 4.6, 5.8)))
            a = 1 - min(1, (t - 4.7 - k * 0.25) / 0.6)
            if a > 0: txt(pen, xx + 40, GB - 70 - 40 * (1 - a), "tip", 34, (255, 240, 180), outline=OL)
    # Grandma
    gp = grandma_pose(t)
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        if t >= 9.1 and gp.hands:                      # she takes the bag
            hx, hy = gp.hands[0]; pen.rect(hx - 45, hy - 70, hx + 45, hy + 60, BAG, r=10, w=5); txt(pen, hx, hy - 30, "CHIPS", 26, WHITE)
    # Grandma's HUGE CRUNCH burying Stick
    if t >= 8.0:
        for ch, i in BIG:
            x0 = BOXX + 60; y0 = GB - 820
            tgt_x = BOXX - 320 + i * 75
            pos = letter_drop(ch, t, 8.0 + i * 0.05, x0, y0, (tgt_x - x0) / 0.55, -300, GB - 8 - (i % 2) * 150, ORG, 230)
            if pos: L(pen, ch, pos[0], pos[1], 230, ORG)
        if t > 8.7:                                    # Stick's feet sticking out
            for dx in (-30, 30):
                pen.line([(BOXX - 140 + dx, GB - 6), (BOXX - 170 + dx, GB - 60)], w=12)
    if 9.6 < t < 10.4:                                  # pops head out
        q = seg(t, 9.6, 9.9)
        pen.circ(BOXX - 140, GB - 150 - 90 * q, ST.R, (255, 255, 255), w=7)
        pen.circ(BOXX - 155, GB - 160 - 90 * q, 7, OL, w=0); pen.circ(BOXX - 125, GB - 160 - 90 * q, 7, OL, w=0)
    if 0.5 < t < 1.5: fx.append(("?!", hs[0] + 10, hs[1] - 220, 96, RED_T))
    if 2.0 < t < 3.0: fx.append(("shhh…", hs[0] + 30, hs[1] - 210, 56, WHITE))
    if 6.1 < t < 6.6: fx.append(("phew", hs[0] + 30, hs[1] - 210, 56, WHITE))
    if 6.5 < t < 7.4: fx.append(("…?!", hs[0] + 30, hs[1] - 210, 80, RED_T))
    if 9.2 < t < 10.0: fx.append(("Mmm.", BOXX + 140, GB - 780, 60, WHITE))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    keys = [(-1, 1.9, 470, GB - 520), (2.8, 1.9, 470, GB - 520), (4.6, 1.6, 520, GB - 540), (6.3, 1.35, 600, GB - 560),
            (7.6, 1.3, 640, GB - 560), (8.9, 1.25, 620, GB - 540), (10.0, 1.5, 560, GB - 540), (10.4, 1.9, 470, GB - 520), (99, 1.9, 470, GB - 520)]
    z, cx, cy = keys[-1][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); z, cx, cy = lerp(z0, z1, u), lerp(x0, x1, u), lerp(y0, y1, u); break
    shake = 10 if (8.25 < t < 8.6) else (5 if -0.02 < t < 0.1 else 0)
    return camera(im, z, cx, cy, shake)

def frame(t):
    tt = t - LOOP if t >= LOOP - 0.4 else t
    img = frame_core(tt); title_band(img, TITLE)
    if LOOP - 2.2 < t < LOOP - 0.35:
        pen = Pen(img)
        txt(pen, W / 2 / S, 1420 / S, "Tag the LOUDEST", 64 / S, (255, 255, 255), outline=OL)
        txt(pen, W / 2 / S, 1500 / S, "snacker you know 👇".replace(" 👇", ""), 64 / S, (255, 214, 60), outline=OL)
    return img

def audio():
    m = Mix(DUR, seed=7070)
    def crinkle(t0, v=0.12):
        for k in range(7): m.add(t0 + k * 0.035, m.lp(m.noise(0.05, 40), 0.6) * 3, v)
    crinkle(0.0)
    for k in range(7): m.add(0.35 + k * 0.08, m.tone(300 + k * 40, 0.08, 20), 0.08)   # letters bouncing
    m.add(0.5, m.tone(300, 0.5, 3, 150), 0.1)
    for k in range(2): m.add(2.0 + k * 0.15, m.tone(700, 0.06, 30), 0.06)
    m.add(3.15, m.lp(m.noise(0.2, 12), 0.3) * 4, 0.16)                       # CRUNCH
    for k in range(5): m.add(3.5 + k * 0.08, m.tone(250 + k * 30, 0.08, 20), 0.08)
    m.ding(3.9, 0.08)
    for k in range(5): m.add(4.75 + k * 0.25, m.tone(1800, 0.03, 60), 0.05)  # tip tip
    m.add(6.1, m.tone(500, 0.3, 6, 300), 0.06)
    m.add(6.45, m.tone(180, 0.4, 6, 120), 0.1)                               # door creak
    m.add(8.0, m.lp(m.noise(0.4, 5), 0.25) * 5, 0.25); m.thud(8.3, 0.5, 70)  # GIANT CRUNCH
    m.ding(9.25, 0.08)
    tt = 0.0; notes = [392, 330, 349, 294]; i = 0
    while tt < DUR:
        if not (7.9 < tt < 8.7): m.add(tt, m.tone(notes[i % 4] / 2, 0.14, 10), 0.05); m.add(tt + 0.1, m.tone(1568, 0.04, 40), 0.015)
        tt += 0.25; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep70_visible_sounds.mp4")
