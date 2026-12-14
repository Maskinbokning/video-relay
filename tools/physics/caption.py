import cairo, math
from rig import rounded, smooth, seg

def caption(c, t, lines, W=1080, y0=250):
    """Hook text box in screen space, safe zone below Shorts top bar. Pops in over 0.25 s."""
    k = 1.0
    c.save()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    size = 58; c.set_font_size(size)
    widths = [c.text_extents(l).x_advance for l in lines]
    bw = max(widths) + 70; lh = size * 1.22; bh = lh * len(lines) + 40
    x0 = (W - bw) / 2
    c.translate(W / 2, y0 + bh / 2); s = 0.85 + 0.15 * k; c.scale(s, s); c.translate(-W / 2, -(y0 + bh / 2))
    rounded(c, x0 + 6, y0 + 8, bw, bh, 26); c.set_source_rgba(0, 0, 0, 0.25 * k); c.fill()
    rounded(c, x0, y0, bw, bh, 26); c.set_source_rgba(1, 1, 1, 0.96 * k); c.fill_preserve()
    c.set_source_rgba(0.1, 0.1, 0.12, k); c.set_line_width(5); c.stroke()
    for i, (l, w) in enumerate(zip(lines, widths)):
        c.move_to((W - w) / 2, y0 + 20 + lh * (i + 0.78))
        c.set_source_rgba(0.1, 0.1, 0.12, k); c.show_text(l)
    c.restore()
