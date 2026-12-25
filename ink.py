"""붓펜 선: 굵기가 변하고 끝이 가늘어지는 손그림 선을 만든다. 첫 화면 그림과 콘티가 함께 쓴다."""
import math
import random


def curve(pts, closed=False, step=9):
    """점들을 지나는 부드러운 곡선(Catmull-Rom)"""
    n = len(pts)
    if n < 3:
        return list(pts)
    out = []
    for i in range(n if closed else n - 1):
        p = [pts[(i + d) % n] if closed else pts[max(0, min(n - 1, i + d))] for d in (-1, 0, 1, 2)]
        m = max(2, int(math.dist(p[1], p[2]) / step))
        for j in range(m):
            t = j / m
            out.append(tuple(.5 * (2 * p[1][k] + (p[2][k] - p[0][k]) * t + (2 * p[0][k] - 5 * p[1][k] + 4 * p[2][k] - p[3][k]) * t * t
                                   + (3 * p[1][k] - p[0][k] - 3 * p[2][k] + p[3][k]) * t ** 3) for k in (0, 1)))
    out.append(out[0] if closed else pts[-1])
    return out


def ribbon(pts, w, r, wobble=1.0, taper=True):
    """중심선을 폭이 있는 다각형으로 바꾼다."""
    fine = []
    for a, b in zip(pts, pts[1:]):
        m = max(1, int(math.dist(a, b) / 8))
        fine += [(a[0] + (b[0] - a[0]) * i / m, a[1] + (b[1] - a[1]) * i / m) for i in range(m)]
    fine.append(pts[-1])
    n = len(fine)
    if n < 2:
        return []
    f1, f2, f3 = (r.uniform(0, math.tau) for _ in range(3))
    L, R = [], []
    for i, (x, y) in enumerate(fine):
        a, b = fine[max(0, i - 1)], fine[min(n - 1, i + 1)]
        d = math.dist(a, b) or 1
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        off = wobble * (math.sin(i / 7 + f1) * .6 + math.sin(i / 2.9 + f2) * .25)
        hw = w / 2 * (1 + .2 * math.sin(i / 5.2 + f3) + r.uniform(-.07, .07))
        if taper:
            hw *= .5 + .5 * min(1, (min(i, n - 1 - i) + .6) / 3.5)
        L.append((x + nx * (off + hw), y + ny * (off + hw)))
        R.append((x + nx * (off - hw), y + ny * (off - hw)))
    return L + R[::-1]


def inside(x, y, poly):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def specks(poly, r, gap=34):
    """먹칠 안에 남는 흰 점"""
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    n = int((max(xs) - min(xs)) * (max(ys) - min(ys)) / gap ** 2 * 2.6)
    out = []
    for _ in range(min(n, 320)):
        x, y = r.uniform(min(xs), max(xs)), r.uniform(min(ys), max(ys))
        if inside(x, y, poly):
            out.append((x, y, r.uniform(.7, 2.3), r.uniform(.6, 1.5)))
    return out
