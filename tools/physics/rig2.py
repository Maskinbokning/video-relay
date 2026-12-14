"""ZIG rig v2 — expressive faces (sclera, pupils, lids, brows), mitten hands, rubber-hose limbs,
side / front / back views, head turn, IK, auto blink + breathing. All sizes at scale 1."""
import cairo, math

INK = (0.09, 0.09, 0.11)
ORANGE = (1.0, 0.45, 0.10)
WHITE = (1, 1, 1)
YEL = (1.0, 0.78, 0.12)

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(t): t = clamp(t); return t * t * (3 - 2 * t)
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def ease_in(t): t = clamp(t); return t ** 3
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= b else 0.0)
def back_out(t, k=1.7):
    t = clamp(t) - 1
    return t * t * ((k + 1) * t + k) + 1
def rgb(c, col, a=1.0): c.set_source_rgba(col[0], col[1], col[2], a)

def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

NUM = ["x", "lean", "tilt", "bob", "aLs", "aLe", "aRs", "aRe", "lLh", "lLk", "lRh", "lRk", "brow", "browL", "browR",
       "browY", "look", "lookY", "lid", "flat", "squash", "mopen", "blush", "sweat", "spin", "hturn", "lift", "esc", "hsq", "zs", "rot", "palm", "coffee", "knot"]

LONG = {"x"}

def _mono_eval(pts, t):
    """Monotone cubic Hermite (Fritsch-Carlson) through pts [(t,v)] — smooth, no overshoot, flat at holds."""
    n = len(pts)
    if t <= pts[0][0]: return pts[0][1]
    if t >= pts[-1][0]: return pts[-1][1]
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    d = [(ys[i + 1] - ys[i]) / max(xs[i + 1] - xs[i], 1e-6) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0: m[i] = 0.0
        else:
            w1 = 2 * (xs[i + 1] - xs[i]) + (xs[i] - xs[i - 1]); w2 = (xs[i + 1] - xs[i]) + 2 * (xs[i] - xs[i - 1])
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    for i in range(n - 1):
        if xs[i] <= t <= xs[i + 1]:
            h = xs[i + 1] - xs[i]
            if h < 1e-6: return ys[i + 1]
            u = (t - xs[i]) / h
            h00 = 2 * u ** 3 - 3 * u ** 2 + 1; h10 = u ** 3 - 2 * u ** 2 + u; h01 = -2 * u ** 3 + 3 * u ** 2; h11 = u ** 3 - u ** 2
            return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return ys[-1]

_PTS_CACHE = {}

def pose_at(keys, t):
    """Numeric fields: transition from the previous keyframe time to this key (x: from its own previous key),
    evaluated with a monotone cubic spline so consecutive moves flow without stopping. Discrete fields step."""
    kid = id(keys)
    if kid not in _PTS_CACHE:
        ks = sorted(keys, key=lambda k: k[0]); times = [tk for tk, _ in ks]; table = {}
        for k in NUM:
            if not any(k in d for _, d in ks): continue
            cur = DEFAULT.get(k, 0); pts = []; prev_t = None
            for i, (tk, d) in enumerate(ks):
                if k in d:
                    t0 = (prev_t if prev_t is not None else tk) if k in LONG else (times[i - 1] if i > 0 else tk)
                    if not pts or t0 > pts[-1][0] + 1e-6: pts.append((t0, cur))
                    elif t0 >= pts[-1][0] - 1e-6: pts[-1] = (pts[-1][0], cur)
                    if tk > pts[-1][0] + 1e-6: pts.append((tk, d[k]))
                    else: pts[-1] = (pts[-1][0], d[k])
                    cur = d[k]; prev_t = tk
            table[k] = pts
        _PTS_CACHE[kid] = (ks, table)
    ks, table = _PTS_CACHE[kid]
    out = {}
    for tk, d in ks:
        if tk <= t:
            for k, v in d.items():
                if k not in NUM: out[k] = v
        else: break
    for k, pts in table.items(): out[k] = _mono_eval(pts, t)
    return out

DEFAULT = dict(x=0, lean=0, tilt=0, bob=0, aLs=10, aLe=8, aRs=-10, aRe=-8, lLh=3, lLk=0, lRh=-3, lRk=0,
               brow=0, browL=0, browR=0, browY=0, look=0, lookY=0, lid=0, flat=0, squash=0, mopen=0, blush=0,
               sweat=0, spin=0, hturn=0, lift=0, esc=1, hsq=0, zs=1, rot=0, palm=0, coffee=0, knot=0,
               view="side", face=1, hview=None, eyes="open", mouth="smile", curl="spiral", curl_t=-9,
               handL="relax", handR="relax", propL=None, propR=None, pom="ball", blink=True)

def walk(p, phase, amp=24, swagger=0.0):
    s = math.sin(phase); c_ = math.cos(phase)
    p["lLh"] = amp * s; p["lRh"] = -amp * s
    p["lLk"] = -max(0, c_) * 42; p["lRk"] = -max(0, -c_) * 42
    p["aLs"] = -amp * 0.9 * s; p["aRs"] = amp * 0.9 * s
    p["aLe"] = 22 + 8 * max(0, -s); p["aRe"] = 22 + 8 * max(0, s)
    p["bob"] = -abs(c_) * (6 + 6 * swagger)
    p["lean"] = p.get("lean", 0) + 3 + swagger * 4 * math.sin(phase * 2)
    p["tilt"] = p.get("tilt", 0) + swagger * 6 * s
    return p

class Char:
    def __init__(self, kind, s=1.6):
        self.kind = kind; self.s = s
        self.HR = 62; self.TORSO = 150; self.UA = 78; self.FA = 72; self.TH = 94; self.SH = 92; self.SW = 26

    # ---------- geometry ----------
    def dv(self, ang, sgn):
        a = math.radians(ang); return (math.sin(a) * sgn, math.cos(a))

    def limb(self, p0, a1, a2, l1, l2, sgn):
        d1 = self.dv(a1, sgn); j = (p0[0] + d1[0] * l1, p0[1] + d1[1] * l1)
        d2 = self.dv(a1 + a2, sgn); e = (j[0] + d2[0] * l2, j[1] + d2[1] * l2)
        return j, e, d2

    def skeleton(self, p):
        f = p["face"]; view = p["view"]
        if view == "side":
            sgL = sgR = f; hipL = hipR = (0, 0); shOff = (0, 0)
        else:  # front/back: L on screen-left
            sgL, sgR = -1, 1; hipL, hipR = (-12, 0), (12, 0); shOff = (self.SW, 0)
        kL, fL, _ = self.limb(hipL, p["lLh"], p["lLk"], self.TH, self.SH, sgL)
        kR, fR, _ = self.limb(hipR, p["lRh"], p["lRk"], self.TH, self.SH, sgR)
        lowest = max(fL[1], fR[1])
        hipy = -lowest - 10 + p["bob"] - p["lift"]
        def sh(q): return (q[0], q[1] + hipy)
        lean = math.radians(p["lean"]); lsg = f if view == "side" else 1
        breath = 1 + 0.012 * math.sin(p.get("_t", 0) * 2.1)
        T = self.TORSO * breath
        hip = (0, hipy)
        neck = (math.sin(lean) * lsg * T, hipy - math.cos(lean) * T)
        shc = (math.sin(lean) * lsg * T * 0.9, hipy - math.cos(lean) * T * 0.9)
        if view == "side":
            shL = shR = shc
        else:
            shL = (shc[0] - shOff[0], shc[1] + 6); shR = (shc[0] + shOff[0], shc[1] + 6)
        legs = {"L": (sh(hipL), sh(kL), sh(fL)), "R": (sh(hipR), sh(kR), sh(fR))}
        arms = {}
        for side, shp, sg in (("L", shL, sgL), ("R", shR, sgR)):
            j, e, d = self.limb(shp, p["a%ss" % side] + (p["lean"] * 0.3 if view == "side" else 0), p["a%se" % side], self.UA, self.FA, sg)
            arms[side] = (shp, j, e, d)
        hd = self.HR * 0.98
        hc = (neck[0] + math.sin(lean) * lsg * hd, neck[1] - math.cos(lean) * hd)
        return dict(hip=hip, neck=neck, legs=legs, arms=arms, head=hc, sgL=sgL, sgR=sgR)

    def to_world(self, p, floor, q):
        s = self.s * p.get("zs", 1); fl = p.get("flat", 0); sq = p.get("squash", 0)
        x, y = q[0] * s * (1 + sq * 0.5) * (1 - fl * 0.5), q[1] * s * (1 - sq)
        r = math.radians(p.get("rot", 0))
        return (p["x"] + x * math.cos(r) - y * math.sin(r), floor + x * math.sin(r) + y * math.cos(r))

    def arm_ik(self, P, floor, side, target, bend=1):
        """Return (shoulder_angle, elbow_angle) so the wrist reaches world target (side view)."""
        p = dict(DEFAULT); p.update(P)
        sk = self.skeleton(p)
        shp = self.to_world(p, floor, sk["arms"][side][0])
        f = p["face"] if p["view"] == "side" else (-1 if side == "L" else 1)
        S_ = self.s * p.get("zs", 1)
        dx = (target[0] - shp[0]) / S_ * f; dy = (target[1] - shp[1]) / S_
        d = min(math.hypot(dx, dy), self.UA + self.FA - 0.5)
        base = math.degrees(math.atan2(dx, dy))
        cosA = clamp((self.UA ** 2 + d ** 2 - self.FA ** 2) / (2 * self.UA * d), -1, 1)
        A = math.degrees(math.acos(cosA))
        cosB = clamp((self.UA ** 2 + self.FA ** 2 - d ** 2) / (2 * self.UA * self.FA), -1, 1)
        B = 180 - math.degrees(math.acos(cosB))
        a1 = base - bend * A
        lean_c = p["lean"] * 0.3 if p["view"] == "side" else 0
        return a1 - lean_c, bend * B

    # ---------- drawing ----------
    def draw(self, c, P, floor, t=0.0):
        p = dict(DEFAULT); p.update(P); p["_t"] = t
        s = self.s; f = p["face"]; view = p["view"]
        sk = self.skeleton(p)
        c.save(); c.translate(p["x"], floor)
        fl = p["flat"]; sq = p["squash"]; zs = p["zs"]
        c.rotate(math.radians(p["rot"]))
        c.scale(zs * s * (1 + sq * 0.5) * (1 - fl * 0.5), zs * s * (1 - sq))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        W = 12.5
        def hose(a, j, b, w=W):
            rgb(c, INK); c.set_line_width(w)
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            cx_, cy_ = j[0] + (j[0] - mx) * 0.35, j[1] + (j[1] - my) * 0.35
            c.move_to(*a); c.curve_to(cx_ * 0.6 + a[0] * 0.4, cy_ * 0.6 + a[1] * 0.4, cx_ * 0.6 + b[0] * 0.4, cy_ * 0.6 + b[1] * 0.4, *b); c.stroke()
        def shoe(leg, sg, side):
            hip_, k, ft = leg
            c.save(); c.translate(ft[0], ft[1] + 2)
            col = ORANGE if self.kind == "zig" else (YEL if self.kind == "mia" else (0.35, 0.36, 0.4))
            if view == "side":
                c.translate(sg * 10, 0); c.scale(1, 0.52); c.arc(0, 0, 21, 0, 2 * math.pi)
            else:
                c.translate(sg * 5, 2); c.scale(0.85, 0.6); c.arc(0, 0, 17, 0, 2 * math.pi)
            c.restore()
            rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            if view == "side":  # sole line
                c.move_to(ft[0] + sg * -8, ft[1] + 9); c.line_to(ft[0] + sg * 28, ft[1] + 9)
                rgb(c, WHITE, 0.8); c.set_line_width(3); c.stroke()
        hip = sk["hip"]; neck = sk["neck"]
        back, front = ("R", "L")
        # back leg + arm
        L = sk["legs"]; A = sk["arms"]
        hose(*L[back]); shoe(L[back], sk["sg" + back], back)
        if view != "front":
            hose(A[back][0], A[back][1], A[back][2]); self.hand(c, A[back][2], A[back][3], p["hand" + back], p.get("prop" + back), sk["sg" + back], t)
        # torso
        rgb(c, INK); c.set_line_width(W + 2); c.move_to(*hip); c.line_to(*neck); c.stroke()
        if view != "side":
            c.set_line_width(W); c.move_to(A["L"][0][0], A["L"][0][1]); c.line_to(A["R"][0][0], A["R"][0][1]); c.stroke()
        hose(*L[front]); shoe(L[front], sk["sg" + front], front)
        if p.get("tie"):
            nx, ny = neck; hx_, hy_ = hip
            c.save(); c.translate(nx + (hx_ - nx) * 0.08, ny + (hy_ - ny) * 0.08)
            c.rotate(math.atan2(hy_ - ny, hx_ - nx) - math.pi / 2)
            sw_ = math.sin(t * 9) * 0.15 if view == "side" else 0
            c.rotate(sw_ * (f if view == "side" else 1))
            c.move_to(-9, 0); c.line_to(9, 0); c.line_to(5, 12); c.line_to(13, 70); c.line_to(0, 84); c.line_to(-13, 70); c.line_to(-5, 12); c.close_path()
            rgb(c, (0.85, 0.15, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke(); c.restore()
        # head
        self.head(c, sk["head"], p, t)
        if view == "front":
            for sd in ("R", "L"):
                hose(A[sd][0], A[sd][1], A[sd][2]); self.hand(c, A[sd][2], A[sd][3], p["hand" + sd], p.get("prop" + sd), sk["sg" + sd], t)
        else:
            hose(A[front][0], A[front][1], A[front][2]); self.hand(c, A[front][2], A[front][3], p["hand" + front], p.get("prop" + front), sk["sg" + front], t)
        c.restore()
        W2 = lambda q: self.to_world(p, floor, q)
        return dict(neck=W2(neck), head=W2(sk["head"]), handL=W2(A["L"][2]), handR=W2(A["R"][2]),
                    curl=W2((sk["head"][0], sk["head"][1] - self.HR)), hip=W2(hip), shoulder=W2(A["L"][0]))

    def hand(self, c, pt, d, kind, prop, sg, t):
        ang = math.atan2(d[1], d[0])
        c.save(); c.translate(*pt); c.rotate(ang)
        rgb(c, INK)
        if kind in ("relax", None):
            c.save(); c.translate(7, 0); c.scale(1.25, 1); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.fill()
        elif kind == "fist":
            c.arc(6, 0, 11.5, 0, 2 * math.pi); c.fill()
        elif kind in ("open", "wave", "flat"):
            c.save(); c.translate(9, 0); c.scale(1.2, 1.05); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore(); c.fill()
            c.set_line_width(7)
            spread = 0.5 if kind != "flat" else 0.28
            wig = math.sin(t * 18) * 0.25 if kind == "wave" else 0
            for k in (-1, 0, 1):
                a = k * spread * 0.6 + wig
                c.move_to(14, k * 4); c.line_to(14 + math.cos(a) * 16, k * 4 + math.sin(a) * 16); c.stroke()
            c.move_to(6, -7 * sg); c.line_to(12, -18 * sg); c.stroke()
        elif kind == "point":
            c.arc(6, 0, 11, 0, 2 * math.pi); c.fill(); c.set_line_width(7.5); c.move_to(10, -3); c.line_to(32, -4); c.stroke()
        elif kind == "thumb":
            c.arc(6, 0, 11.5, 0, 2 * math.pi); c.fill()
            c.restore(); c.save(); c.translate(*pt); rgb(c, INK); c.set_line_width(8); c.move_to(0, -6); c.line_to(0, -26); c.stroke()
        elif kind == "grab":
            c.set_line_width(9); c.arc(10, 0, 11, -2.3, 2.3); c.stroke()
            c.arc(2, 0, 8, 0, 2 * math.pi); c.fill()
        c.restore()
        if prop == "phone":
            c.save(); c.translate(pt[0] + sg * 4, pt[1] - 14); c.rotate(-0.15 * sg)
            rounded(c, -12, -22, 24, 40, 6); rgb(c, (0.12, 0.12, 0.16)); c.fill()
            rounded(c, -9, -18, 18, 30, 3); rgb(c, (0.5, 0.8, 1.0)); c.fill(); c.restore()
        if prop == "cup":
            c.save(); c.translate(pt[0] + sg * 6, pt[1] - 16)
            c.move_to(-15, -24); c.line_to(15, -24); c.line_to(11, 24); c.line_to(-11, 24); c.close_path()
            rgb(c, (0.98, 0.95, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4.5); c.stroke()
            c.rectangle(-13, -4, 26, 14); rgb(c, (0.85, 0.45, 0.2)); c.fill()
            rounded(c, -18, -32, 36, 10, 4); rgb(c, (0.3, 0.2, 0.15)); c.fill(); c.restore()

    def head(self, c, hc, p, t):
        R = self.HR; view = p["view"]; f = p["face"]
        hv = p["hview"] or view
        c.save(); c.translate(*hc); c.rotate(math.radians(p["tilt"]) * (f if view == "side" else 1))
        c.translate(0, R); c.scale(1 - p["hsq"] * 0.45, 1 + p["hsq"]); c.translate(0, -R)
        if self.kind == "mia":
            # ponytail behind
            rgb(c, (0.3, 0.17, 0.1)); c.save(); c.translate(-f * 52 if hv == "side" else 0, 10)
            c.rotate(math.sin(t * 3) * 0.08); c.move_to(0, -10); c.curve_to(-f * 40, 10, -f * 30, 70, -f * 10, 80)
            c.curve_to(-f * 4, 60, f * 6, 20, 0, -10); c.fill(); c.restore()
        # head
        c.arc(0, 0, R, 0, 2 * math.pi); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(8.5); c.stroke()
        # subtle shading
        g = cairo.RadialGradient(-R * 0.35, -R * 0.4, R * 0.2, 0, 0, R)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.75, 0.72, 0.8, 0.18)
        c.arc(0, 0, R - 4, 0, 2 * math.pi); c.set_source(g); c.fill()
        if hv == "back":
            pass
        else:
            if hv == "side": fx = f * R * 0.22
            elif hv == "over": fx = f * R * 0.55
            else: fx = 0
            fx += p["hturn"] * R * 0.25
            self.face(c, fx, p, t, hv)
        if self.kind == "mia": self.beanie(c, p, t)
        if p["coffee"] > 0.01:
            cf = p["coffee"]
            COF = (0.55, 0.33, 0.16)
            for (bx, by_, br) in ((-26, -40, 17), (22, -50, 12), (36, -14, 10)):
                c.save(); c.translate(bx, by_); c.scale(1.3, 1); c.arc(0, 0, br * cf, 0, 2 * math.pi); c.restore()
                rgb(c, COF, 0.9); c.fill()
            for k in range(5):
                xx = -40 + k * 20; y0_ = -44 + (k % 2) * 10; L = (20 + k * 7) * cf + ((t * 35 + k * 13) % 22) * cf
                c.move_to(xx, y0_); c.line_to(xx, y0_ + L); rgb(c, COF, 0.9); c.set_line_width(8 - k % 2 * 2); c.stroke()
                c.arc(xx, y0_ + L + 3, 5.5, 0, 2 * math.pi); c.fill()
                rgb(c, (1, 1, 1), 0.5); c.arc(xx - 1.5, y0_ + L + 1, 1.8, 0, 2 * math.pi); c.fill()
        c.restore()
        if self.kind == "zig":
            c.save(); c.translate(hc[0], hc[1] - R + 4); c.rotate(math.radians(p["tilt"]) * 0.6 * (f if view == "side" else 1) + p["spin"])
            pop = back_out(seg(t, p["curl_t"], p["curl_t"] + 0.22), 2.6) if t >= p["curl_t"] else 1
            draw_curl(c, p["curl"], t, 0.25 + 0.75 * pop, f if view == "side" else 1, palm=p["palm"], knot=p["knot"], front=(view == "front"))
            c.restore()

    def face(self, c, fx, p, t, hv):
        f = p["face"]
        if self.kind == "rex":
            for dx in (-21, 21):
                if hv == "over" and dx * f < 0: continue
                rounded(c, fx + dx - 18, -16, 36, 26, 9); rgb(c, (0.06, 0.06, 0.08)); c.fill()
                rgb(c, WHITE, 0.55); c.set_line_width(3); c.move_to(fx + dx - 10, -10); c.line_to(fx + dx - 3, -2); c.stroke()
            c.set_line_width(5); rgb(c, INK); c.move_to(fx - 4, -6); c.line_to(fx + 4, -6); c.stroke()
            m = p["mouth"]; mx = fx; my = 26; c.set_line_width(6)
            if m == "smug":
                c.move_to(mx - 14, my + 2); c.curve_to(mx - 4, my + 8, mx + 8, my + 6, mx + 17 * f, my - 7); c.stroke()
            elif m == "o":
                c.arc(mx, my + 3, 7, 0, 2 * math.pi); c.fill()
            else:
                c.arc(mx, my - 12, 15, math.radians(25), math.radians(155)); c.stroke()
            # cap
            c.arc(0, -18, self.HR - 6, math.pi, 2 * math.pi); c.close_path()
            rgb(c, (0.15, 0.4, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6.5); c.stroke()
            c.move_to(f * 12, -20); c.curve_to(f * 50, -26, f * 80, -18, f * 92, -10); c.line_to(f * 50, -12); c.close_path()
            rgb(c, (0.15, 0.4, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5.5); c.stroke()
            return
        eyes = p["eyes"]; lid = p["lid"]
        if p["blink"] and eyes in ("open", "smug", "wide") and (t * 1.0 + 0.37 * (self.kind == "mia")) % 3.4 < 0.11:
            eyes = "closed"
        sep = 19 if hv != "over" else 14
        ey = -4 if self.kind != "mia" else 4
        for i, dx in enumerate((-sep, sep)):
            if hv == "over" and dx * f < 0: continue
            ex = fx + dx
            e = eyes
            if e == "wink": e = "happy" if dx * f > 0 else "open"
            if e == "squeeze": e = "closed" if dx < 0 else "open"
            if e == "happy":
                c.set_line_width(6.5); rgb(c, INK); c.arc(ex, ey + 6, 11, math.pi * 1.12, math.pi * 1.88); c.stroke(); continue
            if e == "closed":
                c.set_line_width(6); rgb(c, INK); c.arc(ex, ey - 2, 11, math.pi * 0.15, math.pi * 0.85); c.stroke(); continue
            if e == "dizzy":
                c.set_line_width(4.5); rgb(c, INK); c.new_path()
                for k in range(26):
                    a = k * 0.5 + t * 8; r = 1 + k * 0.42; c.line_to(ex + math.cos(a) * r, ey + math.sin(a) * r)
                c.stroke(); continue
            if e == "heart":
                hs = 1.0 + 0.12 * math.sin(t * 12)
                c.save(); c.translate(ex, ey); c.scale(hs * p["esc"], hs * p["esc"])
                c.move_to(0, 14); c.curve_to(-26, -4, -14, -26, 0, -11); c.curve_to(14, -26, 26, -4, 0, 14); c.close_path()
                rgb(c, (1.0, 0.25, 0.4)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3.5); c.stroke(); c.restore(); continue
            rw, rh = 15, 19.5
            if e == "wide": rw, rh = 16, 21
            rw *= p["esc"]; rh *= p["esc"]
            if e == "tiny": rw, rh = 13, 16
            # sclera
            c.save(); c.translate(ex, ey); c.scale(rw, rh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
            # pupil
            pr = 8.2 if e != "tiny" else 3.5
            if e == "wide": pr = 6
            if p["esc"] > 1.15: pr = max(3.5, pr / p["esc"] ** 1.5)
            px = ex + clamp(p["look"] * f if hv in ("side", "over") else p["look"], -1, 1) * (rw - pr - 2) + (f * 2 if hv == "side" else 0)
            py = ey + clamp(p["lookY"], -1, 1) * (rh - pr - 2)
            if eyes == "twitch" and dx < 0: py += math.sin(t * 50) * 2
            c.arc(px, py, pr, 0, 2 * math.pi); rgb(c, INK); c.fill()
            if pr > 4: rgb(c, WHITE); c.arc(px + 2.5, py - 3, 2.4, 0, 2 * math.pi); c.fill()
            # lids
            L = lid
            if e == "smug": L = max(L, 0.42)
            if eyes == "twitch" and dx < 0: L = max(L, 0.3 + 0.3 * abs(math.sin(t * 45)))
            if L > 0.02:
                c.save(); c.translate(ex, ey); c.scale(rw, rh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.save(); c.clip()
                yl = ey - rh + 2 * rh * L
                c.rectangle(ex - rw - 2, ey - rh - 2, 2 * rw + 4, yl - (ey - rh) + 2); rgb(c, WHITE); c.fill()
                c.restore()
                c.move_to(ex - rw, yl); c.line_to(ex + rw, yl); rgb(c, INK); c.set_line_width(5); c.stroke()
            if self.kind == "mia":
                c.set_line_width(3.5); rgb(c, INK)
                c.move_to(ex + rw * 0.5 * (1 if dx > 0 else -1), ey - rh * 0.8); c.line_to(ex + rw * 1.0 * (1 if dx > 0 else -1), ey - rh * 1.2); c.stroke()
        # brows
        by = (-34 if self.kind != "mia" else -24) - p["browY"] * 8
        for dx, b in ((-sep, p["brow"] + p["browL"]), (sep, p["brow"] + p["browR"])):
            if hv == "over" and dx * f < 0: continue
            ex = fx + dx; inner = 1 if dx < 0 else -1
            xi, xo = ex + inner * 11, ex - inner * 11
            c.move_to(xo, by - b * 2); c.line_to(xi, by + b * 7)
            rgb(c, INK); c.set_line_width(6.5); c.stroke()
        # blush
        if p["blush"] > 0.01 or self.kind == "mia":
            a = max(p["blush"], 0.35 if self.kind == "mia" else 0)
            rgb(c, (1, 0.45, 0.5), 0.55 * a)
            for dx in (-34, 34):
                if hv == "over" and dx * f < 0: continue
                c.save(); c.translate(fx + dx, 14); c.scale(1.3, 0.8); c.arc(0, 0, 9, 0, 2 * math.pi); c.restore(); c.fill()
        # mouth
        m = p["mouth"]; my = 26; mx = fx if hv != "over" else fx + f * 6
        rgb(c, INK); c.set_line_width(6)
        if m == "smile":
            c.arc(mx, my - 12, 15, math.radians(25), math.radians(155)); c.stroke()
        elif m == "big":
            c.move_to(mx - 20, my - 4); c.curve_to(mx - 14, my + 22, mx + 14, my + 22, mx + 20, my - 4); c.close_path(); c.fill()
            c.save(); c.move_to(mx - 20, my - 4); c.curve_to(mx - 14, my + 22, mx + 14, my + 22, mx + 20, my - 4); c.close_path(); c.clip()
            c.arc(mx, my + 20, 11, 0, 2 * math.pi); rgb(c, (1, 0.45, 0.5)); c.fill(); c.restore()
        elif m == "smug":
            c.move_to(mx - 14, my + 2); c.curve_to(mx - 4, my + 8, mx + 8, my + 6, mx + 17 * (f if hv != "front" else 1), my - 7); c.stroke()
        elif m == "grin":
            rounded(c, mx - 24, my - 8, 48, 20, 7); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4.5); c.stroke()
            c.set_line_width(3); c.move_to(mx - 23, my + 2); c.line_to(mx + 23, my + 2); c.stroke()
            for k in (-12, 0, 12): c.move_to(mx + k, my - 7); c.line_to(mx + k, my + 11); c.stroke()
        elif m == "gape":
            mo = 0.5 + p["mopen"]
            c.save(); c.translate(mx, my + 4 * mo); c.scale(16 + 5 * mo, 9 + 15 * mo)
            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); rgb(c, (0.25, 0.05, 0.08)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            c.save(); c.translate(mx, my + 4 * mo + (6 + 12 * mo)); c.scale(10, 6); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); rgb(c, (1, 0.45, 0.5)); c.fill()
        elif m == "o":
            r = 6 + p["mopen"] * 6
            c.save(); c.translate(mx, my + 3); c.scale(1, 1.25); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.fill()
        elif m == "whistle":
            c.arc(mx + f * 4, my + 2, 5, 0, 2 * math.pi); c.set_line_width(4); c.stroke()
        elif m == "wavy":
            c.move_to(mx - 18, my + 2)
            for k in range(1, 7): c.line_to(mx - 18 + k * 6, my + 2 + (4 if k % 2 else -4))
            c.stroke()
        elif m == "flat":
            c.move_to(mx - 12, my + 3); c.line_to(mx + 12, my + 3); c.stroke()
        elif m == "frown":
            c.arc(mx, my + 18, 14, math.radians(205), math.radians(335)); c.stroke()
        elif m == "squish":
            c.move_to(mx - 26, my + 4); c.curve_to(mx - 10, my - 6, mx + 10, my + 12, mx + 26, my + 2); c.stroke()
        if p.get("toast"):
            c.save(); c.translate(mx + (f * 22 if hv == "side" else 0), my + 8); c.rotate(0.15 * (f if hv == "side" else 1))
            rounded(c, -18, -14, 36, 30, 8); rgb(c, (0.92, 0.66, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
            rounded(c, -12, -8, 24, 18, 4); rgb(c, (1, 0.9, 0.65)); c.fill(); c.restore()
        if p.get("brush"):
            c.save(); c.translate(mx + (f * 10 if hv == "side" else 0), my + 4)
            c.rectangle(0, -4, 60 * (f if hv == "side" else 1), 8); rgb(c, (0.3, 0.6, 1)); c.fill()
            c.rectangle(0, -4, 12 * (f if hv == "side" else 1), 8); rgb(c, WHITE); c.fill(); c.restore()
        # sweat
        if p["sweat"] > 0.01:
            for k, (sx, sy) in enumerate(((44, -40), (52, -10))):
                yy = sy + ((t * 60 + k * 23) % 30)
                drop(c, f * sx if hv == "side" else sx, yy, 7, p["sweat"])

    def beanie(self, c, p, t):
        R = self.HR
        c.arc(0, -26, R - 6, math.pi, 2 * math.pi); c.close_path()
        rgb(c, YEL); c.fill_preserve(); rgb(c, INK); c.set_line_width(6.5); c.stroke()
        rounded(c, -R + 4, -42, 2 * R - 8, 17, 8); rgb(c, (0.95, 0.6, 0.06)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.save(); c.translate(math.sin(t * 2.5) * 2, -R - 24)
        if p["pom"] == "heart":
            k = 1.25 + 0.08 * math.sin(t * 9); c.scale(k, k)
            c.move_to(0, 16); c.curve_to(-30, -6, -16, -32, 0, -14); c.curve_to(16, -32, 30, -6, 0, 16); c.close_path()
            rgb(c, (1.0, 0.3, 0.45)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        else:
            c.arc(0, 0, 17, 0, 2 * math.pi); rgb(c, (1, 0.93, 0.62)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.restore()

def drop(c, x, y, r, a=1.0):
    c.move_to(x, y - r * 1.9); c.curve_to(x + r, y - r * 0.5, x + r, y + r, x, y + r)
    c.curve_to(x - r, y + r, x - r, y - r * 0.5, x, y - r * 1.9)
    c.set_source_rgba(0.45, 0.75, 1.0, a); c.fill_preserve(); c.set_source_rgba(0.1, 0.25, 0.5, 0.6 * a); c.set_line_width(2); c.stroke()

def draw_curl(c, kind, t, pop, f, palm=0.0, knot=0.0, front=False):
    c.save(); c.scale(pop, pop); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if palm > 0.02:
        pm = smooth(palm)
        ex = 16 if front else f * 22
        def pth():
            c.move_to(0, 4)
            c.curve_to(0, lerp(-30, -34, pm), lerp(f * 30, ex + f * 6, pm), lerp(-55, -40, pm), lerp(f * 30, ex, pm), lerp(-48, 30, pm))
            c.curve_to(lerp(f * 46, ex, pm), lerp(-46, 46, pm), lerp(f * 40, ex, pm), lerp(-30, 52, pm), lerp(f * 30, ex, pm), lerp(-28, 58, pm))
        for w_, col in ((17, INK), (9, ORANGE)):
            pth(); rgb(c, col); c.set_line_width(w_); c.stroke()
        if pm > 0.55:
            k = smooth((pm - 0.55) / 0.45)
            c.save(); c.translate(ex - 8, 62); c.rotate(-0.12); c.scale(0.4 + 0.6 * k, 0.4 + 0.6 * k)
            c.move_to(-46, -16); c.curve_to(-46, -30, 40, -30, 44, -14); c.line_to(44, 6)
            for j in range(4):
                x0 = 44 - j * 22; c.curve_to(x0, 22, x0 - 20, 22, x0 - 22, 6)
            c.close_path(); rgb(c, ORANGE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
            c.restore()
        c.restore(); return
    if knot > 0.02:
        def pth():
            c.move_to(0, 4); c.line_to(0, -14)
            for k_ in range(26):
                a = k_ * 0.75 + t * 6; r = 10 + 6 * math.sin(k_ * 0.9)
                c.line_to(math.cos(a) * r * knot, -38 + math.sin(a) * r * knot - k_ * 0.6)
        for w_, col in ((15, INK), (8, ORANGE)):
            pth(); rgb(c, col); c.set_line_width(w_); c.stroke()
        c.restore(); return
    def dual(path_fn):
        for w_, col in ((17, INK), (9, ORANGE)):
            path_fn(); rgb(c, col); c.set_line_width(w_); c.stroke()
    if kind == "spiral":
        sw = math.sin(t * 2.2) * 4
        def pth():
            c.move_to(0, 4); c.curve_to(-4, -26, f * 10 + sw, -52, f * 30 + sw, -50)
            c.curve_to(f * 46 + sw, -48, f * 44 + sw, -28, f * 30 + sw, -28)
            c.curve_to(f * 20 + sw, -28, f * 20 + sw, -40, f * 28 + sw, -40)
        dual(pth)
    elif kind == "heart":
        c.translate(0, -34); k = 1 + 0.08 * math.sin(t * 9); c.scale(k, k)
        c.move_to(0, 18); c.curve_to(-34, -6, -18, -36, 0, -16); c.curve_to(18, -36, 34, -6, 0, 18); c.close_path()
        rgb(c, (1.0, 0.3, 0.45)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        rgb(c, WHITE, 0.7); c.arc(-10, -12, 4, 0, 2 * math.pi); c.fill()
    elif kind == "excl":
        for w_, col in ((21, INK), (13, ORANGE)):
            rgb(c, col); c.set_line_width(w_); c.move_to(0, -34); c.line_to(0, -84); c.stroke()
        rgb(c, INK); c.arc(0, -12, 11, 0, 2 * math.pi); c.fill(); rgb(c, ORANGE); c.arc(0, -12, 6.5, 0, 2 * math.pi); c.fill()
    elif kind == "question":
        def pth():
            c.move_to(0, 2); c.line_to(0, -18); c.curve_to(0, -30, 24, -34, 22, -52); c.curve_to(20, -70, -14, -72, -16, -54)
        dual(pth)
    elif kind == "droop":
        def pth(): c.move_to(0, 4); c.curve_to(f * 4, -18, f * 30, -26, f * 44, 4)
        dual(pth)
    elif kind == "droop2":
        def pth(): c.move_to(0, 4); c.curve_to(f * 2, -10, f * 18, -12, f * 26, 24)
        dual(pth)
    elif kind == "droop3":
        def pth(): c.move_to(0, 4); c.curve_to(f * 2, -2, f * 10, 6, f * 12, 36)
        dual(pth)
    elif kind == "zigzag":
        def pth():
            c.move_to(0, 4)
            for k in range(1, 6): c.line_to((10 if k % 2 else -10), -k * 13)
        dual(pth)
    c.restore()
