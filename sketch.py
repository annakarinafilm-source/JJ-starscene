"""콘티 자동 스케치: 샷 크기·앵글·카메라 움직임 값을 받아 연필 콘티 한 컷을 그린다.
이미지 생성 AI를 쓰지 않으므로 무료이고, 하루 사용량도 줄지 않는다."""
import io
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZES = ["익스트림 롱샷", "롱샷", "풀샷", "미디엄샷", "바스트샷", "클로즈업", "익스트림 클로즈업"]
ANGLES = ["아이레벨", "하이앵글", "로우앵글", "버즈아이", "오버숄더", "시점샷", "더치앵글"]
MOVES = ["고정", "팬", "틸트", "줌인", "줌아웃", "달리", "트래킹", "핸드헬드"]
PLACES = ["실내", "교실", "복도", "강당", "운동장", "거리", "자연", "단색 배경"]
AGES = ["어른", "어린이"]
MOODS = ["무표정", "웃음", "놀람", "눈물"]
EFFECTS = ["없음", "젤리 바닥", "반짝임"]
TIMES = ["낮", "밤"]
POSITIONS = ["왼쪽", "가운데", "오른쪽"]
OBJECTS = ["없음", "휴대폰", "책·편지", "사진", "문", "컵", "카메라", "공", "솜사탕", "고민통", "버스", "풍선 버스", "기타 소품"]

W, H, S = 960, 540, 2
CANDY = ["#f5b3c6", "#f8df8b", "#b5e2cf", "#a9d3ee"]
BIG = ("고민통", "버스", "풍선 버스")
INK, BLUE, RED = "#26323d", "#7db4dc", "#d9372c"
FONT = Path(__file__).with_name("NanumGothicBold.ttf")


def _font(px):
    try:
        return ImageFont.truetype(str(FONT), int(px * S))
    except OSError:
        return ImageFont.load_default()


class Pen:
    """좌표를 S배로 키워 그린 뒤 줄여서 선을 부드럽게 만든다."""

    def __init__(self, paper):
        self.im = Image.new("RGB", (W * S, H * S), paper)
        self.d = ImageDraw.Draw(self.im)

    def pts(self, p):
        return [(x * S, y * S) for x, y in p]

    def line(self, p, c=INK, w=3):
        self.d.line(self.pts(p), fill=c, width=int(w * S), joint="curve")

    def poly(self, p, fill, c=INK, w=3):
        self.d.polygon(self.pts(p), fill=fill)
        if c:
            self.line(list(p) + [p[0], p[1]], c, w)

    def oval(self, x, y, rx, ry, fill=None, c=INK, w=3):
        self.d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S],
                       fill=fill, outline=c, width=int(w * S) if c else 0)

    def arc(self, x, y, rx, ry, a, b, c=INK, w=3):
        self.d.arc([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], a, b, fill=c, width=int(w * S))

    def limb(self, p, w, fill):
        """겉선이 있는 팔다리"""
        self.line(p, INK, w + 5)
        for x, y in p:
            self.oval(x, y, w / 2 + 2.5, w / 2 + 2.5, INK, None)
        self.line(p, fill, w)
        for x, y in p:
            self.oval(x, y, w / 2, w / 2, fill, None)

    def arrow(self, a, b, c=RED, w=7):
        self.line([a, b], c, w)
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        self.poly([(b[0] + 12 * math.cos(t), b[1] + 12 * math.sin(t)),
                   (b[0] - 20 * math.cos(t - .6), b[1] - 20 * math.sin(t - .6)),
                   (b[0] - 20 * math.cos(t + .6), b[1] - 20 * math.sin(t + .6))], c, None)

    def text(self, x, y, s, px, c=INK, anchor="mm"):
        self.d.text((x * S, y * S), s, font=_font(px), fill=c, anchor=anchor)


def _background(p, place, night, hz):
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
    glass = "#54657c" if night else "#d5e8f5"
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


def _person(p, x, y, r, face, tone, child=False, mood="무표정"):
    """머리 중심 (x, y), 머리 반지름 r. 몸은 화면 밖으로 이어진다."""
    v = (lambda n: y + (1.5 + (n - 1.5) * .62) * r) if child else (lambda n: y + n * r)  # 어린이는 몸이 짧다
    k = .74 if child else 1
    low = v(7) if r <= 40 else max(v(7), H + 60)  # 가까운 샷은 몸이 화면 아래까지 이어진다
    lw = max(2, min(5, r / 14))
    if r <= 40:
        hip = v(6.6)
        for sx in (-1, 1):
            p.limb([(x + sx * .55 * k * r, hip), (x + sx * .85 * k * r, v(9.6)), (x + sx * 1.0 * k * r, v(13))],
                   r * .75 * k, "#ffffff")
    p.poly([(x - 1.75 * k * r, v(2.3)), (x - .7 * k * r, v(1.5)), (x + .7 * k * r, v(1.5)),
            (x + 1.75 * k * r, v(2.3)), (x + 1.35 * k * r, low), (x - 1.35 * k * r, low)], tone, INK, lw)
    for sx in (-1, 1):
        p.limb([(x + sx * 1.65 * k * r, v(2.7)), (x + sx * 2.05 * k * r, v(4.8)), (x + sx * 1.75 * k * r, v(6.8) if r <= 40 else low)],
               r * .55 * k, tone)
    p.poly([(x - .38 * r, y + .7 * r), (x + .38 * r, y + .7 * r), (x + .42 * r, y + 1.6 * r),
            (x - .42 * r, y + 1.6 * r)], "#ffffff", INK, lw)
    p.oval(x, y - .08 * r, 1.04 * r, 1.12 * r, "#4b5b69", INK, lw)
    p.oval(x + face * .1 * r, y + .14 * r, .86 * r, .94 * r, "#ffffff", INK, lw)
    if r < 26:
        return
    fx = x + face * .2 * r
    for sx in (-1, 1):
        ex = fx + sx * .34 * r
        p.oval(ex, y + .08 * r, .13 * r, .09 * r, "#ffffff", INK, lw * .8)
        p.oval(ex + face * .03 * r, y + .08 * r, .065 * r, .08 * r, INK, None)
        p.line([(ex - .16 * r, y - .12 * r), (ex + .16 * r, y - .15 * r)], INK, lw)
    p.line([(fx, y + .12 * r), (fx + face * .09 * r + .02 * r, y + .4 * r), (fx - .04 * r, y + .42 * r)], INK, lw * .8)
    if mood == "웃음":
        p.d.chord([(fx - .3 * r) * S, (y + .4 * r) * S, (fx + .3 * r) * S, (y + .82 * r) * S], 0, 180, fill="#ffffff", outline=INK, width=int(lw * S))
    elif mood == "놀람":
        p.oval(fx, y + .68 * r, .12 * r, .15 * r, "#4b5b69", INK, lw)
    elif mood == "눈물":
        p.arc(fx, y + .76 * r, .2 * r, .12 * r, 190, 350, INK, lw)
        for sx in (-1, 1):
            p.oval(fx + sx * .36 * r, y + .32 * r, .06 * r, .1 * r, "#a9d3ee", INK, max(1.5, lw * .5))
    else:
        p.line([(fx - .18 * r, y + .64 * r), (fx, y + .67 * r), (fx + .2 * r, y + .63 * r)], INK, lw)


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
    i = SIZES.index(size)
    r = [9, 17, 29, 66, 98, 165, 330][i]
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
        _background(p, place, night, hz)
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
        for j in reversed(range(n)):
            px = x if n == 1 else x + (j - (n - 1) / 2) * gap
            _person(p, px, y, r, (1 if j < n / 2 else -1) if n >= 2 else (1 if x < W * .6 else -1),
                    ["#ffffff", "#d5e8f5", CANDY[1], "#ffffff", CANDY[2]][j], child, cut["mood"])
        if obj != "없음" and obj not in BIG and n:
            k = [.12, .2, .3, .55, .7, .8, .9][i]
            _object(p, obj, min(W - 120, x + 4.6 * r) if x < W * .6 else max(120, x - 4.6 * r),
                    min(y + 5.5 * r, H * .76), k)
        if angle == "오버숄더":
            sx = W * .1 if x >= W * .5 else W * .9
            p.oval(sx, H * .98, 235, 190, "#4b5b69", INK, 5)
            p.oval(sx, H * .5, 92, 112, "#5d6d7b", INK, 5)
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
        p.text(W / 2, 32, move, 28, RED)
    im = p.im.resize((W, H), Image.LANCZOS)
    ImageDraw.Draw(im).rectangle([0, 0, W - 1, H - 1], outline=INK, width=5)
    return im


def png(cut: dict) -> bytes:
    b = io.BytesIO()
    draw(cut).save(b, "PNG")
    return b.getvalue()
