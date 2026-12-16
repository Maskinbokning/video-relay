import numpy as np, math
CX, CY = 540, 1000
G = 1500.0
def sim(seed, r=26, R1=330, g1=0.62, tclose=11.0, om1=1.0, R2=780, g2=0.16, om2=-0.35, tmax=13, sub=8, fps=30, vmin=700):
    rng = np.random.default_rng(seed)
    a = -math.pi / 2 + rng.uniform(-0.5, 0.5); rr = R1 - r - rng.uniform(40, 140)
    P = np.array([CX + math.cos(a) * rr, CY + math.sin(a) * rr]); ang = rng.uniform(0, 2 * np.pi)
    V = np.array([math.cos(ang), math.sin(ang)]) * 750
    dt = 1 / (fps * sub); t = 0; stage = 1; esc = None; frames = []; bounces = []
    for f in range(int(tmax * fps)):
        for s in range(sub):
            t += dt
            V[1] += G * dt; P += V * dt
            d = P - [CX, CY]; dist = np.hypot(*d)
            if stage == 1:
                R, gw, gc = R1, max(0.0, g1 - g1 * t / tclose), -math.pi / 2 + om1 * t
                if dist + r >= R:
                    aa = math.atan2(d[1], d[0]); da = (aa - gc + np.pi) % (2 * np.pi) - np.pi
                    if abs(da) < gw / 2 - math.asin(r / R):
                        if dist > R + r: stage = 2; esc = t
                        continue
                    nn = d / dist; vn = V @ nn
                    if vn > 0:
                        V -= 2 * vn * nn; sp = np.hypot(*V)
                        if sp < vmin: V *= vmin / sp
                        bounces.append((t, 1))
                    P[:] = [CX, CY] + nn * (R - r - 0.01)
            else:
                R, gc = R2, math.pi / 2 + om2 * t
                if dist + r >= R:
                    aa = math.atan2(d[1], d[0]); da = (aa - gc + np.pi) % (2 * np.pi) - np.pi
                    if abs(da) < g2 / 2 - math.asin(r / R):
                        continue
                    nn = d / dist; vn = V @ nn
                    if vn > 0:
                        V -= 2 * vn * nn * 0.98; bounces.append((t, 2))
                    P[:] = [CX, CY] + nn * (R - r - 0.01)
                elif dist < R1 + r and dist > R1 - r:  # bounce off inner ring from outside
                    nn = d / dist; vn = V @ nn
                    if vn < 0: V -= 2 * vn * nn; bounces.append((t, 3))
                    P[:] = [CX, CY] + nn * (R1 + r + 0.01)
        frames.append((P.copy(), t, stage))
        if esc and t > esc + 3.2: break
    return frames, bounces, esc
