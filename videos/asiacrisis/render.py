"""Finance channel renderer. Run inside the video folder:  python3 render.py tts | render.py <k> <n> | render.py sheet <a> <b>
Needs exactly one <slug>script.py in this folder that defines S (see fin/finhelp.py). Shot durations go in durs.json."""
import sys, os, json, math, subprocess, textwrap, glob, importlib
sys.path.insert(0, '/root/emp'); sys.path.insert(0, '/root/fin'); sys.path.insert(0, os.getcwd())
import numpy as np, cv2, soundfile as sf
from eng import *
import fineng
from sketch import Pen
_sc = glob.glob('*script.py'); assert len(_sc) == 1, f'need exactly one *script.py, found {_sc}'
S = importlib.import_module(_sc[0][:-3]).S
S = S[:int(os.environ.get('LIMIT') or len(S))]
os.makedirs('a', exist_ok=True); os.makedirs('v', exist_ok=True)
def tts():
    from kokoro_onnx import Kokoro
    k = Kokoro('/root/tts/kokoro-v1.0.onnx', '/root/tts/voices-v1.0.bin'); M = []
    for i, (v, p, t) in enumerate(S):
        x, sr = k.create(t, voice=fineng.VOICE, speed=fineng.SPEED, lang='en-us')
        x = np.concatenate([np.zeros(1800), x, np.zeros(3000)]).astype(np.float32); n = math.ceil(len(x) / 800); x = np.pad(x, (0, n * 800 - len(x)))
        sf.write(f'a/{i:03d}.wav', x, sr); M.append(n)
    json.dump(M, open('durs.json', 'w'))
    d = [n / 30 for n in M]; tot = sum(d) / 60
    print(len(S), 'shots', round(tot, 2), 'min; max', round(max(d), 1), [(i, round(x, 1)) for i, x in enumerate(d) if x > 10])
    if not os.environ.get('LIMIT') and tot < 10.25: sys.exit(f'FAIL: video is only {tot:.2f} min (needs > 10:15) - add narration and push again')
def frame(i, f, M):
    kind, P, text = S[i]; n = M[i]; dur = n / 30; t = f / 30; u = f / max(1, n - 1)
    base = lib.canvas(); fr = F(base)
    V[kind](base, fr, t, u, dur, P); fr.s.flush()
    z = 1.0 + .02 * (u if i % 2 else 1 - u)
    out = cv2.warpAffine(base, np.float32([[z, 0, 960 * (1 - z)], [0, z, 540 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) if kind != 'map' else base
    o = F(out)
    lines = textwrap.wrap(text, 66); chunks = ['\n'.join(lines[k:k + 2]) for k in range(0, len(lines), 2)]
    tot = sum(map(len, chunks)); p = .1
    for ch in chunks:
        q = p + (dur - .2) * len(ch) / tot
        if p <= t < q:
            ls = ch.split('\n'); c = o.c; c.select_font_face('Comic Relief'); c.set_font_size(38)
            wd = max(c.text_extents(l)[4] for l in ls); h = len(ls) * 48 + 14; top = 1068 - h
            o.rect(960 - wd / 2 - 22, top - 4, wd + 44, h + 8, '1c1b22', 1)
            o.rect(960 - wd / 2 - 18, top, wd + 36, h, 'ffffff', 1)
            for k, l in enumerate(ls): Pen(c).text(l, 960, top + 42 + k * 48, 38, bold=False)
        p = q
    o.s.flush(); return out
def render(i, M):
    n = M[i]; P = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -threads 1 v/{i:03d}.tmp.mp4'.split(), stdin=subprocess.PIPE)
    for f in range(n): P.stdin.write(frame(i, f, M).tobytes())
    P.stdin.close(); assert P.wait() == 0; os.rename(f'v/{i:03d}.tmp.mp4', f'v/{i:03d}.mp4')
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'tts': tts()
    else:
        M = json.load(open('durs.json'))
        if cmd == 'sheet':
            a, b = int(sys.argv[2]), int(sys.argv[3]); ims = []
            for i in range(a, min(b, len(S))):
                ims.append(cv2.resize(frame(i, int(M[i] * .6), M)[:, :, :3], (480, 270)))
            while len(ims) % 4: ims.append(np.zeros((270, 480, 3), np.uint8))
            cv2.imwrite(f'sheet{a}.jpg', np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)]))
        else:
            k, nn = int(cmd), int(sys.argv[2])
            for i in range(len(S)):
                if i % nn == k and not os.path.exists(f'v/{i:03d}.mp4'): render(i, M); print('done', i, flush=True)
