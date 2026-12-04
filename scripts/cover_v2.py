#!/usr/bin/env python3
"""Titelbild NEU (Deglau 04.12.2026: "übersichtlicher, mehr catchen").
Weniger Elemente, dafür groß: scharfes knalliges Spielbild + RIESIGER Text (2 Zeilen) + Deglaus Gesicht freigestellt
+ optional roter Kreis/Pfeil auf das Wichtigste. Logo klein oben rechts.

python3 scripts/cover_v2.py cover_v2.json
{
 "background": {"src": "trailer.mp4", "time": 35.0, "cx": 0.5, "rect": [x,y,w,h] (opt.), "zoom": 1.0},
 "face": {"src": "cam/xyz.mp4", "time": 19.6, "x": 800, "y": 1560, "width": 640, "flip": false},   (opt.)
 "lines": [["DIE SONNE", "#FFFFFF"], ["LÖSCHEN?!", "#FFD000"]],
 "text_y": 470,
 "circle": {"x": 540, "y": 1050, "r": 170},     (opt., roter Kreis)
 "arrow": {"from": [300, 760], "to": [470, 960]}, (opt., roter Pfeil)
 "output": "titelbild.jpg"
}
"""
import json, math, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(REPO, "assets", "caption.ttf")
W, H = 1080, 1920
RED = (255, 40, 40, 255)


def frame(base, src, t):
    f = os.path.join(tempfile.mkdtemp(), "f.png")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t), "-i",
                    src if os.path.isabs(src) else os.path.join(base, src), "-frames:v", "1", f], check=True)
    return Image.open(f).convert("RGB")


def background(base, B):
    im = frame(base, B["src"], B["time"])
    if B.get("rect"):
        rx, ry, rw, rh = B["rect"]; im = im.crop((int(rx * im.width), int(ry * im.height), int((rx + rw) * im.width), int((ry + rh) * im.height)))
    s = max(W / im.width, H / im.height) * B.get("zoom", 1.0)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - W) * B.get("cx", 0.5)); y = int((im.height - H) * B.get("cy", 0.5))
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Contrast(im).enhance(1.15); im = ImageEnhance.Color(im).enhance(1.35); im = im.filter(ImageFilter.UnsharpMask(3, 80, 2))
    a = np.array(im).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1 - 0.45 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
    top = np.clip(1 - np.maximum(0, (700 - yy) / 700) * 0.35, 0, 1)          # oben etwas dunkler für den Text
    a *= (vig * top)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8")).convert("RGBA")


def face(base, F):
    from rembg import new_session, remove
    from scipy import ndimage
    fr = frame(base, F["src"], F["time"])
    fr = ImageEnhance.Brightness(fr).enhance(F.get("bright", 1.15)); fr = ImageEnhance.Color(fr).enhance(1.2)
    a = np.array(remove(fr, session=new_session(F.get("model", "u2net_human_seg"))).getchannel("A")) > 140
    lab, n = ndimage.label(a)
    if n > 1: a = lab == (1 + int(np.argmax(ndimage.sum(a, lab, range(1, n + 1)))))
    m = Image.fromarray((ndimage.binary_fill_holes(a) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
    o = fr.convert("RGBA"); o.putalpha(m); o = o.crop(m.getbbox())
    if F.get("flip"): o = o.transpose(Image.FLIP_LEFT_RIGHT)
    o = o.resize((F["width"], int(o.height * F["width"] / o.width)), Image.LANCZOS)
    st = 14; pad = st * 3
    big = Image.new("RGBA", (o.width + 2 * pad, o.height + 2 * pad)); big.alpha_composite(o, (pad, pad))
    ring = big.getchannel("A").point(lambda v: 255 if v > 100 else 0).filter(ImageFilter.MaxFilter(2 * st + 1))
    out = Image.new("RGBA", big.size)
    sh = Image.new("RGBA", big.size, (0, 0, 0, 255)); sh.putalpha(ring.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * 0.85)))
    wh = Image.new("RGBA", big.size, (255, 255, 255, 255)); wh.putalpha(ring)
    out.alpha_composite(sh); out.alpha_composite(wh); out.alpha_composite(big)
    return out


def text_block(lines, rot=-4):
    rows = []
    for txt, col in lines:
        s = 230
        while ImageFont.truetype(FONT, s).getlength(txt) > W - 70: s -= 4
        rows.append((txt, col, ImageFont.truetype(FONT, s)))
    h = sum(int(f.size * 1.02) for *_, f in rows) + 100
    im = Image.new("RGBA", (W, h)); d = ImageDraw.Draw(im); y = 50
    sh = Image.new("RGBA", (W, h)); ds = ImageDraw.Draw(sh)
    for txt, col, f in rows:
        cy = y + f.size * 0.5
        ds.text((W / 2 + 10, cy + 14), txt, font=f, fill=(0, 0, 0, 255), anchor="mm", stroke_width=18, stroke_fill=(0, 0, 0, 255))
        y += int(f.size * 1.02)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    y = 50
    for txt, col, f in rows:
        cy = y + f.size * 0.5
        d.text((W / 2, cy), txt, font=f, fill=col, anchor="mm", stroke_width=16, stroke_fill=(0, 0, 0, 255))
        y += int(f.size * 1.02)
    return im.rotate(-rot, resample=Image.BICUBIC, expand=True)


def arrow(d, p0, p1, w=26):
    (x0, y0), (x1, y1) = p0, p1
    ang = math.atan2(y1 - y0, x1 - x0); L = 70
    for col, ww in (((255, 255, 255, 255), w + 16), (RED, w)):
        d.line([p0, (x1 - L * 0.6 * math.cos(ang), y1 - L * 0.6 * math.sin(ang))], fill=col, width=ww)
        pts = [(x1, y1), (x1 - L * math.cos(ang - 0.5), y1 - L * math.sin(ang - 0.5)), (x1 - L * math.cos(ang + 0.5), y1 - L * math.sin(ang + 0.5))]
        if ww > w:
            c = (sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3)
            pts = [(c[0] + (p[0] - c[0]) * 1.35, c[1] + (p[1] - c[1]) * 1.35) for p in pts]
        d.polygon(pts, fill=col)


def main(path):
    base = os.path.dirname(os.path.abspath(path)); C = json.load(open(path))
    im = background(base, C["background"]); d = ImageDraw.Draw(im)
    if C.get("circle"):
        c = C["circle"]; x, y, r = c["x"], c["y"], c["r"]
        d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], outline=(255, 255, 255, 255), width=30)
        d.ellipse([x - r, y - r, x + r, y + r], outline=RED, width=16)
    if C.get("arrow"): arrow(d, tuple(C["arrow"]["from"]), tuple(C["arrow"]["to"]))
    if C.get("face"):
        F = C["face"]; f = face(base, F); im.alpha_composite(f, (int(F["x"] - f.width / 2), int(F["y"] - f.height / 2)))
    tb = text_block(C["lines"], C.get("rot", -4)); im.alpha_composite(tb, (int((W - tb.width) / 2), int(C.get("text_y", 470) - tb.height / 2)))
    logo = Image.open(os.path.join(REPO, "assets", "logo.png")).convert("RGBA"); logo = logo.resize((150, int(logo.height * 150 / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (W - 150 - 34, 34))
    out = os.path.join(base, C.get("output", "titelbild.jpg")); im.convert("RGB").save(out, quality=93); print("fertig:", out)


if __name__ == "__main__":
    main(sys.argv[1])
