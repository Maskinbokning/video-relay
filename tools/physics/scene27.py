"""ZIG ep21 (VUXEN 4.0): 'Who parked like THIS?' — parking lot. REX parked 5 cm from ZIG's driver door. ZIG goes
paper-thin to squeeze in (door: clonk), climbs in through the roof hatch instead. REX arrives, presses his key fob and
his car folds into a suitcase; he carries it away. ZIG proudly presses HIS fob… and folds up with the car.
1080x1920 @30, 17.5 s (15 s story + 2.5 s follow card)."""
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
RCX, ZCX = 300, 790             # car centres (REX, ZIG)
GAPX = 545
ROOF = FLOOR - 500
ZCOL = (0.98, 0.55, 0.15); RCOL = (0.35, 0.45, 0.62)
zig = Char("zig", 1.35); rex = Char("rex", 1.35)

# ---------------- set ----------------
def lot(c, t):
    c.rectangle(-3000, -3000, 9000, 3000 + FLOOR); rgb(c, (0.8, 0.84, 0.88)); c.fill()
    # parking garage wall: pillars + sign
    for x in (-60, 1060):
        c.rectangle(x - 50, -500, 100, FLOOR + 500); rgb(c, (0.66, 0.7, 0.75)); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
        c.rectangle(x - 50, FLOOR - 700, 100, 40); rgb(c, YEL); c.fill()
    c.rectangle(-3000, FLOOR - 820, 9000, 30); rgb(c, (0.7, 0.74, 0.78)); c.fill()
    rounded(c, 380, FLOOR - 1010, 320, 120, 16); rgb(c, (0.15, 0.35, 0.75)); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    zfx.font(c, 80); rgb(c, WHITE); c.move_to(415, FLOOR - 920); c.show_text("P")
    zfx.font(c, 40); c.move_to(490, FLOOR - 935); c.show_text("LEVEL 2")
    # asphalt + bay lines
    c.rectangle(-3000, FLOOR - 40, 9000, 2000); rgb(c, (0.42, 0.44, 0.48)); c.fill()
    for x in (-200, GAPX, 1290):
        c.move_to(x, FLOOR - 40); c.line_to(x + (x - 540) * 0.25, FLOOR + 500); rgb(c, WHITE, 0.9); c.set_line_width(12); c.stroke()

def car_shape(c, cx, col, plate, lights=0.0, wind_alpha=0.4, hatch=0.0, inside=None):
    """front view car, wheels on FLOOR."""
    for dx in (-150, 150):
        rounded(c, cx + dx - 36, FLOOR - 95, 72, 95, 16); rgb(c, (0.15, 0.15, 0.17)); c.fill()
    # cabin
    c.move_to(cx - 205, FLOOR - 280); c.line_to(cx - 165, ROOF); c.line_to(cx + 165, ROOF); c.line_to(cx + 205, FLOOR - 280); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    def ws():
        c.move_to(cx - 180, FLOOR - 290); c.line_to(cx - 148, ROOF + 22); c.line_to(cx + 148, ROOF + 22); c.line_to(cx + 180, FLOOR - 290); c.close_path()
    ws(); rgb(c, (0.55, 0.7, 0.82)); c.fill()
    if inside:
        c.save(); ws(); c.clip(); inside(); c.restore()
    ws()
    c.set_source_rgba(0.6, 0.8, 0.95, wind_alpha); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
    c.move_to(cx - 60, ROOF + 50); c.line_to(cx - 110, FLOOR - 320); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(10); c.stroke()
    if hatch > 0:   # roof hatch flips up
        c.save(); c.translate(cx + 40, ROOF); c.rotate(-1.3 * hatch)
        rounded(c, -90, -14, 90, 14, 4); rgb(c, (0.25, 0.27, 0.3)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke(); c.restore()
    # body
    rounded(c, cx - 230, FLOOR - 285, 460, 215, 36); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(7); c.stroke()
    for d in (-1, 1):   # mirrors
        c.save(); c.translate(cx + d * 228, FLOOR - 300); c.scale(1, 0.7); c.arc(0, 0, 26, 0, 6.28); c.restore(); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        c.arc(cx + d * 150, FLOOR - 210, 36, 0, 6.28)
        rgb(c, (1, 1, 0.75) if lights > 0.5 else (0.95, 0.95, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        if lights > 0.5:
            for a in range(6):
                aa = a * 1.05
                c.move_to(cx + d * 150 + math.cos(aa) * 46, FLOOR - 210 + math.sin(aa) * 46); c.line_to(cx + d * 150 + math.cos(aa) * 66, FLOOR - 210 + math.sin(aa) * 66)
                rgb(c, YEL); c.set_line_width(5); c.stroke()
    rounded(c, cx - 80, FLOOR - 235, 160, 50, 10); rgb(c, (0.2, 0.2, 0.22)); c.fill()
    rounded(c, cx - 75, FLOOR - 160, 150, 46, 6); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    zfx.font(c, 30); e = c.text_extents(plate); c.move_to(cx - e.width / 2 - e.x_bearing, FLOOR - 126); rgb(c, INK); c.show_text(plate)

def folding(c, cx, k, draw):
    sx = lerp(1, 0.3, ease_in(k)); sy = lerp(1, 0.22, ease_in(k))
    c.save(); c.translate(cx, FLOOR); c.scale(sx, sy); c.translate(-cx, -FLOOR)
    # accordion creases
    draw()
    if k > 0:
        for i in range(-3, 4):
            c.move_to(cx + i * 60, ROOF); c.line_to(cx + i * 60, FLOOR); rgb(c, INK, 0.5 * k); c.set_line_width(5); c.stroke()
    c.restore()

def suitcase(c, x, y, col, plate):
    """y = bottom."""
    c.save(); c.translate(x, y)
    c.arc(0, -120, 26, math.pi, 0); rgb(c, INK); c.set_line_width(10); c.stroke()
    rounded(c, -90, -120, 180, 120, 16); rgb(c, col); c.fill_preserve(); rgb(c, INK); c.set_line_width(6); c.stroke()
    for d in (-1, 1): c.arc(d * 55, -70, 14, 0, 6.28); rgb(c, (0.95, 0.95, 0.9)); c.fill_preserve(); rgb(c, INK); c.set_line_width(4); c.stroke()
    rounded(c, -34, -42, 68, 22, 4); rgb(c, WHITE); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    zfx.font(c, 14); e = c.text_extents(plate); c.move_to(-e.width / 2 - e.x_bearing, -26); c.show_text(plate)
    for d in (-1, 1): rounded(c, d * 60 - 12, -6, 24, 12, 4); rgb(c, (0.15, 0.15, 0.17)); c.fill()
    c.restore()

def fob(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rounded(c, -14, -26, 28, 40, 8); rgb(c, (0.2, 0.2, 0.22)); c.fill_preserve(); rgb(c, INK); c.set_line_width(3); c.stroke()
    c.arc(0, -12, 6, 0, 6.28); rgb(c, (0.9, 0.25, 0.2)); c.fill()
    c.restore()

# ---------------- ZIG ----------------
def zig_state(t):
    """returns (pose, floor_y, xsqueeze, behind_car)"""
    p = dict(DEFAULT); p.update(dict(face=-1, eyes="happy", mouth="smile"))
    fl = FLOOR; sq = 1.0; behind = False
    if t < 1.4:   # walks in, twirling keys
        p["x"] = lerp(1010, 820, seg(t, 0, 1.4)); walk(p, t * 9, 22, 0.4)
        p["aRs"], p["aRe"], p["handR"] = 70, 60, "grab"
    elif t < 2.4:   # sees the gap
        p["x"] = lerp(820, GAPX + 20, smooth(seg(t, 1.9, 2.4)))
        if t >= 1.9: walk(p, t * 9, 16)
        p.update(dict(eyes="wide", esc=1.3, mouth="o")); p["aRs"], p["aRe"], p["handR"] = 40, 30, "grab"
    elif t < 2.9:   # sucks it in – paper thin
        k = seg(t, 2.4, 2.9); p["x"] = GAPX + 20 * (1 - k); sq = lerp(1, 0.2, ease_out(k))
        p.update(dict(eyes="squeeze", mouth="squish", aRs=5, aRe=0, aLs=5, aLe=0))
    elif t < 4.0:   # inside the gap
        k = smooth(seg(t, 2.9, 3.3)); p["x"] = GAPX; sq = 0.2; behind = True
        fl = FLOOR - 40 * k; p["zs"] = 1 - 0.1 * k
        p.update(dict(eyes="squeeze", mouth="squish", aRs=5, aRe=0, aLs=5, aLe=0))
        if t >= 3.5: p.update(dict(eyes="dizzy" if t > 3.6 else "wide"))
    elif t < 4.6:   # pops back out
        k = seg(t, 4.0, 4.35); p["x"] = lerp(GAPX, GAPX + 140, smooth(seg(t, 4.0, 4.6))); sq = lerp(0.2, 1, back_out(k))
        p.update(dict(eyes="squeeze", mouth="frown", curl="droop", curl_t=4.0))
    elif t < 5.2:   # looks up at the roof – idea
        p["x"] = GAPX + 140; p.update(dict(eyes="smug", lid=0.3, mouth="smug", lookY=-0.8, aRs=150, aRe=10, handR="point"))
    elif t < 6.2:   # hops on hood then roof
        k1 = seg(t, 5.2, 5.6); k2 = seg(t, 5.8, 6.2)
        p["x"] = lerp(GAPX + 140, ZCX - 60, smooth(seg(t, 5.2, 6.2)))
        fl = FLOOR - 285 * smooth(k1) - 215 * smooth(k2) - math.sin(k1 * math.pi) * 90 - math.sin(k2 * math.pi) * 90
        p.update(dict(eyes="happy", mouth="big", lLh=30, lLk=-50, lRh=-20, lRk=-40, aRs=150, aRe=20, aLs=140, aLe=20))
    elif t < 6.7:   # on the roof, opens the hatch
        p["x"] = ZCX - 60; fl = ROOF; p.update(dict(eyes="happy", mouth="smile", aRs=100, aRe=60, handR="grab"))
        p["aRs"], p["aRe"] = zig.arm_ik(p, fl, "R", (ZCX - 40, ROOF - 10))
    elif t < 7.3:   # drops in
        k = ease_in(seg(t, 6.7, 7.3)); p["x"] = ZCX; fl = lerp(ROOF, FLOOR + 180, k); behind = t > 6.85
        p.update(dict(eyes="happy", mouth="big", aRs=170, aRe=0, aLs=170, aLe=0, face=1))
    else:   # seated inside, visible through the windshield
        behind = True; p["x"] = ZCX; fl = FLOOR + 180 + (math.sin((t - 7.3) * 18) * 10 * (1 - seg(t, 7.3, 7.7)))
        p.update(dict(view="front", eyes="happy", mouth="smile", aRs=10, aRe=5, aLs=10, aLe=5))
        if 7.6 <= t < 9.0: p.update(dict(eyes="smug", lid=0.4, mouth="smug"))
        elif 9.0 <= t < 11.3: p.update(dict(eyes="wide", esc=1.4, mouth="gape", mopen=0.6, look=-0.8))
        elif 11.3 <= t < 12.6:
            p.update(dict(eyes="smug", lid=0.3, mouth="grin", aRs=150, aRe=40, handR="grab"))
    return p, fl, sq, behind

def zig_info(t):
    p, fl, sq, behind = zig_state(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); return zig.draw(cairo.Context(s), p, fl, t)

def draw_zig(c, t):
    p, fl, sq, behind = zig_state(t)
    if t >= 12.4: return None
    if sq != 1.0:
        c.save(); c.translate(p["x"], 0); c.scale(sq, 1); c.translate(-p["x"], 0)
    zi = zig.draw(c, p, fl, t)
    if sq != 1.0: c.restore()
    return zi

# ---------------- REX ----------------
def rex_pose(t):
    p = dict(DEFAULT); p.update(dict(face=1, eyes="happy", mouth="whistle"))
    if t < 7.4: return None
    if t < 8.6:
        p["x"] = lerp(-180, RCX - 10, seg(t, 7.4, 8.6)); walk(p, t * 9, 22, 0.6)
    elif t < 9.9:
        p["x"] = RCX - 10; p.update(dict(view="front", eyes="smug", lid=0.3, mouth="smug", aRs=120, aRe=50, handR="grab"))
    elif t < 10.4:
        k = math.sin(seg(t, 9.9, 10.4) * math.pi); p["x"] = RCX - 10; p["lean"] = 40 * k
        p["aRs"], p["aRe"] = rex.arm_ik(p, FLOOR, "R", (RCX + 50, lerp(FLOOR - 300, FLOOR - 140, k))); p["handR"] = "grab"
    else:
        p["x"] = lerp(RCX - 10, -260, seg(t, 10.4, 11.8)); p["face"] = -1; walk(p, t * 9, 22, 0.7)
        p["aRs"], p["aRe"], p["handR"] = 10, 5, "grab"
    return p

def frame(c, t):
    z, cx, cy = 1.15, 545, 1030
    g = smooth(seg(t, 2.2, 2.7)) * (1 - smooth(seg(t, 4.0, 4.5))); z += 0.3 * g; cx = lerp(cx, GAPX, g); cy -= 60 * g
    u = smooth(seg(t, 5.0, 5.6)) * (1 - smooth(seg(t, 7.0, 7.6))); cy -= 150 * u; z -= 0.05 * u
    if 11.2 <= t < 12.6: u = smooth(seg(t, 11.2, 11.7)); z += 0.3 * u; cx += 250 * u; cy -= 40 * u
    elif 12.6 <= t: u = smooth(seg(t, 13.1, 13.6)); z = lerp(1.45, 1.6, u); cx = lerp(795, 790, u); cy = lerp(990, 1290, u)
    sh = 10 if (3.45 <= t < 3.65) else 0
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx + math.sin(t * 90) * sh, -cy)
    lot(c, t)
    # REX car
    rk = seg(t, 9.1, 9.75)
    if t < 9.75:
        folding(c, RCX, rk, lambda: car_shape(c, RCX, RCOL, "REX 007", lights=1.0 if (8.85 <= t < 9.0 or 9.05 <= t < 9.15) else 0, wind_alpha=0.85))
    if 9.75 <= t < 9.95: suitcase(c, RCX, FLOOR, RCOL, "REX 007")
    rp = rex_pose(t)
    zstate = zig_state(t)
    behind = zstate[3]
    zi = None
    if behind and t < 6.85: zi = draw_zig(c, t)
    # ZIG car
    zk = seg(t, 12.55, 13.2)
    hatch = smooth(seg(t, 6.3, 6.6)) * (1 - smooth(seg(t, 7.3, 7.6)))
    if t < 13.2:
        ins = (lambda: draw_zig(c, t)) if (t >= 6.85 and t < 12.6) else None
        folding(c, ZCX, zk, lambda: car_shape(c, ZCX, ZCOL, "ZIG 1", lights=1.0 if (12.3 <= t < 12.42 or 12.46 <= t < 12.55) else 0,
                                                 wind_alpha=0.3 if t >= 6.8 else 0.85, hatch=hatch, inside=ins))
        if ins: zi = zig_info(t)
    if not behind: zi = draw_zig(c, t)
    if 6.85 <= t < 7.3:   # upper body still above the roof while dropping in
        c.save(); c.rectangle(-2000, -3000, 5000, 3000 + ROOF + 4); c.clip(); draw_zig(c, t); c.restore()
    # door clonk in the gap
    if 3.45 <= t < 3.9:
        c.move_to(GAPX + 25, FLOOR - 270); c.line_to(GAPX - 22, FLOOR - 250); c.line_to(GAPX - 22, FLOOR - 120); c.line_to(GAPX + 25, FLOOR - 100)
        rgb(c, ZCOL); c.fill_preserve(); rgb(c, INK); c.set_line_width(5); c.stroke()
        zfx.bubble(c, GAPX, FLOOR - 420, "CLONK", t, 3.45, 4.1, 50, (1, 0.9, 0.5))
    # REX + his suitcase
    if rp:
        ri = rex.draw(c, rp, FLOOR, t)
        if 8.6 <= t < 9.9: fob(c, ri["handR"][0], ri["handR"][1] - 10, 1.2)
        if t >= 10.1:
            hx, hy = ri["handR"]; suitcase(c, hx, hy + 150, RCOL, "REX 007")
        elif 9.95 <= t < 10.1: suitcase(c, RCX, FLOOR, RCOL, "REX 007")
        zfx.bubble(c, ri["head"][0] + 70, ri["head"][1] - 180, "fwee~", t, 7.6, 8.6, 46)
        zfx.bubble(c, ri["head"][0] + 60, ri["head"][1] - 180, "beep beep", t, 8.8, 9.6, 40)
    if 9.75 <= t < 10.3: zfx.puff(c, RCX, FLOOR - 80, t, 9.75, 180)
    # ZIG's fob (through the windshield)
    if zi and 11.3 <= t < 12.6:
        fob(c, zi["handR"][0], zi["handR"][1] - 20, 1.3)
    if zi:
        zx, zy = zi["head"]
        zfx.bubble(c, zx - 20, zy - 170, "?", t, 1.5, 2.3, 80)
        zfx.bubble(c, zx + 30, zy - 170, "!", t, 4.6, 5.2, 80)
        zfx.bubble(c, zx + 20, zy - 200, "beep beep", t, 12.2, 12.6, 40)
    # ZIG's car becomes a suitcase … with ZIG
    if t >= 13.2:
        k = seg(t, 13.55, 13.85)
        if k > 0:
            c.save(); c.rectangle(ZCX - 300, FLOOR - 1000, 600, 1000 - 190); c.clip()
            p = dict(DEFAULT); p.update(dict(view="front", x=ZCX, eyes="squeeze", mouth="squish", curl="droop", curl_t=13.9, zs=0.42,
                                             aRs=10, aRe=5, aLs=10, aLe=5))
            zig.draw(c, p, FLOOR + 60 - 130 * back_out(k), t); c.restore()
        wob = math.sin(t * 30) * 0.05 * (1 - seg(t, 13.2, 13.6))
        c.save(); c.translate(ZCX, FLOOR); c.rotate(wob); c.translate(-ZCX, -FLOOR); c.translate(ZCX, FLOOR); c.scale(1.6, 1.6); c.translate(-ZCX, -FLOOR); suitcase(c, ZCX, FLOOR, ZCOL, "ZIG 1"); c.restore()
    if 13.2 <= t < 13.7: zfx.puff(c, ZCX, FLOOR - 80, t, 13.2, 200)
    c.restore()
    rg = cairo.RadialGradient(W / 2, H * 0.5, H * 0.3, W / 2, H * 0.5, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0.05, 0.08, 0.1, 0.2)
    c.rectangle(0, 0, W, H); c.set_source(rg); c.fill()
    S7.follow_outro(c, t + (18.6 - STORY))
    caption(c, t, ["Who parks", "like THIS?"], y0=130)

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
        for t in map(float, sys.argv[2:]): render_png(t, f"out/e21_{t:05.2f}.png")
    else: print(render_video(sys.argv[2]))
