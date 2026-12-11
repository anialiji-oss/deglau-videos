#!/usr/bin/env python3
"""Remotion-Einblendungen (Deglau 06.12.2026: „sieht besser aus mit dem Rauspoppen – ab jetzt so“). Gleiche Befehle wie overlays.py:

python3 scripts/rov.py stamp   "KEINE POLIZEI" "#39FF14" 1.4 out.mov
python3 scripts/rov.py place   "NEPTUNE CIRCLE" 1.6 out.mov
python3 scripts/rov.py counter "$" 0 40650 2.0 out.mov
python3 scripts/rov.py cta     3.0 out.mov ["FOLG MIR FÜR NEUE GAMES"]
python3 scripts/rov.py liste   liste.json out.mov            (wie overlays.py liste)
python3 scripts/rov.py panel   panel.json out.mov            (wie info_panel.py)
python3 scripts/rov.py sale    4.5 out.mov [sale.json]       (Steam-Logo + Rabatt-Schilder + Speed-Lines, 1080x1920, Deglau 11.12.)
Ausgabe: .mov mit Alpha (qtrle) -> als "icons" in edit.json. Große Dateien -> Namen auf _r.mov enden lassen (nicht im Repo).
"""
import json, os, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = sys.argv; k = a[1]
if k == "stamp": comp, P, out = "Stamp", {"text": a[2], "color": a[3], "dur": float(a[4])}, a[5]
elif k == "place": comp, P, out = "Place", {"text": a[2], "dur": float(a[3])}, a[4]
elif k == "counter": comp, P, out = "Counter", {"prefix": a[2], "from": float(a[3]), "to": float(a[4]), "dur": float(a[5])}, a[6]
elif k == "cta": comp, P, out = "Cta", {"dur": float(a[2]), "line1": a[4] if len(a) > 4 else "FOLG MIR FÜR MEHR GTA 6"}, a[3]
elif k == "liste": comp, P, out = "StepList", json.load(open(a[2])), a[3]
elif k == "panel": comp, P, out = "InfoPanel", json.load(open(a[2])), a[3]
elif k == "sale": comp, P, out = "SteamSale", dict(json.load(open(a[4])) if len(a) > 4 else {}, dur=float(a[2])), a[3]
else: sys.exit(__doc__)
pf = os.path.join(tempfile.mkdtemp(), "p.json"); json.dump(P, open(pf, "w"), ensure_ascii=False)
subprocess.run(["bash", os.path.join(R, "scripts", "remotion_render.sh"), comp, pf, os.path.abspath(out)], check=True)
