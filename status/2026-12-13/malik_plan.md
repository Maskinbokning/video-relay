# AWA 13 dec – VALD AV ANVÄNDAREN: "Katten i kassan"

## ⚠️ KVALITETSKRAV FÖRST (användaren 12 dec kl 12.01: "måste göra den i bra kvalitet, vi ser hur bra du kan göra med bl.a. Tiny… men djurfilmerna ser hemska ut, vi vet att du kan göra bra filmer")
Djurfilmen ska hålla SAMMA bildkvalitet som Tiny/TRUE SCALE: skarp, ren, inga suddiga eller blockiga partier, inga morfande tassar/ansikten.
1. ALDRIG canvas/MediaRecorder-vägen för slutfilen – den kodar om i webbläsaren med låg bithastighet och gör bilden suddig/blockig. Hämta originalklippen som mp4 (fetch(video.currentSrc) → <a download> → Hämtade filer, eller Flows nedladdningsknapp i högsta upplösning), staga dem och klipp i ffmpeg i sandlådan.
2. EN enda omkodning: ffmpeg scale=1080:1920:flags=lanczos, lätt unsharp=5:5:0.6, libx264 -crf 17 -preset slow, 30 fps, ljud aac 192k, loudnorm −14. Inga glitch-/pixeleffekter, ingen extra komprimering, ingen skärminspelning.
3. Bästa modellen krediterna räcker till: kolla Flows modellista. Finns en modell med högre kvalitet än Veo 3.1 Lite (t.ex. Gemini Omni Flash) – lägg huvudklippet (klipp 1, kroken) där, även om det ger färre reservtagningar.
4. Startbilderna (Nano Banana) i högsta upplösning, fotografisk prompt: "shot on iPhone 15 Pro, sharp focus, natural light, realistic fur texture, real store, no plastic look". Välj den skarpaste och mest verkliga av 4–6.
5. GRANSKA I FULL STORLEK innan leverans: ta ut 6 bildrutor i 1080x1920 och titta på varje – är pälsen skarp? ögonen tydliga? händer/tassar/ansikten hela? text skarp? Jämför med en Tiny-bildruta. Ser något suddigt, smetigt eller AI-konstigt ut: gör om den delen (ny tagning) eller klipp bort den. Leverera hellre en kortare skarp film än en längre dålig.
6. Skriv i slutmeddelandet vilken modell, upplösning och vilken kodning som användes.

Gäller körningen 12 dec 14:31 (M = 2026-12-13, ready/2026-12-13/malik/). Visa för godkännande (VANTAR_GODKANNANDE + SendUserMessage) – användaren valde idén själv 11 dec.

Regissörsmanus (verklighetstroget, ska INTE se AI-aktigt ut, roligt utan text):
Miljö: vanlig svensk/europeisk mataffär, kassa med rullband, lysrör, kunder i kö. Handhållen dokumentärkänsla, 9:16.
Katt: stor orange tabby i liten röd kassörsväst med namnskylt, sitter på pall bakom kassan.

KLIPP 1 (8 s, Veo 3.1 Lite, Bildrutor; gör startbild med Nano Banana först):
- 0–1 s: en hel blank färsk fisk glider redan fram på rullbandet mot katten (det roliga syns direkt – spärregeln).
- Katten slutar scanna mitt i rörelsen, stelnar, pupillerna vidgas, stirrar på fisken.
KLIPP 2 (8 s, start = sista bildruta från klipp 1):
- Katten tittar långsamt upp på kunden (kvinna ca 45, vinterjacka) – rak ögonkontakt.
- Utan att släppa blicken drar katten med en tass ner fisken under disken.
- Klipp/närbild på kunden: munnen öppen, helt chockad.
- Katten scannar lugnt nästa vara (beep) som om inget hänt.
Ljud: butiksljud, scanner-beep. Ingen dialog.
Text: "When the new cashier / has ONE weakness..."  Slut-CTA i beskrivning: "Tag someone who'd do the same 👇"
Krediter: 2 klipp + 3 reservtagningar. Bedöm varje tagning: syns fisken, ögonkontakten och kundens reaktion tydligt? Inga extra människor som poppar in, inga morfande händer/tassar.
Stomme (ny): överraskande beteende + reaktion. Inget fall, ingen "gör om det"-loop.
