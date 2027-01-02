"""Stick Life Daily – Episode 120: 'He always held the umbrella.' (2 jan 2027) – livsläxa-format (analys 2 jan).
Filmisk regnnatt. Pappa håller alltid paraplyet – över barnet, aldrig över sig själv. År går, barnet växer.
En dag ser barnet upp: pappa är genomblöt. Slut: det vuxna barnet håller paraplyet över gamla pappa. 'Now it's my turn.'
"""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt
from rig import Pose, Char, walk_pose, soft_shadow
from stick import title_band

NOMUSIC = os.environ.get("NOMUSIC") == "1"
DUR = 36.0
LOOP = DUR
TITLE = "He always held the umbrella."
WHITE = (255, 255, 255); WARM = (255, 226, 160); RED = (226, 64, 64)
WW = 3200
SPEED = 95                     # px / s the world scrolls

def dad(stage):
    hair = [(40, 36, 44), (70, 66, 74), (120, 118, 126), (190, 190, 198)][stage]
    return Char("Dad", K * 1.3, shirt=(72, 84, 120), shirt_dark=(56, 66, 98), pants=(44, 44, 56), shoes=(30, 30, 34), hair="tuft", hair_col=hair)
def kid(stage):
    k = [0.62, 0.8, 1.05, 1.33][stage]
    return Char("Kid", K * k, shirt=(250, 196, 60), shirt_dark=(220, 164, 40), pants=(60, 70, 110), shoes=(200, 60, 60), hair="tuft", hair_col=(60, 40, 30))
DADS = [dad(i) for i in range(4)]
KIDS = [kid(i) for i in range(4)]

# ------------------------------------------------------------------ background strip
def build_bg():
    im = Image.new("RGB", (WW * S, H * S), (0, 0, 0)); pen = Pen(im)
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (14, 20, 44)); g.putpixel((0, 1), (38, 50, 86))
    im.paste(g.resize((WW * S, GB * S), Image.BILINEAR), (0, 0))
    rnd = random.Random(11)
    x = -50
    while x < WW + 50:                                          # building silhouettes with lit windows
        w = rnd.randint(200, 340); h = rnd.randint(500, 900)
        pen.rect(x, GB - 60 - h, x + w, GB - 60, (22, 28, 52), w=0)
        for wy in range(GB - 60 - h + 50, GB - 200, 110):
            for wx in range(x + 30, x + w - 50, 80):
                if rnd.random() < 0.35: pen.rect(wx, wy, wx + 40, wy + 60, (255, 210, 120), w=0)
                else: pen.rect(wx, wy, wx + 40, wy + 60, (34, 42, 72), w=0)
        x += w + rnd.randint(10, 60)
    pen.rect(-10, GB - 60, WW + 10, GB + 10, (40, 46, 70), w=0)                  # pavement
    pen.rect(-10, GB + 10, WW + 10, H, (26, 30, 48), w=0)                        # wet street
    for x in range(0, WW, 520):                                                  # street lamps
        pen.rect(x + 200, GB - 760, x + 214, GB - 40, (70, 74, 90), w=0)
        pen.line([(x + 207, GB - 760), (x + 260, GB - 780)], fill=(70, 74, 90), w=10)
        pen.ell(x + 236, GB - 790, x + 300, GB - 760, (255, 230, 170), w=0)
    # soft lamp glows + reflections (additive)
    glow = Image.new("RGB", (WW // 4, H // 4), (0, 0, 0)); gd = ImageDraw.Draw(glow)
    for x in range(0, WW, 520):
        gd.ellipse([(x + 268 - 160) / 4, (GB - 775 - 160) / 4, (x + 268 + 160) / 4, (GB - 775 + 160) / 4], fill=(120, 96, 50))
        gd.ellipse([(x + 268 - 60) / 4, (GB + 80) / 4, (x + 268 + 60) / 4, (GB + 480) / 4], fill=(90, 74, 40))
    glow = glow.filter(ImageFilter.GaussianBlur(14)).resize((WW * S, H * S), Image.BILINEAR)
    im = Image.fromarray(np.minimum(255, np.asarray(im, dtype=np.int16) + np.asarray(glow, dtype=np.int16)).astype(np.uint8))
    return im

# ------------------------------------------------------------------ script
# (t0, t1, kid stage, dad stage, mode) ; mode: 'walk' = dad holds umbrella over kid ; 'look' ; 'swap' ; 'after'
SCENES = [(0.0, 10.0, 0, 0, "walk"), (10.0, 12.6, 1, 1, "walk"), (12.6, 15.2, 2, 2, "walk"),
          (15.2, 23.0, 3, 3, "look"), (23.0, 36.0, 3, 3, "swap")]
LINES = [(0.5, 4.8, "I never wondered"), (0.5, 4.8, "why I stayed dry."), (5.0, 9.8, "He always tilted it"), (5.0, 9.8, "toward me."),
         (10.1, 15.0, "Year after year…"), (15.6, 19.0, "Until one day I looked at him."),
         (19.2, 22.8, "He was soaked."), (24.0, 27.5, "Now it's my turn."),
         (30.5, 36.0, "Hold the umbrella")]

def scene_at(t):
    for sc in SCENES:
        if sc[0] <= t < sc[1]: return sc
    return SCENES[-1]

def rain(pen, t, ox, dense=1.0, heavy=True, shelter=None):
    rnd = random.Random(7)
    n = int(170 * dense)
    for i in range(n):
        x0 = rnd.uniform(0, W + 200); sp = rnd.uniform(1800, 2600); ph = rnd.uniform(0, 1)
        y = ((t * sp / H + ph) % 1) * (H + 200) - 100
        x = (x0 - t * 160 + 4000) % (W + 200) - 100 + ox
        L = 46 if heavy else 30
        if shelter and shelter[0] < x < shelter[1] and y + L > shelter[2] and y < shelter[3]: continue
        pen.line([(x, y), (x - 10, y + L)], fill=(150, 170, 220), w=3)

def umbrella(pen, hand, centre, r=230, tilt=0.0, col=RED):
    """handle from the hand up to the canopy centre; canopy is a chord around centre"""
    cx, cy = centre
    pen.line([hand, (cx, cy)], fill=(40, 40, 46), w=10)
    pen.arc(hand[0] - 30, hand[1] - 10, hand[0] + 4, hand[1] + 30, 0, 180, w=9)
    a = math.radians(tilt)
    pts = []
    for k in range(25):
        th = math.pi + math.pi * k / 24
        px, py = r * math.cos(th), r * 0.62 * math.sin(th)
        pts.append((cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a)))
    # scalloped rim
    rim = []
    for k in range(7):
        x1 = -r + k * (2 * r / 6)
        rim.append((cx + x1 * math.cos(a) - 0, cy + x1 * math.sin(a)))
    pen.poly(pts + [(cx + r * math.cos(a), cy + r * math.sin(a))], col, w=6)
    for k in range(1, 6):
        x1 = -r + k * (2 * r / 6)
        pen.line([(cx, cy - r * 0.62 * math.cos(a)), (cx + x1 * math.cos(a), cy + x1 * math.sin(a))], fill=(180, 40, 40), w=4)
    pen.circ(cx - r * 0.62 * math.sin(a) * 0, cy - r * 0.62, 8, (40, 40, 46), w=3)
    return pts

def drips(pen, x, y, t, n=3, spread=40):
    for i in range(n):
        u = (t * 1.6 + i / n) % 1
        dx = x + (i - n / 2) * spread / n
        pen.ell(dx - 6, y + 180 * u - 10, dx + 6, y + 180 * u + 10, (150, 190, 240), w=2)

def wet_patch(pen, ch, p):
    """darker soaked shoulder/back of the dad (the side outside the umbrella)"""
    f = p.face
    sx, sy = p.hip[0], p.hip[1] - ch.torso
    pen.ell(sx - f * ch.body_w * 0.55 - 26, sy - 6, sx - f * ch.body_w * 0.55 + 26, sy + ch.torso * 0.8, (40, 50, 80), w=0)

# ------------------------------------------------------------------ frame
BG = None
def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    t0, t1, ks, ds, mode = scene_at(t)
    ox = int((t * SPEED) % (WW - W - 10))
    im = BG.crop((ox * S, 0, (ox + W) * S, H * S))
    pen = Pen(im); pen._t = t
    D, C = DADS[ds], KIDS[ks]
    dist = t * SPEED
    # positions: kid on the left/front of dad? dad on the left, kid on the right (walking right)
    DX, KX = 420, 600
    if mode == "swap": DX, KX = 470, 640
    pd = walk_pose(D, DX - dist, GB, dist, 1, expr="happy")
    pd.lean = [0, 4, 8, 12][ds]                                          # he stoops a little more every year
    pk = walk_pose(C, KX - dist * (D.k / C.k) ** 0 , GB, dist, 1, expr="happy") if False else walk_pose(C, KX - dist, GB, dist, 1, expr="happy", stride=118 * C.k)
    # expressions / gazes
    if mode == "look":
        lu = seg(t, 15.6, 16.4)
        pk.face = 1 if lu < 0.5 else -1
        pk.expr = "surprised" if 19.0 <= t < 23.0 else "neutral"
        pd.expr = "happy"
    if mode == "swap":
        pd.expr = "happy"; pk.expr = "happy"
        pd.lean = 14                                                   # old and bent
    # umbrella geometry
    dsh = (pd.hip[0] + 4, pd.hip[1] - D.torso + 14 * D.k)
    ksh = (pk.hip[0] + 4, pk.hip[1] - C.torso + 14 * C.k)
    dhead_top = pd.hip[1] - D.torso - D.neck - 2 * D.R
    khead_top = pk.hip[1] - C.torso - C.neck - 2 * C.R
    if mode in ("walk", "look"):
        centre = (KX + 10, khead_top - 50)                                 # canopy right over the KID (dad's head stays out in the rain)
        hand = (dsh[0] + 70, dsh[1] - 40)
        pd.hands = [(pd.hip[0] - 20, pd.hip[1] + 50), hand]
        tilt = 12
    else:
        sw = ease(seg(t, 23.0, 25.0))                                       # the grown kid takes the umbrella and tilts it over dad
        centre = (lerp(KX + 10, DX - 10, sw), min(khead_top, dhead_top) - 30)
        hand0 = (dsh[0] + 70, dsh[1] - 40); hand1 = (ksh[0] - 60, ksh[1] - 60)
        hand = hand1
        pk.hands = [hand1, (pk.hip[0] + 20, pk.hip[1] + 50)]
        pd.hands = [(pd.hip[0] - 30, pd.hip[1] + 40), (pd.hip[0] + 40, GB - 60)]   # cane
        tilt = -18 * sw + 12 * (1 - sw)
    # draw
    soft_shadow(im, pd.hip[0], GB + 2, 62 * D.k, 90); soft_shadow(im, pk.hip[0], GB + 2, 62 * C.k, 90)
    pen = Pen(im); pen._t = t
    D.draw(pen, pd, t)
    if mode != "swap" or t < 24.0:
        wet_patch(pen, D, pd)
    C.draw(pen, pk, t)
    if mode == "swap" and t >= 24.0:
        wet_patch(pen, C, Pose(pk.hip, -1))                             # now the kid gets wet
    if mode == "swap":
        pen.line([(pd.hip[0] + 40, GB - 60), (pd.hip[0] + 50, GB)], fill=(120, 84, 56), w=9)   # cane
    umbrella(pen, hand, centre, r=230 if ks < 3 else 250, tilt=tilt)
    # drips off the dad (or the kid after the swap)
    if mode != "swap" or t < 24.0:
        drips(pen, pd.hip[0] - 40, dsh[1] - 20, t, n=4)
    else:
        drips(pen, pk.hip[0] + 40, ksh[1] - 20, t, n=4)
    r_ = 230 if ks < 3 else 250
    shelter = (centre[0] - r_ * 0.95, centre[0] + r_ * 0.95, centre[1] - 20, GB + 10)
    rain(pen, t, 0, dense=1.0 if t < 30 else lerp(1.0, 0.3, seg(t, 30, 34)), shelter=shelter)
    # raindrops bouncing off the soaked one's head and shoulder
    wet = pd if (mode != "swap" or t < 24.0) else pk
    wc = D if wet is pd else C
    hx = wet.hip[0]; hy = wet.hip[1] - wc.torso - wc.neck - wc.R
    for i in range(5):
        u = (t * 2.2 + i / 5) % 1
        ang = -math.pi / 2 + (i - 2) * 0.5
        pen.circ(hx + math.cos(ang) * (wc.R + 20 * u), hy + math.sin(ang) * (wc.R + 20 * u) - 30 * u + 60 * u * u, 6, (170, 200, 245), w=2)
    # camera: slow drift, close-up for the look scene
    if mode == "look":
        u = ease(seg(t, 16.0, 17.2)) * (1 - ease(seg(t, 22.4, 23.0)))
        return camera(im, lerp(1.2, 2.0, u), lerp(520, DX + 10, u), lerp(GB - 420, pd.hip[1] - D.torso - 40, u), 0)
    if mode == "swap" and t >= 30:
        u = ease(seg(t, 30, 34)); return camera(im, lerp(1.2, 1.0, u), 540, GB - 420, 0)
    if mode == "walk" and t < 10.0:                                      # cuts every ~2.5 s
        if t < 2.5: return camera(im, 1.2, 520, GB - 420, 0)
        if t < 5.0: return camera(im, 1.45 + 0.04 * (t - 2.5), 540, GB - 380, 0)
        if t < 7.5: return camera(im, 2.8, KX + 30, khead_top - 40, 0)      # the kid: dry and happy
        return camera(im, 1.9, DX + 40, dhead_top - 40, 0)                  # the dad: soaked
    return camera(im, 1.2 + 0.06 * math.sin(t * 0.4), 520, GB - 420, 0)

def frame(t):
    img = frame_core(t)
    title_band(img, TITLE, bg=(10, 12, 26), fg=(255, 255, 255))
    pen = Pen(img)
    def T(y, s_, sz, col, a=1.0): txt(pen, W / 2 / S, y / S, s_, sz / S, col, outline=OL)
    # two stacked lines for 5.0–9.8; all others single
    shown = [(a, b, s_) for a, b, s_ in LINES if a <= t < b]
    y0 = 420
    for i, (a, b, s_) in enumerate(shown):
        T(y0 + i * 100, s_, 80 if len(s_) < 24 else 66, WARM if "turn" in s_ or "soaked" in s_ else WHITE)
    if t >= 30.9: T(520, "for someone today.", 80, WARM)
    if 32.5 <= t < DUR:
        T(1405, "Tag the one who always", 62, WHITE)
        T(1490, "held YOUR umbrella", 66, WARM)
    # year markers in the montage
    if 10.0 <= t < 12.6: T(1250, "age 8", 56, (200, 210, 240))
    if 12.6 <= t < 15.2: T(1250, "age 15", 56, (200, 210, 240))
    if 15.2 <= t < 16.2: T(1250, "age 22", 56, (200, 210, 240))
    return img

def audio():
    m = Mix(DUR, seed=12001)
    tt = m.T(DUR)
    rainsig = m.lp(m.rng.standard_normal(len(tt)), 0.35) * 1.2                 # steady rain bed
    env = np.ones_like(tt); env[int(30 * 44100):] = np.linspace(1, 0.35, len(env) - int(30 * 44100))
    m.add(0, rainsig * env, 0.05)
    if not NOMUSIC:                                                           # slow piano: Am – F – C – G, gentle
        chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7)]
        mel = [659.3, 587.3, 523.3, 493.9, 523.3, 587.3, 523.3, 440]
        beat = 0.75; t0 = 0.2; i = 0
        while t0 < DUR - 1:
            c = chords[(i // 4) % 4]
            if i % 4 == 0:
                for f in c: m.add(t0, m.tone(f / 2, 2.8, 1.2), 0.035)
            f = mel[i % 8] * (1 if i % 16 < 8 else 0.89)
            m.add(t0, m.tone(f, 1.4, 2.6), 0.03 if t0 < 15 else 0.04)
            t0 += beat; i += 1
        m.add(19.2, m.tone(110, 3.0, 0.8), 0.06)                              # low swell at 'He was soaked.'
        m.jingle(24.0, notes=(523, 659, 784), step=0.25, v=0.05)
        for k, f in enumerate((261.6, 329.6, 392, 523.3)): m.add(27.6 + k * 0.35, m.tone(f, 3.0, 0.9), 0.05)   # swell, no text
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "2_umbrella_nomusic.mp4" if NOMUSIC else "2_umbrella.mp4")
