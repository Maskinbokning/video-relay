"""ZIG character rig + helpers (pycairo). All sizes at scale 1.0; characters drawn with scale s."""
import cairo, math, random

INK = (0.10, 0.10, 0.12)
ORANGE = (1.0, 0.45, 0.10)
WHITE = (1, 1, 1)

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(t): t = clamp(t); return t * t * (3 - 2 * t)
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def ease_in(t): t = clamp(t); return t ** 3
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= b else 0.0)
def back_out(t, k=1.7):
    t = clamp(t) - 1
    return t * t * ((k + 1) * t + k) + 1

def rgb(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)

# ---------- pose interpolation ----------
NUM_KEYS = ["x", "lean", "tilt", "bob", "aLs", "aLe", "aRs", "aRe", "lLh", "lLk", "lRh", "lRk",
            "brow", "flame", "look", "squash"]

def pose_at(keys, t):
    """keys: list of (time, dict). numeric fields eased, others step."""
    keys = sorted(keys, key=lambda k: k[0])
    out = {}
    # step fields
    for tk, d in keys:
        if tk <= t:
            for k, v in d.items():
                if k not in NUM_KEYS: out[k] = v
    for k in NUM_KEYS:
        pts = [(tk, d[k]) for tk, d in keys if k in d]
        if not pts: continue
        if t <= pts[0][0]: out[k] = pts[0][1]; continue
        if t >= pts[-1][0]: out[k] = pts[-1][1]; continue
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                out[k] = lerp(v0, v1, smooth((t - t0) / (t1 - t0))); break
    return out

DEFAULT = dict(x=0, lean=0, tilt=0, bob=0, aLs=8, aLe=4, aRs=-8, aRe=-4, lLh=4, lLk=0, lRh=-4, lRk=0,
               brow=0, flame=0, look=0, squash=0, eyes="open", mouth="smile", curl="spiral",
               curl_t=-9, face=1, prop_r=None, prop_l=None)

def walk_legs(p, phase, amp=26):
    s = math.sin(phase)
    p["lLh"] = amp * s; p["lRh"] = -amp * s
    p["lLk"] = -max(0, -math.cos(phase)) * 38 + (0 if s > 0 else 0)
    p["lRk"] = -max(0, math.cos(phase)) * 38
    p["aLs"] = -amp * 0.8 * s; p["aRs"] = amp * 0.8 * s
    p["aLe"] = 14; p["aRe"] = 14
    p["bob"] = -abs(math.cos(phase)) * 7
    return p

# ---------- drawing ----------
class Char:
    def __init__(self, kind, s=1.35):
        self.kind = kind; self.s = s
        self.HR = 62; self.TORSO = 150; self.UA = 80; self.FA = 74; self.TH = 96; self.SH = 94

    def dirv(self, ang, f):
        a = math.radians(ang)
        return (math.sin(a) * f, math.cos(a))

    def limb(self, p0, a1, a2, l1, l2, f):
        d1 = self.dirv(a1, f); j = (p0[0] + d1[0] * l1, p0[1] + d1[1] * l1)
        d2 = self.dirv(a1 + a2, f); e = (j[0] + d2[0] * l2, j[1] + d2[1] * l2)
        return j, e

    def draw(self, ctx, P, floor_y, t=0.0):
        p = dict(DEFAULT); p.update(P)
        s = self.s; f = p["face"]
        ctx.save()
        ctx.translate(p["x"], floor_y)
        sq = p["squash"]; fl = p.get("flat", 0)
        ctx.scale(s * (1 + sq * 0.5) * (1 - fl * 0.55), s * (1 - sq) * (1 + fl * 0.06))
        # legs -> compute hip so lowest foot touches floor
        hip0 = (0, 0)
        _, fL = self.limb(hip0, p["lLh"], p["lLk"], self.TH, self.SH, f)
        _, fR = self.limb(hip0, p["lRh"], p["lRk"], self.TH, self.SH, f)
        hip_y = -max(fL[1], fR[1]) - 10 + p["bob"]
        hip = (0, hip_y)
        lean = math.radians(p["lean"])
        neck = (hip[0] + math.sin(lean) * f * self.TORSO, hip[1] - math.cos(lean) * self.TORSO)
        sh = (hip[0] + math.sin(lean) * f * self.TORSO * 0.9, hip[1] - math.cos(lean) * self.TORSO * 0.9)
        legs = {}
        for side in "LR":
            k, e = self.limb(hip, p["l%sh" % side], p["l%sk" % side], self.TH, self.SH, f)
            legs[side] = (k, e)
        arms = {}
        for side in "LR":
            j, e = self.limb(sh, p["a%ss" % side] + p["lean"] * 0.3, p["a%se" % side], self.UA, self.FA, f)
            arms[side] = (j, e)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        W = 13
        def line(pts, w=W, col=INK):
            rgb(ctx, col); ctx.set_line_width(w)
            ctx.move_to(*pts[0])
            for q in pts[1:]: ctx.line_to(*q)
            ctx.stroke()
        def shoe(pt, back):
            ctx.save(); ctx.translate(pt[0] + f * 9, pt[1] + 3)
            ctx.scale(1, 0.55)
            ctx.arc(0, 0, 19, 0, 2 * math.pi); ctx.restore()
            col = ORANGE if self.kind == "zig" else ((1.0, 0.78, 0.1) if self.kind == "mia" else ((0.35, 0.36, 0.4) if self.kind != "rex2" else (0.8, 0.15, 0.2)))
            rgb(ctx, col); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
        # back limbs (R is back)
        line([hip, legs["R"][0], legs["R"][1]]); shoe(legs["R"][1], True)
        line([sh, arms["R"][0], arms["R"][1]])
        self.hand(ctx, arms["R"][1], p.get("prop_r"), f, t)
        # torso
        line([hip, neck], W + 1)
        if self.kind == "barista":
            ctx.save()
            ax, ay = (hip[0] + neck[0]) / 2, (hip[1] + neck[1]) / 2
            ctx.translate(ax, ay); ctx.rotate(lean * f)
            ctx.move_to(-16, -60); ctx.line_to(16, -60); ctx.line_to(34, 95); ctx.line_to(-34, 95); ctx.close_path()
            rgb(ctx, (0.18, 0.55, 0.38)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
        line([hip, legs["L"][0], legs["L"][1]]); shoe(legs["L"][1], False)
        # head
        hd = self.HR * 0.95
        hc = (neck[0] + math.sin(lean) * f * hd, neck[1] - math.cos(lean) * hd)
        self.head(ctx, hc, p, f, t)
        line([sh, arms["L"][0], arms["L"][1]])
        self.hand(ctx, arms["L"][1], p.get("prop_l"), f, t, front=True, thumb=p.get("thumb", False))
        ctx.restore()
        # return world positions useful for effects
        def W2(q): return (p["x"] + q[0] * s * (1 + sq * 0.5) * (1 - fl * 0.55), floor_y + q[1] * s * (1 - sq))
        return dict(head=W2(hc), handL=W2(arms["L"][1]), handR=W2(arms["R"][1]),
                    curl=W2((hc[0], hc[1] - self.HR)), hip=W2(hip))

    def hand(self, ctx, pt, prop, f, t, front=False, thumb=False):
        rgb(ctx, INK); ctx.arc(pt[0], pt[1], 10, 0, 2 * math.pi); ctx.fill()
        if thumb:
            ctx.set_line_width(9); ctx.move_to(pt[0], pt[1]); ctx.line_to(pt[0], pt[1] - 22); ctx.stroke()
        if prop == "phone":
            ctx.save(); ctx.translate(pt[0], pt[1] - 8)
            rounded(ctx, -11, -24, 22, 40, 5); rgb(ctx, (0.15, 0.15, 0.2)); ctx.fill()
            rounded(ctx, -8, -20, 16, 28, 3); rgb(ctx, (0.45, 0.75, 1.0)); ctx.fill()
            ctx.restore()
        if prop == "finger":
            ctx.set_line_width(8); rgb(ctx, INK); ctx.move_to(pt[0], pt[1]); ctx.line_to(pt[0], pt[1] - 26); ctx.stroke()
        if prop == "cup" or prop == "bigcup":
            big = prop == "bigcup"
            ctx.save(); ctx.translate(pt[0] + f * 6, pt[1] - 14)
            h = 62 if big else 48; w = 36 if big else 30
            ctx.move_to(-w / 2, -h / 2); ctx.line_to(w / 2, -h / 2); ctx.line_to(w / 2 - 5, h / 2); ctx.line_to(-w / 2 + 5, h / 2); ctx.close_path()
            rgb(ctx, (0.98, 0.96, 0.92)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            ctx.rectangle(-w / 2 + 2, -6, w - 4, 16); rgb(ctx, (0.55, 0.33, 0.2)); ctx.fill()
            rounded(ctx, -w / 2 - 3, -h / 2 - 10, w + 6, 11, 4); rgb(ctx, (0.3, 0.2, 0.15)); ctx.fill()
            ctx.restore()

    def head(self, ctx, c, p, f, t):
        R = self.HR
        ctx.save(); ctx.translate(*c); ctx.rotate(math.radians(p["tilt"]) * f)
        # bun behind head
        if self.kind == "barista":
            rgb(ctx, (0.35, 0.2, 0.12)); ctx.arc(-f * 30, -R + 4, 24, 0, 2 * math.pi); ctx.fill()
        # head
        ctx.arc(0, 0, R, 0, 2 * math.pi)
        rgb(ctx, WHITE); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(9); ctx.stroke()
        fx = f * R * 0.2 + p["look"] * f * 6
        wet = p.get("wet", 0)
        # eyes
        eyes = p["eyes"]
        if self.kind in ("rex", "rex2") and eyes not in ("x",):
            # sunglasses
            for dx in (-21, 21):
                rounded(ctx, fx + dx - 17, -10, 34, 22, 8); rgb(ctx, (0.08, 0.08, 0.1)); ctx.fill()
            ctx.set_line_width(5); rgb(ctx, INK); ctx.move_to(fx - 4, -2); ctx.line_to(fx + 4, -2); ctx.stroke()
            rgb(ctx, (1, 1, 1), 0.5); ctx.set_line_width(3)
            for dx in (-21, 21):
                ctx.move_to(fx + dx - 9, -5); ctx.line_to(fx + dx - 3, 3); ctx.stroke()
        else:
            for i, dx in enumerate((-20, 20)):
                ex, ey = fx + dx, -8
                e = eyes
                if e == "wink" : e = "happy" if (dx * f > 0) else "open"
                if e == "twitch": e = "open"
                if e == "dizzy":
                    ctx.set_line_width(5); rgb(ctx, INK); ctx.new_path()
                    for k in range(28):
                        a = k * 0.5 + t * 8; r = 1 + k * 0.45
                        ctx.line_to(ex + math.cos(a) * r, ey + math.sin(a) * r)
                    ctx.stroke(); continue
                if e == "happy":
                    ctx.set_line_width(7); rgb(ctx, INK)
                    ctx.arc(ex, ey + 6, 11, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
                else:
                    h = 25; w = 15
                    if e == "wide": h, w = 30, 19
                    if e == "blink": h = 3
                    if eyes == "twitch" and dx * f < 0:
                        h = 25 * (0.35 + 0.65 * abs(math.sin(t * 40)))
                    ctx.save(); ctx.translate(ex, ey); ctx.scale(w / 2, h / 2)
                    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
                    rgb(ctx, INK); ctx.fill()
                    if h > 8:
                        rgb(ctx, WHITE); ctx.arc(ex + 3, ey - h * 0.2, 3.6, 0, 2 * math.pi); ctx.fill()
            # brows
            b = p["brow"]
            if abs(b) > 0.05 or eyes in ("wide",):
                ctx.set_line_width(6); rgb(ctx, INK)
                for dx in (-20, 20):
                    inner = 1 if dx * f > 0 else -1
                    ctx.move_to(fx + dx - 11, -36 - (b * 7 if dx < 0 else -b * 7) * 0)
                    y_in = -36 + b * 8; y_out = -38 - b * 3
                    x_in = fx + dx - 11 * (1 if dx > 0 else -1)
                    x_out = fx + dx + 11 * (1 if dx > 0 else -1)
                    ctx.move_to(x_out, y_out); ctx.line_to(x_in, y_in); ctx.stroke()
        # mouth
        m = p["mouth"]; my = 26; rgb(ctx, INK); ctx.set_line_width(6)
        if m == "smile":
            ctx.arc(fx, my - 12, 15, math.radians(25), math.radians(155)); ctx.stroke()
        elif m == "bigsmile":
            ctx.move_to(fx - 20, my - 4); ctx.curve_to(fx - 14, my + 20, fx + 14, my + 20, fx + 20, my - 4); ctx.close_path()
            ctx.fill()
        elif m == "forced":  # tight grin with teeth
            rounded(ctx, fx - 25, my - 8, 50, 20, 7)
            rgb(ctx, WHITE); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            ctx.set_line_width(3)
            ctx.move_to(fx - 24, my + 2); ctx.line_to(fx + 24, my + 2); ctx.stroke()
            for k in (-12, 0, 12):
                ctx.move_to(fx + k, my - 7); ctx.line_to(fx + k, my + 11); ctx.stroke()
        elif m == "o":
            ctx.arc(fx, my + 2, 8, 0, 2 * math.pi); ctx.fill()
        elif m == "smirk":
            ctx.move_to(fx - 12, my + 2); ctx.curve_to(fx - 2, my + 8, fx + 8, my + 4, fx + 16, my - 6); ctx.stroke()
        elif m == "talk":
            o = abs(math.sin(t * 16)) * 10 + 2
            ctx.save(); ctx.translate(fx, my + 2); ctx.scale(12, o / 2 + 1); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        elif m == "sad":
            ctx.arc(fx, my + 18, 14, math.radians(205), math.radians(335)); ctx.stroke()
        elif m == "flat":
            ctx.move_to(fx - 12, my + 2); ctx.line_to(fx + 12, my + 2); ctx.stroke()
        if self.kind == "mia":
            # lashes
            if eyes in ("open", "wide"):
                ctx.set_line_width(4); rgb(ctx, INK)
                for dx in (-20, 20):
                    ex = fx + dx; ctx.move_to(ex + 6, -22); ctx.line_to(ex + 12, -30); ctx.stroke()
            # blush
            rgb(ctx, (1, 0.5, 0.55), 0.45)
            for dx in (-34, 34): ctx.arc(fx + dx, 14, 9, 0, 2 * math.pi); ctx.fill()
            # beanie
            ctx.arc(0, -14, R - 2, math.pi, 2 * math.pi); ctx.close_path()
            rgb(ctx, (1.0, 0.78, 0.1)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(7); ctx.stroke()
            rounded(ctx, -R + 2, -26, 2 * R - 4, 18, 8); rgb(ctx, (0.95, 0.62, 0.05)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            pop = p.get("pom", "ball"); ctx.save(); ctx.translate(0, -R - 14)
            if pop == "heart":
                k = 1.25 + 0.08 * math.sin(t * 9); ctx.scale(k, k)
                ctx.move_to(0, 16); ctx.curve_to(-30, -6, -16, -32, 0, -14); ctx.curve_to(16, -32, 30, -6, 0, 16); ctx.close_path()
                rgb(ctx, (1.0, 0.3, 0.45)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            else:
                ctx.arc(0, 0, 17, 0, 2 * math.pi); rgb(ctx, (1, 0.92, 0.6)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
        # cap
        if self.kind in ("rex", "rex2"):
            col = (0.15, 0.4, 0.85) if self.kind == "rex" else (0.85, 0.15, 0.2)
            droop = p.get("capdroop", 0)
            ctx.save(); ctx.rotate(math.radians(droop * 18) * f)
            ctx.arc(0, -16, R - 4, math.pi, 2 * math.pi); ctx.close_path()
            rgb(ctx, col); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(f * 10, -18); ctx.curve_to(f * 50, -24 + droop * 10, f * 80, -16 + droop * 18, f * 92, -8 + droop * 30)
            ctx.line_to(f * 50, -10); ctx.close_path()
            rgb(ctx, col); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(6); ctx.stroke()
            ctx.restore()
        # water drops on wet char
        if wet > 0:
            rnd = random.Random(7)
            for i in range(9):
                ang = rnd.uniform(0.2, 2.9); rr = R * rnd.uniform(0.7, 1.05)
                dx, dy = math.cos(ang) * rr, math.sin(ang) * rr * 0.9 + ((t * 120 + i * 37) % 60) * wet
                drop(ctx, dx, dy, 7, wet)
        ctx.restore()
        # curl (drawn in world-ish head frame, not rotated with tilt for stability)
        if self.kind == "zig":
            ctx.save(); ctx.translate(c[0], c[1] - R + 4)
            ctx.rotate(math.radians(p["tilt"]) * f * 0.6)
            pop = back_out(seg(t, p["curl_t"], p["curl_t"] + 0.22), 2.6) if t >= p["curl_t"] else 1
            pop = 0.25 + 0.75 * pop
            draw_curl(ctx, p["curl"], p["flame"], t, pop, f)
            ctx.restore()

def rounded(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def drop(ctx, x, y, r, a=1.0):
    ctx.move_to(x, y - r * 1.9); ctx.curve_to(x + r, y - r * 0.5, x + r, y + r, x, y + r)
    ctx.curve_to(x - r, y + r, x - r, y - r * 0.5, x, y - r * 1.9)
    ctx.set_source_rgba(0.35, 0.65, 1.0, 0.9 * a); ctx.fill()

def flame_path(ctx, h, w, t, seed):
    fl = lambda k: math.sin(t * (11 + seed) + k * 1.7 + seed) * 0.08 + math.sin(t * (17 + seed * 2) + k) * 0.05
    tipx = w * 0.35 * math.sin(t * 6 + seed) * 0.6
    ctx.move_to(0, 0)
    ctx.curve_to(w * (0.9 + fl(1)), -h * 0.05, w * (0.75 + fl(2)), -h * 0.55, tipx, -h * (1 + fl(3)))
    ctx.curve_to(-w * (0.7 + fl(4)), -h * 0.55, -w * (0.95 + fl(5)), -h * 0.05, 0, 0)
    ctx.close_path()

def draw_curl(ctx, kind, flame, t, pop, f):
    ctx.save(); ctx.scale(pop, pop)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "flame" or flame > 0.01:
        sz = max(flame, 0.15)
        h = 70 * sz; w = 30 * (0.5 + 0.5 * sz)
        ctx.save(); ctx.translate(0, 6)
        flame_path(ctx, h * 1.08, w * 1.1, t, 0.3); rgb(ctx, INK); ctx.set_line_width(7); ctx.stroke()
        flame_path(ctx, h, w, t, 0.3); rgb(ctx, (1.0, 0.38, 0.08)); ctx.fill()
        flame_path(ctx, h * 0.68, w * 0.62, t, 1.3); rgb(ctx, (1.0, 0.7, 0.12)); ctx.fill()
        flame_path(ctx, h * 0.36, w * 0.32, t, 2.1); rgb(ctx, (1.0, 0.95, 0.6)); ctx.fill()
        ctx.restore()
    elif kind == "spiral":
        sway = math.sin(t * 2.2) * 4
        ctx.move_to(0, 4); ctx.curve_to(-4, -26, f * 10 + sway, -52, f * 30 + sway, -50)
        ctx.curve_to(f * 46 + sway, -48, f * 44 + sway, -28, f * 30 + sway, -28)
        ctx.curve_to(f * 20 + sway, -28, f * 20 + sway, -40, f * 28 + sway, -40)
        rgb(ctx, INK); ctx.set_line_width(17); ctx.stroke_preserve()
        rgb(ctx, ORANGE); ctx.set_line_width(9); ctx.stroke()
    elif kind == "heart":
        ctx.translate(0, -34); s = 1 + 0.08 * math.sin(t * 9)
        ctx.scale(s, s)
        ctx.move_to(0, 18); ctx.curve_to(-34, -6, -18, -36, 0, -16); ctx.curve_to(18, -36, 34, -6, 0, 18); ctx.close_path()
        rgb(ctx, (1.0, 0.3, 0.45)); ctx.fill_preserve(); rgb(ctx, INK); ctx.set_line_width(6); ctx.stroke()
        rgb(ctx, (1, 1, 1), 0.7); ctx.arc(-10, -12, 4, 0, 2 * math.pi); ctx.fill()
    elif kind == "excl":
        for w_, c_ in ((17, INK), (9, ORANGE)):
            ctx.set_line_width(w_ + 4); rgb(ctx, c_); ctx.move_to(0, -34); ctx.line_to(0, -84); ctx.stroke()
            ctx.arc(0, -12, w_ / 2 + 3, 0, 2 * math.pi); ctx.fill()
    elif kind == "question":
        ctx.move_to(0, 2); ctx.line_to(0, -18); ctx.curve_to(0, -30, 24, -34, 22, -52); ctx.curve_to(20, -70, -14, -72, -16, -54)
        for w_, c_ in ((17, INK), (9, ORANGE)):
            rgb(ctx, c_); ctx.set_line_width(w_); ctx.stroke_preserve()
        ctx.new_path()
    elif kind == "droop":
        ctx.move_to(0, 4); ctx.curve_to(f * 4, -18, f * 30, -26, f * 44, 4)
        for w_, c_ in ((17, INK), (9, ORANGE)):
            rgb(ctx, c_); ctx.set_line_width(w_); ctx.stroke_preserve()
        ctx.new_path()
    ctx.restore()
