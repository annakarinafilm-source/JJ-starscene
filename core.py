"""작품 데이터: 저장과 불러오기, 영상 프롬프트 조립, 창작 기록 계산, PDF 만들기."""
import base64
import copy
import io
import json
import re
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path
from zoneinfo import ZoneInfo

from fpdf import FPDF
from PIL import Image, ImageOps

import sketch
from sample import credit

HERE = Path(__file__).parent
GENRES = ["드라마", "코미디", "로맨스", "스릴러", "공포", "SF·판타지", "다큐멘터리", "광고·홍보", "뮤직비디오", "기타"]
CHECKS = [
    "이야기의 구조(목표, 방해물, 변화)를 스스로 세울 수 있다",
    "시나리오 형식에 맞춰 장면을 쓸 수 있다",
    "장면을 여러 개의 샷으로 나눌 수 있다",
    "샷 크기와 앵글을 고른 이유를 설명할 수 있다",
    "AI가 쓴 결과를 판단하고 고칠 수 있다",
]
TEXT = {"title": 60, "audience": 100, "topic": 300, "hero": 300, "want": 300, "block": 300, "change": 300, "memo": 1500,
        "logline": 400, "synopsis": 4000, "script": 15000, "look_ko": 200, "look_en": 500, "cast_en": 800,
        "nick": 30, "script_ko": 15000, "review": 1000, "genre": 20}
NEW_CUT = dict(scene="1", size="미디엄샷", angle="아이레벨", move="고정", sec=5, place="실내", time="낮", people=1,
               position="가운데", object="없음", age="어른", effect="없음", mood="무표정", hair="짧은 머리", gear="없음", pose="서 있음", action="", dialogue="", sound="", why="", prompt_en="", img="")
CHOICES = dict(size=sketch.SIZES, angle=sketch.ANGLES, move=sketch.MOVES, place=sketch.PLACES, time=sketch.TIMES,
               position=sketch.POSITIONS, object=sketch.OBJECTS,
               age=sketch.AGES, effect=sketch.EFFECTS, mood=sketch.MOODS,
               hair=sketch.HAIRS, gear=sketch.GEARS, pose=sketch.POSES)
MAX_CUTS = 24


def now():
    return datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")


def blank():
    p = {k: "" for k in TEXT}
    p.update(genre="드라마", length=3, cuts=[], coach=None, pre=None, post=None, log=[], ai={}, ko_notes=[], lang="ko", sample=False)
    return p


def _int(v, lo, hi, d):
    try:
        return max(lo, min(hi, int(v)))
    except (TypeError, ValueError):
        return d


def clean_cut(c):
    """AI 답이나 불러온 파일에서 온 컷을 안전한 값으로 맞춘다."""
    o = dict(NEW_CUT)
    for k in o:
        v = c.get(k, o[k])
        if k in CHOICES:
            o[k] = v if v in CHOICES[k] else o[k]
        elif k == "scene":
            o[k] = str(v or "1")[:10]
        elif k == "sec":
            o[k] = _int(v, 1, 60, 5)
        elif k == "people":
            o[k] = _int(v, 0, 5, 1)
        elif k == "img":
            o[k] = v if isinstance(v, str) and picture(v) else ""
        else:
            o[k] = str(v or "")[:1000]
    return o


def load(raw: bytes):
    """저장 파일을 읽는다. 모르는 항목은 버리고, 형식이 다르면 ValueError."""
    try:
        d = json.loads(raw.decode("utf-8-sig"))
        assert isinstance(d, dict) and d.get("app") in ("STAR SCENE", "STORY FLOW")
        p = blank()
        for k, n in TEXT.items():
            p[k] = str(d.get(k) or "")[:n]
        p["genre"] = p["genre"] if p["genre"] in GENRES else "기타"
        p["length"] = _int(d.get("length"), 1, 15, 3)
        p["cuts"] = [clean_cut(c) for c in d.get("cuts", [])[:MAX_CUTS]]
        for k in ("pre", "post"):
            v = d.get(k)
            if isinstance(v, list) and len(v) == len(CHECKS):
                p[k] = [_int(x, 1, 5, 3) for x in v]
        p["log"] = [[str(x)[:100] for x in r[:2]] for r in d.get("log", [])[-300:] if len(r) >= 2]
        ai = d.get("ai") or {}
        p["ai"] = {k: str(ai[k])[:15000] for k in ("synopsis", "script") if ai.get(k)}
        if isinstance(ai.get("cuts"), list):
            p["ai"]["cuts"] = [clean_cut({**c, "img": ""}) for c in ai["cuts"][:MAX_CUTS]]
        c = d.get("coach")
        if isinstance(c, dict):
            p["coach"] = {"good": str(c.get("good", ""))[:500], "questions": [
                {"question": str(q.get("question", ""))[:500], "why": str(q.get("why", ""))[:500]}
                for q in c.get("questions", [])[:5]]}
        p["ko_notes"] = [[str(x)[:300] for x in r[:2]] for r in d.get("ko_notes") or [] if len(r) == 2][:8]
        p["lang"] = d.get("lang") if d.get("lang") in ("ko", "en", "zh", "vi", "my", "uz") else "ko"
        p["sample"] = bool(d.get("sample"))
        return p
    except Exception:
        raise ValueError("JJ 스타씬에서 저장한 파일이 아니에요.") from None


def dump(p):
    return json.dumps({"app": "STAR SCENE", "saved": now(), **p}, ensure_ascii=False, indent=1).encode("utf-8")


def from_sample(sample):
    p = blank()
    p.update(copy.deepcopy(sample))
    p["cuts"] = [clean_cut(c) for c in p["cuts"]]
    p["sample"] = True
    return p


# ── 그림 ──
def shrink(raw: bytes) -> str:
    im = Image.open(io.BytesIO(raw))
    if im.width * im.height > 60_000_000:
        raise ValueError("그림이 너무 커요.")
    im = ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"), (960, 540))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=82)
    return base64.b64encode(b.getvalue()).decode()


def picture(s):
    if not s or len(s) > 1_500_000:
        return None
    try:
        raw = base64.b64decode(s, validate=True)
        im = Image.open(io.BytesIO(raw))
        return raw if im.format == "JPEG" and im.width <= 2000 and im.height <= 2000 else None
    except Exception:
        return None


def cut_image(c):
    return picture(c["img"]) or sketch.png(c)


# ── 영상 프롬프트: AI를 다시 부르지 않고 콘티 값으로 조립한다 ──
EN = {
    "익스트림 롱샷": "extreme long shot", "롱샷": "long shot", "풀샷": "full shot", "미디엄샷": "medium shot",
    "웨이스트샷": "waist shot", "인서트샷": "insert shot of a detail", "바스트샷": "medium close-up", "클로즈업": "close-up", "익스트림 클로즈업": "extreme close-up",
    "아이레벨": "eye-level angle", "하이앵글": "high angle", "로우앵글": "low angle", "버즈아이": "bird's-eye view",
    "오버숄더": "over-the-shoulder", "시점샷": "point-of-view shot", "더치앵글": "dutch angle",
    "고정": "static camera", "팬": "slow pan", "틸트": "slow tilt", "줌인": "slow zoom in", "줌아웃": "slow zoom out",
    "달리": "dolly in", "트래킹": "tracking shot", "핸드헬드": "subtle handheld camera",
    "왼쪽": "subject on the left third", "가운데": "subject centered", "오른쪽": "subject on the right third",
}


def video_prompt(p, c):
    bits = [f"{EN[c['size']]}, {EN[c['angle']]}, {EN[c['move']]}, {EN[c['position']]}".capitalize() + "."]
    bits.append((c["prompt_en"] or c["action"]).strip().rstrip(".") + ".")
    if c["people"] and p["cast_en"]:
        bits.append("Characters: " + p["cast_en"].strip().rstrip(".") + ".")
    if p["look_en"]:
        bits.append("Style: " + p["look_en"].strip().rstrip(".") + ".")
    if c["effect"] != "없음":
        bits.append({"젤리 바닥": "The floor ripples like translucent pastel jelly.", "반짝임": "Warm magical light glows and spreads.",
                     "그늘": "Low-key lighting with deep shadows around the subject."}[c["effect"]])
    bits.append(f"{'Night' if c['time'] == '밤' else 'Daytime'}. {c['sec']} seconds, 16:9. No on-screen text, no subtitles.")
    return " ".join(bits)


# ── 창작 기록 ──
def changed(a, b):
    """AI 초안과 지금 글이 얼마나 다른지 0~100으로 센다. 글의 질을 뜻하지는 않는다."""
    if not a:
        return None
    return round(100 * (1 - SequenceMatcher(None, a, b, autojunk=False).ratio()))


def cut_changes(p):
    """AI가 제안한 컷 가운데 지금 콘티에 그대로 남지 않은 컷 수와 전체 제안 수"""
    first = p["ai"].get("cuts")
    if not first:
        return None
    keys = [k for k in NEW_CUT if k != "img"]
    left = [tuple(c[k] for k in keys) for c in p["cuts"]]
    n = 0
    for c in first:
        t = tuple(c[k] for k in keys)
        if t in left:
            left.remove(t)
        else:
            n += 1
    return n, len(first)


def summary(p):
    cc = cut_changes(p)
    avg = lambda v: round(sum(v) / len(v), 2) if v else None
    return {"닉네임": p["nick"] or "(없음)", "언어": {"en": "English", "zh": "中文", "vi": "Tiếng Việt", "my": "မြန်မာ", "uz": "Oʻzbekcha"}.get(p["lang"], "한국어"), "작품": p["title"] or "(제목 없음)", "컷 수": len(p["cuts"]),
            "시놉시스 수정 %": changed(p["ai"].get("synopsis"), p["synopsis"]),
            "시나리오 수정 %": changed(p["ai"].get("script"), p["script"]),
            "바꾼 컷": cc[0] if cc else None, "AI 제안 컷": cc[1] if cc else None,
            "사전 평균": avg(p["pre"]), "사후 평균": avg(p["post"]), "소감": p["review"]}


# ── 촬영용 장면 구분표 ──
def is_dialogue(block):
    first = block[0].strip()
    return len(block) > 1 and len(first) <= (12 if re.search(r"[가-힣一-鿿]", first) else 26) and not re.search(r"[.!?:,၊။\[\]#]", first)


def blocks(text):
    return [b.split("\n") for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]


def breakdown(p):
    """시나리오의 S# 제목과 대사, 콘티를 읽어 장면별 장소, 시간, 말하는 인물, 컷 수를 모은다."""
    rows, cur = [], None
    for b in blocks(p["script"]):
        m = re.match(r"[Ss]#\s*([^\s.]+)\.?\s*(.*)", b[0].strip())
        if m:
            place, _, when = m.group(2).rpartition(" / ")
            cuts = [c for c in p["cuts"] if c["scene"] == m.group(1)]
            cur = {"장면": m.group(1), "장소": place or when, "시간": when if place else "", "말하는 인물": [], "컷": len(cuts),
                   "콘티(초)": sum(c["sec"] for c in cuts), "소품": ", ".join(dict.fromkeys(c["object"] for c in cuts if c["object"] != "없음"))}
            rows.append(cur)
        if cur is None:
            continue
        names = [b[0]] if is_dialogue(b) else [x.group(1) for x in (re.match(r"([가-힣]{1,6})(?:\([^)]*\))?\s*:", l.strip()) for l in b) if x]
        for n in names:
            n = re.sub(r"\(.*?\)|(내|나)레이션", "", n).strip()
            if n and n not in ("제목", "자막") and n not in cur["말하는 인물"]:
                cur["말하는 인물"].append(n)
    return [{**r, "말하는 인물": ", ".join(r["말하는 인물"])} for r in rows]


# ── PDF ──
class Book(FPDF):
    name = ""

    def footer(self):
        self.set_y(-12)
        self.set_font("N", size=8)
        self.set_text_color(110)
        self.cell(0, 6, f"{self.name}  |  JJ 스타씬  |  {self.page_no()}", align="C")


def make_pdf(p):
    f = Book(format="A4")
    f.name = p["title"] or "제목 없는 작품"
    f.add_font("N", "", str(HERE / "NanumGothic.ttf"))
    f.add_font("N", "B", str(HERE / "NanumGothicBold.ttf"))
    f.set_margins(18, 18)
    f.set_auto_page_break(True, 18)
    ink, gray, red = (29, 40, 49), (95, 108, 118), (198, 47, 37)
    # 글꼴에 없는 이모지 등은 PDF에서 빈칸으로 바꾼다
    have = {}
    for name, file in (("V", "NotoSans.ttf"), ("C", "NotoSansSC.ttf"), ("M", "NotoSansMyanmar.ttf")):  # 베트남어·우즈베크어, 중국어, 미얀마어
        if (HERE / file).exists():
            f.add_font(name, "", str(HERE / file))
    for name in ("N", "V", "C", "M"):
        if name.lower() in f.fonts:
            have[name] = set(f.fonts[name.lower()].cmap)

    anychar = set().union(*have.values()) | {0x200b}
    f.set_fallback_fonts([n for n in ("V", "C", "M") if n in have], exact_match=False)  # 한 문장에 여러 글자가 섞여도 빈칸이 되지 않게 한다
    try:
        import uharfbuzz  # noqa: F401  버마 글자는 앞뒤 글자에 따라 모양이 바뀌어 이 라이브러리가 필요하다
        shaping = True
    except ImportError:
        shaping = False

    def face(s):
        if re.search(r"[က-႟]", s) and "M" in have and not re.search(r"[가-힣]", s):
            return "M"
        if re.search(r"[가-힣]", s) or not any(ord(ch) not in have["N"] and ch.isalpha() for ch in s) and not re.search(r"[一-鿿]", s):
            return "N"
        return next((n for n in (("C", "V") if re.search(r"[一-鿿]", s) else ("V", "C")) if n in have), "N")

    def t(s, size=10.5, bold=False, color=ink, gap=2, w=0, lh=1.6):
        n = face(str(s))
        s = "".join(ch if ch == "\n" or ord(ch) in anychar else " " for ch in str(s))
        burmese = bool(re.search(r"[က-႟]", s))
        if burmese:  # 버마어는 띄어쓰기가 적어 음절 사이에서 줄을 바꿀 수 있게 한다
            s = re.sub(r"(?<=[က-႟])(?<!္)(?=[က-ဪဿ၎](?![့း]?[်္]))", "\u200b", s)
        f.set_text_shaping(burmese and shaping)
        f.set_font(n, "B" if bold and n == "N" else "", size)
        f.set_text_color(*color)
        f.multi_cell(w, size * .3528 * lh, s, align="L", new_x="LMARGIN", new_y="NEXT", wrapmode="CHAR" if " " not in s else "WORD")
        f.ln(gap)

    def head(s):
        if f.get_y() > 240:
            f.add_page()
        t(s, 15, True, gap=0)
        f.set_draw_color(*ink)
        f.line(18, f.get_y() + 1.5, 192, f.get_y() + 1.5)
        f.ln(5)

    def play(text):
        for b in blocks(text):
            if re.match(r"[Ss]#", b[0].strip()):
                if f.get_y() > 245:
                    f.add_page()
                f.ln(3); t(b[0], 11.5, True, gap=2)
                if b[1:]:
                    t("\n".join(b[1:]), gap=3)
            elif is_dialogue(b):
                if f.get_y() > 255:
                    f.add_page()
                f.set_left_margin(52); f.set_right_margin(34); f.set_x(52)
                t(b[0], 10.5, True, gap=0)
                t("\n".join(b[1:]), gap=3)
                f.set_left_margin(18); f.set_right_margin(18); f.set_x(18)
            else:
                t("\n".join(b), gap=3)

    f.add_page()
    if p["cuts"]:
        f.image(io.BytesIO(cut_image(p["cuts"][0])), x=18, y=22, w=174)
        f.set_y(130)
    else:
        f.set_y(80)
    t(p["title"] or "제목 없는 작품", 28, True, lh=1.25)
    if p["logline"]:
        t(p["logline"], 12.5)
    t(f"{p['genre']} · {p['length']}분 · {len(p['cuts'])}컷" + (f" · {p['nick']}" if p["nick"] else ""), 10, color=gray)
    if p["sample"]:
        t(credit(p["title"]), 9, color=gray)

    f.add_page()
    head("기획")
    for a, b in [("주제", "topic"), ("주인공", "hero"), ("원하는 것", "want"), ("방해물", "block"), ("변화", "change"), ("관객", "audience")]:
        if p[b]:
            t(a, 9, True, gray, 0)
            t(p[b], gap=2.5)
    if p["synopsis"]:
        f.ln(3); head("시놉시스"); t(p["synopsis"], gap=4)
    if p["script"]:
        f.add_page(); head("시나리오")
        play(p["script"])
        if p["script_ko"]:
            f.add_page(); head("한국어 대본"); play(p["script_ko"])
        rows = breakdown(p)
        if rows:
            f.add_page(); head("장면 구분표")
            t("시나리오와 콘티에서 자동으로 모은 표입니다. 촬영 순서와 일정은 장소별로 묶어 정하세요.", 9, color=gray)
            f.set_text_color(*ink); f.set_draw_color(150)
            with f.table(col_widths=(13, 52, 24, 44, 11, 17, 33), line_height=5.5, padding=1.2, text_align="LEFT") as tb:
                for r in [list(rows[0])] + [list(map(str, r.values())) for r in rows]:
                    line = tb.row()
                    for c in r:
                        n = face(c)
                        f.set_font(n, size=9)
                        line.cell("".join(ch if ord(ch) in have[n] else " " for ch in c))

    if p["cuts"]:
        f.add_page(); head("콘티와 촬영 계획")
        t(f"콘티에 담은 길이 {sum(c['sec'] for c in p['cuts'])}초", 9, color=gray)
        for i, c in enumerate(p["cuts"], 1):
            lines = [(f"컷 {i} · 장면 {c['scene']} · {c['sec']}초", 10.5, True, ink),
                     (f"{c['size']} / {c['angle']} / {c['move']} / {c['time']}", 9, False, red), (c["action"], 9.5, False, ink)]
            lines += [(a + c[b], 9, False, col) for a, b, col in
                      [("대사  ", "dialogue", ink), ("소리  ", "sound", ink), ("구도 이유  ", "why", gray)] if c[b]]
            def write():
                y0 = f.get_y()
                f.image(io.BytesIO(cut_image(c)), x=18, y=y0, w=76)
                f.set_left_margin(99); f.set_y(y0)
                for s, z, b, col in lines:
                    t(s, z, b, col, 1, lh=1.45)
                f.set_left_margin(18)
                f.set_y(max(f.get_y(), y0 + 43) + 5)
            f.set_font("N", size=9.5)
            need = 12 + sum(4.9 * (len(s) // 26 + 1) + 1 for s, *_ in lines)
            if f.get_y() + max(47, need) > 279:
                f.add_page()
            write()
        f.add_page(); head("AI 영상 프롬프트")
        for i, c in enumerate(p["cuts"], 1):
            if f.get_y() > 250:
                f.add_page()
            t(f"컷 {i}", 10, True, gap=0); t(video_prompt(p, c), 9.5, gap=3)

    s = summary(p)
    if p["ai"] or p["pre"] or p["post"] or p["review"]:
        f.add_page(); head("창작 기록")
        for k in ("시놉시스 수정 %", "시나리오 수정 %"):
            if s[k] is not None:
                t(f"{k[:-2]}: AI 초안에서 {s[k]}% 달라짐")
        if s["AI 제안 컷"]:
            t(f"콘티: AI가 제안한 {s['AI 제안 컷']}컷 가운데 {s['바꾼 컷']}컷을 고치거나 뺌")
        if p["pre"] or p["post"]:
            f.ln(2); t("자기 점검 (5점 만점, 시작 전 / 완성 후)", 10.5, True)
            for i, q in enumerate(CHECKS):
                t(f"{q}:  {p['pre'][i] if p['pre'] else '-'} / {p['post'][i] if p['post'] else '-'}", 9.5, gap=1)
        if p["review"]:
            f.ln(3); t("소감", 10.5, True); t(p["review"])
    return bytes(f.output())
