"""ZIG ep23 (VUXEN 4.0 + 'When you…' + loop): "When your food is '2 min away'… for an hour" — kitchen at night.
Frame 0: ZIG slumped at the table, cobwebs, the phone on its stand says ARRIVING IN 2 MIN. Clock spins. He zooms the
map: the courier is just driving in circles round his block. ZIG yells — the courier drives OUT of the phone onto the
table, hands over a coin-sized pizza, holds up a TIP? card, drives back in ('Rate your driver ★★★★★'). ZIG eats it in one
gulp, taps ORDER AGAIN → 'ARRIVING IN 2 MIN', cobwebs grow back = frame 0 (loop). 1080x1920 @30, 17.5 s."""
import cairo, math, random, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig2 import *
from caption import caption
import scene7 as S7
import zfx

W, H, FPS = 1080, 1920, 30
STORY = 15.0
DUR = 17.5
FLOOR = 1500
TT = FLOOR - 330                     # table top
PX0, PX1, PY0, PY1 = 300, 600, TT - 540, TT - 24    # phone
ZX = 850
zig = Char("zig", 1.6)
RED = (0.9, 0.25, 0.2)

def waiting(t):   # 1 = slumped / cobwebbed (start and loop end)
    if t < 2.0: return 1.0
    if t < 2.4: return 1 - seg(t, 2.0, 2.4)
    if t < 13.6: return 0.0
    return smooth(seg(t, 13.6, 14.6))

# ---------------- set ----------------
def kitchen(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.93, 0.88, 0.78)); c.fill()
    # night window
    rounded(c, 640, FLOOR - 1140, 300, 360, 10); rgb(c, (0.12, 0.16, 0.32)); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    c.arc(860, FLOOR - 1060, 36, 0, 6.28); rgb(c, (1, 0.97, 0.8)); c.fill()
    c.arc(846, FLOOR - 1070, 30, 0, 6.28); rgb(c, (0.12, 0.16, 0.32)); c.fill()
    c.move_to(790, FLOOR - 1140); c.line_to(790, FLOOR - 780); c.move_to(640, FLOOR - 960); c.line_to(940, FLOOR - 960); rgb(c, INK); c.set_line_width(7); c.stroke()
    # wall clock (spins while he waits)
    cxk, cyk = -900, FLOOR - 1010
    c.arc(cxk, cyk, 90, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(8); c.stroke()
    for i in range(12):
        a = i * math.pi / 6; c.move_to(cxk + math.sin(a) * 72, cyk - math.cos(a) * 72); c.line_to(cxk + math.sin(a) * 82, cyk - math.cos(a) * 82); c.set_line_width(4); c.stroke()
    spin = 0.0
    for a0, a1 in ((0.0, 2.0), (13.6, 15.0)):
        spin += 6.28 * 3 * clamp((t - a0) / (a1 - a0)) if t >= a0 else 0
    ah = spin; am = spin * 12
    c.move_to(cxk, cyk); c.line_to(cxk + math.sin(ah) * 44, cyk - math.cos(ah) * 44); c.set_line_width(9); c.stroke()
    c.move_to(cxk, cyk); c.line_to(cxk + math.sin(am) * 70, cyk - math.cos(am) * 70); c.set_line_width(5); c.stroke()
    if (t < 2.0) or (13.6 <= t < 15.0):
        for k in range(3):
            c.arc(cxk, cyk, 104 + k * 12, -0.6 + k * 0.3, 0.2 + k * 0.3); c.set_source_rgba(0.1, 0.1, 0.12, 0.5); c.set_line_width(4); c.stroke()
    # floor
    c.rectangle(-3000, FLOOR - 30, 9000, 30); rgb(c, (0.8, 0.72, 0.6)); c.fill()
    c.rectangle(-3000, FLOOR, 9000, 2000); rgb(c, (0.6, 0.45, 0.32)); c.fill()
    # table
    c.rectangle(120, TT, 700, 34); rgb(c, (0.72, 0.52, 0.34)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    for x in (160, 760): c.rectangle(x, TT + 34, 28, FLOOR - TT - 34); rgb(c, (0.6, 0.43, 0.28)); c.fill_preserve(); rgb(c, INK); c.stroke()
    # empty plate + fork (waiting)
    c.save(); c.translate(690, TT - 6); c.scale(1, 0.25); c.arc(0, 0, 62, 0, 6.28); c.restore(); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    # ZIG's chair
    c.rectangle(ZX + 50, FLOOR - 560, 26, 400); rgb(c, (0.45, 0.32, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    rounded(c, ZX - 90, FLOOR - 185, 170, 26, 8); rgb(c, (0.55, 0.4, 0.28)); c.fill_preserve(); rgb(c, INK); c.stroke()
    for x in (ZX - 80, ZX + 56): c.rectangle(x, FLOOR - 160, 18, 160); rgb(c, (0.45, 0.32, 0.22)); c.fill()

def scooter(c, x, y, s, f=-1, box_open=0.0, wave=0.0):
    """tiny courier on a scooter, wheels touching y. f=-1 faces left."""
    c.save(); c.translate(x, y); c.scale(s * f * -1, s)    # drawn facing left by default
    for wx in (-34, 34):
        c.arc(wx, -12, 12, 0, 6.28); rgb(c, INK); c.fill()
    c.move_to(-46, -24); c.line_to(40, -24); c.curve_to(56, -24, 52, -46, 34, -50); c.line_to(-10, -50); c.close_path()
    rgb(c, RED); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.move_to(-34, -24); c.line_to(-44, -76); c.set_line_width(5); c.stroke()     # handlebar
    # rider
    c.move_to(4, -50); c.line_to(-4, -90); c.set_line_width(6); c.stroke()
    c.move_to(-2, -82); c.line_to(-40, -74 - wave * 30); c.set_line_width(5); c.stroke()
    c.arc(-6, -108, 17, 0, 6.28); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    c.arc(-6, -112, 18, math.pi, 0); rgb(c, RED); c.fill(); c.rectangle(-28, -114, 18, 5); c.fill()
    c.arc(-12, -106, 2.5, 0, 6.28); rgb(c, INK); c.fill()
    # delivery box
    rounded(c, 10, -98, 46, 44, 5); rgb(c, (0.98, 0.75, 0.2)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    if box_open > 0:
        c.save(); c.translate(10, -98); c.rotate(-1.7 * box_open); c.rectangle(0, -4, 46, 6); rgb(c, (0.98, 0.75, 0.2)); c.fill_preserve(); rgb(c, INK); c.stroke(); c.restore()
    c.restore()

def phone(c, t):
    rounded(c, PX0 - 16, PY0 - 16, PX1 - PX0 + 32, PY1 - PY0 + 32, 36); rgb(c, (0.12, 0.12, 0.14)); c.fill()
    # stand
    c.move_to((PX0 + PX1) / 2 + 60, PY1); c.line_to((PX0 + PX1) / 2 + 120, TT); c.set_line_width(14); rgb(c, (0.3, 0.3, 0.33)); c.stroke()
    c.save(); rounded(c, PX0, PY0, PX1 - PX0, PY1 - PY0, 22); c.clip()
    c.rectangle(PX0, PY0, PX1 - PX0, PY1 - PY0); rgb(c, (0.86, 0.93, 0.84)); c.fill()
    cx, cy = (PX0 + PX1) / 2, (PY0 + PY1) / 2 + 40
    zm = 1 + 1.3 * smooth(seg(t, 2.3, 3.2)) * (1 - smooth(seg(t, 10.8, 11.4)))
    c.save(); c.translate(cx, cy); c.scale(zm, zm)
    # map: roads + blocks
    for gx in range(-3, 4):
        c.rectangle(gx * 110 - 12, -400, 24, 800); rgb(c, WHITE); c.fill()
    for gy in range(-3, 4):
        c.rectangle(-400, gy * 110 - 12, 800, 24); rgb(c, WHITE); c.fill()
    # YOU house
    c.move_to(-26, 8); c.line_to(-26, -18); c.line_to(0, -38); c.line_to(26, -18); c.line_to(26, 8); c.close_path()
    rgb(c, (0.2, 0.45, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    zfx.font(c, 16); c.move_to(-17, 28); rgb(c, INK); c.show_text("YOU")
    # courier dot circling the block (inside the phone)
    in_phone = t < 5.0 or t >= 11.2
    if in_phone:
        a = t * 2.2
        x, y = math.cos(a) * 110, math.sin(a) * 110
        if 3.7 <= t < 5.0: x, y = 0, 110       # stops when yelled at
        scooter(c, x, y + 10, 0.42 / 1.0, -1 if math.sin(a) > 0 else 1, wave=1.0 if 4.2 <= t < 5.0 else 0)
    c.restore()
    # top banner
    c.rectangle(PX0, PY0, PX1 - PX0, 150); rgb(c, WHITE); c.fill()
    zfx.font(c, 28); rgb(c, (0.4, 0.4, 0.45)); c.move_to(PX0 + 22, PY0 + 46); c.show_text("Your pizza is")
    show_eta = t < 11.2 or t >= 13.4
    if show_eta:
        zfx.font(c, 50); rgb(c, RED); c.move_to(PX0 + 18, PY0 + 112); c.show_text("2 min away")
    # rating screen
    if 11.2 <= t < 13.4:
        c.rectangle(PX0, PY0, PX1 - PX0, PY1 - PY0); rgb(c, WHITE); c.fill()
        zfx.font(c, 34); rgb(c, INK); c.move_to(PX0 + 30, PY0 + 150); c.show_text("Rate your")
        c.move_to(PX0 + 30, PY0 + 196); c.show_text("driver:")
        zfx.font(c, 50); rgb(c, (0.95, 0.75, 0.1)); c.move_to(PX0 + 22, PY0 + 280); c.show_text("★★★★★")
        rounded(c, PX0 + 30, PY1 - 130, PX1 - PX0 - 60, 80, 40)
        rgb(c, RED if t < 13.0 else (0.75, 0.15, 0.1)); c.fill()
        zfx.font(c, 30); rgb(c, WHITE); c.move_to(PX0 + 52, PY1 - 78); c.show_text("ORDER AGAIN")
    c.restore()
    rounded(c, PX0 - 16, PY0 - 16, PX1 - PX0 + 32, PY1 - PY0 + 32, 36); rgb(c, INK); c.set_line_width(7); c.stroke()

def courier_out(c, t):
    """courier outside the phone: 5.0–11.2"""
    if not (5.0 <= t < 11.2): return None
    sx, sy = (PX0 + PX1) / 2 + 40, (PY0 + PY1) / 2 + 150
    if t < 6.0:   # drives out of the screen, grows, drops to the table
        k = smooth(seg(t, 5.0, 6.0))
        x = lerp(sx, PX1 + 70, k); y = lerp(sy, TT, k) - math.sin(k * math.pi) * 80; s = lerp(0.42, 1.0, k)
    elif t < 6.8:
        k = smooth(seg(t, 6.0, 6.8)); x = lerp(PX1 + 70, 660, k); y = TT; s = 1.0
    elif t < 10.4:
        x, y, s = 660, TT, 1.0
    else:   # back into the phone
        k = smooth(seg(t, 10.4, 11.2)); x = lerp(660, sx, k); y = lerp(TT, sy, k) - math.sin(k * math.pi) * 80; s = lerp(1.0, 0.3, k)
    f = 1 if t < 10.4 else -1
    bo = smooth(seg(t, 7.0, 7.4)) * (1 - smooth(seg(t, 8.0, 8.3)))
    scooter(c, x, y, s * 1.4, f, box_open=bo, wave=1.0 if 9.0 <= t < 10.4 else 0)
    return (x, y, s)

def tiny_pizza(c, x, y, r=9):
    c.arc(x, y, r, 0, 6.28); rgb(c, (0.95, 0.75, 0.35)); c.fill_preserve(); rgb(c, INK); c.set_line_width(2.5); c.stroke()
    c.arc(x, y, r * 0.7, 0, 6.28); rgb(c, (0.9, 0.3, 0.2)); c.fill()
    for a in (0.5, 2.4, 4.2): c.arc(x + math.cos(a) * r * 0.35, y + math.sin(a) * r * 0.35, r * 0.15, 0, 6.28); rgb(c, (0.98, 0.95, 0.85)); c.fill()

def tip_card(c, x, y, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rounded(c, -110, -150, 220, 130, 12); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    zfx.font(c, 34); rgb(c, INK); c.move_to(-48, -106); c.show_text("TIP?")
    zfx.font(c, 24)
    for i, s in enumerate(("20%", "25%", "30%")):
        rounded(c, -98 + i * 68, -82, 60, 44, 8); rgb(c, (0.95, 0.9, 0.6) if i == 2 else (0.92, 0.92, 0.94)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
        c.move_to(-90 + i * 68, -52); c.show_text(s)
    c.restore()

def zig_pose(t):
    w = waiting(t)
    p = dict(DEFAULT); p.update(dict(x=ZX, face=-1, lLh=86, lLk=-84, lRh=82, lRk=-80))
    if w > 0:
        p.update(dict(lean=24 * w, tilt=18 * w, eyes="tiny" if w > 0.5 else "open", mouth="frown", aRs=60, aRe=30, aLs=40, aLe=60, handR="relax", curl="droop", curl_t=-9 if t < 2 else 13.6))
        if w < 1: p["lean"] = 24 * w
    if 2.0 <= t < 3.7:      # perks up, zooms the map
        p.update(dict(eyes="open", mouth="flat", lean=8))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (PX1 + 10, PY1 - 140)); p["handR"] = "point"
    elif 3.7 <= t < 5.0:    # yells at the phone
        p.update(dict(eyes="squeeze", mouth="gape", mopen=0.9, lean=14, aRs=120, aRe=20, aLs=110, aLe=20, handR="fist", handL="fist", curl="excl", curl_t=3.7))
    elif 5.0 <= t < 7.0:    # stunned – courier on the table
        p.update(dict(eyes="wide", esc=1.4, mouth="o", lean=-6, aRs=30, aRe=40, aLs=20, aLe=40))
    elif 7.0 <= t < 9.0:    # receives the coin pizza on his fingertip
        p.update(dict(eyes="wide", mouth="flat", lean=6))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (720, TT - 130)); p["handR"] = "point"
    elif 9.0 <= t < 10.6:   # TIP? – deadpan
        p.update(dict(eyes="smug", lid=0.6, mouth="flat", lean=2))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (740, TT - 140)); p["handR"] = "point"
    elif 10.6 <= t < 12.4:  # eats it – one gulp
        p.update(dict(eyes="happy" if t >= 11.8 else "open", mouth="o" if t < 11.8 else "flat", lean=4))
        tgt = (lerp(740, ZX - 60, smooth(seg(t, 10.6, 11.6))), lerp(TT - 140, TT - 330, smooth(seg(t, 10.6, 11.6))))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", tgt); p["handR"] = "point"
    elif 12.4 <= t < 13.6:  # still hungry – ORDER AGAIN
        p.update(dict(eyes="open", mouth="frown", lean=10))
        p["aRs"], p["aRe"] = zig.arm_ik(p, FLOOR, "R", (PX1 - 60, PY1 - 90 + (8 if 12.95 <= t < 13.1 else 0))); p["handR"] = "point"
    return p

def cobweb(c, zi, w):
    if w <= 0.02: return
    hx, hy = zi["head"]
    c.save(); c.set_source_rgba(0.35, 0.35, 0.4, 0.75 * w); c.set_line_width(2.5)
    ax, ay = hx - 10, hy - 140   # from the curl up to the window frame corner
    for i in range(6):
        c.move_to(ax, ay); c.line_to(ax + (i - 2.5) * 40 * w, ay - 160 * w); c.stroke()
    for r in (40, 80, 120):
        rr = r * w; c.move_to(ax - rr * 0.8, ay - rr); c.curve_to(ax - rr * 0.3, ay - rr * 0.8, ax + rr * 0.3, ay - rr * 0.8, ax + rr * 0.8, ay - rr); c.stroke()
    # web from elbow to table
    c.move_to(hx - 90, hy + 220); c.line_to(hx - 160, TT); c.move_to(hx - 90, hy + 220); c.line_to(hx - 60, TT); c.stroke()
    c.restore()

SHOTS = [(0.0, (1.4, 590, 1010)), (2.2, (1.4, 590, 1010)), (2.8, (1.75, 470, 930)), (4.6, (1.75, 500, 930)),
         (5.2, (1.45, 620, 1000)), (10.6, (1.45, 620, 1000)), (11.2, (1.6, 530, 960)), (13.3, (1.6, 530, 960)),
         (13.9, (1.4, 590, 1010)), (99, (1.4, 590, 1010))]
def cam(t):
    for (a, A), (b, B) in zip(SHOTS, SHOTS[1:]):
        if a <= t < b:
            k = smooth(seg(t, a, b)); return tuple(lerp(x, y, k) for x, y in zip(A, B))
    return SHOTS[-1][1]

def frame(c, t):
    z, cx, cy = cam(t)
    sh = 8 if (3.7 <= t < 4.1) else 0
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx + math.sin(t * 90) * sh, -cy)
    kitchen(c, t)
    zi = zig.draw(c, zig_pose(t), FLOOR, t)
    phone(c, t)
    co = courier_out(c, t)
    # the coin-sized pizza
    if 7.4 <= t < 8.0 and co:
        k = smooth(seg(t, 7.4, 8.0)); tiny_pizza(c, lerp(co[0] + 30, 720, k), lerp(co[1] - 130, TT - 140, k))
    elif 8.0 <= t < 11.7:
        hx, hy = zi["handR"]; tiny_pizza(c, hx, hy - 14)
    if co and 9.0 <= t < 10.5:
        tip_card(c, co[0] - 10, co[1] - 160, back_out(seg(t, 9.0, 9.35)))
    cobweb(c, zi, waiting(t))
    # growl lines
    if waiting(t) > 0.5:
        for i in range(3):
            ph = (t * 1.6 + i / 3) % 1
            c.arc(ZX - 30, FLOOR - 340, 30 + ph * 50, -0.6, 0.6); c.set_source_rgba(0.1, 0.1, 0.12, 0.5 * (1 - ph)); c.set_line_width(4); c.stroke()
    zx, zy = zi["head"]
    zfx.bubble(c, zx - 140, zy - 190, "HEY!!", t, 3.8, 4.9, 64, (1, 0.9, 0.5))
    zfx.bubble(c, zx - 60, zy - 190, "…", t, 9.4, 10.4, 60)
    zfx.bubble(c, zx - 120, zy - 180, "gulp.", t, 11.8, 12.5, 50)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["When your food is", "'2 min away'… for an hour"], y0=130)

def render_png(t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); frame(cairo.Context(s), t); s.write_to_png(path)
def render_video(path, t0=0, t1=DUR):
    tmp = path.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    for i in range(int(round((t1 - t0) * FPS))):
        frame(c, t0 + i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, path)
    return rc
if __name__ == "__main__":
    if sys.argv[1] == "frames":
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e23_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
