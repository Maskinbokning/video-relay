"""ep45 recut: frame 0 = the dog launching at the FINISHED snowman (clear: snowman, dog, Stick), impact at ~0.6 s.
Then the original story; ends at Grandma's 'WALK!' wiggle → loops back into the launch."""
import sys, subprocess
import ep45
from stick import title_band
SHIFT = 0.6
DUR = ep45.LOOP + SHIFT          # 12.2
def frame(t):
    img = ep45.frame_core(t - SHIFT); title_band(img, ep45.TITLE); return img
def audio():
    ep45.audio()                  # writes audio.wav for the original 12.6 s timeline (pre-roll at 11.6–12.6)
    subprocess.run(["ffmpeg","-v","error","-y","-i","audio.wav","-filter_complex",
        f"[0]atrim={ep45.DUR-SHIFT}:{ep45.DUR},asetpts=PTS-STARTPTS[a];[0]atrim=0:{ep45.LOOP},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]",
        "-map","[o]","audio2.wav"],check=True)
    import os; os.replace("audio2.wav","audio.wav")
if __name__ == "__main__":
    ep45.main(frame, audio, DUR, "stick_ep45_dog_vs_snowman_v2.mp4")
