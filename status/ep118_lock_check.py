"""Stick Life Daily – Episode 118: 'Did I lock the door?' (2 jan 2027).
Alla har gått tillbaka och kollat låset. Han kollar, går, tvivlar, springer tillbaka, kollar igen…
Twist: nästa bild står han på busshållplatsen med HELA ytterdörren under armen. 'Problem solved.'
  0.0-0.7  FRAME 0: han rycker hårt i dörrhandtaget (låst).
  0.7-1.3  går iväg.   1.3-1.6 fryser: tankebubbla med hänglås + '?'
  1.6-2.0  springer tillbaka, rycker igen.
  2.0-2.5  går iväg.   2.5-2.8 fryser igen: '??'
  2.85     KLIPP: busshållplats – han står stolt med hela dörren. 'Problem solved.'
  4.4-5.6  damen bredvid glider sakta bort från honom. Delningstext.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, walk_to, run_pose, sweat
from rig import Pose, Char, soft_shadow
from stick import title_band

DUR = 6.0
LOOP = DUR
TITLE = "Did I lock the door?"
WHITE = (255, 255, 255); YEL = (255, 214, 60)
ST = stick(K * 1.35)
KIM = Char("Kim", K * 1.25, shirt=(120, 90, 200), shirt_dark=(96, 70, 170), pants=(50, 56, 80), shoes=(40, 40, 50),
           hair="bun", hair_col=(60, 44, 40), extra=dict(skirt=(60, 70, 110)))
DX = 330                  # door centre x (house scene)
DW, DH = 190, 420
CUT = 2.85

def lerp2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))

def house_bg():
    im = Image.new("RGB", (W * S, H * S), (0, 0, 0)); pen = Pen(im)
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (160, 210, 250)); g.putpixel((0, 1), (220, 238, 250))
    im.paste(g.resize((W * S, GB * S), Image.BILINEAR), (0, 0))
    pen.rect(-10, 300, 700, GB, (236, 200, 160), w=6)                          # house wall
    for y in range(340, GB, 60): pen.line([(0, y), (695, y)], fill=(220, 184, 146), w=3)
    pen.poly([(-40, 320), (730, 320), (560, 160), (100, 160)], (180, 80, 70), w=6)  # roof edge
    pen.rect(500, 560, 660, 760, (170, 210, 240), r=6, w=6); pen.line([(580, 560), (580, 760)], fill=WHITE, w=5)
    pen.rect(DX - DW / 2 - 20, GB - DH - 20, DX + DW / 2 + 20, GB, (250, 246, 238), w=6)   # door frame
    pen.rect(-10, GB, W + 10, H, (150, 150, 150), w=0)                         # pavement
    for x in range(-40, W + 80, 160): pen.line([(x, GB), (x - 60, H)], fill=(130, 130, 130), w=3)
    pen.rect(700, GB - 140, W + 10, GB, (110, 170, 100), w=5)                  # hedge
    pen.rect(DX - 120, GB - 6, DX + 120, GB + 14, (170, 120, 80), r=4, w=4)    # doormat
    return im

def door(pen, x, yb, t=0.0, rattle=0.0, k=1.0, flip=False):
    """front door, bottom-centre at (x, yb)"""
    sx = rattle * 4 * math.sin(t * 90)
    w, h = DW * k, DH * k
    pen.rect(x - w / 2 + sx, yb - h, x + w / 2 + sx, yb, (40, 110, 90), w=6)
    pen.rect(x - w / 2 + 24 * k + sx, yb - h + 30 * k, x + w / 2 - 24 * k + sx, yb - h + 190 * k, (52, 130, 108), w=4)
    pen.rect(x - w / 2 + 24 * k + sx, yb - h + 220 * k, x + w / 2 - 24 * k + sx, yb - 30 * k, (52, 130, 108), w=4)
    pen.circ(x + (-1 if flip else 1) * (w / 2 - 34 * k) + sx, yb - h * 0.5, 14 * k, (240, 200, 80), w=4)
    txt(pen, x + sx, yb - h + 60 * k, "12", 44 * k, (240, 220, 160))

def stop_bg():
    im = Image.new("RGB", (W * S, H * S), (0, 0, 0)); pen = Pen(im)
    g = Image.new("RGB", (1, 2)); g.putpixel((0, 0), (160, 210, 250)); g.putpixel((0, 1), (225, 240, 250))
    im.paste(g.resize((W * S, GB * S), Image.BILINEAR), (0, 0))
    for i, (x0, w, h, c) in enumerate(((0, 300, 700, (200, 180, 170)), (300, 260, 900, (180, 196, 214)), (560, 320, 760, (226, 200, 170)), (880, 260, 840, (200, 170, 180)))):
        pen.rect(x0, GB - 60 - h, x0 + w, GB - 60, c, w=6)
        for wy in range(GB - 60 - h + 60, GB - 200, 140):
            for wx in range(x0 + 40, x0 + w - 60, 100): pen.rect(wx, wy, wx + 50, wy + 80, (140, 180, 220), r=4, w=4)
    pen.rect(-10, GB - 60, W + 10, GB + 30, (214, 210, 204), w=0)
    pen.rect(-10, GB + 30, W + 10, H, (100, 104, 110), w=0)
    # bus stop sign + bench
    pen.rect(990, GB - 620, 1010, GB, (70, 74, 84), w=4)
    pen.rect(930, GB - 720, 1070, GB - 600, (40, 120, 200), r=12, w=5); txt(pen, 1000, GB - 708, "BUS", 56, WHITE)
    pen.rect(60, GB - 160, 420, GB - 130, (150, 100, 70), r=6, w=5)
    for x in (90, 390): pen.rect(x, GB - 130, x + 16, GB - 40, (90, 60, 40), w=4)
    return im

# ------------------------------------------------------------------ poses
def handle_pos(): return (DX + DW / 2 - 34, GB - DH * 0.5)

def rattle_pose(t, t0):
    x = DX + DW / 2 + 70
    p = ST.standing(x, GB, -1, expr="angry" if t - t0 < 0.5 else "neutral")
    hx, hy = handle_pos()
    j = 10 * math.sin(t * 60)
    p.hands = [(x + 30, GB - ST.stand_h + 50), (hx + j, hy + j * 0.3)]
    p.lean = 6 + 3 * math.sin(t * 60)
    return p

def stick_house(t):
    x0 = DX + DW / 2 + 70
    if t < 0.7: return rattle_pose(t, 0), 1.0
    if t < 1.3: return walk_to(ST, x0, x0 + 330, 0.7, 1.3, t, expr="happy"), 0
    if t < 1.6:
        p = ST.standing(x0 + 330, GB, 1, expr="surprised", mouth_open=0.6); return p, 0
    if t < 1.85:
        p = run_pose(ST, x0 + 330, 330 * ease(seg(t, 1.6, 1.85)), -1, expr="scared"); return p, 0
    if t < 2.1: return rattle_pose(t, 1.85), 1.0
    if t < 2.5: return walk_to(ST, x0, x0 + 300, 2.1, 2.5, t, expr="neutral"), 0
    p = ST.standing(x0 + 300, GB, 1, expr="scared", mouth_open=0.8); return p, 0

def thought(pen, x, y, q="?", t=0.0, pop=1.0):
    k = max(0.1, pop)
    for i, (dx, dy, r) in enumerate(((-60, 120, 12), (-40, 80, 18))): pen.circ(x + dx, y + dy, r * k, WHITE, w=4)
    pen.ell(x - 130 * k, y - 110 * k, x + 130 * k, y + 60 * k, WHITE, w=6)
    # padlock
    lx, ly = x - 40, y - 20
    pen.arc(lx - 34 * k, ly - 80 * k, lx + 34 * k, ly - 10 * k, 180, 360, w=9)
    pen.rect(lx - 46 * k, ly - 44 * k, lx + 46 * k, ly + 36 * k, (240, 190, 60), r=10, w=5)
    txt(pen, x + 66, y - 90 * k, q, 110 * k, (220, 50, 50), outline=OL)

def stick_stop(t):
    x = 380
    p = ST.standing(x, GB, 1, expr="happy", mouth_open=0.4 if t < 4.6 else 0.1)
    sh = (x + 4, GB - ST.stand_h - ST.torso + 14)
    p.hands = [(x - 20, GB - ST.stand_h + 50), (x + 100, GB - ST.stand_h - 40)]   # holding the door edge
    p.head_tilt = -6
    if 3.9 <= t < 4.6:                                                         # checks the lock of the door he's carrying
        j = 8 * math.sin(t * 60)
        hx, hy = 600 - DW * 0.75 + 51, GB - 4 - DH * 1.5 * 0.5
        p.hands = [(x + 100, GB - ST.stand_h - 40), (hx + j, hy + j * 0.3)]
        p.expr, p.look = "neutral", 0.5
    return p

def kim_stop(t):
    x0 = 830
    if t < 4.6:
        p = KIM.standing(x0, GB, -1, expr="confused", look=1)
        return p
    # slides away sideways without walking (awkward)
    x = x0 + 260 * ease(seg(t, 4.6, 5.5))
    p = KIM.standing(x, GB, -1, expr="confused", look=1)
    return p

# ------------------------------------------------------------------ render
BGH = BGS = None
def frame_core(t):
    global BGH, BGS
    if BGH is None: BGH, BGS = house_bg(), stop_bg()
    if t < CUT:
        im = BGH.copy(); pen = Pen(im); pen._t = t
        if t >= 2.1:                                                          # the house… with a door-shaped hole
            pen.rect(DX - DW / 2, GB - DH, DX + DW / 2, GB, (30, 26, 34), w=6)
            u = ease(seg(t, 2.1, 2.2))
            return camera(im, lerp(1.9, 1.7, u), DX + 60, GB - 380, 0)
        p, rat = stick_house(t)
        door(pen, DX, GB, t, rattle=rat)
        if rat:
            hx, hy = handle_pos()
            for i in range(3):
                pen.arc(hx - 40 - i * 20, hy - 40 - i * 20, hx + 40 + i * 20, hy + 40 + i * 20, 120, 240, w=4)
        soft_shadow(im, p.hip[0], GB + 2, 62 * ST.k, 100); pen = Pen(im); pen._t = t
        si = ST.draw(pen, p, t)
        hx, hy = si["head"]
        if 1.3 <= t < 1.62:
            thought(pen, hx - 230, hy - 60, "?", t, pop=ease(seg(t, 1.3, 1.4)))
        if 2.5 <= t < CUT:
            thought(pen, hx - 230, hy - 60, "??", t, pop=ease(seg(t, 2.5, 2.6)))
            sweat(pen, hx - 70, hy - 80, t)
        z = 1.55 + 0.25 * (max(0.0, 1 - abs(t - 1.45) / 0.2) + max(0.0, 1 - abs(t - 2.65) / 0.2))
        fx = 470 if t < 0.7 else lerp(470, 640, ease(seg(t, 0.7, 1.3))) if t < 1.6 else lerp(640, 470, ease(seg(t, 1.6, 1.85))) if t < 2.1 else lerp(470, 620, ease(seg(t, 2.1, 2.5)))
        return camera(im, z, fx, GB - 430, 0)
    im = BGS.copy(); pen = Pen(im); pen._t = t
    kp = kim_stop(t); sp = stick_stop(t)
    for ch, p in ((KIM, kp), (ST, sp)):
        soft_shadow(im, p.hip[0], GB + 2, 62 * ch.k, 100)
    pen = Pen(im); pen._t = t
    KIM.draw(pen, kp, t)
    door(pen, 600, GB - 4, t, rattle=1.0 if 3.9 <= t < 4.6 else 0.0, k=1.5, flip=True)                                          # the whole door, carried
    for yy in (GB - 560, GB - 120):
        pen.rect(600 + DW * 0.75 - 6, yy, 600 + DW * 0.75 + 18, yy + 50, (170, 170, 180), r=3, w=3)
    si = ST.draw(pen, sp, t)
    if 3.0 <= t < 3.6:                                                        # sparkle of pride
        for a in range(6):
            ar = a * math.pi / 3 + t * 4
            hx, hy = si["head"]
            pen.line([(hx + math.cos(ar) * 100, hy + math.sin(ar) * 100), (hx + math.cos(ar) * 130, hy + math.sin(ar) * 130)], fill=YEL, w=6)
    u = ease(seg(t, CUT, CUT + 0.35))
    z = lerp(1.9, 1.6, u); fx = lerp(560, 580, u)
    return camera(im, z, fx, GB - 470, 0)

def frame(t):
    img = frame_core(t)
    title_band(img, TITLE)
    pen = Pen(img)
    def T(y, s_, sz, col): txt(pen, W / 2 / S, y / S, s_, sz / S, col, outline=OL)
    if t < 0.6: T(380, "LOCKED.", 130, WHITE)
    if 1.85 <= t < 2.1: T(380, "LOCKED!", 130, WHITE)
    if CUT + 0.2 <= t < 3.9: T(380, "Problem solved.", 110, YEL)
    if 3.95 <= t < DUR: T(380, "…still locked.", 110, YEL)
    if 4.6 <= t < DUR:
        T(1405, "Tag someone who", 66, WHITE)
        T(1490, "checks the lock 5 times", 64, YEL)
    return img

def audio():
    m = Mix(DUR, seed=11801)
    for k in range(6): m.add(0.05 + k * 0.1, m.tone(700 + 80 * (k % 2), 0.06, 40), 0.08)     # rattle
    for k in range(4): m.add(0.75 + k * 0.15, m.lp(m.noise(0.05, 50), 0.5) * 3, 0.06)        # steps
    m.add(1.3, m.tone(500, 0.25, 6, 900), 0.08)                                              # doubt
    for k in range(3): m.add(1.6 + k * 0.08, m.lp(m.noise(0.05, 50), 0.5) * 3, 0.07)
    for k in range(3): m.add(1.87 + k * 0.08, m.tone(800, 0.05, 40), 0.08)
    for k in range(3): m.add(2.12 + k * 0.13, m.lp(m.noise(0.05, 50), 0.5) * 3, 0.06)
    m.add(2.5, m.tone(500, 0.25, 6, 1000), 0.09)
    m.add(CUT - 0.05, m.lp(m.noise(0.2, 10), 0.5) * 2, 0.1)
    m.jingle(CUT + 0.15, notes=(784, 988, 1175, 1568), step=0.08, v=0.11)                    # proud
    for k in range(6): m.add(3.92 + k * 0.1, m.tone(700 + 80 * (k % 2), 0.06, 40), 0.08)
    m.add(4.6, m.tone(300, 0.9, 1.5, 260), 0.05)                                             # awkward slide
    m.jingle(4.7, notes=(523, 659, 784), step=0.1, v=0.08)
    notes = [523, 587, 659, 587, 523, 440, 494, 523]; i = 0; t0 = 0.05
    while t0 < DUR - 0.1:
        m.add(t0, m.tone(notes[i % 8], 0.16, 10), 0.03)
        if i % 2 == 0: m.add(t0, m.tone(notes[(i // 2) % 8] / 2, 0.4, 5), 0.04)
        t0 += 0.25; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "1_lock_check.mp4")
