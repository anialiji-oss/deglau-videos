#!/usr/bin/env bash
# Remotion-Einblendung mit Alpha rendern (Deglau 06.12.2026).
# bash scripts/remotion_render.sh StepList videos/<thema>/ov/liste.json videos/<thema>/ov/liste_r.mov
set -e; R="$(cd "$(dirname "$0")/.." && pwd)"; C="$1"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
cd "$R/remotion"; [ -d node_modules ] || npm install --no-audit --no-fund >/dev/null
T="$(mktemp -d)/r.mov"
npx remotion render src/index.ts "$C" "$T" --props="$P" --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le \
  --image-format=png --browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome --log=error
# ProRes ist riesig (250 MB) -> wie overlays.py als QuickTime-Animation (qtrle, Alpha) speichern
ffmpeg -nostdin -v error -y -i "$T" -c:v qtrle -pix_fmt argb "$O"; rm -rf "$(dirname "$T")"
echo "fertig: $O"
