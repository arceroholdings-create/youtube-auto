"""Scene engine for the FINANCE channel (English, money history + news explainers).
Builds on /root/emp/eng.py (map, slam, num, timeline are reused) and adds chart/diagram scenes:
  line    animated line chart (can continue across several shots: k0 -> k1)
  bars    animated horizontal bars
  flow    boxes + arrows (who pays whom)
  stack   rows that appear one by one (lists, checklists, numbered steps)
  compare two cards side by side (before/after, A vs B)
  bubble  a growing bubble that can pop (price mania)
Every scene is  f(a, fr, t, u, d, P)  with a = BGRA canvas, fr = lib.F wrapper, t = seconds into the shot,
u = 0..1 progress, d = shot duration in seconds, P = params dict. Keep important content above y~930 (captions).
"""
import sys; sys.path.insert(0, '/root/emp'); sys.path.insert(0, '/root/long')
import eng
from eng import *
import cairocffi as C
import math

VOICE = 'am_michael'; SPEED = 1.0   # Finance channel voice (Danish Future channel uses af_heart)
GRN = '2fd18b'; GLD = 'ffd23f'; RED_ = 'ff5d6c'; BLU = '4aa3ff'; WHT = 'ffffff'; GRY = '93a3ad'; CRM = 'f3ecdd'; ORG = 'f0a848'


def fbg(a, fr, t, top='0a1220', bot='0f2a24', acc=GRN):
    bgcard(a, fr, t, top, bot, acc=acc)


def tw(fr, s, size, bold=True):
    c = fr.c
    c.select_font_face('Inter', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    return c.text_extents(s)[4]


def rrect(fr, x, y, w, h, r, col, al=1, lw=0):
    c = fr.c; c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path(); fr.col(col, al)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
    c.new_path()


def arrow(fr, p, q, col, lw=8, head=30, al=1):
    fr.line([p, q], '000000', lw + 6, .45 * al); fr.line([p, q], col, lw, al)
    an = math.atan2(q[1] - p[1], q[0] - p[0])
    fr.poly([(q[0] + head * .6 * math.cos(an), q[1] + head * .6 * math.sin(an)),
             (q[0] - head * .7 * math.cos(an) + head * .55 * math.sin(an), q[1] - head * .7 * math.sin(an) - head * .55 * math.cos(an)),
             (q[0] - head * .7 * math.cos(an) - head * .55 * math.sin(an), q[1] - head * .7 * math.sin(an) + head * .55 * math.cos(an))], col, al)


# ---------------------------------------------------------------- slam (green accent)
def slam(a, fr, t, u, d, P):
    """Big stacked words that pop in one by one. rows = [(text, size, colour), ...]; rows are laid out by their own heights."""
    fbg(a, fr, t, acc=P.get('acc', GRN))
    rows = P['rows']; gap = P.get('gap', .9); hs = [sz * 1.2 for _, sz, _ in rows]; y = P.get('y', 470) - sum(hs) / 2
    for i, (txt, sz, col) in enumerate(rows):
        base = y + sz * .95; y += hs[i]
        dl = i * gap; s = back(seg(t, dl, .35)); al = min(1, seg(t, dl, .15))
        if al <= 0: continue
        c = fr.c; c.save(); c.translate(960, base); c.scale(.6 + .4 * s, .6 + .4 * s); c.translate(-960, -base)
        fr.text(txt, 960, base, sz, col, al, bold=True, shadow=False); c.restore()
    if 'sub' in P: fr.text(P['sub'], 960, P.get('suby', 850), 46, GRY, seg(t, len(rows) * gap, .5))


# ---------------------------------------------------------------- line chart
def line(a, fr, t, u, d, P):
    fbg(a, fr, t)
    X0, X1, Y0, Y1 = 250, 1700, 790, 300
    pts = P['pts']; xmin, xmax = P.get('xmin', pts[0][0]), P.get('xmax', pts[-1][0]); ymax = P['ymax']; fmt = P.get('fmt', '{:,.0f}')
    sx = lambda x: X0 + (X1 - X0) * (x - xmin) / (xmax - xmin)
    sy = lambda y: Y0 - (Y0 - Y1) * y / ymax
    fr.text(P['top'], 960, 170, 58, CRM, seg(t, 0, .4), bold=True)
    for yv in P.get('yt', []):
        fr.line([(X0, sy(yv)), (X1, sy(yv))], '5c7288', 2, .45); fr.text(fmt.format(yv), X0 - 18, sy(yv) + 12, 34, GRY, 1, anchor='r', shadow=False)
    for xv, lab in P.get('xt', []):
        fr.text(lab, sx(xv), Y0 + 62, 34, GRY, 1, shadow=False); fr.line([(sx(xv), Y0), (sx(xv), Y0 + 12)], '5c7288', 3)
    fr.line([(X0, Y0), (X1, Y0)], '5c7288', 4); fr.line([(X0, Y0), (X0, Y1 - 20)], '5c7288', 4)
    k0, k1 = P.get('k0', xmin), P.get('k1', xmax); dur = P.get('dur', max(2.0, d - .9))
    xh = k0 + (k1 - k0) * ease((t - .3) / dur) if k1 != k0 else k1
    def val(x):
        for i in range(len(pts) - 1):
            if pts[i][0] <= x <= pts[i + 1][0]:
                q = (x - pts[i][0]) / max(1e-9, pts[i + 1][0] - pts[i][0]); return pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q
        return pts[-1][1] if x > pts[-1][0] else pts[0][1]
    L = [(x, y) for x, y in pts if x < xh]; L.append((xh, val(xh)))
    if len(L) > 1:
        poly = [(sx(L[0][0]), Y0)] + [(sx(x), sy(y)) for x, y in L] + [(sx(L[-1][0]), Y0)]
        fr.poly(poly, P.get('col', GRN), .13)
        for i in range(len(L) - 1):
            up = L[i + 1][1] >= L[i][1]
            fr.line([(sx(L[i][0]), sy(L[i][1])), (sx(L[i + 1][0]), sy(L[i + 1][1]))], GRN if up else RED_, 9)
    hx_, hy_ = sx(xh), sy(val(xh))
    fr.circ(hx_, hy_, 26, GLD, .25); fr.circ(hx_, hy_, 13, GLD); fr.circ(hx_, hy_, 13, WHT, 1, 3)
    lx = min(max(hx_, 330), 1590)
    fr.text(fmt.format(val(xh)), lx, hy_ - 48, 64, GLD, 1, bold=True)
    for note in P.get('notes', []):
        nx, txt, col, dy = note[:4]; ndx = note[4] if len(note) > 4 else 0
        if xh + 1e-6 < nx: continue
        al = min(1, (xh - nx) / max(.02 * (xmax - xmin), 1e-6) + (1 if k0 >= nx else 0))
        px, py = sx(nx), sy(val(nx)); fr.circ(px, py, 11, col, al); fr.circ(px, py, 11, WHT, al, 3)
        sg = 1 if dy > 0 else -1; tx = min(max(px + ndx, 330), 1590); fr.line([(px, py - 14 * sg), (tx, py - dy + 22 * sg)], col, 3, .8 * al)
        fr.text(txt, tx, py - dy, 40, col, al, bold=True)
    if 'sub' in P: fr.text(P['sub'], 960, 915, 34, GRY, seg(t, .6, .5), shadow=False)


# ---------------------------------------------------------------- bars
def bars(a, fr, t, u, d, P):
    fbg(a, fr, t, '0a1220', '10213a', acc='5c7288')
    fr.text(P['top'], 960, 170, 56, CRM, seg(t, 0, .4), bold=True)
    items = P['items']; mx = P.get('max') or max(v for _, v, _ in items); y = P.get('y', 300); step = P.get('step', 150)
    for i, (lab, v, col) in enumerate(items):
        k = ease((t - .5 - i * .6) / 1.2)
        fr.text(lab, 330, y + i * step + 62, 38, CRM, min(1, k * 3), shadow=False)
        w = 1000 * (v / mx) * k; fr.rect(580, y + i * step, w, 90, col, .95)
        if k > 0: fr.text(P.get('fmt', '{:,.0f}').format(v * k) + P.get('unit', ''), 580 + w + 20 + 120, y + i * step + 64, 46, col, min(1, k * 3), bold=True)
    if 'bot' in P: fr.text(P['bot'], 960, 880, 38, GRY, seg(t, 1.5, .5), shadow=False)


# ---------------------------------------------------------------- flow diagram
def flow(a, fr, t, u, d, P):
    fbg(a, fr, t, '0a1220', '10213a', acc='5c7288')
    if 'top' in P: fr.text(P['top'], 960, 150, 54, CRM, seg(t, 0, .4), bold=True)
    nodes = {}; tmax = 0
    for i, n in enumerate(P['nodes']):
        key, lab, x, y, col = n[:5]; dl = n[5] if len(n) > 5 else .3 + i * .8
        ls = lab.split('\n'); w = max(tw(fr, ls[0], 44), tw(fr, ls[1], 32, False) if len(ls) > 1 else 0) + 80; h = 112 if len(ls) > 1 else 96
        nodes[key] = (x, y, w, h, col, dl, ls); tmax = max(tmax, dl)
    def edge_pt(n, dx, dy):
        x, y, w, h = n[:4]; s = min((w / 2) / abs(dx) if abs(dx) > 1e-6 else 1e9, (h / 2) / abs(dy) if abs(dy) > 1e-6 else 1e9); return x + dx * s, y + dy * s
    for e in P.get('edges', []):
        ka, kb, lab = e[:3]; dl = e[3] if len(e) > 3 else tmax + .8; col = e[4] if len(e) > 4 else CRM; off = e[5] if len(e) > 5 else 0
        A, B = nodes[ka], nodes[kb]; dx, dy = B[0] - A[0], B[1] - A[1]; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
        nx, ny = -dy, dx                                   # perpendicular; off shifts the arrow sideways (two arrows between the same boxes)
        p = edge_pt(A, dx, dy); q = edge_pt(B, -dx, -dy); gp = 16
        p = (p[0] + dx * gp + nx * off, p[1] + dy * gp + ny * off); q = (q[0] - dx * gp + nx * off, q[1] - dy * gp + ny * off)
        k = ease((t - dl) / .7)
        if k <= 0: continue
        qq = (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
        if k < .98: fr.line([p, qq], '000000', 14, .4); fr.line([p, qq], col, 8)
        else: arrow(fr, p, q, col)
        sg = 1 if off > 0 else -1; dist = off + sg * (40 + 80 * min(abs(dx), abs(dy)))
        lx_, ly_ = (p[0] + q[0]) / 2 + nx * dist, (p[1] + q[1]) / 2 + ny * dist + 12
        if abs(nx) > .7: lx_ += sg * nx / abs(nx) * (tw(fr, lab, 34, False) / 2 - 10)
        fr.text(lab, lx_, ly_, 34, col, seg(t, dl + .3, .4), bold=False)
    for key, (x, y, w, h, col, dl, ls) in nodes.items():
        s = back(seg(t, dl, .45)); al = min(1, seg(t, dl, .2))
        if al <= 0: continue
        c = fr.c; c.save(); c.translate(x, y); c.scale(.7 + .3 * s, .7 + .3 * s); c.translate(-x, -y)
        rrect(fr, x - w / 2, y - h / 2, w, h, 22, '0a1220', .92 * al); rrect(fr, x - w / 2, y - h / 2, w, h, 22, col, al, 6)
        if len(ls) > 1: fr.text(ls[0], x, y - 8, 44, col, al, bold=True, shadow=False); fr.text(ls[1], x, y + 36, 32, CRM, al, shadow=False)
        else: fr.text(ls[0], x, y + 15, 44, col, al, bold=True, shadow=False)
        c.restore()
    if 'bot' in P: fr.text(P['bot'], 960, 900, 38, GRY, seg(t, tmax + 1.5, .5), shadow=False)


# ---------------------------------------------------------------- stack (list that builds up)
def stack(a, fr, t, u, d, P):
    fbg(a, fr, t)
    fr.text(P['top'], 960, 170, 60, CRM, seg(t, 0, .4), bold=True)
    rows = P['rows']; n = len(rows); y0 = 330; step = min(150, 560 // max(1, n))
    for i, r in enumerate(rows):
        txt, col = (r, WHT) if isinstance(r, str) else r
        dl = P.get('first', .5) + i * P.get('gap', 1.0); k = ease((t - dl) / .45)
        if k <= 0: continue
        y = y0 + i * step + (1 - k) * 40
        fr.circ(330, y, 40, GRN if not P.get('bad') else RED_, k * .9)
        if P.get('num', True): fr.text(str(i + 1), 330, y + 17, 46, '0a1220', k, bold=True, shadow=False)
        elif not P.get('bad'): fr.line([(312, y + 2), (326, y + 16), (352, y - 14)], '0a1220', 9, k)
        else: fr.line([(315, y - 15), (345, y + 15)], '0a1220', 9, k); fr.line([(345, y - 15), (315, y + 15)], '0a1220', 9, k)
        fr.text(txt, 410, y + 18, P.get('size', 54), col, k, anchor='l', bold=True)
    if 'bot' in P: fr.text(P['bot'], 960, 900, 38, GRY, seg(t, len(rows) * P.get('gap', 1.0) + .5, .5), shadow=False)


# ---------------------------------------------------------------- compare (two cards)
def compare(a, fr, t, u, d, P):
    fbg(a, fr, t, '0a1220', '10213a', acc='5c7288')
    if 'top' in P: fr.text(P['top'], 960, 150, 54, CRM, seg(t, 0, .4), bold=True)
    for side, x in (('left', 130), ('right', 1010)):
        title, lines, col = P[side]; dl0 = .3 if side == 'left' else .3 + P.get('gap', 1.4) * (len(P['left'][1]) * .3 + 1)
        k = ease((t - dl0) / .5)
        if k <= 0: continue
        y = 230 + (1 - k) * 30
        rrect(fr, x, y, 780, 620, 28, '0a1220', .88 * k); rrect(fr, x, y, 780, 620, 28, col, k, 6)
        fr.text(title, x + 390, y + 100, 56, col, k, bold=True, shadow=False)
        fr.line([(x + 60, y + 140), (x + 720, y + 140)], col, 4, .6 * k)
        for i, ln in enumerate(lines):
            kk = ease((t - dl0 - .5 - i * .6) / .4)
            if kk > 0: fr.text(ln, x + 390, y + 250 + i * 110, 46, CRM, kk, shadow=False)
    if 'mid' in P: fr.text(P['mid'], 960, 545, 64, GLD, seg(t, 1.0, .4), bold=True)


# ---------------------------------------------------------------- bubble
def bubble(a, fr, t, u, d, P):
    fbg(a, fr, t, '0a1220', '0d1f35', acc='5c7288')
    fr.text(P['top'], 960, 160, 58, CRM, seg(t, 0, .4), bold=True)
    pop = P.get('pop'); r0, r1 = P.get('r0', 90), P.get('r1', 330); v0, v1 = P['v0'], P['v1']; fmt = P.get('fmt', '{:,.0f}')
    cx, cy = 960, 560
    life = (pop or d - .2); k = ease(t / max(.5, life))
    if pop is None or t < pop:
        r = r0 + (r1 - r0) * k; wob = 1 + .025 * math.sin(t * 7) * k
        g = C.RadialGradient(cx - r * .3, cy - r * .35, r * .1, cx, cy, r * wob)
        g.add_color_stop_rgba(0, 1, 1, 1, .55); g.add_color_stop_rgba(.35, .25, .75, .6, .30); g.add_color_stop_rgba(1, .1, .55, .9, .55)
        c = fr.c; c.set_source(g); c.new_path(); c.arc(cx, cy, r * wob, 0, 2 * math.pi); c.fill(); c.new_path()
        fr.circ(cx, cy, r * wob, WHT, .7, 5); fr.ell(cx - r * .38, cy - r * .42, r * .22, r * .12, WHT, .55, -.7)
        v = v0 + (v1 - v0) * k
        fr.text(fmt.format(v), cx, cy + 28, int(60 + 60 * k), GLD, 1, bold=True)
    else:
        q = t - pop; rnd = random.Random(7)
        for i in range(46):
            an = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(250, 900); rr = rnd.uniform(8, 26)
            x = cx + math.cos(an) * sp * q; y = cy + math.sin(an) * sp * q + 500 * q * q
            fr.circ(x, y, rr, '4aa3ff', max(0, 1 - q * 1.6) * .8)
        if q < .5: fr.circ(cx, cy, 340 * ease(q / .5), WHT, .5 * (1 - q / .5), 8)
        al = seg(t, pop + .25, .35); fr.text(P.get('after', 'POP'), cx, 600, 180, RED_, al, bold=True)
        if 'after_sub' in P: fr.text(P['after_sub'], cx, 720, 54, CRM, seg(t, pop + .8, .4))
    if 'bot' in P: fr.text(P['bot'], 960, 900, 38, GRY, seg(t, 1, .5), shadow=False)


for _r in ('50m', '10m'): eng.RING[_r] = [r for r in eng.rings_for(_r) if r[0] != 'Antarctica']   # its polygon smears over wide maps
eng.V.update(slam=slam, line=line, bars=bars, flow=flow, stack=stack, compare=compare, bubble=bubble)
