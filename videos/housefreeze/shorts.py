"""Makes the 3 vertical Shorts from already rendered shots. Config: shorts.json =
[{"name": "1 Short title", "title": ["ROW 1", "ROW 2"], "from": "text inside first shot", "to": "text inside last shot"}, x3]
(title rows <= 14 characters each; from/to are substrings of the narration, the Short uses all shots from..to).
Each Short ends with a spoken subscribe call and a SUBSCRIBE end card. Output: shorts/Short <name>.mp4"""
import sys, os, json, math, subprocess, textwrap, glob, importlib
sys.path.insert(0, '/root/emp'); sys.path.insert(0, '/root/fin'); sys.path.insert(0, os.getcwd())
import numpy as np, cv2, soundfile as sf
import cairocffi as C
from kokoro_onnx import Kokoro
import fineng
from sketch import Pen, paper, INK
_sc = glob.glob('*script.py'); assert len(_sc) == 1, _sc
S = importlib.import_module(_sc[0][:-3]).S
CFG = json.load(open('shorts.json'))
FPS = 30; W, H = 1080, 1920; SR = 24000
K = Kokoro('/root/tts/kokoro-v1.0.onnx', '/root/tts/voices-v1.0.bin'); os.makedirs('shorts', exist_ok=True)
CTA_ROWS = ['WANT MORE MONEY', 'STORIES EXPLAINED?']
CTA_SAY = "Want more money stories, explained simply? Subscribe to the channel, and I'll see you in the next one."
def fi(txt, after=0):
    r = [i for i, s in enumerate(S) if i >= after and txt in s[2]]
    assert r, f'text not found in script: {txt!r}'; return r[0]
def say(t):
    a, sr = K.create(t, voice=fineng.VOICE, speed=fineng.SPEED, lang='en-us'); return np.concatenate([a, np.zeros(int(SR * .25))])
def lines(d, y, rows, font, fills, stroke):
    for i, r in enumerate(rows): d.text((W / 2, y + i * font.size * 1.12), r, font=font, fill=fills[i % len(fills)], anchor='ma', stroke_width=stroke, stroke_fill=(0, 0, 0))
def surf():
    a = np.zeros((H, W, 4), np.uint8)
    s = C.ImageSurface(C.FORMAT_ARGB32, W, H, data=memoryview(a).cast('B'), stride=W * 4)
    return a, s, C.Context(s)
def rgba(a):
    """cairo's premultiplied BGRA -> straight RGBA"""
    al = a[..., 3:].astype(np.float32); rgb = a[..., 2::-1].astype(np.float32)
    rgb = np.where(al > 0, rgb * 255 / np.maximum(al, 1), 0)
    return np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a[..., 3]])
def layer(title=None, cap=None):
    a, s, c = surf(); p = Pen(c)
    if title:
        for i, r in enumerate(title):
            y = 300 + i * 140
            if i == 1: p.marker(W / 2, y - 38, min(1000, p.width(r, 112)) + 50, 108)
            p.text(r, W / 2, y, 112, maxw=980, halo=None if i == 1 else 'fbf6e9')
    if cap:
        for i, r in enumerate(textwrap.wrap(cap, 24)): p.text(r, W / 2, 1420 + i * 80, 64, maxw=1000, halo='ffffff')
    s.flush(); return rgba(a)
def over(base, ov):
    ys = np.where(ov[..., 3].any(1))[0]
    if len(ys) == 0: return
    a, b = ys[0], ys[-1] + 1; o = ov[a:b]; al = (o[..., 3:] / 255.).astype(np.float32)
    base[a:b] = (base[a:b] * (1 - al) + o[..., 2::-1] * al).astype(np.uint8)
def frames(i):
    c = cv2.VideoCapture(f'v/{i:03d}.mp4')
    while True:
        ok, f = c.read()
        if not ok: break
        yield f
_PAPER = None
def paper_bg():
    global _PAPER
    if _PAPER is None:
        a, s, c = surf(); paper(c, W, H); s.flush(); _PAPER = a[..., :3].copy()
    return _PAPER
def compose(f):
    out = paper_bg().copy()
    g = cv2.resize(f[:962], (1080, 541), interpolation=cv2.INTER_AREA)
    out[660:1201] = g; out[650:660] = (34, 27, 28); out[1201:1211] = (34, 27, 28); return out
def chunks(text, dur):
    w = text.split(); parts = []; cur = []
    for x in w:
        cur.append(x)
        if len(cur) >= 7 or (len(cur) >= 4 and x[-1] in '.,?!'): parts.append(' '.join(cur)); cur = []
    if cur: parts.append(' '.join(cur))
    tot = sum(map(len, parts)); t = 0
    for p in parts: t += dur * len(p) / tot; yield t, p
def cta(t):
    a, s, c = surf(); paper(c, W, H); p = Pen(c, t)
    p.marker(W / 2, 505, 900, 110)
    p.text(CTA_ROWS[0], W / 2, 390, 90, maxw=980); p.text(CTA_ROWS[1], W / 2, 540, 90, maxw=980)
    k = 1 + .05 * math.sin(t * 8)
    p.rect(540 - 390 * k, 700 - 100 * k, 780 * k, 200 * k, 'd92d2d', INK, 10)
    p.text('SUBSCRIBE', W / 2, 735, 100 * k, 'ffffff')
    y = 835 + abs(math.sin(t * 6)) * 30
    p.arrow((540, y + 190), (540, y), INK, 16, 60)
    p.penny(540, 1680, 1.6, 'happy', 'cheer', t)
    s.flush(); return a[..., :3].copy()
for sh in CFG:
    name, title = sh['name'], sh['title']; a0 = fi(sh['from']); idx = list(range(a0, fi(sh['to'], a0) + 1))
    tmp = 'shorts/tmp.mp4'
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {tmp}'.split(), stdin=subprocess.PIPE)
    audio = []; T = layer(title=title)
    for i in idx:
        src = list(frames(i)); a, _ = sf.read(f'a/{i:03d}.wav'); text = S[i][2]; n = len(src)
        ch = list(chunks(text, n / FPS)); caps = {c: layer(cap=c) for _, c in ch}
        for k in range(n):
            out = compose(src[k]); over(out, T); over(out, caps[next((c for e, c in ch if k / FPS < e), ch[-1][1])]); p.stdin.write(out.tobytes())
        L = round(n * SR / FPS); audio.append(np.pad(a, (0, max(0, L - len(a))))[:L])
    a = say(CTA_SAY); n = math.ceil((len(a) / SR + .8) * FPS)
    for k in range(n): p.stdin.write(cta(k / FPS).tobytes())
    audio.append(np.pad(a, (0, round(n * SR / FPS) - len(a))))
    p.stdin.close(); assert p.wait() == 0
    A = np.concatenate(audio); sf.write('shorts/tmp.wav', A, SR)
    out = f'shorts/Short {name}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', 'shorts/tmp.wav', '-af', 'loudnorm=I=-14:TP=-1.5', '-c:v', 'copy', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', out], check=True)
    print(out, round(len(A) / SR, 1), 's')
    for j, t in enumerate([1, len(A) / SR * .4, len(A) / SR * .7, len(A) / SR - 1.5]):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', out, '-frames:v', '1', '-vf', 'scale=360:-1', f'shorts/s{name[0]}{j}.jpg'], check=True)
