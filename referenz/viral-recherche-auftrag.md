# Auftrag-Vorlage: virale Videos zu einem Spiel finden (Deglau, 15.12.2026)

Ablauf: Deglau nennt ein Spiel → Claude schickt diesen Auftrag (SPIEL ersetzt) + PowerShell-Befehle →
PowerShell-Claude legt `C:\Users\anial\Deglau-clips\viral\<spiel>\` an → Deglau schickt `viral_analyse.txt` (+ evtl. 2–3 Videos) →
Claude passt Hook, Aufbau, Titel-Box, Titelbild und Hashtags daran an (NICHT 1:1 kopieren, nur Muster übernehmen).

---
AUFTRAG:
Spiel: SPIEL
Ziel: Finde die viralsten Kurzvideos (TikTok, YouTube Shorts, Instagram Reels) über dieses Spiel und analysiere, WARUM sie funktionieren.

1. Ordner anlegen: C:\Users\anial\Deglau-clips\viral\<spiel-name-klein>\
2. YouTube Shorts: mit yt-dlp suchen, z. B.
   yt-dlp "ytsearch50:SPIEL shorts" --flat-playlist --print "%(view_count)s|%(duration)s|%(upload_date)s|%(title)s|%(webpage_url)s"
   und zusätzlich auf Deutsch („SPIEL deutsch“, „SPIEL koop“) und Englisch („SPIEL gameplay“, „SPIEL review“).
   Nur Videos bis 90 Sekunden. Nach Aufrufen sortieren, die Top 10 nehmen.
3. TikTok: yt-dlp kann TikTok nicht zuverlässig durchsuchen. Probier die Hashtag-Seite (tiktok.com/tag/<spielname>) bzw. eine Websuche
   „site:tiktok.com SPIEL“. Klappt das nicht, schreib es in die Datei – Deglau kann dann Links aus der TikTok-App reinkopieren.
4. Die 5 Videos mit den meisten Aufrufen herunterladen (yt-dlp, max. 1080p) und je die ersten 5 Sekunden genau ansehen/anhören
   (Untertitel mit --write-auto-subs, falls vorhanden).
5. Datei viral_analyse.txt schreiben, pro Video:
   - Link, Kanal, Aufrufe, Likes, Kommentare, Länge, Datum
   - HOOK wörtlich (erster Satz) + was in den ersten 2 Sekunden im Bild zu sehen ist
   - Text auf dem Bild am Anfang (Titel/Overlay) wörtlich
   - Aufbau (z. B. Hook → 3 Features → Name → CTA), Sprechtempo, mit/ohne Facecam, Musik
   - Videotitel + Beschreibung + ALLE Hashtags
   - Top-Kommentare (3–5): was finden die Leute gut / was fragen sie?
6. Am Ende ZUSAMMENFASSUNG:
   - Welche Hooks/Formulierungen kommen bei den Top-Videos immer wieder vor?
   - Welche Szenen/Features zeigen sie zuerst?
   - Welche Hashtags kommen am häufigsten vor (Liste mit Anzahl)?
   - Durchschnittliche Länge der Top-Videos
7. Nichts hochladen, nichts posten, keine Konten anlegen. Nur suchen, laden, analysieren.
---
