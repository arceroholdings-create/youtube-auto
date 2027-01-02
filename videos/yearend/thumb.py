"""Hand-drawn thumbnail (1280x720) for the finance channel, driven by thumb.json. No AI images, no network.
{"lines": [["Japan just", 150], ["ENDED", 250, "mark"], ["FREE MONEY.", 150, "red"]],   # left side; style: "" | "mark" | "red"
 "chart": {"type": "bars", "title": "BoJ policy rate", "items": [["2024", 0.1, "0.1%"], ["2025", 0.75, "0.75%"], ["NOW", 1.5, "1.5%"]]},
          # or {"type": "line", "title": "...", "values": [3,4,4,9], "end": "$372T"}
 "who": "penny", "mood": "shocked", "pose": "shrug", "prop": null}       # prop: bank|house|debt|chip|fire|oil|gold|...
Text: max ~6 words in total. Chart numbers must be real and match the video. Output: "Thumbnail <folder name>.jpg" """
import sys, os, json
sys.path.insert(0, '/root/fin'); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../fin'))
import numpy as np, cairocffi as C
from PIL import Image
from sketch import Pen, paper, INK, RED, YEL
W, H = 1920, 1080
CFG = json.load(open('thumb.json'))
a = np.zeros((H, W, 4), np.uint8)
s = C.ImageSurface(C.FORMAT_ARGB32, W, H, data=memoryview(a).cast('B'), stride=W * 4); c = C.Context(s)
paper(c, W, H); p = Pen(c)
y = 40
for ln in CFG['lines']:
    txt, size = ln[0], ln[1]; style = ln[2] if len(ln) > 2 else ''
    wd = p.width(txt, size)
    if wd > 1000: size *= 1000 / wd; wd = 1000
    y += size * 1.02
    if style == 'mark': p.marker(80 + wd / 2, y - size * .34, wd + 56, size * .98)
    p.text(txt, 80, y, size, RED if style == 'red' else INK, anchor='l')
    y += size * .14
ch = CFG.get('chart')
if ch:
    X0, X1, Y0, Y1 = 1130, 1840, 920, 200
    p.text(ch.get('title', ''), (X0 + X1) / 2, 100, 56, maxw=740)
    p.line([(X0, Y0), (X1, Y0)], INK, 12)
    if ch['type'] == 'bars':
        items = ch['items']; mx = max(v for _, v, _ in items); n = len(items); slot = (X1 - X0) / n
        for i, (lab, v, shown) in enumerate(items):
            h = max(16, (Y0 - Y1 - 60) * v / mx); x = X0 + i * slot + slot * .14
            p.rect(x, Y0 - h, slot * .72, h, RED if i == n - 1 else 'b9b4a8', INK, 10)
            p.text(shown, x + slot * .36, Y0 - h - 26, 80 if i == n - 1 else 54, RED if i == n - 1 else INK, maxw=slot * 1.05)
            p.text(lab, x + slot * .36, Y0 + 62, 46, maxw=slot * .95)
    else:
        v = ch['values']; lo, hi = min(v), max(v); n = len(v)
        pts = [(X0 + 20 + (X1 - X0 - 90) * i / (n - 1), Y0 - 40 - (Y0 - Y1 - 110) * (q - lo) / max(1e-9, hi - lo)) for i, q in enumerate(v)]
        p.line(pts, RED, 22, amp=2)
        p.arrow(pts[-2], pts[-1], RED, 22, 70)
        p.text(ch.get('end', ''), X1 - 20, pts[-1][1] - 50, 110, RED, anchor='r', halo='fbf6e9')
p.line([(60, 1040), (1860, 1035)], INK, 10)
who = CFG.get('who', 'penny'); low = y < 660          # room under the text for the character
if CFG.get('prop'): p.prop(CFG['prop'], 900 if ch else 1760, 1030, 1.1)
if ch: p.who(who, 420, 1030, 1.0 if low else .8, CFG.get('mood', 'shocked'), CFG.get('pose', 'shrug'), 0.4)
else: p.who(who, 1520, 1030, 1.9, CFG.get('mood', 'shocked'), CFG.get('pose', 'shrug'), 0.4)
if CFG.get('second'):
    q = CFG['second']; p.who(q.get('who', 'host'), 850 if ch else 480, 1030, .95 if low else .75, q.get('mood', 'worried'), q.get('pose', 'point'), 0.4)
s.flush()
name = os.path.basename(os.getcwd())
Image.fromarray(a[..., 2::-1]).resize((1280, 720), Image.LANCZOS).save(f'Thumbnail {name}.jpg', quality=93)
print('HAND-DRAWN THUMBNAIL', name)
