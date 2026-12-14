#!/usr/bin/env python3
"""TRUETT face v2 — premium 2D portrait construction (front / 3-4 / profile)."""
import cairo, math, random

INK = (0.13, 0.075, 0.06)
SKIN = (0.53, 0.33, 0.22); SKIN_MID = (0.45, 0.27, 0.18); SKIN_SH = (0.34, 0.19, 0.13); SKIN_HI = (0.70, 0.48, 0.34)
RIM = (0.45, 0.78, 0.85)
HAIR = (0.075, 0.055, 0.05); HAIR_TX = (0.20, 0.14, 0.11)
BEARD = (0.10, 0.07, 0.06); BEARD_TX = (0.24, 0.17, 0.13)
LIP_U = (0.36, 0.19, 0.16); LIP_L = (0.45, 0.25, 0.20); LIP_HI = (0.62, 0.40, 0.33)
SCLERA = (0.93, 0.89, 0.84); IRIS = (0.30, 0.16, 0.08); IRIS_L = (0.50, 0.30, 0.14)
MOUTH = (0.16, 0.05, 0.05); TEETH = (0.95, 0.92, 0.86)
R0 = 74.0

def clamp(x, a=-1.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t

def smooth(ctx, pts, closed=True):
    n = len(pts); ctx.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        ctx.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                     p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed: ctx.close_path()

def stroke_line(c, pts, w, col=INK, a=1.0, curve=True):
    c.new_path()
    if curve and len(pts) > 2: smooth(c, pts, False)
    else:
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    c.set_source_rgba(*col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def taper(c, pts, w0, w1, col=INK, a=1.0):
    """variable-width stroke (brush feel)"""
    n = len(pts)
    for i in range(n - 1):
        w = lerp(w0, w1, i / max(1, n - 2))
        c.new_path(); c.move_to(*pts[i]); c.line_to(*pts[i + 1])
        c.set_source_rgba(*col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def sample(pts, n=24):
    """catmull-rom sample an open polyline into n points"""
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(len(pts) - 1, i + 2)]
        for k in range(n // (len(pts) - 1)):
            t = k / (n // (len(pts) - 1)); t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    out.append(pts[-1]); return out

# ---------------- texture
_rnd = random.Random(11)
def noise_tex(size=256, seed=3, dots=5000, col=(0, 0, 0), amax=0.10):
    rr = random.Random(seed)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s)
    for _ in range(dots):
        x, y, r = rr.random() * size, rr.random() * size, rr.uniform(0.4, 2.2)
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(*col, rr.uniform(0.02, amax)); c.fill()
    return s
SKIN_TEX_D = noise_tex(256, 3, 5000, (0.2, 0.08, 0.04), 0.10)
SKIN_TEX_L = noise_tex(256, 7, 2500, (1, 0.85, 0.7), 0.07)

# ---------------- expressions
BASE = dict(bl=(0, 0), br=(0, 0), lid=0.22, sq=0.0, look=(0, 0), cl=0, cr=-2.5, open=0.0, mw=1.0, teeth=0, round=False, grit=False, nose=0.0)
EX = {
    "neutral":  dict(),
    "signature": dict(br=(-8, -0.12), bl=(1, 0.10), lid=0.34, look=(0.2, 0), cl=1, cr=-8, sq=0.15),
    "serious":  dict(bl=(3, 0.30), br=(3, 0.30), lid=0.38, cl=2, cr=1.5, sq=0.1),
    "laugh":    dict(bl=(-7, -0.2), br=(-8, -0.2), lid=0.1, sq=0.85, cl=-9, cr=-10, open=0.85, mw=1.2, teeth=1),
    "anger":    dict(bl=(6, 0.55), br=(6, 0.55), lid=0.36, sq=0.25, cl=4, cr=4, open=0.32, mw=1.05, teeth=1, grit=True, nose=1.0),
    "sad":      dict(bl=(-4, -0.55), br=(-4, -0.55), lid=0.5, look=(-0.2, 0.6), cl=5, cr=5, mw=0.9),
    "surprise": dict(bl=(-14, -0.05), br=(-15, -0.05), lid=0.0, open=0.7, mw=0.75, round=True),
    "skeptic":  dict(bl=(5, 0.35), br=(-12, -0.05), lid=0.42, look=(0.6, 0), cl=1, cr=3, mw=0.85),
    "speak":    dict(bl=(-4, 0.15), br=(-5, 0.15), lid=0.25, cl=-1, cr=-3, open=0.42, teeth=1),
    "hurt":     dict(bl=(-2, -0.4), br=(-1, -0.35), lid=0.45, look=(0.3, 0.5), cl=3, cr=1, mw=0.92, sq=0.2),
}
def E(name):
    d = dict(BASE); d.update(EX.get(name, {})); return d

# ---------------- projection (front = phi 0, 3/4 = phi 0.62)
def Xm(u, phi, R=R0):
    th = math.asin(clamp(u / R)); return R * math.sin(min(th + phi, math.pi / 2))
def M(p, phi):
    if not phi: return p
    # depth push: points near the centre line come forward a bit (nose etc.)
    return (Xm(p[0], phi), p[1])
def vis(u, phi): return math.asin(clamp(u / R0)) + phi < math.pi / 2 - 0.08

# right-half skull profile for the FRONT view, crown -> chin (x>=0)
SKULL_R = [(0, -104), (40, -100), (63, -84), (72, -58), (74, -30), (74, -6), (71, 14), (67, 33), (61, 50), (49, 70), (31, 88), (15, 98), (0, 101)]

def head_outline(c, phi):
    if phi == 0:
        right = SKULL_R
        left = [(-x * (1.035 if y > 20 else 1.0), y) for x, y in reversed(SKULL_R[1:-1])]
        smooth(c, right + left)
    else:
        # 3/4 outline: back of skull on near side (screen-left), cheek/jaw on far side
        pts = [(4, -106), (46, -98), (70, -80), (80, -52), (81, -24), (79, 0), (76, 18), (70, 38), (62, 56), (52, 74), (40, 90), (24, 99),
               (8, 98), (-8, 90), (-22, 80), (-34, 72), (-50, 62), (-64, 40), (-76, 8), (-80, -30), (-72, -70), (-44, -98)]
        smooth(c, pts)

def head_clip(c, phi):
    c.new_path(); head_outline(c, phi); c.clip()

# ------------------------------------------------------------------ main draw
def face(c, x, y, sc=1.0, view="front", ex="neutral", t=0.0, rim=True):
    exd = E(ex) if isinstance(ex, str) else ex
    c.save(); c.translate(x, y); c.scale(sc, sc)
    if view == "side":
        _profile(c, exd, t, rim)
    else:
        _fq(c, 0.0 if view == "front" else 0.62, exd, t, rim)
    c.restore()

def _neck(c, phi):
    if phi == 0:
        pts = [(-46, 70), (-54, 140), (-170, 196), (-190, 230), (190, 230), (170, 196), (54, 140), (46, 70)]
    else:
        pts = [(-50, 60), (-64, 140), (-180, 200), (-196, 232), (170, 232), (150, 200), (44, 140), (38, 80)]
    c.new_path(); smooth(c, pts); c.set_source_rgb(*SKIN_MID); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    # throat shadow under jaw
    c.save(); c.new_path(); smooth(c, pts); c.clip()
    g = cairo.LinearGradient(0, 70, 0, 130); g.add_color_stop_rgba(0, *SKIN_SH, 0.95); g.add_color_stop_rgba(1, *SKIN_SH, 0)
    c.rectangle(-200, 60, 400, 80); c.set_source(g); c.fill()
    # sternocleidomastoid hints
    stroke_line(c, [(-26 if phi == 0 else -20, 100), (-8, 150), (4, 175)], 2, SKIN_SH, 0.8)
    stroke_line(c, [(26 if phi == 0 else 24, 100), (10, 150), (4, 175)], 2, SKIN_SH, 0.6)
    c.restore()

def _ear(c, phi):
    if phi == 0:
        for s in (-1, 1):
            c.new_path(); smooth(c, [(s * 70, -26), (s * 82, -30), (s * 86, -10), (s * 82, 14), (s * 74, 28), (s * 68, 18)])
            c.set_source_rgb(*(SKIN_MID if s > 0 else SKIN)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            stroke_line(c, [(s * 74, -20), (s * 80, -8), (s * 76, 10)], 2, SKIN_SH)
    else:
        ex_, ey = -38, -4
        c.new_path(); smooth(c, [(ex_ + 10, -30), (ex_ - 4, -36), (ex_ - 14, -18), (ex_ - 14, 8), (ex_ - 4, 30), (ex_ + 8, 24), (ex_ + 8, -10)])
        c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        stroke_line(c, [(ex_ + 2, -26), (ex_ - 7, -14), (ex_ - 6, 6), (ex_ + 1, 20)], 2.2, SKIN_SH)
        stroke_line(c, [(ex_ + 2, -10), (ex_ - 1, 2), (ex_ + 3, 10)], 1.8, SKIN_SH)

def _fq(c, phi, ex, t, rim):
    # back-to-front: neck, ears, head base, shading, hair, beard, features, line
    _neck(c, phi)
    if phi == 0: _ear(c, phi)
    # head base
    c.new_path(); head_outline(c, phi); c.set_source_rgb(*SKIN); c.fill()
    c.save(); head_clip(c, phi)
    # key light from upper-left: broad gradient
    g = cairo.LinearGradient(-90, -60, 90, 80)
    g.add_color_stop_rgba(0, *SKIN_HI, 0.55); g.add_color_stop_rgba(0.45, *SKIN, 0); g.add_color_stop_rgba(1, *SKIN_SH, 0.65)
    c.paint() if False else None
    c.rectangle(-200, -200, 400, 400); c.set_source(g); c.fill()
    # cel shadow plane on the shadow side (screen-right), shaped by cheekbone & temple
    cx = Xm(0, phi) if phi else 0
    shadow = [(M((22, -104), phi)), M((58, -80), phi), M((60, -40), phi), M((46, -20), phi), M((52, 4), phi), M((58, 24), phi),
              M((40, 52), phi), M((30, 100), phi), (200, 200), (200, -200)]
    c.new_path(); smooth(c, shadow[:-2] , False); c.line_to(200, 200); c.line_to(200, -200); c.close_path()
    c.set_source_rgba(*SKIN_SH, 0.55); c.fill()
    # cheekbone hollow (under the zygomatic) both sides, softer on lit side
    for s, a in ((-1, 0.18), (1, 0.32)):
        if phi and s < 0 and not vis(-40, phi): continue
        pts = [M((s * 66, 6), phi), M((s * 50, 22), phi), M((s * 40, 36), phi), M((s * 54, 30), phi), M((s * 68, 18), phi)]
        c.new_path(); smooth(c, pts); c.set_source_rgba(*SKIN_SH, a); c.fill()
    # brow ridge shadow (eyes sit deep)
    for s in (-1, 1):
        u = s * 31
        if phi and not vis(u + s * 14, phi) and s > 0: pass
        pts = [M((u - s * 18, -26), phi), M((u, -32), phi), M((u + s * 18, -26), phi), M((u + s * 14, -18), phi), M((u, -22), phi), M((u - s * 14, -18), phi)]
        c.new_path(); smooth(c, pts); c.set_source_rgba(*SKIN_SH, 0.45 if s > 0 else 0.3); c.fill()
    # forehead + cheekbone highlights (lit side)
    for p, r, a in (((-28, -66), 26, 0.30), ((-48, 0), 14, 0.28), ((-4, 8), 6, 0.0)):
        q = M(p, phi); gg = cairo.RadialGradient(q[0], q[1], 0, q[0], q[1], r)
        gg.add_color_stop_rgba(0, *SKIN_HI, a); gg.add_color_stop_rgba(1, *SKIN_HI, 0)
        c.arc(q[0], q[1], r, 0, 6.3); c.set_source(gg); c.fill()
    # skin texture
    c.set_source_surface(SKIN_TEX_D, -128, -128); c.paint_with_alpha(0.9)
    c.set_source_surface(SKIN_TEX_L, -128, -128); c.paint_with_alpha(0.7)
    c.restore()

    # ---------- hair (line-up)
    _hair(c, phi)
    # ---------- beard
    _beard(c, phi, ex)
    if phi: _ear(c, phi)
    # ---------- features
    for s in (-1, 1):
        _eye(c, phi, s, ex)
        _brow(c, phi, s, ex)
    _nose(c, phi, ex)
    c.save(); head_clip(c, phi); _mouth(c, phi, ex); c.restore()
    # imperfections: mole under his right eye (screen-left), faint forehead line
    q = M((-42, 6), phi); c.arc(q[0], q[1], 1.8, 0, 6.3); c.set_source_rgba(*INK, 0.75); c.fill()
    stroke_line(c, [M((-18, -54), phi), M((0, -55), phi), M((16, -54), phi)], 1.1, SKIN_SH, 0.25)
    # ---------- outline with weight variation
    c.new_path(); head_outline(c, phi); c.set_source_rgb(*INK); c.set_line_width(3.6); c.stroke()
    # rim light (cool): thin crescent on the shadow-side edge, below the hairline
    if rim:
        c.save(); head_clip(c, phi)
        c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        head_outline(c, phi); c.save(); c.translate(-6 if phi == 0 else -4, 1.5); head_outline(c, phi); c.restore()
        g = cairo.LinearGradient(0, -50, 0, 90)
        g.add_color_stop_rgba(0, *RIM, 0.0); g.add_color_stop_rgba(0.2, *RIM, 0.55); g.add_color_stop_rgba(0.75, *RIM, 0.45); g.add_color_stop_rgba(1, *RIM, 0.0)
        c.set_source(g); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.restore()

def _hair(c, phi):
    # hair mass: inside a slightly grown skull, above hairline
    hl = [(80, -26), (66, -36), (62, -54), (52, -63), (28, -66), (0, -67), (-28, -66), (-52, -63), (-62, -54), (-66, -36), (-80, -26)]
    hlm = [M(p, phi) for p in hl]
    if phi:
        hlm = [M(p, phi) for p in hl if p[0] < 70 and p[0] > -60] + [(-22, -42), (-20, -8), (-27, -8), (-30, -38), (-56, -36), (-60, 34), (-72, 52), (-95, 52)]
        hlm = [(92, -30)] + hlm
    region = hlm + [(-120, 60), (-120, -200), (120, -200), (120, -30)]
    c.save()
    c.new_path(); c.save(); c.translate(0, -6); c.scale(1.07, 1.06); head_outline(c, phi); c.restore(); c.clip()
    c.new_path(); c.move_to(*region[0]); [c.line_to(*p) for p in region[1:]]; c.close_path()
    c.set_source_rgb(*HAIR); c.fill_preserve(); c.save(); c.clip()
    rr = random.Random(5)
    for _ in range(900):   # coil texture
        x, y = rr.uniform(-100, 100), rr.uniform(-120, 0)
        c.arc(x, y, rr.uniform(0.6, 1.6), 0, 6.3); c.set_source_rgba(*HAIR_TX, rr.uniform(0.2, 0.6)); c.fill()
    # sheen on top-left
    g = cairo.RadialGradient(-30, -100, 0, -30, -100, 60); g.add_color_stop_rgba(0, 0.4, 0.3, 0.25, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.arc(-30, -100, 60, 0, 6.3); c.set_source(g); c.fill()
    c.restore(); c.restore()
    # crisp line-up edge
    edge = [M(p, phi) for p in hl if (p[0] < 70 or not phi)]
    c.new_path(); c.move_to(*edge[0]); [c.line_to(*p) for p in edge[1:]]
    c.set_source_rgba(*INK, 0.9); c.set_line_width(2.2); c.stroke()
    # shaved part on his right (screen-left)
    a, b = M((-24, -104), phi), M((-42, -72), phi)
    stroke_line(c, [a, b], 3, SKIN_MID, 1.0, False)
    # outline of hair top
    c.save(); c.new_path(); c.move_to(*region[0]); [c.line_to(*p) for p in region[1:]]; c.close_path(); c.clip()
    c.new_path(); c.save(); c.translate(0, -6); c.scale(1.07, 1.06); head_outline(c, phi); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()

def _beard(c, phi, ex):
    outer = [(-74, -8), (-72, 14), (-67, 34), (-62, 52), (-50, 72), (-32, 90), (-15, 100), (0, 103), (15, 100), (31, 88), (49, 70), (61, 50), (67, 33), (71, 14), (73, -8)]
    cheek_r = [(66, -6), (58, 14), (44, 34), (34, 46)]
    must = [(30, 50), (20, 42), (8, 41), (0, 43), (-8, 41), (-20, 42), (-30, 50)]
    cheek_l = [(-34, 46), (-44, 34), (-58, 14), (-66, -6)]
    pts = [M(p, phi) for p in outer + cheek_r + must + cheek_l]
    c.save(); head_clip(c, phi)
    c.new_path(); smooth(c, pts); c.set_source_rgb(*BEARD); c.fill_preserve(); c.clip()
    rr = random.Random(9)
    for _ in range(1400):   # short hair strokes
        x, y = rr.uniform(-80, 80), rr.uniform(-10, 104)
        a = rr.uniform(1.2, 1.9) + (0.25 if x > 0 else -0.25)
        L = rr.uniform(2, 5)
        c.move_to(x, y); c.line_to(x + math.cos(a) * L, y + math.sin(a) * L)
        c.set_source_rgba(*BEARD_TX, rr.uniform(0.15, 0.5)); c.set_line_width(0.9); c.stroke()
    # light on lit side of beard
    g = cairo.LinearGradient(-80, 0, 40, 0); g.add_color_stop_rgba(0, 0.35, 0.25, 0.2, 0.25); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(-100, -20, 200, 140); c.set_source(g); c.fill()
    c.restore()
    # crisp cheek line
    for seg_ in (cheek_r, cheek_l):
        stroke_line(c, [M(p, phi) for p in seg_], 1.6, INK, 0.8)
    # sideburn join
    for s in (-1, 1):
        if phi and s > 0 and not vis(70, phi): continue
        q = [M((s * 64, -40), phi), M((s * 74, -40), phi), M((s * 74, -6), phi), M((s * 66, -6), phi)]
        c.new_path(); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.set_source_rgb(*HAIR); c.fill()

def _eye(c, phi, s, ex):
    u = s * 31; ey = -14
    inner, outer = u - s * 15, u + s * 16
    if phi and s > 0 and not vis(outer, phi): outer_p = (R0 * 0.99, ey - 1)
    else: outer_p = M((outer, ey - 2), phi)
    inner_p = M((inner, ey + 1), phi)
    xl, xr = min(inner_p[0], outer_p[0]), max(inner_p[0], outer_p[0])
    w2 = (xr - xl) / 2; cx = (xl + xr) / 2
    if w2 < 3: return
    lid = ex["lid"]; sq = ex["sq"]
    top = ey - 10; bot = ey + 6
    # almond (slightly hooded: peak shifted inward)
    def almond(cc):
        cc.move_to(xl, ey + (1 if s < 0 else -1))
        k = 0.30 if s < 0 else 0.5
        cc.curve_to(xl + w2 * 0.5, top - 1, xr - w2 * 0.6, top, xr, ey - 1)
        cc.curve_to(xr - w2 * 0.4, bot + 1, xl + w2 * 0.4, bot + 1, xl, ey + (1 if s < 0 else -1))
        cc.close_path()
    c.save(); c.new_path(); almond(c); c.clip()
    c.set_source_rgb(*SCLERA); c.paint()
    lx, ly = ex["look"]
    ix = (Xm(u + lx * 8, phi) if phi else u + lx * 8); iy = ey - 1 + ly * 4
    sx = max(0.5, w2 / 16)
    c.save(); c.translate(ix, iy); c.scale(sx, 1)
    g = cairo.RadialGradient(0, 0, 2, 0, 0, 9.5); g.add_color_stop_rgb(0, *IRIS_L); g.add_color_stop_rgb(1, *IRIS)
    c.arc(0, 0, 9.5, 0, 6.3); c.set_source(g); c.fill()
    c.arc(0, 0, 4.4, 0, 6.3); c.set_source_rgb(0.03, 0.02, 0.02); c.fill()
    c.arc(-3, -3.5, 2.4, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(3.2, 3, 1.0, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    c.restore()
    # upper lid shadow on eyeball
    g = cairo.LinearGradient(0, top, 0, top + 8); g.add_color_stop_rgba(0, 0.2, 0.1, 0.08, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(xl - 5, top - 5, w2 * 2 + 10, 14); c.set_source(g); c.fill()
    # eyelid closure
    ly0 = top + (bot - top) * lid
    c.new_path(); c.move_to(xl - 4, top - 10); c.line_to(xr + 4, top - 10); c.line_to(xr + 4, ly0 + 1)
    c.curve_to(cx + w2 * 0.3, ly0 - 1, cx - w2 * 0.3, ly0 - 1, xl - 4, ly0 + 1); c.close_path()
    c.set_source_rgb(*SKIN_MID); c.fill()
    if sq > 0:
        lb = bot - (bot - top) * sq * 0.75
        c.new_path(); c.move_to(xl - 4, bot + 8); c.line_to(xr + 4, bot + 8); c.line_to(xr + 4, lb + 2)
        c.curve_to(cx + w2 * 0.3, lb - 3, cx - w2 * 0.3, lb - 3, xl - 4, lb + 2); c.close_path()
        c.set_source_rgb(*SKIN_MID); c.fill()
    c.restore()
    # heavy upper lid line (thicker toward outer corner) — no feminine flick
    yl = max(ly0, top + 1)
    pts = sample([(xl, ey + (1 if s < 0 else -1)), (xl + w2 * 0.6, yl - 0.5), (xr - w2 * 0.5, yl), (xr, ey - 1)], 12)
    if s > 0: taper(c, pts, 2.2, 4.4)
    else: taper(c, list(reversed(pts)), 2.2, 4.4)
    # lid crease (hooded)
    cr = [(cx - w2 * 0.8, top - 4), (cx, top - 7), (cx + w2 * 0.8, top - 4)]
    stroke_line(c, cr, 1.6, SKIN_SH, 0.9)
    # lower lid + under-eye bag
    lb = bot - (bot - top) * sq * 0.75
    stroke_line(c, [(cx - w2 * 0.7, lb + 0.5), (cx, lb + 2), (cx + w2 * 0.8, lb)], 1.5, SKIN_SH, 0.9)
    stroke_line(c, [(cx - w2 * 0.5, lb + 7), (cx + w2 * 0.1, lb + 8.5), (cx + w2 * 0.6, lb + 6)], 1.0, SKIN_SH, 0.28)

def _brow(c, phi, s, ex):
    dy, ang = ex["br"] if s > 0 else ex["bl"]
    u = s * 31; by = -34 + dy
    p_in = (u - s * 19, by + 3 + ang * 12); p_pk = (u + s * 2, by - 5 - ang * 2); p_out = (u + s * 25, by + 2 - ang * 5)
    if phi and s > 0 and not vis(p_out[0], phi): p_out = (R0 - 6, p_out[1])
    top = [M(p_in, phi), M(p_pk, phi), M(p_out, phi)]
    th = [9.5, 7.5, 3.5]
    bot = [M((p[0], p[1] + w), phi) for p, w in zip([p_in, p_pk, p_out], th)]
    if phi and s > 0 and p_out[0] == R0 - 6: top[2] = (R0 - 6, p_out[1]); bot[2] = (R0 - 6, p_out[1] + 3.5)
    c.new_path(); smooth(c, top + list(reversed(bot))); c.set_source_rgb(*HAIR); c.fill()
    # brow hairs
    rr = random.Random(int(s * 7 + 20))
    for i in range(26):
        k = i / 25
        a = (lerp(top[0][0], top[2][0], k), lerp(top[0][1], top[2][1], k) + 3)
        c.move_to(*a); c.line_to(a[0] + s * 5, a[1] - 3 - rr.random() * 2)
        c.set_source_rgba(*HAIR_TX, 0.6); c.set_line_width(0.8); c.stroke()
    if s > 0:   # scar splits his LEFT brow
        sc = M((u + s * 8, by - 2 - ang * 3), phi)
        c.new_path(); c.move_to(sc[0] - 3, sc[1] - 10); c.line_to(sc[0] + 3, sc[1] + 12)
        c.set_source_rgb(*SKIN); c.set_line_width(3.6); c.stroke()
        stroke_line(c, [(sc[0] - 4, sc[1] - 13), (sc[0] + 4, sc[1] + 14)], 1.4, SKIN_HI, 0.9, False)

def _nose(c, phi, ex):
    fl = ex.get("nose", 0) * 2.5
    if phi == 0:
        # bridge shadow (shadow side)
        c.new_path(); smooth(c, [(6, -20), (10, 0), (14, 18), (8, 22), (5, 4)]); c.set_source_rgba(*SKIN_SH, 0.55); c.fill()
        # alae + tip
        for s in (-1, 1):
            c.new_path(); smooth(c, [(s * 10, 22), (s * (21 + fl), 22), (s * (25 + fl), 31), (s * 18, 38), (s * 9, 36)])
            c.set_source_rgb(*(SKIN_MID if s > 0 else SKIN)); c.fill()
        c.new_path(); smooth(c, [(-10, 20), (0, 16), (10, 20), (11, 32), (0, 37), (-11, 32)]); c.set_source_rgb(*SKIN); c.fill()
        g = cairo.RadialGradient(-3, 24, 0, -3, 24, 9); g.add_color_stop_rgba(0, *SKIN_HI, 0.8); g.add_color_stop_rgba(1, *SKIN_HI, 0)
        c.arc(-3, 24, 9, 0, 6.3); c.set_source(g); c.fill()
        # nostrils (asymmetric)
        for s, w in ((-1, 5.6), (1, 6.4)):
            c.save(); c.translate(s * 10, 36); c.rotate(s * 0.25); c.scale(w, 2.6); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(0.12, 0.05, 0.04); c.fill()
        stroke_line(c, [(-22 - fl, 26), (-25 - fl, 32), (-18, 38), (-10, 38)], 2.4)
        stroke_line(c, [(22 + fl, 26), (25 + fl, 32), (18, 38), (10, 38)], 2.4)
        stroke_line(c, [(6, -6), (9, 10), (11, 20)], 1.4, SKIN_SH, 0.8)
    else:
        cx = Xm(0, phi); tip = (cx + 22, 26)
        c.new_path(); smooth(c, [(cx + 2, -22), (cx + 12, 0), tip, (cx + 18, 36), (cx + 2, 38), (cx - 6, 20), (cx - 4, -6)])
        c.set_source_rgb(*SKIN); c.fill()
        nw = M((-16, 30), phi)
        c.new_path(); smooth(c, [(nw[0] + 2, 20), (nw[0] - 8, 26), (nw[0] - 6, 36), (cx - 4, 40), (cx + 2, 32)]); c.set_source_rgb(*SKIN); c.fill()
        g = cairo.RadialGradient(cx + 14, 22, 0, cx + 14, 22, 9); g.add_color_stop_rgba(0, *SKIN_HI, 0.8); g.add_color_stop_rgba(1, *SKIN_HI, 0)
        c.arc(cx + 14, 22, 9, 0, 6.3); c.set_source(g); c.fill()
        stroke_line(c, [(cx + 4, -16), (cx + 14, 4), (cx + 22, 22), (cx + 18, 36), (cx + 6, 38)], 2.6)
        stroke_line(c, [(nw[0] + 2, 22), (nw[0] - 8, 28), (nw[0] - 4, 37), (cx - 4, 39)], 2.4)
        c.save(); c.translate(cx + 2, 36); c.scale(6, 2.4); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(0.12, 0.05, 0.04); c.fill()
        # cheek line beside nose
        stroke_line(c, [(nw[0] - 14, 10), (nw[0] - 16, 28), (nw[0] - 12, 44)], 1.4, SKIN_SH, 0.7)

def _mouth(c, phi, ex):
    my = 56; mw = 25 * ex["mw"]
    L = M((-mw, my + ex["cl"]), phi); R = M((mw, my + ex["cr"]), phi)
    C = M((0, my - 1 + (ex["cl"] + ex["cr"]) * 0.18), phi)
    op = ex["open"]; bot = my + op * 34
    # philtrum
    p1, p2 = M((-5, 42), phi), M((5, 42), phi)
    stroke_line(c, [p1, M((-6, 49), phi)], 1.3, SKIN_SH, 0.7, False); stroke_line(c, [p2, M((6, 49), phi)], 1.3, SKIN_SH, 0.7, False)
    upper = [L, M((-mw * 0.55, my - 6 + ex["cl"] * 0.4), phi), M((-7, my - 8), phi), M((0, my - 6), phi), M((7, my - 8), phi),
             M((mw * 0.55, my - 6 + ex["cr"] * 0.4), phi), R]
    if op > 0.02:
        Bc = M((0, bot), phi)
        def inside(cc):
            cc.move_to(*L); cc.curve_to(lerp(L[0], C[0], 0.5), C[1] + 1, lerp(C[0], R[0], 0.5), C[1] + 1, *R)
            if ex["round"]: cc.curve_to(R[0] + 2, bot, L[0] - 2, bot, *L)
            else: cc.curve_to(lerp(Bc[0], R[0], 0.55), bot, lerp(L[0], Bc[0], 0.45), bot, *L)
            cc.close_path()
        # lower lip under the opening
        c.new_path(); smooth(c, [L, M((-mw * 0.6, bot + 2), phi), M((0, bot + 11), phi), M((mw * 0.6, bot + 2), phi), R]); c.set_source_rgb(*LIP_L); c.fill()
        c.save(); c.new_path(); inside(c); c.clip_preserve(); c.set_source_rgb(*MOUTH); c.fill()
        if ex["teeth"]:
            c.rectangle(-100, C[1] - 2, 200, 9 if not ex["grit"] else 40); c.set_source_rgb(*TEETH); c.fill()
            if ex["grit"]:
                stroke_line(c, [(L[0], (C[1] + bot) / 2 + 1), (R[0], (C[1] + bot) / 2 + 1)], 1.4, (0.6, 0.55, 0.5), 1, False)
        if op > 0.4 and not ex["grit"]:
            c.save(); c.translate(Bc[0], bot); c.scale(mw * 0.7, 10); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(0.6, 0.25, 0.25); c.fill()
        c.restore()
        c.new_path(); inside(c); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    else:
        low = [L, M((-mw * 0.6, my + 7), phi), M((0, my + 12), phi), M((mw * 0.6, my + 7), phi), R, M((0, my + 1), phi)]
        c.new_path(); smooth(c, low); c.set_source_rgb(*LIP_L); c.fill()
        q = M((-4, my + 7), phi); g = cairo.RadialGradient(q[0], q[1], 0, q[0], q[1], 10); g.add_color_stop_rgba(0, *LIP_HI, 0.7); g.add_color_stop_rgba(1, *LIP_HI, 0)
        c.arc(q[0], q[1], 10, 0, 6.3); c.set_source(g); c.fill()
        stroke_line(c, [L, M((-mw * 0.45, my + ex["cl"] * 0.4 + 0.5), phi), C, M((mw * 0.45, my + ex["cr"] * 0.4 + 0.5), phi), R], 2.8)
        for P_, d in ((L, -1), (R, 1)):
            stroke_line(c, [P_, (P_[0] + d * 3, P_[1] - 2.5)], 2.0, INK, 1, False)
        # under-lip shadow
        stroke_line(c, [M((-10, my + 16), phi), M((0, my + 18), phi), M((10, my + 16), phi)], 2.2, BEARD, 0.8)
    c.new_path(); smooth(c, upper + [M((0, my - 0.5), phi)]); c.set_source_rgb(*LIP_U); c.fill()

def _profile(c, ex, t, rim):
    P = [(0, -106), (36, -98), (56, -78), (64, -52), (66, -34), (62, -22), (66, -12), (74, 4), (84, 22), (86, 30), (76, 36), (72, 44),
         (74, 50), (70, 56), (72, 64), (66, 72), (68, 84), (58, 98), (36, 100), (16, 92), (-2, 80), (-24, 74), (-52, 52), (-70, 16), (-78, -26), (-66, -70), (-38, -98)]
    # neck
    c.new_path(); smooth(c, [(-34, 50), (-56, 160), (-110, 205), (100, 205), (40, 150), (34, 80)]); c.set_source_rgb(*SKIN_MID); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.new_path(); smooth(c, P); c.set_source_rgb(*SKIN); c.fill()
    c.save(); c.new_path(); smooth(c, P); c.clip()
    g = cairo.LinearGradient(80, -60, -60, 60); g.add_color_stop_rgba(0, *SKIN_HI, 0.45); g.add_color_stop_rgba(0.5, *SKIN, 0); g.add_color_stop_rgba(1, *SKIN_SH, 0.6)
    c.rectangle(-200, -200, 400, 400); c.set_source(g); c.fill()
    c.set_source_surface(SKIN_TEX_D, -128, -128); c.paint_with_alpha(0.9)
    # hair
    hp = [(100, -120), (100, -64), (52, -64), (34, -56), (18, -44), (10, -26), (12, 0), (-4, 2), (-20, 20), (-40, 40), (-110, 50), (-110, -120)]
    c.new_path(); c.move_to(*hp[0]); [c.line_to(*p) for p in hp[1:]]; c.close_path(); c.set_source_rgb(*HAIR); c.fill()
    # beard
    bd = [(4, -26), (14, -26), (16, 4), (30, 18), (48, 30), (62, 38), (76, 40), (78, 46), (66, 48), (72, 60), (66, 70), (70, 84), (58, 100), (34, 102), (12, 92), (-8, 76), (-20, 56), (-6, 20)]
    c.new_path(); smooth(c, bd); c.set_source_rgb(*BEARD); c.fill_preserve(); c.save(); c.clip()
    rr = random.Random(4)
    for _ in range(900):
        x, y = rr.uniform(-20, 90), rr.uniform(-26, 104); a = rr.uniform(1.3, 1.9); L = rr.uniform(2, 5)
        c.move_to(x, y); c.line_to(x + math.cos(a) * L, y + math.sin(a) * L); c.set_source_rgba(*BEARD_TX, rr.uniform(0.15, 0.5)); c.set_line_width(0.9); c.stroke()
    c.restore()
    stroke_line(c, [(14, -24), (16, 4), (30, 18), (48, 30), (62, 38), (76, 40)], 1.6, INK, 0.8)
    c.restore()
    # ear
    ex_, ey = -18, -4
    c.new_path(); smooth(c, [(ex_ + 8, -30), (ex_ - 8, -34), (ex_ - 16, -14), (ex_ - 14, 12), (ex_ - 4, 28), (ex_ + 8, 20), (ex_ + 6, -6)])
    c.set_source_rgb(*SKIN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    stroke_line(c, [(ex_ + 1, -24), (ex_ - 8, -10), (ex_ - 6, 8), (ex_ + 1, 18)], 2, SKIN_SH)
    # eye (side)
    lid = ex["lid"]; ey2 = -14
    c.save(); c.new_path(); c.move_to(44, ey2); c.curve_to(48, ey2 - 9, 56, ey2 - 9, 60, ey2 - 3); c.curve_to(56, ey2 + 5, 48, ey2 + 5, 44, ey2); c.close_path(); c.clip()
    c.set_source_rgb(*SCLERA); c.paint()
    c.save(); c.translate(55 + ex["look"][0] * 2, ey2 - 2); c.scale(3.6, 7.5); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*IRIS); c.fill()
    c.rectangle(30, ey2 - 20, 40, 11 + 14 * lid); c.set_source_rgb(*SKIN_MID); c.fill()
    c.restore()
    taper(c, sample([(43, ey2), (50, ey2 - 7 + 14 * lid * 0.5), (60, ey2 - 3)], 8), 2.5, 4.2)
    # brow
    dy, ang = ex["bl"]; by = -34 + dy
    c.new_path(); smooth(c, [(34, by + 2), (50, by - 4 - ang * 3), (66, by + ang * 8), (64, by + 6 + ang * 8), (50, by + 4), (34, by + 8)]); c.set_source_rgb(*HAIR); c.fill()
    # nostril, mouth
    stroke_line(c, [(70, 26), (74, 32), (80, 32)], 2.2)
    stroke_line(c, [(72, 50 + ex["cl"] * 0.2), (64, 51), (58, 50 + ex["cl"] * 0.5)], 2.6)
    c.new_path(); smooth(c, P); c.set_source_rgb(*INK); c.set_line_width(3.6); c.stroke()
    if rim:
        stroke_line(c, [(-68, -60), (-76, -26), (-70, 10), (-54, 46)], 8, RIM, 0.18)
