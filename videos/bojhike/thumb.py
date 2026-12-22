"""Thumbnail (1280x720) for the finance channel, driven by thumb.json:
{"prompt": "photorealistic close-up portrait of ... (person on the RIGHT, empty space on the LEFT)", "seed": 7,
 "lines": [["8X", 330, "gold"], ["IN 6 MONTHS", 120, "white"], ["THEN -88%", 150, "red"]],      # stacked on the left
 "burst": ["-88%", "IN 5 MONTHS"],                                                              # starburst, may be null
 "theme": "bubble"}                                                                              # fallback graphic: bubble | chart
Uses youtube/aiface.py for a free AI portrait; if that fails a graphic fallback is drawn. Nothing important in the bottom 6 %.
Output: "Thumbnail <folder name>.jpg" """
import sys, os, math, json
sys.path.insert(0, '../../youtube'); sys.path.insert(0, '/root/rm/../../youtube')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
CFG = json.load(open('thumb.json'))
COL = {'gold': (255, 214, 0), 'white': (255, 255, 255), 'red': (255, 80, 90), 'blue': (120, 190, 255), 'green': (47, 209, 139)}
Fn = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', s)
im = None
try:
    from aiface import portrait
    im = portrait(CFG['prompt'], seed=CFG.get('seed', 7))
except Exception as e: print('aiface failed', e)
print('AI PORTRAIT' if im is not None else 'FALLBACK GRAPHIC')
if im is not None:
    img = im.resize((W, H), Image.LANCZOS).convert('RGBA')
    sh = np.array(img).astype(np.float32); g = np.clip(1 - np.arange(W) / (W * .55), 0, 1)[None, :, None]
    sh[..., :3] *= (1 - .6 * g); img = Image.fromarray(sh.astype(np.uint8))
else:
    yy, xx = np.mgrid[0:H, 0:W]; t = yy / H
    bg = np.zeros((H, W, 3), np.float32); bg[...] = np.array([12, 40, 36])[None, None] * (1 - t[..., None]) + np.array([8, 16, 32])[None, None] * t[..., None]
    img = Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(img)
    if CFG.get('theme', 'bubble') == 'bubble':
        for r, al in ((420, 40), (380, 70), (340, 110)):
            lay = Image.new('RGBA', (W, H)); ImageDraw.Draw(lay).ellipse([1380 - r, 470 - r, 1380 + r, 470 + r], fill=(74, 163, 255, al), outline=(255, 255, 255, 160), width=8); img.alpha_composite(lay)
        d = ImageDraw.Draw(img); d.ellipse([1150, 250, 1290, 330], fill=(255, 255, 255, 110))
        d.line([(1380, 120), (1330, 300), (1420, 380), (1360, 520), (1450, 640)], fill=(255, 80, 90), width=14)
    else:
        pts = [(900, 820), (1100, 700), (1250, 600), (1400, 360), (1500, 180), (1620, 420), (1760, 860)]
        d.line(pts[:5], fill=(47, 209, 139), width=26, joint='curve'); d.line(pts[4:], fill=(255, 80, 90), width=26, joint='curve')
d = ImageDraw.Draw(img)
def text(x, y, s, sz, fill, sw=12):
    while ImageDraw.Draw(img).textlength(s, font=Fn(sz)) > 1000 and sz > 60: sz -= 6
    lay = Image.new('RGBA', (W, H)); ImageDraw.Draw(lay).text((x, y + 10), s, font=Fn(sz), fill=(0, 0, 0, 255), stroke_width=sw + 8, stroke_fill=(0, 0, 0, 255), anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x, y), s, font=Fn(sz), fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor='ls'); return sz
y = 70
for s, sz, c in CFG['lines']:
    y += int(sz * .86); used = text(60, y, s, sz, COL[c], sw=max(6, sz // 28)); y += int(used * .12) + 24
if CFG.get('burst'):
    sx, sy = 1700, 250
    pts = [(sx + (170 if i % 2 == 0 else 132) * math.cos(i * math.pi / 14), sy + (170 if i % 2 == 0 else 132) * math.sin(i * math.pi / 14)) for i in range(28)]
    d = ImageDraw.Draw(img); d.polygon(pts, fill=(255, 214, 0), outline=(0, 0, 0), width=8)
    d.text((sx, sy - 26), CFG['burst'][0], font=Fn(84), fill=(200, 16, 46), anchor='mm'); d.text((sx, sy + 48), CFG['burst'][1], font=Fn(36), fill=(10, 10, 10), anchor='mm')
d = ImageDraw.Draw(img); d.rectangle([0, 0, W - 1, H - 1], outline=(255, 214, 0), width=22)
name = os.path.basename(os.getcwd())
img.convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'Thumbnail {name}.jpg', quality=93)
