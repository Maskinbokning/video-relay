"""Shared helpers for ZIG 'LEK & DJUR 3.0' episodes: speech bubbles, scoreboard card, parrot PICKLES, frisbee, puff."""
import cairo, math, random
from rig2 import *

W, H = 1080, 1920
PARROT_G = (0.3, 0.78, 0.35); PARROT_R = (0.95, 0.3, 0.25); PARROT_Y = (1.0, 0.82, 0.2)

def font(c, size, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)

def bubble(c, x, y, text, t, t0, t1, size=64, col=WHITE, tcol=INK, tail=(0, 1)):
    """speech/sound bubble popping in at t0, gone at t1 (world or screen coords)."""
    if not (t0 <= t < t1): return
    k = max(0.05, back_out(seg(t, t0, t0 + 0.18), 1.8))
    c.save(); c.translate(x, y); c.scale(k, k)
    font(c, size); e = c.text_extents(text)
    w, h = e.width + 60, size * 1.5
    c.move_to(tail[0] * 20 - 18, h / 2 - 4); c.line_to(tail[0] * 60, h / 2 + 46); c.line_to(tail[0] * 20 + 18, h / 2 - 4); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, -w / 2, -h / 2, w, h, h / 2); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); rgb(c, tcol); c.show_text(text)
    c.restore()

def scoreboard(c, t, t0, left, right, lscore, rscore, sub="Can ZIG EVER win?"):
    """screen-space scoreboard card that slams in at t0 (stays until the follow card)."""
    if t < t0: return
    k = max(0.05, back_out(seg(t, t0, t0 + 0.25), 1.7))
    c.save(); c.translate(W / 2, 1420); c.scale(k, k); c.rotate(-0.03)
    rounded(c, -400, -120, 800, 240, 34); rgb(c, INK); c.fill()
    rounded(c, -390, -110, 780, 220, 28); rgb(c, (0.12, 0.13, 0.17)); c.fill()
    font(c, 74)
    s = "%s %d – %d %s" % (left, lscore, rscore, right); e = c.text_extents(s)
    c.move_to(-e.width / 2 - e.x_bearing, -10); rgb(c, YEL); c.show_text(s)
    font(c, 44); e = c.text_extents(sub); c.move_to(-e.width / 2 - e.x_bearing, 70); rgb(c, WHITE); c.show_text(sub)
    c.restore()

def puff(c, x, y, t, t0, r=120):
    k = seg(t, t0, t0 + 0.5)
    if not (0 < k < 1): return
    rnd = random.Random(int(t0 * 10))
    for i in range(9):
        a = i * 2 * math.pi / 9 + rnd.random() * 0.4
        d = r * ease_out(k); rr = 50 * (1 - k * 0.6)
        c.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.7, rr, 0, 6.28); c.set_source_rgba(1, 1, 1, 0.95 * (1 - k)); c.fill_preserve()
        c.set_source_rgba(0.1, 0.1, 0.12, 0.8 * (1 - k)); c.set_line_width(4); c.stroke()

def frisbee(c, x, y, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s * 0.42)
    c.arc(0, 0, 56, 0, 6.28); rgb(c, (1.0, 0.45, 0.1)); c.fill_preserve(); rgb(c, INK); c.set_line_width(9); c.stroke()
    c.arc(0, 0, 30, 0, 6.28); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(7); c.stroke()
    c.restore()

def parrot(c, x, y, face, t, flying=False, beak_open=0.0, holding=None, s=1.35):
    """PICKLES the parrot. (x, y) = feet. holding: callable(c, x, y) drawn at the feet."""
    c.save(); c.translate(x, y); c.scale(face * s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    bob = math.sin(t * 10) * 4 if not flying else 0
    if not flying:
        for lx in (-8, 8):
            c.move_to(lx, -24); c.line_to(lx, 0); rgb(c, INK); c.set_line_width(6); c.stroke()
    # tail
    c.move_to(-20, -40 + bob); c.line_to(-62, -6 + bob); c.line_to(-44, -50 + bob); c.close_path()
    rgb(c, PARROT_R); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # body
    c.save(); c.translate(0, -58 + bob); c.rotate(-0.35); c.scale(0.72, 1); c.arc(0, 0, 40, 0, 6.28); c.restore()
    rgb(c, PARROT_G); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # wing
    flap = math.sin(t * 34) if flying else 0.15
    c.save(); c.translate(-4, -64 + bob); c.rotate(-0.4 - flap * 1.1)
    c.move_to(0, 0); c.curve_to(-20, -10, -56, -6, -70, 10); c.curve_to(-46, 20, -18, 18, 0, 0)
    rgb(c, (0.2, 0.6, 0.85)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke(); c.restore()
    # head
    hx, hy = 16, -108 + bob
    c.arc(hx, hy, 28, 0, 6.28); rgb(c, PARROT_G); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.arc(hx + 4, hy + 4, 14, 0, 6.28); rgb(c, PARROT_Y); c.fill()
    # beak (upper + lower, opens)
    c.move_to(hx + 22, hy - 10); c.curve_to(hx + 52, hy - 8, hx + 52, hy + 12, hx + 38, hy + 18); c.line_to(hx + 26, hy + 4); c.close_path()
    rgb(c, (0.98, 0.8, 0.3)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    lo = beak_open * 16
    c.move_to(hx + 24, hy + 6 + lo * 0.3); c.line_to(hx + 40, hy + 14 + lo); c.line_to(hx + 24, hy + 18 + lo * 0.6); c.close_path()
    rgb(c, (0.85, 0.6, 0.2)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # eye
    c.arc(hx + 6, hy - 8, 10, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    c.arc(hx + 9, hy - 8, 5, 0, 6.28); rgb(c, INK); c.fill()
    # crest
    for i, a in enumerate((-0.5, -0.2, 0.1)):
        c.move_to(hx - 6, hy - 24); c.line_to(hx - 6 + math.sin(a) * 34 - 10, hy - 24 - math.cos(a) * 34); rgb(c, PARROT_R); c.set_line_width(7); c.stroke()
    c.restore()
    if holding: holding(c, x, y + 6)
