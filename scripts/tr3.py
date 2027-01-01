"""Wort-Zeitstempel für beliebige Audio/Video-Datei.
python3 scripts/tr3.py <audio|video> <out.json> "<Prompt mit Namen/Begriffen>"
Ausgabe: [[start, ende, wort], ...] + Textzeile wort(start)."""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
prompt = sys.argv[3] if len(sys.argv) > 3 else ""
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
m = WhisperModel("medium", device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, language="de", word_timestamps=True, initial_prompt=prompt or None)
w = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for s in segs for x in s.words]
o = []  # Bindestrich-Teile anhängen ("Pop" + "-ups")
for x in w:
    if x[2].startswith("-") and o: o[-1] = [o[-1][0], x[1], o[-1][2] + x[2]]
    else: o.append(x)
json.dump(o, open(out, "w"), ensure_ascii=False)
print(" ".join(f"{x[2]}({x[0]})" for x in o))
