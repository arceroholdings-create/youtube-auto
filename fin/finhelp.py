"""Helpers for finance video scripts:  from finhelp import *   then   S = finish([ ...shots... ])
A shot is (kind, params, narration). Narration is read aloud: spell numbers out ("seventeen twenty", "one hundred and
twenty-eight pounds"), <= 26 words per shot (about 9.5 s) so a new visual appears at least every 10 s."""
import sys; sys.path.insert(0, '/root/fin'); sys.path.insert(0, '/root/emp')
from fineng import *
import math

FD = {'United Kingdom': ('69b578', .3)}
def dr(v, k=.9): return (v[0], v[1], v[2] * k)
def M(text, v0, v1=None, **kw):
    kw.setdefault('nodk', True); kw.setdefault('fills', FD)
    return ('map', dict(v0=v0, v1=v1 or dr(v0), **kw), text)
def SC(text, say=None, **kw):
    """story scene: characters + speech bubble + prop. kw: who ('host'|'penny'), mood (happy|worried|shocked|think|smug),
    pose (stand|point|pointl|shrug|cheer), other={'who','mood','pose'}, prop (bank|house|bag|bills|debt|chip|globe|factory|
    ship|fire|oil|gold), prop_label, title"""
    if say: kw['say'] = say
    return ('talk', kw, text)
def SL(text, rows, **kw): return ('slam', dict(rows=rows, **kw), text)
def N(text, top, to, fmt, bot, col=ORG, dur=2.8, **kw): return ('num', dict(top=top, to=to, fmt=fmt, bot=bot, dur=dur, col=col, **kw), text)
def B(text, top, items, **kw): return ('bars', dict(top=top, items=items, **kw), text)
def LN(text, **kw): return ('line', kw, text)
def FL(text, nodes, edges, **kw): return ('flow', dict(nodes=nodes, edges=edges, **kw), text)
def ST(text, top, rows, **kw): return ('stack', dict(top=top, rows=rows, **kw), text)
def CP(text, left, right, **kw): return ('compare', dict(left=left, right=right, **kw), text)
def BB(text, top, v0, v1, **kw): return ('bubble', dict(top=top, v0=v0, v1=v1, **kw), text)
def TL(text, ev, **kw): return ('timeline', dict(ev=ev, **kw), text)

def _shift(P, tA):
    Q = dict(P)
    if 'fills' in Q: Q['fills'] = {a: (b[0], b[1] - tA) for a, b in Q['fills'].items()}
    if 'labels' in Q: Q['labels'] = [(a, b, c, d, e - tA) for a, b, c, d, e in Q['labels']]
    if 'marks' in Q: Q['marks'] = [(a, b, c, d - tA, e) for a, b, c, d, e in Q['marks']]
    if 'arrows' in Q: Q['arrows'] = [(a, b, c - tA, d) for a, b, c, d in Q['arrows']]
    Q['ydl'] = -5; return Q
def _split(item):
    kind, P, text = item; w = text.split()
    if len(w) <= 30 or kind != 'map': return [item]
    best = None
    for i in range(8, len(w) - 6):
        if w[i - 1][-1] in '.,;:':
            sc = abs(i - len(w) / 2) - (3 if w[i - 1][-1] == '.' else 0)
            if best is None or sc < best[0]: best = (sc, i)
    i = best[1] if best else len(w) // 2
    a, b = ' '.join(w[:i]), ' '.join(w[i:]); tA = len(w[:i]) / 2.7
    v0, v1 = P['v0'], P['v1']; m = (v0[0] + (v1[0] - v0[0]) * .5, v0[1] + (v1[1] - v0[1]) * .5, math.sqrt(v0[2] * v1[2]))
    A = dict(P, v1=m); B_ = _shift(dict(P, v0=m), tA); B_['v1'] = (v1[0], v1[1], v1[2] * .9)
    return [('map', A, a), ('map', B_, b)]

def finish(S):
    S = [x for it in S for x in _split(it)]
    words = sum(len(t.split()) for _, _, t in S)
    print(len(S), 'shots,', words, 'words, ~%.1f min at 2.74 words/s' % (words / 2.74 / 60))
    for i, (k, P, t) in enumerate(S):
        if len(t.split()) > 27: print('WARNING shot', i, k, 'has', len(t.split()), 'words (>~10 s)')
    return S
