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
   - **Facebook and Instagram:** first open the step that shows "Lägg till video" or "Välj från dator" without clicking it, then find the `input[type=file]` (accept contains `video`). If injection does not start the upload, fall back to asking the user to pick the file.
4. Once all platforms are published, run `git rm` on the file, commit and push, so the repository stays empty.
5. If something fails, for example a 404 caused by a short GitHub delay (wait 10 s and retry once), or the push being refused: fall back to asking the user to pick the file themselves.
