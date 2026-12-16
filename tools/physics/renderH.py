import numpy as np, math, cairo
from common import *
from simE import *
KW = dict(n=2, g0=0.5, gend=0.5, tclose=1, omega=0.9, tmax=10, sub=8)
frames, bounces, esc = sim(424, **KW)
E0 = min(esc); WIN = esc.index(E0); DIFF = abs(esc[0] - esc[1])
COLS = [(1.0, 0.25, 0.25), (0.25, 0.55, 1.0)]; NM = ["RED", "BLUE"]; RB = 28
def cross(b):
    for i,(P,t,gw,gc) in enumerate(frames):
        if math.hypot(P[b][0]-CX,P[b][1]-CY) > R: return i
i_w = cross(WIN); i_l = cross(1-WIN)
fi_e = i_w
race = frames[:i_l + 1]
TIE0 = len(race) / FPS
replay = [frames[i] for i in range(i_w - 8, i_l + 6)]
SLOW = 5                                    # each replay frame held 6x -> ~2.6 s
T_REPLAY = len(replay) * SLOW / FPS
T = TIE0 + 0.7 + T_REPLAY + 1.6
# audio
ev = []; last = -1; k = 0
for bt, w in bounces:
    if bt > TIE0 or bt - last < 0.06: continue
    ev.append((bt, pluck(midi_hz(MELODY[k % len(MELODY)]), 0.4, 0.5))); k += 1; last = bt
for m in [62, 66, 69]: ev.append((E0, pluck(midi_hz(m), 0.6, 0.3)))
x = np.arange(int(SR * 0.5)) / SR
ev.append((TIE0, (np.sin(2 * np.pi * (300 + 600 * x) * x) * np.exp(-x * 4) * 0.25).astype(np.float32)))  # "huh?"
ts = TIE0 + 0.7
for i in range(8): ev.append((ts + i * T_REPLAY / 8, pluck(midi_hz(45 + i), 0.3, 0.25)))
for m in [59, 66, 71, 74, 78, 83]: ev.append((ts + T_REPLAY, pluck(midi_hz(m), 1.5, 0.3)))
write_wav(mix(ev, T + 0.4), 'H.wav')
enc = Enc('H_v.mp4'); first = None
def scene(c, P, t, gw, gc, z=1.0, cx=CX, cy=CY):
    c.set_source_rgb(0.04, 0.04, 0.07); c.paint()
    c.save(); c.translate(W / 2, CY); c.scale(z, z); c.translate(-cx, -cy)
    for w, al in [(46, 0.10), (28, 0.22), (12, 1.0)]:
        c.set_line_width(w); c.set_source_rgba(0.3, 0.9, 1.0, al); c.new_path(); c.arc(CX, CY, R, gc + gw / 2, gc - gw / 2 + 2 * np.pi); c.stroke()
    for i in range(2):
        c.set_source_rgb(*COLS[i]); c.arc(P[i][0], P[i][1], RB, 0, 2 * np.pi); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    c.restore()
def push():
    global first
    enc.push()
    if first is None: first = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
# 1) race
for (P, t, gw, gc) in race:
    c = enc.ctx(); scene(c, P, t, gw, gc)
    text(c, "RED or BLUE?", W / 2, 230, 110, (1, 1, 1), 14)
    text(c, "First one out wins", W / 2, 330, 54, (1, 0.87, 0.2), 8)
    push()
# 2) "TIE?!" freeze
P, t, gw, gc = race[-1]
for i in range(int(0.7 * FPS)):
    c = enc.ctx(); scene(c, P, t, gw, gc)
    s = min(1, i / 6); text(c, "IT'S A TIE?!", W / 2, 260, int(130 * (0.7 + 0.3 * s)), (1, 1, 1), 16); push()
# 3) photo finish replay, zoomed on the gap
P0, _, gw0, gc0 = replay[len(replay) // 2]
_P,_t,_gw,_gc = frames[i_w]; _a = math.atan2(_P[WIN][1]-CY,_P[WIN][0]-CX); gx, gy = CX + math.cos(_a)*R, CY + math.sin(_a)*R
for j, (P, t, gw, gc) in enumerate(replay):
    for h in range(SLOW):
        u = (j * SLOW + h) / (len(replay) * SLOW); z = 1 + 1.3 * min(1, u * 4)
        c = enc.ctx(); scene(c, P, t, gw, gc, z, CX + (gx - CX) * min(1, u * 4), CY + (gy - CY) * min(1, u * 4))
        text(c, "PHOTO FINISH", W / 2, 250, 100, (1, 0.87, 0.2), 14)
        text(c, "slow motion", W / 2, 340, 52, (1, 1, 1), 8)
        push()
# 4) result
for i in range(int(1.6 * FPS)):
    c = enc.ctx(); scene(c, P, t, gw, gc, 2.3, gx, gy)
    s = min(1, i / 6)
    text(c, f"{NM[WIN]} WINS!", W / 2, 250, int(130 * (0.7 + 0.3 * s)), COLS[WIN], 16)
    text(c, f"by {DIFF:.2f} seconds", W / 2, 345, 56, (1, 1, 1), 8)
    if i > 12: text(c, f"Tag the friend who picked {NM[1-WIN]}", W / 2, 430, 46, (1, 0.87, 0.2), 6)
    push()
lastf = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
for i in range(10):
    a = (i + 1) / 10
    np.copyto(np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()), (lastf * (1 - a) + first * a).astype(np.uint8)); enc.surf.mark_dirty(); enc.push()
enc.close(); mux('H_v.mp4', 'H.wav', 'H.mp4'); print('H', T, E0, WIN, DIFF)
