import sys, numpy as np, math, cairo
from common import *
from simE import *
MODE = sys.argv[1]  # E or F
if MODE == 'E':
    SEED, N, KW = 481, 1, dict(g0=0.6, tclose=12.0, tmax=10, sub=8)
    COLS = [(1.0, 0.85, 0.2)]
else:
    SEED, N, KW = 11, 2, dict(g0=0.42, gend=0.42, tclose=1, omega=1.1, tmax=11)
    COLS = [(1.0, 0.25, 0.25), (0.25, 0.55, 1.0)]
RB = 28
frames, bounces, esc = sim(SEED, n=N, **KW)
E0 = min(e for e in esc if e is not None); WIN = esc.index(E0)
T = len(frames) / FPS
SPARE = int(gapw(E0, KW.get('g0',0.6), KW.get('gend',0.0), KW.get('tclose',12)) * R) - 2 * RB
# ---- audio
ev = []; last = -1; k = 0
for bt, who in bounces:
    if bt - last < 0.06: continue
    m = MELODY[k % len(MELODY)] + 12 * min(1, k // len(MELODY)); k += 1; last = bt
    ev.append((bt, pluck(midi_hz(m), 0.4, 0.5)))
for m in [59, 66, 71, 74, 78, 83]: ev.append((E0, pluck(midi_hz(m), 1.8, 0.3)))
nz = np.random.default_rng(2).normal(0, 1, int(SR * 0.7)).astype(np.float32) * np.exp(-np.arange(int(SR * 0.7)) / SR * 5).astype(np.float32) * 0.3
ev.append((E0, nz))
# tension: ticks speeding up toward escape
tt_ = 0.0
while tt_ < E0:
    x = np.arange(int(SR * 0.03)) / SR
    ev.append((tt_, (np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 120) * 0.12).astype(np.float32)))
    tt_ += max(0.12, 0.5 - 0.05 * tt_)
write_wav(mix(ev, T + 0.35), MODE + '.wav')
# ---- video
enc = Enc(MODE + '_v.mp4'); rng = np.random.default_rng(3); parts = None
trails = [[] for _ in range(N)]
first = None
def draw(c, P, t, gw, gc):
    global parts
    c.set_source_rgb(0.04, 0.04, 0.07); c.paint()
    since = min([t - b for b, _ in bounces if b <= t], default=9); pulse = max(0, 1 - since * 6)
    a0 = gc + gw / 2; a1 = gc - gw / 2 + 2 * np.pi
    danger = 1 - min(1, gw / 0.6) if MODE == 'E' else 0.3
    col = (0.3 + 0.7 * danger, 0.9 - 0.6 * danger, 1.0 - 0.7 * danger)
    for w, al in [(46, 0.10 + 0.15 * pulse), (28, 0.22 + 0.2 * pulse), (12, 1.0)]:
        c.set_line_width(w); c.set_source_rgba(*col, al); c.new_path(); c.arc(CX, CY, R, a0, a1); c.stroke()
    # gap markers
    for a in (gc - gw / 2, gc + gw / 2):
        c.set_source_rgb(1, 1, 1); c.arc(CX + math.cos(a) * R, CY + math.sin(a) * R, 10, 0, 2 * np.pi); c.fill()
    for i in range(N):
        p = P[i]; trails[i].append(p.copy()); trails[i][:] = trails[i][-10:]
        for kk, tp in enumerate(trails[i][:-1]):
            c.set_source_rgba(*COLS[i], (kk + 1) / len(trails[i]) * 0.3); c.arc(tp[0], tp[1], RB, 0, 2 * np.pi); c.fill()
        c.set_source_rgb(*COLS[i]); c.arc(p[0], p[1], RB, 0, 2 * np.pi); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    if t >= E0:
        if parts is None:
            kk = 220; ang = rng.uniform(0, 2 * np.pi, kk); sp = rng.uniform(200, 1000, kk)
            parts = [np.repeat(P[WIN][None], kk, 0).astype(float), np.stack([np.cos(ang) * sp, np.sin(ang) * sp], 1)]
        parts[1][:, 1] += 900 / FPS; parts[0] += parts[1] / FPS
        life = max(0, 1 - (t - E0) / 1.6)
        for (x, y) in parts[0]:
            c.set_source_rgba(*COLS[WIN], life); c.arc(x, y, 7, 0, 2 * np.pi); c.fill()
    # texts
    if MODE == 'E':
        if t < E0:
            text(c, "ESCAPE or TRAPPED?", W / 2, 250, 96, (1, 1, 1), 14)
            text(c, "The gap is closing...", W / 2, 345, 52, (1, 0.87, 0.2), 8)
        else:
            s = min(1, (t - E0) * 4)
            text(c, "ESCAPED!", W / 2, 270, int(130 * (0.7 + 0.3 * s)), (1, 0.87, 0.2), 16)
            text(c, f"with {SPARE} px to spare", W / 2, 370, 54, (1, 1, 1), 8)
        text(c, f"GAP: {int(gw*R)} px", W / 2, 1530, 84, (1, 0.35 + 0.65 * (1 - danger), 0.35 + 0.65 * (1 - danger)), 12)
        text(c, f"BALL: {2*RB} px", W / 2, 1620, 50, (0.8, 0.8, 0.85), 6)
        if t >= E0 + 0.4: text(c, "Send this to someone who said TRAPPED", W / 2, 450, 44, (1, 1, 1), 6)
    else:
        if t < E0:
            text(c, "RED or BLUE?", W / 2, 250, 110, (1, 1, 1), 14)
            text(c, "First one out wins", W / 2, 345, 54, (1, 0.87, 0.2), 8)
        else:
            s = min(1, (t - E0) * 4); nm = ["RED", "BLUE"][WIN]
            text(c, f"{nm} WINS!", W / 2, 270, int(130 * (0.7 + 0.3 * s)), COLS[WIN], 16)
            text(c, f"in {E0:.1f} seconds", W / 2, 370, 54, (1, 1, 1), 8)
            if t >= E0 + 0.4: text(c, f"Tag the friend who picked {['BLUE','RED'][WIN]}", W / 2, 450, 46, (1, 1, 1), 6)
        text(c, "Pick before it ends", W / 2, 1560, 56, (0.8, 0.8, 0.85), 8)
for (P, t, gw, gc) in frames:
    c = enc.ctx(); draw(c, P, t, gw, gc); enc.push()
    if first is None: first = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
# loop tail: crossfade last frame -> first frame over 0.33 s
lastf = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
for i in range(10):
    a = (i + 1) / 10
    np.copyto(np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()), (lastf * (1 - a) + first * a).astype(np.uint8)); enc.surf.mark_dirty(); enc.push()
enc.close(); mux(MODE + '_v.mp4', MODE + '.wav', MODE + '.mp4'); print(MODE, T, E0, WIN, len(bounces))
