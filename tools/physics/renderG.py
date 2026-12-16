import numpy as np, math, cairo
from common import *
from simG import *
SEED = 443
frames, bounces, E0 = sim(SEED, tmax=11)
T = len(frames) / FPS
R1, R2, r = 330, 780, 26
# audio
ev = []; last = -1; k = 0
for bt, w in bounces:
    if bt - last < 0.06: continue
    m = MELODY[k % len(MELODY)] + (12 if w >= 2 else 0); k += 1; last = bt
    ev.append((bt, pluck(midi_hz(m), 0.4, 0.5)))
for m in [59, 66, 71, 74, 78, 83]: ev.append((E0, pluck(midi_hz(m), 1.6, 0.3)))
for m in [47, 50, 53, 56]: ev.append((E0 + 1.3, pluck(midi_hz(m), 1.6, 0.35)))  # ominous "trapped again"
tt = 0.0
while tt < E0:
    x = np.arange(int(SR * 0.03)) / SR
    ev.append((tt, (np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 120) * 0.12).astype(np.float32)))
    tt += max(0.12, 0.5 - 0.05 * tt)
write_wav(mix(ev, T + 0.4), 'G.wav')
enc = Enc('G_v.mp4'); trail = []; first = None
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
for (P, t, stage) in frames:
    c = enc.ctx(); c.set_source_rgb(0.04, 0.04, 0.07); c.paint()
    z = 1 - 0.40 * ease((t - E0) / 0.8) if E0 and t > E0 else 1.0
    c.save(); c.translate(CX, CY); c.scale(z, z); c.translate(-CX, -CY)
    # outer ring (faint hint before escape, red after)
    a2 = 1.0 if (E0 and t > E0 + 0.5) else 0.22
    gc2 = math.pi / 2 - 0.35 * t; g2 = 0.16
    for w, al in [(40, 0.12), (12, 1.0)]:
        c.set_line_width(w); c.set_source_rgba(1, 0.3, 0.3, al * a2); c.new_path(); c.arc(CX, CY, R2, gc2 + g2 / 2, gc2 - g2 / 2 + 2 * np.pi); c.stroke()
    # inner ring
    gw = max(0, 0.62 - 0.62 * t / 11.0); gc = -math.pi / 2 + 1.0 * t
    danger = 1 - gw / 0.62
    col = (0.3 + 0.7 * danger, 0.9 - 0.6 * danger, 1.0 - 0.7 * danger)
    for w, al in [(44, 0.12), (26, 0.25), (12, 1.0)]:
        c.set_line_width(w); c.set_source_rgba(*col, al); c.new_path(); c.arc(CX, CY, R1, gc + gw / 2, gc - gw / 2 + 2 * np.pi); c.stroke()
    trail.append(P.copy()); trail[:] = trail[-10:]
    for kk, tp in enumerate(trail[:-1]):
        c.set_source_rgba(1, 0.85, 0.2, (kk + 1) / len(trail) * 0.3); c.arc(tp[0], tp[1], r, 0, 2 * np.pi); c.fill()
    c.set_source_rgb(1, 0.85, 0.2); c.arc(P[0], P[1], r, 0, 2 * np.pi); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    c.restore()
    if not E0 or t < E0:
        text(c, "ESCAPE before it closes?", W / 2, 230, 84, (1, 1, 1), 14)
        text(c, f"{max(0, 6.9 - t):.1f}", W / 2, 360, 110, (1, 0.87, 0.2), 14)
    elif t < E0 + 1.3:
        text(c, "ESCAPED!", W / 2, 260, 130, (1, 0.87, 0.2), 16)
    else:
        s = min(1, (t - E0 - 1.3) * 4)
        text(c, "...TRAPPED AGAIN", W / 2, 250, int(110 * (0.7 + 0.3 * s)), (1, 0.3, 0.3), 16)
        if t > E0 + 1.9:
            text(c, "Did you spot the 2nd ring", W / 2, 380, 54, (1, 1, 1), 8)
            text(c, "at the start?", W / 2, 445, 54, (1, 0.87, 0.2), 8)
    enc.push()
    if first is None: first = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
lastf = np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()).copy()
for i in range(10):
    a = (i + 1) / 10
    np.copyto(np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()), (lastf * (1 - a) + first * a).astype(np.uint8)); enc.surf.mark_dirty(); enc.push()
enc.close(); mux('G_v.mp4', 'G.wav', 'G.mp4'); print('G', T, E0, len(bounces))
