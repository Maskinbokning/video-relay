> ANIMALS AT WORK: läs status/AWA_MASTER_PROMPT.md före varje film (gäller tillsammans med tidigare regler; konflikter → fråga användaren först).

> **BARA STICK OCH ANIMALS AT WORK (malik) ÄR AKTIVA från 2026-12-05 kl 18.17 (användarens beslut: "pausa ALLT på alla kanaler förutom stickman och djuren").** ZIG, Angry Stickman, Impossible But True (ibt) och TRUE SCALE är PAUSADE: publicera inget för dem, varken från ready/ eller från reservfiler i Hämtade filer/Videos, och starta inte deras uppgifter. Animals at Work = YouTube (Malik-kanalen) + Facebook-sidan 61596732092876 + Instagram @impossiblebuttruehq. Stick = YouTube + Facebook + Instagram @sticklifedailyhq.

> **ANIMALS AT WORK (malik) KRÄVER GODKÄNNANDE (användarens beslut 5 dec kl 18.23: "vi vill se videon innan du publicerar dem").** Publicera malik bara om ready/<datum>/malik/KLAR finns. Finns där VANTAR_GODKANNANDE men inte KLAR är videon inte godkänd: publicera den inte, och ta aldrig djurvideor från reservfiler (AWA_*.mp4 i Hämtade filer) utan KLAR i repot.

# video-relay

Temporary hand-off for finished videos. Claude pushes a video here, the upload page fetches it, and the file is deleted once it has been uploaded. Nothing in this repository is meant to stay.

## Procedure (for Claude)

1. Attach the repository with `add_repo` (owner `Maskinbokning`, repo `video-relay`, access `push`), then `git clone --depth 1 https://github.com/Maskinbokning/video-relay /home/claude/video-relay`.
2. Copy the finished video in with a unique name, such as `zig_2026-11-29.mp4`. Run `git add`, `git commit`, then `git -c push.negotiate=true push origin HEAD`. Git accepts files up to 100 MB.
3. On the upload page, when the file dialog would normally open, do **not** click the select button. Run this JavaScript in the page instead:

```js
const r = await fetch('https://raw.githubusercontent.com/Maskinbokning/video-relay/main/FILNAMN.mp4?' + Date.now());
const b = await r.blob();
const f = new File([b], 'FILNAMN.mp4', {type: 'video/mp4'});
const dt = new DataTransfer(); dt.items.add(f);
const inp = document.querySelector('input[type=file]');
inp.files = dt.files;
inp.dispatchEvent(new Event('change', {bubbles: true}));
inp.dispatchEvent(new Event('input', {bubbles: true}));
```

   - **YouTube Studio:** open `.../videos/upload?d=ud`. The page already has an `input[type=file]`. The fetch was verified on 2026-11-28 and returned the full 9.5 MB file.
   - **Facebook and Instagram: does NOT work** (tested 2026-11-28). Meta's security rules block the fetch from GitHub. Don't try. Ask the user right away to pick the file there, giving them the file name and path.
3b. **YouTube: wait before clicking Publish (lesson from 2026-11-29).** If you click #done-button while the upload or the checks are still running, the video stays as a private **draft (Utkast)** and is NOT published. So:
   - Fill in title and description, then wait until the dialog shows "Uppladdningen är klar" AND "Kontrollerna har slutförts". Poll in short calls of at most 30 s each.
   - Don't navigate the Studio tab away while the upload is still running, or the upload is interrupted.
   - Then go #next-button x3 → PUBLIC → #done-button.
   - **Always verify afterwards** in the content list (studio.../videos/short or /videos/upload) that the row says "Offentlig" + "Publicerad". If it says "Utkast": "Redigera utkast" → #next-button x3 → PUBLIC → #done-button, and check again.
4. Once all platforms are published, run `git rm` on the file, commit and push, so the repository stays empty.
5. If something fails, for example a 404 caused by a short GitHub delay (wait 10 s and retry once), or the push being refused: fall back to asking the user to pick the file themselves.

## SLUTSTEG FÖR ALLA DAGLIGA KÖRNINGAR (obligatoriskt, från 2026-11-29)
When everything for the day is published AND checked in the list (YouTube "Offentlig", plus Facebook/Instagram where they apply), create the file `status/ÅÅÅÅ-MM-DD/<kanal>.txt` in this repo, with `<kanal>` = zig, stick, ibt, malik, truescale or angry. Write one line per platform with the link, then commit and push. The watchdog task reads these files: a channel without a file for today counts as NOT done and gets restarted automatically. Never create the file before everything really is published.

Platforms per channel (the user's decision, 2026-11-29):
- stick: YouTube + Facebook + Instagram. Instagram is paused while the account is locked by Instagram.
- zig: YouTube + Facebook
- ibt (Impossible But True): YouTube + Facebook + Instagram (@impossiblebuttruehq). Instagram added by the user 2026-11-30.
- malik: YouTube only
- truescale (Tiny): YouTube only
- angry (Angry Stickman, channel UCFzyocZVawAgl7ke1IkmOCw, authuser=1): YouTube only. Category Komedi, not for kids, altered content NO. Upload the thumbnail from meta.json, then post first_comment AS the channel (youtube.com/channel_switcher?authuser=1 → Angry Stickman) and pin it. Production guide + code: tools/angry/GUIDE.md (tools/ stays in the repo).

## WORKFLOW FROM 2026-11-30: PRODUCE THE DAY BEFORE, PUBLISH IN THE MORNING (the user's decision, 2026-11-29)
The user wants ALL videos to be finished before 08:00, so that only the uploads Claude cannot do on its own are left once the computer is started. The computer is switched off at night.

**PRODUCTION** happens in the afternoon or evening while the computer is on. The video made is for TOMORROW. DO NOT publish anything.
1. Make the video(s) following the channel's own rules.
2. Put each file in `ready/<TOMORROW>/<kanal>/<n>_<slug>.mp4`, where `<n>` is 1, 2 and so on.
3. Next to the files, add `ready/<TOMORROW>/<kanal>/meta.json`. It is a list with one object per video, using these keys:
   - `file`
   - `youtube_channel_id`
   - `youtube_title`
   - `youtube_description`
   - `altered_content`: "YES" or "NO"
   - `facebook_page`: the page name, or null
   - `facebook_caption`
   - `facebook_ai_label`: true or false
   - `instagram_account`: null if not used
   - `instagram_caption`
   - `first_comment`
4. Commit and push, then send the video to the user with SendUserFile.
5. Write `ready/<TOMORROW>/<kanal>/KLAR` last. It marks the production as complete.

**PUBLISHING** is done by the scheduled task "Morgonpublicering" at 08:07, or by the watchdog later.
- It publishes everything under `ready/<TODAY>/`.
- YouTube goes through the relay, following 3b: wait for the checks, then verify "Offentlig".
- Facebook and Instagram: the file is placed in Downloads, then the user picks it.
- Afterwards it writes `status/<TODAY>/<kanal>.txt` and deletes `ready/<TODAY>/<kanal>/`.

Channels and platforms: stick (2 videos/day), zig (2/day), ibt (1), malik (1), truescale (1), angry (1). Platforms per channel are listed above.
