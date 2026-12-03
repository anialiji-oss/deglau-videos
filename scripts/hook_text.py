#!/usr/bin/env python3
"""Großer Text-Hook (Deglau 03.12.2026): 2–3 Zeilen gelb/weiß/pink, schräg (-3°), mit Glow.
Als Standbild-Icon in edit.json von Sek. 0 bis zum Blitz ("spin": 0, "size": 1000, "y": 420 bei Facecam).
python3 scripts/hook_text.py out.png "3 LEGENDÄRE:#FFD000" "SNIPER:#FFFFFF" "GRATIS!:#FF3B8C"
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(REPO, "assets", "caption.ttf")

def main(out, lines, W=1000, size=150, rot=-3):
    rows = []
    for ln in lines:
        txt, col = ln.rsplit(":", 1); s = size
        while ImageFont.truetype(FONT, s).getlength(txt) > W - 80: s -= 4
        rows.append((txt, col, ImageFont.truetype(FONT, s)))
    H = sum(int(f.size * 1.08) for _, _, f in rows) + 80
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); y = 40
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow); d = ImageDraw.Draw(im)
    pos = []
    for txt, col, f in rows:
        cy = y + f.size * 0.54; pos.append((txt, col, f, cy)); y += int(f.size * 1.08)
        g.text((W / 2, cy), txt, font=f, fill=col, anchor="mm", stroke_width=22, stroke_fill=col)
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(20)))
    for txt, col, f, cy in pos:
        d.text((W / 2, cy), txt, font=f, fill=col, anchor="mm", stroke_width=12, stroke_fill="black")
    im = im.rotate(-rot, resample=Image.BICUBIC, expand=True)
    im.crop(im.getbbox()).save(out); print("ok", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
