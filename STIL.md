# Deglau Gaming – Videostil (analysiert aus 4 Videos)

## Format
- Hochformat 9:16 (Export 1080x1920, 30 fps), Länge ca. 26–60 s
- Voiceover läuft 26–40 s, danach nur noch Gameplay + Musik bis zum Ende

## Overlays
- **Logo**: gelber Kreis mit „D“ + Controller, oben mittig, die ganze Zeit sichtbar
- **Titel-Box**: weiße Box, schwarzer Text, 2 Zeilen + 🎮🔥, direkt unter dem Logo, nur in den ersten ca. 3–5 s
  - Beispiele: „The Wolf of Wall Street nur in einem Spiel“, „Betrunken Fußball spielen mit deinen Freunden“,
    „Als Schiri die ganze Matches kontrollieren“, „Das perfekt Spiel für Leute aus Polen“
- **Untertitel**: immer nur EIN Wort, GROSSBUCHSTABEN, weiß, fett und kursiv, schwarzer Rand, etwas unter der Bildmitte
- **Einblendungen**: Bild-im-Bild, sobald etwas Bestimmtes genannt wird (Filmszene bei „Leonardo DiCaprio“/„Jonah“,
  Handy-Feed bei „Insta oder Twitter“, Logo/Packshot beim Spielnamen)

## Schnitt
- Ein Schnitt alle 1–2 s, passend zu dem, was gerade gesagt wird
- Gameplay aus der Ich-Perspektive, Szenen passen wörtlich zum Text

## Script-Formel
1. **Hook (0–5 s)**: „In diesem Spiel …“ / „So ein … habt ihr bestimmt noch nie gespielt …“ – meist mit „du und deine Freunde“
2. **2–3 Features**, übertrieben und witzig („… ist es eh scheißegal“, „ballert ihr euch noch ein Bier“)
3. **Mitte (ca. 15–20 s)**: „Ich bin Deglau und stelle euch jeden Tag neue Spiele vor, also folgt mir doch gerne, um keine mehr zu verpassen.“
   - oft dazu: „markiert eure Freunde …“ oder eine Frage für die Kommentare („Ronaldo oder Messi?“)
4. **1–2 weitere Features**
5. **Outro**: „Das Spiel heißt ___, kommt für PC/PlayStation (raus), also verpasst es nicht, markiert eure Freunde – und jetzt viel Spaß euch.“

## Neu gewünscht (bisher in keinem der Videos)
- Intro: SpongeBob-Musik → Spannung steigt → Kamera-Blitz (weißer Flash + Auslöser-Geräusch) → Wechsel auf einen Beat

## Feste Regeln (von Deglau festgelegt)

### Intro / Musik
- Deglau redet **ab Sekunde 0 durchgehend**, nie erst nur Musik.
- Darunter: **Hintergrundmusik** (`hintergrund_musik.mp4`) → **Spannung steigt** während des Hook-Satzes
  (Übergang in den Aufbau vom Main Beat + `assets/sfx/tension.mp3`, Bild zoomt/wackelt/wird dunkler)
  → **Kamera-Blitz + Beat-Wechsel genau am Ende des Hook-Satzes** → **Main Beat** (`mainbeat.mp4`, Drop bei 13,77 s) leiser unter der Stimme.
- Titel-Box verschwindet mit dem Blitz.

### Gameplay-Material
- Den **Trailer immer selbst raussuchen**: immer den **neuesten Trailer** des Spiels
  (Quelle: Steam, `store.steampowered.com/api/storesearch` → `appdetails` → `movies`, neuester zuerst, HLS-Download funktioniert).
- Reicht der neueste Trailer nicht (z. B. viele Texttafeln), ältere Trailer / Gameplay-Videos des Spiels ergänzen.
- 16:9 → 9:16 mit **Zoom-Stufe 1.5** (Deglau): 1,5× breiterer Ausschnitt als Vollbild, unscharfer Rand oben/unten – sonst wirkt es zu nah. Im Renderer Standard (`wide`, pro Segment änderbar).
- Texttafeln/Logos/Endbilder des Trailers NICHT verwenden (nur Gameplay).

### Bild muss zum Gesagten passen
- Jede Szene muss zu dem passen, was gerade gesagt wird – wörtlich, wo möglich
  (sagt er „er schießt ein Tor“ → im Clip fällt ein Tor; „Bier“ → Bier im Bild; „Skins“ → Charakterauswahl).
- **NUR GAMEPLAY** (Deglau): keine Logos, Titelbilder, Texttafeln oder Endbilder aus dem Trailer („Carry On Together“-Logo, „Demo now available“ usw.) – auch nicht beim Spielnamen. Den Spielnamen zeigen wir mit unseren eigenen großen Wörtern über Gameplay.
- Ablauf: Schnitte im Trailer erkennen → Standbilder mit Zeitstempel ansehen → jedem Satz/Stichwort die passendste Stelle zuordnen.

### Soundeffekte – „Kirsche auf der Sahnetorte“ (gelernt aus Referenzvideo Download_12, Once Human)
Musik läuft durchgehend leise drunter, Stimme vorne. Dazu viele kurze, leise SFX, die nie ablenken, nur Details verstärken:
- ~~Whoosh vor jedem harten Schnitt~~ → **gestrichen (Deglau): kein Rauschen bei Schnitten.** Schnitte bleiben ohne Sound; Deglaus `swoosh.mp3` nur für Dinge, die wirklich fliegen (Wurf, reinfallende Wörter).
- **Pop/Klick pro Wort bei großen Text-Einblendungen**: „NEW“ – „MAPS“ – „AND“ – „EXPANSIONS“ (2,75–3,1 s) erscheinen Wort für Wort, jedes Wort mit eigenem Pop.
- **Bau-/Platzier-Geräusch („Thunk“, tief + kurz)**, genau in dem Frame, in dem ein Teil im Spiel erscheint
  (Floß wird gebaut: 10,2 s / 10,8 s / 11,2 s).
- **Action-Sounds passend zum Bild**: Kanone/Artillerie → Schuss, Monster/Leuchtturm „jagt dich“ → tiefes Dröhnen (28,3 s).
- **Logo-/Titel-Moment**: kräftiger Hit beim Spiel-Logo (34,1 s) und beim Code-Text (42,3 s).
- **Tiefer Boom/Bass-Hit am Ende** beim Endbild (44,7 s).
- Lautstärke: SFX deutlich leiser als die Stimme, eher Gefühl als Geräusch; nie über ein wichtiges Wort legen.

Regel für jedes Video: Bei jedem Schnitt, jeder Text-Einblendung und jeder sichtbaren Aktion im Gameplay (platzieren, schießen, Tor, hinfallen, kaufen …) prüfen, ob ein passender kleiner SFX drauf gehört.

### Große Wörter mit Effekt (Referenz: Once-Human-Video, Download_12)
Nur an **coolen Stellen** (Feature-Highlight, Spielname, Logo), nicht ständig. Nie einfach nur einblenden, die Wörter kommen **geschwungen** rein:
- **Reinfliegen mit Bewegungsunschärfe**: Wort schießt seitlich rein (Motion Blur), schwingt leicht über das Ziel hinaus und rastet ein
  (z. B. „EXPANSIONS“ rot, 3,1 s).
- **Reinfallen mit Federn**: Wort fällt von oben rein, wippt kurz nach und bleibt stehen („MOBILE“ grün, 13,7–14,0 s),
  die zweite Zeile kommt kleiner hinterher („SEA FORTRESS“ weiß, 14,2 s).
- **Wort für Wort aufbauen**: „NEW“ → „MAPS“ → „AND“ → „EXPANSIONS“, jedes Wort einzeln, jedes mit eigenem Whoosh/Pop.
- **Wörter HINTER der Figur**: Der Text steht im Bild-Hintergrund, die Figur/das Objekt läuft davor
  (Spiel-Logo „ONCE HUMAN“ fliegt von unten groß und glitchig rein und landet hinter dem Charakter, 34,1–34,5 s).
  Technik: Figur pro Frame freistellen (Segmentierung, z. B. rembg), Ebenen: Hintergrund → Text → Figur.
- Farben: Signalfarben mit dicker Schrift (grün/weiß/rot), ein Schlüsselwort farbig, der Rest weiß.
- Jeder dieser Effekte bekommt einen passenden **Whoosh/Swoosh** (Reinfliegen) bzw. **Hit** (Einrasten).
- Die normalen Wort-für-Wort-Untertitel bleiben trotzdem; während eines großen Wort-Effekts können sie kurz ausgeblendet werden.

### Soundeffekte – Beschaffung
- Grundstock: Deglaus eigene SFX (werden in `assets/sfx/` abgelegt).
- Passt keiner davon zur Stelle → **selbst einen passenden suchen und holen** (lizenzfrei, z. B. CC0) und ebenfalls in `assets/sfx/` speichern,
  damit er beim nächsten Mal da ist. Nur wenn nichts zu finden ist, selbst erzeugen.

### Deglaus SFX (`assets/sfx/`, Original-Lautstärke, nur Stille am Anfang entfernt)
Meme-/Comedy-Sounds (discord, error, fahhh, fart, alarm, scream) für lustige Momente; Klick-/Pop-/Tür-Sounds als kleine Detail-Effekte:
| Datei | Länge | Wofür |
|---|---|---|
| `discord_notification.mp3` | 0,5 s | Nachricht/Handy/Einblendung poppt auf, „Pling“-Moment |
| `error.mp3` | 1,0 s | etwas geht schief, falsche Entscheidung, Fail |
| `fahhh.mp3` | 2,0 s | ⛔ NICHT benutzen (Deglau: passt nicht) |
| `fart.mp3` | 0,4 s | peinlicher/dummer Moment, Pointe nach einem Witz |
| `alarm.mp3` | 0,7 s | Polizei, Gefahr, „Achtung“, etwas Verbotenes |
| `mouse_click.mp3` | 0,3 s | Klick: Menü, Kaufen, Auswählen, Button drücken, Handy antippen |
| `plop.mp3` | 0,3 s | Pop: Wort/Bild/Sticker erscheint, Text-Einblendung Wort für Wort |
| `minecraft_click.mp3` | 0,3 s | ⛔ NICHT benutzen (Deglau: passt nicht) |
| `minecraft_door_open.mp3` | 0,4 s | ⛔ NICHT benutzen (Deglau: passt nicht) |
| `minecraft_door_close.mp3` | 0,4 s | ⛔ NICHT benutzen (Deglau: passt nicht) |
| `swoosh.mp3` | 0,4 s | Whoosh: harter Schnitt, reinfliegende/reinschwingende Wörter, Bild-im-Bild fliegt rein (Peak sofort am Anfang → auf den Moment setzen) |
| `steam_sound.mp3` | 0,8 s | Steam-Sound: wenn Steam/PC/Release/„kommt auf Steam raus“ gesagt wird, Outro beim Spielnamen |
| `steam_achievement.mp3` | 0,8 s | Steam-Erfolg: etwas geschafft, Tor, Sieg, Level-Up, krasses Feature freigeschaltet (Höhepunkt am Ende bei 0,7 s → 0,7 s vor dem Moment starten) |
| `scream.mp3` | 1,8 s | Schrei: Horror, Monster, Absturz, jemand fliegt durch die Luft – Meme-Sound, sparsam |
| `tension.mp3` | 2,7 s | Spannungsaufbau fürs Intro: läuft während des Hook-Satzes, **Höhepunkt bei 1,9 s** → so legen, dass er genau auf Blitz + Beat-Wechsel landet (Start = Blitz − 1,9 s) |
- Meme-Sounds sparsam: höchstens 2–3 pro Video, auf die Pointe – nie über ein wichtiges Wort.
- Klick/Pop/Tür dürfen öfter kommen (Detail-Ebene), leise unter der Stimme.
- Fehlen noch: Hit (Einrasten eines Worts, Logo), Boom/Bass-Hit (Endbild) → selbst suchen (CC0) und hier ablegen.

### Aufnahme von Deglau (Tipps, die ihm mitgegeben werden)
- Handy nah am Mund, ruhiger Raum, **keine Musik** im Hintergrund – Musik und SFX kommen beim Schnitt dazu.
- Am Stück durchsprechen, im normalen TikTok-Tempo; Versprecher einfach den Satz nochmal sagen – Claude schneidet die beste Version raus.
- Format egal (Sprachmemo, MP3, Video).

### Lautstärken (Deglaus CapCut-Werte – fest)
Werte sind Verstärkung relativ zur **Original-Datei** (wie der Lautstärke-Regler in CapCut):
| Spur | Lautstärke |
|---|---|
| Stimme (Deglaus Aufnahme) | 0 dB (Original) |
| Hintergrundmusik (`assets/musik/hintergrund_musik.mp3`) | **−2,5 dB** |
| Main Beat (`assets/musik/mainbeat.mp3`) | **−13 dB** |
| Jeder Soundeffekt (`assets/sfx/*`) | **ca. −3 dB** |
- Deshalb SFX-Dateien **nie normalisieren**, nur Stille abschneiden – sonst stimmen die −3 dB nicht mehr.
- Abweichen nur, wenn ein Sound im Mix eindeutig untergeht oder ein wichtiges Wort zudeckt – dann in kleinen Schritten.

### Feedback Video 1 (Carry On Together)
- Deglau: „Die Soundeffekte passen gar nicht zusammen.“ → fahhh und alle Minecraft-Sounds raus. SFX lieber **weniger und einheitlicher** (swoosh, plop, mouse_click, steam_*, error) statt bunter Meme-Mix.
- Kein Logo/Titelbild aus dem Trailer – nur Gameplay.

### Eigene Sound-Auswahl (Mixkit, kostenlos auch kommerziell, ohne Namensnennung) – `assets/sfx/`
Stil wie im Once-Human-Video: dezent, „cinematic“, passt zusammen. **Peak-Zeiten stehen in `assets/sfx/_meta.json`** –
im Schnittplan gibt man an, wann der Sound am lautesten sein soll, der Renderer legt ihn automatisch richtig.
| Datei | Wofür |
|---|---|
| `whoosh_quick`, `whoosh_air`, `whoosh_soft` | ⛔ NICHT benutzen – Deglau: „unnötiges Rauschen, komplett weglassen“ |
| `hit_zoom`, `hit_deep` | großes Wort / Name rastet ein (sparsam) · `hit_whoosh` ⛔ (Rauschen) |
| `thud_blow`, `thud_wood` | jemand fällt hin, landet, etwas wird abgestellt, Laterne fällt |
| `coins_clink`, `money_bag` | Geld verdienen, kaufen |
| `boom_drum`, `boom_intro` | letzter Schnitt / Ende |
| `camera_shutter` | kommt automatisch auf den Blitz |
- Sounds selbst suchen ist ausdrücklich erlaubt (Deglau): passt nichts aus dem Ordner, auf Mixkit (`mixkit.co/free-sound-effects/<begriff>/`) suchen, zuschneiden, in `_meta.json` eintragen.
- Feedback Video 1: Steam-Achievement bei „größeren Lkw“ war unnötig → Steam-Sounds nur, wenn wirklich „Steam“ gesagt wird.
- Feedback Video 1 (v3): Rauschen/Whooshes komplett weglassen.

### Steam-Logo (Deglau)
- Wenn „Steam“ gesagt wird: `steam_sound` **+ drehendes Steam-Logo** (`assets/steam_logo.png`) – sehr kurz (~0,6 s), dreht sich einmal schnell und bremst ab, ein-/ausblenden.
- Im Schnittplan: `"icons": [{"img": "assets/steam_logo.png", "t": [start, ende], "size": 260, "y": 690, "spin": 1.0}]` – Start ca. 0,05 s vor dem Steam-Sound. Große Wörter vorher enden lassen, damit nichts überlappt.

### Weniger ist mehr (Feedback Video 1, v6)
- Deglau: „Sehr viele Soundeffekte sind unnötig und passen nicht rein.“
- **Nur noch SFX auf klar sichtbare Aktionen** (jemand fällt/landet, etwas wird geworfen, Klick wenn im Menü gewechselt wird, Kauf erscheint, große Wörter, Steam).
- Nicht mehr: Plop auf bloß genannte Wörter (Sofa/Kühlschrank/Klavier), Schrei, Münzen, Boom am Ende, Geräusche auf Dinge, die man nicht klar sieht.
- Richtwert: ca. 10–12 SFX pro 40-s-Video.

### ⭐ So machen wir es ab jetzt (Deglau, nach Video 1) – hat Vorrang vor allen SFX-Regeln oben
- **Musik, Intro (Hintergrundmusik → Tension → Kamera-Auslöser + Blitz → Main Beat) bleiben immer.**
- **Standard-SFX nur noch:**
  - „Steam“ gesagt → `steam_sound` + drehendes Steam-Logo
  - Wechsel/Auswahl in einem Menü, das man im Bild sieht (z. B. Lkw-Shop) → `mouse_click` genau auf jeden Wechsel
- **Alles andere nur, wenn Deglau es ausdrücklich sagt** („bei Sekunde X Sound Y rein“). Nicht selbst zusätzlich einbauen.
- Auf Deglaus Ansage (Video 1): **Geld abgezogen → `money_lose`**, **jemand wird getroffen → `scream_kurz` (leise, -4 dB)**, **jemand fällt hin → `bone_crack`** – jeweils genau auf den sichtbaren Moment.
  Diese drei darf ich künftig bei genau solchen Momenten auch von mir aus vorschlagen.
  - Feinschliff (Deglau): Schrei erst **beginnen** lassen, wenn die Figur am Boden liegt (Startzeit, nicht Peak, auf den Moment). Bone Crack ruhig lauter (ca. +4 dB über dem Standard).

## ⭐⭐ AUFGABENTEILUNG (Deglau, final nach Video 1) – gilt vor allem anderen
**Claude macht immer:**
1. **Script schreiben** (Stil siehe oben, Features nur aus dem Trailer).
2. **Video schneiden** auf Deglaus Aufnahme: Szenen passend zum Gesagten, nur Gameplay, Zoom-Stufe 1.5, Logo, Titel-Box, Wort-für-Wort-Untertitel, große Wörter.
3. **Intro immer:** Hintergrundmusik → Tension → Kamera-Auslöser + Blitz → Main Beat (Lautstärken: −2,5 / −13 / −3 dB).
4. **Steam immer:** sobald „Steam“ gesagt wird → `steam_sound` + drehendes Steam-Logo.
5. **Übergänge** (Blitz/Zoom-Punch wie im Intro) darf Claude auch mitten im Video einsetzen, wenn es an einer Stelle gut passt (z. B. Wechsel zu einem Highlight) – sparsam.

**Deglau macht selbst (in CapCut, nachträglich):** alle anderen **Soundeffekte**.
→ Claude baut **keine weiteren SFX** ein (auch keine Klicks, Bone Crack, Schreie usw.), außer Deglau sagt es ausdrücklich für ein bestimmtes Video.

## Referenzvideos 2 (Download_13–17, Mythix / Midsoss) – Stil-Erweiterungen
### Format „Gratis-Spiel vorne + Hauptspiel hinten“ (Deglaus Idee)
- Erst 1–2 **gratis** Spiele (kurz, je ~10–15 s), danach das eigentliche Spiel (länger). Das Gratis-Spiel zieht rein, das Hauptspiel ist der Payoff.
- Hook teasert alles: z. B. „Doppelter **Gratis-Game-Alarm**! Hier sind 3 Spiele, die selbst dein **arbeitsloser Kollege** mit dir zocken kann, weil zwei davon komplett kostenlos sind. Und am Ende …“ (Teaser auf das Hauptspiel).
- Übergänge zwischen Spielen: „Im ersten komplett kostenlosen Spiel …“ / „Im zweiten kostenlosen Spiel …“ / dann das Hauptspiel.
- Einzelnes Gratis-Spiel: „Gratis-Game-Alarm! Dieses neue Spiel kann selbst dein arbeitsloser Kollege mit dir zocken, weil es komplett kostenlos ist – und verdammt gut aussieht.“
- Der Spruch **„perfekt für deine arbeitslosen Freunde / dein arbeitsloser Kollege“** passt immer, wenn ein Spiel gratis ist.
- Gratis-Spiele finden: Steam-Suche `maxprice=free` (+ `specials=1` für zeitweise -100 %), nach Bewertung (≥75 %, genug Reviews) und Release (neu) filtern, lieber Koop/lustig statt der bekannten Riesen (CS2, Apex …).

### Reihen-Animation am Anfang (Titel baut sich auf)
- Große Wörter erscheinen **nacheinander**, jedes kommt anders rein und bleibt stehen, bis der Block komplett ist:
  „2x“ wächst auf (Scale-Pop) → **Steam-Icon mit grünen „-100 %“-Schildern** fliegt von unten rein → „GRATIS“ (gelb/grün) schießt von links rein → „GAME“ fällt von oben → „ALARM“ ploppt von unten. Ganzer Block in ~1,5 s.
- Bei 2 Gratis-Spielen: Bild am Anfang **geteilt (oben Spiel 1, unten Spiel 2)**, Titel-Block in der Mitte.
- Derselbe Effekt mitten im Video für Highlight-Sätze: „SIEHT – VERDAMMT (rot) – GUT AUS“ Wort für Wort, jedes aus einer anderen Richtung.
- Danach ein **Übergang** zum nächsten Abschnitt (heller Lichtblitz / Licht-Leak, Wisch-Unschärfe).

### Fotos / Bilder einblenden
- ✅ **Erlaubt (Deglau):** kleine **Kachel/Kästchen vom Spiel selbst** (Steam-Kapselbild/Header des Spiels), oben als Bild-im-Bild, z. B. wenn der Spielname fällt oder ein Spiel angekündigt wird. Quelle: Steam-API `header_image` / `capsule_image` des Spiels.
- ⛔ **Nicht erlaubt:** Logos von anderen Firmen/Personen (Python-Logo, App-Store-Kachel usw.) und **Meme-/Personenfotos** (z. B. der Mann im Anzug/Kapuze aus dem Mythix-Video).
- Ausnahme, von Deglau ausdrücklich gewollt: das **drehende Steam-Logo** bei „Steam“ (und das Steam-Icon mit „-100 %“ in der Gratis-Animation).
- Weiterhin: keine Vollbild-Titelkarten/Endbilder aus dem Trailer – die Spiel-Kachel ist immer klein über dem Gameplay.

### Weitere Sätze/CTAs aus den Refs
- „Speichert euch das Video, schickt es euren Freunden und lasst schon mal ein Follow da.“
- „Schickt das Video einem Freund, der …“ (passend zum Spiel)
- Frage für Kommentare: „Würdet ihr lieber als X oder als Y spielen? Schreibt's mir in die Kommentare.“
- „Den Playtest könnt ihr auf Steam zocken“ / „… und ist komplett kostenlos.“

### Vergleiche & Streamer (Deglau, ab Video 3)
- Wenn es passt (nicht Pflicht): das Spiel mit **großen, bekannten Spielen oder Shows** vergleichen – „quasi Satisfactory, nur mit …“, „wie Goldrausch in Alaska, nur dass du der Boss bist“, „Low-Budget-Elden-Ring“.
- Sätze wie „man kann ganze Sachen automatisieren“ nur, wenn der Trailer das auch zeigt (sonst stimmt Bild ≠ Text).
- **Streamer-Zeile** („das perfekte Spiel für ___“), wenn ein Streamer gut passt. Claude macht einen Vorschlag, aber keine erfundenen Aussagen über echte Personen (nicht „X spielt das schon“) – im Zweifel Deglau den Namen wählen lassen.

### Videolänge (Deglau)
- **Standard: Video endet kurz nach Deglaus letztem Wort** (ca. 1 s Ausklang mit Beat, `"end"` = Ende der Stimme + ~1 s).
- **Nur wenn Deglau ausdrücklich „1 Minute“ sagt**: bis 60 s mit Gameplay-Montage + Beat verlängern (Schnitte alle ~1,5–2 s, ohne Untertitel), `"end": 60.0`.

### Zu jedem Video: Beschreibungen + Titelbild (Deglau)
- Immer `videos/<spiel>/posts.md` mit **TikTok** (kurze Caption + Frage für Kommentare + 3–5 Hashtags), **YouTube Shorts** (Titel ≤ 100 Zeichen mit #shorts + Beschreibung + Abo-Satz), **Instagram Reels** (längere Caption, CTA markieren/speichern, ~10 Hashtags, deutsch + allgemein).
- Nur Fakten, die stimmen (Preis, Plattformen, Release, Spielerzahl von Steam).
- **Titelbild** 1080×1920: `python3 scripts/cover.py videos/<spiel>/cover.json` – spannendste Szene aus dem Trailer (gleicher Bildaufbau wie im Video, Logo oben), Spiel-Kachel, 2–3 Zeilen großer Text (ein Wort farbig). **Keine Emojis im Bild-Text** (Schrift kann sie nicht). Text in der Mitte, damit das 3:4-Raster auf TikTok/Instagram ihn nicht abschneidet.

### Trailer für Spiele, die NICHT auf Steam sind (z. B. GTA 6)
- YouTube blockt Downloads aus der Cloud – **nicht umgehen**.
- Offizielle Quelle: **playstation.com-Spieleseite** (`https://www.playstation.com/de-de/games/<spiel>/`) – im HTML stehen die Trailer als direkte MP4s (`vulcan.dl.playstation.net/...mp4`). Datum steckt im Pfad (z. B. `202610/1517` = 15.10.).
- Deutsche Seite → oft **eingebrannte deutsche Untertitel + schwarze Balken** → `rect` (bei GTA 6: `[0,0.055,1,0.78]`).
- Lange Untertitel-Wörter werden im Renderer jetzt automatisch kleiner (max. 1000 px breit).

### Intro ohne Wackeln und ohne Abdunkeln (Deglau, 21.11.2026)
- Vor dem Blitz **kein Wackeln (Shake)** und **kein Dunkelwerden** mehr – gefällt Deglau nicht.
- `render.py`: standardmäßig AUS. Nur auf ausdrücklichen Wunsch per `"shake": true` / `"darken": true` in edit.json.

### Auto-/Waffen-Namen im Script: einfach, wonach es aussieht (Deglau, 21.11.2026)
- Im gesprochenen Text **keine langen Spielnamen** („Pegassi Lustrous Toros“), sondern so, wie es aussieht:
  „goldener Lambo“, „goldener SUV“, „Bugatti im Gepardenlook“, „roter Ferrari“.
- Die echten Spielnamen nur in Beschreibung/posts.md oder als kleine Einblendung, wenn überhaupt.

### Immer schöne „Showcase“-Aufnahmen, vor allem am Anfang (Deglau, 22.11.2026)
- Das Thema (Auto, Waffe, Monster …) muss **schön und klar zu sehen** sein – besonders im Hook/ersten Bild.
  Nicht im dunklen Container, nicht halb verdeckt von der Spielfigur, nicht nur Menü/Karte.
- Beim Clip-Auftrag für Deglaus PC-Claude **immer zusätzlich 2–3 Showcase-Clips** anfordern:
  Auto frei im Tageslicht, Kamera fährt drumherum, Rasen von hinten/seitlich, Sonnenuntergang/Skyline;
  bei Waffen/Easter Eggs: Nahaufnahme, gut beleuchtet.
- Diese schönsten Bilder kommen in den Hook, in den Deglau-Satz und in die Montage.

### Codes immer als animierte Code-Karte (Deglau, 22.11.2026)
- Sagt Deglau einen Code (Tür, Tresor, Luke …) → gelb-schwarze Karte wie beim Cheat-Video, Ziffern werden **langsam nacheinander eingetippt**,
  Karte bleibt ~3–4 s stehen. Erzeugen: `python3 scripts/code_card.py "TITEL" CODE DAUER ausgabe.mov "unterzeile"` → als `.mov`-Icon in edit.json.

### Stimme glätten (Deglau, 22.11.2026)
- Deglaus Aufnahmen haben Spitzen (bis 0 dB, „spiked“ in den Kopfhörern) → `render.py` macht jetzt automatisch
  Hochpass + De-Esser + Kompressor + Limiter (Spitzen max. ca. −3 dB). Abschalten nur mit `"voice_fx": false`.

### Erklär-Boxen wie in Guide-TikToks (Deglau, 24.11.2026)
- Bei Anleitungen/Listen (Schritte, Belohnungen, „Nummer 1–5“): dunkle Info-Box oben (unter dem Logo) mit gelbem Tag „NUMMER X“,
  Überschrift und Punkten, die **nacheinander mit grünem Haken reinfliegen, wenn Deglau sie sagt** – Gameplay läuft dahinter weiter.
- Erzeugen: `python3 scripts/info_panel.py panel.json ausgabe.mov` → als `.mov`-Icon (size 900, y 330) in edit.json.
- Dazu: Spiel-Logo/-Kachel gleich in Sekunde 1 über dem laufenden Gameplay.

### Sounds zu Einblendungen (Deglau, 24.11.2026) – Ausnahme zur „nur Steam“-Regel
- Jede Info-Box / jeder Punkt, der eingeblendet wird (z. B. „Waffenladen → Varianten“): **`mouse_click.mp3`** (Deglaus Klick, Datei vom 24.11.).
- GTA-Logo / Spiel-Kachel blendet ein: **`swoosh.mp3`**.
- Im Renderer automatisch: Icon-Feld `"sfx": "swoosh"` bzw. `"mouse_click"` (beim Erscheinen) und `"clicks": [Zeiten]` (pro Punkt).
- Alle anderen SFX macht Deglau weiter selbst in CapCut.

### MEHR Einblendungen wie in Guide-TikToks (Deglau, 24.11.2026 – Referenz: @gta6.insight „Before the cartel heist“)
Ziel: Alles, was gesagt wird, auch **sehen**. Gameplay läuft immer weiter dahinter. Baukasten: `scripts/overlays.py` (+ `info_panel.py`, `code_card.py`).
- **Schritt-Nummer + Label** oben links (`step`): pinker Kreis „1/2/3“ + Schild mit Stichwort, das zum Gesagten wechselt.
- **Geld-Zähler** (`counter`): grüne Box, zählt hoch („+$0 → +$3.800“), wann immer ein Betrag genannt wird.
- **Stempel** (`stamp`): schräge Neon-Schrift für Warnungen („NUR KAPITEL 1“, „FÜR IMMER WEG“, „TRACKER!“).
- **Zähler für Sachen** (`things`): „0 → 2 MAGAZINE“.
- **Ortsschild** (`place`): gelbes Schild über Karten-Szenen („VESPUCCI ISLAND“).
- **Checkliste** (`info_panel.py`): Punkte mit grünem Haken nacheinander.
- **Folgen/Speichern-Buttons** (`cta`) beim „Ich bin Deglau“-Satz.
- **Schlüsselwörter in den Untertiteln farbig** (edit.json `"caption_colors": {"NITRO": "#FF3B8C", ...}`).
- Jede Einblendung mit **Mausklick** (Boxen/Schilder) bzw. **Swoosh** (Logo/Stempel).

## Titelbild bei Vergleichen „A vs. B“ (Deglau, 24.11.2026)
- Zwei Szenen übereinander, die Autos/Sachen **groß im Vordergrund**, oben + unten je ein Titel (z. B. „FERRARI MIT NITRO“ / „BUGATTI“), in der Mitte gelber „VS“-Kreis, Logo oben.
- `python3 scripts/cover_vs.py videos/<thema>/cover_vs.json` (Beispiel: videos/gta6-speed/cover_vs.json). Menütexte/Tab-Leisten mit `"rect"` wegschneiden.
- **Bevorzugt (Deglau 24.11.):** beide Autos/Sachen **freigestellt in EINEM Bild mit dickem weißen Sticker-Rand**, Titel oben/unten, VS in der Mitte: `python3 scripts/cover_cutout.py videos/<thema>/cover_cutout.json` (braucht `pip install "rembg[cpu]" scipy`). Für ein einzelnes Thema genauso mit nur einem Objekt.
- Auch sonst: Titelbild so, dass man das Thema (Auto, Waffe, Ort) groß sieht – nicht nur Text.

## Schritt-Listen im Video statt in der Beschreibung (Deglau, 24.11.2026)
- Wenn es viele Schritte/Orte gibt (z. B. 12 Umspannwerke): die komplette Liste **im Video einblenden** (`scripts/overlays.py liste`),
  kurz genau da, wo Deglau die Schritte erwähnt („jetzt pausieren!“), und nochmal am Ende („Screenshot machen!“).
- Im Script dann **NICHT** „steht in der Beschreibung“ schreiben, sondern z. B. „Am Ende blende ich euch die Reihenfolge ein“.
- Beschreibungen dann kurz halten – **keine langen Listen** reinschreiben, nur Hook + Hinweis „Reihenfolge im Video“ + Credits + Hashtags.

## Zweites Titelbild für Instagram (Deglau, 24.11.2026)
- Instagram schneidet Titelbilder im Profil auf 3:4 zu → normales Titelbild wirkt „voll rangezoomt“.
- Deshalb IMMER zusätzlich `titelbild_insta.jpg`: `python3 scripts/cover_insta.py videos/<thema>/titelbild.jpg videos/<thema>/titelbild_insta.jpg`
  (ganzes Titelbild verkleinert in der 3:4-Mitte, außen unscharf). TikTok/YouTube = titelbild.jpg, Instagram = titelbild_insta.jpg.

## Kein Reinzoomen vor dem Blitz (Deglau, 25.11.2026)
- Das langsame Reinzoomen in den Sekunden vor dem Blitz (ca. Sek. 3–5) ist weg – „unnötig“. Standard in render.py jetzt aus (`"zoom_in": true` nur auf Wunsch).

## Keine Gameplay-Credits in den Beschreibungen (Deglau, 26.11.2026)
- In posts.md / Chat-Beschreibungen **keine Zeile „Gameplay: …“ / „Gameplay von: …“** mehr.
- Die Quellen (Kanal + Link) bleiben trotzdem intern in `quellen_uebersicht.txt` und `edit.json` ("_quellen") – falls es mal eine Anfrage/Meldung gibt.

## Am Ende IMMER alle Schritte (Deglau, 26.11.2026)
- Jedes Video (auch mit wenigen Schritten) bekommt am Ende eine **Schritt-Liste** zum Pausieren (`scripts/overlays.py liste`, „Screenshot machen!“), ca. 8–11 s nach Deglaus letztem Wort über der Montage.
- Im Script dafür einen Satz einbauen wie „Am Ende blende ich euch alle Schritte nochmal ein“.

## Geld-Zähler bei jedem Betrag (Deglau, 26.11.2026)
- Immer wenn Deglau sagt, dass man Geld bekommt/macht („so bekommt ihr 18k“, „15.000 Dollar“): genau bei dem Wort
  den grünen Geld-Zähler einblenden, der von 100 hoch auf den Betrag zählt:
  `python3 scripts/overlays.py counter "+$" 100 18750 2.0 ov/geld.mov` (als icon, size ~760, y ~560, Klick-Sound).
- Den echten Betrag aus dem Spiel nehmen (wenn er „18k“ sagt und es 18.750 sind → bis 18.750 zählen).

## Hashtags: allgemein statt spielspezifisch (Deglau, 28.11.2026)
- **KEIN #fyp / #foryou / #foryoupage mehr** – auf keiner Plattform (Deglau, 15.12.2026).
- KEINE Nischen-Hashtags zum Spiel/Thema (z. B. #100000tickets, #rubbellos, #steam-Spielname).
- Stattdessen allgemeine, große Hashtags, z. B.:
  `#indiegame #gaming #newgames #whattoplay #steam #gamer #pcgaming #deglaugaming`
- Auch erlaubt (allgemeine Plattform-/Genre-Tags): #steam #steamgames #pcgames #coop #multiplayer #simulator #horrorgame – je nach Spiel.
- Bei GTA-Videos bleiben #gta6 #gtavi (das sind selbst große Hashtags), plus #gaming #whattoplay #deglaugaming.

## Folgen-Button-Text (30.11.2026)
- GTA-Videos: „FOLG MIR FÜR MEHR GTA 6“. Spiele-Videos (Steam/Indie): `python3 scripts/overlays.py cta DAUER out.mov "FOLG MIR FÜR NEUE GAMES"`.

## Stimme klarer – „B“ (Deglau, 30.11.2026)
- Voice-FX hat jetzt zusätzlich EQ: -2 dB bei 200 Hz, +4 dB bei 3,5 kHz, +2 dB Höhen ab 9 kHz (Deglau klang etwas dumpf). Standard in render.py.
- Deglau spricht sehr schnell (~260–275 Wörter/min, andere Creator ~200–245): Scripts lieber etwas kürzer halten.

## Facecam-Layout (Deglau, 30.11.2026)
- In edit.json: `"facecam": {"src": "kamera.mp4", "h": 640, "crop": [x,y,w,h] (Anteile, opt.), "offset": s (opt.), "mirror": false}`
  -> oben 1080x640 Facecam (wärmer, Kontrast, Haut leicht geglättet, Vignette), gelber Trennstrich, darunter Gameplay in voller Breite (1080x1280).
- Ohne "offset" wird der Versatz Kamera ↔ Stimme automatisch über den Ton bestimmt (Kamera-Video mit Ton schicken!).
- Logo dann klein oben rechts, Einblendungen (icons) automatisch nach unten verschoben, Untertitel bei 72 % Höhe.
- Kamera-Videos <25 MB: Deglau hat dafür `facecam_klein.ps1` auf seinem PC.
- (01.12.) Facecam NUR solange Deglau spricht (bis letztes Wort + 0,4 s, oder `"until": s`). Danach volles Gameplay (9:16) ohne Kamera, Logo wieder oben Mitte.
- Deglau spricht am liebsten satzweise in einzelnen Kamera-Clips → beste Version je Satz nehmen, Versprecher raus, zu einem Clip zusammensetzen (Ton aus Kamera ist ok, CapCut-Mikro klingt etwas voller).
- (03.12.) Kamera-Takes zusammensetzen: jedes Stück auf ganze Frames (n/30 s) schneiden, Ton pro Stück mit fester Lautstärke (volume, KEIN loudnorm) + apad, als einzelne Dateien bauen und dann per concat-Demuxer verbinden – sonst läuft der Ton vor (bis 0,1 s) und die Lippen passen am Ende nicht.

## Ab jetzt: immer Facecam + großer Text-Hook (Deglau, 03.12.2026)
- **Jedes Video mit Facecam** oben (`"facecam"` in edit.json), nur solange Deglau spricht; danach volles Gameplay.
  Aufnahme ideal: Kamera + CapCut GLEICHZEITIG (Klatschen am Anfang) → CapCut-Ton unter das Kamerabild legen (Auto-Sync über `cam_offset`).
  Wenn nur Kamera-Takes kommen: beste Takes je Satz, frame-genau zusammensetzen (siehe Regel 03.12. oben), Kamera-Ton nehmen.
- ~~Großer Text-Hook~~ **ABGESCHAFFT (Deglau 05.12.2026, siehe unten)** – früher: in Sekunde 0 bis zum Blitz: 3–5 Wörter, 2–3 Zeilen (gelb / weiß / pink), schräg (-3°), mit Leuchten,
  im Gameplay-Bereich UNTER der Facecam (y ca. 760–1250), Untertitel währenddessen tiefer. Beispiel: videos/gta6-container-autos/hook_test.jpg.
- Nur EINE Version rendern (1 Minute für TikTok). Für Instagram kürzt Deglau selbst (Ende ~1 s nach letztem Wort) und lädt in 9:16 („Original“) hoch.


## Antwort auf neues Referenz-TikTok (Deglau, 03.12.2026)
- Zusammen mit Hook-Idee + Auftrag IMMER die genauen PowerShell-Schritte mitschicken (jeder Befehl in eigenem Kopier-Block):
  1. PowerShell öffnen  2. `cd C:\Users\anial\Deglau-clips`  3. `claude`  4. Auftrag einfügen.

## Hooks (Deglau, 03.12.2026)
- Hooks müssen mehr catchen / mehr Clickbait: BELOHNUNG zuerst ("So bekommt ihr die beste Sniper im Spiel", "Macht dieses Easter Egg und bekommt nebenbei eine legendäre Sniper").
  Mysteriöse Story-Hooks ("Sniper verschwindet spurlos") sind zu schwach. Trotzdem nichts klar Falsches behaupten ("vielleicht"/"eine der" wenn unsicher).

## Großer Text-Hook – technisch (03.12.2026) – NICHT MEHR BENUTZEN (05.12.)
- `python3 scripts/hook_text.py ov/hook.png "3 LEGENDÄRE:#FFD000" "SNIPER:#FFFFFF" "GRATIS!:#FF3B8C"` → als Icon `{"t":[0,FLASH],"spin":0,"size":900,"y":300}` (mit Facecam; sonst y höher wählen). Darf die Untertitel nicht überdecken.
- Fehlt für einen Satz ein Cam-Take: im Cam-Streifen eine zweite Gameplay-Perspektive zeigen (cam_full_src selbst zusammensetzen, `crop [0,0,1,1]`, `grade false`).

## Facecam-Übergänge (Deglau 04.12.2026)
- Bei jedem Kamera-Wechsel kein harter Schnitt, sondern **Zoom-Schnitt**: abwechselnd normal / 12 % näher + kurzer Zoom-Ruck (+7 %, 6 Frames). KEIN Überblenden (Doppel-Gesicht, Lippen passen nicht).
- Werkzeug: `python3 scripts/cam_takes.py videos/<thema>` (voice.m4a + words.json + cam/*.mp4) → cam_full_src.mp4 + cam_plan.json, meldet Sätze ohne Take.

## Titelbild NEU (Deglau 04.12.2026)
- Alter Stil (verschwommen, kleiner Text oben+unten, Logo Mitte) zu unübersichtlich. Jetzt `python3 scripts/cover_v2.py cover_v2.json`:
  scharfes knalliges Spielbild (ohne HUD/Texte, per rect wegschneiden) + RIESIGER Text 2 Zeilen als Frage (z. B. „DIE SONNE / LÖSCHEN?!“, Zeile 2 gelb), Logo klein oben rechts.
- Deglau muss NICHT im Bild sein (kein Gesicht). Roter Kreis/Pfeil optional.

## KEIN großer Text-Hook mehr (Deglau 05.12.2026)
- Am Anfang KEINEN großen Text-Hook (hook.png) mehr einblenden. Einfach normal wie immer: Gameplay läuft, Facecam, Untertitel, Titel-Box, Blitz + Beat.
- Gilt für alle neuen Videos (Steam und GTA). `scripts/hook_text.py` bleibt nur fürs Archiv.

## Keine fremden Logos/Wasserzeichen (Deglau 05.12.2026)
- Kanal-Logos, Controller-Logos, Wasserzeichen oder Namen anderer Creator dürfen NIE im Bild sein (z. B. „HORIZON GAMING“-Controller unten links).
  Beim Prüfen der Frames gezielt die Ecken ansehen; per `rect`/`cx` wegschneiden oder anderen Clip nehmen.

## Stimme ohne Zimmer-Hall (Deglau 06.12.2026)
- Deglau: Aufnahme klang „nach Zimmer, nicht clean“. render.py macht jetzt IMMER vor dem Klarheits-EQ „B“: leichte Rauschminderung (afftdn),
  Mitten-Dröhnen raus (−4 dB bei 400 Hz, −1,5 dB bei 800 Hz) und ein sanftes Gate gegen den Nachhall zwischen den Wörtern.
  Abschalten pro Video mit `"voice_room": false`. Tipp an Deglau: näher ans Mikro, Decke/Kissen/Vorhang hinter dem Mikro hilft am meisten.
- (06.12.) ElevenLabs Voice Isolator getestet → Deglau: NICHT benutzen. Nur der eigene Filter in render.py (voice_room). scripts/voice_isolate.py bleibt nur im Archiv.

## Remotion = STANDARD für Einblendungen (Deglau 06.12.2026: „sieht besser aus mit dem Rauspoppen – mach das für die nächsten Sachen auch“)
- Remotion (Animationen aus Code, React) ist im Repo unter `remotion/` eingerichtet (Version 4.0.545, `npm install` im Ordner, node_modules nicht im Repo).
- Rendern mit Alpha: `bash scripts/remotion_render.sh StepList videos/<thema>/ov/liste.json videos/<thema>/ov/liste_r.mov` → als Icon in edit.json wie die alten .mov. Dateien sind groß (~130 MB) → `*_r.mov` NICHT im Repo (gitignore), bei Bedarf neu rendern.
- Erste Komposition: `StepList` (Schritt-Liste, gleiche liste.json wie overlays.py). Vergleich alt/neu: videos/gta6-dolce-vita/vergleich_remotion.mp4. Deglau fand Remotion besser → ab jetzt Standard.
- **Alle Einblendungen mit `scripts/rov.py`** (statt overlays.py / info_panel.py, die bleiben nur als Notlösung):
  `stamp "TEXT" "#39FF14" 1.4 out.mov` · `place "ORT" 1.6 out.mov` · `counter "$" 0 31750 2.0 out.mov` · `cta 3.0 out.mov ["Zeile 1"]` ·
  `liste liste.json out.mov` · `panel panel.json out.mov` (gleiche JSONs wie vorher). Kompositionen in remotion/src (Stamp, Place, Counter, Cta, InfoPanel, StepList),
  gleiche Leinwand-Größen wie die alten Overlays → `size`/`y` in edit.json bleiben gleich. Ausgabe-Namen auf `_r.mov` enden lassen (groß, nicht im Repo).
- Eigenes Urteil erlaubt: wenn eine neue Animation besser passt, in Remotion bauen.

## Auto-Videos: Auto IMMER groß + mittig (Deglau 06.12.2026)
- „Wenn wir Autos vorstellen … das Auto immer im Vordergrund, mittig, direkt gezeigt“ (wie beim Vorbild-Creator). Nicht klein unten im Bild.
- In edit.json pro Auto-Szene `"zoom"` + `"cy"` (+ `"cx"`) setzen (render.py kann das seit 06.12. auch im normalen Modus):
  Verfolger-Kamera (Auto unten im Spielbild): `"zoom": 1.6, "cy": 1, "cx": 0.5` · Auto von der Seite/vorne: `"zoom": 1.2, "cy": 0.85`, cx auf das Auto.
  Karten/Menüs ohne Zoom lassen. Danach Kontaktbogen prüfen: Auto mittig, nichts Wichtiges abgeschnitten.
- (07.12.) Wenn Deglau über ein Auto redet, muss es **direkt gezeigt** werden – im Clip-Auftrag immer Showcase-Clips, die zeigen,
  was das Auto besonders macht (z. B. kugelsicher → Leute schießen drauf, Scheiben bleiben heil; schnell → Vollgas; Offroad → Gelände).
  Diese Clips kommen in den Hook und immer dann ins Bild, wenn das Auto genannt wird.

## Cam erst nach dem Hook (Deglau 08.12.)
- Erste ~4–5 s (Hook bis Blitz) NUR Gameplay, danach Facecam einblenden: in edit.json `"facecam": {..., "start": <flash>}`. Gilt ab jetzt für Videos mit Cam.
- ~~(08.12.) Erster Clip im Hook: RUHIGE Aufnahme~~ → ersetzt 17.12.: coolste Stellen zuerst. (alt:, kein wackeliger/schneller Kameraflug – lieber eine Szene mit mehreren Figuren (Deglau).)
- (17.12. ersetzt: Cam jetzt genau beim Blitz, render.py-Standard) ~~(09.12.)~~ die ersten ~5 Sekunden NUR Gameplay (damit man mehr vom Gameplay sieht), danach Cam. render.py macht das automatisch: Cam ab max(Blitz, 5 s), ohne extra Eintrag in edit.json.
- (09.12.) Deglau: Gameplay war „zu rangezoomt“. Bei Kino-Trailern mit schwarzen Balken/Untertiteln (rect) IMMER `"wide": 2.2` in edit.json – sonst sieht man nur ~30 % der Bildbreite. Normale 16:9-Clips weiter Standard 1.5.

## Steam-Sale-Intro (Deglau 11.12., nach Referenz videos/dying-light/ref/)
- Für Rabatt-Videos: Steam-Logo knallt in die Mitte, drumherum Rabatt-Schilder (-90 %, -80 %, -100 % …), weiße Speed-Lines aus Ecken/Rändern, Hintergrund = unscharfes Gameplay.
- `python3 scripts/rov.py sale 4.5 videos/<x>/ov/sale_r.mov [sale.json]` (eigene Schilder per json {"badges": [{text,x,y,rot,size,color}]}) → als icon mit size 1080, y 0.
- Segment darunter mit `"blur": 18` unscharf machen.
- Während des Sale-Intros keine Wort-Untertitel (`"hide_captions": [[0, <Intro-Ende>]]`), sonst liegen sie auf dem Steam-Logo.
- (11.12.) Titelbild bei Rabatt-Videos: Steam-Logo + Rabatt-Schilder oben (Standbild aus `rov.py sale … ov/sale_cover.json`, nach oben verschoben auf leicht unscharfes Gameplay = cover_bg.png), Text unten. Höchstens ~5 Schilder, sonst zu voll. Beispiel videos/dying-light/.

- (11.12.) Fehlt für das Ende ein Cam-Take: `"facecam": {..., "until": <Sekunde>}` → ab da Gameplay im Vollbild bis zum Schluss (Beispiel videos/i-am-jesus-christ/).
- (12.12.) **Free-Game-Intro** (Deglau): wie Steam-Sale-Intro, aber Schilder FREE / 0 € / -100 % und zuletzt groß FREE GAME; Schilder ploppen nacheinander, **jedes mit `plop`** (sfx genau auf den Pop: Frame start + i*stagger). `rov.py sale <dauer> out.mov free.json` mit {"start":12,"stagger":6,"badges":[…]}. Beispiel videos/stalzone/ov/free.json.
- (12.12.) Orte im Script: **Land als Oberbegriff** (z. B. „Südkorea“), keine Städtenamen wie „Seoul“ – „juckt nicht“ (Deglau).
- (14.12.) Deglau: das letzte Insta-Video ging „richtig viral“ → Insta-Beschreibung so beibehalten: kurzer Hook-Satz + Emojis + Aufforderung (markieren/kommentieren), Hashtags = #<spielname> + 1–2 Genre-Tags (z. B. #zombiegame #extractionshooter / #gratisgame #freegame) + #gaming #whattoplay #newgames #steam #deglaugaming (Beispiele: videos/nakwon/posts.md, videos/stalzone/posts.md).
- (14.12.) Meldet cam_takes „KEIN PASSENDER TAKE“, obwohl es einen gibt (Take mit vielen Wiederholungen): Satz-Stück per Hüllkurven-Korrelation einzeln im Take suchen (cam_takes.env), cam_plan.json von Hand setzen, `cam_takes.build(d, plan)`.
- (15.12.) **Viral-Recherche vor dem Script** (Deglau): Deglau nennt ein Spiel → Claude schickt den Auftrag aus `referenz/viral-recherche-auftrag.md` (SPIEL ersetzt) + PowerShell-Befehle → Deglau schickt `viral_analyse.txt` → Hook, Aufbau, Titel-Box, Titelbild und Hashtags daran anpassen (Muster übernehmen, nicht 1:1 kopieren).
- (17.12.) **NIE einen Clip/Shot zweimal im selben Video benutzen** (Deglau) – immer neue, lustige Clips. Vor dem Rendern Shot-Grenzen per ffmpeg scene-Detection holen und prüfen, dass kein Shot doppelt vorkommt (auch nicht ein anderer Ausschnitt aus demselben Shot). Wenig Material → mehrere Trailer laden.
- (16.12.) Parodie-Ziele (Promi-/Diktator-Karikaturen aus dem OFFIZIELLEN Trailer) DÜRFEN gezeigt werden, wenn Deglau „die sehen bekannt aus“ o. ä. sagt (Deglau). Keine echten Namen im Text/Untertitel. Echte verbotene Symbole (Hakenkreuz) nie zeigen – vorher prüfen.
- (15.12.) Wenn der Spielname nicht im Hook vorkommt: **Spiel-Kachel einblenden, wenn Deglau im Outro „gibt's auf Steam“ sagt**, damit man den Namen sieht.
- (15.12.) Bei der Viral-Analyse: Gags, die in den viralen Videos gut ankommen (z. B. Gelber-Schnee/Pinkel-Gag), DÜRFEN als Text rein, auch ohne passendes Trailer-Bild (Deglau, 15.12.) – Bild dann eine passende Nachbar-Szene. „Gratis/Demo“-Hooks vorher auf Steam prüfen (Demo kann nach Release weg sein).
- (17.12.) **Video beginnt mit den COOLSTEN Stellen des Spiels** (Explosionen, Feuergefechte, Monster …) – wer sofort sieht, dass das Game geil aussieht, guckt weiter (Deglau). Gilt statt „ruhiger erster Clip“.
- (17.12.) **Cam läuft genau beim Blitz/Beat ein** (nach dem Hook-Satz, „Einlauf“ zum Beat): `"facecam": {..., "start": <flash>}` (Deglau). Ersetzt „Cam erst ab 5 s“.
- (17.12.) Nennt Deglau andere Spiele (z. B. „Rust, Tarkov und Satisfactory“), deren **Steam-Kacheln klein nebeneinander einblenden**, jede genau bei ihrem Wort, mit **kurzem Aufleuchten** (`"glow": true` im Icon, render.py) + mouse_click. Beispiel: videos/ormod-directive/edit.json.
- (17.12.) Bei süßen/Cozy-Spielen (z. B. Tier-Simulator): Hook mit den SÜSSESTEN Tier-Szenen starten (Deglau) – „coolste Stellen zuerst“ heißt je nach Spiel: Action → Explosionen, Cozy → süße Tiere.
- (17.12.) Deglau schickt oft mehr Cam-Takes als nötig, auch vertauscht → `cam_takes.py` sucht die passenden automatisch raus.

- **Scriptlänge (Deglau, 28.12.2026):** „Lass mich mehr reden, damit es nicht so lang zieht“ → Scripts eher **40–50 s** gesprochen statt 25–35 s.

- **Aufnahme-Mikro (Deglau, 31.12.2026):** In der Aufnahme-App immer **„Wave Link MicrophoneFX (Elgato Wave:3)“** wählen (nur Stimme mit Wave-Link-Filtern, ohne Spiel-/Discord-/Musik-Ton). Ist Wave Link geschlossen → „Mic In (Elgato Wave:3)“. NICHT: Wave Link Stream (enthält PC-Sound), Wave Link Monitor (Kopfhörer-Mix), EMEET-Cam- oder Corsair-Headset-Mikro (schlechter).

- **Zu wenig Material für 1 Minute (31.12.2026):** Steam-Screenshots (appdetails `screenshots`) als 3-s-Zoom-Clips (ffmpeg zoompan, abwechselnd rein/raus) für die Montage nutzen statt Shots zu wiederholen.

- **Cam-Sync prüfen (31.12.2026):** Nach cam_takes.py jeden Abschnitt kontrollieren: Cam-Ton ab (Voice-Start + off) ausschneiden, transkribieren, Wortzeiten mit words.json vergleichen. Auch Abschnitte mit r≈0.8 können der falsche Take sein.

- **Verwandlungs-Szenen (31.12.2026):** Wenn Deglau etwas wie „aus einer 3 eine 8“ sagt, muss das Ergebnis (die fertige 8) GENAU beim Wort zu sehen sein und kurz stehen bleiben. Nicht wegschneiden, bevor das Ergebnis da ist. Notfalls Shot in Tempo-Stücke teilen (langsam/schnell).

- **Lustige Szenen (Deglau, 31.12.2026):** Wenn Deglau „lustige Clips“ will: die witzigsten Trailer-Momente (Reaktionen, Fails, knapp entkommen) nach vorne und an die passenden Sätze. Fremdes Gameplay aus der Referenz trotzdem NICHT verwenden – nur offizielles Material.

- **Transkription (01.01.2027):** `python3 scripts/tr3.py <audio/video> <out.json> "<Namen>"` (faster-whisper medium, Bindestrich-Teile werden zusammengefügt). Neuer Container → vorher `pip install faster-whisper`. Trailer müssen in neuen Containern neu geladen werden (Steam-API).
