#!/usr/bin/env python3
"""Original protagonist rig – premium flat 2D adult-animation style (design blueprint)."""
import cairo, math

OUT = (0.08, 0.055, 0.05); OW = 3.0
SKIN = (0.55, 0.36, 0.24); SKIN_SH = (0.44, 0.27, 0.18); SKIN_HI = (0.66, 0.46, 0.33)
HAIR = (0.07, 0.05, 0.05); BEARD = (0.11, 0.075, 0.065)
JACK = (0.22, 0.235, 0.20); JACK_SH = (0.15, 0.16, 0.14); JACK_RIB = (0.13, 0.14, 0.12)
BURG = (0.50, 0.09, 0.14); BURG_SH = (0.35, 0.05, 0.09)
SHIRT = (0.10, 0.10, 0.11); SHIRT_SH = (0.06, 0.06, 0.07)
PANTS = (0.25, 0.25, 0.26); PANTS_SH = (0.18, 0.18, 0.19)
SNEAK = (0.94, 0.92, 0.87); SNEAK_SH = (0.79, 0.77, 0.72); GUM = (0.67, 0.46, 0.26)
GOLD = (0.95, 0.76, 0.32); GOLD_SH = (0.72, 0.53, 0.17)
LIP = (0.42, 0.23, 0.18); LIP_D = (0.33, 0.17, 0.13)
SCLERA = (0.96, 0.94, 0.90); IRIS = (0.24, 0.13, 0.07)
MOUTH_IN = (0.20, 0.06, 0.06); TEETH = (0.97, 0.95, 0.90); TONGUE = (0.62, 0.25, 0.25)


def rot(p, a, c=(0, 0)):
    s, co = math.sin(a), math.cos(a)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * co - y * s, c[1] + x * s + y * co)


def fk(p, ang, L):
    a = math.radians(ang)
    return (p[0] + L * math.sin(a), p[1] + L * math.cos(a))


def lerp(a, b, t):
    return a + (b - a) * t


def smooth(ctx, pts, closed=True):
    n = len(pts)
    ctx.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)
    if closed:
        ctx.close_path()


def capsule(ctx, p1, p2, r1, r2):
    x1, y1 = p1; x2, y2 = p2
    L = math.hypot(x2 - x1, y2 - y1) or 1e-6
    a = math.atan2(y2 - y1, x2 - x1)
    s = max(-0.99, min(0.99, (r1 - r2) / L))
    b = math.acos(s)
    ctx.new_sub_path()
    ctx.arc(x1, y1, r1, a + b, a - b + 2 * math.pi)
    ctx.arc(x2, y2, r2, a - b, a + b)
    ctx.close_path()


def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def fill_shaded(ctx, fn, base, sh=None, off=(-7, -5)):
    ctx.save(); ctx.new_path(); fn(ctx)
    if sh:
        ctx.clip_preserve(); ctx.set_source_rgb(*sh); ctx.fill()
        ctx.translate(*off); fn(ctx); ctx.set_source_rgb(*base); ctx.fill()
    else:
        ctx.set_source_rgb(*base); ctx.fill()
    ctx.restore()


def group(ctx, parts, ow=OW):
    """parts: (fn, base, shadow, off). Outline union first, then shaded fills."""
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for pr in parts:
        ctx.new_path(); pr[0](ctx)
        ctx.set_source_rgb(*OUT); ctx.set_line_width(2 * ow); ctx.stroke()
    for pr in parts:
        fn, base = pr[0], pr[1]
        sh = pr[2] if len(pr) > 2 else None
        off = pr[3] if len(pr) > 3 else (-7, -5)
        fill_shaded(ctx, fn, base, sh, off)


def line(ctx, pts, w=2.2, col=OUT, curve=True):
    ctx.new_path()
    if curve and len(pts) > 2:
        smooth(ctx, pts, closed=False)
    else:
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
    ctx.set_source_rgb(*col); ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


# ---------------------------------------------------------------- expressions
EXPR = {
    "neutral":   dict(),
    "signature": dict(br=(-6, -0.10), bl=(1, 0.05), lid=0.30, look=(0.25, 0), cl=1, cr=-5, mw=17),
    "laugh":     dict(bl=(-6, -0.15), br=(-7, -0.15), lid=0.15, sq=0.75, cl=-7, cr=-7, open=0.95, mw=21, teeth=1),
    "anger":     dict(bl=(4, 0.40), br=(4, 0.40), lid=0.32, look=(0, 0.1), cl=3, cr=3, open=0.32, mw=18, teeth=1, grit=True),
    "sad":       dict(bl=(-3, -0.45), br=(-3, -0.45), lid=0.45, look=(-0.2, 0.6), cl=5, cr=5, mw=15),
    "surprise":  dict(bl=(-11, -0.05), br=(-12, -0.05), lid=0.0, eyesc=1.18, open=0.75, mw=11, round=True),
    "skeptic":   dict(bl=(4, 0.25), br=(-9, -0.05), lid=0.38, look=(0.55, 0), cl=0, cr=2, mw=14, press=True),
    "speak":     dict(bl=(-3, 0.12), br=(-4, 0.12), lid=0.20, look=(0, 0), cl=-1, cr=-3, open=0.45, mw=17, teeth=1),
    "think":     dict(bl=(-1, 0.0), br=(-6, -0.1), lid=0.30, look=(0.6, -0.6), cl=1, cr=-1, mw=12, press=True),
}
EBASE = dict(bl=(0, 0), br=(0, 0), lid=0.18, sq=0, look=(0, 0), cl=0, cr=0, open=0,
             mw=17, teeth=0, eyesc=1.0, round=False, press=False, grit=False)


def E(name):
    d = dict(EBASE); d.update(EXPR.get(name, {})); return d


# ---------------------------------------------------------------- head
R_HEAD = 53


def Xm(u, phi):
    th = math.asin(max(-1, min(1, u / R_HEAD)))
    a = min(th + phi, math.pi / 2)
    return R_HEAD * math.sin(a)


def M(p, phi):
    return (Xm(p[0], phi), p[1]) if phi else p


def vis(u, phi):
    return math.asin(max(-1, min(1, u / R_HEAD))) + phi < math.pi / 2 - 0.05


def path_head_front(ctx):
    ctx.move_to(0, -67)
    ctx.curve_to(30, -67, 53, -55, 54, -26)
    ctx.curve_to(55, -8, 53, 6, 50, 16)
    ctx.curve_to(47, 30, 42, 42, 33, 52)
    ctx.curve_to(24, 62, 12, 68, 0, 68)
    ctx.curve_to(-12, 68, -24, 62, -33, 52)
    ctx.curve_to(-42, 42, -47, 30, -50, 16)
    ctx.curve_to(-53, 6, -55, -8, -54, -26)
    ctx.curve_to(-53, -55, -30, -67, 0, -67)
    ctx.close_path()


def path_head_q(ctx):
    smooth(ctx, [(4, -68), (40, -60), (56, -30), (57, 2), (54, 26), (50, 44), (43, 58), (30, 67),
                 (12, 64), (-2, 54), (-18, 42), (-38, 34), (-52, 16), (-58, -14), (-50, -48), (-26, -66)])


def path_head_side(ctx):
    smooth(ctx, [(-2, -68), (26, -62), (42, -46), (49, -24), (51, -12), (47, -4), (52, 4), (60, 13),
                 (66, 19), (57, 25), (55, 30), (51, 35), (54, 41), (48, 48), (52, 58), (42, 67),
                 (20, 60), (0, 50), (-14, 40), (-36, 36), (-54, 14), (-58, -18), (-44, -52), (-24, -66)])


def head(ctx, c, view, ex, tilt=0.0, sc=1.0, neck=True):
    ctx.save(); ctx.translate(*c); ctx.rotate(math.radians(tilt)); ctx.scale(sc, sc)
    if view == "side":
        _head_side(ctx, ex)
    else:
        _head_fq(ctx, 0.0 if view == "front" else math.radians(40), ex)
    ctx.restore()


def _ear(ctx, x, y, w, h):
    ctx.new_sub_path(); ctx.save(); ctx.translate(x, y); ctx.scale(w, h)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def _head_fq(ctx, phi, ex):
    hp = path_head_front if phi == 0 else path_head_q
    # ears behind
    if phi == 0:
        ears = [lambda c: (_ear(c, -53, 2, 9, 17), _ear(c, 53, 2, 9, 17))]
    else:
        ears = [lambda c: _ear(c, -26, 4, 11, 18)]
    group(ctx, [(ears[0], SKIN, SKIN_SH, (3, -2))])
    group(ctx, [(hp, SKIN, SKIN_SH, (-9, -5))])
    if phi:  # inner ear detail on near ear
        line(ctx, [(-29, -6), (-23, 2), (-28, 12)], 1.8, SKIN_SH)
    # --- hair (clip to grown head)
    ctx.save()
    ctx.new_path(); ctx.translate(0, -6); ctx.scale(1.07, 1.06); hp(ctx); ctx.restore()
    ctx.save()
    ctx.new_path(); ctx.translate(0, -6); ctx.scale(1.07, 1.06); hp(ctx)
    ctx.identity_matrix() if False else None
    ctx.restore()
    hair_line = [(60, -14), (51, -16), (48, -30), (38, -40), (16, -43), (0, -43), (-16, -43), (-38, -40),
                 (-48, -30), (-51, -16), (-60, -14)]
    hl = [M(p, phi) for p in hair_line]
    if phi:
        hl = [p for p, q in zip(hl, hair_line) if q[0] < 50] + [(-30, -16), (-40, 14), (-56, 30)]
        hl = [(66, -14)] + hl
    pts = hl + [(-75, 40), (-80, -100), (80, -100), (80, -14)]

    def hairfn(c):
        poly(c, pts)

    ctx.save()
    ctx.new_path(); ctx.save(); ctx.translate(0, -5); ctx.scale(1.06, 1.06); hp(ctx); ctx.restore()
    ctx.clip()
    ctx.new_path(); hairfn(ctx)
    ctx.set_source_rgb(*HAIR); ctx.fill()
    # sheen
    ctx.new_path(); ctx.arc(-14 + (20 if phi else 0), -60, 18, math.pi * 1.1, math.pi * 1.6)
    ctx.set_source_rgba(1, 1, 1, 0.10); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # crisp outline of hair top
    ctx.save(); ctx.new_path(); ctx.translate(0, -5); ctx.scale(1.06, 1.06); hp(ctx); ctx.restore()
    ctx.save(); ctx.new_path(); poly(ctx, pts); ctx.clip()
    ctx.save(); ctx.translate(0, -5); ctx.scale(1.06, 1.06); hp(ctx); ctx.restore()
    ctx.set_source_rgb(*OUT); ctx.set_line_width(OW * 1.4); ctx.stroke(); ctx.restore()
    # shaved part (character's right, screen-left)
    a, b = M((-22, -66), phi), M((-34, -46), phi)
    line(ctx, [a, b], 2.4, SKIN_SH, curve=False)
    # hairline edge sharp line
    line(ctx, [p for p in hl if -60 < p[1] < -10 and p[0] < 62], 1.6, OUT)
    if phi:
        _ear_front_q(ctx)

    # --- beard
    outer = [(-52, 0), (-51, 16), (-47, 30), (-41, 42), (-33, 52), (-20, 62), (0, 69), (20, 62), (33, 52),
             (41, 42), (47, 30), (51, 16), (52, 0)]
    inner = [(47, 2), (44, 14), (35, 21), (24, 27), (15, 22), (5, 22), (0, 23), (-5, 22), (-15, 22),
             (-24, 27), (-35, 21), (-44, 14), (-47, 2)]
    bp = [M(p, phi) for p in outer + inner]
    ctx.save(); ctx.new_path(); hp(ctx); ctx.clip()
    ctx.new_path(); smooth(ctx, bp); ctx.set_source_rgb(*BEARD); ctx.fill()
    # beard texture edge (softer inner line)
    ctx.restore()
    line(ctx, [M(p, phi) for p in inner[:5]], 1.2, (0.05, 0.03, 0.03))
    line(ctx, [M(p, phi) for p in inner[-5:]], 1.2, (0.05, 0.03, 0.03))
    # sideburns
    for s in (-1, 1):
        if vis(s * 50, phi):
            q = [M((s * 46, -18), phi), M((s * 53, -18), phi), M((s * 53, 4), phi), M((s * 46, 4), phi)]
            ctx.new_path(); poly(ctx, q); ctx.set_source_rgb(*HAIR); ctx.fill()

    # --- eyes & brows
    for s in (-1, 1):
        u = s * 21
        if not vis(u + s * 10, phi) and phi:
            pass
        _eye(ctx, u, -4, phi, ex, s)
        _brow(ctx, u, phi, ex, s)
    # --- nose
    _nose_fq(ctx, phi)
    # --- mouth
    _mouth(ctx, phi, ex)
    # cheek line hint
    if ex["cl"] < -3 or ex["open"] > 0.6:
        for s in (-1, 1):
            if vis(s * 30, phi):
                line(ctx, [M((s * 27, 6), phi), M((s * 31, 14), phi), M((s * 29, 22), phi)], 1.6, SKIN_SH)


def _ear_front_q(ctx):
    pass


def _eye(ctx, u, ey, phi, ex, s):
    hw = 12.0; eh = 7.6 * ex["eyesc"]
    lx, ly = ex["look"]
    p_in = M((u - s * 11, ey + 1), phi); p_out = M((u + s * 12, ey - 1), phi)
    if phi and not vis(u + s * 12, phi):
        p_out = (R_HEAD - 1.5, ey - 1)
    xi, xo = p_in[0], p_out[0]
    xl, xr = min(xi, xo), max(xi, xo)
    cx = (xl + xr) / 2; w2 = (xr - xl) / 2
    if w2 < 2:
        return
    top = ey - eh * 1.25; bot = ey + eh * 0.95

    def almond(c):
        c.move_to(xl, ey + (1 if s < 0 else -1) * 0.5)
        c.curve_to(xl + w2 * 0.35, top, xr - w2 * 0.35, top, xr, ey)
        c.curve_to(xr - w2 * 0.4, bot, xl + w2 * 0.4, bot, xl, ey)
        c.close_path()

    ctx.save(); ctx.new_path(); almond(ctx); ctx.clip()
    ctx.set_source_rgb(*SCLERA); ctx.paint()
    ix = Xm(u + lx * 6, phi) if phi else u + lx * 6
    iy = ey + ly * 3 + 0.5
    sx = max(0.45, (w2 / 12.0))
    ctx.save(); ctx.translate(ix, iy); ctx.scale(sx, 1)
    ctx.new_path(); ctx.arc(0, 0, 6.6, 0, 2 * math.pi); ctx.set_source_rgb(*IRIS); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 3.3, 0, 2 * math.pi); ctx.set_source_rgb(0.03, 0.02, 0.02); ctx.fill()
    ctx.new_path(); ctx.arc(-2.2, -2.4, 1.7, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    # upper lid
    lid = ex["lid"]; ly0 = top + (bot - top) * lid
    ctx.new_path(); ctx.move_to(xl - 3, top - 8); ctx.line_to(xr + 3, top - 8); ctx.line_to(xr + 3, ly0 + 1)
    ctx.curve_to(cx + w2 * 0.3, ly0 - 1.5, cx - w2 * 0.3, ly0 - 1.5, xl - 3, ly0 + 1); ctx.close_path()
    ctx.set_source_rgb(*SKIN); ctx.fill()
    # lower lid squint
    sq = ex["sq"]
    if sq > 0:
        lb = bot - (bot - top) * sq * 0.8
        ctx.new_path(); ctx.move_to(xl - 3, bot + 6); ctx.line_to(xr + 3, bot + 6); ctx.line_to(xr + 3, lb + 2)
        ctx.curve_to(cx + w2 * 0.3, lb - 2.5, cx - w2 * 0.3, lb - 2.5, xl - 3, lb + 2); ctx.close_path()
        ctx.set_source_rgb(*SKIN); ctx.fill()
    ctx.restore()
    # lid line (thick) with outer flick
    yl = max(ly0, top + 2)
    ctx.new_path()
    ctx.move_to(xl - 0.5, ey)
    ctx.curve_to(xl + w2 * 0.35, min(top, yl - 0.5) + (yl - top) * 0.9 - 1, xr - w2 * 0.35, yl - 1, xr, ey - 1)
    ctx.set_source_rgb(*OUT); ctx.set_line_width(3.4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    fx = xr if s > 0 else xl
    if (s > 0 and xr == p_out[0]) or (s < 0):
        ox = p_out[0]
        line(ctx, [(ox, ey - 1), (ox + s * 3.5, ey - 3.5)], 2.6, OUT, curve=False)
    # lower lid hint
    line(ctx, [(cx - w2 * 0.5, bot + 1.5 - (bot - top) * sq * 0.8), (cx + w2 * 0.5, bot + 1.5 - (bot - top) * sq * 0.8)],
         1.3, SKIN_SH, curve=False)
    # fold above eye
    line(ctx, [(cx - w2 * 0.7, top - 3), (cx, top - 4.5), (cx + w2 * 0.7, top - 3)], 1.2, SKIN_SH)


def _brow(ctx, u, phi, ex, s):
    dy, ang = ex["br"] if s > 0 else ex["bl"]
    by = -19 + dy
    inner_u, outer_u = u - s * 11, u + s * 14
    pi_ = M((inner_u, by + ang * 10), phi)
    po_ = M((outer_u, by - 1 - ang * 4 + 2), phi)
    if phi and not vis(outer_u, phi):
        po_ = (R_HEAD - 2, po_[1])
    pm = M((u + s * 2, by - 3 - ang * 2), phi)
    ti, to = 7.0, 4.2
    pts = [(pi_[0], pi_[1] - ti / 2), (pm[0], pm[1] - 3.2), (po_[0], po_[1] - to / 2 + 1),
           (po_[0], po_[1] + to / 2), (pm[0], pm[1] + 3.4), (pi_[0], pi_[1] + ti / 2)]
    ctx.new_path(); smooth(ctx, pts); ctx.set_source_rgb(*HAIR); ctx.fill()
    if s > 0:  # scar splits character's LEFT brow
        sc = M((u + s * 5, by - 2 - ang * 3), phi)
        ctx.new_path(); ctx.move_to(sc[0] - 2.5, sc[1] - 7); ctx.line_to(sc[0] + 2.5, sc[1] + 7)
        ctx.set_source_rgb(*SKIN); ctx.set_line_width(3.0); ctx.stroke()
        line(ctx, [(sc[0] - 3.2, sc[1] - 9), (sc[0] + 3.2, sc[1] + 9)], 1.2, SKIN_HI, curve=False)


def _nose_fq(ctx, phi):
    if phi == 0:
        ctx.new_path(); smooth(ctx, [(3, -8), (7, 0), (10, 9), (6, 10), (4, 2)])
        ctx.set_source_rgb(*SKIN_SH); ctx.fill()
        line(ctx, [(-15, 15), (-8, 19), (0, 20.5), (8, 19), (15, 15)], 2.2)
        for s in (-1, 1):
            line(ctx, [(s * 10, 9), (s * 16, 11), (s * 15, 16)], 2.0)
            ctx.new_path(); ctx.save(); ctx.translate(s * 6.5, 17.5); ctx.scale(3.6, 2.0)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*OUT); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.translate(-1, 11); ctx.scale(4, 2.5); ctx.arc(0, 0, 1, 0, 6.3)
        ctx.restore(); ctx.set_source_rgb(*SKIN_HI); ctx.fill()
    else:
        cx = Xm(0, phi)
        tip = (cx + 13, 15)
        ctx.new_path(); smooth(ctx, [(cx + 2, -8), (cx + 8, 2), tip, (cx + 9, 21), (cx - 2, 18), (cx - 1, 4)])
        ctx.set_source_rgb(*SKIN); ctx.fill()
        line(ctx, [(cx + 3, -6), (cx + 9, 4), tip, (cx + 10, 21), (cx + 2, 20.5)], 2.2)
        nw = M((-13, 13), phi)
        line(ctx, [(nw[0] + 3, 8), (nw[0] - 2, 12), (nw[0], 17), (cx - 2, 20)], 2.0)
        ctx.new_path(); ctx.save(); ctx.translate(cx + 1, 18); ctx.scale(3.4, 1.8)
        ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*OUT); ctx.fill()
        ctx.new_path(); smooth(ctx, [(nw[0] + 2, -4), (nw[0] + 5, 6), (nw[0] + 1, 9), (nw[0] - 2, 2)])
        ctx.set_source_rgba(*SKIN_SH, 0.7); ctx.fill()


def _mouth(ctx, phi, ex):
    my = 34
    mw = ex["mw"] * (1.0 if not ex["round"] else 0.9)
    L = M((-mw, my + ex["cl"]), phi); R = M((mw, my + ex["cr"]), phi)
    C = M((0, my - 1 + (ex["cl"] + ex["cr"]) * 0.15), phi)
    op = ex["open"]
    bot = my + op * 26
    if ex["round"]:
        bot = my + op * 24
    # upper lip
    ul = [L, M((-mw * 0.5, my - 4 + ex["cl"] * 0.5), phi), M((0, my - 3.2), phi),
          M((mw * 0.5, my - 4 + ex["cr"] * 0.5), phi), R]
    if op > 0:
        Bc = M((0, bot), phi)
        def inside(c):
            c.move_to(*L)
            c.curve_to(lerp(L[0], C[0], 0.5), C[1] + 1, lerp(C[0], R[0], 0.5), C[1] + 1, *R)
            if ex["round"]:
                c.curve_to(R[0] + 2, bot, L[0] - 2, bot, *L)
            else:
                c.curve_to(lerp(Bc[0], R[0], 0.55), bot, lerp(L[0], Bc[0], 0.45), bot, *L)
            c.close_path()
        # lower lip under the opening
        ctx.new_path(); smooth(ctx, [L, M((-mw * 0.6, bot + 1), phi), M((0, bot + 7), phi),
                                     M((mw * 0.6, bot + 1), phi), R])
        ctx.set_source_rgb(*LIP); ctx.fill()
        ctx.save(); ctx.new_path(); inside(ctx); ctx.clip_preserve()
        ctx.set_source_rgb(*MOUTH_IN); ctx.fill()
        if ex["teeth"]:
            ctx.new_path(); ctx.rectangle(-80, C[1] - 2, 200, 7 if not ex["grit"] else 30)
            ctx.set_source_rgb(*TEETH); ctx.fill()
            if ex["grit"]:
                line(ctx, [(L[0], (C[1] + bot) / 2 + 1), (R[0], (C[1] + bot) / 2 + 1)], 1.4, (0.6, 0.55, 0.5), False)
                for k in range(-2, 3):
                    xk = Xm(k * 6, phi) if phi else k * 6
                    line(ctx, [(xk, C[1]), (xk, bot)], 1.0, (0.7, 0.65, 0.6), False)
        if op > 0.4 and not ex["grit"]:
            ctx.new_path(); ctx.save(); ctx.translate(Bc[0], bot); ctx.scale(mw * 0.7, 8)
            ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*TONGUE); ctx.fill()
        ctx.restore()
        ctx.new_path(); inside(ctx); ctx.set_source_rgb(*OUT); ctx.set_line_width(2.4); ctx.stroke()
    else:
        # closed: lower lip
        ctx.new_path(); smooth(ctx, [L, M((-mw * 0.55, my + 5 + (2 if ex["press"] else 4)), phi),
                                     M((0, my + (6 if ex["press"] else 8)), phi),
                                     M((mw * 0.55, my + 5 + (2 if ex["press"] else 4)), phi), R,
                                     M((0, my + 1), phi)])
        ctx.set_source_rgb(*LIP); ctx.fill()
        line(ctx, [L, M((-mw * 0.4, my + (ex["cl"]) * 0.4 + 0.5), phi), C,
                   M((mw * 0.4, my + (ex["cr"]) * 0.4 + 0.5), phi), R], 2.6)
        # corner tucks
        for P_, d in ((L, -1), (R, 1)):
            line(ctx, [(P_[0], P_[1]), (P_[0] + d * 2.5, P_[1] - 2)], 1.8, OUT, False)
    # upper lip tone
    ctx.new_path(); smooth(ctx, ul + [M((0, my - 0.5), phi)])
    ctx.set_source_rgba(*LIP_D, 0.55); ctx.fill()


def _head_side(ctx, ex):
    group(ctx, [(path_head_side, SKIN, SKIN_SH, (-7, -5))])
    # hair
    hp = [(80, -100), (80, -46), (42, -43), (30, -36), (16, -28), (11, -16), (12, 6), (2, 7),
          (-14, 22), (-34, 38), (-80, 46), (-90, -100)]
    ctx.save(); ctx.new_path(); ctx.save(); ctx.translate(-3, -5); ctx.scale(1.06, 1.06)
    path_head_side(ctx); ctx.restore(); ctx.clip()
    ctx.new_path(); poly(ctx, hp); ctx.set_source_rgb(*HAIR); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.new_path(); poly(ctx, hp); ctx.clip()
    ctx.new_path(); ctx.save(); ctx.translate(-3, -5); ctx.scale(1.06, 1.06); path_head_side(ctx); ctx.restore()
    ctx.set_source_rgb(*OUT); ctx.set_line_width(OW * 1.4); ctx.stroke(); ctx.restore()
    line(ctx, [(42, -43), (30, -36), (16, -28), (11, -16), (12, 6)], 1.6, OUT)
    # beard
    bd = [(2, -16), (12, -16), (13, 8), (24, 18), (40, 24), (50, 26), (57, 27), (57, 31), (50, 31),
          (55, 42), (49, 49), (53, 59), (42, 70), (20, 64), (-2, 54), (-16, 40), (-6, 20)]
    ctx.save(); ctx.new_path(); path_head_side(ctx); ctx.clip()
    ctx.new_path(); smooth(ctx, bd); ctx.set_source_rgb(*BEARD); ctx.fill(); ctx.restore()
    # ear
    group(ctx, [(lambda c: _ear(c, -6, 4, 12, 19), SKIN, SKIN_SH, (-3, -3))])
    line(ctx, [(-4, -8), (2, 2), (-3, 13)], 1.8, SKIN_SH)
    # eye
    dy, ang = ex["bl"]
    lid = ex["lid"]; esc = ex["eyesc"]
    ey = -4
    def eye(c):
        c.move_to(34, ey - 1); c.curve_to(38, ey - 9 * esc, 44, ey - 8 * esc, 47, ey - 3)
        c.curve_to(44, ey + 5 * esc, 38, ey + 5 * esc, 34, ey - 1); c.close_path()
    ctx.save(); ctx.new_path(); eye(ctx); ctx.clip(); ctx.set_source_rgb(*SCLERA); ctx.paint()
    lx, ly = ex["look"]
    ctx.new_path(); ctx.save(); ctx.translate(43 + lx * 2, ey - 1 + ly * 3); ctx.scale(3.4, 6.4)
    ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*IRIS); ctx.fill()
    top = ey - 9 * esc; bot = ey + 5 * esc
    ly0 = top + (bot - top) * lid
    ctx.new_path(); ctx.rectangle(20, top - 10, 40, ly0 - top + 10); ctx.set_source_rgb(*SKIN); ctx.fill()
    if ex["sq"]:
        lb = bot - (bot - top) * ex["sq"] * 0.8
        ctx.new_path(); ctx.rectangle(20, lb, 40, 20); ctx.set_source_rgb(*SKIN); ctx.fill()
    ctx.restore()
    line(ctx, [(33, ey - 1), (39, max(ly0, top + 2) - 0.5), (47, ey - 3), (50, ey - 5)], 3.2)
    # brow
    by = -19 + dy
    ctx.new_path(); smooth(ctx, [(28, by + 1), (40, by - 3 - ang * 3), (52, by - 1 + ang * 6),
                                 (51, by + 4 + ang * 6), (40, by + 2), (28, by + 4)])
    ctx.set_source_rgb(*HAIR); ctx.fill()
    # nostril / mouth
    line(ctx, [(55, 16), (58, 21), (63, 21)], 2.0)
    op = ex["open"]
    if op > 0:
        ctx.new_path(); smooth(ctx, [(44, 34), (55, 30), (56, 34 + op * 10), (53, 37 + op * 22), (45, 38 + op * 6)])
        ctx.set_source_rgb(*MOUTH_IN); ctx.fill_preserve(); ctx.set_source_rgb(*OUT); ctx.set_line_width(2)
        ctx.stroke()
    else:
        line(ctx, [(53, 35 + ex["cr"] * 0.2), (47, 36), (43, 35.5 + ex["cr"] * 0.6)], 2.4)
        ctx.new_path(); smooth(ctx, [(46, 37), (54, 37), (54, 42), (47, 41)]); ctx.set_source_rgb(*LIP)
        ctx.fill()


# ---------------------------------------------------------------- body
TORSO = {
    "front": [(-325, -27, 27), (-306, -98, 98), (-282, -113, 113), (-220, -104, 104), (-120, -95, 95),
              (-20, -90, 90), (12, -92, 92)],
    "q":     [(-325, -26, 30), (-306, -90, 70), (-282, -104, 84), (-220, -97, 87), (-120, -88, 81),
              (-20, -84, 77), (12, -86, 79)],
    "side":  [(-325, -26, 30), (-306, -48, 40), (-282, -58, 56), (-220, -60, 68), (-120, -56, 63),
              (-20, -55, 57), (12, -58, 58)],
}
SHOULDER = {"front": ((-103, -290), (103, -290)), "q": ((-88, -288), (68, -292)), "side": ((-4, -288), (6, -292))}
HIP = {"front": ((-46, 0), (46, 0)), "q": ((-36, 0), (34, 2)), "side": ((0, 0), (6, 0))}
NECKTOP = {"front": (0, -342), "q": (8, -342), "side": (16, -340)}
OPEN = {"front": 0, "q": 26, "side": 52}


def torso_path(view):
    rows = TORSO[view]
    left = [(r[1], r[0]) for r in rows]
    right = [(r[2], r[0]) for r in reversed(rows)]

    def fn(c):
        smooth(c, left + right)
    return fn


DEF = dict(view="front", lean=0, hipx=0, hipy=0, tilt=0, aU=-8, aF=-3, bU=8, bF=3, aT=-3, aS=-2, bT=3, bS=2,
           aHand="relax", bHand="relax", expr="neutral", aFootA=0, bFootA=0, sc=1.0, bandana=True)


def figure(ctx, x0, y0, sc=1.0, **kw):
    p = dict(DEF); p.update(kw)
    v = p["view"]
    ctx.save(); ctx.translate(x0, y0); ctx.scale(sc, sc)
    pel = (p["hipx"], -470 + p["hipy"])
    lean = math.radians(p["lean"])
    W = lambda q: rot((pel[0] + q[0], pel[1] + q[1]), lean, pel)
    # joints
    sh = [W(s) for s in SHOULDER[v]]
    hips = [(pel[0] + h[0], pel[1] + h[1]) for h in HIP[v]]
    arms = []
    for i, k in enumerate("ab"):
        e = fk(sh[i], p[k + "U"], 165); w = fk(e, p[k + "F"], 150)
        arms.append((sh[i], e, w, p[k + "F"], p[k + "Hand"]))
    legs = []
    for i, k in enumerate("ab"):
        kn = fk(hips[i], p[k + "T"], 222); an = fk(kn, p[k + "S"], 218)
        legs.append((hips[i], kn, an, p[k + "FootA"]))
    neck_base = W((NECKTOP[v][0] * 0.6, -322)); neck_top = W(NECKTOP[v])
    hc = rot((neck_top[0], neck_top[1] - 66), lean + math.radians(p["tilt"]), neck_top)
    ex = E(p["expr"]) if isinstance(p["expr"], str) else p["expr"]

    side = v != "front"
    far_c = 0.80  # far limbs darkened for depth

    def draw_leg(L, dark=False):
        hip, kn, an, fa = L
        def dk(c):
            return tuple(x * far_c for x in c) if dark else c
        group(ctx, [(lambda c: capsule(c, hip, kn, 38, 31), dk(PANTS), dk(PANTS_SH), (-8, -4)),
                    (lambda c: capsule(c, kn, (an[0], an[1] - 18), 31, 27), dk(PANTS), dk(PANTS_SH), (-8, -4))])
        _shoe(ctx, (an[0], an[1] + 4), v, fa, dark)
        # trouser hem break over the shoe
        ang_s = math.atan2(an[1] - kn[1], an[0] - kn[0])
        group(ctx, [(lambda c: poly(c, [rot((an[0] - 28, an[1] - 40), ang_s - math.pi / 2, an),
                                        rot((an[0] + 28, an[1] - 40), ang_s - math.pi / 2, an),
                                        rot((an[0] + 30, an[1] - 6), ang_s - math.pi / 2, an),
                                        rot((an[0] - 30, an[1] - 2), ang_s - math.pi / 2, an)]),
                     dk(PANTS), dk(PANTS_SH), (-6, -3))])
        # trouser crease + hem break
        line(ctx, [lerp_p(kn, an, 0.15), lerp_p(kn, an, 0.85)], 1.4, dk(PANTS_SH), False)
        line(ctx, [(kn[0] - 14, kn[1] + 4), (kn[0] + 6, kn[1] + 10)], 1.4, dk(PANTS_SH), False)

    def draw_arm(A, dark=False, bandana=False, thumb=1):
        s0, e, w, fa, hand_kind = A
        def dk(c):
            return tuple(x * far_c for x in c) if dark else c
        group(ctx, [(lambda c: capsule(c, e, w, 19, 15.5), dk(SKIN), dk(SKIN_SH), (-5, -4))])
        if bandana:
            ang0 = math.atan2(w[1] - e[1], w[0] - e[0])
            nx0, ny0 = -math.sin(ang0), math.cos(ang0)
            def band(c):
                pts = []
                for t, r in ((0.50, 19.5), (0.66, 18.5)):
                    q = lerp_p(e, w, t); pts.append((q, r))
                (q1, r1), (q2, r2) = pts
                c.move_to(q1[0] + nx0 * r1, q1[1] + ny0 * r1)
                c.line_to(q2[0] + nx0 * r2, q2[1] + ny0 * r2)
                c.line_to(q2[0] - nx0 * r2, q2[1] - ny0 * r2)
                c.line_to(q1[0] - nx0 * r1, q1[1] - ny0 * r1)
                c.close_path()
            group(ctx, [(band, dk(BURG), dk(BURG_SH), (-4, -3))], ow=2.4)
            # knot + tails
            m = lerp_p(e, w, 0.58)
            ang = math.atan2(w[1] - e[1], w[0] - e[0])
            nx, ny = -math.sin(ang), math.cos(ang)
            kx, ky = m[0] + nx * 18 * thumb, m[1] + ny * 18 * thumb
            group(ctx, [(lambda c: (c.new_sub_path(), c.arc(kx, ky, 5.0, 0, 6.3)), dk(BURG), dk(BURG_SH), (-2, -2)),
                        (lambda c: poly(c, [(kx, ky), (kx + nx * 18 * thumb + 6, ky + ny * 18 * thumb + 10),
                                            (kx + nx * 12 * thumb + 12, ky + ny * 12 * thumb + 14)]),
                         dk(BURG), dk(BURG_SH), (-2, -2)),
                        (lambda c: poly(c, [(kx, ky), (kx + nx * 16 * thumb - 8, ky + ny * 16 * thumb + 14),
                                            (kx + nx * 8 * thumb - 6, ky + ny * 8 * thumb + 19)]),
                         dk(BURG), dk(BURG_SH), (-2, -2))], ow=2.2)
            for t in (0.54, 0.62):
                q = lerp_p(e, w, t)
                ctx.new_path(); ctx.arc(q[0] - nx * 6, q[1] - ny * 6, 1.6, 0, 6.3)
                ctx.set_source_rgba(1, 0.93, 0.85, 0.75); ctx.fill()
        _hand(ctx, w, fa, hand_kind, thumb, dk(SKIN), dk(SKIN_SH))
        group(ctx, [(lambda c: capsule(c, s0, e, 29, 24), dk(JACK), dk(JACK_SH), (-8, -5)),
                    (lambda c: capsule(c, lerp_p(s0, e, 0.86), lerp_p(e, w, 0.08), 26, 24), dk(JACK), dk(JACK_SH), (-5, -4))])
        # sleeve folds
        for t in (0.6, 0.8):
            q = lerp_p(s0, e, t)
            line(ctx, [(q[0] - 12, q[1] - 2), (q[0] + 4, q[1] + 4)], 1.4, dk(JACK_SH), False)
        q = lerp_p(s0, e, 0.98)
        line(ctx, [(q[0] - 16, q[1] + 4), (q[0] + 16, q[1] + 6)], 1.5, dk(OUT), False)

    # ---------- draw order
    if v == "front":
        far_arms, near_arms = [], [0, 1]
        leg_order = [(0, False), (1, False)]
    else:
        far_arms, near_arms = [1], [0]
        leg_order = [(1, True), (0, False)]
    for i in far_arms:
        draw_arm(arms[i], dark=True, bandana=False, thumb=1)
    for i, dark in leg_order:
        draw_leg(legs[i], dark)
    # pelvis block (trousers)
    def pelvis(c):
        if v == "front":
            poly(c, [W((-92, -30)), W((92, -30)), (hips[1][0] + 30, hips[1][1] + 30), (pel[0], pel[1] + 64),
                     (hips[0][0] - 30, hips[0][1] + 30)])
        else:
            c.new_sub_path(); c.arc(pel[0] + 2, pel[1] - 4, 50, 0, 6.3)
    group(ctx, [(pelvis, PANTS, PANTS_SH, (-8, -4))])
    # neck
    group(ctx, [(lambda c: capsule(c, neck_base, (hc[0], hc[1] + 20), 23, 21), SKIN, SKIN_SH, (-6, -3))])
    # torso
    _torso(ctx, v, pel, lean, W)
    for i in near_arms:
        draw_arm(arms[i], dark=False, bandana=(i == 0 and p["bandana"]), thumb=(1 if (i == 0 or side) else -1))
    head(ctx, hc, v, ex, tilt=p["lean"] + p["tilt"], sc=1.24)
    ctx.restore()
    return dict(head=hc, arms=arms, legs=legs)


def lerp_p(a, b, t):
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))


def _torso(ctx, v, pel, lean, W):
    ctx.save(); ctx.translate(*pel); ctx.rotate(lean)
    tp = torso_path(v)
    group(ctx, [(tp, JACK, JACK_SH, (-14, -6))])
    ox = OPEN[v]
    # shirt opening (between jacket panels) + burgundy lining
    if v == "side":
        op = [(ox - 8, -318), (ox + 22, -318), (ox + 26, 12), (ox + 4, 12), (ox, -200)]
    else:
        op = [(ox - 30, -320), (ox + 30, -320), (ox + 44, -205), (ox + 36, 12), (ox - 36, 12), (ox - 44, -205)]
    ctx.save(); ctx.new_path(); tp(ctx); ctx.clip()
    ctx.new_path(); poly(ctx, [(x - 7, y) if x < ox else (x + 7, y) for x, y in op])
    ctx.set_source_rgb(*BURG); ctx.fill()
    ctx.new_path(); poly(ctx, op); ctx.set_source_rgb(*SHIRT); ctx.fill_preserve()
    ctx.set_source_rgb(*OUT); ctx.set_line_width(2.2); ctx.stroke()
    # chest shadow on shirt
    ctx.new_path(); poly(ctx, [(ox + 8, -320), (ox + 30, -320), (ox + 44, -205), (ox + 36, 12), (ox + 14, 12)])
    ctx.set_source_rgb(*SHIRT_SH); ctx.fill()
    # hem rib
    ctx.new_path(); ctx.rectangle(-140, -14, 280, 40); ctx.set_source_rgb(*JACK_RIB); ctx.fill()
    ctx.new_path(); ctx.rectangle(-140, -6, 280, 4); ctx.set_source_rgb(*BURG); ctx.fill()
    for xx in range(-130, 140, 9):
        line(ctx, [(xx, -12), (xx, 10)], 1.0, (0.09, 0.1, 0.09), False)
    line(ctx, [(-140, -14), (140, -14)], 2.0, OUT, False)
    # side seam / panel lines
    if v == "front":
        for s in (-1, 1):
            line(ctx, [(s * 70, -260), (s * 66, -150), (s * 62, -20)], 1.4, JACK_SH)
            # pocket welt
            line(ctx, [(s * 58, -110), (s * 76, -70)], 2.2, OUT, False)
    elif v == "q":
        line(ctx, [(-60, -260), (-58, -140), (-56, -20)], 1.4, JACK_SH)
        line(ctx, [(-54, -110), (-70, -70)], 2.2, OUT, False)
        line(ctx, [(62, -110), (72, -76)], 2.0, OUT, False)
    else:
        line(ctx, [(4, -270), (6, -150), (4, -20)], 1.4, JACK_SH)
        line(ctx, [(22, -110), (36, -70)], 2.2, OUT, False)
    # chain + padlock
    if v != "side":
        cy0 = -322; cyb = -238
        lx, rx = ox - 24, ox + 24
        ctx.new_path(); ctx.move_to(lx, cy0); ctx.curve_to(lx - 4, -280, ox - 10, cyb, ox, cyb)
        ctx.curve_to(ox + 10, cyb, rx + 4, -280, rx, cy0)
        ctx.set_source_rgb(*OUT); ctx.set_line_width(5.2); ctx.stroke_preserve()
        ctx.set_source_rgb(*GOLD); ctx.set_line_width(2.8); ctx.stroke()
        padlock(ctx, ox, cyb + 16, 1.0)
    ctx.restore()
    ctx.restore()
    # collar rib (in world, rotated)
    ctx.save(); ctx.translate(*pel); ctx.rotate(lean)
    if v == "front":
        cp = [(-38, -330), (-26, -340), (0, -344), (26, -340), (38, -330), (30, -316), (14, -322), (-14, -322), (-30, -316)]
    elif v == "q":
        cp = [(-34, -330), (-20, -342), (10, -344), (38, -336), (46, -326), (36, -314), (20, -322), (-14, -322), (-28, -316)]
    else:
        cp = [(-34, -330), (-22, -342), (14, -344), (40, -336), (44, -324), (32, -318), (0, -326), (-28, -316)]
    group(ctx, [(lambda c: smooth(c, cp), JACK_RIB, None)], ow=2.4)
    ctx.new_path(); smooth(ctx, cp, closed=True); ctx.save(); ctx.clip()
    ctx.new_path(); ctx.rectangle(-60, -334, 120, 4); ctx.set_source_rgb(*BURG); ctx.fill(); ctx.restore()
    ctx.restore()


def padlock(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # open shackle (lifted and swung) = freedom
    ctx.new_path(); ctx.move_to(-6, -6); ctx.line_to(-6, -14); ctx.arc(1, -14, 7, math.pi, 0)
    ctx.line_to(8, -11)
    ctx.set_source_rgb(*OUT); ctx.set_line_width(5.4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*GOLD); ctx.set_line_width(2.8); ctx.stroke()
    group(ctx, [(lambda c: (c.new_sub_path(), _rrect(c, -10, -6, 20, 17, 4)), GOLD, GOLD_SH, (-3, -2))], ow=1.8)
    ctx.new_path(); ctx.arc(0, 1, 2.2, 0, 6.3); ctx.set_source_rgb(*OUT); ctx.fill()
    ctx.new_path(); ctx.rectangle(-0.9, 1, 1.8, 5); ctx.fill()
    ctx.restore()


def _rrect(c, x, y, w, h, r):
    c.move_to(x + r, y); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def _shoe(ctx, an, v, fa, dark):
    def dk(c):
        return tuple(x * 0.8 for x in c) if dark else c
    ctx.save(); ctx.translate(an[0], an[1]); ctx.rotate(math.radians(fa))
    if v == "front":
        up = lambda c: smooth(c, [(-30, 6), (-20, -8), (0, -12), (20, -8), (30, 6), (33, 22), (0, 27), (-33, 22)])
        sole = (-36, 18, 72, 12)
    elif v == "q":
        up = lambda c: smooth(c, [(-26, 0), (-14, -12), (12, -10), (44, 2), (66, 14), (64, 24), (10, 27), (-30, 24)])
        sole = (-34, 19, 104, 12)
    else:
        up = lambda c: smooth(c, [(-34, -2), (-22, -16), (8, -14), (34, 0), (72, 10), (88, 20), (84, 28), (10, 28), (-38, 26)])
        sole = (-42, 20, 134, 12)
    group(ctx, [(up, dk(SNEAK), dk(SNEAK_SH), (-5, -3))])
    ctx.save(); ctx.new_path(); up(ctx); ctx.clip()
    ctx.new_path(); ctx.rectangle(*sole); ctx.set_source_rgb(*dk(GUM)); ctx.fill()
    line(ctx, [(sole[0], sole[1]), (sole[0] + sole[2], sole[1])], 1.6, OUT, False)
    if v != "front":
        ctx.new_path(); poly(ctx, [(-40, -20), (-26, -20), (-22, 19), (-40, 19)]); ctx.set_source_rgb(*dk(BURG)); ctx.fill()
        line(ctx, [(-4, 4), (30, 9) if v == "side" else (24, 8)], 3.0, dk(BURG), False)
        for k in range(3):
            line(ctx, [(4 + k * 10, -10 + k * 3), (8 + k * 10, -4 + k * 3)], 1.6, OUT, False)
    else:
        line(ctx, [(-12, -4), (12, -4)], 1.6, OUT, False); line(ctx, [(-10, 2), (10, 2)], 1.6, OUT, False)
        line(ctx, [(-28, 12), (-18, 14)], 2.6, dk(BURG), False); line(ctx, [(18, 14), (28, 12)], 2.6, dk(BURG), False)
    ctx.restore()
    ctx.restore()


def _hand(ctx, w, ang, kind, t, base, sh):
    ctx.save(); ctx.translate(*w); ctx.rotate(-math.radians(ang))
    parts = []
    if kind == "fist":
        parts = [(lambda c: (c.new_sub_path(), _rrect(c, -19, 2, 38, 40, 13)), base, sh, (-4, -3)),
                 (lambda c: capsule(c, (t * 15, 12), (t * 6, 28), 7, 6.5), base, sh, (-2, -2))]
    elif kind == "open":
        parts = [(lambda c: (c.new_sub_path(), _rrect(c, -18, 2, 36, 34, 12)), base, sh, (-4, -3))]
        for a_, L_ in ((-22, 30), (-8, 34), (6, 33), (19, 27)):
            parts.append((lambda c, a_=a_, L_=L_: capsule(c, (a_ * 0.6, 28), fk((a_ * 0.6, 28), a_, L_), 6.2, 5.2),
                          base, sh, (-2, -2)))
        parts.append((lambda c: capsule(c, (t * 15, 12), fk((t * 15, 12), t * 62, 26), 7.5, 6), base, sh, (-2, -2)))
    elif kind == "point":
        parts = [(lambda c: (c.new_sub_path(), _rrect(c, -18, 2, 36, 36, 12)), base, sh, (-4, -3)),
                 (lambda c: capsule(c, (t * 8, 30), (t * 9, 74), 6.4, 5.4), base, sh, (-2, -2)),
                 (lambda c: capsule(c, (t * 16, 12), (t * 18, 28), 7, 6.5), base, sh, (-2, -2))]
    elif kind == "flat":  # palm out, fingers together (stop / explain)
        parts = [(lambda c: (c.new_sub_path(), _rrect(c, -18, 2, 36, 64, 14)), base, sh, (-4, -3)),
                 (lambda c: capsule(c, (t * 15, 14), fk((t * 15, 14), t * 45, 24), 7.5, 6), base, sh, (-2, -2))]
    else:  # relaxed
        parts = [(lambda c: (c.new_sub_path(), _rrect(c, -17, 2, 34, 34, 12)), base, sh, (-4, -3)),
                 (lambda c: capsule(c, (0, 30), (t * 3, 52), 14, 11), base, sh, (-3, -2)),
                 (lambda c: capsule(c, (t * 14, 12), (t * 17, 32), 7, 6), base, sh, (-2, -2))]
    group(ctx, parts, ow=2.6)
    if kind in ("relax", "fist"):
        for k in (-1, 0, 1):
            line(ctx, [(k * 8, 38 if kind == "relax" else 34), (k * 8 + 1, 46 if kind == "relax" else 40)], 1.2, sh, False)
    ctx.restore()
