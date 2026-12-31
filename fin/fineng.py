"""Scene engine for the FINANCE channel: everything looks hand-drawn (fin/sketch.py) on cream paper.
Scenes: talk (characters + speech bubble + prop), slam, num, line, bars, flow, stack, compare, bubble, timeline, map.
Every scene is  f(a, fr, t, u, d, P)  with a = BGRA canvas, fr = lib.F wrapper, t = seconds into the shot,
u = 0..1 progress, d = shot duration in seconds, P = params dict. Keep important content above y~930 (captions).
Optional in every scene's params: who='penny'|'host', mood=..., pose=...  (who=None hides the character)."""
import sys; sys.path.insert(0, '/root/emp'); sys.path.insert(0, '/root/long')
import eng
from eng import *
import cairocffi as C
import numpy as np
import math, random
import sketch as SK
from sketch import Pen, MOODS

VOICE = 'am_michael'; SPEED = 1.0   # Finance channel voice (Danish Future channel uses af_heart)
# The names are kept from the old dark theme so scripts keep working: WHT/CRM are now the main INK colour.
GRN = SK.GREEN; GLD = SK.AMBER; RED_ = SK.RED; BLU = SK.BLUE; WHT = SK.INK; GRY = SK.GREY; CRM = SK.INK; ORG = 'c2620c'; INK = SK.INK

_BG = None
def fbg(a, fr, t, *_, **__):
    global _BG
    if _BG is None:
        _BG = np.zeros((H, W, 4), np.uint8); s = C.ImageSurface(C.FORMAT_ARGB32, W, H, data=memoryview(_BG).cast('B'), stride=W * 4)
        SK.paper(C.Context(s), W, H); s.flush(); _BG[:, :, 3] = 255
    fr.s.flush(); a[:] = _BG; fr.s.mark_dirty()


def pop(fr, x, y, k):
    """context manager-like scale-in around (x,y)"""
    c = fr.c; c.save(); s = .55 + .45 * back(k); c.translate(x, y); c.scale(s, s); c.translate(-x, -y); return c


def buddy(p, P, x, y, sc, t, who, mood, pose='stand'):
    w = P.get('who', who)
    if w: p.who(w, x, y, sc, P.get('mood', mood), P.get('pose', pose), t)


def heading(p, fr, t, txt, y=150, size=66):
    wd = min(1640, p.width(txt, size))
    p.marker(960, y - size * .32, wd + 60, size * .95, k=ease(t / .6))
    p.text(txt, 960, y, size, al=seg(t, 0, .3), maxw=1640)


def note(p, txt, t, y=905, size=38, after=.8):
    p.text(txt, 960, y, size, GRY, seg(t, after, .4), bold=False, maxw=1500)


# ---------------------------------------------------------------- talk (the main "story" scene)
def talk(a, fr, t, u, d, P):
    """say: speech bubble (\\n allowed), who/mood/pose, other: second character dict, prop, prop_label, title"""
    fbg(a, fr, t); p = Pen(fr.c, t)
    two = P.get('other'); who = P.get('who', 'host')
    p.line([(80, 885), (1840, 885)], INK, 7)
    x = 380; big = lambda name: 1.5 if name == 'host' else 1.7
    slide = (1 - back(seg(t, 0, .5))) * -500
    p.who(who, x + slide, 880, big(who), P.get('mood', 'happy'), P.get('pose', 'point'), t)
    if two:
        w2 = two.get('who', 'penny')
        p.who(w2, 1560 - slide, 880, big(w2) * .92, two.get('mood', 'worried'), two.get('pose', 'stand'), t + .7)
    if 'prop' in P:
        k = seg(t, .5, .45)
        if k > 0:
            px = 980 if two else 1380; base = 785 if P.get('prop_label') else 876
            pop(fr, px, base - 150, k); p.prop(P['prop'], px, base, 1.45 if two else 1.9, t, P.get('prop_label')); fr.c.restore()
    if 'say' in P:
        k = seg(t, .25, .35)
        if k > 0:
            lines = P['say'].split('\n'); sz = P.get('size', 66)
            wd = min(1000, max(p.width(l, sz) for l in lines) + 110); ht = len(lines) * sz * 1.2 + 60
            left = 640; cx = left + wd / 2; top = 200 if 'title' in P else 110
            pop(fr, cx, top + ht / 2, k)
            p.shape([(left, top + 24), (left + 30, top), (left + wd - 30, top), (left + wd, top + 24), (left + wd, top + ht - 24),
                     (left + wd - 30, top + ht), (left + 130, top + ht), (left - 60, top + ht + 85), (left + 40, top + ht - 10),
                     (left, top + ht - 40)], 'ffffff', INK, 8, True, 2.2, 1, 77)
            for i, l in enumerate(lines): p.text(l, cx, top + 30 + sz * .9 + i * sz * 1.2, sz, maxw=wd - 60)
            fr.c.restore()
    if 'title' in P: heading(p, fr, t, P['title'], 130)


# ---------------------------------------------------------------- slam (big words)
def slam(a, fr, t, u, d, P):
    """rows = [(text, size, colour), ...]; rows in GLD get a highlighter swipe."""
    fbg(a, fr, t); p = Pen(fr.c, t)
    rows = P['rows']; gap = P.get('gap', .9); hs = [sz * 1.45 for _, sz, _ in rows]; y = P.get('y', 450) - sum(hs) / 2
    buddy(p, P, 1700, 905, .8, t, 'penny', 'worried' if any(c == RED_ for _, _, c in rows) else 'happy')
    for i, (txt, sz, col) in enumerate(rows):
        base = y + sz * 1.1; y += hs[i]
        dl = i * gap; al = min(1, seg(t, dl, .15))
        if al <= 0: continue
        size = sz * 1.1; wd = p.width(txt, size)
        if wd > 1180: size *= 1180 / wd; wd = 1180
        cx = 870
        pop(fr, cx, base, seg(t, dl, .35))
        if col == GLD: p.marker(cx, base - size * .34, wd + 50, size * .98, k=ease((t - dl - .15) / .45))
        p.text(txt, cx, base, size, INK if col == GLD else col, al)
        fr.c.restore()
    if 'sub' in P: note(p, P['sub'], t, P.get('suby', 880), 46, len(rows) * gap)


# ---------------------------------------------------------------- big number
def num(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    x = ease(t / P.get('dur', 3.0)); s = P['fmt'].format(P['to'] * x)
    heading(p, fr, t, P['top'], 190, 56)
    col = P.get('col', ORG); size = P.get('size', 270)
    used = p.text(s, 860, 600, size, col, maxw=1240)
    wd = p.width(s, used)
    k = ease((t - P.get('dur', 3.0) * .7) / .5)
    if k > 0: p.line([(860 - wd / 2, 650), (860 - wd / 2 + wd * k, 636)], col, 14)
    p.text(P['bot'], 860, 760, 54, al=seg(t, .9, .5), maxw=1240)
    buddy(p, P, 1660, 900, 1.0, t, 'penny', 'shocked' if x > .7 else 'happy')


# ---------------------------------------------------------------- line chart
def line(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    X0, X1, Y0, Y1 = 560, 1720, 780, 300
    pts = P['pts']; xmin, xmax = P.get('xmin', pts[0][0]), P.get('xmax', pts[-1][0]); ymax = P['ymax']; ymin = P.get('ymin', 0); fmt = P.get('fmt', '{:,.0f}')
    sx = lambda x: X0 + (X1 - X0) * (x - xmin) / (xmax - xmin)
    sy = lambda y: Y0 - (Y0 - Y1) * (y - ymin) / (ymax - ymin)
    heading(p, fr, t, P['top'], 160, 54)
    for yv in P.get('yt', []):
        fr.line([(X0, sy(yv)), (X1, sy(yv))], INK, 2, .14); p.text(fmt.format(yv), X0 - 20, sy(yv) + 12, 34, GRY, anchor='r', bold=False)
    for xv, lab in P.get('xt', []):
        p.text(lab, sx(xv), Y0 + 60, 36, GRY, bold=False); p.line([(sx(xv), Y0), (sx(xv), Y0 + 16)], INK, 5)
    p.arrow((X0, Y0), (X1 + 60, Y0), INK, 8, 26); p.arrow((X0, Y0), (X0, Y1 - 50), INK, 8, 26)
    k0, k1 = P.get('k0', xmin), P.get('k1', xmax); dur = P.get('dur', max(2.0, d - .9))
    xh = k0 + (k1 - k0) * ease((t - .3) / dur) if k1 != k0 else k1
    def val(x):
        for i in range(len(pts) - 1):
            if pts[i][0] <= x <= pts[i + 1][0]:
                q = (x - pts[i][0]) / max(1e-9, pts[i + 1][0] - pts[i][0]); return pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q
        return pts[-1][1] if x > pts[-1][0] else pts[0][1]
    L = [(x, y) for x, y in pts if x < xh]; L.append((xh, val(xh)))
    if len(L) > 1:
        fr.poly([(sx(L[0][0]), Y0)] + [(sx(x), sy(y)) for x, y in L] + [(sx(L[-1][0]), Y0)], RED_, .10)
        p.line([(sx(x), sy(y)) for x, y in L], RED_, 12, amp=1.2, seed=5)
    hx_, hy_ = sx(xh), sy(val(xh))
    p.oval(hx_, hy_, 17, 17, SK.YEL, INK, 6)
    p.text(fmt.format(val(xh)), min(max(hx_, 660), 1640), hy_ - 46, 64, RED_, halo=SK.PAPER)
    for nt in P.get('notes', []):
        nx, txt, col, dy = nt[:4]; ndx = nt[4] if len(nt) > 4 else 0
        if xh + 1e-6 < nx: continue
        al = min(1, (xh - nx) / max(.02 * (xmax - xmin), 1e-6) + (1 if k0 >= nx else 0))
        px, py = sx(nx), sy(val(nx)); p.oval(px, py, 11, 11, col, INK, 4, al)
        sg = 1 if dy > 0 else -1; half = p.width(txt, 38) / 2; tx = min(max(px + ndx, X0 + half + 20), 1880 - half)
        p.line([(px, py - 16 * sg), (tx, py - dy + 24 * sg)], col, 4, al=.8 * al)
        p.text(txt, tx, py - dy, 38, col, al, halo=SK.PAPER)
    if 'sub' in P: note(p, P['sub'], t, 900, 32, .6)
    buddy(p, P, 190, 890, .82, t, 'host', 'think', 'point')


# ---------------------------------------------------------------- bars
def bars(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    heading(p, fr, t, P['top'], 160, 54)
    items = P['items']; mx = P.get('max') or max(v for _, v, _ in items); n = len(items)
    y = P.get('y', 270); step = P.get('step', min(150, 570 // max(1, n))); bh = min(92, step - 30)
    p.line([(560, y - 30), (560, y + n * step)], INK, 8)
    for i, (lab, v, col) in enumerate(items):
        k = ease((t - .5 - i * .6) / 1.2)
        p.text(lab, 535, y + i * step + bh * .67, 40, al=min(1, seg(t, .3 + i * .6, .3)), anchor='r', maxw=480)
        wd = max(4, 820 * (v / mx) * k)
        if k > 0:
            p.rect(564, y + i * step, wd, bh, col if col != INK else '9a968c', INK, 7)
            p.text(P.get('fmt', '{:,.0f}').format(v * k) + P.get('unit', ''), 564 + wd + 28, y + i * step + bh * .69, 48, col, min(1, k * 3), anchor='l')
    if 'bot' in P: note(p, P['bot'], t, after=1.5)
    buddy(p, P, 1730, 900, .7, t, 'penny', 'think')


# ---------------------------------------------------------------- flow diagram
def flow(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    if 'top' in P: heading(p, fr, t, P['top'], 140, 52)
    nodes = {}; tmax = 0
    for i, n in enumerate(P['nodes']):
        key, lab, x, y, col = n[:5]; dl = n[5] if len(n) > 5 else .3 + i * .8
        ls = lab.split('\n'); w = max(p.width(ls[0], 54), p.width(ls[1], 40, False) if len(ls) > 1 else 0) + 80; h = 156 if len(ls) > 1 else 124
        nodes[key] = (x, y, w, h, col, dl, ls); tmax = max(tmax, dl)
    def edge_pt(n, dx, dy):
        x, y, w, h = n[:4]; s = min((w / 2) / abs(dx) if abs(dx) > 1e-6 else 1e9, (h / 2) / abs(dy) if abs(dy) > 1e-6 else 1e9); return x + dx * s, y + dy * s
    for e in P.get('edges', []):
        ka, kb, lab = e[:3]; dl = e[3] if len(e) > 3 else tmax + .8; col = e[4] if len(e) > 4 else INK; off = e[5] if len(e) > 5 else 0
        A, B = nodes[ka], nodes[kb]; dx, dy = B[0] - A[0], B[1] - A[1]; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
        nx, ny = -dy, dx
        a0 = edge_pt(A, dx, dy); b0 = edge_pt(B, -dx, -dy); gp = 18
        a0 = (a0[0] + dx * gp + nx * off, a0[1] + dy * gp + ny * off); b0 = (b0[0] - dx * gp + nx * off, b0[1] - dy * gp + ny * off)
        k = ease((t - dl) / .7)
        if k <= 0: continue
        q = (a0[0] + (b0[0] - a0[0]) * k, a0[1] + (b0[1] - a0[1]) * k)
        if k < .98: p.line([a0, q], col, 9)
        else: p.arrow(a0, b0, col, 9)
        sg = 1 if off > 0 else -1; dist = off + sg * (40 + 80 * min(abs(dx), abs(dy)))
        lx_, ly_ = (a0[0] + b0[0]) / 2 + nx * dist, (a0[1] + b0[1]) / 2 + ny * dist + 12
        if abs(nx) > .7: lx_ += sg * nx / abs(nx) * (p.width(lab, 36, False) / 2 - 10)
        p.text(lab, lx_, ly_, 36, col, seg(t, dl + .3, .4), bold=False, halo=SK.PAPER)
    for key, (x, y, w, h, col, dl, ls) in nodes.items():
        al = min(1, seg(t, dl, .2))
        if al <= 0: continue
        pop(fr, x, y, seg(t, dl, .45))
        p.rect(x - w / 2 + 10, y - h / 2 + 12, w, h, col, None, 0, .35 * al)
        p.rect(x - w / 2, y - h / 2, w, h, 'ffffff', INK, 8, al)
        if len(ls) > 1: p.text(ls[0], x, y - 8, 54, col, al); p.text(ls[1], x, y + 50, 40, INK, al, bold=False)
        else: p.text(ls[0], x, y + 18, 54, col, al)
        fr.c.restore()
    if 'bot' in P: note(p, P['bot'], t, after=tmax + 1.5)
    if all(n[1] < 620 for n in nodes.values()): buddy(p, P, 1760, 920, .6, t, 'penny', 'think')


# ---------------------------------------------------------------- stack (a list written on a notepad)
def stack(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    rows = P['rows']; n = len(rows); step = min(140, 540 // max(1, n))
    p.rect(232, 250, 1220, 640, 'ffffff', INK, 8)
    for i in range(12): p.oval(300 + i * 99, 250, 14, 24, SK.PAPER, INK, 6, seed=i)
    heading(p, fr, t, P['top'], 160, 58)
    y0 = 360
    for i, r in enumerate(rows):
        txt, col = (r, INK) if isinstance(r, str) else r
        dl = P.get('first', .5) + i * P.get('gap', 1.0); k = ease((t - dl) / .45)
        if k <= 0: continue
        y = y0 + i * step + (1 - k) * 30; x = 340
        bad = P.get('bad')
        p.oval(x, y, 38, 38, 'ffb4a8' if bad else SK.YEL, INK, 7, k, seed=i)
        if P.get('num', True): p.text(str(i + 1), x, y + 17, 48, al=k)
        elif bad: p.line([(x - 15, y - 15), (x + 15, y + 15)], RED_, 10, al=k); p.line([(x + 15, y - 15), (x - 15, y + 15)], RED_, 10, al=k)
        else: p.line([(x - 18, y + 2), (x - 4, y + 16), (x + 22, y - 16)], INK, 10, al=k)
        p.text(txt, 420, y + 18, P.get('size', 56), col, k, anchor='l', maxw=990)
    if 'bot' in P: note(p, P['bot'], t, 925, 36, len(rows) * P.get('gap', 1.0) + .5)
    buddy(p, P, 1670, 890, 1.0, t, 'host', 'happy', 'pointl')


# ---------------------------------------------------------------- compare (two sticky notes)
def compare(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    if 'top' in P: heading(p, fr, t, P['top'], 140, 52)
    for side, x, fill in (('left', 110, 'fff1a8'), ('right', 1050, 'cfe6ff')):
        title, lines, col = P[side]; dl0 = .3 if side == 'left' else .3 + P.get('gap', 1.4) * (len(P['left'][1]) * .3 + 1)
        k = ease((t - dl0) / .5)
        if k <= 0: continue
        y = 220 + (1 - k) * 30
        tilt = -8 if side == 'left' else 8
        p.shape([(x, y + tilt), (x + 760, y - tilt), (x + 760, y + 560), (x, y + 560)], fill, INK, 8, True, 2.4, k)
        p.rect(x + 300, y - 32, 160, 54, 'e9dcc0', INK, 5, .85 * k)
        p.text(title, x + 380, y + 110, 56, col, k, maxw=700)
        p.line([(x + 90, y + 145), (x + 670, y + 140)], col, 7, al=k)
        for i, ln in enumerate(lines):
            kk = ease((t - dl0 - .5 - i * .6) / .4)
            if kk > 0: p.text(ln, x + 380, y + 240 + i * 105, 46, al=kk, bold=False, maxw=700)
    if 'mid' in P:
        k = seg(t, 1.0, .4)
        if k > 0: p.burst(960, 505, 105, al=k); p.text(P['mid'], 960, 527, 60, al=k, maxw=140)
    buddy(p, P, 960, 915, .46, t, 'penny', 'think', 'shrug')


# ---------------------------------------------------------------- bubble (price mania)
def bubble(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    heading(p, fr, t, P['top'], 150, 56)
    pop_at = P.get('pop'); r0, r1 = P.get('r0', 90), P.get('r1', 300); v0, v1 = P['v0'], P['v1']; fmt = P.get('fmt', '{:,.0f}')
    cx, cy = 960, 540; k = ease(t / max(.5, pop_at or d - .2))
    if pop_at is None or t < pop_at:
        r = r0 + (r1 - r0) * k
        p.oval(cx, cy, r, r, 'd7efff', INK, 8, seed=3)
        p.line([(cx - r * .7, cy - r * .25), (cx - r * .55, cy - r * .55), (cx - r * .25, cy - r * .72)], 'ffffff', 16)
        p.text(fmt.format(v0 + (v1 - v0) * k), cx, cy + 30, 60 + 60 * k, maxw=r * 1.7)
        buddy(p, P, 300, 900, 1.0, t, 'penny', 'worried' if k > .6 else 'happy', 'cheer' if k <= .6 else 'stand')
    else:
        q = t - pop_at; rnd = random.Random(7)
        for i in range(34):
            an = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(250, 900); rr = rnd.uniform(9, 26)
            x = cx + math.cos(an) * sp * q; y = cy + math.sin(an) * sp * q + 500 * q * q
            if q < .9: p.oval(x, y, rr, rr, 'd7efff', INK, 5, max(0, 1 - q * 1.1), seed=i)
        p.burst(cx, cy, 330 * (.6 + .4 * back(seg(t, pop_at, .35))))
        p.text(P.get('after', 'POP'), cx, cy + 50, 150, RED_, maxw=520)
        if 'after_sub' in P: p.text(P['after_sub'], cx, 855, 54, al=seg(t, pop_at + .8, .4), halo=SK.PAPER)
        buddy(p, P, 300, 900, 1.0, t, 'penny', 'shocked', 'shrug')
    if 'bot' in P: note(p, P['bot'], t, 915, 34, 1)


# ---------------------------------------------------------------- timeline
def timeline(a, fr, t, u, d, P):
    fbg(a, fr, t); p = Pen(fr.c, t)
    ev = P['ev']; y = 520
    if 'top' in P: heading(p, fr, t, P['top'], 130, 52)
    p.arrow((110, y), (1840, y), INK, 10, 36)
    for i, (yr, lab, col) in enumerate(ev):
        x = 230 + i * (1420 / max(1, len(ev) - 1)); dl = .3 + i * P.get('gap', 1.0); al = seg(t, dl, .35); up = (i % 2 == 0)
        if al <= 0: continue
        pop(fr, x, y, seg(t, dl, .4))
        p.oval(x, y, 26, 26, col if col != INK else SK.YEL, INK, 8, al, seed=i)
        p.line([(x, y - 30 if up else y + 30), (x, y - 108 if up else y + 108)], INK, 6, al=al)
        ty = y - 205 if up else y + 185
        p.text(yr, x, ty, 80, col, al, halo=SK.PAPER); p.text(lab, x, ty + 58, 38, al=al, bold=False, maxw=390)
        fr.c.restore()
    buddy(p, P, 960, 930, .45, t, None, 'happy')


# ---------------------------------------------------------------- map (drawn with marker)
def mapscene(a, fr, t, u, d, P):
    v = lerpv(P['v0'], P.get('v1', P['v0']), u); c = fr.c; p = Pen(c, t)
    fr.col(SK.SKY); c.rectangle(0, 0, W, H); c.fill()
    fills = P.get('fills', {})
    res = '10m' if v[2] < 900 else '50m'
    rings = eng.rings_for(res)
    c.set_line_join(C.LINE_JOIN_ROUND)
    for pas in (0, 1):
        for name, co, x0, x1, y0, y1 in rings:
            if (name in fills) != bool(pas) or not visible(v, (x0, x1, y0, y1)): continue
            x, y = proj(co[:, 0], co[:, 1], v)
            if not (np.isfinite(x).all() and np.isfinite(y).all()) or np.abs(x).max() > 40000: continue
            step = max(1, len(x) // 1500)
            c.new_path(); c.move_to(x[0], y[0])
            for px, py in zip(x[step::step], y[step::step]): c.line_to(px, py)
            c.close_path()
            fr.col('f3ead0'); c.fill_preserve()
            if pas:
                col, dl = fills[name][0], fills[name][1]
                fr.col(col, .62 * seg(t, dl, .5)); c.fill_preserve()
            fr.col(INK); c.set_line_width(6 if pas else 3); c.stroke()
    for pts, col, dl, du in P.get('arrows', []):
        f = ease((t - dl) / du)
        if f <= 0: continue
        lo = np.interp(np.linspace(0, len(pts) - 1, 40), range(len(pts)), [q[0] for q in pts])
        la = np.interp(np.linspace(0, len(pts) - 1, 40), range(len(pts)), [q[1] for q in pts])
        x, y = proj(lo, la, v); L = list(zip(x, y))[:max(2, int(40 * f))]
        p.line(L[:-1] or L, col, 11, amp=1, seed=8)
        if len(L) > 2: p.arrow(L[-3], L[-1], col, 11, 34)
    for lon, lat, col, dl, lab in P.get('marks', []):
        al = seg(t, dl, .4)
        if al <= 0: continue
        x, y = proj(lon, lat, v); x = float(x); y = float(y)
        p.oval(x, y, 30 + 5 * math.sin((t - dl) * 5), None, None, RED_, 7, al, seed=int(x))
        p.oval(x, y, 10, 10, RED_, INK, 4, al)
        if lab: p.text(lab, x, y - 48, 44, al=al, halo='ffffff')
    for lab, lon, lat, sz, dl in P.get('labels', []):
        al = seg(t, dl, .5)
        if al > 0:
            x, y = proj(lon, lat, v); p.text(lab, float(x), float(y), sz * 1.05, al=al, halo='ffffff')
    if 'year' in P: p.text(P['year'], 110, 205, 140, al=seg(t, P.get('ydl', 0), .4), anchor='l', halo='ffffff')
    if 'tag' in P: p.text(P['tag'], 960, 100, 56, al=seg(t, .1, .4), halo='ffffff')
    buddy(p, P, 1750, 930, .55, t, 'penny', 'think')


for _r in ('50m', '10m'): eng.RING[_r] = [r for r in eng.rings_for(_r) if r[0] != 'Antarctica']   # its polygon smears over wide maps
eng.V.update(talk=talk, slam=slam, num=num, line=line, bars=bars, flow=flow, stack=stack, compare=compare, bubble=bubble,
             timeline=timeline, map=mapscene)
