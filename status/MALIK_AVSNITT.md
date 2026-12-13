## ⚠️ LÄRDOMAR 13 DEC (läs först)
- Kassörskan (K9Xhz2CDHkQ) publicerades 12 dec 22:12 → bara 2 visningar efter 15 h. Publicera ALDRIG djurvideor på kvällen. Godkänd video läggs med KLAR i ready/<datum>/malik/ och går ut med morgonpubliceringen kl 08.
- Stick-statistiken 13 dec (gäller även djuren): bildruta 0 ska visa en DIREKT BEGRIPLIG spänning, alltså djuret mitt i det mänskliga misstaget med orsaken synlig i samma bild. Inget lugnt läge, inget kaos utan sammanhang.
- Bäst hittills: katt-baristan 6 433 visningar, stolen ("He leaned back ONE inch too far") 3 120. Båda är en kort, tydlig vardagsmiss som syns direkt. Gör mer sådant.
- Procent i Studio: siffran står OVANFÖR etiketten. Första procenten efter "Vad tittarna gjorde" = STANNADE.

## ⚠️ KVALITETSKRAV FÖRST (användaren 12 dec kl 12.01: "måste göra den i bra kvalitet, vi ser hur bra du kan göra med bl.a. Tiny… men djurfilmerna ser hemska ut, vi vet att du kan göra bra filmer")
Djurfilmen ska hålla SAMMA bildkvalitet som Tiny/TRUE SCALE: skarp, ren, inga suddiga eller blockiga partier, inga morfande tassar/ansikten.
1. ALDRIG canvas/MediaRecorder-vägen för slutfilen – den kodar om i webbläsaren med låg bithastighet och gör bilden suddig/blockig. Hämta originalklippen som mp4 (fetch(video.currentSrc) → <a download> → Hämtade filer, eller Flows nedladdningsknapp i högsta upplösning), staga dem och klipp i ffmpeg i sandlådan.
2. EN enda omkodning: ffmpeg scale=1080:1920:flags=lanczos, lätt unsharp=5:5:0.6, libx264 -crf 17 -preset slow, 30 fps, ljud aac 192k, loudnorm −14. Inga glitch-/pixeleffekter, ingen extra komprimering, ingen skärminspelning.
3. Bästa modellen krediterna räcker till: kolla Flows modellista. Finns en modell med högre kvalitet än Veo 3.1 Lite (t.ex. Gemini Omni Flash) – lägg huvudklippet (klipp 1, kroken) där, även om det ger färre reservtagningar.
4. Startbilderna (Nano Banana) i högsta upplösning, fotografisk prompt: "shot on iPhone 15 Pro, sharp focus, natural light, realistic fur texture, real store, no plastic look". Välj den skarpaste och mest verkliga av 4–6.
5. GRANSKA I FULL STORLEK innan leverans: ta ut 6 bildrutor i 1080x1920 och titta på varje – är pälsen skarp? ögonen tydliga? händer/tassar/ansikten hela? text skarp? Jämför med en Tiny-bildruta. Ser något suddigt, smetigt eller AI-konstigt ut: gör om den delen (ny tagning) eller klipp bort den. Leverera hellre en kortare skarp film än en längre dålig.
6. Skriv i slutmeddelandet vilken modell, upplösning och vilken kodning som användes.

# Malik Ravel – gjorda avsnitt (läs INNAN du skriver ett nytt; upprepa aldrig premiss)
- Ep. 1 "The Price of Loyalty" – förlorar allt för ett telefonsamtal från Dre (lojalitet).
- Ep. 2 "The Envelope" – hittar $10,000 i bilen och lämnar tillbaka (ärlighet, hittade pengar).
- (E003 "The Wallet" – $3,000 i regnet, lämnar tillbaka. AVPUBLICERAD: kopia av Ep. 2. Hittade pengar/plånbok/kuvert är FÖRBRUKAT.)
- Ep. 4 "The Signature" – Kincaid erbjuder $50,000 för att Malik ska skylla på Dre; Malik river checken (lojalitet mot pengar, mutor).
Förbrukade premisser: hittade pengar, lämna tillbaka pengar, muta för att svika Dre, bröllop/invändning i kyrkan.
- Ep. 5 "The Objection" – Malik kör brudlimousin; brudgummen: "Just drive. Don't talk to her." Bruden viskar en fråga; Malik reser sig i kyrkan och invänder (ett löfte/en förarens ord, bröllop). Hook: "Why did the driver object?"
- Ep. 6 "He Hated This Man… So Why Did He Run Into The Fire?" – Malik springer in i en brinnande byggnad för att rädda gamle Mr. Ke… som han hatat i 20 år (förlåtelse, brand).
- Ep. 7 "He Stole The Wrong Watch…" – Malik jagar en ficktjuv på en regnig nattmarknad; tjuven är ett barn och polisen kommer (andra chans, klocka).
- Ep. 8 "One Punch From The Belt…" (publ. 2026-12-03) – boxning: Malik kan vinna titeln med ett sista slag mot den nedslagna gamle mästaren men ser något i hans öga och avstår. Öppning: ringen, mästaren i golvet.
- Ep. 9 "Kincaid's Mother" (klar, publiceras 2026-12-04) – Malik drar undan en gammal kvinna från en rusande sportbil; den rike föraren skriker "Do you know who my father is?" – kvinnan visar sig ha uppfostrat honom. Öppning: räddningen framför bilen.

## ANIMALS AT WORK (nytt format från 2026-12-05, användarens beslut 4 dec)
De gamla avsnitten är privata. MalikRavel_E010_The_Witness (gammalt format) publiceras INTE.
- 2026-12-04 (kväll, publicerad direkt på användarens begäran) – KATT-BARISTAN (ersatte laserpekaren som användaren tyckte var för händelselös): kund "Can you hurry up? I'm late." → Gordon knuffar ner kaffet, det skvätter över mannens skor, ny kopp → "…Seriously?" → han knuffar igen (loop). 9,9 s. OBS: i klipp B förvandlades katten till en människa efter 2,4 s – kolla alltid efter sånt.
- (ej publicerad) idé #1 laserpekaren: Gordon (grå British Shorthair, vit skjorta, marinblå slips) presenterar i styrelserum, jagar laserpricken upp på bordet; VD-katten (vit perser i kostym) hoppar med; båda sätter sig rakt och Gordon rättar slipsen. Bildruta 0: Gordon stor i bild med tassen mot laserpricken. 13,6 s. Startbilder sparade i Flow-projektet 6082ccf5 ("Cat distracted by laser pointer").

## LÄRDOMAR (uppdateras automatiskt varje körning – gäller alla kommande filmer)
- 2026-12-04 Katt-baristan: 375 visningar på 2 h (350 från Shorts-flödet), 44,4 % stannade, ~7 av 10 s sedd. Skämtet håller, öppningen för lugn → REGEL: action i första sekunden (något faller/flyger redan i bildruta 0).
- 2026-12-04 Laserpekaren: för subtil, inget händer → REGEL: tydligt skämt + stor fysisk händelse + replik.

- 4 dec 22:07 (katt-baristan, slutläge första vågen): 1 330 visningar (justerat ner från 1 340 = spam rensat), 51,2 % stannade, 249 % snitt visat (folk tittar ~2,5 ggr), 31 gilla, prenumeranter 8→5 (trol. spamrensning). Vågen dog vid ~51 % stannade → behöver 65–70 %. LÄRDOM: innehållet håller (de som stannar tittar klart och om), men bildruta 0 tappar hälften. Nästa video: stor fysisk händelse PÅGÅR i bildruta 0, skämtet begripligt utan ljud på 1 s, max ~10 s.
- 5 dec 07:56 (katt-baristan, efter natten): 2 873 visningar, 57,7 % stannade totalt (nattens nya tittare ~63 %), 193 % snitt visat, 39 gilla, prenumeranter 8 (åter från 5). Andra vågen kom över natten → konceptet bär. Fortsätt samma typ (katt + irriterad kund, igenkännbar vardagssituation), men med action i bildruta 0.
- 5 dec: PUBLICERAD "When you ask IT to fix your laptop… 💻🐶" https://youtube.com/shorts/JeLRVGqrHJs – Biscuit (golden retriever, IT support) skakar laptopen i munnen redan i bildruta 0, kollegan skriker, han släpper den sönderbiten på bordet och sitter stolt. 5,5 s, en Veo-klipp (10 krediter – krediterna tog slut efter detta, så max 1 klipp per dag ibland). Tillämpad lärdom: action i bildruta 0 + skämtet begripligt utan ljud + slut direkt efter poängen (klippt vid 5,2 s i stället för 8 s).
- ARBETSFLÖDE-TIPS (5 dec): Flow-nedladdningen hamnade INTE i Downloads denna gång. Fungerande väg: i YouTube Studio-fliken fetch() av videons flow-content-URL (video.currentSrc i Flow-redigeraren) → rendera med canvas + MediaRecorder ('video/mp4;codecs=avc1.640028,mp4a.40.2', 1080x1920, caption ritad med canvas, ljud via AudioContext.createMediaElementSource → MediaStreamDestination) → File → input[type=file] via DataTransfer. Ingen sandlåda behövs.

## REGEL FRÅN ANVÄNDAREN 5 DEC 09.30 (gäller ALLA kommande filmer)
"tanken var att djuren skulle bete sig som människor, denna hunden beter sig exakt som en hund, visningarna går inte bra alls heller"
- IT-hunden: 24 visningar / 37,5 % stannade efter 1,5 h (katt-baristan: 1 330 / 51 % vid samma ålder). Skakade laptopen som en hundleksak = vanligt hundbeteende → floppade.
- REGEL: djuret beter sig som en MÄNNISKA: står upprätt, använder händerna, har mänskliga miner och kroppsspråk (suckar, himlar med ögonen, stressar, skryter, tar selfies, slänger sig i soffan), pratar/gestikulerar som en människa i en igenkännbar vuxen situation. Skämtet kommer från den MÄNSKLIGA typen (stressad kontorsarbetare, gymbro, passiv-aggressiv kollega, fredag 16.59) – inte från djurinstinkter (apportera, tugga, jaga ekorrar, knuffa ner saker). Djurdraget får som mest vara en liten detalj.

- 5 dec: "Got a minute?" (Gordon 16:59, 5,6 s) AVVISAD av användaren 18.27 – för kort och inte välproducerad. Publiceras aldrig. Idén räknas som använd.

## 2026-12-06 – "He thought he was on mute" – AVVISAD (ej publicerad)
Idé: tror att mikrofonen är avstängd på videomöte. Utkast 11,3 s underkändes vid granskning:
- pixliga "lagg"-effekter (~3 s och ~5,5 s) ser ut som trasig video – använd ALDRIG pixel-/glitch-effekter för att dölja glapp mellan klipp
- en stor vit människoliknande arm kom in från kanten i slutet – kontrollera kanterna i varje bildruta, klipp bort allt som inte är djuret
- kaffekoppen försvann mellan klippen – kontinuitet: samma föremål på samma plats i varje klipp (använd sista bildrutan i förra klippet som startbild)
- körningarna 18:27 och 19:30 tog slut innan leverans – leverera alltid (VANTAR_GODKANNANDE + meddelande) innan körningen avslutas

## 2026-12-06 – "Never sit across from this guy at lunch" (senap + slips) – VÄNTAR GODKÄNNANDE
Idé: vännen som tar första tuggan och sprutar sås på dig, sedan "hjälper" och gör det värre. Tank (björn) + Gordon (katt) i diner, mobilfilm.
Gjord i huvudchatten: 2 Veo Lite-klipp à 2 tagningar (40 kr), startbild 2 = redigerad version av startbild 1 för kontinuitet.
Klipp: punch-in + whoosh över skarven, slow-mo + inzoomning på slips-poängen, slutet med kameran som svänger mot en människa bortklippt. 12,7 s.
LÄRDOM: Flow-krediter = 50/dag (återställs 13:59), Veo 3.1 Lite = 10 kr/tagning. "Förläng" kräver betalplan. Nedladdningar från den inbyggda webbläsaren fungerar via fetch(currentSrc) + <a download> (inte via Flows nedladdningsknapp).
- 7 dec 11:00 "Never sit across from this guy at lunch" (RYXa4dfCjO0): 45 visningar på 19 h, 52,6 % stannade, 0 gilla, bara 3 från Shorts-flödet senaste timmen. YouTube sprider den knappt. Trolig orsak: lugn öppning (sitter vid bord, inget fysiskt i första sekunden) + gult/sås på kläder. LÄRDOM: rörelse + stor fysisk händelse inom 0,5 s, inga vätskor på kroppen.

## 2026-12-07 – PLAN: glasdörren ("First day. Big first impression.") – PLANEN GODKÄND 11:55 (filmen ska godkännas före publicering)
Biscuit (ny, NEW HIRE) går rakt in i glasdörren inför Gordon; säger "I meant to do that"; PUSH på en PULL-dörr; Gordon öppnar med ett finger utan att titta. Beprövad viral situation (folk som går in i rena glasdörrar). Startbilder i Flow-projektet (edit 3822f2da).
- 7 dec 15:25 ANALYS "lunch" (RYXa4dfCjO0), 23 h: 45 visningar (100 % Shorts-flödet), 20 aktiva visningar, snitt 0:18 av 0:16, 1 gilla, 1 delning, 51,3 % stannade / 48,7 % svepte bort, 0 visningar från prenumeranter/aviseringar. SLUTSATS: de som stannar gillar den (tittar om), men YouTube testade den bara på ~90 personer och hälften svepte bort direkt → testet underkänt, ingen vidare spridning. Orsak: lugn första sekund (sitter vid bord). REGEL bekräftad: stor fysisk händelse inom 0,5–1 s; snitt-tid hjälper inte om svepen är >40 %.
- 7 dec 15:20 PUBLICERAD "First day. Big first impression. 🚪😳" https://youtube.com/shorts/pkkdv0gBb5c – glasdörren, v4: smäll vid 1,1 s med frys + BONK + duns, slow-mo-REPLAY, slutar på "It says pull." (dörröppningen hade Veo-fel och klipptes bort). 9,1 s. 50 krediter.
LÄRDOM 7 dec: Veo klarar inte dörrar som öppnas (glaset förvandlas). Undvik dörrar/fönster som rör sig. Flow-bildväljaren visar bara SENASTE versionen av en redigerad bild – generera klipp 2 först, eller gör klipp 2:s startbild som ny bild.
- 7 dec 17:10 GLASDÖRREN (pkkdv0gBb5c) efter ~2 h: 128 visningar (115 senaste timmen, 105 från Shorts-flödet), 37,6 % stannade / 62,4 % svepte bort, snitt 10 s av 9,1 s (omtittning), 1 gilla. Redan ~3x lunch-filmen totalt. Tidigt läge (snöbollen gick 40 → 71 % på ett dygn). Misstanke: bildruta 0 = hunden liten bakom glaset, katten stor i förgrunden – man ser inte direkt vad som ska hända; smällen först vid 1,1 s. Följ upp 8 dec 11:00.
- 7 dec 18:33 GLASDÖRREN efter 3 h 15 min: 440 visningar (199 senaste timmen – ökar), 42,2 % stannade (upp från 34,8 % kl 17:15), snitt 11 s av 9,1 s (~120 % = omtittning), 11 gilla, 137 aktiva visningar. Redan ~10x lunch-filmen. Trenden går åt rätt håll; YouTube testar den på större grupper.

- 2026-12-08: "Nobody expected THIS at the wedding" – katt + hund dansar synkat på bröllop (användarens idé). 4 tagningar, tagning 2 vald.
- 2026-12-10 "He leaned back ONE inch too far… 😳🪑" – kontorsstol tippar, Gordon reser sig och lutar sig bakåt IGEN (loop). Idé: lutar sig för långt bak på stol. 2 klipp (fall + "lärde sig inget"), 30 krediter. Tummen upp ströks (Veo gjorde jättetass i förgrunden).
- 2026-12-12 "He HAD to flex one more time… 🐻⛸️" – Tank på skridskobana (julmarknad) flexar, glider på rumpan, reser sig och flexar IGEN, faller igen. Idé: visa upp sig på isen. Producerad av dagliga uppgiften (50 krediter), klippt i huvudchatten.
- 2026-12-12 Björn ice flex – UNDERKÄND av användaren (även snabbare v2). Orsak: segt, samma stomme som Lean back ("gör det igen och ramlar"), ingen tydlig rolig vändning. Nästa film MÅSTE ha ny stomme: ingen fall-gag, ingen "gör om det"-loop; bygg på en tydlig reaktion/överraskning som syns i första 2 s. 12 dec blir utan djurfilm.
- 2026-12-13 Katten i kassan – vald av användaren 11 dec, plan i status/2026-12-13/malik_plan.md (görs av körningen 12 dec)
- 2026-12-13 17:35: BANANEN (V74h3jb7g9M, publ. 13 dec 15:20) 0 visningar efter 2 h 15 min. KASSÖRSKAN 2 visn. Äldre videor får fortfarande visningar (stolen +216 senaste 48 h), så kanalen är inte blockerad, men de två senaste nya uppladdningarna har inte visats i Shorts-flödet alls. Orsak okänd. Kontrollera igen 14 dec.
- 2026-12-13 19:25 GENOMGÅNG AV YOUTUBE-KANALEN: inga varningar, inga upphovsrättsanspråk, inga begränsningar, alla funktioner kvalificerade, ingen "avsedd för barn". Enda avvikelse: "Landet där du är bosatt" är inte ifyllt (krävs för intäkter). Kassörskan fick ~13 000 visningar på INSTAGRAM men 2 på YouTube. Innehållet fungerar alltså, men YouTube visar inte kanalens nya Shorts. Orsak okänd.
