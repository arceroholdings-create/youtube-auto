"""Hand-drawn drawing kit for the finance channel: wobbly marker lines, the two recurring characters and simple props.
Characters (our own, keep them consistent in every video):
  penny  - a gold coin with a face, stick arms/legs and red boots (the mascot; reacts to the news)
  host   - a stick figure with a green flat cap and square glasses (explains and points)
Moods: happy, worried, shocked, think, smug. Poses: stand, point (right arm up-right), pointl, shrug, cheer.
Character x,y = point between the feet; s = scale (s=1 is about 420 px tall)."""
import math, random
import cairocffi as C

FONT = 'Comic Relief'
INK = '1c1b22'; PAPER = 'fbf6e9'; YEL = 'ffd83d'; RED = 'd92d2d'; GREEN = '1f9353'; BLUE = '2769c4'
AMBER = 'b97400'; GREY = '6e6a62'; SKIN = 'ffd9ad'; COIN = 'ffc629'; COIN_D = 'e39b00'; SKY = 'dcebf3'
MOODS = ('happy', 'worried', 'shocked', 'think', 'smug')


def rgb(h): return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255)


class Pen:
    def __init__(s, c, t=0.0):
        s.c = c; s.tick = int(t * 6)          # "boil": the wobble changes six times a second

    def col(s, h, al=1): s.c.set_source_rgba(*rgb(h), al)

    def _wob(s, pts, amp, seed):
        r = random.Random(seed * 7919 + s.tick % 3)
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / 55))
            nx, ny = (-(y1 - y0) / L, (x1 - x0) / L) if L else (0, 0)
            for i in range(1, n + 1):
                q = i / n; j = r.uniform(-amp, amp) if i < n else r.uniform(-amp, amp) * .4
                out.append((x0 + (x1 - x0) * q + nx * j, y0 + (y1 - y0) * q + ny * j))
        return out

    def shape(s, pts, fill=None, ink=INK, w=8, closed=True, amp=2.6, al=1, seed=None):
        if len(pts) < 2: return
        if seed is None: seed = int(sum(x * 3 + y for x, y in pts[:4])) & 0xffff
        P = list(pts) + ([pts[0]] if closed else [])
        P = s._wob(P, amp, seed); c = s.c
        c.new_path(); c.move_to(*P[0])
        for p in P[1:]: c.line_to(*p)
        if closed: c.close_path()
        if fill:
            s.col(fill, al); c.fill_preserve() if ink else c.fill()
        if ink:
            s.col(ink, al); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
        c.new_path()

    def line(s, pts, ink=INK, w=8, amp=2.6, al=1, seed=None): s.shape(pts, None, ink, w, False, amp, al, seed)

    def rect(s, x, y, wd, h, fill=None, ink=INK, w=8, al=1, amp=2.6):
        s.shape([(x, y), (x + wd, y), (x + wd, y + h), (x, y + h)], fill, ink, w, True, amp, al)

    def oval(s, x, y, rx, ry=None, fill=None, ink=INK, w=8, al=1, rot=0, seed=None):
        ry = rx if ry is None else ry
        n = max(14, min(48, int((rx + ry) / 9)))
        ca, sa = math.cos(rot), math.sin(rot)
        pts = []
        for i in range(n):
            a = 2 * math.pi * i / n; px, py = rx * math.cos(a), ry * math.sin(a)
            pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
        s.shape(pts, fill, ink, w, True, min(2.6, (rx + ry) * .02), al, seed if seed is not None else int(x * 3 + y + rx))

    def width(s, txt, size, bold=True):
        c = s.c; c.select_font_face(FONT, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
        c.set_font_size(size); return c.text_extents(txt)[4]

    def text(s, txt, x, y, size=48, col=INK, al=1, anchor='m', bold=True, maxw=None, halo=None):
        wd = s.width(txt, size, bold)
        if maxw and wd > maxw: size = size * maxw / wd; wd = s.width(txt, size, bold)
        x -= wd / 2 if anchor == 'm' else (wd if anchor == 'r' else 0)
        c = s.c
        if halo:
            c.new_path(); c.move_to(x, y); c.text_path(txt); s.col(halo, al); c.set_line_width(size * .2)
            c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
        s.col(col, al); c.move_to(x, y); c.show_text(txt); c.new_path()
        return size

    def marker(s, x, y, wd, h, col=YEL, al=1, k=1.0):
        """highlighter swipe behind text; (x,y) = centre, k = how far it has been drawn"""
        if k <= 0: return
        x0 = x - wd / 2; x1 = x0 + wd * min(1, k)
        s.shape([(x0, y - h / 2 + 8), (x1, y - h / 2 - 4), (x1 + 6, y + h / 2 - 6), (x0 - 6, y + h / 2 + 4)], col, None, 0, True, 3, al)

    def arrow(s, p, q, col=INK, w=10, head=34, al=1):
        s.line([p, q], col, w, al=al)
        a = math.atan2(q[1] - p[1], q[0] - p[0])
        for d in (2.55, -2.55):
            s.line([q, (q[0] + head * math.cos(a + d), q[1] + head * math.sin(a + d))], col, w, amp=1, al=al)

    def burst(s, x, y, r, fill=YEL, n=12, al=1):
        pts = [(x + (r if i % 2 == 0 else r * .55) * math.cos(i * math.pi / n), y + (r if i % 2 == 0 else r * .55) * math.sin(i * math.pi / n)) for i in range(2 * n)]
        s.shape(pts, fill, INK, max(3, r * .07), True, 2, al)

    # ------------------------------------------------------------ characters
    def _face(s, x, y, r, mood, t, glasses=False):
        blink = (t % 3.3) < .12
        ex, ey = r * .34, y - r * .12
        for sg in (-1, 1):
            cx = x + sg * ex
            if glasses: s.rect(cx - r * .24, ey - r * .19, r * .48, r * .38, 'ffffff', INK, max(3, r * .055), amp=1)
            if blink: s.line([(cx - r * .09, ey), (cx + r * .09, ey)], INK, max(3, r * .06), amp=.6)
            else:
                big = mood == 'shocked'
                if big and not glasses: s.oval(cx, ey, r * .19, r * .22, 'ffffff', INK, max(3, r * .05))
                s.oval(cx + (r * .05 if mood == 'think' else 0), ey - (r * .04 if mood == 'think' else 0), r * (.075 if big else .09), r * (.085 if big else .12), INK, None, 0)
        if glasses: s.line([(x - ex + r * .24, ey), (x + ex - r * .24, ey)], INK, max(3, r * .05), amp=.5)
        w = max(3, r * .065)
        if mood == 'worried':
            for sg in (-1, 1): s.line([(x + sg * r * .52, ey - r * .25), (x + sg * r * .18, ey - r * .42)], INK, w, amp=.8)
        elif mood == 'think':
            s.line([(x + r * .15, ey - r * .42), (x + r * .52, ey - r * .34)], INK, w, amp=.8)
        my = y + r * .42
        if mood == 'happy':
            s.line([(x - r * .34, my - r * .08), (x - r * .12, my + r * .12), (x + r * .12, my + r * .12), (x + r * .34, my - r * .08)], INK, w, amp=.8)
        elif mood == 'worried':
            s.line([(x - r * .32, my + r * .12), (x - r * .1, my - r * .04), (x + r * .1, my + r * .04), (x + r * .32, my - r * .02)], INK, w, amp=.8)
        elif mood == 'shocked':
            s.oval(x, my + r * .06, r * .16, r * .21 + (r * .03 if int(t * 5) % 2 else 0), '7a2a2a', INK, w)
        elif mood == 'think':
            s.line([(x - r * .18, my + r * .06), (x + r * .24, my - r * .02)], INK, w, amp=.6)
        else:
            s.line([(x - r * .26, my + r * .04), (x + r * .06, my + r * .08), (x + r * .32, my - r * .12)], INK, w, amp=.6)
        if mood in ('worried', 'shocked'):
            q = (t * .8) % 1; dx, dy = x + r * .95, y - r * .5 + q * r * .5
            s.shape([(dx, dy - r * .2), (dx + r * .1, dy), (dx, dy + r * .08), (dx - r * .1, dy)], '9fd0f0', INK, max(2, r * .04), True, .6, 1 - q * .6)

    def _arms(s, x, y, hw, k, pose, t, w):
        """shoulders at (x +- hw, y)"""
        wave = math.sin(t * 6) * 8 * k
        P = {'stand':  [(-62, 56), (-76, 116), (62, 56), (76, 116)],
             'point':  [(-55, 58), (-48, 112), (80, -10), (160, -58 + wave / k)],
             'pointl': [(-80, -10), (-160, -58 + wave / k), (55, 58), (48, 112)],
             'shrug':  [(-70, 35), (-118, -20 + wave / k), (70, 35), (118, -20 - wave / k)],
             'cheer':  [(-60, -45), (-95, -125 + wave / k), (60, -45), (95, -125 - wave / k)]}[pose]
        for sg, (ex, ey, hx, hy) in ((-1, (*P[0], *P[1])), (1, (*P[2], *P[3]))):
            sx = x + sg * hw
            s.line([(sx, y), (sx + ex * k, y + ey * k), (sx + hx * k, y + hy * k)], INK, w, amp=1.2, seed=11 + sg)
            s.oval(sx + hx * k, y + hy * k, 11 * k, 11 * k, 'ffffff', INK, w * .7, seed=13 + sg)

    def host(s, x, y, sc=1.0, mood='happy', pose='stand', t=0.0):
        k = sc; w = max(4, 10 * k); bob = math.sin(t * 2.2) * 3 * k
        hip = y - 130 * k; neck = y - 262 * k + bob; r = 86 * k; hy = neck - r + 8 * k
        for sg in (-1, 1):
            s.line([(x, hip), (x + sg * 36 * k, y - 62 * k), (x + sg * 46 * k, y)], INK, w, amp=1, seed=3 + sg)
            s.line([(x + sg * 46 * k, y), (x + sg * 74 * k, y + 2 * k)], INK, w, amp=.5, seed=5 + sg)
        s.shape([(x - 34 * k, neck), (x + 34 * k, neck), (x + 46 * k, hip), (x - 46 * k, hip)], '35507a', INK, w, True, 1.4, 1, 21)
        s.shape([(x - 9 * k, neck + 4 * k), (x + 9 * k, neck + 4 * k), (x + 13 * k, neck + 66 * k), (x, neck + 82 * k), (x - 13 * k, neck + 66 * k)], RED, INK, w * .55, True, .6, 1, 22)
        s._arms(x, neck + 24 * k, 34 * k, k, pose, t, w)
        s.oval(x, hy, r, r * .97, SKIN, INK, w, seed=31)
        s._face(x, hy + 6 * k, r, mood, t, glasses=True)
        top = hy - r * .62                                              # flat cap
        s.shape([(x - r * .92, top), (x - r * .66, top - r * .5), (x + r * .1, top - r * .68), (x + r * .76, top - r * .42),
                 (x + r * .94, top - r * .02), (x + r * 1.3, top + r * .1), (x + r * .3, top + r * .04)], GREEN, INK, w, True, 1.4, 1, 41)

    def penny(s, x, y, sc=1.0, mood='happy', pose='stand', t=0.0):
        k = sc; w = max(4, 10 * k); hopv = abs(math.sin(t * 3)) * 10 * k if mood in ('happy', 'smug') else 0
        r = 122 * k; cy = y - 92 * k - r - hopv
        for sg in (-1, 1):
            s.line([(x + sg * 42 * k, cy + r * .9), (x + sg * 52 * k, y - 22 * k - hopv)], INK, w, amp=1, seed=51 + sg)
            s.shape([(x + sg * 36 * k, y - 36 * k - hopv), (x + sg * 66 * k, y - 36 * k - hopv), (x + sg * 98 * k, y - 12 * k - hopv),
                     (x + sg * 96 * k, y + 4 * k - hopv), (x + sg * 36 * k, y + 4 * k - hopv)], RED, INK, w * .8, True, 1, 1, 53 + sg)
        s._arms(x, cy + 14 * k, r * .93, k, pose, t, w)
        s.oval(x, cy, r, r, COIN, INK, w, seed=61)
        s.oval(x, cy, r * .82, r * .82, None, COIN_D, w * .7, seed=62)
        s.line([(x - r * .66, cy - r * .3), (x - r * .46, cy - r * .56)], 'fff1b8', w * 1.3, amp=.5)
        s._face(x, cy + 4 * k, r * .86, mood, t)

    def who(s, name, x, y, sc=1.0, mood='happy', pose='stand', t=0.0):
        (s.host if name == 'host' else s.penny)(x, y, sc, mood, pose, t)

    # ------------------------------------------------------------ props (x,y = bottom centre, sc=1 about 260 px)
    def prop(s, name, x, y, sc=1.0, t=0.0, label=None):
        k = sc; w = max(4, 8 * k)
        P = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
        if name == 'bank':
            s.shape(P([(-160, -190), (0, -270), (160, -190)]), 'f1ead8', INK, w)
            for i in (-108, -36, 36, 108): s.rect(x + (i - 20) * k, y - 180 * k, 40 * k, 140 * k, 'ffffff', INK, w)
            s.rect(x - 170 * k, y - 40 * k, 340 * k, 40 * k, 'f1ead8', INK, w)
        elif name == 'house':
            s.rect(x - 110 * k, y - 150 * k, 220 * k, 150 * k, 'fff3d6', INK, w)
            s.shape(P([(-140, -145), (0, -265), (140, -145)]), RED, INK, w)
            s.rect(x - 30 * k, y - 90 * k, 60 * k, 90 * k, '9a6a43', INK, w)
        elif name == 'bag':
            s.shape(P([(-40, -190), (40, -190), (120, -70), (100, -5), (-100, -5), (-120, -70)]), 'cfa86b', INK, w)
            s.shape(P([(-40, -190), (-62, -245), (0, -222), (62, -245), (40, -190)]), 'cfa86b', INK, w)
            s.text('$', x, y - 58 * k, 110 * k)
        elif name == 'bills':
            for i in range(6): s.rect(x - 115 * k + (i % 2) * 12 * k, y - (34 + i * 30) * k, 220 * k, 30 * k, '9ed3a0', INK, w * .8)
            s.text('$', x, y - 196 * k, 60 * k)
        elif name == 'debt':
            for i, (dx, dy, a) in enumerate(((-70, -10, -.14), (60, -40, .12), (0, -100, -.04))):
                cx, cy = x + dx * k, y + (dy - 85) * k; ca, sa = math.cos(a), math.sin(a)
                R = lambda px, py: (cx + (px * ca - py * sa) * k, cy + (px * sa + py * ca) * k)
                s.shape([R(-70, -85), R(70, -85), R(70, 85), R(-70, 85)], 'ffffff', INK, w * .8)
                s.text('DEBT', cx, cy - 30 * k, 42 * k, RED)
                for j in range(3): s.line([R(-45, 8 + j * 24), R(45, 8 + j * 24)], INK, w * .5)
        elif name == 'chip':
            for i in (-60, -20, 20, 60):
                for a, b, c_, d in ((i, -240, i, -205), (i, -45, i, -10), (-130, -125 + i, -95, -125 + i), (95, -125 + i, 130, -125 + i)):
                    s.line(P([(a, b), (c_, d)]), INK, w)
            s.rect(x - 95 * k, y - 220 * k, 190 * k, 190 * k, '8fb7e8', INK, w); s.text(label or 'AI', x, y - 98 * k, 84 * k); label = None
        elif name == 'globe':
            s.oval(x, y - 135 * k, 135 * k, 135 * k, '9fd0f0', INK, w)
            s.shape(P([(-95, -190), (-30, -225), (0, -185), (-40, -150), (-20, -100), (-70, -75), (-100, -130)]), '8cc473', INK, w * .7)
            s.shape(P([(30, -170), (95, -185), (115, -125), (70, -90), (55, -40), (25, -100)]), '8cc473', INK, w * .7)
        elif name == 'factory':
            s.shape(P([(-160, 0), (-160, -110), (-80, -160), (-80, -110), (0, -160), (0, -110), (80, -160), (80, 0)]), 'd9d4c7', INK, w)
            s.rect(x + 90 * k, y - 230 * k, 55 * k, 230 * k, 'c9776a', INK, w)
            for i in range(3):
                q = (t * .5 + i / 3) % 1
                s.oval(x + (118 + q * 50) * k, y - (262 + q * 100) * k, (22 + q * 26) * k, (18 + q * 20) * k, 'e8e5dc', INK, w * .6, 1 - q, seed=i)
        elif name == 'ship':
            s.shape(P([(-170, -90), (170, -90), (125, -15), (-130, -15)]), '8a5a48', INK, w)
            for i, col in enumerate((RED, BLUE, YEL, GREEN)): s.rect(x + (-130 + i * 62) * k, y - 150 * k, 58 * k, 60 * k, col, INK, w * .7)
            s.line(P([(-190, -8), (-120, 8), (-40, -8), (40, 8), (120, -8), (190, 6)]), BLUE, w)
        elif name == 'fire':
            f = 1 + .08 * math.sin(t * 11)
            s.shape(P([(-90, -10), (-105, -110 * f), (-55, -80), (-35, -230 * f), (20, -120), (60, -180 * f), (105, -90), (85, -10)]), 'ff8a2a', INK, w)
            s.shape(P([(-45, -12), (-40, -90 * f), (0, -50), (20, -110 * f), (50, -12)]), YEL, None, 0)
        elif name == 'oil':
            s.rect(x - 90 * k, y - 220 * k, 180 * k, 220 * k, '4a5568', INK, w)
            for dy in (-160, -70): s.line(P([(-95, dy), (95, dy)]), INK, w)
            s.shape(P([(0, -150), (35, -100), (0, -75), (-35, -100)]), YEL, INK, w * .6)
        elif name == 'gold':
            for bx, by in ((-90, 0), (90, 0), (0, -75)):
                s.shape(P([(bx - 85, by), (bx - 55, by - 70), (bx + 55, by - 70), (bx + 85, by)]), COIN, INK, w)
        if label:
            sz = max(30, 46 * k); wd = s.width(label, sz)
            s.rect(x - wd / 2 - 18, y + 62 * k - sz, wd + 36, sz * 1.38, 'ffffff', INK, 6)      # sign, so no line runs through it
            s.text(label, x, y + 62 * k, sz, INK)


def paper(c, wd, ht, seed=5):
    """cream paper with faint grain (draw once, then copy)"""
    c.set_source_rgb(*rgb(PAPER)); c.rectangle(0, 0, wd, ht); c.fill()
    r = random.Random(seed)
    for _ in range(wd * ht // 1400):
        c.set_source_rgba(.45, .38, .25, r.uniform(.04, .13)); c.arc(r.uniform(0, wd), r.uniform(0, ht), r.uniform(.7, 2), 0, 2 * math.pi); c.fill()
