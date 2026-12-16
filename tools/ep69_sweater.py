"""Stick Life Daily – Episode 69: 'His Christmas sweater keeps SHRINKING… wait for it' (17 dec 2026).
Vinnarreceptet: EN vardaglig sak som trappas upp i tydliga steg, ~13,6 s, lugnt tempo, vändning, loop.
Mekanik (ny, ej julgranens/halsduken): varje gång han drar i tröjan KRYMPER den -> den flyger av och passar hunden perfekt ->
Grandma stickar en ny – den är ENORM -> loop: han drar i den och den börjar krympa igen.
 0.0-1.8  FRAME 0: Stick drar ned julgranströjan – FWUMP – den krymper till en magtröja. ?!
 1.8-3.4  Han drar i ärmarna – de krymper till armbågarna. Han drar igen – bara en liten haklapp kvar. Svett.
 3.4-5.2  Han drar hårt över huvudet – PING – den krymper till dockstorlek, flyger iväg och landar på hunden. Passar perfekt.
 5.2-7.2  Grandma kommer in med stickor och garn. "Perfect fit." (till hunden)
 7.2-9.4  Klick-klack – hon håller upp en NY tröja: ENORM, från golv till tak.
 9.4-11.6 Hon trär den över Stick – bara huvudet sticker upp, ärmarna släpar i golvet. "Merry Christmas, dear."
11.6-13.6 Stick drar försiktigt i kanten… FWUMP – den börjar krympa igen → LOOP.
"""
import math
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from scene2 import GB, K, txt, stick, grandma, room, head_pos, shadow_for, walk_to, sweat
from stick import title_band
from animals import biscuit

LOOP = 13.6
DUR = LOOP
TITLE = "His Christmas sweater keeps SHRINKING…"
ST = stick(K * 1.3); GM = grandma(K * 0.9 * 1.3)
WHITE = (255, 255, 255); RED_T = (230, 60, 60)
SW, SW_D, SW_P = (214, 46, 58), (170, 30, 44), (250, 250, 250)   # sweater red / dark / pattern
SX = 420; DOGX = 830; GX = 900

def spring(u):
    if u <= 0: return 0.0
    return 1 - math.exp(-6 * u) * math.cos(11 * u)

# sweater body length (fraction of torso+hips, 1.0 = normal) and sleeve fraction over time
SHR = [(0.0, 1.0, 0.4), (2.6, 0.4, 0.15)]           # (t, from, to) body shrink steps
SLV = [(1.9, 1.0, 0.4)]
def sweater_state(t):
    if t < 0: return 1.0, 1.0
    body = 1.0
    for ts, a, b in SHR:
        if t >= ts - 0.12: body = lerp(a, b, spring((t - ts + 0.12) / 0.5))
    sleeve = 1.0
    for ts, a, b in SLV:
        if t >= ts: sleeve = lerp(a, b, spring((t - ts) / 0.5))
    return body, sleeve

def draw_sweater(pen, info, body, sleeve, k=1.0, big=False):
    (nx, ny), (hx, hy) = info["neck"], info["hip"]
    w = ST.body_w * 1.18 * k
    yb = max(ny + 40, lerp(ny + 10, hy + 34, body))
    if big:
        w = 520; yb = GB - 8
    pen.rect(nx - w / 2, ny + 4, nx + w / 2, yb, SW, r=int(min(40, (yb - ny) * 0.3)), w=5)
    if yb - ny > 60:                                      # zigzag band
        yy = lerp(ny + 10, yb, 0.55)
        pts = [(nx - w / 2 + 6 + i * w / 10, yy + (14 if i % 2 else -14)) for i in range(11)]
        pen.line(pts, fill=SW_P, w=8)
        pen.circ(nx, lerp(ny, yb, 0.3), 14 * (2.4 if big else 1), SW_P, w=3)
    pen.rect(nx - 30 * (3 if big else 1), ny - 4, nx + 30 * (3 if big else 1), ny + 18, SW_D, r=8, w=4)   # collar
    if big:                                               # giant sleeves flopping on the floor
        for sgn in (-1, 1):
            pen.poly([(nx + sgn * w / 2, ny + 40), (nx + sgn * (w / 2 + 70), ny + 60), (nx + sgn * (w / 2 + 150), GB - 10), (nx + sgn * (w / 2 + 20), GB - 10)], SW, w=5)
        return
    for i, (hx2, hy2) in enumerate(info["hands"]):        # sleeves along shoulder→hand
        sx0, sy0 = nx + (-1 if i == 0 else 1) * w * 0.32, ny + 22
        ex, ey = lerp(sx0, hx2, 0.92 * sleeve), lerp(sy0, hy2, 0.92 * sleeve)
        if sleeve > 0.05: pen.line([(sx0, sy0), (ex, ey)], fill=OL, w=int(34 * k)); pen.line([(sx0, sy0), (ex, ey)], fill=SW, w=int(26 * k))

def stick_pose(t):
    if t < 0:                                             # pre-roll: tugging the hem down (loop end)
        p = ST.standing(SX, GB, 1, expr="happy"); n = (p.hip[0], p.hip[1] - ST.torso)
        q = seg(t, -0.6, -0.1); p.hands = [(n[0] - 30, n[1] + 90 + 40 * q), (n[0] + 40, n[1] + 90 + 40 * q)]; return p
    if t < 1.85:
        q = ease(seg(t, 0.05, 0.35))
        p = ST.standing(SX, GB, 1, expr="surprised"); p.mouth_open = 1.0; p.lean = -10 * q
        n = (p.hip[0], p.hip[1] - ST.torso); p.hands = [(n[0] - 40, n[1] + 130 - 30 * q), (n[0] + 50, n[1] + 130 - 30 * q)]; p.look = -0.3
        return p
    if t < 3.4:
        p = ST.standing(SX, GB, 1, expr="scared"); n = (p.hip[0], p.hip[1] - ST.torso)
        if t < 2.4:                                       # pulls the sleeve out (front arm stretched)
            q = seg(t, 1.85, 2.0); p.hands = [(n[0] - 10, n[1] + 40), (lerp(n[0] + 60, n[0] + 160, q), n[1] + 40)]
        else:                                             # tugs the hem again
            q = seg(t, 2.4, 2.6); p.hands = [(n[0] - 40, n[1] + 90 + 40 * q), (n[0] + 50, n[1] + 90 + 40 * q)]
        p.mouth_open = 0.6
        return p
    if t < 5.2:                                           # pulls it off over his head – PING
        q = seg(t, 3.4, 3.75); r = seg(t, 3.9, 4.3)
        p = ST.standing(SX, GB, 1, expr="scared" if t < 3.9 else "surprised"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 30, lerp(n[1] + 60, n[1] - 200, q) + 160 * r), (n[0] + 30, lerp(n[1] + 60, n[1] - 200, q) + 160 * r)]
        if t > 4.3: p.look = 1; p.mouth_open = 0.8
        return p
    if t < 9.4:
        p = ST.standing(SX, GB, 1, expr="sad" if t < 7.2 else "surprised"); n = (p.hip[0], p.hip[1] - ST.torso)
        p.hands = [(n[0] - 40, n[1] + 30), (n[0] + 40, n[1] + 30)]; p.look = 0.8   # arms hugging himself (cold)
        if t > 7.8: p.mouth_open = 0.9
        return p
    p = ST.standing(SX, GB, 1, expr="surprised" if t < 11.6 else "happy"); n = (p.hip[0], p.hip[1] - ST.torso)
    p.hands = [(n[0] - 30, n[1] + 120), (n[0] + 40, n[1] + 120)]
    return p

def grandma_pose(t):
    if t < 5.2 or t > 11.8: return None
    if t < 6.4: return walk_to(GM, 1220, GX, 5.2, 6.4, t, expr="happy")
    if t < 9.6:
        p = GM.standing(GX, GB, -1, expr="happy"); n = (p.hip[0], p.hip[1] - GM.torso)
        if t < 7.2: p.hands = [(n[0] - 40, n[1] + 60), (n[0] - 60, n[1] + 60)]
        elif t < 8.4:                                      # knitting
            w_ = math.sin(t * 30) * 14; p.hands = [(n[0] - 60, n[1] + 40 + w_), (n[0] - 90, n[1] + 40 - w_)]
        else:
            p.hands = [(n[0] - 120, n[1] - 180), (n[0] - 40, n[1] - 180)]   # holds the giant sweater up
        return p
    if t < 10.4: return walk_to(GM, GX, 640, 9.6, 10.4, t, expr="happy")
    if t < 11.0:
        p = GM.standing(640, GB, -1, expr="happy"); n = (p.hip[0], p.hip[1] - GM.torso)
        p.hands = [(n[0] - 80, n[1] - 120), (n[0] - 140, n[1] - 120)]; return p
    return walk_to(GM, 640, 1220, 11.0, 11.8, t, expr="happy")

BG = None
def build_bg():
    def deco(pen, im):
        pen.rect(700, 520, 980, 860, (196, 226, 250), r=6, w=7)
        pen.line([(840, 520), (840, 860)], w=6); pen.line([(700, 690), (980, 690)], w=6)
        for k in range(8): pen.circ(720 + k * 34, 560 + (k * 41) % 260, 6, WHITE, w=0)
        pen.rect(60, GB - 150, 230, GB - 10, (120, 160, 110), r=20, w=6)             # dog bed (left? no – right side below)
        pen.rect(130, 560, 300, 760, (250, 240, 220), r=4, w=6)                     # picture frame
        pen.poly([(170, 740), (215, 600), (260, 740)], (46, 150, 84), w=4)          # tiny tree picture
    return room(decorate=deco)

def frame_core(t):
    global BG
    if BG is None: BG = build_bg()
    im = BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    # dog by the window (later wearing the sweater)
    dog_dressed = t >= 4.9 or t < 0
    if t < 0: dog_dressed = False
    biscuit(pen, DOGX, GB, -1, t, 0.9, wag=1.6 if dog_dressed else 0.6, eye="n", look=(-0.4, 0))
    if dog_dressed:
        k = max(0.25, min(1.0, spring((t - 4.9) / 0.4)))
        pen.ell(DOGX - 70 * k, GB - 150 - 20 * k, DOGX + 70 * k, GB - 70, SW, w=5)
        pen.line([(DOGX - 55 * k, GB - 110), (DOGX + 55 * k, GB - 110)], fill=SW_P, w=6)
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    info = ST.draw(pen, sp, t)
    hs = info["head"]
    body, sleeve = sweater_state(t)
    big = t >= 10.4
    if t < 3.9 or big:
        if big:
            bk = spring((t - 10.4) / 0.5) if t < 11.9 else 1 - 0.35 * spring((t - 12.2) / 0.6)
            if bk > 0.3: draw_sweater(pen, info, 1, 1, big=True) if bk > 0.95 else draw_sweater(pen, info, 1.0 + 0.4 * bk, 1)
        else:
            draw_sweater(pen, info, body, sleeve)
    # the tiny sweater flying to the dog
    if 3.9 <= t < 4.9:
        q = (t - 3.9) / 1.0
        x = lerp(hs[0], DOGX, q); y = lerp(hs[1] - 80, GB - 120, q) - 260 * math.sin(math.pi * q)
        pen.rect(x - 30, y - 22, x + 30, y + 22, SW, r=8, w=4)
    gp = grandma_pose(t)
    if gp:
        shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
        GM.draw(pen, gp, t)
        if gp.hands and 7.0 < t < 8.45:                   # needles + yarn
            a, b = gp.hands
            pen.line([(a[0], a[1]), (a[0] - 60, a[1] - 50)], fill=(160, 120, 80), w=6); pen.line([(b[0], b[1]), (b[0] + 10, b[1] - 70)], fill=(160, 120, 80), w=6)
            pen.circ(gp.hip[0] + 40, gp.hip[1] + 60, 34, SW, w=4)
            kk = seg(t, 7.2, 8.4); pen.rect(a[0] - 40, a[1] + 6, a[0] + 20, a[1] + 6 + 120 * kk, SW, r=6, w=4)
        if gp.hands and 8.4 <= t < 10.4:                  # the giant new sweater held up
            k = spring((t - 8.4) / 0.6); cx = (gp.hands[0][0] + gp.hands[1][0]) / 2; top = gp.hands[0][1] - 20
            w_ = 520 * k; h_ = (GB - top) * k
            pen.rect(cx - w_ / 2, top, cx + w_ / 2, top + h_, SW, r=30, w=6)
            if k > 0.5:
                pts = [(cx - w_ / 2 + 8 + i * w_ / 10, top + h_ * 0.5 + (22 if i % 2 else -22)) for i in range(11)]
                pen.line(pts, fill=SW_P, w=12)
    if -0.05 < t < 0.6: fx.append(("FWUMP!", SX + 60, GB - 690, 80, WHITE))
    if 0.5 < t < 1.8: fx.append(("?!", hs[0] + 10, hs[1] - 210, 96, RED_T))
    if 1.95 < t < 2.4: fx.append(("fwip", SX + 210, GB - 560, 56, WHITE))
    if 2.55 < t < 3.1: fx.append(("FWUMP!", SX + 60, GB - 690, 72, WHITE))
    if 2.9 < t < 3.8: sweat(pen, hs[0] + 60, hs[1] - 70, t)
    if 3.85 < t < 4.4: fx.append(("PING!", hs[0] + 40, hs[1] - 200, 80, WHITE))
    if 5.0 < t < 5.6: fx.append(("woof!", DOGX, GB - 280, 56, (255, 230, 120)))
    if 6.4 < t < 7.2: fx.append(("Perfect fit.", GX - 40, GB - 640, 52, WHITE))
    if 7.3 < t < 8.3: fx.append(("click clack", GX - 60, GB - 640, 50, (255, 230, 120)))
    if 8.5 < t < 9.3: fx.append(("TA-DA!", GX - 120, GB - 860, 72, WHITE))
    if 10.6 < t < 11.6: fx.append(("Merry Christmas, dear.", 600, GB - 800, 50, WHITE))
    if 12.2 < t < 12.8: fx.append(("fwump…", SX + 60, GB - 690, 60, WHITE))
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    keys = [(-1, 1.8, 470, GB - 520), (0.4, 1.8, 470, GB - 520), (1.8, 1.8, 470, GB - 520), (3.4, 1.6, 520, GB - 520),
            (4.2, 1.35, 620, GB - 500), (6.2, 1.35, 650, GB - 520), (8.3, 1.35, 650, GB - 560), (9.3, 1.25, 640, GB - 600),
            (10.2, 1.3, 560, GB - 580), (11.6, 1.4, 520, GB - 560), (12.4, 1.8, 470, GB - 520), (99, 1.8, 470, GB - 520)]
    z, cx, cy = keys[-1][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); z, cx, cy = lerp(z0, z1, u), lerp(x0, x1, u), lerp(y0, y1, u); break
    shake = 8 if (-0.05 < t < 0.12 or 2.5 < t < 2.65 or 3.85 < t < 4.0) else 0
    return camera(im, z, cx, cy, shake)

def frame(t):
    tt = t - LOOP if t >= LOOP - 0.6 else t
    img = frame_core(tt); title_band(img, TITLE); return img

def audio():
    m = Mix(DUR, seed=6969)
    def fwump(t0, v=0.16): m.add(t0, m.tone(420, 0.35, 7, 140), v); m.add(t0, m.lp(m.noise(0.25, 12), 0.2) * 3, v * 0.7)
    fwump(0.0); m.add(0.45, m.tone(300, 0.6, 3, 150), 0.12)
    m.add(1.95, m.tone(900, 0.2, 10, 500), 0.1); fwump(2.55, 0.14)
    for k in range(3): m.add(3.0 + k * 0.22, m.tone(1200 - k * 200, 0.05, 30), 0.05)
    m.add(3.88, m.tone(1760, 0.3, 10, 2600), 0.14)                               # PING
    m.add(4.85, m.tone(500, 0.08, 20), 0.1); m.add(5.05, m.tone(620, 0.12, 15), 0.12); m.add(5.2, m.tone(560, 0.12, 15), 0.1)  # woof
    for k in range(4): m.add(5.3 + k * 0.28, m.tone(190, 0.06, 30), 0.05)
    m.ding(6.45, 0.1)
    for k in range(9): m.add(7.3 + k * 0.12, m.tone(2400 + (k % 2) * 300, 0.03, 50), 0.06)   # click clack
    m.wah(8.45, 0.6, 200, 500, 0.16); m.jingle(8.6, (523, 659, 784, 1046), 0.08, 0.1)        # TA-DA
    m.add(10.3, m.lp(m.noise(0.4, 6), 0.2) * 2, 0.14)                            # whoomp over the head
    m.ding(10.7, 0.08)
    fwump(12.2, 0.12)
    m.add(LOOP - 0.05, m.tone(420, 0.2, 7, 200), 0.1)
    tt = 0.0; notes = [392, 330, 349, 294, 330, 262, 294, 392]; i = 0
    while tt < DUR:
        m.add(tt, m.tone(notes[i % 8] / 2, 0.16, 10), 0.06); m.add(tt + 0.09, m.tone(2093, 0.05, 40), 0.02)
        tt += 0.2; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep69_sweater.mp4")
