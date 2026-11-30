# ANGRY STICKMAN – production guide (for Claude)

Channel: Angry Stickman, @AngryStickmanFuse, channel id UCFzyocZVawAgl7ke1IkmOCw, Google account authuser=1 (YouTube only).
Slogan: "Small problems. BIG reactions." Star: THE FUSE. Launch kit with brand rules + 30-day calendar: https://claude.ai/artifact/3zC2i9udLaR6hKp7WFRMjR (read it with the Claude_Docs tools; doc id 182e7828-5470-456a-88bf-f39017a4872c).
logg.json lists published episodes; always take the next calendar day and update logg.json.

## Setup in a fresh container
```
mkdir -p /home/claude/angry /home/claude/facts
cp -r tools/angry/* /home/claude/angry/ && cp tools/angry/fxlib.py /home/claude/facts/
pip install piper-tts --break-system-packages
cd /home/claude/facts && curl -L -o r.tgz https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-ryan-high.tar.gz && tar xzf r.tgz   # gives en-us-ryan-high.onnx (+ .json)
```
Font: /usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf.

## GROWTH LOOP – do this FIRST every run (the user's instruction, 2026-11-30)
Goal: more subscribers. Each run, before making anything:
1. Check the past 7 days in YouTube Studio (built-in browser, authuser=1). For every Short, open studio.youtube.com/video/<id>/analytics/tab-overview/period-default?authuser=1 and note views, watch time (hours → average seconds watched and % of length), "Stannade kvar och tittade" %, likes and new subscribers. The ids are in logg.json; add any that are missing.
2. Rank the episodes and update tools/angry/resultat.md: one row per episode, then a short list of what works and what doesn't, plus what the winners have in common (length, the type of hook in second 0, topic, pace, explosion, twist, title, thumbnail).
3. Back what works. If the next calendar day looks like a loser, swap it with a later calendar day or a Story-pool idea that resembles the winners. Note the swap in logg.json and never repeat an episode. Use the best-performing episode's script as the template, and match the winners' title and thumbnail style.
4. Always open with an exciting start: the absurd thing is visible AND happening in frame 0, with no calm intro. Render 0.0 / 0.3 / 0.6 / 1.0 and ask yourself honestly whether frame 0 would stop the scroll. If it wouldn't, redo the opening.
5. Make at least ONE concrete improvement over the previous episode based on the stats, and write it in logg.json ("improvement").
6. In the final report: the week's best and worst episode with numbers, what you backed or improved and why.

## Character rules (NEVER redesign)
- fuse.py = flame + STATES (calm, annoyed, angry, furious, shocked, exhausted). perf.py = char2() rig + face2() parametric face (brows bL/bR, eyes eo/scl/pr/lx/ly, mouth mo/mw/mc/mt/teeth/tongue/lick, vein).
- White round head, black stick body, round fists, chunky feet, flame on a short fuse at the top centre. Flame never covers the face. No accessories.
- Signature: instant calm after the explosion, closed-eye smile, he pinches the flame small, soft "ding", line "Never mind."

## Episode recipe (copy ep01/ep01.py as the template; ep02 shows the outdoor version)
1. 0–1 s: the absurd/funny thing is already visible (hook). Bright scene, character big (zoom 2.4–3.0, close-ups 3.3–4.2).
2. Setup → problem → 3 escalations → anticipation (squash, twitch, pause) → exaggerated explosion (stompR/stompL, red face, rays, shake) → instant calm "Never mind." → twist in the last 2 s that sets up the next video.
3. Keyframes with key()/cut(); procedural life (breathing, blinks, brow twitch, tremble); lip-sync from voice.json envelope; burnt-in English subtitles (Poppins, white with black stroke; the shout in yellow).
4. Voice: Piper en-us-ryan-high, one line at a time (see ep01 / ep02 shell gen() with asetrate pitch tweaks); voice.py builds voice.npy + voice.json; sfx.py mixes Snd effects + voice. ffmpeg aac 192k, loudnorm -14.
5. 13–25 s, 1080x1920, 30 fps. Render `python3 epNN.py frames t1 t2 ...` (contact sheet /tmp/sheet.png) and LOOK before `render`.
6. Thumbnail 1280x720: dark left half with yellow 2-line hook text, explosion frame cropped on the right (see thumbnail code in ep01/ep02 history: render(t) crop (90,300,990,1806) -> 430x720).
7. meta.json: youtube_channel_id UCFzyocZVawAgl7ke1IkmOCw, youtube_title "<Situation>... | Angry Stickman #shorts", youtube_description (hook line, "Episode NN of Angry Stickman. Small problems. BIG reactions.", "New episode every day. Subscribe before he explodes.", hashtags #shorts #angrystickman #thefuse #animation #funny #<topic> #relatable #cartoon), altered_content "NO", facebook_page null, instagram_account null, first_comment (a question inviting ideas), plus "thumbnail": "<file>.png", "category": "Komedi", "pin_first_comment": true.
