"""JJ 스타씬: 이야기를 시나리오, 콘티, AI 영상 프롬프트로 잇는 수업용 창작 도구"""
import base64
import hashlib
import html
import json
import re

import pandas as pd
import streamlit as st

import ai
import art
import core
import sketch
from sample import SAMPLE, SAMPLES, credit

st.set_page_config(page_title="JJ 스타씬", page_icon="🎬", layout="wide")

STEPS = ["시작", "이야기", "시나리오", "콘티", "영상 프롬프트", "저장·출력", "창작 기록", "수업 모아보기"]
S = st.session_state
S.setdefault("p", core.blank())
S.setdefault("ver", 0)
S.setdefault("step", STEPS[0])
P = S.p

st.markdown("""<style>
@import url("https://fonts.googleapis.com/css2?family=Gaegu:wght@700&family=Nanum+Pen+Script&display=swap");
.block-container{max-width:1180px;padding-top:3.2rem}
.cover{position:relative;aspect-ratio:1500/960;margin:0 0 6px;background:#fff}
.cover img{position:absolute;height:auto}.cover .bits{inset:0;width:100%}
.say{font-family:Gaegu,"Nanum Pen Script",cursive;color:#38383a;margin:0 0 26px;text-align:center}
.say b{display:block;font-size:clamp(28px,3.6vw,42px);line-height:1.2;font-weight:700;word-break:keep-all}
.say span{font-size:clamp(18px,2vw,22px);line-height:1.4;word-break:keep-all}
.head{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:22px;align-items:center;margin:0 0 22px;padding:0 6px 12px;background:#fff;border-bottom:6px solid #1e88e5;border-radius:0 0 12px 4px/0 0 5px 7px}
.head img{height:118px;width:auto;display:block}
.head h2{word-break:keep-all;font-family:Gaegu,"Nanum Pen Script",cursive;font-weight:700;font-size:clamp(42px,5.2vw,60px);line-height:1;margin:0;padding:0;color:#38383a}
.head dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:0 12px;align-items:baseline;max-width:280px;color:#38383a}
.head dt{font-size:13px}.head dd{margin:0;font-family:Gaegu,cursive;font-weight:700;font-size:21px;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.film{background:#17191b;padding:20px 10px;margin:4px 0 12px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;
background-image:repeating-linear-gradient(90deg,transparent 0 9px,#fff 9px 19px,transparent 19px 28px),repeating-linear-gradient(90deg,transparent 0 9px,#fff 9px 19px,transparent 19px 28px);background-size:100% 8px;background-position:0 6px,0 calc(100% - 6px);background-repeat:no-repeat}
.film img{width:100%;display:block}
.st-key-steps [data-testid="stImage"] img{height:112px;width:auto!important;max-width:none}
@media(max-width:700px){.cover{aspect-ratio:auto;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 14px;align-items:center;margin-bottom:14px}
.cover img{position:static;width:100%!important}.cover img.logo{grid-column:1/4}.cover img.wide{display:none}.cover .camera,.cover .popcorn,.cover .trophy,.cover .tv{padding:0 8%}
.head{grid-template-columns:auto minmax(0,1fr);gap:14px}.head img{height:78px}.head dl{display:none}.head h2{font-size:clamp(34px,10vw,46px)}.st-key-steps [data-testid="stImage"] img{height:92px}}
[data-testid="stBaseButton-primary"]{background:#c62f25;border-color:#c62f25;color:#fff}
[data-testid="stBaseButton-primary"]:hover{background:#a5251c;border-color:#a5251c;color:#fff}
@media(max-width:700px){.sf-strip{grid-template-columns:repeat(2,minmax(0,1fr))}.sf-strip figure:first-child{grid-column:1/3;grid-row:auto}.sf-strip figure:last-child{display:none}.sf-strip figure:nth-child(4){display:none}.sf-strip figcaption{font-size:14px}.sf-hero{padding:24px 16px}}
</style>""", unsafe_allow_html=True)


# ── 공통 도구 ──
def go(step):
    S.step = step


def swap(p, step=None):
    S.p = p
    S.ver += 1
    if step:
        S.step = step


def log(what):
    P["log"].append([core.now(), what])


def field(kind, label, key, store=None, name=None, **kw):
    """입력칸과 작품 데이터를 잇는다. AI가 새 글을 쓰면 ver가 올라가 칸이 새로 그려진다."""
    store = P if store is None else store
    k = f"{name or key}_{S.ver}"
    if k not in S:
        S[k] = store[key]
    store[key] = getattr(st, kind)(label, key=k, **kw)


def run(label, fn):
    """AI를 부르고, 실패하면 쉬운 안내를 보여 준다."""
    try:
        with st.spinner(label):
            return fn()
    except ai.AIError as e:
        st.error(str(e))


def filename(ext):
    return (re.sub(r"[^\w가-힣 -]", "", P["title"]).strip() or "내 작품") + ext


@st.cache_data(max_entries=300, show_spinner=False)
def picture(js):
    return core.cut_image(json.loads(js))


def show_cut(c):
    st.image(picture(json.dumps(c, sort_keys=True)), width="stretch")


@st.cache_data(max_entries=20, show_spinner=False)
def pdf(raw, _p):
    return core.make_pdf(_p)


def scene_head(name):
    """단계마다 슬레이트 모양 제목을 단다."""
    st.markdown(f"""<div class="head"><img alt="" src="{art.uri(art.icon(name))}"><h2>{name}</h2>
<dl><dt>TITLE</dt><dd>{html.escape(P["title"] or "내 첫 작품")}</dd><dt>DIRECTOR</dt><dd>{html.escape(P["nick"] or "나")}</dd></dl></div>""", unsafe_allow_html=True)


# ── 왼쪽 메뉴 ──
with st.sidebar:
    st.subheader("내 작품")
    up = st.file_uploader("이어서 만들기 (저장한 .json 파일)", type="json", key="open_file")
    if up:
        sig = hashlib.md5(up.getvalue()).hexdigest()
        if S.get("opened") != sig:
            S.opened = sig
            try:
                swap(core.load(up.getvalue()), "이야기")
                st.rerun()
            except ValueError as e:
                st.error(str(e))
    st.download_button("지금까지 저장하기", core.dump(P), filename(".json"), "application/json", width="stretch")
    st.caption("새로고침하거나 창을 닫으면 작품이 사라져요. 중간중간 저장해 주세요.")
    with st.expander("AI 연결", expanded=not ai.ready()):
        if ai.secret("GOOGLE_API_KEY"):
            st.write("AI가 연결되어 있어요.")
            if ai.secret("CLASS_CODE"):
                st.text_input("참여 코드", key="class_code", type="password")
        else:
            st.write("공용 AI가 아직 연결되지 않았어요. 예시 보기와 직접 쓰기는 모두 쓸 수 있어요.")
        st.text_input("내 Gemini API 키 (선택)", key="own_key", type="password",
                      help="이 접속에서만 쓰고 작품 파일에 저장하지 않아요. 공용 사용량이 끝났을 때 넣으세요.")
        st.caption(f"이번 접속에서 AI를 {S.get('calls', 0)}회 썼어요.")
    st.caption("무료 Gemini에 넣은 글은 Google의 서비스 개선에 쓰일 수 있어요. 실명, 연락처, 공개 전 원고는 넣지 마세요.")

st.segmented_control("단계", STEPS, key="step", required=True, label_visibility="collapsed")
step = S.step or STEPS[0]
if P["sample"] and step != "시작":
    st.info(f"예시 작품 「{P['title']}」. {credit(P['title'])}")


# ── 시작 ──
if step == "시작":
    st.markdown(art.cover() + '<div class="say"><b>문장을 장면으로, 장면을 샷으로</b><span>전주대학교 영화방송학과 학생을 위한 시나리오·콘티 창작 도구</span></div>', unsafe_allow_html=True)
    with st.container(key="steps"):
        cols = st.columns(4)
        for col, (name, text) in zip(cols, [("이야기", "네 가지 질문에 내가 먼저 답한다"), ("시나리오", "지문, 행동, 대사로 쓴다"),
                                            ("콘티", "샷과 앵글을 고르고 이유를 적는다"), ("영상 프롬프트", "컷마다 영상 AI용 문장을 만든다")]):
            with col:
                st.image(art.icon(name), width="content")
                st.button(name, key=f"go_{name}", on_click=go, args=(name,), width="stretch")
                st.caption(text)
    a, b = st.columns(2)
    with a:
        st.subheader("내 이야기로 시작하기")
        st.write("AI가 먼저 쓰지 않습니다. 네 가지 질문에 내가 먼저 답하면, 그 설정 안에서만 AI가 돕습니다.")
        if P["title"] or P["hero"] or P["script"]:
            st.button("하던 작품 계속하기", type="primary", on_click=go, args=("이야기",))
            sure = st.checkbox("지금 작품을 지우고 새로 만들기")
            st.button("새 작품", disabled=not sure, on_click=lambda: swap(core.blank(), "이야기"))
        else:
            st.button("새 작품 만들기", type="primary", on_click=go, args=("이야기",))
    with b:
        st.subheader("완성된 예시 먼저 보기")
        shots = [base64.b64encode(picture(json.dumps(core.clean_cut(SAMPLE["cuts"][n]), sort_keys=True))).decode() for n in (5, 9, 10)]
        st.markdown('<div class="film">' + "".join(f'<img alt="「나의 민원 일지」 콘티" src="data:image/png;base64,{x}">' for x in shots) + "</div>", unsafe_allow_html=True)
        st.write("소설이 시나리오와 콘티로 바뀌는 과정을 봅니다. AI 사용량이 줄지 않아요.")
        pick = st.radio("예시 고르기", list(SAMPLES), captions=["출간 소설을 각색한 드라마", "실제 촬영된 어린이 판타지"], label_visibility="collapsed")
        mine = bool((P["title"] or P["hero"] or P["script"]) and not P["sample"])
        ok = st.checkbox("하던 작품을 닫고 예시 열기") if mine else True
        st.button("예시 작품 열기", disabled=not ok, on_click=lambda: swap(core.from_sample(SAMPLES[pick]), "콘티"))
    st.caption("수업을 위해 교수자가 만든 도구이며, 전주대학교의 공식 서비스가 아닙니다.")

# ── 이야기 ──
elif step == "이야기":
    scene_head("이야기")
    if not P["sample"] and not P["pre"]:
        with st.expander("시작 전 자기 점검 (1분)", expanded=not P["hero"]):
            st.caption("완성한 뒤 같은 문항에 다시 답해서 무엇이 늘었는지 비교합니다. 1 전혀 아니다, 5 매우 그렇다")
            with st.form("pre"):
                v = [st.slider(q, 1, 5, 3, key=f"pre{i}_{S.ver}") for i, q in enumerate(core.CHECKS)]
                if st.form_submit_button("점검 저장"):
                    P["pre"] = v
                    log("시작 전 자기 점검")
                    st.rerun()
    a, b, c = st.columns([3, 2, 1])
    with a: field("text_input", "작품 제목", "title", max_chars=60)
    with b: field("selectbox", "장르", "genre", options=core.GENRES)
    with c: field("number_input", "길이(분)", "length", min_value=1, max_value=15)
    a, b = st.columns(2)
    with a: field("text_input", "주제: 이 이야기로 하고 싶은 말", "topic", max_chars=300)
    with b: field("text_input", "누가 보나요? (관객)", "audience", max_chars=100)
    st.subheader("네 가지 질문")
    a, b = st.columns(2)
    with a:
        field("text_area", "누구의 이야기인가요?", "hero", max_chars=300, placeholder="이름, 나이, 이 사람의 버릇이나 결핍")
        field("text_area", "무엇이 막고 있나요?", "block", max_chars=300, placeholder="사람, 상황, 시간, 혹은 자기 자신")
    with b:
        field("text_area", "무엇을 간절히 원하나요?", "want", max_chars=300, placeholder="화면에 보이는 구체적인 목표")
        field("text_area", "끝에서 무엇이 달라지나요?", "change", max_chars=300, placeholder="처음과 다른 선택이나 표정")
    full = all(P[k].strip() for k in ("hero", "want", "block", "change"))
    if not full:
        st.info("네 가지에 모두 답하면 AI 질문 받기와 다음 단계의 초안 쓰기가 열려요.")
    if st.button("AI에게 질문 받기", disabled=not full, help="답을 써 주지 않고, 더 생각할 질문 세 개를 돌려줘요."):
        r = run("이야기를 읽고 질문을 고르고 있어요...", lambda: ai.coach(P))
        if r:
            P["coach"] = r.model_dump()
            log("AI 질문 받음")
    if P["coach"]:
        with st.container(border=True):
            st.write("**좋은 점**  ", P["coach"]["good"])
            for q in P["coach"]["questions"]:
                st.write("**" + q["question"].replace("*", "") + "**")
                st.caption(q["why"])
    field("text_area", "내 메모: 질문에 대한 답, 떠오른 장면이나 대사", "memo", max_chars=1500, height=110)
    st.button("다음: 시나리오", type="primary", on_click=go, args=("시나리오",))

# ── 시나리오 ──
elif step == "시나리오":
    scene_head("시나리오")
    full = all(P[k].strip() for k in ("hero", "want", "block", "change"))
    if not full:
        st.info("AI 초안은 '이야기'의 네 가지 질문에 모두 답해야 쓸 수 있어요. 직접 쓰는 것은 지금도 됩니다.")
    st.subheader("시놉시스")
    if st.button("AI 초안 다시 쓰기" if P["synopsis"] else "AI 초안 쓰기", key="b_syn", disabled=not full,
                 help="지금 적힌 로그라인과 시놉시스를 바꿉니다." if P["synopsis"] else None):
        r = run("시놉시스를 쓰고 있어요...", lambda: ai.synopsis(P))
        if r:
            P["logline"], P["synopsis"] = r.logline[:400], r.synopsis[:4000]
            P["ai"]["synopsis"] = P["synopsis"]
            log("AI 시놉시스 초안")
            swap(P)
            st.rerun()
    field("text_area", "로그라인 (한 문장 줄거리)", "logline", max_chars=400, height=80)
    field("text_area", "시놉시스", "synopsis", max_chars=4000, height=240)
    n = core.changed(P["ai"].get("synopsis"), P["synopsis"])
    if n is not None:
        st.caption(f"AI 초안에서 {n}% 달라졌어요.")
    st.subheader("시나리오")
    if st.button("AI 초안 다시 쓰기 " if P["script"] else "AI 초안 쓰기 ", key="b_scr", disabled=not (full and P["synopsis"].strip()),
                 help="지금 적힌 시나리오를 바꿉니다." if P["script"] else "시놉시스가 있어야 쓸 수 있어요."):
        r = run("장면을 나누고 대사를 쓰고 있어요...", lambda: ai.script(P))
        if r:
            P["script"] = P["ai"]["script"] = r.script[:15000]
            log("AI 시나리오 초안")
            swap(P)
            st.rerun()
    field("text_area", "시나리오 본문", "script", max_chars=15000, height=460,
          placeholder="S#1. 장소 / 낮\n\n화면에 보이는 행동\n\n인물 이름\n대사")
    n = core.changed(P["ai"].get("script"), P["script"])
    if n is not None:
        st.caption(f"AI 초안에서 {n}% 달라졌어요.")
    rows = core.breakdown(P)
    if rows:
        st.subheader("장면 구분표")
        st.caption("시나리오의 'S#번호. 장소 / 시간'과 콘티를 읽어 자동으로 모읍니다. 장소별로 묶으면 촬영 순서를 짤 수 있어요.")
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    with st.expander("고칠 때 확인할 것"):
        st.markdown("- 주인공이 원하는 것이 첫 장면에서 보이나요?\n- 감정을 말로 설명한 대사가 있나요? 행동으로 바꿔 보세요.\n"
                    "- 대사를 소리 내어 읽었을 때 그 인물의 말처럼 들리나요?\n- 우리가 실제로 구할 수 있는 장소와 소품인가요?\n- 없어도 이야기가 통하는 장면이 있나요?")
    st.button("다음: 콘티", type="primary", on_click=go, args=("콘티",))

# ── 콘티 ──
elif step == "콘티":
    scene_head("콘티")
    a, b = st.columns([3, 1])
    with a: field("text_input", "화면 분위기", "look_ko", max_chars=200, placeholder="예: 차분한 다큐 느낌, 낮은 채도")
    with b: count = st.number_input("컷 수", 3, 16, 8)
    sure = st.checkbox("지금 콘티를 지우고 새로 나누기") if P["cuts"] else True
    if st.button("시나리오를 콘티로 나누기", disabled=not (P["script"].strip() and sure),
                 help=None if P["script"].strip() else "시나리오가 있어야 나눌 수 있어요."):
        r = run("장면을 샷으로 나누고 있어요. 30초쯤 걸릴 수 있어요...", lambda: ai.board(P, count))
        if r:
            P["cuts"] = [core.clean_cut(c.model_dump()) for c in r.cuts[:core.MAX_CUTS]]
            P["look_en"], P["cast_en"] = r.look_en[:500], r.cast_en[:800]
            P["ai"]["cuts"] = [dict(c) for c in P["cuts"]]
            log(f"AI 콘티 초안 {len(P['cuts'])}컷")
            swap(P)
            st.rerun()
    if P["cuts"]:
        st.caption(f"{len(P['cuts'])}컷, {sum(c['sec'] for c in P['cuts'])}초 분량을 담았어요. "
                   "그림은 샷 크기, 앵글, 움직임 값에 맞춰 앱이 직접 그립니다. 값을 바꾸면 그림도 바로 바뀌어요.")

    def move_cut(i, d):
        P["cuts"].insert(i + d, P["cuts"].pop(i)); S.ver += 1

    def drop_cut(i):
        P["cuts"].pop(i); log(f"컷 {i + 1} 삭제"); S.ver += 1

    for i, c in enumerate(P["cuts"]):
        with st.container(border=True):
            a, b = st.columns([5, 6], gap="medium")
            with b:
                x = st.columns(3)
                with x[0]: field("selectbox", "샷 크기", "size", c, f"size{i}", options=sketch.SIZES)
                with x[1]: field("selectbox", "앵글", "angle", c, f"angle{i}", options=sketch.ANGLES)
                with x[2]: field("selectbox", "카메라 움직임", "move", c, f"move{i}", options=sketch.MOVES)
                field("text_area", "화면", "action", c, f"action{i}", height=80, max_chars=1000)
                field("text_input", "대사", "dialogue", c, f"dialogue{i}", max_chars=1000)
                field("text_input", "소리", "sound", c, f"sound{i}", max_chars=1000)
                field("text_area", "이 구도를 고른 이유", "why", c, f"why{i}", height=80, max_chars=1000)
            with st.expander(f"컷 {i + 1} 자세히: 장소, 인물, 길이, 그림 바꾸기"):
                x = st.columns(4)
                with x[0]:
                    field("text_input", "장면 번호", "scene", c, f"scene{i}", max_chars=10)
                    field("number_input", "길이(초)", "sec", c, f"sec{i}", min_value=1, max_value=60)
                with x[1]:
                    field("selectbox", "장소", "place", c, f"place{i}", options=sketch.PLACES)
                    field("selectbox", "시간", "time", c, f"time{i}", options=sketch.TIMES)
                with x[2]:
                    field("selectbox", "인물 수", "people", c, f"people{i}", options=[0, 1, 2, 3, 4, 5])
                    field("selectbox", "인물 나이", "age", c, f"age{i}", options=sketch.AGES)
                    field("selectbox", "표정", "mood", c, f"mood{i}", options=sketch.MOODS)
                    field("selectbox", "자세", "pose", c, f"pose{i}", options=sketch.POSES)
                    field("selectbox", "위치", "position", c, f"position{i}", options=sketch.POSITIONS)
                with x[3]:
                    field("selectbox", "소품", "object", c, f"object{i}", options=sketch.OBJECTS)
                    field("selectbox", "효과", "effect", c, f"effect{i}", options=sketch.EFFECTS)
                    field("selectbox", "머리", "hair", c, f"hair{i}", options=sketch.HAIRS)
                    field("selectbox", "착용·행동", "gear", c, f"gear{i}", options=sketch.GEARS)
                field("text_area", "영어 장면 묘사 (영상 프롬프트에 들어가요)", "prompt_en", c, f"prompt{i}", height=80, max_chars=1000)
                pic = st.file_uploader("직접 그린 그림, 현장 사진, 다른 AI로 만든 이미지 넣기", type=["png", "jpg", "jpeg", "webp"], key=f"pic{i}_{S.ver}")
                if pic and S.get(f"seen{i}_{S.ver}") != pic.file_id:
                    try:
                        c["img"] = core.shrink(pic.getvalue())
                        S[f"seen{i}_{S.ver}"] = pic.file_id
                        log(f"컷 {i + 1} 그림 교체")
                    except Exception:
                        st.error("이 그림 파일은 열 수 없어요. PNG나 JPG로 바꿔 주세요.")
                x = st.columns(5)
                if ai.secret("IMAGE_MODEL") and x[0].button("AI 이미지", key=f"gen{i}_{S.ver}"):
                    raw = run("이미지를 만들고 있어요...", lambda: ai.image("Film storyboard still. " + core.video_prompt(P, c)))
                    if raw:
                        c["img"] = core.shrink(raw)
                        log(f"컷 {i + 1} AI 이미지")
                if c["img"] and x[1].button("스케치로 되돌리기", key=f"undo{i}_{S.ver}"):
                    c["img"] = ""
                x[2].button("위로", key=f"up{i}_{S.ver}", disabled=i == 0, on_click=move_cut, args=(i, -1))
                x[3].button("아래로", key=f"dn{i}_{S.ver}", disabled=i == len(P["cuts"]) - 1, on_click=move_cut, args=(i, 1))
                x[4].button("컷 삭제", key=f"del{i}_{S.ver}", on_click=drop_cut, args=(i,))
            with a:
                st.markdown(f"**컷 {i + 1}** · 장면 {c['scene']} · {c['sec']}초")
                show_cut(c)

    def add_cut():
        last = P["cuts"][-1]["scene"] if P["cuts"] else "1"
        P["cuts"].append({**core.NEW_CUT, "scene": last}); log("컷 추가"); S.ver += 1

    x = st.columns([1, 1, 4])
    x[0].button("컷 추가", on_click=add_cut, disabled=len(P["cuts"]) >= core.MAX_CUTS)
    x[1].button("다음: 프롬프트", type="primary", on_click=go, args=("영상 프롬프트",))

# ── 영상 프롬프트 ──
elif step == "영상 프롬프트":
    scene_head("영상 프롬프트")
    if not P["cuts"]:
        st.info("콘티를 먼저 만들면 컷마다 프롬프트가 자동으로 나와요.")
        st.button("콘티로 가기", on_click=go, args=("콘티",))
    else:
        st.write("컷마다 복사해서 쓰는 영상 AI에 붙여 넣으세요. 인물과 화풍 설명이 모든 컷에 똑같이 들어가 컷이 바뀌어도 같은 작품처럼 보이도록 돕습니다.")
        a, b = st.columns(2)
        with a: field("text_area", "인물 고정 묘사 (영어)", "cast_en", height=110, max_chars=800)
        with b: field("text_area", "화풍과 조명 (영어)", "look_en", height=110, max_chars=500)
        for i, c in enumerate(P["cuts"], 1):
            a, b = st.columns([1, 3], gap="medium")
            with a: show_cut(c)
            with b:
                st.markdown(f"**컷 {i}** · {c['size']} · {c['move']} · {c['sec']}초")
                st.code(core.video_prompt(P, c), language=None, wrap_lines=True)
                if not c["prompt_en"].strip():
                    st.caption("영어 장면 묘사가 비어 있어 한국어 설명을 넣었어요. '콘티'의 컷 자세히에서 채울 수 있어요.")
        st.download_button("프롬프트 전체 받기 (.txt)", "\n\n".join(f"[컷 {i}]\n{core.video_prompt(P, c)}" for i, c in enumerate(P["cuts"], 1)),
                           filename(" 영상 프롬프트.txt"))
        st.button("다음: 저장·출력", type="primary", on_click=go, args=("저장·출력",))

# ── 저장·출력 ──
elif step == "저장·출력":
    scene_head("저장·출력")
    have = [("기획", bool(P["hero"])), ("시놉시스", bool(P["synopsis"])), ("시나리오", bool(P["script"])), ("콘티", bool(P["cuts"]))]
    lack = [a for a, b in have if not b]
    if lack:
        st.info("아직 비어 있는 부분: " + ", ".join(lack) + ". 지금 있는 내용만으로도 출력할 수 있어요.")
    a, b, c = st.columns(3)
    with a:
        st.subheader("제작 노트 PDF")
        st.write("기획, 시나리오, 콘티, 촬영 계획, 프롬프트, 창작 기록을 한 권으로 묶습니다.")
        if st.button("PDF 만들기", type="primary"):
            S.pdf_for = S.ver, core.dump(P)[60:]
        raw = core.dump(P)[60:]
        if S.get("pdf_for") == (S.ver, raw):
            with st.spinner("PDF를 묶고 있어요..."):
                data = pdf(raw, P)
            st.download_button("PDF 받기", data, filename(" 제작 노트.pdf"), "application/pdf")
    with b:
        st.subheader("작품 파일")
        st.write("나중에 이어서 고치거나 교수님께 제출할 때 씁니다. 왼쪽 메뉴에서 다시 열 수 있어요.")
        st.download_button("작품 파일 받기 (.json)", core.dump(P), filename(".json"), "application/json")
    with c:
        st.subheader("시나리오 글")
        st.write("한글이나 워드에 붙여 넣을 수 있는 텍스트입니다.")
        st.download_button("시나리오 받기 (.txt)", f"{P['title']}\n\n{P['script']}".encode("utf-8-sig"), filename(" 시나리오.txt"), "text/plain")

# ── 창작 기록 ──
elif step == "창작 기록":
    scene_head("창작 기록")
    st.write("AI가 쓴 초안과 지금 작품을 비교해 내가 무엇을 바꿨는지 보여 줍니다. 숫자는 글자가 달라진 정도이고 작품의 점수가 아닙니다.")
    s = core.summary(P)
    a, b, c = st.columns(3)
    show = lambda v, u: "초안 없음" if v is None else f"{v}{u}"
    a.metric("시놉시스에서 바뀐 정도", show(s["시놉시스 수정 %"], "%"))
    b.metric("시나리오에서 바뀐 정도", show(s["시나리오 수정 %"], "%"))
    c.metric("고치거나 뺀 AI 컷", "초안 없음" if s["AI 제안 컷"] is None else f"{s['바꾼 컷']} / {s['AI 제안 컷']}")
    st.subheader("완성 후 자기 점검")
    if P["sample"]:
        st.caption("예시 작품에는 점검 결과가 없어요. 내 작품을 만들면 기록할 수 있습니다.")
    else:
        field("text_input", "닉네임 (실명 대신)", "nick", max_chars=30)
        with st.form("post"):
            v = [st.slider(q, 1, 5, (P["post"] or P["pre"] or [3] * 5)[i], key=f"post{i}_{S.ver}") for i, q in enumerate(core.CHECKS)]
            r = st.text_area("소감: AI와 만들면서 도움이 된 점, 불편했던 점", P["review"], max_chars=1000, key=f"rev_{S.ver}")
            if st.form_submit_button("점검 저장"):
                P["post"], P["review"] = v, r
                log("완성 후 자기 점검")
                st.success("저장했어요. '저장·출력'에서 작품 파일을 받아 교수님께 제출하세요.")
        if P["pre"] and P["post"]:
            st.dataframe(pd.DataFrame({"문항": core.CHECKS, "시작 전": P["pre"], "완성 후": P["post"],
                                       "변화": [y - x for x, y in zip(P["pre"], P["post"])]}), hide_index=True, width="stretch")
    if P["log"]:
        st.subheader("작업 순서")
        st.dataframe(pd.DataFrame(P["log"], columns=["시각", "한 일"]), hide_index=True, width="stretch")

# ── 수업 모아보기 ──
else:
    scene_head("수업 모아보기")
    st.write("학생들이 낸 작품 파일(.json)을 한꺼번에 올리면 결과를 표로 모읍니다. 올린 파일은 이 화면에서만 읽고 서버에 저장하지 않습니다.")
    files = st.file_uploader("작품 파일 여러 개 올리기", type="json", accept_multiple_files=True)
    rows, bad, seen, pre, post = [], [], set(), [], []
    for f in files or []:
        h = hashlib.md5(f.getvalue()).hexdigest()
        try:
            p = core.load(f.getvalue())
        except ValueError:
            bad.append(f.name)
            continue
        if h in seen or p["sample"]:
            bad.append(f.name + (" (예시 작품)" if p["sample"] else " (중복)"))
            continue
        seen.add(h)
        rows.append(core.summary(p))
        if p["pre"] and p["post"]:
            pre.append(p["pre"]); post.append(p["post"])
    if bad:
        st.warning("집계에서 뺀 파일: " + ", ".join(bad))
    if rows:
        df = pd.DataFrame(rows)
        a, b, c = st.columns(3)
        a.metric("모인 작품", f"{len(df)}편")
        m = pd.to_numeric(df["시나리오 수정 %"]).mean()
        b.metric("시나리오 평균 수정", "초안 없음" if pd.isna(m) else f"{m:.0f}%")
        c.metric("사전·사후 모두 응답", f"{len(pre)}명")
        if pre:
            x, y = pd.DataFrame(pre).mean(), pd.DataFrame(post).mean()
            st.subheader(f"자기 점검 평균 (응답 {len(pre)}명, 5점 만점)")
            st.dataframe(pd.DataFrame({"문항": core.CHECKS, "시작 전": x.round(2), "완성 후": y.round(2), "변화": (y - x).round(2)}),
                         hide_index=True, width="stretch")
            if len(pre) < 10:
                st.caption("응답이 10명보다 적으니 평균만 내세우지 말고 인원과 소감을 함께 적으세요.")
        st.subheader("작품별 결과")
        st.dataframe(df, hide_index=True, width="stretch")
        # 엑셀에서 수식으로 실행되지 않도록 막는다
        safe = df.map(lambda v: "'" + v if isinstance(v, str) and v[:1] in "=+-@\t" else v)
        st.download_button("표 받기 (.csv)", safe.to_csv(index=False).encode("utf-8-sig"), "수업 결과.csv", "text/csv")
