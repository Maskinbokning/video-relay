"""Stick Life Daily – Episode 68: 'Every icicle he breaks grows back DOUBLE… wait for it' (17 dec 2026).
Vinnarreceptet (julgranen/snöbollen): EN vardaglig sak som trappas upp i tydliga steg, 13–14 s, lugnt tempo, vändning sist, loop.
Mekanik (ny, ej julgranens): bryter man en istapp växer det ut DUBBELT så många (hydra) -> galler -> Grandmas varma andedräkt -> vändning: en droppe fryser på hans näsa.
 0.0-1.9  FRAME 0: Stick bryter av en istapp – SNAP – två nya skjuter ned direkt. ?!
 1.9-3.6  Han bryter båda – FYRA skjuter ned. Svett.
 3.6-5.4  Han sveper med snöskyffeln längs takrännan – KRASCH – ett helt GALLER av istappar ända ned till marken. Han är instängd.
 5.4-7.2  Grandma kommer ut med en ångande tekopp. Tittar.
 7.2-9.3  Hon blåser på teet – varm luft – istapparna smälter en efter en (plink plink).
 9.3-10.8 "Warm thoughts, dear." Hon går in.
10.8-12.4 En sista droppe från rännan landar på hans näsa och fryser till en liten istapp. ?!
12.4-13.6 Han kisar på den… lyfter handen för att bryta av den → LOOP.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, head_pos, shadow_for, walk_to, sweat
from stick import title_band

LOOP = 13.6
DUR = LOOP
TITLE = "Every icicle he breaks grows back DOUBLE…"
ST = stick(K * 1.3); GM = grandma(K * 0.9 * 1.3)
WHITE = (255, 255, 255); RED_T = (230, 60, 60); ICE = (200, 236, 255); ICE_D = (150, 205, 240)
GUT = GB - 700               # gutter line (world y)
SX = 400                     # Stick x
DOOR = 880
# icicle sets: (time they appear, list of (x, length))
SET0 = [(520, 230)]
SET1 = [(480, 210), (560, 210)]
SET2 = [(420, 250), (490, 270), (560, 270), (630, 250)]
SET3 = [(150 + i * 54, 690 - (i % 2) * 30) for i in range(14)]
SNAPS = [(0.0, SET0, SET1), (1.95, SET1, SET2), (3.7, SET2, SET3)]
MELT0, MELT1 = 7.5, 9.1      # melting runs from right to left

def spring(u):
    if u <= 0: return 0.0
    return 1 - math.exp(-6 * u) * math.cos(11 * u)

def icicles_at(t):
    """list of (x, length) currently hanging"""
    if t < 0: return [(x, L) for x, L in SET0]
    cur = SET1; t0 = 0.0
    for ts, a, b in SNAPS:
        if t >= ts: cur, t0 = b, ts
    g = spring((t - t0 + (0.18 if t0 == 0.0 else -0.1)) / 0.6)
    out = []
    for i, (x, L) in enumerate(cur):
        L2 = L * max(0, g)
        if cur is SET3 and t > MELT0:           # melt right->left
            k = (len(cur) - 1 - i) / (len(cur) - 1)
            m = ease(seg(t, MELT0 + k * (MELT1 - MELT0 - 0.5), MELT0 + k * (MELT1 - MELT0 - 0.5) + 0.45))
            L2 *= (1 - m)
        out.append((x, L2))
    return out

def icicle(pen, x, L, w=26):
    if L < 4: return
    pen.poly([(x - w / 2, GUT), (x + w / 2, GUT), (x + 2, GUT + L), (x - 2, GUT + L)], ICE, w=4)
    pen.line([(x - w * 0.15, GUT + 8), (x - 2, GUT + L * 0.7)], fill=WHITE, w=4)

BG = None
def build_bg():
    im = Image.new("RGB", (W * S, H * S), (0, 0, 0)); pen = Pen(im)
    sky = Image.new("RGB", (1, 2)); sky.putpixel((0, 0), (150, 190, 235)); sky.putpixel((0, 1), (215, 230, 245))
    im.paste(sky.resize((W * S, GUT * S + 200 * S)), (0, 0))
    pen.rect(-10, GUT - 30, W + 10, GB, (214, 120, 96), w=0)                       # brick-red house wall
    for r in range(12):                                                             # bricks
        y = GUT + r * 56
        for c in range(12): pen.rect(c * 110 + (r % 2) * 55 - 40, y, c * 110 + (r % 2) * 55 + 60, y + 50, (200, 108, 86), r=4, w=2)
    pen.rect(-10, GUT - 120, W + 10, GUT - 30, (90, 70, 66), w=5)                    # roof edge
    for k in range(18): pen.circ(k * 64, GUT - 128, 40, WHITE, w=0)                 # snow on roof
    pen.rect(-10, GUT - 34, W + 10, GUT + 4, (170, 176, 186), r=6, w=5)             # gutter
    pen.rect(DOOR - 110, GB - 470, DOOR + 110, GB, (120, 82, 60), r=8, w=7)         # door
    pen.circ(DOOR - 70, GB - 230, 10, (240, 200, 80), w=3)
    pen.circ(DOOR, GB - 400, 44, (60, 140, 80), w=6); pen.circ(DOOR, GB - 400, 22, (214, 120, 96), w=0)  # wreath
    pen.rect(-10, GB, W + 10, H, (240, 246, 252), w=0)                              # snowy ground
    for k in range(9): pen.ell(k * 140 - 40, GB - 18, k * 140 + 100, GB + 24, WHITE, w=0)
    return im

def stick_pose(t):
    sx = SX
    if t < 0:                                         # pre-roll: reaching up for the icicle
        q = seg(t, -0.6, -0.1)
        p = ST.standing(sx, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 30, n[1] + 110), (lerp(n[0] + 60, 515, q), lerp(n[1] + 20, GUT + 200, q))]
        return p
    if t < 1.9:                                       # SNAP + recoil holding the broken icicle
        q = ease(seg(t, 0.05, 0.4))
        p = ST.standing(sx - 40 * q, GB, 1, expr="surprised"); p.lean = -14 * q; p.mouth_open = 1.0
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] - 70, n[1] - 20), (n[0] + 90, n[1] - 10 - 60 * q)]
        return p
    if t < 3.65:
        p = ST.standing(sx - 40, GB, 1, expr="scared" if t > 2.2 else "happy")
        n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 2.1:
            q = seg(t, 1.9, 2.05); p.lean = 10 * q
            p.hands = [(lerp(n[0], 470, q), lerp(n[1] + 40, GUT + 190, q)), (lerp(n[0] + 60, 555, q), lerp(n[1] + 20, GUT + 190, q))]
        else:
            p.lean = -10; p.mouth_open = 0.8
            p.hands = [(n[0] - 70, n[1] - 30), (n[0] + 70, n[1] - 30)]
        return p
    if t < 3.95:                                      # swing the shovel along the gutter
        q = seg(t, 3.65, 3.9)
        p = ST.standing(sx - 40, GB, 1, expr="happy"); p.lean = 18 * q; n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] + 20, n[1] - 60), (lerp(n[0] - 40, n[0] + 140, q), lerp(n[1] - 140, n[1] - 220, q))]
        return p
    if t < 9.3:                                       # trapped behind the bars
        p = ST.standing(sx - 40, GB, 1, expr="scared" if t < 8.6 else "surprised")
        n = (p.hip[0], p.hip[1] - ST.torso); p.mouth_open = 0.5 if t < 5.4 else 0.2
        p.hands = [(n[0] - 20, n[1] + 10), (n[0] + 60, n[1] - 30)]
        if 5.4 < t < 7.4: p.look = 0.7
        return p
    if t < 12.4:
        p = ST.standing(sx - 40, GB, 1, expr="happy" if t < 10.9 else "surprised")
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] - 50, n[1] + 110), (n[0] + 50, n[1] + 110)]
        if t > 11.0: p.look = -0.4; p.head_tilt = -8; p.mouth_open = 0.6
        return p
    q = seg(t, 12.6, 13.3)                            # reaches for the nose icicle (→ loop: reaching up)
    p = ST.standing(sx - 40 + 40 * q, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
    p.hands = [(n[0] - 50, n[1] + 110), (lerp(n[0] + 50, n[0] + 90, q), lerp(n[1] + 110, n[1] - 40, q))]
    return p

def grandma_pose(t):
    if t < 5.4 or t > 10.9: return None
    if t < 6.6: return walk_to(GM, DOOR, 760, 5.4, 6.6, t, expr="happy")
    if t < 9.9:
        p = GM.standing(760, GB, -1, expr="happy"); n = (p.hip[0], p.hip[1] - GM.torso)
        lift = seg(t, 7.0, 7.4) - seg(t, 9.2, 9.5)
        p.hands = [(n[0] - 50, n[1] + 60 - 110 * lift), (n[0] - 40, n[1] + 80 - 110 * lift)]
        return p
    return walk_to(GM, 760, DOOR + 40, 9.9, 10.9, t, expr="happy")

def mug(pen, x, y, t, steam=True):
    pen.rect(x - 28, y - 30, x + 28, y + 28, (240, 80, 80), r=8, w=5)
    pen.arc(x + 14, y - 18, x + 50, y + 16, 270, 90, w=6)
    if steam:
        for k in range(3):
            yy = y - 50 - k * 34 - (t * 40) % 34
            pen.arc(x - 16 + k * 14, yy - 20, x + 4 + k * 14, yy + 20, 100, 260, w=4, fill=(255, 255, 255))

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    ST.draw(pen, sp, t)
    hs = head_pos(ST, sp)
    # the broken icicle in his hand right after a snap
    if 0.0 <= t < 1.9: pen.poly([(sp.hands[1][0] - 12, sp.hands[1][1] - 20), (sp.hands[1][0] + 12, sp.hands[1][1] - 20), (sp.hands[1][0] + 2, sp.hands[1][1] + 150)], ICE, w=4)
    if 3.6 < t < 4.4:                                   # shovel
        hx, hy = sp.hands[1]; pen.line([(sp.hands[0][0], sp.hands[0][1]), (hx + 40, hy - 40)], fill=(120, 82, 60), w=12)
        pen.poly([(hx + 20, hy - 80), (hx + 110, hy - 110), (hx + 90, hy - 10), (hx + 20, hy - 10)], (90, 110, 140), w=5)
    # icicles (in front of Stick = bars)
    for x, L in icicles_at(t): icicle(pen, x, L)
    # falling broken pieces at each snap
    for ts, a, b in SNAPS[1:]:
        if ts <= t < ts + 0.6:
            q = (t - ts) / 0.6
            for x, L in a: pen.poly([(x - 10, GUT + 60 + 600 * q * q), (x + 10, GUT + 60 + 600 * q * q), (x, GUT + 60 + L * 0.6 + 600 * q * q)], ICE_D, w=3)
    # drips while melting
    if MELT0 < t < MELT1 + 0.4:
        for i in range(6):
            x = 150 + ((i * 197 + int(t * 7) * 53) % 760); y = GUT + ((t * 900 + i * 210) % 680)
            pen.ell(x - 6, y - 10, x + 6, y + 10, ICE_D, w=2)
    # Grandma + mug + warm breath
    gp = grandma_pose(t)
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        if gp.hands: mug(pen, gp.hands[0][0] - 10, gp.hands[0][1] - 20, t)
        if 7.3 < t < 9.2:                              # warm breath waves toward the bars
            gh = head_pos(GM, gp)
            for k in range(4):
                xx = gh[0] - 90 - ((t * 420 + k * 120) % 480)
                pen.arc(xx - 30, gh[1] - 20 + k * 18 - 30, xx + 30, gh[1] - 20 + k * 18 + 30, 120, 240, w=6, fill=(255, 170, 120))
    # the last drop → nose icicle (twist)
    if 10.8 <= t < 11.3:
        q = (t - 10.8) / 0.5
        pen.ell(hs[0] + 60 - 6, lerp(GUT + 10, hs[1] + 10, q * q) - 10, hs[0] + 60 + 6, lerp(GUT + 10, hs[1] + 10, q * q) + 10, ICE_D, w=2)
    if t >= 11.3:
        k = ease(seg(t, 11.3, 11.6)); nx, ny = hs[0] + 62, hs[1] + 12
        pen.poly([(nx - 14, ny), (nx + 14, ny), (nx + 2, ny + 95 * k)], ICE, w=5)
    # text
    if -0.05 < t < 0.6: fx.append(("SNAP!", 640, GUT + 120, 80, WHITE))
    if 0.5 < t < 1.8: fx.append(("?!", hs[0] + 10, hs[1] - 220, 96, RED_T))
    if 2.05 < t < 2.7: fx.append(("SNAP SNAP!", 560, GUT + 340, 66, WHITE))
    if 2.6 < t < 3.5: sweat(pen, hs[0] + 60, hs[1] - 70, t)
    if 3.9 < t < 4.6: fx.append(("CRASH!", 540, GUT - 180, 100, WHITE))
    if 4.7 < t < 5.4: fx.append(("…help?", hs[0] + 40, hs[1] - 200, 56, WHITE))
    if 7.4 < t < 8.2: fx.append(("fffff…", 640, GB - 760, 56, WHITE))
    if 8.2 < t < 9.1: fx.append(("plink plink", 420, GUT + 120, 52, (255, 230, 120)))
    if 9.35 < t < 10.4: fx.append(("Warm thoughts, dear.", 760, GB - 760, 50, WHITE))
    if 11.35 < t < 12.3: fx.append(("…?!", hs[0] + 30, hs[1] - 210, 80, RED_T))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    # camera: close on Stick + the icicle, wider for the bars and Grandma, close again for the nose
    keys = [(-1, 1.75, 480, GB - 640), (0.3, 1.75, 480, GB - 640), (0.7, 1.65, 480, GB - 640), (1.9, 1.65, 480, GB - 640),
            (2.3, 1.6, 500, GB - 600), (3.5, 1.6, 500, GB - 600), (4.0, 1.3, 540, GB - 600), (5.3, 1.3, 540, GB - 600),
            (6.4, 1.3, 560, GB - 560), (9.2, 1.3, 560, GB - 560), (10.3, 1.4, 520, GB - 560), (11.2, 2.3, SX - 10, GB - 560),
            (12.6, 2.3, SX - 10, GB - 560), (13.4, 1.75, 480, GB - 640), (99, 1.75, 480, GB - 640)]
    z, cx, cy = keys[-1][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); z, cx, cy = lerp(z0, z1, u), lerp(x0, x1, u), lerp(y0, y1, u); break
    shake = 10 if (-0.05 < t < 0.12 or 3.85 < t < 4.15) else 0
    return camera(im, z, cx, cy, shake)

def frame(t):
    tt = t - LOOP if t >= LOOP - 0.6 else t
    img = frame_core(tt); title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=6868)
    def snap(t0, v=0.16): m.add(t0, m.tone(2600, 0.06, 40), v); m.add(t0, m.lp(m.noise(0.08, 40), 0.4) * 3, v)
    def shoot(t0, v=0.12): m.add(t0, m.tone(1800, 0.35, 6, 600), v)
    snap(0.0); shoot(0.12)
    m.add(0.45, m.tone(300, 0.6, 3, 150), 0.12)                                  # ?!
    snap(2.02); snap(2.12); shoot(2.15); shoot(2.22)
    for k in range(3): m.add(2.9 + k * 0.25, m.tone(1200 - k * 200, 0.05, 30), 0.05)
    m.add(3.7, m.lp(m.noise(0.3, 8), 0.3) * 2, 0.15)                             # shovel swish
    m.thud(3.9, 0.5, 90);
    for k in range(8): snap(3.95 + k * 0.04, 0.08);
    for k in range(4): m.add(5.5 + k * 0.28, m.tone(200, 0.06, 30), 0.06)        # door + steps
    m.add(7.4, m.lp(m.noise(1.6, 1.2), 0.08) * 3, 0.12)                          # fffff
    for k in range(10): m.add(7.9 + k * 0.13, m.tone(1568 + (k % 4) * 180, 0.2, 14), 0.1)   # plink plink
    m.ding(9.3, 0.1)
    for k in range(4): m.add(9.95 + k * 0.25, m.tone(200, 0.06, 30), 0.05)
    m.add(11.25, m.tone(1400, 0.08, 30), 0.12); m.add(11.32, m.tone(2400, 0.25, 10, 2800), 0.08)   # drop + freeze
    m.add(11.5, m.tone(300, 0.5, 3, 150), 0.1)
    m.jingle(12.7, (523, 659, 784), 0.09, 0.08)
    m.add(LOOP - 0.05, m.tone(2600, 0.06, 40), 0.12)
    tt = 0.0; notes = [392, 330, 349, 294, 330, 262, 294, 392]; i = 0
    while tt < DUR:
        if not (3.85 < tt < 4.4): m.add(tt, m.tone(notes[i % 8] / 2, 0.16, 10), 0.06); m.add(tt + 0.09, m.tone(2093, 0.05, 40), 0.02)
        tt += 0.2; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep68_icicles.mp4")
