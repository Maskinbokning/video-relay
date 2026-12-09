"""Stick Life Daily – Episode 48: 'Every ornament makes his tree BIGGER…' – vinnartypen (eskalerande omöjligt), 9 dec 2026.
Rules: frame 0 = ONE big motion + Stick's face big, max 3 elements, understood without reading; escalation; loop; ~12 s; no slow parts.
 0.0-1.3  FRAME 0: Stick has just hung a red ornament – the tiny tree SPRINGS up to his height. He leans back: ?!
 1.3-2.5  He shrugs, hangs a gold one – BOING: the tree shoots up to the ceiling, the top bends.
 2.5-3.8  Sweat… he looks at the tiny blue one in his hand… wait for it… hangs it.
 3.8-5.6  BOOF – the tree EXPLODES sideways and fills the whole room; Stick is pinned to the wall, only his face sticks out.
 5.6-7.2  Grandma walks in, sighs, gives the tree ONE flick.
 7.2-8.6  plink-plink-plink: the ornaments drop into her basket one by one – the tree shrinks a size per ornament.
 8.6-10.4 "Less is more." She leaves. One red ornament rolls out of her basket to Stick's feet.
10.4-12.2 Stick picks it up… sly grin… hangs it → LOOP to frame 0.
"""
import math, random
from PIL import Image, ImageDraw
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, room, head_pos, shadow_for, walk_to, sweat
from stick import title_band

LOOP = 12.2
DUR = LOOP
TITLE = "Every ornament makes his tree BIGGER…"
ST = stick(K * 1.3); GM = grandma(K * 0.9 * 1.3)
WHITE = (255, 255, 255); RED_T = (230, 60, 60)
TX = 650                     # tree trunk x
SX = 330                     # Stick
CEIL = 540                   # ceiling line (world y)
GREEN, GREEN_D = (46, 150, 84), (30, 116, 64)
ORN = [((-0.18, 0.55), (225, 52, 52), 30), ((0.22, 0.38), (244, 196, 40), 30), ((0.02, 0.72), (60, 124, 232), 22)]
HS = [250, 470, 760, 760]          # tree height per stage (number of ornaments on it)
WS = [190, 330, 520, 1500]         # tree width per stage
GROW = [(-0.08, 1), (2.05, 2), (3.8, 3)]
SHRINK = [(7.35, 2), (7.75, 1), (8.15, 0)]

def spring(u):
    if u <= 0: return 0.0
    return 1 - math.exp(-6 * u) * math.cos(11 * u)

def stage_val(t):
    """continuous (height, width, n_ornaments_on_tree)"""
    ev = sorted([(a, b) for a, b in GROW + SHRINK])
    st, h, w = 0, HS[0], WS[0]
    for te, ns in ev:
        if t < te: break
        u = (t - te) / 0.55
        sp = spring(u) if ns > st else ease(min(1, u * 1.6))
        h = lerp(h, HS[ns], sp); w = lerp(w, WS[ns], sp)
        st = ns
    return h, w, st

def tree(pen, x, h, w, n_orn, t):
    top = GB - 40 - h
    bend = 0
    if top < CEIL + 8:                                   # squashed against the ceiling: the tip bends over
        bend = min(110, (CEIL + 8 - top) * 1.4); top = CEIL + 8
    pen.rect(x - 26, GB - 60, x + 26, GB + 4, (120, 78, 44), w=5)            # trunk
    pen.rect(x - 70, GB - 16, x + 70, GB + 20, (190, 60, 50), r=8, w=5)      # pot
    tiers = 4
    hh = GB - 50 - top
    if w > 600:                                          # exploded tree: a solid wall of branches
        k = min(1, (w - 600) / 800)
        pen.poly([(x - w / 2, GB - 40), (x + w / 2, GB - 40), (x + w * 0.42, top + hh * (0.6 - 0.3 * k)), (x - w * 0.42, top + hh * (0.6 - 0.3 * k))], GREEN_D, w=6)
    for i in range(tiers):
        y0 = top + hh * i / tiers * 0.82
        y1 = top + hh * (i + 1) / tiers + 10
        ww = w * (0.38 + 0.62 * (i + 1) / tiers) / 2
        if w > 600: ww = w / 2 * (0.7 + 0.3 * (i + 1) / tiers)      # exploded: fills the room
        apx = x + (bend if i == 0 else bend * 0.3 * (1 - i / tiers))
        pen.poly([(apx, y0), (x + ww, y1), (x - ww, y1)], GREEN if i % 2 == 0 else GREEN_D, w=6)
    spots = []
    for i in range(n_orn):
        (rx, ry), col, r = ORN[i]
        ox = x + rx * w; oy = top + ry * hh
        pen.line([(ox, oy - r - 14), (ox, oy - r)], fill=OL, w=3)
        pen.circ(ox, oy, r, col, w=5); pen.circ(ox - r * 0.35, oy - r * 0.35, r * 0.22, WHITE, w=0)
        spots.append((ox, oy))
    return top, spots

def ornament(pen, x, y, i, k=1.0):
    (_, _), col, r = ORN[i]; r *= k
    pen.line([(x, y - r - 12), (x, y - r)], fill=OL, w=3)
    pen.circ(x, y, r, col, w=5); pen.circ(x - r * 0.35, y - r * 0.35, r * 0.22, WHITE, w=0)

BG = None
def build_bg():
    def deco(pen, im):
        pen.rect(-10, -10, W + 10, CEIL, (238, 232, 222), w=0)                 # ceiling
        pen.rect(-10, CEIL - 14, W + 10, CEIL + 6, (250, 246, 238), w=4)       # cornice
        pen.rect(760, 640, 1020, 960, (196, 226, 250), r=6, w=7)               # window
        pen.line([(890, 640), (890, 960)], w=6); pen.line([(760, 800), (1020, 800)], w=6)
        for k in range(7): pen.circ(780 + k * 36, 690 + (k * 37) % 200, 6, WHITE, w=0)
    return room(decorate=deco)

def stick_pose(t, hreach):
    if t < 0:                                             # pre-roll: reaching to hang ornament 1 (loop end)
        q = seg(t, -0.6, -0.15)
        p = ST.standing(SX, GB, 1, expr="happy"); p.lean = 14 * q
        n = (p.hip[0] + 20, p.hip[1] - ST.torso)
        p.hands = [(n[0] - 10, n[1] + 120), (lerp(n[0] + 60, TX - 120, q), lerp(n[1] + 40, hreach, q))]
        return p
    if t < 1.3:                                           # recoil: ?!
        q = ease(seg(t, 0.05, 0.35))
        p = ST.standing(SX - 30 * q, GB, 1, expr="surprised"); p.lean = -16 * q; p.mouth_open = 1.0
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] - 70, n[1] - 40 * q), (n[0] + 50, n[1] - 90 * q)]
        return p
    if t < 2.5:                                           # shrug… then hang gold
        p = ST.standing(SX - 30, GB, 1, expr="happy")
        n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 1.7: p.hands = [(n[0] - 80, n[1] - 30), (n[0] + 80, n[1] - 30)]; p.head_tilt = -10
        else:
            q = seg(t, 1.7, 2.05); p.lean = 12 * q
            p.hands = [(n[0] - 10, n[1] + 120), (lerp(n[0] + 60, TX - 150, q), lerp(n[1] + 40, GB - 560, q))]
            if t > 2.1: p.expr = "scared"; p.mouth_open = 1.0; p.lean = -12
        return p
    if t < 3.8:                                           # sweat, look at the tiny blue one… hang it
        p = ST.standing(SX - 30, GB, 1, expr="scared" if t < 3.0 else "happy")
        n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 3.3: p.hands = [(n[0] - 10, n[1] + 120), (n[0] + 70, n[1] + 10)]; p.look = 0.6; p.head_tilt = 12
        else:
            q = seg(t, 3.3, 3.75); p.lean = 14 * q
            p.hands = [(n[0] - 10, n[1] + 120), (lerp(n[0] + 70, TX - 190, q), lerp(n[1] + 10, GB - 330, q))]
        return p
    if t < 7.4:                                           # pinned to the wall (only the face shows)
        x = lerp(SX - 30, 230, ease(seg(t, 3.8, 4.05)))
        p = ST.standing(x, GB, 1, expr="scared"); p.mouth_open = 0.4 + 0.3 * math.sin(t * 9)
        return p
    if t < 10.4:                                          # free again, dazed, watches the ornament roll in
        x = lerp(230, SX - 60, ease(seg(t, 7.4, 7.9)))
        p = ST.standing(x, GB, 1, expr="surprised" if t < 9.4 else "sad"); p.look = 0.4
        if t > 9.6: p.look = -0.2; p.head_tilt = 14
        return p
    # 10.4-11.6 pick it up, sly grin, step to the tree
    q = seg(t, 10.4, 10.8); qq = seg(t, 10.8, 11.6)
    x = lerp(SX - 60, SX, qq)
    p = ST.standing(x, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
    p.lean = 40 * (q - seg(t, 10.8, 11.1))
    p.hands = [(n[0] - 10, n[1] + 120), (n[0] + 60 + 80 * (1 - qq) * q, n[1] + 40 + 180 * (q - seg(t, 10.8, 11.1)))]
    p.look = 1 if t > 11.1 else 0
    return p

def grandma_pose(t):
    if t < 5.6 or t > 10.6: return None
    if t < 6.6: return walk_to(GM, 1240, 930, 5.6, 6.6, t, expr="happy")
    if t < 8.7:
        p = GM.standing(930, GB, -1, expr="happy" if t > 7.0 else "sad")
        n = (p.hip[0], p.hip[1] - GM.torso)
        if 7.0 < t < 7.3: p.hands = [(n[0] + 10, n[1] + 110), (n[0] - 140, n[1] - 10)]   # the flick
        else: p.hands = [(n[0] - 40, n[1] + 70), (n[0] - 90, n[1] + 70)]                 # holding the basket
        return p
    p = walk_to(GM, 930, 1300, 9.0, 10.6, t, expr="happy") if t > 9.0 else GM.standing(930, GB, -1, expr="happy")
    return p

def basket(pen, x, y, n):
    pen.rect(x - 70, y - 10, x + 70, y + 60, (196, 150, 90), r=14, w=5)
    pen.arc(x - 60, y - 70, x + 60, y + 40, 200, 340, w=6)
    for i in range(n): ornament(pen, x - 40 + i * 40, y - 4, i, 0.8)

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    h, w, n_on = stage_val(t)
    # Stick (behind the tree when pinned)
    hreach = GB - 40 - HS[0] * 0.45
    sp = stick_pose(t, hreach)
    pinned = 3.9 < t < 7.4
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    ST.draw(pen, sp, t)
    hs = head_pos(ST, sp)
    face_snap = im.crop((int((hs[0] - 95) * S), int((hs[1] - 95) * S), int((hs[0] + 95) * S), int((hs[1] + 95) * S))) if pinned else None
    if t < -0.12:                                         # ornament 1 in his hand
        ornament(pen, sp.hands[1][0] + 6, sp.hands[1][1] + 34, 0)
    top, spots = tree(pen, TX, h, w, n_on, t)
    for te, ns in GROW:                                   # upward speed lines while it shoots up
        if te <= t < te + 0.45:
            for k in range(5):
                xx = TX - w * 0.45 + k * w * 0.22
                pen.line([(xx, top + 60), (xx, top + 200)], fill=WHITE, w=8)
    if pinned:                                            # his face pokes out between the branches
        m = Image.new("L", face_snap.size, 0); ImageDraw.Draw(m).ellipse([0, 0, *face_snap.size], fill=255)
        im.paste(face_snap, (int((hs[0] - 95) * S), int((hs[1] - 95) * S)), m)
        pen = Pen(im); pen._t = t
        for a in range(10):                               # needles around the face
            ang = a * math.pi / 5; pen.line([(hs[0] + math.cos(ang) * 92, hs[1] + math.sin(ang) * 92), (hs[0] + math.cos(ang) * 130, hs[1] + math.sin(ang) * 130)], fill=GREEN_D, w=10)
    # props in Stick's hand
    if 1.7 < t < 2.05: ornament(pen, sp.hands[1][0] + 6, sp.hands[1][1] + 34, 1)
    if 2.5 < t < 3.78: ornament(pen, sp.hands[1][0] + 6, sp.hands[1][1] + 28, 2)
    # Grandma + basket + falling ornaments
    gp = grandma_pose(t)
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        if 6.6 <= t < 9.0:
            bx, by = gp.hip[0] - 70, gp.hip[1] + 40
            n_in = sum(1 for te, _ in SHRINK if t >= te + 0.3)
            basket(pen, bx, by, n_in)
            for k, (te, ns) in enumerate(SHRINK):          # ornament flies from the tree into the basket
                if te <= t < te + 0.3:
                    i = ns; (rx, ry), _, _ = ORN[i]
                    sx_, sy_ = TX + rx * WS[ns + 1], (GB - 40 - HS[ns + 1]) + ry * HS[ns + 1]
                    q = (t - te) / 0.3
                    ornament(pen, lerp(sx_, bx, q), lerp(sy_, by - 10, q) - 120 * math.sin(math.pi * q), i)
        if t >= 9.0:
            basket(pen, gp.hip[0] - 70 * gp.face * -1 + (0 if gp.face < 0 else 0), gp.hip[1] + 40, 2)
    # the red ornament rolls to Stick's feet, he picks it up
    if 9.2 <= t < 10.6:
        q = ease(seg(t, 9.2, 10.2))
        ornament(pen, lerp(900, sp.hip[0] + 70, q), GB - 26, 0)
    if 10.6 <= t < LOOP:
        ornament(pen, sp.hands[1][0] + 6, sp.hands[1][1] + 34, 0)
    # text & marks
    if -0.05 < t < 0.45: fx.append(("POMF!", TX + 40, top - 120, 74, WHITE))
    if 0.3 < t < 1.3: fx.append(("?!", hs[0] + 20, hs[1] - 230, 96, RED_T))
    if 2.15 < t < 2.6: fx.append(("BOING", TX + 120, CEIL + 60, 60, WHITE))
    if 2.6 < t < 3.3: sweat(pen, hs[0] + 60, hs[1] - 70, t)
    if 3.85 < t < 4.5: fx.append(("BOOF!", 540, CEIL + 90, 96, WHITE))
    if 4.6 < t < 5.6: fx.append(("mmf!", hs[0] + 120, hs[1] - 150, 56, WHITE))
    if 6.7 < t < 7.0: fx.append(("…", 930, GB - 620, 70, WHITE))
    if 7.05 < t < 7.3: fx.append(("flick", 780, GB - 520, 48, WHITE))
    for te, _ in SHRINK:
        if te < t < te + 0.35: fx.append(("plink", 700, GB - 760 + 60 * SHRINK.index((te, _)), 46, (255, 230, 120)))
    if 8.5 < t < 9.4: fx.append(("Less is more.", 930, GB - 640, 52, WHITE))
    if 10.9 < t < 11.5: fx.append(("…", hs[0] + 40, hs[1] - 200, 70, WHITE))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    # camera
    keys = [(-1, 2.1, 470, GB - 520), (0.25, 2.1, 470, GB - 520), (0.55, 1.7, 500, GB - 560),
            (1.9, 1.7, 500, GB - 560), (2.3, 1.5, 560, GB - 640), (3.6, 1.55, 540, GB - 640), (3.75, 1.65, 480, GB - 600),
            (3.95, 1.4, 540, GB - 520), (5.4, 1.4, 540, GB - 520), (6.4, 1.4, 600, GB - 520), (8.5, 1.4, 600, GB - 520),
            (9.0, 1.5, 560, GB - 540), (10.3, 1.5, 560, GB - 540), (10.9, 2.1, 470, GB - 520), (99, 2.1, 470, GB - 520)]
    z, cx, cy = keys[-1][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); z, cx, cy = lerp(z0, z1, u), lerp(x0, x1, u), lerp(y0, y1, u); break
    shake = 10 if (3.8 < t < 4.1 or 2.05 < t < 2.2 or -0.08 < t < 0.1) else 0
    return camera(im, z, cx, cy, shake)

def frame(t):
    tt = t - LOOP if t >= LOOP - 0.6 else t               # pre-roll → frame 0
    img = frame_core(tt); title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=4848)
    def whoosh(t0, f0=200, f1=900, v=0.14): m.add(t0, m.tone(f0, 0.35, 6, f1), v); m.add(t0, m.lp(m.noise(0.3, 10), 0.3) * 2, v)
    m.add(0.0, m.tone(330, 0.12, 20, 660), 0.14); whoosh(0.0)                    # POMF (frame 0)
    m.add(0.35, m.tone(300, 0.6, 3, 150), 0.12)                                  # ?!
    m.add(2.05, m.tone(520, 0.12, 20, 1040), 0.12); whoosh(2.05, 150, 1200, 0.16)
    m.wah(2.2, 0.5, 400, 200, 0.18)                                              # BOING
    for k in range(3): m.add(3.0 + k * 0.25, m.tone(1200 - k * 200, 0.05, 30), 0.05)   # suspense ticks
    m.thud(3.85, 0.6, 70); whoosh(3.85, 100, 600, 0.22)                          # BOOF
    m.add(4.7, m.tone(180, 0.25, 10), 0.08); m.add(5.0, m.tone(170, 0.25, 10), 0.08)   # mmf
    for k in range(4): m.add(5.7 + k * 0.25, m.tone(180, 0.06, 30), 0.06)        # Grandma steps
    m.add(7.08, m.tone(1500, 0.05, 40), 0.15)                                    # flick
    for k, (te, _) in enumerate(SHRINK):
        m.add(te + 0.28, m.tone(1568 + k * 200, 0.25, 12), 0.14)                 # plink
        m.add(te, m.tone(700, 0.25, 8, 300), 0.08)                               # shrink
    m.ding(8.55, 0.12)
    for k in range(6): m.add(9.2 + k * 0.17, m.tone(900, 0.04, 40), 0.04)       # rolling
    m.add(10.5, m.tone(660, 0.1, 20), 0.08)
    m.jingle(11.0, (523, 659, 784), 0.09, 0.08)                                  # sly idea
    m.add(LOOP - 0.08, m.tone(330, 0.12, 20, 660), 0.14)                         # lead into POMF at loop
    tt = 0.0; notes = [392, 330, 349, 294, 330, 262, 294, 392]; i = 0           # jingly bass line
    while tt < DUR:
        if not (3.85 < tt < 4.4): m.add(tt, m.tone(notes[i % 8] / 2, 0.16, 10), 0.06); m.add(tt + 0.09, m.tone(2093, 0.05, 40), 0.02)
        tt += 0.2; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep48_xmas_tree.mp4")
