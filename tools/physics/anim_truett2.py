#!/usr/bin/env python3
"""TRUETT – animation test v2: cold-open hook + voice + lip sync + captions. 1080x1920 @30."""
import cairo, math, sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_truett as A
import hero
from hero import E

W, H, FPS = 1080, 1920, 30
OFF = 2.0                # old timeline shifted by this
HOOK_END = 2.6
DUR = 17.5
ENV = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo/env.json")))
# voice line start times (new timeline)
VO = {"l1": 0.35, "l2": 3.6, "l3": 8.75, "l4": 12.2}
VO_DUR = {"l1": 2.15, "l2": 1.92, "l3": 1.18, "l4": 1.02}
CAPS = [("l1", ["Everybody on this block", "knows the truth."], "truth."),
        ("l2", ["But nobody says it", "out loud."], "out loud."),
        ("l3", ["So... I will."], "I will."),
        ("l4", ["Say it plain."], "plain.")]


def env_at(name, t):
    t0 = VO[name]; e = ENV[name]
    i = (t - t0) * 30
    if i < 0 or i >= len(e) - 1:
        return 0.0
    a = int(i); f = i - a
    v = e[a] * (1 - f) + e[a + 1] * f
    return min(1.0, v * 1.15)


def lipsync(ex, t, name):
    v = env_at(name, t)
    if v <= 0.02:
        return ex
    ex = dict(ex)
    ex["open"] = max(ex["open"], 0.62 * v ** 0.8)
    ex["teeth"] = 1; ex["round"] = False; ex["press"] = False; ex["grit"] = False
    ex["mw"] = A.lerp(ex["mw"], 15.5, 0.6)
    return ex


def hook_frame(t, fr):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    z = A.lerp(5.0, 5.7, A.sm(A.seg(t, 0, HOOK_END)))
    cx, cy = A.X_STOP + 26, 676
    # subtle handheld
    cx += 2.0 * math.sin(t * 7.1); cy += 1.6 * math.sin(t * 5.3)
    bgs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); bc = cairo.Context(bgs)
    bc.save(); A.world(bc, z, cx, cy); A.draw_street(bc, t + 6); bc.restore()
    bgs = A.blur_surface(bgs, 1.6)
    c.set_source_surface(bgs, 0, 0); c.paint()
    ex = dict(E("neutral")); ex["look"] = (-0.5, 0.0)
    # eyes snap open, brows set hard
    op = A.sm(A.seg(t, 0.45, 0.75))
    ex["lid"] = A.lerp(1.0, 0.24, op)
    ex["bl"] = (A.lerp(0, 2, op), A.lerp(0, 0.22, op)); ex["br"] = (A.lerp(0, 2, op), A.lerp(0, 0.22, op))
    ex = A.blink(ex, t, [1.95])
    c.save(); A.world(c, z, cx, cy)
    hero.figure(c, A.X_STOP, A.GROUND, sc=1.0, view="q", expr=ex, aU=-6, aF=-2, bU=6, bF=4, tilt=-3)
    c.restore()
    # darkness with a slit of lamp light across the eyes (flickers on)
    on = 1.0
    for a, b in ((0.0, 0.18), (0.26, 0.31)):
        if a <= t < b:
            on = 0.0
    band = cairo.LinearGradient(0, H * 0.5 - 420, 0, H * 0.5 + 420)
    dark = 0.92
    band.add_color_stop_rgba(0, 0, 0, 0, dark); band.add_color_stop_rgba(0.36, 0, 0, 0, dark * (1 - 0.92 * on))
    band.add_color_stop_rgba(0.5, 0, 0, 0, dark * (1 - 1.0 * on)); band.add_color_stop_rgba(0.64, 0, 0, 0, dark * (1 - 0.92 * on))
    band.add_color_stop_rgba(1, 0, 0, 0, dark)
    c.set_source(band); c.paint()
    c.set_source_rgba(1, 0.75, 0.4, 0.10 * on); c.paint()
    return s


def caption(c, t):
    for name, lines, key in CAPS:
        t0 = VO[name]; t1 = t0 + VO_DUR[name] + 0.35
        nxt = [VO[n] for n in VO if VO[n] > t0]
        if nxt: t1 = min(t1, min(nxt) - 0.02)
        if not (t0 - 0.05 <= t <= t1):
            continue
        a = min(A.sm(A.seg(t, t0 - 0.05, t0 + 0.12)), 1 - A.sm(A.seg(t, t1 - 0.2, t1)))
        pop = 1 + 0.08 * (1 - A.ease_out(A.seg(t, t0 - 0.05, t0 + 0.18)))
        y0 = 1600 if len(lines) > 1 else 1650
        c.save(); c.translate(W / 2, y0); c.scale(pop, pop)
        c.select_font_face("Inter", 0, 1); c.set_font_size(72)
        for i, ln in enumerate(lines):
            e = c.text_extents(ln)
            x = -e.width / 2 - e.x_bearing; y = i * 92
            # split key word for gold highlight
            if key in ln:
                pre = ln[:ln.index(key)]
                parts = [(pre, (1, 1, 1)), (key, (0.98, 0.78, 0.30))]
            else:
                parts = [(ln, (1, 1, 1))]
            xx = x
            for txt, col in parts:
                if not txt:
                    continue
                c.move_to(xx, y); c.text_path(txt)
                c.set_source_rgba(0, 0, 0, 0.9 * a); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.stroke_preserve(); c.set_source_rgba(*col, a); c.fill()
                xx += c.text_extents(txt).x_advance
        c.restore()


# patch the old shots: lip sync + new title timing
_old_state = A.char_state


def char_state2(tm, shot):
    st = _old_state(tm, shot)
    t = tm + OFF
    if shot == "B":
        st["ex"] = lipsync(st["ex"], t, "l3")
    if shot == "C":
        st["ex"] = lipsync(st["ex"], t, "l4")
        # tiny head nod on "plain"
        st["tilt"] += 2.5 * math.sin(A.seg(t, 12.55, 13.0) * math.pi)
    return st


A.char_state = char_state2


def frame(t, fr):
    if t < HOOK_END:
        s = hook_frame(t, fr)
        c = cairo.Context(s)
        A.post(c, t, fr)
    else:
        s = A.frame(t - OFF, fr)
        c = cairo.Context(s)
        # whoosh flash at the hook cut
        k = A.seg(t, HOOK_END, HOOK_END + 0.12)
        if k < 1:
            c.set_source_rgba(1, 0.92, 0.8, 0.35 * (1 - k)); c.paint()
    caption(c, t)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "out/truett_test2_v.mp4"
    tmp = out + ".tmp.mp4"
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(bytes(frame(i / FPS, i).get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0:
        os.replace(tmp, out)
    print("rc", rc)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [float(x) for x in sys.argv[2:]]:
            frame(t, 0).write_to_png(f"out/t2_{t:05.2f}.png")
    else:
        main()
