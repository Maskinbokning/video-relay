"""ep47 tightened (user 7 dec 19:06: 'lite mer action, några sekunder blir sega'): same story, slow parts sped up."""
import subprocess, os
import ep47
from cartoon import main
from stick import title_band
# (new_start, new_end, old_start, old_end)
MAP = [(0.0, 5.1, 0.0, 5.1), (5.1, 6.0, 5.1, 6.8), (6.0, 7.6, 6.8, 8.8), (7.6, 8.6, 8.8, 10.6), (8.6, 10.0, 10.6, 12.4)]
DUR = MAP[-1][1]
def old_t(t):
    for a, b, c, d in MAP:
        if a <= t < b or (t >= b and (a, b, c, d) == MAP[-1]): return c + (t - a) * (d - c) / (b - a)
    return t
def frame(t):
    img = ep47.frame_core(old_t(t)); title_band(img, ep47.TITLE); return img
def audio():
    ep47.audio()
    parts = []
    for i, (a, b, c, d) in enumerate(MAP):
        sp = (d - c) / (b - a)
        parts.append(f"[0]atrim={c}:{d},asetpts=PTS-STARTPTS,atempo={sp:.4f}[p{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[p{i}]" for i in range(len(MAP))) + f"concat=n={len(MAP)}:v=0:a=1[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "audio.wav", "-filter_complex", fc, "-map", "[o]", "audio2.wav"], check=True)
    os.replace("audio2.wav", "audio.wav")
if __name__ == "__main__":
    main(frame, audio, DUR, "stick_ep47_dog_steals_snowman_v2.mp4")
