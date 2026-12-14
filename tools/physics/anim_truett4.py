#!/usr/bin/env python3
"""TRUETT – animation test v3: tighter pacing (~11.4 s). Re-times v2 shots."""
import cairo, math, sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_truett as A
import anim_truett2 as B
import hero
from hero import E

W, H, FPS = 1080, 1920, 30
HOOK_END = 2.15
# (new_start, new_end, old_tm_start, rate)
MAP = [(2.15, 5.2, 4.6, 1.0), (5.2, 7.15, 8.5, 1.25), (7.15, 10.0, 11.6, 1.3)]
DUR = 10.0
B.ENV = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo/env_h.json")))
B.VO.clear(); B.VO.update({"l1": 0.1, "l2": 2.2, "l3": 4.05, "l4": 6.15})
B.VO_DUR.clear(); B.VO_DUR.update({"l1": 1.99, "l2": 1.76, "l3": 1.05, "l4": 0.98})
CUR = {"t": 0.0}

_old_state = B._old_state


def char_state3(tm, shot):
    st = _old_state(tm, shot)
    t = CUR["t"]
    if shot == "B":
        st["ex"] = B.lipsync(st["ex"], t, "l3")
    if shot == "C":
        st["ex"] = B.lipsync(st["ex"], t, "l4")
        st["tilt"] += 2.5 * math.sin(A.seg(t, 6.45, 6.95) * math.pi)
    return st


A.char_state = char_state3


def hook_frame(t, fr):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    z = A.lerp(5.3, 6.0, A.ease_out(A.seg(t, 0, HOOK_END)))
    cx, cy = A.X_STOP + 26 + 2.0 * math.sin(t * 7.1), 676 + 1.6 * math.sin(t * 5.3)
    bgs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); bc = cairo.Context(bgs)
    bc.save(); A.world(bc, z, cx, cy); A.draw_street(bc, t + 6); bc.restore()
    c.set_source_surface(A.blur_surface(bgs, 1.6), 0, 0); c.paint()
    ex = dict(E("neutral")); ex["look"] = (-0.5, 0.0)
    op = A.sm(A.seg(t, 0.18, 0.36))
    ex["lid"] = A.lerp(1.0, 0.24, op)
    ex["bl"] = (A.lerp(0, 2, op), A.lerp(0, 0.24, op)); ex["br"] = (A.lerp(0, 2, op), A.lerp(0, 0.24, op))
    ex = A.blink(ex, t, [1.45])
    c.save(); A.world(c, z, cx, cy)
    hero.figure(c, A.X_STOP, A.GROUND, sc=1.0, view="q", expr=ex, aU=-6, aF=-2, bU=6, bF=4, tilt=-3)
    c.restore()
    on = 0.0 if (t < 0.1 or 0.15 <= t < 0.19) else 1.0
    band = cairo.LinearGradient(0, H * 0.5 - 420, 0, H * 0.5 + 420); d = 0.92
    band.add_color_stop_rgba(0, 0, 0, 0, d); band.add_color_stop_rgba(0.36, 0, 0, 0, d * (1 - 0.92 * on))
    band.add_color_stop_rgba(0.5, 0, 0, 0, d * (1 - on)); band.add_color_stop_rgba(0.64, 0, 0, 0, d * (1 - 0.92 * on))
    band.add_color_stop_rgba(1, 0, 0, 0, d)
    c.set_source(band); c.paint()
    c.set_source_rgba(1, 0.75, 0.4, 0.10 * on); c.paint()
    return s


def frame(t, fr):
    CUR["t"] = t
    if t < HOOK_END:
        s = hook_frame(t, fr); c = cairo.Context(s); A.post(c, t, fr)
    else:
        for a, b, tm0, rate in MAP:
            if a <= t < b or (b == DUR and t >= a):
                tm = tm0 + (t - a) * rate
                break
        s = A.frame(tm, fr); c = cairo.Context(s)
        # punch-in flash on each cut
        for a, b, _, _ in MAP[:2]:
            k = A.seg(t, a, a + 0.1)
            if 0 <= t - a < 0.1:
                c.set_source_rgba(1, 0.92, 0.8, 0.28 * (1 - k)); c.paint()
    B.caption(c, t)
    return s


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "out/truett_test4_v.mp4"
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
            frame(t, 0).write_to_png(f"out/t4_{t:05.2f}.png")
    else:
        main()
