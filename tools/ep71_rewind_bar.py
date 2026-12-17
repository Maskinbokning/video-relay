"""Stick Life Daily – Episode 71: 'He found the REWIND bar…' (18 dec 2026).
NY MEKANIK (unik): en uppspelningslinje ligger på golvet – Stick kan spola tillbaka verkligheten.
Relaterbart: önska att man kunde ångra en spilld kopp.
 0.0-1.6  FRAME 0: kakaomuggen tippar över bordskanten – SPLASH på golvet. Stick: NO!
 1.6-2.8  En lysande spellinje syns på golvet. Stick lägger märke till den. "…?"
 2.8-4.4  Han tar tag i pricken och drar BAKÅT – kakaon flyger upp i muggen, muggen hoppar upp på bordet ⏪
 4.4-6.0  Han skjuter muggen till mitten av bordet. Tummen upp. "Fixed."
 6.0-7.4  Grandma kommer in med en mopp, ser linjen, tar pricken.
 7.4-8.6  Hon drar FRAMÅT ⏩ – Stick åker runt och moppar i snabbspolning, klockan snurrar.
 8.6-10.6 Golvet blänker, Stick står svettig med moppen. "Skipped to the part where you clean." → loop.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, room, head_pos, shadow_for, walk_to, sweat, speed
from stick import title_band

LOOP = 10.6
DUR = LOOP
TITLE = "He found the REWIND bar…"
ST = stick(K * 1.3); GM = grandma(K * 0.9 * 1.3)
WHITE = (255, 255, 255); RED_T = (230, 60, 60); COCOA = (120, 70, 40)
TX0, TX1, TY = 470, 800, GB - 300           # table top
EDGE = 790; MID = 640
BX0, BX1, BY = 160, 940, GB + 90            # rewind bar on the floor
SX = 330

def scene_s(t):
    """scene clock for the mug (rewind / freeze)"""
    if t < 0: return t - 0.0 + 0.4
    if t < 2.9: return min(t + 0.4, 1.9)
    if t < 4.3: return lerp(1.9, 0.0, ease(seg(t, 2.9, 4.2)))
    return 0.0

def mug_state(s, t):
    """returns (x, y, angle_deg, puddle_r, on_floor)"""
    x0 = EDGE if t < 4.5 else lerp(EDGE, MID, ease(seg(t, 4.5, 5.1)))
    if s <= 0.0: return (x0, TY - 45, 0, 0, False)
    if s < 0.35: return (x0 + 30 * s / 0.35, TY - 45, 70 * s / 0.35, 0, False)   # tipping over the edge
    if s < 0.8:
        u = (s - 0.35) / 0.45
        return (x0 + 30 + 80 * u, lerp(TY - 45, GB - 40, u * u), 70 + 200 * u, 0, False)
    pr = min(1, (s - 0.8) / 0.6)
    return (x0 + 110, GB - 30, 270, pr, True)

def draw_mug(pen, x, y, ang, fill_cocoa=True):
    a = math.radians(ang); c, s_ = math.cos(a), math.sin(a)
    def R(px, py): return (x + px * c - py * s_, y + px * s_ + py * c)
    pen.poly([R(-34, -45), R(34, -45), R(30, 45), R(-30, 45)], (240, 80, 80), w=5)
    pen.line([R(34, -25), R(58, -20), R(58, 15), R(32, 22)], w=7)
    if fill_cocoa and ang < 20: pen.poly([R(-30, -40), R(30, -40), R(30, -30), R(-30, -30)], COCOA, w=0)

def stick_pose(t):
    if t < 0.0 or t >= 10.2:
        p = ST.standing(SX + 140, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 40, n[1] + 110), (n[0] + 120, n[1] + 30)]; return p
    if t < 1.6:
        q = ease(seg(t, 0.0, 0.3))
        p = ST.standing(SX + 140, GB, 1, expr="scared"); p.lean = 18 * q; p.mouth_open = 1.0
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] - 40, n[1] + 60), (n[0] + 140 + 60 * q, n[1] + 40 + 80 * q)]
        return p
    if t < 2.8:
        p = ST.standing(SX + 140, GB, 1, expr="sad" if t < 2.0 else "confused"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 40, n[1] + 110), (n[0] + 40, n[1] + 110)]; p.look = 0.3; p.head_tilt = 10 if t > 2.0 else 0
        return p
    if t < 4.4:                                       # grabbing the dot and dragging back
        dx = dot_x(t)
        p = ST.standing(dx + 150, GB, -1, expr="happy" if t > 3.4 else "surprised"); p.lean = 40
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(dx + 10, BY - 14), (dx - 6, BY - 8)]
        return p
    if t < 6.0:
        x = lerp(dot_x(4.39) + 150, MID - 200, ease(seg(t, 4.4, 4.9)))
        p = ST.standing(x, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 5.2: p.hands = [(n[0] - 30, n[1] + 110), (lerp(n[0] + 140, MID - 40, seg(t, 4.5, 5.1)), TY - 50)]
        else: p.hands = [(n[0] - 40, n[1] + 110), (n[0] + 70, n[1] - 90)]       # thumbs up
        return p
    if t < 7.4:
        p = ST.standing(MID - 200, GB, 1, expr="happy" if t < 6.8 else "surprised"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 40, n[1] + 110), (n[0] + 40, n[1] + 110)]; p.look = 0.8
        return p
    if t < 8.6:                                       # fast-forward chores montage
        k = (t - 7.4) * 9
        x = 300 + 300 * (0.5 + 0.5 * math.sin(k))
        p = ST.standing(x, GB, 1 if math.cos(k) > 0 else -1, expr="scared"); p.lean = 20 * math.sin(k * 2)
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] + 40, n[1] + 60), (n[0] + 90, n[1] + 150)]
        return p
    p = ST.standing(MID - 200, GB, 1, expr="sad"); n = (p.hip[0], p.hip[1] - ST.torso)
    p.hands = [(n[0] + 40, n[1] + 40), (n[0] + 70, n[1] + 120)]; p.mouth_open = 0.4
    return p

def grandma_pose(t):
    if t < 6.0 or t > 10.2: return None
    if t < 6.9: return walk_to(GM, 1240, 900, 6.0, 6.9, t, expr="happy")
    p = GM.standing(900, GB, -1, expr="happy"); n = (p.hip[0], p.hip[1] - GM.torso)
    if 7.0 < t < 8.7:
        p.lean = 24; p.hands = [(n[0] + 20, n[1] + 100), (dot_x(t), BY - 10)]
    else:
        p.hands = [(n[0] - 50, n[1] + 60), (n[0] - 20, n[1] + 110)]
    if 9.0 < t < 10.0: p.mouth_open = 0.6
    return p

def dot_x(t):
    if t < 2.9: f = min(1, (t + 0.4) / 2.2) * 0.42
    elif t < 4.3: f = lerp(0.42, 0.06, ease(seg(t, 2.9, 4.2)))
    elif t < 7.4: f = 0.06 + 0.12 * seg(t, 4.3, 7.4)
    elif t < 8.6: f = lerp(0.18, 0.97, ease(seg(t, 7.4, 8.5)))
    else: f = 0.97
    return lerp(BX0, BX1, f)

BG = None
def build_bg():
    def deco(pen, im):
        pen.rect(130, 520, 330, 740, (196, 226, 250), r=6, w=7); pen.line([(230, 520), (230, 740)], w=6)
        pen.rect(TX0, TY, TX1, TY + 30, (176, 120, 80), r=6, w=6)                       # table
        pen.rect(TX0 + 20, TY + 30, TX0 + 44, GB, (150, 100, 66), w=5); pen.rect(TX1 - 44, TY + 30, TX1 - 20, GB, (150, 100, 66), w=5)
    return room(decorate=deco)

def clock(pen, x, y, t, spin):
    pen.circ(x, y, 60, WHITE, w=6)
    a = spin; pen.line([(x, y), (x + 40 * math.sin(a), y - 40 * math.cos(a))], w=6)
    pen.line([(x, y), (x + 26 * math.sin(a / 12), y - 26 * math.cos(a / 12))], w=8)

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    spin = t * 0.5 + (max(0, min(t, 8.6) - 7.4) * 60 if t > 7.4 else 0)
    clock(pen, 900, 600, t, spin)
    s = scene_s(t)
    mx, my, ang, pr, floor = mug_state(s, t)
    shine = t >= 8.6
    if pr > 0 and not shine:
        pen.ell(mx - 30 - 170 * pr, GB - 6, mx - 30 + 170 * pr, GB + 34, COCOA, w=4)
    if shine:                                          # sparkly clean floor
        for k in range(7):
            x = 200 + k * 120; y = GB + 30 + (k % 2) * 30; r = 14 + 6 * math.sin(t * 8 + k)
            pen.line([(x - r, y), (x + r, y)], fill=WHITE, w=5); pen.line([(x, y - r), (x, y + r)], fill=WHITE, w=5)
    # rewind bar (glows from 1.7)
    vis = seg(t, 1.6, 2.0) if t < 10.2 else 0
    if vis > 0.05 or t < 0:
        if t < 0: vis = 0
    if vis > 0.05:
        pen.rect(BX0, BY - 9, BX1, BY + 9, (220, 220, 220), r=9, w=4)
        dx = dot_x(t); pen.rect(BX0, BY - 9, dx, BY + 9, (240, 40, 40), r=9, w=4)
        pen.circ(dx, BY, 22, (240, 40, 40), w=5)
        if 2.9 < t < 4.3: txt(pen, BX0 + 90, BY + 30, "<<", 70, WHITE, outline=OL)
        if 7.4 < t < 8.6: txt(pen, BX1 - 90, BY + 30, ">>", 70, WHITE, outline=OL)
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    info = ST.draw(pen, sp, t); hs = info["head"]
    if 2.85 < t < 4.35:                                # stretchy arm down to the dot
        hx, hy = info["hands"][1]; dx = dot_x(t)
        pen.line([(hx, hy), (dx, BY - 6)], fill=OL, w=12); pen.line([(hx, hy), (dx, BY - 6)], fill=(250, 250, 250), w=6)
        pen.circ(dx, BY - 6, 18, (250, 250, 250), w=5)
    if t >= 7.4 and t < 10.2:                          # mop
        hx, hy = sp.hands[1]
        pen.line([(sp.hands[0][0], sp.hands[0][1] - 60), (hx + 30, GB - 10)], fill=(150, 110, 70), w=12)
        pen.ell(hx - 20, GB - 40, hx + 90, GB + 4, (230, 230, 240), w=5)
        if t < 8.6: speed(pen, sp.hip[0] - 80, sp.hip[1] - 100, -1, n=5, length=160)
    draw_mug(pen, mx, my, ang, fill_cocoa=not floor)
    if not floor and 2.9 < t < 4.3 and s > 0.6:        # cocoa flying back up (reverse splash)
        for k in range(6):
            pen.circ(mx - 60 + k * 25, my + 60 + (k % 3) * 30, 12, COCOA, w=3)
    if 0.75 < s < 1.3 and t < 1.6:                     # splash drops
        u = (s - 0.75) / 0.55
        for k in range(7):
            a = math.pi * (0.15 + 0.7 * k / 6)
            pen.circ(mx - 30 - 160 * u * math.cos(a), GB - 20 - 180 * u * math.sin(a) + 300 * u * u, 13, COCOA, w=3)
    gp = grandma_pose(t)
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        gi = GM.draw(pen, gp, t)
        if 7.0 < t < 8.7:
            hx, hy = gi["hands"][1]; dx = dot_x(t)
            pen.line([(hx, hy), (dx, BY - 6)], fill=OL, w=12); pen.line([(hx, hy), (dx, BY - 6)], fill=(250, 250, 250), w=6)
            pen.circ(dx, BY - 6, 18, (250, 250, 250), w=5)
    if 2.9 < t < 4.3 or 7.4 < t < 8.6:                 # VHS-style tint lines
        for k in range(3):
            y = (t * 900 + k * 380) % 1900
            pen.rect(-10, y, W + 10, y + 3, (255, 255, 255), w=0)
    if 0.75 < t < 1.6: fx.append(("NOOO!", hs[0] + 40, hs[1] - 230, 86, RED_T))
    if 2.0 < t < 2.8: fx.append(("…?", hs[0] + 20, hs[1] - 210, 80, WHITE))
    if 3.0 < t < 4.3: fx.append(("REWIND", 500, GB - 740, 80, WHITE))
    if 5.3 < t < 6.0: fx.append(("Fixed.", hs[0] + 40, hs[1] - 210, 64, WHITE))
    if 7.5 < t < 8.6: fx.append(("FAST FORWARD", 620, GB - 760, 72, WHITE))
    if 8.8 < t < 10.2: fx.append(("Skipped to the part", 640, GB - 760, 50, WHITE)); fx.append(("where you clean.", 640, GB - 705, 50, WHITE))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    keys = [(-1, 1.9, 600, GB - 420), (1.5, 1.9, 600, GB - 420), (2.6, 1.6, 500, GB - 380), (4.2, 1.6, 500, GB - 380), (4.6, 1.6, 560, GB - 400),
            (6.0, 1.5, 600, GB - 440), (7.3, 1.35, 620, GB - 420), (8.6, 1.35, 620, GB - 420), (10.1, 1.45, 600, GB - 440),
            (10.5, 1.9, 600, GB - 420), (99, 1.9, 600, GB - 420)]
    z, cx, cy = keys[-1][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); z, cx, cy = lerp(z0, z1, u), lerp(x0, x1, u), lerp(y0, y1, u); break
    shake = 8 if (0.75 < t < 0.95) else 0
    return camera(im, z, cx, cy, shake)

def frame(t):
    tt = t - LOOP if t >= LOOP - 0.4 else t
    img = frame_core(tt); title_band(img, TITLE)
    if LOOP - 2.2 < t < LOOP - 0.35:
        pen = Pen(img)
        txt(pen, W / 2 / S, 1420 / S, "Tag someone who'd", 64 / S, (255, 255, 255), outline=OL)
        txt(pen, W / 2 / S, 1500 / S, "ALWAYS rewind 👇".replace(" 👇", ""), 64 / S, (255, 214, 60), outline=OL)
    return img

def audio():
    m = Mix(DUR, seed=7171)
    m.add(0.35, m.tone(900, 0.2, 10, 500), 0.08)
    m.add(0.8, m.lp(m.noise(0.4, 8), 0.3) * 4, 0.18); m.thud(0.8, 0.3, 110)          # splash
    m.add(1.0, m.tone(300, 0.6, 3, 150), 0.1)
    m.add(1.7, m.tone(880, 0.6, 3, 1320), 0.06)                                     # bar appears
    m.wah(2.9, 1.3, 600, 150, 0.14)                                                 # rewind whirr
    for k in range(10): m.add(2.95 + k * 0.12, m.tone(1200 - k * 60, 0.05, 30), 0.04)
    m.ding(5.3, 0.1)
    for k in range(4): m.add(6.1 + k * 0.22, m.tone(190, 0.06, 30), 0.05)
    m.wah(7.4, 1.2, 200, 900, 0.14)
    for k in range(16): m.add(7.45 + k * 0.07, m.tone(1500 + (k % 4) * 200, 0.04, 40), 0.04)
    m.jingle(8.65, (784, 988, 1175), 0.08, 0.08)
    tt = 0.0; notes = [330, 392, 294, 349]; i = 0
    while tt < DUR:
        if not (2.9 < tt < 4.3 or 7.4 < tt < 8.6): m.add(tt, m.tone(notes[i % 4] / 2, 0.14, 10), 0.05); m.add(tt + 0.1, m.tone(1760, 0.04, 40), 0.015)
        tt += 0.25; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep71_rewind_bar.mp4")
