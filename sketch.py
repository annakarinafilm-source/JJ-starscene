"""콘티 자동 스케치: 샷 크기·앵글·카메라 움직임 값을 받아 연필 콘티 한 컷을 그린다.
이미지 생성 AI를 쓰지 않으므로 무료이고, 하루 사용량도 줄지 않는다."""
import io
import math
import random
from pathlib import Path

import ink
from PIL import Image, ImageDraw, ImageFont

SIZES = ["익스트림 롱샷", "롱샷", "풀샷", "미디엄샷", "웨이스트샷", "바스트샷", "클로즈업", "익스트림 클로즈업", "인서트샷"]
LEVEL = {"익스트림 롱샷": 0, "롱샷": 1, "풀샷": 2, "미디엄샷": 3, "웨이스트샷": 3, "바스트샷": 4, "클로즈업": 5, "익스트림 클로즈업": 6, "인서트샷": 5}
ANGLES = ["아이레벨", "하이앵글", "로우앵글", "버즈아이", "오버숄더", "시점샷", "더치앵글"]
MOVES = ["고정", "팬", "틸트", "줌인", "줌아웃", "달리", "트래킹", "핸드헬드"]
PLACES = ["실내", "사무실", "주방", "화장실", "교실", "복도", "강당", "운동장", "거리", "자연", "단색 배경"]
AGES = ["어른", "어린이"]
MOODS = ["무표정", "웃음", "놀람", "눈물", "눈 감음"]
HAIRS = ["짧은 머리", "단발", "긴 머리"]
GEARS = ["없음", "헤드셋", "통화 중"]
POSES = ["서 있음", "앉음", "뒷모습"]
EFFECTS = ["없음", "젤리 바닥", "반짝임", "그늘"]
TIMES = ["낮", "밤"]
POSITIONS = ["왼쪽", "가운데", "오른쪽"]
OBJECTS = ["없음", "휴대폰", "책·편지", "사진", "문", "컵", "카메라", "공", "솜사탕", "고민통", "버스", "풍선 버스", "모니터", "노트", "지운 노트", "커피메이커", "기타 소품"]

W, H, S = 960, 540, 2
CANDY = ["#f5b3c6", "#f8df8b", "#b5e2cf", "#a9d3ee"]
BIG = ("고민통", "버스", "풍선 버스")
INK, BLUE, RED = "#17191b", "#8fb3cf", "#d8392b"
FONT = Path(__file__).with_name("NanumGothicBold.ttf")


def _font(px):
    try:
        return ImageFont.truetype(str(FONT), int(px * S))
    except OSError:
        return ImageFont.load_default()


def tone(c):
    """회색 계열은 먹선 그림에 맞는 다섯 단계로 모으고, 젤리 같은 색은 그대로 둔다."""
    if not c or c in (INK, BLUE, RED):
        return c
    q = [int(c[j:j + 2], 16) for j in (1, 3, 5)]
    if max(q) - min(q) > 28:
        return c
    v = sum(q) / 765
    return "#fbfbf8" if v > .93 else "#e3e3dd" if v > .82 else "#c8c9c3" if v > .64 else "#9a9c97" if v > .42 else INK


class Pen:
    """좌표를 S배로 키워 붓펜 선으로 그린 뒤 줄여서 부드럽게 만든다."""

    def __init__(self, paper):
        self.im = Image.new("RGB", (W * S, H * S), tone(paper))
        self.d = ImageDraw.Draw(self.im)
        self.r = random.Random(7)

    def pts(self, p):
        return [(x * S, y * S) for x, y in p]

    def line(self, p, c=INK, w=3, taper=True):
        q = ink.ribbon(list(p), w * 1.25, self.r, 1.0, taper)
        if len(q) > 2:
            self.d.polygon(self.pts(q), fill=tone(c))

    def poly(self, p, fill, c=INK, w=3, smooth=False, speck=False):
        q = ink.curve(p, True) if smooth else list(p) + [p[0]]
        if fill:
            self.d.polygon(self.pts(q), fill=tone(fill))
        if speck:
            for x, y, a, b in ink.specks([(max(-9, min(W + 9, u)), max(-9, min(H + 9, v))) for u, v in q], self.r, 40):
                self.d.ellipse([(x - a) * S, (y - b) * S, (x + a) * S, (y + b) * S], fill="#fbfbf8")
        if c:
            if smooth:
                self.line(q, c, w)
            else:
                for u, v in zip(q, q[1:]):
                    self.line([u, v], c, w, False)

    def oval(self, x, y, rx, ry, fill=None, c=INK, w=3):
        if fill:
            self.d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=tone(fill))
        if c and w:
            self.arc(x, y, rx, ry, 0, 366, c, w)

    def arc(self, x, y, rx, ry, a, b, c=INK, w=3):
        if b < a:
            b += 360
        n = max(8, int((rx + ry) * (b - a) / 360 / 3))
        self.line([(x + rx * math.cos(math.radians(a + (b - a) * j / n)), y + ry * math.sin(math.radians(a + (b - a) * j / n))) for j in range(n + 1)], c, w)

    def arrow(self, a, b, c=RED, w=7):
        self.line([a, b], c, w)
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        self.poly([(b[0] + 12 * math.cos(t), b[1] + 12 * math.sin(t)),
                   (b[0] - 20 * math.cos(t - .6), b[1] - 20 * math.sin(t - .6)),
                   (b[0] - 20 * math.cos(t + .6), b[1] - 20 * math.sin(t + .6))], c, None)

    def text(self, x, y, s, px, c=INK, anchor="mm"):
        self.d.text((x * S, y * S), s, font=_font(px), fill=c, anchor=anchor)


def _background(p, place, night, hz, staff=0):
    wall = "#aab6c5" if night else "#fafaf6"
    floor = "#8c9aac" if night else "#e6ecf0"
    p.poly([(0, hz), (W, hz), (W, H), (0, H)], floor, None)
    if place == "단색 배경":
        p.line([(0, hz), (W, hz)], BLUE, 2)
        return
    if place == "실내":
        p.line([(0, hz), (W, hz)], INK, 3)
        for x in range(-6, 7):
            p.line([(W / 2 + x * 85, hz), (W / 2 + x * 260, H)], BLUE, 2)
        t = hz - 230
        p.poly([(90, t), (290, t), (290, t + 150), (90, t + 150)], "#54657c" if night else "#d5e8f5", INK, 4)
        p.line([(190, t), (190, t + 150)], INK, 3)
        p.line([(90, t + 75), (290, t + 75)], INK, 3)
        if night:
            p.oval(245, t + 35, 14, 14, "#f6f3df", None)
        p.poly([(735, hz - 250), (855, hz - 250), (855, hz), (735, hz)], wall, INK, 4)
        p.oval(752, hz - 115, 6, 6, INK, None)
        return
    glass = "#54657c" if night else "#dfe8ee"
    if place == "사무실":
        p.poly([(0, 0), (W, 0), (W, hz), (0, hz)], "#e3e3dd", None)
        p.poly([(0, 0), (W, 0), (700, max(20, hz - 215)), (260, max(20, hz - 215))], "#b4bdc4", INK, 2)
        cy = max(20, hz - 215)
        for f, w in ((.12, 1), (.45, .78), (.74, .6)):  # 형광등
            y = cy * f
            for sx in (-1, 1):
                a, b = 480 + sx * (250 - 110 * f), 95 * w
                p.poly([(a - b, y), (a + b, y), (a + b * .95, y + 13 * w), (a - b * .95, y + 13 * w)], "#ffffff", INK, 2)
        for wx in (300, 500):  # 커튼 친 창
            p.poly([(wx, cy + 28), (wx + 160, cy + 28), (wx + 160, hz - 45), (wx, hz - 45)], "#98a3ac", INK, 3)
            for q in range(wx + 14, wx + 160, 18):
                p.line([(q, cy + 30), (q, hz - 47)], "#7d8993", 3)
        rows = [(hz - 12, 42, 120), (hz + 38, 66, 190), (hz + 118, 104, 300)] + ([(H + 30, 170, 470)] if staff else [])
        for k, (yy, h, step) in enumerate(rows):
            if k == 3:
                p.poly([(0, hz + 122), (W, hz + 122), (W, H), (0, H)], "#e3e3dd", None)
            if staff:
                for sx, sf, sh in {0: [(330, 1, "짧은 머리")], 1: [(170, 1, "단발"), (730, -1, "짧은 머리")], 2: [(480, -1, "긴 머리"), (800, 1, "단발")]}.get(k, [])[:staff]:
                    rr = (11, 17, 27)[k]
                    _person(p, sx, yy - h - rr * 1.05, rr, sf, ["#9a9c97", INK, "#fbfbf8"][(sx // 10) % 3], hair=sh, gear="헤드셋", pose="앉음")
            for q in range(-step // 2, W + step, step):
                p.poly([(q, yy - h), (q + step - 12, yy - h), (q + step - 12, yy + 8), (q, yy + 8)], ["#a7b1b9", "#98a3ac", "#8a959f", "#c4cace"][k], INK, 3)
                p.line([(q + 6, yy - h + 7), (q + step - 18, yy - h + 7)], "#c9d0d5", 3)
        return
    if place == "주방":
        p.poly([(0, 0), (W, 0), (W, hz), (0, hz)], "#d9dcdc", None)
        t = max(16, hz - 270)
        p.poly([(330, t), (640, t), (640, hz - 95), (330, hz - 95)], "#f7f9fa", INK, 5)
        p.line([(485, t), (485, hz - 95)], INK, 4)
        for q in range(0, 4):  # 흐린 하늘
            p.arc(400 + q * 60, t + 62 + (q % 2) * 22, 42, 15, 180, 360, "#b7c0c6", 4)
        for a, b in ((0, 250), (720, W)):
            p.poly([(a, 0), (b, 0), (b, hz - 190), (a, hz - 190)], "#aeb6ba", INK, 3)
            p.line([((a + b) / 2, 0), ((a + b) / 2, hz - 190)], INK, 3)
        p.poly([(0, hz - 62), (W, hz - 62), (W, hz - 38), (0, hz - 38)], "#f1f2f1", INK, 3)
        p.poly([(0, hz - 38), (W, hz - 38), (W, hz + 72), (0, hz + 72)], "#a4adb2", INK, 3)
        for q in range(120, W, 180):
            p.line([(q, hz - 38), (q, hz + 72)], INK, 2)
            p.line([(q + 70, hz - 22), (q + 105, hz - 22)], INK, 4)
        p.line([(560, hz - 62), (560, hz - 108), (596, hz - 108), (596, hz - 92)], INK, 7)  # 수도꼭지
        p.poly([(118, hz - 138), (186, hz - 138), (186, hz - 62), (118, hz - 62)], "#59656f", INK, 3)  # 커피메이커
        p.poly([(134, hz - 104), (170, hz - 104), (170, hz - 70), (134, hz - 70)], "#c9d0d5", INK, 2)
        return
    if place == "화장실":
        p.poly([(0, 0), (W, 0), (W, H), (0, H)], "#cdd6d9", None)
        for q in range(0, W, 80):
            p.line([(q, 0), (q, H)], "#b3bfc4", 2)
        for q in range(0, H, 80):
            p.line([(0, q), (W, q)], "#b3bfc4", 2)
        p.poly([(230, 26), (730, 26), (730, H - 95), (230, H - 95)], "#eef2f3", INK, 7)
        for q in (270, 300):
            p.line([(q, 190), (q + 90, 60)], "#ffffff", 6)
        return
    if place == "교실":
        p.line([(0, hz), (W, hz)], INK, 3)
        t = hz - 235
        p.poly([(250, t), (710, t), (710, t + 145), (250, t + 145)], "#5f7f78", INK, 5)
        p.line([(290, t + 45), (420, t + 45)], "#ffffff", 4)
        p.line([(290, t + 78), (375, t + 78)], "#ffffff", 4)
        for x in (45, 775):
            p.poly([(x, t), (x + 140, t), (x + 140, t + 145), (x, t + 145)], glass, INK, 4)
            p.line([(x + 70, t), (x + 70, t + 145)], INK, 3)
        for x in (60, 270, 580, 790):
            p.poly([(x, hz + 22), (x + 110, hz + 22), (x + 122, hz + 48), (x - 12, hz + 48)], wall, INK, 3)
            for q in (x, x + 110):
                p.line([(q, hz + 48), (q, hz + 100)], INK, 4)
        return
    if place == "복도":
        c = (W / 2, hz)
        a, b = (380, 580), (hz - 95, hz + 40)
        p.poly([(0, H), (a[0], b[1]), (a[1], b[1]), (W, H)], floor, INK, 3)
        p.poly([(a[0], b[0]), (a[1], b[0]), (a[1], b[1]), (a[0], b[1])], glass, INK, 3)
        p.line([(0, hz - 330), (a[0], b[0])], INK, 3)
        p.line([(W, hz - 330), (a[1], b[0])], INK, 3)
        top = lambda x: b[0] - 235 * (a[0] - x) / a[0]
        bot = lambda x: b[1] + (H - b[1]) * (a[0] - x) / a[0]
        for x1, x2 in ((25, 125), (170, 245), (285, 335)):
            q = [(x, top(x) + (bot(x) - top(x)) * f) for x, f in ((x1, .22), (x2, .22), (x2, .62), (x1, .62))]
            p.poly(q, glass, INK, 3)
            q = [(W - x, top(x) + (bot(x) - top(x)) * f) for x, f in ((x1, .18), (x2, .18), (x2, 1), (x1, 1))]
            p.poly(q, wall, INK, 3)
        return
    if place == "강당":
        p.line([(0, hz), (W, hz)], INK, 3)
        p.poly([(230, hz - 200), (730, hz - 200), (730, hz - 40), (230, hz - 40)], glass, INK, 4)
        for sx in (-1, 1):
            p.poly([(480 + sx * 250, hz - 200), (480 + sx * 165, hz - 200), (480 + sx * 205, hz - 40), (480 + sx * 250, hz - 40)], wall, INK, 3)
        p.poly([(205, hz - 40), (755, hz - 40), (755, hz), (205, hz)], floor, INK, 4)
        p.oval(W / 2, (hz + H) / 2 + 10, 230, (H - hz) * .3, None, BLUE, 4)
        p.line([(0, (hz + H) / 2 + 10), (W, (hz + H) / 2 + 10)], BLUE, 4)
        return
    if night:
        p.oval(815, max(50, hz - 240), 30, 30, "#f6f3df", None)
    else:
        p.oval(815, max(50, hz - 240), 30, 30, None, BLUE, 3)
    if place == "운동장":
        t = hz - 165
        p.poly([(180, t), (640, t), (640, hz), (180, hz)], wall, INK, 4)
        p.poly([(365, t - 45), (455, t - 45), (455, hz), (365, hz)], floor, INK, 4)
        p.oval(410, t - 10, 20, 20, "#ffffff", INK, 3)
        p.line([(410, t - 22), (410, t - 10), (419, t - 6)], INK, 3)
        for wy in (t + 25, t + 90):
            for wx in (205, 285, 480, 560):
                p.poly([(wx, wy), (wx + 55, wy), (wx + 55, wy + 38), (wx, wy + 38)], glass, INK, 3)
        p.line([(0, hz), (W, hz)], INK, 3)
        p.line([(735, hz + 45), (735, hz - 40), (905, hz - 40), (905, hz + 45)], INK, 7)
        for g in range(755, 905, 25):
            p.line([(g, hz - 36), (g, hz + 40)], BLUE, 2)
        p.arc(W * .4, H + 40, 380, 130, 180, 360, "#ffffff" if night else BLUE, 4)
    elif place == "거리":
        for i, (x, w, h) in enumerate([(0, 130, 250), (130, 95, 180), (225, 85, 120), (640, 90, 130),
                                       (730, 95, 175), (825, 135, 240)]):
            p.poly([(x, hz - h), (x + w, hz - h), (x + w, hz), (x, hz)], wall if i % 2 else floor, INK, 3)
            for wy in range(int(hz - h + 25), int(hz - 30), 45):
                for wx in range(x + 18, x + w - 22, 38):
                    p.poly([(wx, wy), (wx + 17, wy), (wx + 17, wy + 22), (wx, wy + 22)],
                           "#f6f3df" if night and (wx + wy) % 3 else floor, BLUE, 2)
        p.line([(0, hz), (W, hz)], INK, 3)
        p.line([(440, hz), (190, H)], INK, 3)
        p.line([(520, hz), (770, H)], INK, 3)
        for a, b in [(.08, .22), (.36, .54), (.72, .98)]:
            p.line([(W / 2, hz + (H - hz) * a), (W / 2, hz + (H - hz) * b)], BLUE, 4)
    else:
        p.poly([(0, hz)] + [(x, hz - 65 - 45 * math.sin(x / 130)) for x in range(0, W + 20, 20)] + [(W, hz)],
               "#97a6b8" if night else "#dce8ee", INK, 3)
        p.line([(0, hz), (W, hz)], INK, 3)
        for x, k in [(140, 1.0), (850, .75)]:
            p.poly([(x - 9 * k, hz + 20), (x - 6 * k, hz - 90 * k), (x + 6 * k, hz - 90 * k), (x + 9 * k, hz + 20)],
                   wall, INK, 3)
            p.oval(x, hz - 140 * k, 62 * k, 72 * k, floor, INK, 3)
        for x in range(40, W, 95):
            y = hz + 40 + (x * 7) % 90
            p.line([(x, y), (x + 6, y - 14), (x + 12, y)], BLUE, 2)


def _person(p, x, y, r, face, wear, child=False, mood="무표정", hair="짧은 머리", gear="없음", pose="서 있음"):
    """먹선 인물. 얼굴은 비워 두고 머리 모양, 자세, 최소한의 표정으로 읽히게 한다.
    기준은 오른쪽을 보는 비스듬한 옆얼굴이며 (x, y)는 머리 중심, r은 머리 크기다."""
    kv, kh = (.66, .8) if child else (1, 1)

    def P(*q):  # 목 아래는 어린이일 때 줄인다
        q = [(a, b - .26 if b > 1.3 else b) for a, b in q]
        return [(x + face * a * (kh if b > 1.3 else 1) * r, y + (b if b <= 1.5 else 1.5 + (b - 1.5) * kv) * r) for a, b in q]
    far, back = r <= 40, pose == "뒷모습"
    w = max(2.2, min(8, r / 13))
    dark = wear == INK
    seam = "#fbfbf8" if dark else INK
    low = 7 if far else max(7, (H + 40 - y) / r / kv + 2)
    long, bob = hair == "긴 머리", hair == "단발"
    hairfill = dict(fill=INK, c=INK, w=w * .6, smooth=True)

    if far and pose != "앉음":  # 다리와 신발
        for a, b in ((-.62, -.5), (.5, .62)):
            p.poly(P((a - .5, 6.4), (a + .5, 6.4), (b + .3, 12.7), (b - .3, 12.7)), INK if not dark and not child else "#9a9c97", INK, w * .8)
            p.poly(P((b - .36, 12.5), (b + .3, 12.5), (b + .82, 13.1), (b - .36, 13.1)), INK, INK, w * .5)
    if back:
        p.poly(P((-.34, .7), (.34, .7), (.42, 1.7), (-.42, 1.7)), "#fbfbf8", INK, w)
        p.poly(P((-.45, 1.5), (-1.25, 1.85), (-1.72, 2.5), (-1.78, 4.4), (-1.5, low), (1.5, low), (1.78, 4.4), (1.72, 2.5), (1.25, 1.85), (.45, 1.5)), wear, INK, w, True, dark)
        for a in (-1, 1):
            p.line(ink.curve(P((a * 1.12, 3.1), (a * 1.2, 4.6), (a * 1.08, min(low, 6.6)))), seam, w * .7)
        d = 3.1 if long else 1.5 if bob else .95
        p.poly(P((0, -1.18), (.62, -1.0), (.98, -.35), (1.0 if d > 1 else .82, min(d * .62, 1.5)), (.72 if d > 1 else .5, d), (0, d + .1), (-.72 if d > 1 else -.5, d), (-1.0 if d > 1 else -.82, min(d * .62, 1.5)), (-.98, -.35), (-.62, -1.0)), **hairfill)
        if r > 16:
            for a in (-.45, .05, .5):
                p.line(ink.curve(P((a * .7, -.75), (a * 1.1, .1), (a * 1.15, d * .8))), "#fbfbf8", max(1.4, w * .35))
        return
    # 얼굴 뒤 머리
    if long:
        p.poly(P((-.5, -1.0), (-1.05, -.3), (-1.12, .8), (-1.3, 1.9), (-1.05, 2.9), (-.4, 3.05), (.3, 2.5), (.95, 2.4), (1.02, 1.3), (.86, .3), (.8, -.5), (.3, -1.0)), **hairfill)
    elif bob:
        p.poly(P((-.5, -1.0), (-1.08, -.2), (-1.12, .7), (-.98, 1.32), (-.3, 1.28), (.5, 1.2), (.92, 1.22), (.96, .5), (.8, -.4), (.3, -1.0)), **hairfill)
    # 목과 몸
    p.poly(P((-.46, .5), (-.46, 1.2), (-.52, 1.75), (.36, 1.8), (.24, 1.2), (.26, .8)), "#fbfbf8", INK, w)
    p.poly(P((-.44, .72), (-.1, 1.05), (.24, 1.02), (.25, 1.2), (-.2, 1.3)), "#c8c9c3", None)
    phone = gear == "통화 중"
    p.poly(P((-.5, 1.5), (-1.15, 1.8), (-1.68, 2.35), (-1.86, 3.6), (-1.8, 5.2), (-1.62, low), (1.42, low), (1.58, 5.2), (1.56, 3.6), (1.3, 2.3), (.85, 1.82), (.34, 1.56), (-.05, 2.15)), wear, INK, w, False, dark)
    p.poly(P((-.52, 1.45), (-.05, 2.2), (-.42, 2.75), (-.86, 1.72)), wear, seam, w * .7)
    p.poly(P((.34, 1.5), (-.05, 2.2), (.4, 2.65), (.7, 1.74)), wear, seam, w * .7)
    p.line(P((-.02, 2.5), (.02, low)), seam, w * .6)
    if not phone:
        p.line(ink.curve(P((-1.12, 3.0), (-1.2, 4.4), (-1.06, min(low, 6.8)))), seam, w * .7)
    p.line(ink.curve(P((1.0, 3.0), (1.08, 4.4), (.98, min(low, 6.8)))), seam, w * .7)
    if far and pose != "앉음":
        for a in (-1.62, 1.42):
            p.oval(*P((a, 7.1))[0], .28 * r, .34 * r, "#fbfbf8", INK, w * .7)
    # 얼굴
    p.poly(P((-.62, -.6), (-.1, -.98), (.42, -.86), (.7, -.42), (.72, -.02), (.7, .3), (.6, .68), (.36, .98), (.1, 1.0), (-.32, .78), (-.62, .4)), "#fbfbf8", INK, w, True)
    if r >= 24:  # 표정은 선 몇 개로만
        q = w * .62
        p.line(ink.curve(P((.36, .02), (.44, .32), (.3, .38))), INK, q * .9)
        for a, l in ((-.06, .15), (.52, .1)):
            if mood in ("눈 감음", "웃음"):
                y0, y1 = (.02, .09) if mood == "눈 감음" else (.06, -.03)
                p.line(ink.curve(P((a - l, y0), (a, y1), (a + l, y0))), INK, q)
            else:
                p.oval(*P((a, .04))[0], .05 * r, (.085 if mood == "놀람" else .06) * r, INK, None)
            up = {"놀람": -.36, "눈물": -.26}.get(mood, -.22)
            k = (.07 if a < .3 else -.07) if mood == "눈물" else 0
            p.line(P((a - l * 1.15, up + k), (a + l * 1.15, up - k)), INK, q * 1.15)
        if mood == "웃음":
            p.line(ink.curve(P((.04, .6), (.24, .72), (.46, .58))), INK, q)
        elif mood == "놀람":
            p.oval(*P((.27, .66))[0], .065 * r, .085 * r, INK, None)
        elif mood == "눈물":
            p.line(ink.curve(P((.1, .7), (.26, .63), (.42, .69))), INK, q)
            p.poly(P((-.07, .16), (-.01, .3), (-.07, .36), (-.13, .3)), "#8fb3cf", INK, max(1.2, q * .4), True)
        else:
            p.line(P((.12, .66), (.4, .65)), INK, q)
    # 앞머리
    if hair == "짧은 머리":
        p.poly(P((-.56, .42), (-.86, .1), (-.98, -.45), (-.72, -.98), (-.15, -1.26), (.42, -1.18), (.8, -.82), (.78, -.42), (.5, -.62), (.1, -.7), (-.28, -.5), (-.4, -.12), (-.44, .16)), **hairfill)
    else:
        e = 1.7 if long else 1.05
        p.poly(P((-.1, -1.22), (-.72, -.98), (-1.06, -.3), (-1.08, .5), (-1.0, e), (-.62, e + .1), (-.5, .5), (-.42, -.05), (-.12, -.5), (.2, -.84)), **hairfill)
        p.poly(P((-.1, -1.22), (.2, -.84), (.5, -.55), (.74, -.1), (.8, .5), (.96, .3), (.92, -.5), (.56, -1.08)), **hairfill)
    if r >= 40:
        for a in (0, .2):
            p.line(ink.curve(P((-.62 - a * .4, -.62 + a), (-.36, -.92 + a * .4), (.02, -1.02 + a * .25))), "#fbfbf8", max(1.5, w * .32))
    if gear == "헤드셋":
        p.line(ink.curve(P((-.62, .05), (-.86, -.6), (-.35, -1.22), (.3, -1.26))), "#fbfbf8", w * 2.1)
        p.line(ink.curve(P((-.62, .05), (-.86, -.6), (-.35, -1.22), (.3, -1.26))), INK, w * 1.05)
        u, v = P((-.6, .16))[0]
        p.oval(u, v, .27 * r, .34 * r, "#fbfbf8", INK, w); p.oval(u, v, .13 * r, .18 * r, INK, None)
        if r > 14:
            p.line(ink.curve(P((-.52, .46), (-.3, .84), (.1, .86))), INK, w * .9); p.oval(*P((.13, .85))[0], .09 * r, .07 * r, INK, None)
    if phone:  # 가까운 손으로 귀에 댄 전화
        p.poly(P((-1.2, 1.95), (-1.8, 2.5), (-2.75, 4.0), (-2.62, 4.55), (-2.1, 4.5), (-1.2, 3.5)), wear, INK, w, True, dark)
        p.poly(P((-2.75, 4.2), (-2.2, 4.62), (-.72, 1.3), (-1.2, 1.0)), wear, INK, w)
        p.poly(P((-.92, -.42), (-.62, -.5), (-.4, .74), (-.72, .84)), INK, "#fbfbf8", w * .5)
        p.poly(P((-1.2, 1.12), (-1.24, .6), (-1.0, .12), (-.74, .02), (-.62, .3), (-.6, .7), (-.7, 1.2)), "#fbfbf8", INK, w, True)
        for b in (.2, .42, .64):
            p.line(P((-.92, b + .03), (-.6, b)), INK, w * .6)


def _object(p, name, x, y, k):
    def box(w, h, fill="#ffffff", dx=0, dy=0):
        q = [(x + dx - w * k, y + dy - h * k), (x + dx + w * k, y + dy - h * k),
             (x + dx + w * k, y + dy + h * k), (x + dx - w * k, y + dy + h * k)]
        p.poly(q, fill, INK, 4)

    if name == "휴대폰":
        box(46, 88, "#4b5b69"); box(39, 74, "#e4f1fa")
        for i in range(3):
            p.line([(x - 24 * k, y + (-40 + i * 24) * k), (x + (24 - i * 9) * k, y + (-40 + i * 24) * k)], BLUE, 5 * k)
    elif name == "책·편지":
        for sx in (-1, 1):
            p.poly([(x, y - 50 * k), (x + sx * 105 * k, y - 66 * k), (x + sx * 105 * k, y + 52 * k), (x, y + 68 * k)],
                   "#ffffff", INK, 4)
            for i in range(4):
                p.line([(x + sx * 18 * k, y + (-28 + i * 22) * k), (x + sx * 88 * k, y + (-40 + i * 22) * k)], BLUE, 3)
    elif name == "사진":
        box(92, 72); box(78, 50, "#d5e8f5", dy=-8 * k)
        for dx in (-26, 24):
            p.oval(x + dx * k, y - 20 * k, 13 * k, 14 * k, "#ffffff", INK, 3)
            p.arc(x + dx * k, y + 38 * k, 26 * k, 42 * k, 190, 350, INK, 3)
    elif name == "문":
        box(75, 135); box(52, 48, "#e6ecf0", dy=-62 * k); box(52, 48, "#e6ecf0", dy=62 * k)
        p.oval(x + 60 * k, y, 7 * k, 7 * k, INK, None)
    elif name == "컵":
        p.oval(x + 62 * k, y + 5 * k, 26 * k, 32 * k, None, INK, 7)
        p.poly([(x - 60 * k, y - 50 * k), (x + 60 * k, y - 50 * k), (x + 46 * k, y + 62 * k), (x - 46 * k, y + 62 * k)],
               "#ffffff", INK, 4)
        p.oval(x, y - 50 * k, 60 * k, 13 * k, "#d5e8f5", INK, 4)
    elif name == "공":
        p.oval(x, y, 58 * k, 58 * k, "#ffffff", INK, 4)
        p.arc(x - 58 * k, y, 58 * k, 58 * k, 300, 60, INK, 3); p.arc(x + 58 * k, y, 58 * k, 58 * k, 120, 240, INK, 3)
    elif name == "솜사탕":
        blob = [(0, 0, 78), (-62, 12, 48), (62, 12, 48), (-36, -46, 50), (36, -46, 50), (0, 38, 52)]
        for bx, by, br in blob:
            p.oval(x + bx * k, y + by * k, br * k + 3, br * k + 3, INK, None)
        for bx, by, br in blob:
            p.oval(x + bx * k, y + by * k, br * k, br * k, "#fdeaf1", None)
        for bx, by in ((-30, -28), (28, -8), (-12, 26)):
            p.arc(x + bx * k, y + by * k, 24 * k, 20 * k, 180, 330, CANDY[0], 5)
    elif name == "고민통":
        for dx in (-45, 45):
            p.line([(x + dx * k, y + 60 * k), (x + dx * k, y + 150 * k)], INK, 8 * k + 2)
        box(85, 70, CANDY[3]); box(55, 7, "#26323d", dy=-38 * k)
        p.poly([(x - 98 * k, y - 70 * k), (x, y - 125 * k), (x + 98 * k, y - 70 * k)], CANDY[1], INK, 4)
        p.poly([(x - 22 * k, y - 76 * k), (x + 30 * k, y - 82 * k), (x + 34 * k, y - 38 * k), (x - 18 * k, y - 38 * k)], "#ffffff", INK, 3)
        p.text(x, y + 18 * k, "고민통", 40 * k)
    elif name in ("버스", "풍선 버스"):
        if name == "풍선 버스":
            for j, (bx, by) in enumerate([(-120, -190), (120, -190), (-60, -225), (60, -225), (0, -180)]):
                p.line([(x + bx * k, y + by * k), (x + bx * .5 * k, y - 62 * k)], INK, 2)
                p.oval(x + bx * k, y + by * k, 44 * k, 54 * k, CANDY[j % 4], INK, 4)
                p.arc(x + bx * k - 8 * k, y + by * k - 8 * k, 22 * k, 30 * k, 180, 260, "#ffffff", 4)
        box(170, 62, CANDY[1])
        for dx in (-125, -65, -5, 55):
            box(24, 22, "#ffffff", dx * k, -22 * k)
        box(22, 45, "#d5e8f5", 122 * k, -4 * k)
        p.line([(x - 170 * k, y + 22 * k), (x + 96 * k, y + 22 * k)], INK, 4)
        for dx in (-100, 85):
            p.oval(x + dx * k, y + 64 * k, 28 * k, 28 * k, "#4b5b69", INK, 4); p.oval(x + dx * k, y + 64 * k, 10 * k, 10 * k, "#ffffff", None)
    elif name == "모니터":
        box(16, 34, "#8a959f", dy=112 * k); box(62, 7, "#59656f", dy=146 * k)
        box(150, 98, "#36424d"); box(138, 86, "#f7f9fa"); box(138, 11, "#c9d0d5", dy=-75 * k)
        for j in range(5):
            yy = y + (-46 + j * 25) * k
            if j == 2:
                p.poly([(x - 132 * k, yy - 11 * k), (x + 132 * k, yy - 11 * k), (x + 132 * k, yy + 11 * k), (x - 132 * k, yy + 11 * k)], "#f6d9d5", RED, 3)
            for a, b in ((-122, -70), (-54, 40), (62, 118)):
                p.line([(x + a * k, yy), (x + b * k, yy)], RED if j == 2 else "#9aa5ae", 6 * k)
    elif name in ("노트", "지운 노트"):
        p.poly([(x - 118 * k, y - 92 * k), (x + 118 * k, y - 84 * k), (x + 126 * k, y + 98 * k), (x - 126 * k, y + 94 * k)], "#59656f", INK, 4)
        p.poly([(x - 110 * k, y - 86 * k), (x, y - 80 * k), (x, y + 88 * k), (x - 117 * k, y + 86 * k)], "#ffffff", INK, 3)
        p.poly([(x, y - 80 * k), (x + 111 * k, y - 78 * k), (x + 118 * k, y + 90 * k), (x, y + 88 * k)], "#f1f2f1", INK, 3)
        for j in range(6):
            yy = y + (-58 + j * 24) * k
            p.line([(x - 96 * k, yy), (x - (18 if j % 3 else 40) * k, yy + 2 * k)], "#59656f", 4 * k)
            if j != 2 or name == "노트":
                p.line([(x + 18 * k, yy + 2 * k), (x + (96 if j % 2 else 72) * k, yy + 3 * k)], "#59656f", 4 * k)
        if name == "지운 노트":
            p.line([(x + 18 * k, y - 8 * k), (x + 66 * k, y - 7 * k)], INK, 15 * k)
        else:
            p.line([(x + 82 * k, y - 66 * k), (x + 89 * k, y - 58 * k), (x + 103 * k, y - 76 * k)], RED, 6 * k)
        p.line([(x + 80 * k, y + 60 * k), (x + 172 * k, y - 34 * k)], INK, 13 * k)
        p.line([(x + 84 * k, y + 56 * k), (x + 170 * k, y - 32 * k)], RED, 8 * k)
    elif name == "커피메이커":
        box(92, 112, "#59656f"); box(92, 24, "#36424d", dy=-90 * k)
        p.oval(x + 58 * k, y - 90 * k, 11 * k, 11 * k, "#f7f9fa", INK, 3)
        box(62, 62, "#c9d0d5", dy=22 * k); box(17, 10, "#36424d", dy=-32 * k)
        p.line([(x, y - 20 * k), (x, y + 30 * k)], "#36424d", 5 * k)
        p.poly([(x - 31 * k, y + 22 * k), (x + 31 * k, y + 22 * k), (x + 26 * k, y + 82 * k), (x - 26 * k, y + 82 * k)], "#ffffff", INK, 4)
        p.oval(x - 42 * k, y - 27 * k, 11 * k, 8 * k, "#1b2228", None); p.oval(x - 31 * k, y - 21 * k, 6 * k, 5 * k, "#1b2228", None)
        p.oval(x - 38 * k, y - 25 * k, 30 * k, 26 * k, None, RED, 4)
    elif name == "카메라":
        box(38, 14, "#4b5b69", dy=-70 * k); box(105, 60)
        p.oval(x, y, 45 * k, 45 * k, "#4b5b69", INK, 4); p.oval(x, y, 24 * k, 24 * k, "#d5e8f5", INK, 3)
    else:
        box(70, 55, "#e6ecf0")
        p.line([(x - 70 * k, y - 15 * k), (x + 70 * k, y - 15 * k)], INK, 3)


def _jelly(p, hz):
    """바닥을 출렁이는 젤리로 칠한다."""
    n = 5
    for j in range(n):
        y0 = hz + 6 + (H - hz) * (j / n) ** 1.15
        amp = 5 + 5 * j
        top = [(q, y0 + amp * math.sin(q / (38 + 16 * j) + j * 1.7)) for q in range(0, W + 12, 12)]
        p.poly(top + [(W, H), (0, H)], CANDY[j % 4], None)
        p.line(top, INK, 3)
        for q in range(60 + j * 47, W, 210):
            p.line([(q + d, y0 + amp * math.sin((q + d) / (38 + 16 * j) + j * 1.7) + 9 + 2 * j) for d in range(0, 46, 6)], "#ffffff", 4)


def _spark(p, x, y, rad):
    for j in range(14):
        t = j * math.tau / 14
        a, b = rad, rad * (1.35 if j % 2 else 1.6)
        p.line([(x + a * math.cos(t), y + a * math.sin(t)), (x + b * math.cos(t), y + b * math.sin(t))], "#e9b820", 7)


def draw(cut: dict) -> Image.Image:
    size, angle, move = cut["size"], cut["angle"], cut["move"]
    night, place, n = cut["time"] == "밤", cut["place"], int(cut["people"])
    p = Pen("#aab6c5" if night else "#fafaf6")
    i = LEVEL[size]
    r = [9, 17, 29, 66, 98, 165, 330][i]
    if size == "웨이스트샷":
        r = 80
    x = {"왼쪽": W * .32, "가운데": W * .5, "오른쪽": W * .68}[cut["position"]]
    obj, child, effect = cut["object"], cut["age"] == "어린이", cut["effect"]
    if child and i <= 2:
        r *= 1.12
    if n >= 3:
        r = min(r, 98)

    if angle == "버즈아이":
        for g in range(-8, 24):
            p.line([(g * 60, 0), (g * 60, H)], BLUE, 1.5)
            p.line([(0, g * 60), (W, g * 60)], BLUE, 1.5)
        rr = min(r, 90) + 12
        for j in range(n):
            cx, cy = x + (j * 3.4 * rr if x < W * .6 else -j * 3.4 * rr), H * .5
            p.oval(cx + rr * .7, cy + rr * .5, rr * 1.1, rr * 1.9, "#c3ced6", None)
            for sy in (-1, 1):  # 위에서 본 발·어깨·머리
                p.oval(cx + rr * (.75 if sy > 0 else -.35), cy + sy * rr * .55, rr * .5, rr * .24, "#4b5b69", INK, 3)
            p.oval(cx, cy, rr * .68, rr * 1.7, "#ffffff" if j == 0 else "#d5e8f5", INK, 4)
            p.oval(cx + rr * .1, cy, rr * .62, rr * .62, "#4b5b69", INK, 4)
            p.poly([(cx + rr * .7, cy - 7), (cx + rr * .9, cy), (cx + rr * .7, cy + 7)], "#ffffff", INK, 3)
        if obj != "없음":
            _object(p, obj, W - x if n and x != W / 2 else (W * .76 if n else x), H * .5, .8 if n else 1.3)
    else:
        hz = {"하이앵글": 160, "로우앵글": 450}.get(angle, 335 if i < 3 else 360)
        if place == "화장실" and i < 3:
            place = "실내"
        crowd = n if place == "사무실" and n >= 3 else 0
        _background(p, place, night, hz, crowd)
        if crowd:
            n, obj = 0, "없음"
        if effect == "젤리 바닥":
            _jelly(p, hz)
        if i <= 2:
            feet = {"하이앵글": 455, "로우앵글": 505}.get(angle, 495 if i == 2 else 440 if i == 1 else 390)
            y = feet - (9 if child else 13.4) * r
        else:
            y = [0, 0, 0, .30, .37, .47, .5][i] * H + {"하이앵글": 25, "로우앵글": -20}.get(angle, 0)
        if obj != "없음" and n == 0:
            k = [.35, .6, .9, 1.2, 1.5, 1.9, 2.6][i] * (.8 if obj in BIG else 1)
            oy = H * (.66 if obj == "풍선 버스" else .52)
            if effect == "반짝임":
                _spark(p, x, oy, 135 * k)
            _object(p, obj, x, oy, k)
        gap = max(5.2 * r, 70) if i < 5 else 2.5 * r
        if n >= 3:
            gap = min(gap, (W - 120) / n)
            half = gap * (n - 1) / 2 + 60
            x = max(half, min(W - half, x))
        if n and obj in BIG:  # 큰 물건은 인물 뒤에 먼저 그린다
            k = [.42, .62, .85, 1.1, 1.2, 1.3, 1.4][i]
            ox = W * .76 if x < W * .55 else W * .24
            if n >= 3:
                ox = W * .88 if x < W * .5 else W * .12
            oy = H * .42 if obj == "풍선 버스" else (max(hz + 30, feet - 150 * k) if i <= 2 else H * .6)
            if effect == "반짝임":
                _spark(p, ox, oy, 125 * k)
            _object(p, obj, ox, oy, k)
        sit = cut["pose"] == "앉음"
        if sit and i <= 2:
            y += (1.6 if child else 2.6) * r
        for j in reversed(range(n)):
            px = x if n == 1 else x + (j - (n - 1) / 2) * gap
            h = cut["hair"] if j == 0 else ["짧은 머리", "단발", "긴 머리"][(j + HAIRS.index(cut["hair"])) % 3 if n > 2 else (HAIRS.index(cut["hair"]) == 0)]
            _person(p, px, y, r, (1 if j < n / 2 else -1) if n >= 2 else (1 if x < W * .6 else -1),
                    (["#ffffff", "#d5e8f5", CANDY[1], "#ffffff", CANDY[2]] if child else [{"긴 머리": "#9a9c97", "단발": "#fbfbf8", "짧은 머리": INK}[h]] * 5)[j],
                    child, cut["mood"] if j == 0 or child else "무표정",
                    h, cut["gear"], cut["pose"])
            if sit and i <= 2:  # 책상
                ty, by = y + (4 if child else 5.6) * r, feet
                p.poly([(px - 3 * r, ty), (px + 3 * r, ty), (px + 3 * r, by), (px - 3 * r, by)], "#aeb6ba", INK, 2.5)
                p.poly([(px - 3.3 * r, ty - .5 * r), (px + 3.3 * r, ty - .5 * r), (px + 3.3 * r, ty), (px - 3.3 * r, ty)], "#eceeee", INK, 2.5)
        if sit and i in (3, 4):
            ty = H * (.84 if i == 3 else .92)
            p.poly([(0, ty), (W, ty), (W, H), (0, H)], "#eceeee", INK, 4)
            p.line([(0, ty + 16), (W, ty + 16)], "#aeb6ba", 4)
        if obj != "없음" and obj not in BIG and n:
            k = [.12, .2, .3, .55, .7, .8, .9][i]
            _object(p, obj, min(W - 120, x + 4.6 * r) if x < W * .6 else max(120, x - 4.6 * r),
                    H * .84 - 46 * k if sit and i == 3 else min(y + 5.5 * r, H * .76), k)
        if angle == "오버숄더":
            sx = W * .1 if x >= W * .5 else W * .9
            p.oval(sx, H * .98, 235, 190, INK, INK, 5)
            p.oval(sx, H * .5, 92, 112, INK, "#fbfbf8", 3)
        if angle == "시점샷":
            for ax, sx in ((70, 1), (W - 70, -1)):
                for ay, sy in ((60, 1), (H - 60, -1)):
                    p.line([(ax + sx * 60, ay), (ax, ay), (ax, ay + sy * 45)], BLUE, 5)

    if angle == "더치앵글":
        paper = "#aab6c5" if night else "#fafaf6"
        big = p.im.rotate(9, resample=Image.BICUBIC, fillcolor=paper).resize((int(W * S * 1.28), int(H * S * 1.28)))
        ox, oy = (big.width - W * S) // 2, (big.height - H * S) // 2
        p.im = big.crop((ox, oy, ox + W * S, oy + H * S))
        p.d = ImageDraw.Draw(p.im)

    if effect == "그늘":  # 인물 둘레만 남기고 가장자리를 빗금으로 누른다
        rx, ry, cy = 330, 250, H * .5
        for t in range(-H, W, 17):
            seg = []
            for j in range(0, H + 1, 9):
                u, v = t + (H - j), j
                d = ((u - x) / rx) ** 2 + ((v - cy) / ry) ** 2
                if 0 <= u <= W and d > 1 + .16 * p.r.random():
                    seg.append((u, v))
                elif len(seg) > 2:
                    p.line(seg, INK, 2.6); seg = []
                else:
                    seg = []
            if len(seg) > 2:
                p.line(seg, INK, 2.6)

    # 카메라 움직임은 콘티 관례대로 빨간 화살표로 표시
    if move == "팬":
        p.arrow((W * .36, H - 38), (W * .64, H - 38))
    elif move == "트래킹":
        p.arrow((W * .5, H - 38), (W * .7, H - 38)); p.arrow((W * .5, H - 38), (W * .3, H - 38))
    elif move == "틸트":
        p.arrow((W - 48, H * .68), (W - 48, H * .32))
    elif move in ("줌인", "줌아웃", "달리"):
        for sx in (-1, 1):
            for sy in (-1, 1):
                a = (W / 2 + sx * 440, H / 2 + sy * 238)
                b = (W / 2 + sx * 350, H / 2 + sy * 190)
                p.arrow(*((b, a) if move == "줌아웃" else (a, b)))
    elif move == "핸드헬드":
        p.line([(W * .34 + t, H - 36 + 12 * math.sin(t / 13)) for t in range(0, 310, 5)], RED, 6)
    if move != "고정":
        p.d.rectangle([(W / 2 - 70) * S, 12 * S, (W / 2 + 70) * S, 52 * S], fill="#fbfbf8")
        p.text(W / 2, 32, move, 28, RED)
    im = p.im.resize((W, H), Image.LANCZOS)
    ImageDraw.Draw(im).rectangle([0, 0, W - 1, H - 1], outline=INK, width=6)
    return im


def png(cut: dict) -> bytes:
    b = io.BytesIO()
    draw(cut).save(b, "PNG")
    return b.getvalue()
