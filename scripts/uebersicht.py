#!/usr/bin/env python3
"""Baut Übersicht.md (Obsidian-Startseite) neu: alle Videos mit Thema, Status, Links. Nach jedem Video laufen lassen."""
import os, glob
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
rows = []
for d in sorted(glob.glob("videos/*/"), key=lambda d: os.path.getmtime(d), reverse=True):
    n = os.path.basename(d.rstrip("/"))
    t = open(d + "script.md").readline().strip("# \n") if os.path.exists(d + "script.md") else ""
    st = [s for s, ok in [("Titelbild", os.path.exists(d + "titelbild.jpg")), ("Beschreibungen", os.path.exists(d + "posts.md")),
                          ("Schnittplan", os.path.exists(d + "edit.json"))] if ok]
    links = " · ".join(f"[[{d}{f}|{f.split('.')[0]}]]" for f in ["script.md", "posts.md", "quellen_uebersicht.txt"] if os.path.exists(d + f))
    rows.append(f"| **{n}** | {t} | {', '.join(st) or '–'} | {links} |")
txt = f"""# 🎮 Deglau Gaming – Übersicht

Startseite für Obsidian. Alles, was Claude sich merkt, steht hier im Projekt.

## Wichtigste Notizen
- [[GEDAECHTNIS]] – Stand, Ablauf, offene Aufgaben (für jeden neuen Chat)
- [[STIL]] – alle Regeln (Hook, Einblendungen, Hashtags, Facecam, Stimme …)
- [[CLAUDE]] – Ablauf „Mach das Game X“
- [[referenz/voiceover-beispiele|Voiceover-Beispiele]] – Ton und Aufbau

## Alle Videos ({len(rows)}, neueste oben)
| Ordner | Thema | Vorhanden | Notizen |
|---|---|---|---|
""" + "\n".join(rows) + "\n\n_Aktualisieren: in PowerShell `cd C:\\Users\\anial\\Deglau-Notizen` und `git pull`._\n"
open("Übersicht.md", "w").write(txt)
print("Übersicht.md:", len(rows), "Videos")
