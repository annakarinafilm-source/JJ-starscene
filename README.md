# JJ 스타씬

전주대학교 영화방송학과 학생을 위한 시나리오·콘티 창작 도구입니다. 수업을 위해 만들었으며 대학 공식 서비스가 아닙니다.

내 이야기를 시나리오, 콘티, AI 영상 프롬프트로 잇는 수업용 창작 도구입니다. 책길과 같은 방식(GitHub + Streamlit + Gemini)으로 배포합니다.

## 인터넷에 올리기

1. GitHub에서 새 저장소를 만듭니다. 이름 예: `JJ-starscene`
2. **Add file → Upload files**를 누르고, 압축을 푼 폴더 **안의 파일을 모두** 끌어다 놓은 뒤 **Commit changes**를 누릅니다. zip 파일 그대로 올리면 작동하지 않습니다.
3. https://share.streamlit.io 에서 **Create app**을 누르고 방금 만든 저장소를 고릅니다. Main file path는 `app.py`입니다.
4. **Advanced settings → Secrets**에 아래를 넣고 **Deploy**를 누릅니다.

```
GOOGLE_API_KEY = "새로 발급한 Gemini 키"
```

키는 Secrets에만 넣으세요. GitHub 파일이나 채팅에는 적지 마세요.

`.streamlit` 폴더가 보이지 않거나 올라가지 않아도 앱은 작동합니다. 색만 기본값으로 나옵니다.

## 선택 설정 (Secrets에 한 줄씩 추가)

| 이름 | 하는 일 |
|---|---|
| `CLASS_CODE = "원하는코드"` | 이 코드를 넣은 사람만 공용 AI를 쓸 수 있습니다. 심사위원에게 코드를 함께 알려 주세요. |
| `GEMINI_MODEL = "gemini-flash-lite-latest"` | 가장 먼저 쓸 모델을 정합니다. |
| `IMAGE_MODEL = "gemini-3.1-flash-lite-image"` | 컷마다 'AI 이미지' 버튼이 생깁니다. **무료가 아니며** 결제가 연결된 키가 필요합니다. |

## 배포한 뒤 확인하기

1. '예시 작품 열기'로 콘티 그림과 PDF가 나오는지 봅니다.
2. 새 작품에서 'AI에게 질문 받기'를 한 번 눌러 AI가 연결됐는지 봅니다.
3. 시놉시스, 시나리오, 콘티를 한 번씩 만들고 저장한 뒤, 저장 파일이 다시 열리는지 봅니다.

작품 하나에 AI를 보통 4회 씁니다. 한 모델의 하루 무료 횟수를 다 쓰면 다음 모델로 자동으로 넘어갑니다.

## 파일

| 파일 | 내용 |
|---|---|
| `app.py` | 화면 |
| `ai.py` | Gemini 지시문과 연결 |
| `art.py` | 표지와 단계별 크레용 그림 |
| `ink.py` | 콘티의 먹선 |
| `sketch.py` | 콘티 그림을 그리는 코드 |
| `lang.py` | 한국어·영어·중국어·베트남어·미얀마어·우즈베크어 화면 글 |
| `core.py` | 저장, 창작 기록, PDF |
| `sample.py` | 예시 작품 목록 |
| `minwon.py` | 대표 예시 「나의 민원 일지」. 글의 저작권은 최현경에게 있습니다 |
| `jelly.py` | 두 번째 예시 '젤리학교' (성과 학교 이름은 뺐습니다) |
| `NanumGothic*.ttf` | 나눔고딕 (SIL Open Font License) |
| `NotoSans.ttf`, `NotoSansSC.ttf`, `NotoSansMyanmar.ttf` | PDF의 베트남어·우즈베크어, 중국어, 미얀마어 글꼴 (SIL Open Font License) |
