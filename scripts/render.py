#!/usr/bin/env python3
"""Deglau-Renderer: baut aus einem Schnittplan (edit.json) das fertige TikTok.

Aufruf:  python3 scripts/render.py videos/<spiel>/edit.json
Der Schnittplan enthält: Voiceover, Wort-Zeitstempel, Quellen (Trailer), Segmente,
Untertitel-Korrekturen, große Wort-Effekte, Soundeffekte. Pfade relativ zum Repo
oder absolut. Lautstärken nach Deglaus CapCut-Werten (STIL.md).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(REPO, "assets")
W, H, FPS = 1080, 1920, 30
VOL = {"bgm": "-2.5dB", "beat": "-13dB", "sfx": -3.0}   # STIL.md
BEAT_DROP = 13.77                                        # Drop im Main Beat
_META = json.load(open(os.path.join(A, "sfx", "_meta.json")))
def PEAK(name):
    """Sekunde, an der der Sound am lautesten ist (assets/sfx/_meta.json)."""
    return _META.get(name, {}).get("peak", 0.0)


def p(path, base):
    return path if os.path.isabs(path) else os.path.join(base, path)


def run(cmd):
    subprocess.run(cmd, check=True)


# ---------- Grafiken ----------
def title_png(lines, emojis, path):
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 40)
    ef = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    ems = []
    for e in emojis:
        im = Image.new("RGBA", (140, 140)); ImageDraw.Draw(im).text((0, 0), e, font=ef, embedded_color=True)
        ems.append(im.crop(im.getbbox()).resize((40, 40), Image.LANCZOS))
    ws = [f.getlength(l) for l in lines]; ws[-1] += len(ems) * 44
    Wb = int(max(ws)) + 40; Hb = len(lines) * 48 + 22
    im = Image.new("RGBA", (Wb, Hb)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, Wb - 1, Hb - 1), radius=12, fill="white")
    for i, l in enumerate(lines):
        d.text(((Wb - ws[i]) / 2, 10 + i * 48), l, font=f, fill="black")
    x = int((Wb - ws[-1]) / 2 + f.getlength(lines[-1])) + 4
    for e in ems:
        im.alpha_composite(e, (x, 10 + (len(lines) - 1) * 48 + 6)); x += 44
    im.save(path)


def word_png(text, color, size, path):
    f = ImageFont.truetype(os.path.join(A, "caption.ttf"), size)
    b = f.getbbox(text, stroke_width=10)
    im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), text, font=f, fill=color, stroke_width=10, stroke_fill="black")
    im.save(path)


# ---------- Untertitel ----------
def build_captions(words, fixes, skip_ranges):
    """fixes: Liste [original, ersatz]; der Reihe nach auf das jeweils nächste passende Wort angewendet.
    ersatz mit Leerzeichen -> Wortdauer wird aufgeteilt; ersatz '' -> Wort entfällt."""
    out, fi = [], 0
    for s, e, w in words:
        w0 = w.strip()
        if fi < len(fixes) and w0.strip(".,!?") == fixes[fi][0]:
            rep = fixes[fi][1]; fi += 1
            if rep == "":
                continue
            parts = rep.split(" ")
            d = (e - s) / len(parts)
            for k, part in enumerate(parts):
                out.append([s + k * d, s + (k + 1) * d, part])
            continue
        out.append([s, e, w0.strip(".,!?\"„“")])
    assert fi == len(fixes), f"Untertitel-Korrektur nicht gefunden: {fixes[fi:]}"
    caps = []
    for k, (s, e, w) in enumerate(out):
        if any(a <= s < b for a, b in skip_ranges):
            continue
        nxt = out[k + 1][0] if k + 1 < len(out) else e + 0.4
        caps.append((s, min(nxt, e + 0.4), w.upper()))
    return caps


def cam_offset(cam, voice, sr=8000, secs=30):
    """Wie viele Sekunden die Kamera-Aufnahme VOR der Stimme startet (Kreuzkorrelation der Tonspuren)."""
    import numpy as np, subprocess as sp
    rd = lambda f: np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", f, "-t", str(secs + 20), "-ac", "1", "-ar", str(sr),
                                         "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    a, b = rd(cam), rd(voice)[: sr * secs]
    env = lambda x: np.abs(x) - np.abs(x).mean()
    a, b = env(a), env(b); n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    lag = int(np.argmax(c)); lag = lag - n if lag > n // 2 else lag
    return lag / sr


def main(edit_path):
    base = os.path.dirname(os.path.abspath(edit_path))
    E = json.load(open(edit_path))
    tmp = tempfile.mkdtemp(prefix="deglau_")
    voice = p(E["voice"], base)
    words = json.load(open(p(E["words"], base)))
    FLASH = E["flash"]; END = E["end"]
    src = {k: p(v, base) for k, v in E["sources"].items()}
    FC = E.get("facecam")            # Facecam oben (Deglau 30.11.): {"src", "offset"(opt.), "h": 640, "crop": [x,y,w,h] Anteile (opt.)}
    FH = FC.get("h", 640) if FC else 0
    GH = H - FH                      # Höhe des Gameplay-Bereichs

    # Facecam nur solange Deglau redet (Deglau 01.12.): danach wieder volles Gameplay
    FC_END = round((FC.get("until") or (words[-1][1] + 0.4)) * FPS) / FPS if FC else 0.0
    # Cam erst ab "start" (Deglau 08.12.: erste Sekunden nur Gameplay, dann Cam einblenden – z. B. "start": flash)
    # Standard (Deglau 09.12.: "ab jetzt IMMER"): erste ~5 s nur Gameplay -> Cam ab max(Blitz, 5 s); "start": 0 = Cam von Anfang an
    FC_START = round(FC.get("start", FLASH) * FPS) / FPS if FC else 0.0   # (17.12.) Standard jetzt: Cam läuft genau beim Blitz ein
    def cam_on(t):   # auf Frames gerundet vergleichen (sonst kippt z. B. 4.85 -> 4.8667)
        return bool(FC) and round(FC_START * FPS) <= round(t * FPS) < round(FC_END * FPS)

    # ---- 1) Segmente einzeln rendern (9:16, exakte Länge) ----
    seg_files = []
    segs = [dict(sg) for sg in E["segments"]]
    for CUT in ([FC_START, FC_END] if FC else []):   # Segment, das über FC_START/FC_END läuft, in zwei Teile schneiden
        out = []
        for i, sg in enumerate(segs):
            t0, t1 = sg["t"]
            if i + 1 < len(segs): t1 = segs[i + 1]["t"][0]
            if t0 + 0.05 < CUT < t1 - 0.05 and not sg["src"][2]:
                a = dict(sg); a["t"] = [t0, CUT]
                b = dict(sg); b["t"] = [CUT, sg["t"][1]]; b["src"] = [sg["src"][0], sg["src"][1] + (CUT - t0), None]
                out += [a, b]
            else:
                out.append(sg)
        segs = out
    split_i = None; pre_i = None
    for i, sg in enumerate(segs):
        t0, t1 = sg["t"]
        if i + 1 < len(segs):
            t1 = segs[i + 1]["t"][0]          # lückenlos
        else:
            t1 = max(t1, END)
        out_d = t1 - t0
        nfr = round(t1 * FPS) - round(t0 * FPS)
        GH = (H - FH) if cam_on(t0) else H     # Gameplay-Höhe dieses Segments
        if FC and pre_i is None and round(t0 * FPS) >= round(FC_START * FPS): pre_i = i
        if FC and split_i is None and round(t0 * FPS) >= round(FC_END * FPS): split_i = i
        ss, se = sg["src"][1], sg["src"][2]
        speed = (se - ss) / out_d if se else 1.0
        # Auto-Videos (Deglau 06.12.): Auto groß + mittig -> "zoom" (z. B. 1.35) und "cy" (0 = oben, 1 = unten) pro Segment
        cx = sg.get("cx", 0.5); zoom = sg.get("zoom", 1.0); cy = sg.get("cy", 0.5)
        wide = sg.get("wide", E.get("wide", 1.5))   # 1.0 = alter Vollbild-Zuschnitt
        # "rect": [x, y, w, h] als Anteile 0–1 – Ausschnitt VOR allem anderen (z. B. eingebrannte Trailer-Texte unten wegschneiden: [0,0,1,0.78])
        rx, ry, rw, rh = sg.get("rect", [0, 0, 1, 1])
        pre = f"crop=trunc(iw*{rw}/2)*2:trunc(ih*{rh}/2)*2:iw*{rx}:ih*{ry}," if sg.get("rect") else ""
        if "fit" in sg:   # ganzes 16:9-Bild zeigen (Logos/Endbild), unscharfer Hintergrund dahinter
            fw = int(W * sg["fit"]) // 2 * 2
            vf = (f"setpts=(PTS-STARTPTS)/{speed:.5f},{pre}split[a][b];"
                  f"[a]scale={W}:{GH}:force_original_aspect_ratio=increase,crop={W}:{GH},boxblur=25:2,eq=brightness=-0.08[bg];"
                  f"[b]scale={fw}:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
                  f"setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=2")
        elif wide > 1.0:  # Standard (Deglau: Stufe 1.5): breiterer Ausschnitt, unscharfer Rand oben/unten
            vf = (f"setpts=(PTS-STARTPTS)/{speed:.5f},{pre}split[a][b];"
                  f"[a]scale={W}:{GH}:force_original_aspect_ratio=increase,crop={W}:{GH},boxblur=25:2,eq=brightness=-0.08[bg];"
                  f"[b]crop='min(iw,trunc(ih*9/16*{wide}/{zoom}/2)*2)':'trunc(ih/{zoom}/2)*2':(iw-ow)*{cx}:(ih-oh)*{cy},scale={W}:-2:flags=lanczos[fg];"
                  f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=2")
        else:
            vf = (f"setpts=(PTS-STARTPTS)/{speed:.5f},{pre}"
                  f"crop=trunc(ih*{W}/{GH}/{zoom}/2)*2:trunc(ih/{zoom}/2)*2:(iw-ow)*{cx}:(ih-oh)*{sg.get('cy', 0.5)},"
                  f"scale={W}:{GH}:flags=lanczos,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=2")
        if sg.get("blur"):   # Hintergrund unscharf + dunkler (z. B. unter dem Steam-Sale-Intro, Deglau 11.12.)
            vf += f",boxblur={sg['blur']}:2,eq=brightness=-0.08"
        f = os.path.join(tmp, f"seg{i:03d}.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src[sg["src"][0]], "-an", "-vf", vf,
             "-frames:v", str(nfr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", f])
        seg_files.append(f)
    def concat(files, out):
        lst = os.path.join(tmp, os.path.basename(out) + ".txt")
        open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
        return out
    if FC and split_i is None: split_i = len(seg_files)
    if FC and pre_i is None: pre_i = split_i
    base_v = concat(seg_files[pre_i:split_i] if FC else seg_files, os.path.join(tmp, "base.mp4"))
    if FC:
        cam = p(FC["src"], base)
        off = FC.get("offset")
        if off is None:
            off = cam_offset(cam, voice)
            print(f"Facecam-Versatz automatisch: {off:+.3f} s")
        cx, cy, cw, ch = FC.get("crop", [0.125, 0.06, 0.75, 0.79])
        grade = ("colortemperature=temperature=5000:mix=0.8,eq=contrast=1.18:brightness=0.04:saturation=1.6:gamma=1.08,"
                 "curves=master='0/0 0.25/0.2 0.75/0.82 1/1',split[x][y];[y]bilateral=sigmaS=6:sigmaR=0.06[sm];"
                 "[x][sm]blend=all_mode=normal:all_opacity=0.55,unsharp=5:5:0.4,vignette=PI/6,") if FC.get("grade", True) else ""
        mirror = "hflip," if FC.get("mirror") else ""
        ss = max(0.0, off + FC_START); pad = max(0.0, -(off + FC_START))
        fcv = os.path.join(tmp, "facecam.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", cam, "-i", base_v, "-filter_complex",
             f"[0:v]fps={FPS},setpts=PTS-STARTPTS,tpad=start_duration={pad:.3f}:start_mode=clone:stop_mode=clone:stop_duration=600,"
             f"crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy},{mirror}scale={W}:{FH}:flags=lanczos,setsar=1,{grade}format=yuv420p[fc];"
             f"[1:v]setsar=1[gp];[fc][gp]vstack=shortest=1,drawbox=x=0:y={FH-4}:w={W}:h=8:color=0xFFD000:t=fill,format=yuv420p[o]",
             "-map", "[o]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", fcv])
        base_v = fcv
        parts = ([concat(seg_files[:pre_i], os.path.join(tmp, "pre.mp4"))] if pre_i > 0 else []) + [fcv] + \
                ([concat(seg_files[split_i:], os.path.join(tmp, "rest.mp4"))] if split_i < len(seg_files) else [])
        if len(parts) > 1:   # vorher/nachher volles Gameplay ohne Kamera
            full = os.path.join(tmp, "full.mp4"); n = len(parts)
            ins = sum([["-i", x] for x in parts], [])
            run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex",
                 "".join(f"[{k}:v]setsar=1[p{k}];" for k in range(n)) + "".join(f"[p{k}]" for k in range(n)) +
                 f"concat=n={n}:v=1:a=0,format=yuv420p[o]", "-map", "[o]",
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", full])
            base_v = full

    # ---- 2) Grafiken ----
    title = os.path.join(tmp, "title.png")
    title_png(E["title"]["lines"], E["title"].get("emojis", ["🎮", "🔥"]), title)
    big = []
    for j, bw in enumerate(E.get("bigwords", [])):
        f = os.path.join(tmp, f"big{j}.png"); word_png(bw["text"], bw.get("color", "white"), bw.get("size", 150), f)
        big.append((f, bw))
    skip = [tuple(bw["hide_captions"]) for bw in E.get("bigwords", []) if "hide_captions" in bw]
    skip += [tuple(r) for r in E.get("hide_captions", [])]   # z. B. [[0, 3.15]] während Steam-Sale-Intro (Deglau 11.12.)
    caps = build_captions(words, E.get("caption_fixes", []), skip)

    # ---- 3) Video-Filter ----
    TS = FLASH - 2.0
    inputs = ["-i", base_v, "-i", os.path.join(A, "logo.png"), "-loop", "1", "-i", title]
    for f, _ in big:
        inputs += ["-loop", "1", "-i", f]
    icons = E.get("icons", [])          # kurze Icon-Einblendungen, z. B. drehendes Steam-Logo
    for ic in icons:   # .mov = fertige Animation (z. B. Cheat-Karte mit gedrückten Pfeilen), sonst Standbild
        inputs += (["-i"] if ic["img"].endswith(".mov") else ["-loop", "1", "-i"]) + [p(ic["img"], REPO)]
    # Reinzoomen vor dem Blitz: auf Deglaus Wunsch (25.11.) standardmäßig AUS (edit.json: "zoom_in": true)
    ramp = f"0.02*t+if(gt(t,{TS}),0.07*(t-{TS})*(t-{TS}),0)" if E.get("zoom_in", False) else "0"
    zoom = f"(1+if(lt(t,{FLASH}),{ramp},0.12*exp(-(t-{FLASH})*6)))"
    # Wackeln + Abdunkeln vor dem Blitz: auf Deglaus Wunsch standardmäßig AUS (edit.json: "shake": true / "darken": true)
    shake = f"if(between(t,{TS},{FLASH}),9*(t-{TS})*sin(t*70),0)" if E.get("shake", False) else "0"
    dark = f"eq=brightness='if(between(t,{TS},{FLASH}),-0.15*(t-{TS})/2,0)':eval=frame" if E.get("darken", False) else "null"
    v = (f"[0:v]scale=w='trunc({W}*{zoom}/2)*2':h=-2:eval=frame,"
         f"crop={W}:{H}:x='(iw-{W})/2+{shake}':y='(ih-{H})/2+{shake.replace('sin(t*70)', 'cos(t*53)')}',"
         f"{dark}[g0];"
         f"color=white:s={W}x{H}:d=0.5,format=rgba,fade=out:st=0.05:d=0.45:alpha=1,setpts=PTS+{FLASH}/TB[fl];"
         f"[g0][fl]overlay=eof_action=pass[g1];"
         + (f"[1:v]split[l1][l2];[l1]scale=150:-1[lga];[l2]scale=175:-1[lgb];[g1][lga]overlay=x=W-w-28:y=28:enable='gte(t,{FC_START})*lt(t,{FC_END})'[g1b];"
            f"[g1b][lgb]overlay=x=(W-w)/2+8:y=128:enable='1-gte(t,{FC_START})*lt(t,{FC_END})'[g2];" if FC else f"[1:v]scale=175:-1[lg];[g1][lg]overlay=x=(W-w)/2+8:y=128[g2];") +
         f"[2:v]format=rgba[tt];[g2][tt]overlay=x=(W-w)/2:y={(FH + 20) if (FC and FC_START < 0.01) else 292}:enable='lt(t,{FLASH})'[g3]")
    last = "g3"
    for j, (f, bw) in enumerate(big):
        t0, t1 = bw["t"]; y0 = bw["y"]; idx = 3 + j
        if bw.get("anim", "drop") == "drop":      # fällt von oben rein und wippt nach
            y = f"{y0}-700*exp(-7*(t-{t0}))*cos(13*(t-{t0}))"; x = "(W-w)/2"
        else:                                      # 'slide': schießt von rechts rein
            y = str(y0); x = f"(W-w)/2+1100*exp(-9*(t-{t0}))*cos(9*(t-{t0}))"
        v += f";[{idx}:v]format=rgba[b{j}];[{last}][b{j}]overlay=x='{x}':y='{y}':enable='between(t,{t0},{t1})'[k{j}]"
        last = f"k{j}"
    for j, ic in enumerate(icons):
        t0, t1 = ic["t"]; d = t1 - t0; sz = ic.get("size", 300); idx = 3 + len(big) + j
        turns = ic.get("spin", 1.0)
        # schnell drehen mit Abbremsen (ease-out), kurz ein- und ausblenden
        ang = f"2*PI*{turns}*(1-pow(1-min(max((t-{t0})/{d*0.8},0),1),3))"
        if ic["img"].endswith(".mov"):
            pre = f"format=rgba,setpts=PTS-STARTPTS+{t0}/TB,scale={sz}:-2,"
        else:
            pre = f"format=rgba,scale={sz}:-2,rotate=a='{ang}':c=none:ow=iw:oh=ih,fade=in:st={t0}:d=0.06:alpha=1,"
            if ic.get("glow"):   # kurz hell aufleuchten beim Einblenden (Deglau 17.12.), klingt in ~0,3 s ab
                g = f"{ic['glow'] if ic['glow'] is not True else 200}*exp(-9*max(T-{t0},0))"
                pre += (f"geq=r='min(255,r(X,Y)+{g})':g='min(255,g(X,Y)+{g})':b='min(255,b(X,Y)+{g})':a='alpha(X,Y)',")
        v += (f";[{idx}:v]{pre}fade=out:st={t1-0.1}:d=0.1:alpha=1[ic{j}];"
              f"[{last}][ic{j}]overlay=x=(W-w)/2+{ic.get('dx', 0)}:y={int(ic.get('y', 700) + (FH * 0.75 if cam_on(t0) else 0))}:enable='between(t,{t0},{t1})'[ik{j}]")
        last = f"ik{j}"
    cdir = os.path.join(tmp, "w"); os.makedirs(cdir)
    dt = []
    for k, (s, e, w) in enumerate(caps):
        tf = os.path.join(cdir, f"{k}.txt"); open(tf, "w").write(w)
        fs = 84   # lange Wörter automatisch kleiner, damit sie nicht aus dem Bild ragen (max. 1000 px breit)
        while fs > 40 and ImageFont.truetype(os.path.join(A, "caption.ttf"), fs).getlength(w) + 14 > 1000:
            fs -= 2
        col = E.get("caption_colors", {}).get(w.strip(".,!?").upper(), "white")   # Schlüsselwörter farbig (z. B. pink)
        dt.append(f"drawtext=fontfile={A}/caption.ttf:textfile={tf}:fontsize={fs}:fontcolor={col}:borderw=7:bordercolor=black:"
                  f"x=(w-text_w)/2:y=h*{0.72 if cam_on(s) else 0.57}:enable='gte(t,{s:.3f})*lt(t,{e:.3f})'")
    v += f";[{last}]" + ",".join(dt) + "[vout]"

    # ---- 4) Audio ----

    ai = ["-i", voice, "-i", os.path.join(A, "musik", "hintergrund_musik.mp3"),
          "-i", os.path.join(A, "musik", "mainbeat.mp3"), "-i", os.path.join(A, "sfx", "tension.mp3")]
    n0 = 3 + len(big) + len(icons)        # Index der Voice-Eingabe
    ms = lambda t: max(0, int(round(t * 1000)))
    # Stimme glätten (Deglau 22.11.: Spitzen/Zischen beim Sprechen zu laut): Rumpeln weg, De-Esser, Kompressor, Limiter
    # Raum-Hall weniger (Deglau 06.12.: „hört sich nach Zimmer an, nicht clean“): Rauschen runter, Mitten-Dröhnen (300–500 Hz) raus,
    # sanftes Gate drückt den Nachhall zwischen den Wörtern (max. ~10 dB, kein hartes Abschneiden). Abschalten: "voice_room": false
    room = ("afftdn=nr=12:nf=-40:tn=1,equalizer=f=400:t=q:w=1.4:g=-4,equalizer=f=800:t=q:w=2:g=-1.5,"
            "agate=threshold=0.03:ratio=2.5:range=0.3:attack=3:release=180:knee=4," if E.get("voice_room", True) else "")
    vfx = (room + "highpass=f=70,"
           "equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=4,equalizer=f=9000:t=h:w=0.7:g=2,"   # Klarheit „B“ (Deglau 30.11.)
           "deesser=i=0.5:m=0.5:f=0.5:s=o,acompressor=threshold=0.125:ratio=3:attack=4:release=90:makeup=2.2,"
           "alimiter=limit=0.7:level=false," if E.get("voice_fx", True) else "")
    a = (f"[{n0}:a]{vfx}aformat=sample_rates=48000:channel_layouts=stereo[vo];"
         f"[{n0+1}:a]atrim=0:{FLASH},volume={VOL['bgm']},afade=out:st={FLASH-0.15}:d=0.15,aformat=sample_rates=48000:channel_layouts=stereo[bgm];"
         f"[{n0+2}:a]atrim=start={BEAT_DROP}:end={BEAT_DROP+END-FLASH+0.1},asetpts=PTS-STARTPTS,volume={VOL['beat']},"
         f"afade=out:st={END-FLASH-1.2}:d=1.2,adelay={ms(FLASH)}|{ms(FLASH)},aformat=sample_rates=48000:channel_layouts=stereo[beat];"
         f"[{n0+3}:a]volume={VOL['sfx']}dB,adelay={ms(FLASH-PEAK('tension'))}|{ms(FLASH-PEAK('tension'))},aformat=sample_rates=48000:channel_layouts=stereo[ten]")
    mix = ["vo", "bgm", "beat", "ten"]
    # Kamera-Auslöser auf dem Blitz (Datei aus assets/sfx, Peak auf den Blitz gelegt)
    sfx_list = [["camera_shutter", FLASH]] + E.get("sfx", [])
    # Deglau 24.11.: Einblendungen bekommen eigene Sounds – Icon-Feld "sfx" (z. B. "swoosh" beim GTA-Logo, "mouse_click" bei Boxen)
    # spielt beim Erscheinen, "clicks": [Zeiten] spielt mouse_click bei jedem Punkt, der in einer Info-Box reinkommt
    for ic in E.get("icons", []):
        if ic.get("sfx"):
            sfx_list.append([ic["sfx"], ic["t"][0] + 0.05])
        for ct in ic.get("clicks", []):
            sfx_list.append(["mouse_click", ct])
    sfx_in = []
    for k, (name, t, *extra) in enumerate(sfx_list):
        sfx_in += ["-i", os.path.join(A, "sfx", name + ".mp3")]
        db = VOL["sfx"] + (extra[0] if extra else 0)
        st = t - PEAK(name)                # t = Zeitpunkt, an dem der Sound am lautesten sein soll
        a += f";[{n0+4+k}:a]volume={db}dB,adelay={ms(st)}|{ms(st)},aformat=sample_rates=48000:channel_layouts=stereo[s{k}]"
        mix.append(f"s{k}")
    a += ";" + "".join(f"[{m}]" for m in mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{END},alimiter=limit=0.95[aout]"

    graph = os.path.join(tmp, "graph.txt"); open(graph, "w").write(v + ";" + a)
    out = p(E["output"], base)
    run(["ffmpeg", "-v", "error", "-y", *inputs, *ai, *sfx_in, "-filter_complex_script", graph,
         "-map", "[vout]", "-map", "[aout]", "-t", str(END), "-r", str(FPS),
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    import shutil; shutil.rmtree(tmp, ignore_errors=True)   # Zwischendateien löschen (sonst läuft die Platte voll)
    print("fertig:", out)


if __name__ == "__main__":
    main(sys.argv[1])
