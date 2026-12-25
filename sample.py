"""앱에 들어 있는 예시 작품 모음. AI를 쓰지 않아도 전체 흐름을 볼 수 있게 한다."""
import jelly
import minwon

SAMPLES = {"나의 민원 일지": minwon.MINWON, "젤리학교": jelly.SAMPLE}
CREDITS = {"나의 민원 일지": minwon.CREDIT, "젤리학교": jelly.CREDIT}
SAMPLE = minwon.MINWON


def credit(title):
    return CREDITS.get(title, "앱에 들어 있는 예시 작품입니다.")
