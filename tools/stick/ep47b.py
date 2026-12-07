"""ep47 final: tightened middle (user 19:06) + payback + loop (user 19:12: 'följ alla regler')."""
import subprocess, os
import ep47
from cartoon import main
from stick import title_band
PRE = 0.5
# (new_start, new_end, old_start, old_end)
MAP = [(0.0, 5.1, 0.0, 5.1), (5.1, 6.0, 5.1, 6.8), (6.0, 7.6, 6.8, 8.8), (7.6, 8.6, 8.8, 10.6), (8.6, 10.0, 10.6, 12.4),
       (10.0, 14.0, 12.4, 16.4)]
LOOP = MAP[-1][1]
DUR = LOOP + PRE
def old_t(t):
    if t >= LOOP: return t - DUR            # pre-roll: the dog dashes in for the nose again → frame 0
    for a, b, c, d in MAP:
        if a <= t < b: return c + (t - a) * (d - c) / (b - a)
    return MAP[-1][3]
def frame(t):
    img = ep47.frame_core(old_t(t)); title_band(img, ep47.TITLE); return img
def audio():
    ep47.audio()
    parts = []
    for i, (a, b, c, d) in enumerate(MAP):
        sp = (d - c) / (b - a)
        parts.append(f"[0]atrim={c}:{d},asetpts=PTS-STARTPTS,atempo={sp:.4f}[p{i}]")
    n = len(MAP)
    parts.append(f"[0]atrim=0:{PRE},asetpts=PTS-STARTPTS,volume=0.6[p{n}]")
    fc = ";".join(parts) + ";" + "".join(f"[p{i}]" for i in range(n + 1)) + f"concat=n={n+1}:v=0:a=1[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "audio.wav", "-filter_complex", fc, "-map", "[o]", "audio2.wav"], check=True)
    os.replace("audio2.wav", "audio.wav")
if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep47_dog_steals_snowman_v3.mp4")
