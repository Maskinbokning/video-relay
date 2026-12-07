"""Stick Life Daily – Episode 47: 'The dog vs Stick's snowman' (user's story, 7 dec 19:01) – vinter, 8 dec 2026.
The dog steals the parts of Stick's snowman one by one… Stick's snowman ends up bare and sad… and then we see Grandma's
PERFECT snowman – wearing all of Stick's stuff, which the dog delivered to her.
 0.0-1.1  FRAME 0: the dog is mid-leap at Stick's snowman, the carrot nose already in his mouth. Stick: "HEY!"
 1.1-2.5  ZIP – back again: the top hat.
 2.5-3.9  ZIP – the scarf.
 3.9-5.1  ZIP – both stick arms.
 5.1-6.8  Stick's snowman is bare; its head slowly droops sideways. Stick: "…" (sad trombone)
 6.8-8.8  Pan right: Grandma's snowman is PERFECT – hat, carrot, scarf, arms. The dog sits proudly; Grandma: "Good boy!" – treat.
 8.8-10.6 Wide: both snowmen side by side. Stick's jaw drops: "?!"
10.6-12.4 PLOP – the head of Stick's snowman falls off. Stick facepalms.
"""
import math, random
from PIL import Image
from cartoon import W, H, S, Pen, Mix, lerp, ease, seg, main, OL, camera
from rig import Pose
from scene2 import GB, K, txt, stick, grandma, lerp2, head_pos, shadow_for, walk_to, sweat
from animals import biscuit
from stick import title_band
import ep45
from ep45 import build_bg, snowfall, hat, carrot, SNOW, RED, WHITE, ORANGE

DUR = 12.4
# PAYBACK (rules 7 dec: loop + more action): 12.4-16.4 Stick takes everything BACK from Grandma's snowman
PB0 = 12.4
TITLE = "The dog vs Stick's snowman"
ST = stick(K * 1.1); GM = grandma(K * 0.9 * 1.1)
DS = 1.25
SM1, SM2 = 430, 850          # Stick's snowman, Grandma's snowman
STX, GX = 190, 1010

def snowman(pen, x, have, droop=0.0, plop=0.0, sad=False):
    """have: set of 'nose','hat','scarf','arms'. droop 0..1 tilts the head. plop 0..1 head falls to the ground."""
    pen.circ(x, GB - 120, 130, SNOW, w=6)
    my = GB - 330
    pen.circ(x, my, 96, SNOW, w=6)
    for k in range(3): pen.circ(x, my - 40 + k * 38, 9, OL, w=0)
    if "arms" in have:
        pen.line([(x - 90, my - 10), (x - 220, my - 100), (x - 250, my - 130)], fill=(110, 70, 40), w=12)
        pen.line([(x + 90, my - 10), (x + 220, my - 90), (x + 250, my - 70)], fill=(110, 70, 40), w=12)
    hx = x + 40 * droop + 120 * plop
    hy = GB - 560 + 30 * droop + lerp(0, 470, plop ** 2)
    if "scarf" in have:
        pen.rect(x - 84, GB - 502, x + 84, GB - 468, RED, r=12, w=5); pen.rect(x + 30, GB - 480, x + 66, GB - 390, RED, r=8, w=5)
    pen.circ(hx, hy, 78, SNOW, w=6)
    ex = (-24, 24)
    for dx in ex: pen.circ(hx + dx, hy - 14 + (6 * droop if dx > 0 else 0), 9, OL, w=0)
    if sad: pen.arc(hx - 26, hy + 26, hx + 26, hy + 56, 200, 340, w=6)
    else:
        for k in range(5): pen.circ(hx - 32 + k * 16, hy + 32 + 6 * math.sin(k / 4 * math.pi), 5, OL, w=0)
    if "nose" in have: carrot(pen, hx + 4, hy + 6, -1, 0.9)
    if "hat" in have: hat(pen, hx, hy - 66, 1.0)

# ------------------------------------------------------------------ the raids
# (start, item) – the dog comes in from the right, grabs at start+0.45, leaves off-screen right by start+1.3
RAIDS = [(-0.53, "nose"), (1.1, "hat"), (2.5, "scarf"), (3.9, "arms")]
GRAB = 0.45
def taken(t):
    return {it for st, it in RAIDS if t >= st + GRAB}
def item_spot(it):
    return {"nose": (SM1 - 60, GB - 554), "hat": (SM1, GB - 640), "scarf": (SM1, GB - 485), "arms": (SM1 - 200, GB - 400)}[it]

def dog_state(t):
    """returns (x, y, face, kw, carrying) or None"""
    for st, it in RAIDS:
        if st <= t < st + 1.3:
            u = t - st
            sx, sy = item_spot(it)
            if u < GRAB:            # dash in + leap
                q = u / GRAB
                x = lerp(1180, sx + 70, q); y = GB - (sy < GB - 450) * 260 * math.sin(math.pi * min(1, q * 1.1)) * 0.9
                y = GB - max(0, (GB - sy - 150)) * math.sin(math.pi * 0.5 * q)
                return x, y, -1, dict(run=u * 3, jump=q), None
            q = (u - GRAB) / (1.3 - GRAB)
            x = lerp(sx + 70, 1220, q); y = lerp(GB - max(0, (GB - sy - 150)), GB, min(1, q * 2.5))
            return x, y, 1, dict(run=u * 3, jump=max(0, 1 - q * 3)), it
    return None

def carried(pen, it, m):
    x, y = m
    if it == "nose": carrot(pen, x - 10, y, 1, 0.9)
    elif it == "hat": hat(pen, x + 10, y + 30, 0.7)
    elif it == "scarf": pen.rect(x - 10, y - 10, x + 90, y + 18, RED, r=8, w=4); pen.rect(x + 50, y, x + 76, y + 70, RED, r=6, w=4)
    elif it == "arms":
        pen.line([(x - 10, y), (x + 120, y - 30)], fill=(110, 70, 40), w=10); pen.line([(x - 10, y + 8), (x + 110, y + 40)], fill=(110, 70, 40), w=10)

def speed(pen, x, y, face):
    for k in range(4): pen.line([(x - face * (80 + 20 * k), y - 140 + k * 40), (x - face * (220 + 20 * k), y - 140 + k * 40)], fill=(255, 255, 255), w=7)

# ------------------------------------------------------------------ camera
def cam_at(t):
    keys = [(-1, 1.85, 360), (5.0, 1.85, 360), (5.6, 2.1, 330), (6.6, 2.1, 330), (7.4, 1.85, 820), (8.6, 1.85, 820),
            (9.2, 1.12, 560), (10.6, 1.12, 560), (11.0, 1.5, 380), (12.9, 1.5, 380), (13.3, 1.7, 760), (14.0, 1.7, 760), (14.5, 1.85, 360), (99, 1.85, 360)]
    for (t0, z0, c0), (t1, z1, c1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = ease(seg(t, t0, t1)); return lerp(z0, z1, u), lerp(c0, c1, u)
    return 1.85, 360

def stick_pose(t):
    if t < 5.1:
        # turns between "HEY!" lunges and shocked standing
        lung = 0.6 + 0.4 * math.sin(t * 3)
        p = Pose((STX, GB - ST.stand_h + 25 * lung), 1, lean=22 * lung, expr="angry" if t > 1.2 else "scared", mouth_open=1.0 if (t % 1.4) < 0.6 else 0.3)
        p.feet = [(STX - 100 * lung, GB), (STX + 70 * lung, GB)]
        n = (p.hip[0] + 30, p.hip[1] - ST.torso)
        p.hands = [(n[0] + 140, n[1] - 30), (n[0] + 150, n[1] + 10)]
        return p
    if t < 8.8:
        p = ST.standing(STX, GB, 1, expr="sad"); p.head_tilt = -8
        return p
    if t < 10.6:
        p = ST.standing(STX, GB, 1, expr="surprised"); p.mouth_open = 1.0; p.look = 1
        return p
    if t >= 12.4:
        from scene2 import run_pose
        if t < 12.9:                                     # determined glare at Grandma's snowman
            p = ST.standing(STX, GB, 1, expr="angry"); p.look = 1; return p
        if t < 13.3:                                     # sprint right
            return run_pose(ST, STX, 520 * ease(seg(t, 12.9, 13.3)), 1, expr="angry")
        if t < 14.0:                                     # inside the dust cloud / coming back
            if t < 13.75: return ST.standing(STX + 520, GB, 1, expr="angry")
            return run_pose(ST, STX + 520 - 520 * ease(seg(t, 13.75, 14.05)), 0, -1, expr="happy")
        p = ST.standing(STX, GB, 1, expr="happy")
        if t > 14.7: p.hands = [(p.hip[0] - 40, p.hip[1] - 120), (p.hip[0] + 60, p.hip[1] + 30)]   # proud
        return p
    p = ST.standing(STX, GB, 1, expr="sad")
    if t > 11.1:          # facepalm
        hp = head_pos(ST, p); p.hands = [(p.hip[0] - 20, p.hip[1] + 40), (hp[0] + 18, hp[1] + 4)]
    return p

def frame_core(t):
    if ep45.BG is None: ep45.BG = build_bg()
    im = ep45.BG.copy(); pen = Pen(im); pen._t = t
    fx = []
    # Grandma's perfect snowman + Grandma (right)
    snowman(pen, SM2, set() if 13.55 <= t < 99 and t >= 0 else {"nose", "hat", "scarf", "arms"}, sad=13.55 <= t)
    gp = GM.standing(GX, GB, -1, expr="surprised" if t >= 13.55 else "happy")
    if t >= 13.55: gp.mouth_open = 1.0
    if 7.6 < t < 8.8:
        gp.hands = [(gp.hip[0] + 30, gp.hip[1] + 40), (gp.hip[0] - 110, gp.hip[1] + 60)]
    shadow_for(im, GM, gp); pen = Pen(im); pen._t = t
    GM.draw(pen, gp, t)
    # Stick's snowman
    have = {"nose", "hat", "scarf", "arms"} - taken(t)
    droop = seg(t, 5.4, 6.6); plop = seg(t, 10.7, 11.1)
    if t >= 14.05:                                       # rebuilt: pop, pop, pop
        plop = 0; droop = 0
        have = {it for it, tt in (("arms", 14.15), ("scarf", 14.3), ("hat", 14.45), ("nose", 14.6)) if t >= tt}
    snowman(pen, SM1, have, droop=droop, plop=plop, sad=5.2 < t < 14.05)
    # the dog
    ds = dog_state(t)
    if ds:
        x, y, face, kw, it = ds
        if kw.get("run"): speed(pen, x, y, face)
        a = biscuit(pen, x, y, face, t, s=DS, **kw)
        if it: carried(pen, it, a["mouth"])
        if face == -1 and it is None and kw.get("jump", 0) > 0.85:
            fx.append(("snatch!", x, y - 300, 40, WHITE))
    elif 5.1 <= t < 14.2:
        # sitting proudly next to Grandma's snowman
        a = biscuit(pen, 680, GB, 1, t, s=DS, sit=True, wag=1.6, ears_up=1.0)
        if 7.6 < t < 8.8: pen.circ(gp.hip[0] - 120, gp.hip[1] + 50, 14, (190, 130, 70), w=4)   # treat
    # Stick
    sp = stick_pose(t)
    shadow_for(im, ST, sp); pen = Pen(im); pen._t = t
    ST.draw(pen, sp, t)
    hs = head_pos(ST, sp)
    if -0.25 < t < 1.0: fx.append(("HEY!", hs[0] + 40, hs[1] - 220, 74, (255, 90, 80)))
    for st, it in RAIDS[1:]:
        if st + 0.1 < t < st + 0.6: fx.append(("ZIP", 820, GB - 820, 60, WHITE))
    if 5.8 < t < 6.8: fx.append(("…", hs[0] + 30, hs[1] - 200, 80, WHITE))
    if 7.6 < t < 8.8: fx.append(("Good boy!", GX - 120, GB - 640, 50, WHITE))
    if 9.4 < t < 10.6: fx.append(("?!", hs[0] + 30, hs[1] - 220, 90, (255, 90, 80)))
    if 10.8 < t < 11.6: fx.append(("PLOP", SM1 + 160, GB - 300, 66, WHITE))
    if 12.45 < t < 12.9: fx.append(("…!", hs[0] + 30, hs[1] - 210, 80, (255, 90, 80)))
    if 13.3 <= t < 13.75:                                # cartoon dust-cloud scramble at Grandma's snowman
        rnd = random.Random(int(t * 20))
        for i in range(12):
            pen.circ(SM2 - 120 + rnd.uniform(-160, 160), GB - 300 + rnd.uniform(-260, 200), rnd.uniform(60, 110), (236, 240, 248), w=5)
        for i in range(3):
            a = t * 30 + i * 2
            hat(pen, SM2 - 120 + math.cos(a) * 140, GB - 420 + math.sin(a) * 120, 0.6)
        fx.append(("ZIP ZIP ZIP", SM2 - 120, GB - 760, 56, WHITE))
    if 13.55 < t < 14.6: fx.append(("?!", GX - 20, GB - 700, 70, (255, 90, 80)))
    if 13.75 <= t < 14.1:                                # carrying it all back
        hat(pen, hs[0], hs[1] - 70, 0.8); carrot(pen, hs[0] + 40, hs[1] + 120, 1, 0.8)
        pen.rect(hs[0] - 50, hs[1] + 90, hs[0] + 40, hs[1] + 114, RED, r=8, w=4)
    for it, tt in (("arms", 14.15), ("scarf", 14.3), ("hat", 14.45), ("nose", 14.6)):
        if tt < t < tt + 0.15: fx.append(("pop", SM1 + 140, GB - 700 + 40 * ("arms","scarf","hat","nose").index(it), 46, WHITE))
    if 14.75 < t < 15.6: fx.append(("DONE.", SM1 + 150, GB - 700, 64, (255, 220, 80)))
    snowfall(pen, t)
    for s_, x, y, sz, col in fx: txt(pen, x, y, s_, sz, col, outline=OL)
    z, cx = cam_at(t)
    shake = 8 if 10.75 < t < 10.95 else 0
    return camera(im, z, cx, GB - 400, shake)

def frame(t):
    img = frame_core(t); title_band(img, TITLE); return img

def audio():
    m = Mix(16.4, seed=4747)
    def zip_(t0): m.add(t0, m.tone(600, 0.22, 8, 1600), 0.14)
    def snatch(t0): m.add(t0, m.tone(1200, 0.08, 30), 0.12); m.add(t0 + 0.05, m.lp(m.noise(0.15, 20), 0.4) * 2, 0.15)
    for st, it in RAIDS:
        if st > 0: zip_(st + 0.05)
        snatch(max(0.02, st + GRAB)); zip_(st + GRAB + 0.2)
        for k in range(4): m.add(max(0, st + 0.1 + k * 0.12), m.tone(900 + 80 * k, 0.06, 30), 0.05)   # paws
    m.add(0.05, m.tone(440, 0.4, 5, 520), 0.12)                                                      # HEY!
    for k, f in enumerate((392, 370, 349, 262)): m.add(5.8 + k * 0.28, m.tone(f, 0.35 if k < 3 else 0.8, 3), 0.11)  # sad trombone
    m.jingle(7.0, (523, 659, 784, 1046, 1318), 0.07, 0.14)                                           # reveal
    m.add(7.7, m.tone(880, 0.2, 8), 0.1); m.add(7.95, m.tone(988, 0.25, 8), 0.1)                     # Good boy!
    m.add(9.45, m.tone(300, 0.6, 3, 150), 0.12)                                                       # ?!
    m.thud(10.8, 0.5, 110); m.add(10.8, m.lp(m.noise(0.4, 8), 0.3) * 3, 0.25)                         # PLOP
    m.add(11.2, m.tone(200, 0.12, 20), 0.12)                                                          # facepalm
    m.add(12.5, m.tone(220, 0.4, 4, 330), 0.1)                                                        # …!
    for k in range(3): m.add(12.95 + k * 0.12, m.tone(170, 0.07, 30), 0.12)                          # sprint
    for k in range(6): m.add(13.3 + k * 0.07, m.lp(m.noise(0.1, 20), 0.4) * 2, 0.18)                # scramble
    for k in range(3): m.add(13.32 + k * 0.14, m.tone(600, 0.15, 8, 1600), 0.1)                      # ZIP ZIP ZIP
    m.add(13.6, m.tone(500, 0.3, 6, 900), 0.1)                                                        # Grandma ?!
    for k, tt in enumerate((14.15, 14.3, 14.45, 14.6)): m.add(tt, m.tone(700 + k * 120, 0.12, 25, 1100 + k * 120), 0.14)  # pop
    m.ding(14.75, 0.15)                                                                               # DONE.
    tt = 0.0; notes = [262, 330, 392, 330, 294, 349, 440, 349]; i = 0
    while tt < 16.4:
        if not (5.1 < tt < 7.0) and not (10.6 < tt < 11.4) and not (13.3 < tt < 13.75): m.add(tt, m.tone(notes[i % 8], 0.16, 10), 0.06)
        tt += 0.18; i += 1
    m.write()

if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep47_dog_steals_snowman.mp4")
