#!/usr/bin/env python3
"""Zimmer-Hall + Rauschen per ElevenLabs Voice Isolator entfernen (Deglau 06.12.2026). Stimme bleibt Deglaus echte Stimme (kein Klon).

python3 scripts/voice_isolate.py videos/<thema>        -> voice.m4a  ->  voice_clean.m4a (gleiche Länge/Timing)
Dann in edit.json: "voice": "voice_clean.m4a", "voice_room": false.   Braucht Umgebungsvariable ELEVENLABS_API_KEY (nie ausgeben!).
Kostet ElevenLabs-Credits (je nach Länge der Aufnahme).
"""
import os, subprocess as sp, sys, tempfile, urllib.request, uuid

d = sys.argv[1]; src = os.path.join(d, "voice.m4a"); out = os.path.join(d, "voice_clean.m4a")
key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("ELEVENLABS_API_KEY fehlt")
data = open(src, "rb").read(); b = uuid.uuid4().hex
body = (f"--{b}\r\nContent-Disposition: form-data; name=\"audio\"; filename=\"voice.m4a\"\r\nContent-Type: audio/mp4\r\n\r\n").encode() + data + f"\r\n--{b}--\r\n".encode()
req = urllib.request.Request("https://api.elevenlabs.io/v1/audio-isolation", data=body, method="POST",
                             headers={"xi-api-key": key, "Content-Type": f"multipart/form-data; boundary={b}"})
mp3 = os.path.join(tempfile.mkdtemp(), "iso.mp3"); open(mp3, "wb").write(urllib.request.urlopen(req, timeout=600).read())
dur = lambda f: float(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
D = dur(src)
# gleiche Länge wie das Original (Timing der Wörter/Cam bleibt exakt), mp3-Vorlauf wird über -ss nicht verschoben (LAME-Gapless)
def lufs(f):
    o = sp.run(["ffmpeg", "-nostdin", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in o.splitlines() if l.strip().startswith("I:")][-1].split()[1])
g = lufs(src) - lufs(mp3)            # gleiche Lautheit wie das Original (Isolator macht leiser)
sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", mp3, "-af", f"apad,atrim=0:{D},volume={g:.2f}dB", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", out], check=True)
print(f"fertig: {out}  (Original {D:.2f} s, Isolator {dur(mp3):.2f} s)")
