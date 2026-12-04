#!/usr/bin/env python3
"""Facecam aus Einzel-Takes automatisch auf Deglaus CapCut-Aufnahme legen (Deglau 04.12.2026).

python3 scripts/cam_takes.py videos/<thema>      (braucht voice.m4a, words.json, cam/*.mp4)

- Stimme wird an Pausen in Stücke geteilt, jedes Stück per Tonspur-Vergleich im passenden Cam-Take gesucht.
- Baut cam_full_src.mp4 (1080x640, 30 fps, framegenau, Farb-Grade schon drin) -> edit.json:
  "facecam": {"src": "cam_full_src.mp4", "offset": 0, "h": 640, "crop": [0,0,1,1], "grade": false}
- Übergang pro Kamera-Wechsel (Deglau 04.12.): Zoom-Schnitt = abwechselnd normal / näher dran + kurzer Zoom-Ruck.
- Stücke ohne passenden Take (r < 0.6) werden gemeldet -> dort Gameplay in den Cam-Streifen setzen (siehe STIL.md).
"""
import glob, json, os, subprocess as sp, sys
import numpy as np

FPS, W, H, SR = 30, 1080, 640, 8000
CROP = (0.15, 0.15, 0.75, 0.79)          # x, y, w, h als Anteile des Kamera-Bilds
ZOOMS = (1.0, 1.12)                       # abwechselnd pro Wechsel
PUNCH, PUNCH_FR = 0.07, 6                 # Zoom-Ruck: +7 %, klingt in 6 Frames ab
GRADE = ("colortemperature=temperature=5000:mix=0.8,eq=contrast=1.18:brightness=0.04:saturation=1.6:gamma=1.08,"
         "curves=master='0/0 0.25/0.2 0.75/0.82 1/1',split[x][y];[y]bilateral=sigmaS=6:sigmaR=0.06[sm];"
         "[x][sm]blend=all_mode=normal:all_opacity=0.55,unsharp=5:5:0.4,vignette=PI/6")


def env(f):
    x = np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True).stdout, np.float32)
    k = SR // 100; x = np.abs(x[:len(x) // k * k]).reshape(-1, k).mean(1)
    return np.log(x + 1e-4)


def best(q, C):
    q = (q - q.mean()) / (q.std() + 1e-9); n = len(q)
    if len(C) < n: return -9, 0
    from numpy.lib.stride_tricks import sliding_window_view as sw
    Wn = sw(C, n); m = Wn.mean(1, keepdims=True); s = Wn.std(1, keepdims=True) + 1e-9
    r = ((Wn - m) / s) @ q / n; i = int(np.argmax(r))
    return float(r[i]), i


def main(d):
    words = json.load(open(os.path.join(d, "words.json")))
    V = env(os.path.join(d, "voice.m4a"))
    takes = sorted(glob.glob(os.path.join(d, "cam", "*.mp4")))
    TE = {t: env(t) for t in takes}
    # Stücke: an Satzzeichen (. , ! ?) oder Pausen > 0.25 s trennen (Whisper-Wörter liegen oft lückenlos aneinander)
    cuts = [0.0]
    for a, b in zip(words, words[1:]):
        if b[0] - a[1] > 0.25 or a[2][-1:] in ".,!?":
            c = round((a[1] + b[0]) / 2, 2)
            if c - cuts[-1] > 0.8: cuts.append(c)
    end = words[-1][1] + 0.6; cuts.append(end)
    chunks = []
    for s, e in zip(cuts, cuts[1:]):
        q = V[int(s * 100):int(e * 100)]
        r, i, take = max(((*best(q, TE[t]), t) for t in takes), key=lambda x: x[0])
        chunks.append({"s": s, "e": e, "take": take, "off": round(i / 100 - s, 2), "r": round(r, 2)})
    # gleiche Takes mit gleichem Versatz zusammenlegen
    plan = []
    for c in chunks:
        if plan and plan[-1]["take"] == c["take"] and abs(plan[-1]["off"] - c["off"]) < 0.06:
            plan[-1]["e"] = c["e"]; plan[-1]["r"] = min(plan[-1]["r"], c["r"])
        else: plan.append(dict(c))
    for p in plan:
        flag = "" if p["r"] >= 0.6 else "   <-- KEIN PASSENDER TAKE?"
        print(f'{p["s"]:6.2f}-{p["e"]:6.2f}  {os.path.basename(p["take"])}  off={p["off"]:+.2f}  r={p["r"]}{flag}')
    json.dump(plan, open(os.path.join(d, "cam_plan.json"), "w"), indent=1)
    build(d, plan)


def build(d, plan):
    import tempfile
    T = tempfile.mkdtemp(prefix="deglau_cam_"); files = []
    cx, cy, cw, ch = CROP
    for i, p in enumerate(plan):
        n = round(p["e"] * FPS) - round(p["s"] * FPS); ss = round(p["s"] * FPS) / FPS + p["off"]
        z = ZOOMS[i % 2]
        zz = f"{z}*(1+{PUNCH if i else 0}*max(0,1-n/{PUNCH_FR}))"
        vf = (f"[0:v]fps={FPS},crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy},"
              f"scale=w='trunc({W}*{zz}/2)*2':h='trunc({H}*{zz}/2)*2':eval=frame:flags=lanczos,"
              f"crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.35,setsar=1,{GRADE},format=yuv420p,"
              f"tpad=stop_mode=clone:stop_duration=3[o]")
        o = os.path.join(T, f"p{i:02d}.mp4"); files.append(o)
        sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{max(ss, 0):.3f}", "-i", p["take"], "-filter_complex", vf,
                "-map", "[o]", "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", o], check=True)
    lst = os.path.join(T, "l.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    out = os.path.join(d, "cam_full_src.mp4")
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    import shutil; shutil.rmtree(T, ignore_errors=True)
    print("fertig:", out)


if __name__ == "__main__":
    main(sys.argv[1])
