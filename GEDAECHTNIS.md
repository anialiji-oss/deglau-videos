# 🧠 Gedächtnis – Stand der Zusammenarbeit Deglau × Claude

> **Für jeden neuen Chat:** Diese Datei zuerst lesen (dazu `CLAUDE.md` und `STIL.md`).
> Nach jeder erledigten Aufgabe hier unten „Offen“ und „Verlauf“ aktualisieren und `python3 scripts/uebersicht.py` laufen lassen.
> Deglau liest das Projekt in **Obsidian** (Ordner `C:\Users\anial\Deglau-Notizen`, holt Updates mit `git pull`).

## Wer, was, wo
- **Deglau** (TikTok @deglaugaming), deutschsprachig, macht GTA-6-Tipps/Easter-Egg-Videos + Spielvorstellungen (Steam/Indie).
- Plattformen: TikTok, YouTube Shorts, Instagram Reels.
- Projekt/Gedächtnis: GitHub `anialiji-oss/deglau-videos` (Branch `main`). Commits als „Deglau“ <ani.aliji@gmail.com>.
- Deglaus PC: Clips unter `C:\Users\anial\Deglau-clips\` (Themen-Ordner z. B. `gta6\fuchs`, `spiele\every-last-grain`),
  Kamera-Videos verkleinern: `powershell -ExecutionPolicy Bypass -File .\facecam_klein.ps1` → Ordner `facecam`.
  Auf dem PC läuft ein eigener „PowerShell-Claude“ (`cd C:\Users\anial\Deglau-clips` → `claude`), der Clips mit yt-dlp lädt.
- Upload-Limit im Chat: ~30 MB pro Datei.
- ACHTUNG: Clips im Scratchpad gehen bei einem Neustart des Cloud-Containers verloren (passiert 02.12.). Fertige Schnittpläne/Scripts sind im Repo sicher; Clips ggf. neu anfordern (liegen auf Deglaus PC).
- Neuer Container: `pip install faster-whisper "rembg[cpu]" scipy` nötig.

## Ablauf GTA-Video (Standard)
1. Deglau schickt ein Referenz-TikTok (Download_XX.mp4) oder Thema → Claude: ansehen, transkribieren, Websuche, Fakten prüfen.
2. Claude schickt Hook-Idee + **PowerShell-Befehle (cd …, claude)** + **Auftrag für PowerShell-Claude** (Ordner, Hintergrund, Suchbegriffe, Clip-Liste inkl. 2–3 Showcases,
   `uebersicht.txt` mit GEPRÜFTEN Fakten + Widersprüchen, `quellen.txt`). Nur YouTube ab Release, 1080p, keine Facecam/Streams/Reuploads.
3. Deglau schickt Clips + `uebersicht.txt` → Claude schreibt Script in Deglaus Worten (nie TikTok kopieren), nennt was im TikTok falsch ist.
4. Deglau nimmt auf (CapCut-Audio; optional Kamera, oft satzweise in Einzelclips) → Claude schneidet:
   Video **immer 1 Minute** bei GTA, Titelbild (`cover_cutout.py`) + `titelbild_insta.jpg`, `posts.md`, Beschreibungen **auch in den Chat**.
5. Bei Spielen (Steam): Trailer per Steam-API, Länge = ~1 s nach letztem Wort, außer Deglau sagt „1 Minute“ (dann beide Versionen anbieten).

## Wichtigste Vorlieben (Kurzfassung – Details in STIL.md)
- Fakten müssen stimmen; was im TikTok falsch ist, ehrlich sagen und im Script weglassen/umformulieren.
- Einblendungen: Info-Boxen mit Haken, Ortsschilder, Stempel, Geld-Zähler (+$100 → echter Betrag), Folgen-Button, GTA-Kachel mit Swoosh,
  Mausklick-Sound bei Boxen. **Am Ende immer Schritt-Liste** („Screenshot machen!“).
- Kein Reinzoomen/Shake/Abdunkeln vor dem Blitz. Stimme mit EQ „B“ (klarer). Deglau spricht schnell → Scripts eher kurz.
- Beschreibungen: keine Gameplay-Credits, allgemeine Hashtags (#gaming #whattoplay #newgames #indiegame #steam …; bei GTA #gta6 #gtavi).
  Kein „Casino“ o. ä. (TikTok-Richtlinien).
- Titelbild: Objekt freigestellt mit weißem Rand groß in der Mitte, Text oben/unten, keine anstößigen Motive (z. B. Bikini) wählen.
- Facecam (seit 01.12.): oben 1080x640, nur solange Deglau spricht, danach volles Gameplay. Deglau postet aber evtl. erst ohne Cam →
  immer auch `…_ohne_cam.mp4` anbieten.
- Abgelehnt/nicht machen: fremde Videos 1:1 kopieren, Nacktheit/sexualisierte Inhalte, YouTube-Sperren umgehen, Secrets ausgeben.

## Offen
- TONTICS: GALLERY HEIST (0101_1.mp4 + 9 Cams): 2 Versionen GESCHICKT (tontics.mp4 49,7 s / tontics_1min.mp4 60 s), lustige Trailer-Szenen (Tanz neben Wache, Disko im Archivraum, Klo, Wache trägt Dieb). Cam-Sync Wort für Wort geprüft (alle 9 Abschnitte ok). Warte auf Feedback.
- DRAW A LIE (Download_67, 1231_1.mp4 + 6 Cams): 2 Versionen GESCHICKT (draw_a_lie.mp4 40,5 s / draw_a_lie_1min.mp4 60 s, Montage aus Steam-Screenshots als Zoom-Clips). ACHTUNG: Deglau sagt „14. November“ – richtig ist 14. JANUAR (Untertitel + Stempel korrigiert, Ton nicht) → gefragt, ob er den Satz neu aufnimmt. Warte auf Feedback.
- HACKUSATION (Download_66): V1 GESCHICKT (hackusation.mp4, 60,9 s – er hat ~60 s gesprochen, daher nur EINE Version = schon 1 Minute). Cam 27,5–43,7 von Hand gesetzt (mehrere Ansätze in den Takes). Titelbild GUILTY BANNED, posts.md. Warte auf Feedback.
- ALIENS TOOK MY STUFF (App 4441950): Trailer geladen, Script V1 geschickt (videos/aliens-took-my-stuff/script.md) → warte auf OK + Aufnahme. Playtest bis 28.12. anfragbar.
- GTA 6 MODS (Download_60): V1 GESCHICKT – normal (gta6_mods.mp4, 50,4 s, edit_kurz.json) + 1 Minute (gta6_mods_1min.mp4, edit.json), Titelbild Superman-Laser, posts.md. Warte auf Feedback.
- **SNOWBALLZ:** Video V2 = 1 Minute (Deglau 19.12.: „mach 1 min“, Montage 34,3–60 s, jeder Shot nur 1x) geschickt → warte auf Feedback. Neu-Render: `python3 scripts/render.py videos/snowballz/edit.json` (Trailer neu laden).
- **Animal Shelter 2:** Video V1 geschnitten + geschickt (17.12., 39,3 s, 10 Cam-Takes, davon passende automatisch rausgesucht) → warte auf Feedback. Neu-Render: `python3 scripts/render.py videos/animal-shelter-2/edit.json` (Trailer neu laden).
- **ORMOD: Directive:** Video V1 geschnitten + geschickt (17.12., 47,5 s, 8 Cam-Takes) → warte auf Feedback. Neu-Render: `python3 scripts/render.py videos/ormod-directive/edit.json` (Trailer neu laden, siehe script.md).
- **Agents 404:** Video passt laut Deglau. Danach doppelte Clips gefunden → edit.json korrigiert (keine Doppel-Shots mehr, Flur-Shot 38.35–40.4 mit Dessous-Figur raus, dafür Schnurrbart-Gag 2.67), aber NICHT neu gerendert (Deglau hat abgebrochen). Bei Bedarf: `python3 scripts/render.py videos/agents-404/edit.json`.
- **Clear the Snow:** Video fertig (32,4 s) = erster Test der Viral-Recherche-Methode → Deglau schaut, wie es läuft (Aufrufe mit früheren Videos vergleichen). Bis dahin bei neuen Spielen weiter mit Viral-Recherche + viralsten Hooks. Keine Zweit-Accounts, keine Varianten-Tests (Deglau, 16.12.).
- **Neu ab 03.12.:** jedes Video mit Facecam (siehe STIL.md). **Seit 05.12. KEIN großer Text-Hook mehr** – Anfang normal mit Gameplay. Nur eine Version rendern; Insta kürzt Deglau selbst.
- **Instagram-Reichweite (03.12.):** Deglaus Reels wurden am PC ohne „Original“ hochgeladen → auf Instagram zugeschnitten (Logo/Titel/Facecam weg, kein Vollbild). Ab jetzt: Zuschneiden → „Original“ (9:16) oder am Handy hochladen. Beste alte Videos evtl. neu hochladen.
- Facecam weiter testen: Licht (warmweiß vom linken Monitor), Script direkt unter die Kamera, mehr Mimik, aufrecht sitzen.
- Ältere Ideen ohne Clips: goldener Rolls-Royce, Dimensions-Koffer.

## Verlauf (neueste oben)
- 01.01.2027: Tontics geschnitten. Neuer Container: faster-whisper fehlte → `pip install faster-whisper`; Transkription jetzt als `scripts/tr3.py` im Repo (vorher nur im Scratchpad).
- 31.12.2026: Download_68 = Tontics: Gallery Heist (erst Act Normal/Sussy NPC geprüft – passten nicht). Referenz-Gameplay gehört anderem Creator → nicht verwenden, nur Trailer. Script V1.
- 31.12.2026: Draw a Lie – Deglau: „malt aus einer 3 eine 8“ zu früh geschnitten. Mal-Szene jetzt 9,6–13,0 s in 3 Tempo-Stücken (3 sichtbar bei „3“, fertige 8 bei „8“, danach gehalten).
- 31.12.2026: Draw a Lie – Deglau: Cam nicht synchron. Ursache: cam_takes hatte für 11,8–13,9 s den falschen Take (14-22-04 statt 14-19-43). Geprüft, indem die Cam-Tonspur ab Voice-Zeit+Offset transkribiert und mit words.json verglichen wurde → alle anderen Abschnitte exakt. cam_plan.json korrigiert, beide Versionen neu.
- 31.12.2026: Draw a Lie geschnitten (edit_kurz.json + edit.json). Liar's-Bar-Kachel bei „Liar's Bar“ (0,44 s). Wenig Trailer-Material → Steam-Screenshots als Zoom-Clips (stills/, zoompan 3 s) für die 1-Minuten-Montage. Store-Clips x2/x3 = gleiche Szenen wie Trailer → jeweils nur eine Quelle.
- 29.12.2026: Download_67 = Draw a Lie (im TikTok nur „Paint your Bluff!“ aus dem Trailer). Steam-Recherche, Trailer, Kacheln (Spiel + Liar's Bar), Script V1 ~40–45 s (Deglau will länger reden, vgl. Hackusation).
- 28.12.2026: Hackusation geschnitten. Trailer + Store-Clips zeigen dieselben Szenen → jede Szene nur aus einer Quelle; leichte Zeitlupe (0,75–0,9) weil wenig Material. Ende: Steam-Capsule (header.jpg) mit Zoom statt Trailer-Logokarte. cam_takes erwischt bei mehreren Ansätzen im Take den falschen → cam_plan.json von Hand korrigieren + cam_takes.build().
- 28.12.2026: Download_66 (soltekl, Hackusation) – Deglau will das Video, Anfang der Referenz als Idee. Steam-Recherche, Trailer + 5 Store-Clips geladen, Script V1.
- 21.12.2026: Aliens Took My Stuff – Steam-Recherche (Koop 1–4, Playtest bis 28.12.), einziger Trailer (Announce) geladen, Script V1.
- 21.12.2026: GTA 6 Mods geschnitten: Aufnahme 1221_1 + 10 Cam-Takes (alle gefunden), Blitz 5,72. Zwei Versionen (normal 50,4 s + 1 Minute mit Montage). Zuschnitte: Kingy-Steuerung + „Compiling pipelines“ (rect), Vitorini-Text beim Huhn. Er sagte „TikTok“ statt Roblox – Bild zeigt Roblox-App.
- 21.12.2026: Download_60 (GTA 6 Mods) – erst als Fake eingeschätzt, Deglau: „ist echt, sieht man öfter“. Nachrecherche: stimmt (inoffizieller PC-Port aus Leak + PS5-Jailbreak; Star-Wars-Mod, Android-Handy-Mod). iPhone/Discord, Roblox, Skateboard unbestätigt. Recherche in videos/gta6-mods/recherche.md, Clip-Auftrag an Deglau geschickt. Keine Download-Hinweise (Piraterie).
- 15.12.2026: Clear the Snow (6,79 €, Koop bis 4) – Trailer geladen, Viral-Recherche-Auftrag an Deglau geschickt (erstes Mal).
- 15.12.2026: Clear the Snow – viral_analyse.txt (16 Shorts) ausgewertet, Script V1 geschrieben (Hook „Freunde gründen Schneeräum-Firma, keiner arbeitet“, CTA „Schick das dem Freund …“). „gratis“ weggelassen (keine Demo mehr). V2: Gelber-Schnee-Gag rein (Deglau: auch ohne Bild okay). Spiel-Kachel bei „Gibt's auf Steam“ im Outro einblenden (Name nicht im Hook).
- 15.12.2026: Hashtags: KEIN #fyp mehr (Deglau). Clear the Snow geschnitten – Voice 1215_3.mp4 (freestyle: „Ich bin Deglau“ erst nach den Features, Name nur über Spiel-Kachel bei „Steam“), 6 Cam-Takes (2 kamen nach), 32,4 s. Quellen rel=trailer_release, alt=trailer_alt; Szenenwechsel per ffmpeg scene-Detection gesucht (Trailer schneiden schnell). Pinkel-Szene gibt es doch im Release-Trailer (Tankstellen-Dach, rel 9.0–9.8) → bei „keiner arbeitet“. alt-Logo ab 61,2 s. Cover: alt 34.6 (Halle mit Traktoren) „EURE EIGENE SCHNEERÄUM-FIRMA!“.
- 16.12.2026: Agents 404 (App 4686110, noch nicht erschienen, Koop-Stealth-Komödie) – Trailer geladen, Problem-Szenen notiert (Dessous 0:33–37), Viral-Auftrag geschickt. Analyse (15 Videos) da → Script V1: Ziele andeuten + „schlechteste Agenten der Welt“ + Freunde im 1. Satz. Kein „gratis testen“ (Playtest auf Steam nicht bestätigt), keine echten Personen.
- 17.12.2026: Regel: nie einen Clip doppelt benutzen (STIL.md). ORMOD: Directive (App 3424730, erscheint 2027, Demo noch nicht da) – 4 Trailer geladen, Viral-Auftrag geschickt. Analyse da → Script V1 freigegeben → Aufnahme 1217_2.mp4 + 8 Cam-Takes → Video V1 (coolste Stellen zuerst, Rust/Tarkov/Satisfactory-Kacheln mit Aufleuchten, Cam ab Blitz 7,1 s). Script V1 (Hook „Rust, Tarkov und Satisfactory hätten ein Kind“ + Playtest ab heute, PvE-Server als Antwort auf die größte Frage).
- 16.12.2026: Agents 404 geschnitten (1216_31.mp4, 7 Cam-Takes, 33,6 s). V2: auf Deglaus Wunsch bei „ziemlich bekannt aus“ die Diktator-/Kim-Parodien drin (Flaggen nur Fantasie-Symbol im Nazi-Stil, kein Hakenkreuz; Trump-Parodie nicht im aktuellen Trailer); eingebrannte Trailer-Untertitel mit rect 0.78 weg. Titelbild: Agent james_bonk mit Glubschaugen (14.5) „DIE DÜMMSTEN AGENTEN DER WELT!“.
- 15.12.2026: NEUER Ablauf: Viral-Recherche pro Spiel über PowerShell-Claude (Vorlage referenz/viral-recherche-auftrag.md).
- 15.12.2026: Besiege Together auf 1 Minute (Deglau): Montage 34,3–60 s mit Beat. Achtung: „BESIEGE“-Logo im Trailer schon ab ~82,8 s.
- 15.12.2026: Besiege Together FERTIG (besiege_together.mp4, 34,3 s, Aufnahme 1215_2.mp4 + 7 Cam-Takes). Trailer-Hinweis „pre-alpha“ unten per rect [0,0,1,0.93] weg. Untertitel „der Glonteller … formen“ → „Deglau und stelle … vor,“. Titelbild Kanonen-Salve 62.6.
- 14.12.2026: Wreckreation 2 FERTIG (wreckreation_2.mp4, 40 s, Aufnahme 1214_2.mp4 + 7 Cam-Takes). cam_takes fand den Satz 6,9–12,7 s nicht (Take 17-59-12 mit vielen Wiederholungen) → per Hüllkurven-Vergleich von Hand: off 61.94 bzw. 17-59-40 off -9.16, dann cam_takes.build(). Titelbild fliegendes Auto 48.3 cx .3.
- 14.12.2026: Wreckreation 2 – Trailer geladen, Script V1 (videos/wreckreation-2/script.md), warte auf Aufnahme. Deglau: letztes Insta-Video ging richtig viral → Hashtag-Stil beibehalten (STIL.md).
- 13.12.2026: Download_57 (GTA 6 DeLorean, Code 1985) geprüft → nicht bestätigt/eher fake, nicht gemacht. Download_58 = Besiege Together (Spiderling, Game Awards) – Trailer geladen, Script V1 in videos/besiege-together/script.md. Warte auf Aufnahme.
- 12.12.2026: NAKWON V2 auf 1 Minute (Deglau): Gameplay-Montage 42,9–60 s mit Beat. Untertitel „China“ → „Südkorea“ (Ton sagt weiter „China“, Deglau wollte keine Neuaufnahme).
- 12.12.2026: NAKWON FERTIG (nakwon.mp4, 42,9 s, Aufnahme 1212_5.mp4 + 7 Cam-Takes, frei gesprochen statt Script). Trailer-Untertitel per rect [0,0,1,0.86] weg. Titelbild schreiender Zombie 35.3.
- 12.12.2026: STALZONE FERTIG (stalzone.mp4, 32,4 s, Aufnahme 1212_4.mp4 + 5 Cam-Takes). Erstes Video mit Free-Game-Intro (0–3,1 s, Plops bei 0,4/0,6/0,8/1,0/1,2 s). Titelbild im Sale-Stil mit FREE-Schildern (ov/free_cover.json, ohne „FREE GAME“-Schild, weil Text „GRATIS“ schon drunter steht).
- 12.12.2026: STALZONE (gratis Extraction-Shooter, Tschernobyl) – Trailer geladen (Frozen Wind + Gameplay), Script V1, NEU Free-Game-Intro (SteamSale mit FREE-Schildern, start/stagger-Props für Plop pro Schild), Vorschau free_preview.mp4. Warte auf Aufnahme.
- 11.12.2026: I Am Jesus Christ FERTIG (i_am_jesus_christ.mp4, 33 s, Aufnahme 1211_3.mp4 + 4 Cam-Takes). Für das Ende ab 26,3 s gab es keinen Cam-Take → facecam "until": 26.28, danach Gameplay im Vollbild. Deglau sagt im Video „PlayStation, Xbox und PC“ (nicht von mir geprüft). Doppelt geschickte Dying-Light-Takes (17-42-04/-44) ignoriert. Titelbild: Wasserlauf 28.0, „DU SPIELST JESUS IN DIESEM GAME?!“.
- 11.12.2026: I Am Jesus Christ (Screenshot „Keys“) – Trailer geladen, Script V1 in videos/i-am-jesus-christ/script.md. Warte auf Deglaus OK/Aufnahme.
- 11.12.2026: NAKWON: Last Paradise (Download_56, Nexon, Beta 10.03.2027) – Trailer geladen (TGA 2026 Full Trailer + Teaser), Script V1 + Szenen-Plan in videos/nakwon/script.md. Warte auf Deglaus OK/Aufnahme.
- 11.12.2026: Dying Light Titelbild neu im Sale-Stil (Steam-Logo + 5 Rabatt-Schilder + „ZOMBIE-HIT FÜR UNTER 3 EURO?!“), auf Deglaus Wunsch.
- 11.12.2026: Dying Light 1+2 FERTIG (dying_light.mp4, 31,8 s, Aufnahme 1211_1.mp4 + 6 Cam-Takes). Erstes Video mit Steam-Sale-Intro (0–3,15 s, Untertitel dort ausgeblendet: edit.json "hide_captions"). Deglau hat eigenen Hook gesagt („…kostet unter 3 Euro“). Untertitel-Ende per Nach-Transkription korrigiert („markiert eure Freunde“).
- 11.12.2026: Steam-Sale-Intro gebaut (Remotion SteamSale, rov.py sale, render.py Segment "blur") nach Deglaus Referenz (Steam-Logo + Rabatt-Schilder + Speed-Lines). Vorschau videos/dying-light/sale_preview.mp4. Für Dying Light – warte auf Aufnahme.
- 10.12.2026: Dying Light 1 + 2 Rabatt-Video (je −90 %: 2,49 € / 5,99 €) – Script mit Deglaus Hook (videos/dying-light/script.md), warte auf Aufnahme. DL1 in DE-Store-API nicht abrufbar → Deglau prüfen lassen.
- 09.12.2026: Echoranch V2 – weniger Zoom ("wide": 2.2 statt 1.5), Deglau fand Clips zu rangezoomt. Vergleichsbild videos/echoranch/vergleich_zoom.jpg.
- 09.12.2026: Echoranch FERTIG (echoranch.mp4, 31,8 s, Aufnahme 1209_1.mp4 + 6 Cam-Takes). Trailer rect [0,0.1185,1,0.66] (Balken + Untertitel weg). Hook: Mutanten-Eber 53.0, DNA-Monitor 45.1, Monster in Kapsel 49.0. NEU Regel: Cam IMMER erst ab ~5 s (render.py Standard max(Blitz,5)). Titelbild Kapsel-Monster 49.6 cx .22.
- 09.12.2026: Echoranch (Steam 5005080, bald verfügbar, Demo kommt) – Recherche + Script (videos/echoranch/script.md), warte auf Aufnahme.
- 08.12.2026: Ancestors V2 – Anfangsclip getauscht (Deglau: Wackel-Schwing-Clip irritiert) → ruhige Gruppen-Aufnahme expand 35,2 (Affe mit Baby + andere). Regel: Hook-Clip ruhig, gern mehrere Figuren.
- 08.12.2026: Ancestors FERTIG geschnitten (ancestors.mp4, 27,8 s, Aufnahme 1208.mp4 + 5 Cam-Takes). NEU: Cam erst nach dem Hook ("facecam": {"start": flash}) – Deglau: erste ~5 s nur Gameplay, dann Cam einblenden. Trailer-Zeiten IMMER mit exaktem -ss-Einzelbild prüfen (fps-Kontaktbogen war verschoben, Interview-Szenen erwischt). Titelbild Affe evolve 171 s.
- 08.12.2026: Ancestors: The Humankind Odyssey – Recherche + Script (videos/ancestors/script.md), an Deglau geschickt, warte auf Aufnahme.
- 08.12.: Privatjet – 31 Clips + uebersicht da, Script geschrieben (videos/gta6-privatjet/script.md), warten auf Aufnahme. TikTok-Fehler: Jet HAT Advanced-Tracker, kein Laster sondern Van.
- 08.12.: Download_55 Privatjet (Andys Cellerica-Questreihe, Lucia, Kapitel 3) recherchiert (videos/gta6-privatjet/recherche.md), Auftrag an PowerShell-Claude – warten auf Clips. Kugelsicher (Download_53) wartet auch noch auf Clips.
- 07.12.: Download_53 „einziges kugelsicheres Auto“ (Gauntlet Hellfire, Biker-Garage Ambrosia) recherchiert (videos/gta6-kugelsicher/recherche.md), Auftrag an PowerShell-Claude – warten auf Clips. Neue Regel: Auto immer direkt zeigen (Showcase, z. B. Beschuss).
- 07.12.: Life Origins V2 fertig (videos/life-origins-v2, Script C, 27 s → 28 s, 5 Cam-Takes, Gameplay g1–g10 + Trailer, Remotion-Stempel, Titelbild Flugsaurier mit Kreis). Gameplay ist 21:9 → für Titelbild eigenes Hintergrundbild (scharfer Ausschnitt auf Unschärfe, cover_bg.png).
- 07.12.: Life Origins nochmal – Deglau schickte 5 Gameplay-Clips (videos/life-origins/gameplay, nicht im Repo), Script V2 A/B in script.md, warten auf Aufnahme.
- 06.12.: Neue Regel: Bei Autos das Auto groß + mittig (zoom/cy in edit.json, STIL.md). Schutzen damit neu gerendert.
- 06.12.: GTA 6 Schutzen fertig (1206_1, 51 s gesprochen → 60 s, 10 Cam-Takes, erstes Video komplett mit Remotion-Einblendungen, Titelbild „Diesen Maybach gibt es 2 mal?!“). Pinkes Auto nur in Szenen ohne lesbare Graffiti-Wörter (08b cx 0.3, 07a nur Menü rect [0,0,0.3,1]).
- 06.12.: Remotion ist jetzt Standard für ALLE Einblendungen (Stempel, Ortsschild, Geld-Zähler, Folgen-Button, Info-Box, Schritt-Liste) → `scripts/rov.py`.
- 06.12.: Remotion eingerichtet (remotion/, scripts/remotion_render.sh), Test Schritt-Liste alt vs. neu – Deglau: besser, ab jetzt so.
- 06.12.: Stimme ohne Zimmer-Hall (render.py, gilt ab jetzt immer; Zero Hour neu gerendert).
- 06.12.: ElevenLabs Voice Isolator getestet – Deglau will ihn NICHT. Zero Hour wieder mit eigenem Filter gerendert.
- 06.12.: Zero Hour fertig (1206 + 6 Cam-Takes, 34 s, Launch-Trailer, Titelbild Hund „SWAT-Shooter mit Polizeihund?!“). GTA Schutzen als Nächstes (Script fertig, warten auf Aufnahme).
- 06.12.: GTA 6 Schutzen – 23 Clips + uebersicht da, Script-Entwurf (videos/gta6-schutzen/script.md), warten auf Aufnahme.
- 05.12.: GTA 6 Dolce Vita RSX fertig (1205_1 + 15 Cam-Takes, Deglau sprach 79 s → Video 80,5 s statt 1 Min; Titelbild cover_v2 Heckansicht Skyline „Diesen Ferrari einfach behalten?!“). Clip 09b (knappes Outfit) bewusst nicht benutzt. Fix: Horizon-Gaming-Controller-Logo (Sek. 22–24) + Gamer-Guru-Wasserzeichen entfernt.
- 05.12.: Life Origins fertig (1205 + 7 Cam-Takes, 38 s, Titelbild T-Rex „Dinos hören deinen Voice-Chat?!“). NEU: kein großer Text-Hook mehr am Anfang (STIL.md).
- 04.12.: Gallipoli fertig (1204_1 + 7 Cam-Takes, 33,5 s, Update-Hook „Riesiges Update – neue Map“, Titelbild cover_v2 mit Panzer: „Bester Weltkriegs-Shooter hat riesiges Update!“).
- 04.12.: Neuer Titelbild-Stil (cover_v2.py, ohne Gesicht). Put Out The Sun auf 1 Minute verlängert (Gameplay-Montage ab 41,4 s).
- 04.12.: Put Out The Sun fertig (1204 + 9 Cam-Takes, 41 s). NEU: `scripts/cam_takes.py` legt Cam-Takes automatisch an + Zoom-Schnitt bei jedem Kamera-Wechsel (Deglaus Wunsch).
- 03.12.: Fantasy Blacksmith Simulator fertig (1203_11 + 8 Cam-Takes, normal lang 43 s, Facecam + Text-Hook, Steam-Trailer).
- 03.12.: Neue Regel: bei jedem Referenz-TikTok auch die PowerShell-Befehle mitschicken.
- 03.12.: UFO-Sniper fertig (1203 + 9 Cam-Takes, erstes Video mit großem Text-Hook `scripts/hook_text.py`). Satz „Und er hat recht… UFO“ hatte keinen Cam-Take → oben Gameplay (03c) als zweite Perspektive.
- 03.12.: Download_48 UFO-Sniper recherchiert (`videos/gta6-ufo-sniper/recherche.md`), Auftrag an PowerShell-Claude – warten auf Clips.
- 03.12.: Container-Autos fertig (ohne Cam mit 1202-Audio + mit Cam aus Einzel-Takes; Dixi-Satz aus 1202, oben Gameplay). Clips mussten nach Container-Neustart neu geschickt werden.
- 02.12. abends: Aufnahme Container-Autos (1202 + Cam-Takes) – warten auf erneute Clips.
- 02.12.: Obsidian eingerichtet (`Übersicht.md`, dieses Gedächtnis). Download_47 Container-Autos recherchiert.
- 01.12.: Superbikes (Burnished Alvino #1, SFB 1000) – erstes Facecam-Video + Version ohne Cam.
- 30.11.: Every Last Grain (1 Min). Instagram-Analyse: Deglau spricht ~270 Wörter/min (andere ~200–245); Stimme EQ „B“ als Standard.
- 28.11.: 100,000 Tickets (normal + 1 Min, „Casino“ entfernt). Hashtag-Regel.
- 27.11.: Black Widow Emerus, Ratface/Batman, Earbuds.
- 26.11.: Geisterschiff/CS:GO-Messer, Burned Man, Fuchs.
- 24.–25.11.: Portal ins alte Vice City, Baum-Bike, Speed (Ferrari vs. Bugatti), Instagram-Titelbild-Regel.
- Früher: viele GTA-6-Videos (siehe `Übersicht.md`) und Steam-Spielvorstellungen.
- 17.12.2026: Animal Shelter 2 – Steam-Recherche (−41 % = 15,03 €, Koop), 5 Trailer, Script V1 (Hook: eigenes Tierheim + Hunde anziehen; Drohne, verlorene Tiere, Tierarzt-DLC mit MRT). Keine Viral-Recherche (Deglau).
- 17.12.2026: Animal Shelter 2 Video V1: Aufnahme 1217_3, Hook mit süßen Tier-Szenen (Deglau-Wunsch), Cam ab Blitz 6,1 s, Kachel + Steam-Logo + „-41 % RABATT“-Stempel, Titelbild Hund mit Shirt + Mütze „EUER EIGENES TIERHEIM!“.
- 19.12.2026: SNOWBALLZ (App 5618230, 5,84 € −25 %, Update 18.12. Team Elimination/Schneemann-Revive) – Referenz Mildsoss-TikTok, 3 Trailer, Script V1 (Hook: Schneeball trifft wie ein LKW).
- 19.12.2026: Deglau-Mikro (Elgato Wave:3) rauschte → Gain am Rad zu hoch; neue Aufnahme sauber. SNOWBALLZ Video V1 (krasseste Treffer im Hook, Cam ab Blitz 4,42 s, Kachel/Steam/„NUR 5,84 €“, Titelbild „SCHNEEBÄLLE WIE EIN LKW?!“). Neues Hilfsskript fill.py-Methode: Shots automatisch an Szenengrenzen legen.
- 19.12.2026: SNOWBALLZ auf 1 Minute verlängert (25 neue Shots als Montage, Studio-Logo „MOROZ GAMES“ rausgenommen).
