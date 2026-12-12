# STALZONE – Script (Steam, App 1818450)

**Fakten (Steam, 12.12.2026):** EXBO, **kostenlos spielbar** (Free-to-Play, Käufe im Spiel), seit 9. Dez. 2022 auf Steam.
Extraction-Shooter wie ein MMO, Sperrzone von Tschernobyl, Fraktionen, **5-Spieler-Squads**, PvP + Koop.
Ausrüstung bleibt beim Tod („Lose fights, not gear“), nur der gefundene Loot ist weg. Kein Wipe, Handel mit Spielern, Story mit Quests.
Winter-Event „Frozen Wind“: 2. Dezember bis 3. März (Trailer-Ende).
Trailer: trailer_frozen.mp4 (86 s, „Frozen Wind trailer“, neuester), trailer_gameplay.mp4 (58 s, „Gameplay [EN]“). Nicht im Repo, neu laden über die Steam-API.

## Intro (Deglau 12.12.)
Steam-Logo knallt rein, dann ploppen die Schilder FREE, 0 €, FREE, -100 % und zuletzt groß FREE GAME auf, **jedes mit Plop**.
- Overlay: `python3 scripts/rov.py sale <dauer> videos/stalzone/ov/free_r.mov videos/stalzone/ov/free.json`
- Schilder kommen bei Frame start + i*stagger (12, 18, 24, 30, 36) → Plops bei 0,4 / 0,6 / 0,8 / 1,0 / 1,2 s, Steam-Sound bei 0.
- Vorschau: free_preview.mp4 (nicht im Repo)

## Script V1 (~30 s)
**Hook**
Gratis-Game-Alarm! Dieser Extraction-Shooter ist komplett kostenlos,
und du kannst ihn mit bis zu vier Freunden zocken.

**Teil 1 – Die Zone**
Ihr seid in der Sperrzone von Tschernobyl, und die ist gerade komplett eingeschneit.
Überall gibt's Mutanten, gefährliche Anomalien
und andere Spieler, die nur auf euren Loot warten.

**Ich bin Deglau**
Ich bin Deglau und stelle euch jeden Tag neue Spiele vor,
also folgt mir doch gerne, um keine mehr zu verpassen.

**Teil 2 – Das Beste**
Und das Beste: Wenn du stirbst, verlierst du nicht deine ganze Ausrüstung,
nur das, was du unterwegs gefunden hast.
Im Lager handelst du mit anderen Spielern, und es gibt sogar eine richtige Story mit Quests.

**Outro**
Das Spiel heißt STALZONE und ist komplett kostenlos auf Steam,
also perfekt für deine arbeitslosen Freunde – markiert sie, und jetzt viel Spaß euch.

## Hook-Alternativen
- B: „Gratis-Game-Alarm! Dieser Extraction-Shooter kostet null Euro – und du verlierst nicht mal deine Ausrüstung, wenn du stirbst.“
- C: „Gratis-Game-Alarm! In diesem kostenlosen Shooter überlebst du mit deinen Freunden in Tschernobyl.“

## Titel-Box
„Gratis Shooter / in Tschernobyl“ ☢️🔫 (Alternative: „Komplett / kostenlos“ 🆓🔫)

## Szenen-Plan (Sekunden)
- Intro-Hintergrund (unscharf): frozen 12 (Schnee, Panzer)
- Hook danach: frozen 10 (Schnee, Gruppe vor einem), 30 Schießen mit Explosion, 70 Hubschrauber über Gleisen
- Tschernobyl eingeschneit: frozen 8–9 (Text unten links → cx), 20 Sniper im Schnee, 24–26 Gleise/Brücke
- Mutanten: gameplay 24 (Mutant), frozen 32 Ballern; Anomalien: frozen 58–60 Blitze
- Andere Spieler: gameplay 20, frozen 28–30
- Ausrüstung: gameplay 28–30 (Text „LOSE FIGHTS, NOT GEAR“ → kurz oder cx), frozen 34 Ausrüstung
- Handel: gameplay 32–35 Lager mit Spielern (Text in der Mitte → vorher/nachher), Story: gameplay 38, frozen 48–50 Dialog
- Outro: frozen 52 Gasmaske, 54–56 Soldat vor Anlage, 64 Kampf
- Vermeiden: frozen 6/22/38–46/82–86 und gameplay 0–6/18/48–58 (Text-/Logo-Tafeln), frozen 76–80 Event-Tafel
