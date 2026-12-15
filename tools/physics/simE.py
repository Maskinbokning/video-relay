import numpy as np, math
CX, CY, R = 540, 1000, 400
G = 1500.0
def gapw(t, g0, gend, tclose):
    return max(gend, g0 - (g0 - gend) * t / tclose)
def sim(seed, n=1, r=28, g0=0.95, gend=0.0, tclose=10.0, omega=0.9, tmax=14, sub=12, fps=30, vmin=700, start_near=True):
    rng = np.random.default_rng(seed)
    P = []; V = []
    for k in range(n):
        a = -math.pi / 2 + rng.uniform(-0.6, 0.6)
        rr = R - r - rng.uniform(60, 160)
        P.append([CX + math.cos(a) * rr, CY + math.sin(a) * rr])
        ang = rng.uniform(0, 2 * np.pi); V.append([math.cos(ang) * 750, math.sin(ang) * 750])
    P = np.array(P, float); V = np.array(V, float)
    dt = 1 / (fps * sub); frames = []; bounces = []; esc = [None] * n; t = 0
    gap0 = -math.pi / 2  # gap starts at top
    for f in range(int(tmax * fps)):
        for s in range(sub):
            t += dt
            GW = gapw(t, g0, gend, tclose); gc = gap0 + omega * t
            for i in range(n):
                if esc[i] is not None and t > esc[i]:
                    V[i, 1] += G * dt; P[i] += V[i] * dt; continue
                V[i, 1] += G * dt; P[i] += V[i] * dt
                d = P[i] - [CX, CY]; dist = np.hypot(*d)
                if dist + r >= R:
                    a = math.atan2(d[1], d[0]); da = (a - gc + np.pi) % (2 * np.pi) - np.pi
                    half = GW / 2 - math.asin(min(1, r / R))
                    if abs(da) < half and esc[i] is None:
                        if dist > R + r: esc[i] = t
                        continue
                    if esc[i] is not None: continue
                    nn = d / dist; vn = V[i] @ nn
                    if vn > 0:
                        V[i] -= 2 * vn * nn; sp = np.hypot(*V[i])
                        if sp < vmin: V[i] *= vmin / sp
                        bounces.append((t, i))
                    P[i] = [CX, CY] + nn * (R - r - 0.01)
            # ball-ball
            for i in range(n):
                for j in range(i + 1, n):
                    if esc[i] is not None or esc[j] is not None: continue
                    d = P[j] - P[i]; dist = np.hypot(*d)
                    if 0 < dist < 2 * r:
                        nn = d / dist; rel = (V[j] - V[i]) @ nn
                        if rel < 0:
                            V[i] += rel * nn; V[j] -= rel * nn; bounces.append((t, -1))
                        ov = 2 * r - dist; P[i] -= nn * ov / 2; P[j] += nn * ov / 2
        frames.append((P.copy(), t, gapw(t, g0, gend, tclose), gap0 + omega * t))
        if any(e is not None for e in esc) and t > min(e for e in esc if e is not None) + 1.6: break
    return frames, bounces, esc
