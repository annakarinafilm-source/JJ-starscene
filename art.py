"""표지와 단계 그림. 크레용으로 그린 것처럼 보이도록 선과 색을 거칠게 한다. 모두 이 코드가 직접 그린다."""
import base64
import math
import random
from functools import lru_cache

import ink

K, G, L, W = "#38383a", "#8d8f92", "#d4d5d7", "#ffffff"  # 먹, 회색, 연회색, 흰색
Y, B, R, WOOD, CORN = "#fdd835", "#1e88e5", "#ec4a45", "#f2b660", "#fbeea6"


class Crayon:
    def __init__(self, w, h, seed=3, lw=8):
        self.w, self.h, self.r, self.o, self.lw, self.n = w, h, random.Random(seed), [], lw, 0

    def _p(self, pts, k=1.1):
        """손떨림을 준 경로"""
        out, a, b = [], 0, 0
        for p, q in zip(pts, pts[1:]):
            m = max(1, int(math.dist(p, q) / 14))
            for i in range(m):
                a, b = a * .6 + self.r.uniform(-k, k) * .6, b * .6 + self.r.uniform(-k, k) * .6
                out.append((p[0] + (q[0] - p[0]) * i / m + a, p[1] + (q[1] - p[1]) * i / m + b))
        out.append(pts[-1])
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in out)

    def line(self, pts, w=None, c=K, smooth=False):
        self.o.append(f'<path d="{self._p(ink.curve(pts) if smooth else pts)}" stroke="{c}" stroke-width="{w or self.lw}"/>')

    def shape(self, pts, fill=W, w=None, smooth=False, scrub=True, c=K):
        p = ink.curve(pts, True) if smooth else list(pts) + [pts[0]]
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z"
        self.o.append(f'<path d="{d}" fill="{fill}" stroke="none"/>')
        if scrub and fill not in (W, "none"):  # 비스듬히 문질러 칠한 자국
            self.n += 1
            xs, ys = [q[0] for q in p], [q[1] for q in p]
            hh, s, x = max(ys) - min(ys), "", min(xs) - (max(ys) - min(ys)) * .8
            while x < max(xs):
                s += f"M{x:.0f} {max(ys):.0f}L{x + hh * .8 + self.r.uniform(-5, 5):.0f} {min(ys):.0f}"
                x += self.r.uniform(7, 15)
            self.o.append(f'<clipPath id="c{self.n}"><path d="{d}"/></clipPath><path clip-path="url(#c{self.n})" d="{s}" stroke="#fff" stroke-width="2.2" opacity=".42"/>')
        if w != 0:
            self.o.append(f'<path d="{self._p(p)}Z" stroke="{c}" stroke-width="{w or self.lw}"/>')

    def oval(self, x, y, rx, ry=None, tilt=0, **k):
        ry, t = ry or rx, math.radians(tilt)
        n = max(12, int(rx + ry) // 6)
        self.shape([(x + rx * math.cos(a) * math.cos(t) - ry * math.sin(a) * math.sin(t), y + rx * math.cos(a) * math.sin(t) + ry * math.sin(a) * math.cos(t))
                    for a in (i * math.tau / n for i in range(n))], smooth=True, **k)

    def star(self, x, y, s, fill=B, tilt=8, w=0):
        self.shape([(x + (s if i % 2 == 0 else s * .5) * math.sin(math.radians(i * 36 + tilt)), y - (s if i % 2 == 0 else s * .5) * math.cos(math.radians(i * 36 + tilt))) for i in range(10)], fill, w)

    def rays(self, *segs, c=Y, w=11):
        for x1, y1, x2, y2 in segs:
            self.line([(x1, y1), (x2, y2)], w, c)

    def text(self, x, y, s, size, c=K, tilt=0):
        self.o.append(f'<text x="{x}" y="{y}" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="{size}" fill="{c}" text-anchor="middle" transform="rotate({tilt} {x} {y})">{s}</text>')

    def film(self, top, bottom, frames, lw=6):
        """위아래 곡선 사이에 필름을 그린다."""
        a, b = ink.curve(top, step=4), ink.curve(bottom, step=4)
        at = lambda c, t: c[min(len(c) - 1, int(t * (len(c) - 1)))]
        mix = lambda t, v: tuple(at(a, t)[k] * (1 - v) + at(b, t)[k] * v for k in (0, 1))
        self.shape(a + b[::-1], K, lw, scrub=False)
        for i in range(frames):
            t0, t1 = (i + .06) / frames, (i + .94) / frames
            q = [t0 + (t1 - t0) * j / 5 for j in range(6)]
            self.shape([mix(t, .2) for t in q] + [mix(t, .8) for t in q[::-1]], "#f6f6f6", 0, scrub=False)
            for j in range(4):
                u, v = (i + .06 + j * .25) / frames, (i + .2 + j * .25) / frames
                for r1, r2 in ((.055, .135), (.865, .945)):
                    self.shape([mix(u, r1), mix(v, r1), mix(v, r2), mix(u, r2)], W, 0)

    def svg(self):
        f = ('<filter id="z" x="-4%" y="-4%" width="108%" height="108%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".42 .5" numOctaves="3" seed="8" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
             '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -6.5 4.95" result="g"/><feComposite in="d" in2="g" operator="in"/></filter>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">{f}'
                f'<g filter="url(#z)" fill="none" stroke-linecap="round" stroke-linejoin="round">{"".join(self.o)}</g></svg>')


def uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ── 표지 소품 ──
def logo(d):
    """JJ 스타#씬 손글씨. #은 시나리오의 장면 번호(S#)를 뜻한다."""
    d.star(452, 84, 74, B, 6, 11)
    d.rays((46, 86, 72, 118), (98, 56, 114, 92), (28, 146, 58, 156), c=B); d.rays((590, 96, 612, 54), (628, 104, 652, 82))
    for x, y, k in ((62, 128, 1.0), (172, 150, .82)):
        P = lambda *a: [(x + u * k, y + v * k) for u, v in a]
        bar, stem = P((44, 14), (128, 4)), ink.curve(P((94, 12), (98, 80), (92, 142), (62, 172), (26, 162), (10, 130)))
        for w, c in ((54 * k, K), (32 * k, Y)):
            d.line(bar, w, c); d.line(stem, w, c)
    # 스타
    for q in ([(352, 176), (334, 214), (308, 236)], [(346, 206), (382, 232)], [(312, 272), (390, 262)],
              [(410, 180), (456, 176)], [(412, 182), (414, 254), (462, 248)], [(414, 218), (454, 213)], [(488, 160), (492, 268)], [(492, 212), (516, 209)]):
        d.line(q, 21, B)
    for q in ([(552, 166), (546, 262)], [(584, 162), (578, 258)], [(530, 196), (606, 188)], [(528, 234), (602, 226)]):
        d.line(q, 14, Y)
    # 씬
    for q in ([(642, 148), (634, 178), (614, 200)], [(636, 172), (652, 192)], [(676, 142), (668, 176), (650, 198)], [(670, 168), (690, 188)], [(714, 122), (718, 208)], [(642, 216), (644, 252), (720, 242)]):
        d.line(q, 15, K)
    d.film([(118, 388), (250, 318), (420, 300), (590, 306), (690, 278), (744, 232)], [(118, 390), (270, 356), (420, 390), (580, 402), (690, 380), (738, 318)], 9)


def camera(d):
    for x, r in ((106, 62), (230, 62)):
        d.oval(x, 78 if x < 200 else 66, r, fill=G)
        for i in range(5):
            t = math.radians(i * 72 - 20)
            d.oval(x + 34 * math.cos(t), (78 if x < 200 else 66) + 34 * math.sin(t), 11, fill=K, w=0)
    d.shape([(78, 146), (236, 124), (252, 232), (94, 252)], K)
    d.shape([(74, 178), (48, 174), (54, 220), (82, 214)], K); d.shape([(240, 156), (270, 150), (276, 196), (248, 200)], G)
    d.shape([(272, 158), (318, 112), (330, 224), (278, 192)], K)
    d.shape([(140, 246), (216, 236), (218, 262), (144, 268)], G)
    for a, b in (((160, 268), (88, 462)), ((182, 268), (190, 456)), ((204, 262), (292, 444))):
        d.line([a, b], 22); d.line([a, b], 8, G)
    d.star(166, 188, 30, B); d.rays((334, 70, 372, 28), (348, 92, 396, 70), (356, 120, 400, 122))


def chair(d):
    for a, b in (((62, 318), (232, 196)), ((238, 316), (70, 196))):
        d.line([a, b], 24); d.line([a, b], 11, WOOD)
    for x in (66, 238):
        d.line([(x, 24), (x, 200)], 24); d.line([(x, 24), (x, 200)], 11, WOOD)
    d.shape([(52, 38), (252, 34), (254, 128), (54, 132)], K); d.text(152, 96, "DIRECTOR", 31, W, -1)
    d.shape([(38, 188), (262, 184), (276, 214), (26, 218)], K)
    for x in (14, 216):
        d.shape([(x, 142), (x + 76, 138), (x + 76, 158), (x, 162)], WOOD, 7)


def slate(d):
    d.shape([(30, 126), (240, 74), (276, 222), (66, 274)], K)
    d.shape([(30, 126), (240, 74), (250, 112), (40, 164)], W)
    for i in range(4):
        x, y = 62 + i * 50, 118 - i * 12.4
        d.shape([(x, y), (x + 24, y - 6), (x + 18, y + 33), (x - 6, y + 39)], K, 0)
    d.shape([(22, 96), (214, 14), (228, 46), (36, 128)], W)
    for i in range(4):
        x, y = 50 + i * 46, 84 - i * 19.6
        d.shape([(x, y), (x + 22, y - 9), (x + 34, y + 22), (x + 12, y + 32)], K, 0)
    d.shape([(16, 98), (50, 82), (66, 132), (32, 140)], K, 6)
    for a, b in (((66, 190), (244, 146)), ((76, 228), (254, 184))):
        d.line([a, b], 5, W)
    d.line([(136, 176), (145, 208)], 5, W); d.line([(186, 162), (195, 196)], 5, W)
    d.rays((236, 14, 250, -14), (256, 34, 282, 10), (262, 58, 292, 50), w=9)


def reel(d):
    d.film([(196, 112), (246, 150), (290, 190), (372, 176)], [(170, 176), (226, 210), (276, 264), (386, 234)], 5)
    d.oval(112, 112, 102, fill=L)
    for i in range(5):
        t = math.radians(i * 72 - 100); d.oval(112 + 58 * math.cos(t), 112 + 58 * math.sin(t), 21, fill=K, w=4)
    d.oval(112, 112, 13, fill=G, w=5); d.rays((236, 40, 254, 10), (250, 66, 290, 44), (256, 88, 290, 92))


def popcorn(d):
    for x, y, r in ((62, 72, 30), (100, 46, 32), (144, 40, 34), (182, 64, 30), (80, 92, 30), (122, 82, 34), (166, 92, 30)):
        d.oval(x, y, r, r * .86, fill=CORN, w=7)
    for x, y in ((112, 82), (150, 72), (84, 78)):
        d.line([(x - 9, y + 5), (x, y - 5), (x + 9, y + 3)], 5, K, True)
    d.shape([(28, 112), (212, 92), (218, 270), (92, 292)], W)
    for a, b, c, e in ((28, 58, 92, 110), (90, 120, 134, 152), (152, 182, 176, 194)):
        ya = lambda x: 112 - (x - 28) * .109
        yb = lambda x: 292 - (x - 92) * .175
        d.shape([(a, ya(a)), (b, ya(b)), (e, yb(e)), (c, yb(c))], R, 0)
    d.shape([(28, 112), (212, 92), (218, 270), (92, 292)], "none")
    d.shape([(84, 152), (120, 136), (178, 134), (196, 168), (190, 224), (120, 240), (94, 208)], W, 0, True)
    d.text(140, 180, "POP", 34, tilt=-6); d.text(146, 216, "CORN", 32, tilt=-6)
    for x, y in ((250, 62), (262, 128), (258, 232)):
        for u, v in ((-9, -5), (9, -5), (0, 9)):
            d.oval(x + u, y + v, 12, fill=CORN, w=5)


def glasses(d):
    d.line([(46, 76), (120, 22), (140, 52)], 20, K, True); d.line([(224, 126), (290, 66), (316, 92)], 20, K, True)
    d.shape([(16, 70), (236, 118), (222, 188), (142, 168), (122, 132), (102, 158), (12, 136)], W)
    d.shape([(38, 92), (104, 106), (98, 144), (32, 130)], B, 6); d.shape([(144, 116), (212, 130), (204, 172), (138, 158)], R, 6)


def megaphone(d):
    d.line([(88, 176), (104, 212), (138, 206), (140, 170)], 17, K, True)
    d.shape([(52, 116), (156, 16), (216, 148), (76, 172)], W); d.oval(188, 82, 30, 78, tilt=-24, fill=L); d.oval(180, 88, 10, 26, tilt=-24, fill=G, w=5)
    d.shape([(8, 130), (54, 112), (78, 174), (32, 190)], K); d.star(116, 116, 30, B)
    d.rays((232, 24, 252, -4), (246, 48, 290, 22), (250, 82, 292, 86))


def ticket(d):
    d.shape([(14, 72), (178, 14), (186, 34), (202, 34), (206, 52), (222, 56), (222, 74), (234, 82), (240, 104), (62, 172), (56, 152), (40, 148), (42, 130), (26, 124), (30, 104), (16, 96)], Y)
    d.line([(48, 82), (180, 36)], 4); d.line([(176, 40), (204, 112)], 4)
    d.text(120, 100, "TICKET", 33, tilt=-19); d.star(132, 124, 15, B)


def trophy(d):
    """별을 받쳐 든 트로피 (특정 영화상의 모양을 쓰지 않는다)"""
    d.star(100, 76, 66, Y, 0, 9)
    d.shape([(82, 126), (118, 126), (112, 196), (128, 222), (72, 222), (88, 196)], Y)
    d.shape([(62, 222), (138, 222), (142, 266), (58, 266)], K); d.shape([(32, 266), (168, 266), (174, 300), (26, 300)], G)
    d.star(100, 244, 14, B)
    for x, y, c in ((16, 108, B), (186, 100, B), (22, 190, Y), (178, 184, Y)):
        d.shape([(x, y - 17), (x + 5, y - 5), (x + 16, y), (x + 5, y + 5), (x, y + 17), (x - 5, y + 5), (x - 16, y), (x - 5, y - 5)], c, 0)


def strip(d):
    d.film([(16, 116), (160, 62), (320, 26), (464, 18)], [(46, 258), (180, 204), (340, 170), (496, 164)], 4, 7)


def tv(d):
    d.line([(118, 78), (58, 16)], 9); d.line([(122, 78), (182, 10)], 9); d.oval(56, 14, 8, fill=K, w=4); d.oval(184, 9, 8, fill=K, w=4)
    d.line([(64, 250), (52, 278)], 13); d.line([(202, 238), (216, 262)], 13)
    d.shape([(18, 94), (228, 72), (248, 226), (40, 254)], G, 11, True); d.shape([(48, 112), (206, 94), (220, 208), (64, 228)], "#eef0f2", 8, True)
    d.shape([(112, 126), (164, 156), (118, 196)], K, 6)


def soda(d):
    d.line([(86, 76), (102, 22), (146, 10)], 22); d.line([(86, 76), (102, 22), (146, 10)], 11, W); d.line([(94, 50), (99, 34)], 9, R)
    d.shape([(24, 88), (148, 88), (130, 264), (44, 264)], W, 0)
    for a, b, c, e in ((26, 46, 45, 58), (66, 86, 74, 86), (106, 126, 102, 114)):
        d.shape([(a, 90), (b, 90), (e, 262), (c, 262)], R, 0)
    d.shape([(24, 88), (148, 88), (130, 264), (44, 264)], "none"); d.oval(86, 84, 72, 19, fill=L)


def canister(d):
    d.film([(108, 96), (166, 108), (208, 156), (252, 178)], [(108, 180), (150, 190), (194, 238), (242, 256)], 4)
    d.shape([(46, 14), (90, 14), (90, 46), (46, 46)], G); d.shape([(14, 50), (122, 50), (116, 214), (20, 214)], K); d.oval(68, 48, 56, 15, fill=G); d.star(68, 136, 34, B)


# 표지에서의 자리: 이름, 그림 크기, (왼쪽 %, 위 %, 너비 %), 휴대폰에서도 보일지
COVER = [("logo", (770, 420), (3, 3, 46), 1), ("camera", (410, 480), (49, 3, 17.5), 1), ("chair", (300, 340), (66.5, 9, 15.5), 1), ("slate", (300, 290), (83.5, 6, 15), 1),
         ("reel", (400, 280), (3.5, 41, 23.5), 0), ("popcorn", (290, 304), (27, 40.5, 15), 1), ("glasses", (336, 206), (46, 46, 18), 1), ("megaphone", (300, 226), (66, 45, 16), 1), ("ticket", (252, 186), (85, 47, 13), 1),
         ("trophy", (204, 312), (4, 69.5, 10.5), 1), ("strip", (510, 270), (16.5, 70, 30), 0), ("tv", (264, 288), (50, 69, 15), 1), ("soda", (170, 278), (71, 68, 9.2), 0), ("canister", (264, 270), (82, 71, 15), 0)]


@lru_cache
def item(name):
    size = next(c[1] for c in COVER if c[0] == name)
    d = Crayon(*size, seed=len(name) * 5)
    globals()[name](d)
    return d.svg()


@lru_cache
def cover():
    """표지 HTML. 넓은 화면은 흩어 놓고, 휴대폰에서는 칸에 맞춰 줄을 세운다."""
    out = "".join(f'<img class="{n}{"" if m else " wide"}" alt="{"JJ 스타씬" if n == "logo" else ""}" src="{uri(item(n))}" style="left:{x}%;top:{y}%;width:{w}%">' for n, _, (x, y, w), m in COVER)
    d = Crayon(1500, 960, 21)
    for x, y, s in ((725, 372, 25), (1258, 64, 34), (672, 890, 30), (1452, 640, 28)):
        d.star(x, y, s, B, x % 20)
    d.rays((985, 700, 1005, 668), (1008, 712, 1032, 696)); d.rays((1452, 420, 1460, 392), (1474, 428, 1490, 410), c=B, w=9)
    return f'<div class="cover"><img class="bits wide" alt="" src="{uri(d.svg())}">{out}</div>'


# ── 단계 그림 ──
def _story(d):
    d.shape([(38, 40), (148, 26), (164, 146), (54, 160)], W)
    for i in range(4):
        d.line([(62, 70 + i * 21), (138 - i % 2 * 24, 61 + i * 21)], 4, B)
    for i in range(6):
        d.line([(50 + i * 18, 48 - i * 2.3), (47 + i * 18, 26 - i * 2.3)], 5)
    d.shape([(118, 128), (192, 36), (214, 54), (140, 146)], Y, 6); d.shape([(118, 128), (140, 146), (108, 156)], WOOD, 6); d.shape([(182, 48), (192, 36), (214, 54), (204, 66)], R, 6)


def _script(d):
    d.shape([(72, 12), (170, 12), (168, 86), (74, 86)], W, 7); d.line([(100, 32), (142, 32)], 5, B)
    for i in range(3):
        d.line([(88 + (i == 1) * 18, 48 + i * 12), (154 - (i == 1) * 18, 48 + i * 12)], 3.5)
    d.shape([(58, 88), (184, 88), (208, 156), (34, 156)], B, 7); d.shape([(42, 74), (200, 74), (200, 94), (42, 94)], G, 7)
    for j in range(3):
        for i in range(6 + j):
            d.oval(120 + (i - (5 + j) / 2) * 18, 108 + j * 17, 5.4, fill=W if (i + j) % 5 else Y, w=0)


def _board(d):
    for i, (x, y) in enumerate([(14, 16), (128, 12), (20, 94), (134, 90)]):
        d.shape([(x, y), (x + 96, y), (x + 96, y + 62), (x, y + 62)], [W, B, W, Y][i], 7)
        if i == 0:
            d.oval(x + 48, y + 24, 12, fill=WOOD, w=4); d.shape([(x + 24, y + 60), (x + 34, y + 40), (x + 62, y + 40), (x + 72, y + 60)], R, 4)
        elif i == 1:
            d.shape([(x + 6, y + 58), (x + 38, y + 24), (x + 60, y + 44), (x + 74, y + 32), (x + 90, y + 58)], W, 4); d.oval(x + 74, y + 17, 8, fill=Y, w=0)
        elif i == 2:
            d.oval(x + 48, y + 31, 30, 18, fill=W, w=5); d.oval(x + 48, y + 31, 12, fill=K, w=0)
        else:
            d.line([(x + 18, y + 31), (x + 70, y + 31)], 9); d.line([(x + 54, y + 15), (x + 74, y + 31), (x + 54, y + 47)], 9)


ICONS = {"이야기": _story, "시나리오": _script, "콘티": _board}
SAME = {"영상 프롬프트": "camera", "저장·출력": "canister", "창작 기록": "slate", "수업 모아보기": "megaphone"}


@lru_cache
def icon(name):
    if name in SAME:
        return item(SAME[name])
    d = Crayon(240, 172, len(name) * 7, 7)
    ICONS[name](d)
    return d.svg()
