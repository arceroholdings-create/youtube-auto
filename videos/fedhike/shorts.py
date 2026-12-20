"""Makes the 3 vertical Shorts from already rendered shots. Config: shorts.json =
[{"name": "1 Short title", "title": ["ROW 1", "ROW 2"], "from": "text inside first shot", "to": "text inside last shot"}, x3]
(title rows <= 14 characters each; from/to are substrings of the narration, the Short uses all shots from..to).
Each Short ends with a spoken subscribe call and a SUBSCRIBE end card. Output: shorts/Short <name>.mp4"""
import sys, os, json, math, subprocess, textwrap, glob, importlib
sys.path.insert(0, '/root/emp'); sys.path.insert(0, '/root/fin'); sys.path.insert(0, os.getcwd())
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro
import fineng
_sc = glob.glob('*script.py'); assert len(_sc) == 1, _sc
S = importlib.import_module(_sc[0][:-3]).S
CFG = json.load(open('shorts.json'))
FPS = 30; W, H = 1080, 1920; SR = 24000
K = Kokoro('/root/tts/kokoro-v1.0.onnx', '/root/tts/voices-v1.0.bin'); os.makedirs('shorts', exist_ok=True)
CTA_ROWS = ['WANT MORE MONEY', 'STORIES EXPLAINED?']
CTA_SAY = "Want more money stories, explained simply? Subscribe to the channel, and I'll see you in the next one."
def F(n, s): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{n}.otf', s)
def fi(txt, after=0):
    r = [i for i, s in enumerate(S) if i >= after and txt in s[2]]
    assert r, f'text not found in script: {txt!r}'; return r[0]
def say(t):
    a, sr = K.create(t, voice=fineng.VOICE, speed=fineng.SPEED, lang='en-us'); return np.concatenate([a, np.zeros(int(SR * .25))])
def lines(d, y, rows, font, fills, stroke):
    for i, r in enumerate(rows): d.text((W / 2, y + i * font.size * 1.12), r, font=font, fill=fills[i % len(fills)], anchor='ma', stroke_width=stroke, stroke_fill=(0, 0, 0))
def layer(title=None, cap=None):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    if title: lines(d, 240, title, F('Black', 104), [(255, 255, 255), (255, 210, 0)], 10)
    if cap: lines(d, 1360, textwrap.wrap(cap, 24), F('Bold', 66), [(255, 255, 255)], 8)
    return np.array(im)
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
def compose(f):
    bg = cv2.resize(f[:, 656:1264], (135, 240)); bg = cv2.GaussianBlur(bg, (0, 0), 7)
    out = cv2.resize((bg * .45).astype(np.uint8), (W, H))
    g = cv2.resize(f[:962], (1080, 541), interpolation=cv2.INTER_AREA)
    out[660:1201] = g; out[652:660] = (0, 210, 255); out[1201:1209] = (0, 210, 255); return out
def chunks(text, dur):
    w = text.split(); parts = []; cur = []
    for x in w:
        cur.append(x)
        if len(cur) >= 7 or (len(cur) >= 4 and x[-1] in '.,?!'): parts.append(' '.join(cur)); cur = []
    if cur: parts.append(' '.join(cur))
    tot = sum(map(len, parts)); t = 0
    for p in parts: t += dur * len(p) / tot; yield t, p
def cta(t):
    im = Image.new('RGB', (W, H), (10, 22, 30)); d = ImageDraw.Draw(im)
    for k in range(18):
        a = k * math.pi / 9 + t * .5; d.polygon([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .16), 960 + 1600 * math.sin(a + .16))], fill=(16, 38, 46))
    rx = 190 * abs(math.cos(t * 2.4)) + 14           # spinning coin
    d.ellipse([540 - rx, 300, 540 + rx, 640], fill=(255, 210, 0), outline=(190, 140, 0), width=12)
    if rx > 120: d.text((540, 470), '£', font=F('Black', 230), fill=(150, 100, 0), anchor='mm')
    lines(d, 720, CTA_ROWS, F('Black', 84), [(255, 255, 255), (255, 210, 0)], 9)
    s = 1 + .06 * math.sin(t * 8); w, h = int(380 * s), int(96 * s)
    d.rounded_rectangle([540 - w, 1170 - h, 540 + w, 1170 + h], radius=50, fill=(225, 20, 30), outline='white', width=8)
    d.text((540, 1170), 'SUBSCRIBE', font=F('Black', int(100 * s)), fill='white', anchor='mm')
    ay = 1345 + abs(math.sin(t * 6)) * 40
    d.polygon([(540, ay), (470, ay + 90), (515, ay + 90), (515, ay + 190), (565, ay + 190), (565, ay + 90), (610, ay + 90)], fill=(255, 210, 0))
    return np.array(im)[:, :, ::-1]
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
