"""화면 언어. 한국어 문장을 열쇠로 쓰고, 번역이 없으면 한국어를 그대로 보여 준다."""
import streamlit as st

LANGS = {"ko": "한국어", "en": "English", "zh": "中文", "vi": "Tiếng Việt", "my": "မြန်မာ", "uz": "Oʻzbekcha"}
AI_NAME = {"ko": "한국어", "en": "영어(English)", "zh": "중국어 간체(简体中文)", "vi": "베트남어(Tiếng Việt)",
           "my": "미얀마어(မြန်မာဘာသာ, 유니코드)", "uz": "우즈베크어 라틴 문자(Oʻzbekcha)"}

# 한국어 | English | 中文 | Tiếng Việt | မြန်မာ | Oʻzbekcha
_TABLE = """
시작|Start|开始|Bắt đầu|စတင်ရန်|Boshlash
이야기|Story|故事|Câu chuyện|ဇာတ်လမ်း|Hikoya
시나리오|Screenplay|剧本|Kịch bản|ဇာတ်ညွှန်း|Ssenariy
콘티|Storyboard|分镜|Storyboard|စတိုရီဘုတ်|Storibord
영상 프롬프트|Video prompts|视频提示词|Prompt video|ဗီဒီယို prompt|Video prompt
저장·출력|Save & export|保存·导出|Lưu & xuất|သိမ်းရန်·ထုတ်ရန်|Saqlash va eksport
창작 기록|Creative log|创作记录|Nhật ký sáng tác|ဖန်တီးမှု မှတ်တမ်း|Ijod jurnali
수업 모아보기|For the professor|教师汇总|Dành cho giảng viên|ဆရာ/ဆရာမအတွက်|Oʻqituvchi uchun
단계|Step|步骤|Bước|အဆင့်|Bosqich
내 작품|My project|我的作品|Tác phẩm của tôi|ကျွန်ုပ်၏ လက်ရာ|Mening asarim
내 첫 작품|My first project|我的第一部作品|Tác phẩm đầu tay|ကျွန်ုပ်၏ ပထမဆုံး လက်ရာ|Mening birinchi asarim
나|Me|我|Tôi|ကျွန်ုပ်|Men
이어서 만들기 (저장한 .json 파일)|Continue (open your saved .json file)|继续创作（打开保存的 .json 文件）|Tiếp tục (mở tệp .json đã lưu)|ဆက်လုပ်ရန် (သိမ်းထားသော .json ဖိုင်)|Davom ettirish (saqlangan .json fayl)
지금까지 저장하기|Save my work so far|保存目前的作品|Lưu bài làm đến đây|ယခုအထိ သိမ်းရန်|Hozirgacha qilinganini saqlash
새로고침하거나 창을 닫으면 작품이 사라져요. 중간중간 저장해 주세요.|Your work disappears if you refresh or close this page. Save often.|刷新或关闭页面后作品会消失，请随时保存。|Bài làm sẽ mất nếu bạn tải lại hoặc đóng trang. Hãy lưu thường xuyên.|စာမျက်နှာကို refresh လုပ်လျှင် သို့မဟုတ် ပိတ်လျှင် လက်ရာ ပျောက်သွားပါမည်။ မကြာခဏ သိမ်းပါ။|Sahifani yangilasangiz yoki yopsangiz, ishingiz yoʻqoladi. Tez-tez saqlab turing.
AI 연결|AI connection|AI 连接|Kết nối AI|AI ချိတ်ဆက်မှု|AI ulanishi
AI가 연결되어 있어요.|The AI is connected.|AI 已连接。|AI đã được kết nối.|AI ချိတ်ဆက်ပြီးပါပြီ။|AI ulangan.
참여 코드|Class code|参与代码|Mã lớp học|အတန်းကုဒ်|Dars kodi
공용 AI가 아직 연결되지 않았어요. 예시 보기와 직접 쓰기는 모두 쓸 수 있어요.|The shared AI is not connected yet. You can still view the examples and write on your own.|公用 AI 尚未连接。您仍可以查看示例并自行写作。|AI dùng chung chưa được kết nối. Bạn vẫn có thể xem ví dụ và tự viết.|အများသုံး AI ကို မချိတ်ဆက်ရသေးပါ။ နမူနာကြည့်ခြင်းနှင့် ကိုယ်တိုင်ရေးခြင်းတို့ကို လုပ်နိုင်ပါသည်။|Umumiy AI hali ulanmagan. Namunalarni koʻrish va oʻzingiz yozish mumkin.
내 Gemini API 키 (선택)|My Gemini API key (optional)|我的 Gemini API 密钥（可选）|Khóa API Gemini của tôi (không bắt buộc)|ကျွန်ုပ်၏ Gemini API key (မဖြည့်လည်းရ)|Mening Gemini API kalitim (ixtiyoriy)
이 접속에서만 쓰고 작품 파일에 저장하지 않아요. 공용 사용량이 끝났을 때 넣으세요.|Used only in this session and never saved in your project file. Use it when the shared limit runs out.|仅在本次访问中使用，不会保存到作品文件。公用额度用完时再填写。|Chỉ dùng trong phiên này và không lưu vào tệp tác phẩm. Hãy nhập khi hết lượt dùng chung.|ယခုဝင်ရောက်မှုတွင်သာ သုံးပြီး လက်ရာဖိုင်ထဲ မသိမ်းပါ။ အများသုံး အကြိမ်ရေ ကုန်သွားသောအခါ ထည့်ပါ။|Faqat shu kirishda ishlatiladi va asar fayliga saqlanmaydi. Umumiy limit tugaganda kiriting.
이번 접속에서 AI를 {n}회 썼어요.|You have used the AI {n} times in this session.|本次访问已使用 AI {n} 次。|Bạn đã dùng AI {n} lần trong phiên này.|ယခုဝင်ရောက်မှုတွင် AI ကို {n} ကြိမ် သုံးပြီးပါပြီ။|Bu kirishda AI {n} marta ishlatildi.
무료 Gemini에 넣은 글은 Google의 서비스 개선에 쓰일 수 있어요. 실명, 연락처, 공개 전 원고는 넣지 마세요.|Text sent to the free Gemini service may be used to improve Google's services. Do not enter real names, contact details or unpublished manuscripts.|输入免费 Gemini 的文字可能被用于改进 Google 服务。请勿输入真实姓名、联系方式或未公开的稿件。|Nội dung gửi đến Gemini miễn phí có thể được dùng để cải thiện dịch vụ của Google. Đừng nhập tên thật, thông tin liên lạc hoặc bản thảo chưa công bố.|အခမဲ့ Gemini သို့ ပို့သောစာကို Google ၏ ဝန်ဆောင်မှု တိုးတက်စေရန် အသုံးပြုနိုင်ပါသည်။ အမည်ရင်း၊ ဆက်သွယ်ရန်အချက်အလက်၊ မထုတ်ဝေရသေးသော စာမူတို့ကို မထည့်ပါနှင့်။|Bepul Gemini’ga yuborilgan matn Google xizmatlarini yaxshilash uchun ishlatilishi mumkin. Haqiqiy ism, aloqa maʼlumotlari yoki eʼlon qilinmagan qoʻlyozmani kiritmang.
예시 작품은 한국어로 되어 있어요.|The example project is written in Korean.|示例作品为韩语。|Tác phẩm mẫu được viết bằng tiếng Hàn.|နမူနာလက်ရာကို ကိုရီးယားဘာသာဖြင့် ရေးထားပါသည်။|Namuna asar koreys tilida yozilgan.
문장을 장면으로, 장면을 샷으로|From sentence to scene, from scene to shot|从文字到场景，从场景到镜头|Từ câu chữ thành cảnh, từ cảnh thành cú máy|စာကြောင်းမှ မြင်ကွင်းသို့၊ မြင်ကွင်းမှ ရှော့သို့|Jumladan sahnaga, sahnadan kadrga
전주대학교 영화방송학과 학생을 위한 시나리오·콘티 창작 도구|A screenplay and storyboard tool for students of Film and Broadcasting at Jeonju University|为全州大学电影广播专业学生打造的剧本与分镜创作工具|Công cụ sáng tác kịch bản và storyboard cho sinh viên ngành Điện ảnh - Truyền hình, Đại học Jeonju|ဂျွန်ဂျူးတက္ကသိုလ် ရုပ်ရှင်နှင့် ရုပ်သံဌာန ကျောင်းသားများအတွက် ဇာတ်ညွှန်းနှင့် စတိုရီဘုတ် ဖန်တီးရေး ကိရိယာ|Chonju universiteti kino va teleradio talabalari uchun ssenariy va storibord yaratish vositasi
네 가지 질문에 내가 먼저 답한다|I answer four questions first|先由我回答四个问题|Tôi trả lời bốn câu hỏi trước|မေးခွန်းလေးခုကို ကိုယ်တိုင် အရင်ဖြေသည်|Avval toʻrtta savolga oʻzim javob beraman
지문, 행동, 대사로 쓴다|Write in action lines and dialogue|用动作描写和对白来写|Viết bằng mô tả hành động và lời thoại|လှုပ်ရှားမှုဖော်ပြချက်နှင့် စကားပြောဖြင့် ရေးသည်|Harakat tavsifi va dialog bilan yozaman
샷과 앵글을 고르고 이유를 적는다|Choose shots and angles, and say why|选择景别和角度，并写下理由|Chọn cỡ cảnh, góc máy và ghi lý do|ရှော့နှင့် ထောင့်ကို ရွေးပြီး အကြောင်းရင်း ရေးသည်|Kadr va rakursni tanlab, sababini yozaman
컷마다 영상 AI용 문장을 만든다|Get a video-AI prompt for each shot|为每个镜头生成视频 AI 提示词|Tạo câu lệnh cho AI video theo từng cú máy|ရှော့တိုင်းအတွက် ဗီဒီယို AI သုံးစာကြောင်း ဖန်တီးသည်|Har bir kadr uchun video AI matnini tayyorlayman
내 이야기로 시작하기|Start with my own story|从我的故事开始|Bắt đầu với câu chuyện của tôi|ကျွန်ုပ်၏ ဇာတ်လမ်းဖြင့် စတင်ရန်|Oʻz hikoyam bilan boshlash
AI가 먼저 쓰지 않습니다. 네 가지 질문에 내가 먼저 답하면, 그 설정 안에서만 AI가 돕습니다.|The AI does not write first. You answer four questions, and the AI helps only within what you decided.|AI 不会先动笔。您先回答四个问题，AI 只在您的设定范围内提供帮助。|AI không viết trước. Bạn trả lời bốn câu hỏi trước, sau đó AI chỉ hỗ trợ trong phạm vi bạn đã đặt ra.|AI က အရင်မရေးပါ။ မေးခွန်းလေးခုကို သင်အရင်ဖြေပြီးမှ သင်သတ်မှတ်ထားသည့် ဘောင်အတွင်း၌သာ AI က ကူညီပါသည်။|AI birinchi boʻlib yozmaydi. Avval toʻrtta savolga siz javob berasiz, keyin AI faqat siz belgilagan doirada yordam beradi.
하던 작품 계속하기|Continue my project|继续我的作品|Tiếp tục tác phẩm đang làm|လုပ်လက်စ လက်ရာကို ဆက်လုပ်ရန်|Ishimni davom ettirish
지금 작품을 지우고 새로 만들기|Delete this project and start over|删除当前作品并重新开始|Xóa tác phẩm hiện tại và làm mới|ယခုလက်ရာကို ဖျက်ပြီး အသစ်လုပ်ရန်|Joriy asarni oʻchirib, yangidan boshlash
새 작품|New project|新作品|Tác phẩm mới|လက်ရာအသစ်|Yangi asar
시작하기|Start|开始创作|Bắt đầu|စတင်မည်|Boshlash
완성된 예시|Finished example|完整示例|Ví dụ hoàn chỉnh|ပြီးစီးပြီး နမူနာ|Tayyor namuna
처음이라면 이렇게 쓰세요|New here? Here's how to use it|第一次使用？请看使用方法|Lần đầu dùng? Hãy làm như sau|ပထမဆုံးအသုံးပြုသူများအတွက် အသုံးပြုနည်း|Birinchi martami? Shunday foydalaning
지금 {n}단계 / 전체 {m}단계|Step {n} of {m}|第 {n} 步 / 共 {m} 步|Bước {n} / {m}|ယခု အဆင့် {n} / စုစုပေါင်း {m} ဆင့်|{n}-bosqich / jami {m} ta
네 가지 질문에 내 생각을 짧게 적고, 'AI에게 질문 받기'를 눌러 생각을 정리해요.|Answer four short questions, then ask the AI for questions that help you organize your ideas.|简短回答四个问题，再让 AI 向你提问，帮助整理思路。|Trả lời ngắn bốn câu hỏi, rồi nhận câu hỏi từ AI để sắp xếp ý tưởng.|မေးခွန်းလေးခုကို တိုတိုဖြေပြီး 'AI ထံမှ မေးခွန်းရယူရန်' ကိုနှိပ်ကာ အတွေးများကို စီစဉ်ပါ။|Toʻrtta savolga qisqa javob yozing, soʻng “AI’dan savol olish” tugmasini bosib fikringizni tartibga soling.
시놉시스와 시나리오 초안을 만든 뒤, 내 말로 고쳐요. 처음부터 직접 써도 돼요.|Draft a synopsis and screenplay, then rewrite them in your own words. You can also write from scratch.|生成故事梗概和剧本草稿后，用自己的话修改。也可以从头自己写。|Tạo bản nháp tóm tắt và kịch bản, rồi sửa theo cách của bạn. Bạn cũng có thể tự viết từ đầu.|ဇာတ်လမ်းအကျဉ်းနှင့် ဇာတ်ညွှန်းမူကြမ်း ပြုလုပ်ပြီးနောက် ကိုယ့်စကားဖြင့် ပြင်ပါ။ အစကတည်းက ကိုယ်တိုင်ရေးလည်း ရပါသည်။|Sinopsis va ssenariy qoralamasini tayyorlab, oʻz soʻzingiz bilan tuzating. Boshidan oʻzingiz yozsangiz ham boʻladi.
시나리오를 컷으로 나누고, 샷과 앵글을 바꿔 보며 고른 이유를 적어요.|Break the screenplay into shots, try different sizes and angles, and note why you chose them.|把剧本分成镜头，尝试不同景别和角度，并写下选择的理由。|Chia kịch bản thành các cảnh quay, thử cỡ cảnh và góc máy, rồi ghi lý do lựa chọn.|ဇာတ်ညွှန်းကို ရှော့များအဖြစ် ခွဲပြီး ရှော့အရွယ်နှင့် ထောင့်ကို ပြောင်းကြည့်ကာ ရွေးချယ်ရသည့် အကြောင်းရင်းကို ရေးပါ။|Ssenariyni kadrlarga boʻling, kadr va rakursni oʻzgartirib koʻring va tanlash sababini yozing.
컷마다 나온 영어 문장을 복사해 영상 AI에 붙여 넣어요.|Copy the English prompt for each shot and paste it into a video AI.|复制每个镜头的英文提示词，粘贴到视频 AI 中。|Sao chép câu lệnh tiếng Anh của từng cảnh và dán vào AI tạo video.|ရှော့တစ်ခုစီ၏ အင်္ဂလိပ်စာကြောင်းကို ကူးပြီး ဗီဒီယို AI တွင် ထည့်ပါ။|Har bir kadrning inglizcha matnini nusxalab, video AI’ga joylang.
AI 초안에서 내가 얼마나 고쳤는지 보고, 마친 뒤 자기 점검을 해요.|See how much you changed the AI draft, then complete the self-check.|查看你对 AI 草稿修改了多少，完成后进行自我检查。|Xem bạn đã sửa bản nháp AI bao nhiêu, rồi tự đánh giá sau khi hoàn thành.|AI မူကြမ်းကို ဘယ်လောက်ပြင်ခဲ့သည်ကို ကြည့်ပြီး လက်ရာပြီးလျှင် ကိုယ်တိုင်စစ်ဆေးမှု လုပ်ပါ။|AI qoralamasini qancha oʻzgartirganingizni koʻring va tugatgach, oʻzingizni baholang.
작품 파일과 제작 노트 PDF를 내려받아요.|Download your project file and the production notes PDF.|下载作品文件和制作笔记 PDF。|Tải tệp tác phẩm và PDF ghi chú sản xuất.|လက်ရာဖိုင်နှင့် ထုတ်လုပ်ရေးမှတ်စု PDF ကို ဒေါင်းလုဒ်လုပ်ပါ။|Asar fayli va ishlab chiqarish daftari PDF’ini yuklab oling.
새 작품 만들기|Create a new project|创建新作品|Tạo tác phẩm mới|လက်ရာအသစ် ပြုလုပ်ရန်|Yangi asar yaratish
완성된 예시 먼저 보기|See a finished example first|先看完整示例|Xem trước ví dụ hoàn chỉnh|ပြီးစီးပြီး နမူနာကို အရင်ကြည့်ရန်|Avval tayyor namunani koʻrish
소설이 시나리오와 콘티로 바뀌는 과정을 봅니다. AI 사용량이 줄지 않아요.|See how a novel becomes a screenplay and storyboard. This does not use your AI limit.|查看小说如何变成剧本和分镜，不会消耗 AI 次数。|Xem tiểu thuyết trở thành kịch bản và storyboard như thế nào. Không tốn lượt dùng AI.|ဝတ္ထုတစ်ပုဒ် ဇာတ်ညွှန်းနှင့် စတိုရီဘုတ် ဖြစ်လာပုံကို ကြည့်နိုင်ပါသည်။ AI အကြိမ်ရေ မကုန်ပါ။|Romanning ssenariy va storibordga aylanishini koʻring. AI limiti sarflanmaydi.
예시 고르기|Choose an example|选择示例|Chọn ví dụ|နမူနာ ရွေးရန်|Namunani tanlash
출간 소설을 각색한 드라마|A drama adapted from a published novel|改编自已出版小说的剧情片|Phim tâm lý chuyển thể từ tiểu thuyết đã xuất bản|ထုတ်ဝေပြီး ဝတ္ထုကို ပြန်လည်ဖန်တီးထားသော ဒရာမာ|Nashr etilgan roman asosidagi drama
실제 촬영된 어린이 판타지|A children's fantasy that was actually filmed|已实际拍摄的儿童奇幻片|Phim giả tưởng thiếu nhi đã được quay thật|အမှန်တကယ် ရိုက်ကူးခဲ့သော ကလေးစိတ်ကူးယဉ်ဇာတ်လမ်း|Haqiqatda suratga olingan bolalar fantaziyasi
하던 작품을 닫고 예시 열기|Close my project and open the example|关闭我的作品并打开示例|Đóng tác phẩm đang làm và mở ví dụ|လုပ်လက်စ လက်ရာကို ပိတ်ပြီး နမူနာ ဖွင့်ရန်|Asarimni yopib, namunani ochish
예시 작품 열기|Open the example|打开示例作品|Mở tác phẩm mẫu|နမူနာလက်ရာ ဖွင့်ရန်|Namuna asarni ochish
수업을 위해 교수자가 만든 도구이며, 전주대학교의 공식 서비스가 아닙니다.|Made by an instructor for class use. This is not an official service of Jeonju University.|本工具由授课教师为课堂制作，并非全州大学官方服务。|Công cụ do giảng viên làm cho lớp học, không phải dịch vụ chính thức của Đại học Jeonju.|သင်ကြားရေးအတွက် ဆရာမမှ ပြုလုပ်ထားသော ကိရိယာဖြစ်ပြီး ဂျွန်ဂျူးတက္ကသိုလ်၏ တရားဝင်ဝန်ဆောင်မှု မဟုတ်ပါ။|Dars uchun oʻqituvchi yaratgan vosita, Chonju universitetining rasmiy xizmati emas.
시작 전 자기 점검 (1분)|Self-check before you start (1 min)|开始前自我检查（1 分钟）|Tự đánh giá trước khi bắt đầu (1 phút)|မစတင်မီ ကိုယ်တိုင်စစ်ဆေးခြင်း (၁ မိနစ်)|Boshlashdan oldin oʻzini baholash (1 daqiqa)
완성한 뒤 같은 문항에 다시 답해서 무엇이 늘었는지 비교합니다. 1 전혀 아니다, 5 매우 그렇다|You will answer the same items again at the end to see what has grown. 1 = not at all, 5 = very much|完成后再次回答相同问题，比较有哪些进步。1 完全不是，5 非常是|Bạn sẽ trả lời lại các mục này sau khi hoàn thành để so sánh tiến bộ. 1 = hoàn toàn không, 5 = rất đúng|ပြီးဆုံးပြီးနောက် အလားတူ မေးခွန်းများကို ပြန်ဖြေပြီး တိုးတက်မှုကို နှိုင်းယှဉ်ပါမည်။ ၁ = လုံးဝမဟုတ်၊ ၅ = အလွန်မှန်သည်|Tugatgach, xuddi shu savollarga qayta javob berib, oʻsishni solishtirasiz. 1 = umuman yoʻq, 5 = toʻliq roziman
점검 저장|Save self-check|保存检查|Lưu đánh giá|စစ်ဆေးမှု သိမ်းရန်|Baholashni saqlash
이야기의 구조(목표, 방해물, 변화)를 스스로 세울 수 있다|I can build a story structure (goal, obstacle, change) on my own|我能独立搭建故事结构（目标、障碍、变化）|Tôi có thể tự xây dựng cấu trúc truyện (mục tiêu, trở ngại, thay đổi)|ဇာတ်လမ်းဖွဲ့စည်းပုံ (ရည်မှန်းချက်၊ အတားအဆီး၊ ပြောင်းလဲမှု) ကို ကိုယ်တိုင် တည်ဆောက်နိုင်သည်|Hikoya tuzilishini (maqsad, toʻsiq, oʻzgarish) mustaqil qura olaman
시나리오 형식에 맞춰 장면을 쓸 수 있다|I can write scenes in screenplay format|我能按剧本格式写场景|Tôi có thể viết cảnh đúng định dạng kịch bản|ဇာတ်ညွှန်းပုံစံအတိုင်း မြင်ကွင်းကို ရေးနိုင်သည်|Ssenariy formatida sahna yoza olaman
장면을 여러 개의 샷으로 나눌 수 있다|I can break a scene into several shots|我能把一场戏分成多个镜头|Tôi có thể chia một cảnh thành nhiều cú máy|မြင်ကွင်းတစ်ခုကို ရှော့များစွာအဖြစ် ခွဲနိုင်သည်|Sahnani bir nechta kadrga boʻla olaman
샷 크기와 앵글을 고른 이유를 설명할 수 있다|I can explain why I chose a shot size and angle|我能说明选择景别和角度的理由|Tôi có thể giải thích lý do chọn cỡ cảnh và góc máy|ရှော့အရွယ်နှင့် ထောင့်ကို ရွေးရသည့် အကြောင်းရင်းကို ရှင်းပြနိုင်သည်|Kadr oʻlchami va rakursni nega tanlaganimni tushuntira olaman
AI가 쓴 결과를 판단하고 고칠 수 있다|I can judge and revise what the AI writes|我能判断并修改 AI 写的内容|Tôi có thể đánh giá và chỉnh sửa kết quả của AI|AI ရေးထားသည်ကို ဆုံးဖြတ်ပြီး ပြင်နိုင်သည်|AI yozgan natijani baholab, tuzata olaman
작품 제목|Title|作品标题|Tên tác phẩm|လက်ရာအမည်|Asar nomi
장르|Genre|类型|Thể loại|အမျိုးအစား|Janr
길이(분)|Length (min)|时长（分钟）|Thời lượng (phút)|ကြာချိန် (မိနစ်)|Davomiyligi (daqiqa)
주제: 이 이야기로 하고 싶은 말|Theme: what I want to say with this story|主题：我想通过故事表达什么|Chủ đề: điều tôi muốn nói qua câu chuyện|အဓိကအကြောင်းအရာ: ဤဇာတ်လမ်းဖြင့် ပြောလိုသည့်အရာ|Mavzu: bu hikoya bilan aytmoqchi boʻlgan gapim
누가 보나요? (관객)|Who will watch it? (audience)|给谁看？（观众）|Ai sẽ xem? (khán giả)|ဘယ်သူကြည့်မှာလဲ? (ပရိသတ်)|Kim tomosha qiladi? (tomoshabin)
네 가지 질문|Four questions|四个问题|Bốn câu hỏi|မေးခွန်းလေးခု|Toʻrtta savol
누구의 이야기인가요?|Whose story is it?|这是谁的故事？|Đây là câu chuyện của ai?|ဘယ်သူ့ဇာတ်လမ်းလဲ?|Bu kimning hikoyasi?
이름, 나이, 이 사람의 버릇이나 결핍|Name, age, a habit or something this person lacks|姓名、年龄、习惯或缺失|Tên, tuổi, thói quen hoặc điều còn thiếu|အမည်၊ အသက်၊ ဤသူ၏ အကျင့် သို့မဟုတ် လိုအပ်ချက်|Ismi, yoshi, odati yoki yetishmaydigan narsasi
무엇이 막고 있나요?|What stands in the way?|是什么在阻碍？|Điều gì đang cản trở?|ဘာက တားဆီးနေသလဲ?|Nima toʻsqinlik qilyapti?
사람, 상황, 시간, 혹은 자기 자신|A person, a situation, time, or themselves|人、处境、时间，或者自己|Một người, hoàn cảnh, thời gian hoặc chính bản thân|လူ၊ အခြေအနေ၊ အချိန်၊ သို့မဟုတ် ကိုယ်တိုင်|Odam, vaziyat, vaqt yoki uning oʻzi
무엇을 간절히 원하나요?|What do they want badly?|迫切想要什么？|Nhân vật khao khát điều gì?|ဘာကို အလွန်လိုချင်နေသလဲ?|U nimani juda xohlaydi?
화면에 보이는 구체적인 목표|A concrete goal we can see on screen|能在画面中看到的具体目标|Mục tiêu cụ thể có thể thấy trên màn hình|မျက်နှာပြင်ပေါ်တွင် မြင်ရသော တိကျသည့် ရည်မှန်းချက်|Ekranda koʻrinadigan aniq maqsad
끝에서 무엇이 달라지나요?|What is different at the end?|结尾有什么改变？|Cuối cùng điều gì thay đổi?|အဆုံးတွင် ဘာပြောင်းလဲသွားသလဲ?|Oxirida nima oʻzgaradi?
처음과 다른 선택이나 표정|A choice or an expression that differs from the beginning|与开头不同的选择或表情|Một lựa chọn hay nét mặt khác với lúc đầu|အစနှင့်မတူသော ရွေးချယ်မှု သို့မဟုတ် မျက်နှာအမူအရာ|Boshidagidan boshqacha tanlov yoki yuz ifodasi
네 가지에 모두 답하면 AI 질문 받기와 다음 단계의 초안 쓰기가 열려요.|Answer all four to unlock questions from the AI and drafting in the next step.|回答全部四个问题后，即可获得 AI 提问并使用下一步的草稿功能。|Trả lời đủ bốn câu để mở phần câu hỏi của AI và viết nháp ở bước sau.|လေးခုလုံး ဖြေပြီးလျှင် AI မေးခွန်းနှင့် နောက်အဆင့်၏ မူကြမ်းရေးခြင်းကို သုံးနိုင်ပါမည်။|Toʻrttasiga ham javob bersangiz, AI savollari va keyingi bosqichdagi qoralama ochiladi.
AI에게 질문 받기|Get questions from the AI|让 AI 向我提问|Nhận câu hỏi từ AI|AI ထံမှ မေးခွန်းရယူရန်|AI’dan savol olish
답을 써 주지 않고, 더 생각할 질문 세 개를 돌려줘요.|It will not write answers. It gives you three questions to think about.|不会替您写答案，只给出三个值得思考的问题。|AI không viết câu trả lời mà đưa ra ba câu hỏi để bạn suy nghĩ thêm.|အဖြေရေးမပေးဘဲ ဆက်စဉ်းစားရန် မေးခွန်းသုံးခုကိုသာ ပေးပါသည်။|Javob yozib bermaydi, oʻylash uchun uchta savol beradi.
이야기를 읽고 질문을 고르고 있어요...|Reading your story and choosing questions...|正在阅读故事并挑选问题……|Đang đọc câu chuyện và chọn câu hỏi...|ဇာတ်လမ်းကို ဖတ်ပြီး မေးခွန်းများ ရွေးနေပါသည်...|Hikoyangizni oʻqib, savol tanlayapman...
좋은 점|What works well|优点|Điểm tốt|ကောင်းသောအချက်|Yaxshi tomoni
내 메모: 질문에 대한 답, 떠오른 장면이나 대사|My notes: answers, scenes or lines that come to mind|我的笔记：对问题的回答、想到的场景或对白|Ghi chú của tôi: câu trả lời, cảnh hoặc lời thoại nảy ra|ကျွန်ုပ်၏မှတ်စု: မေးခွန်းအဖြေ၊ စိတ်ကူးရသော မြင်ကွင်း သို့မဟုတ် စကားပြော|Eslatmam: savollarga javob, xayolga kelgan sahna yoki dialog
다음: 시나리오|Next: Screenplay|下一步：剧本|Tiếp: Kịch bản|နောက်တစ်ဆင့်: ဇာတ်ညွှန်း|Keyingi: Ssenariy
AI 초안은 '이야기'의 네 가지 질문에 모두 답해야 쓸 수 있어요. 직접 쓰는 것은 지금도 됩니다.|AI drafts unlock after you answer the four questions in 'Story'. You can write on your own right now.|回答“故事”中的四个问题后才能使用 AI 草稿。现在也可以自己直接写。|Bản nháp AI chỉ mở khi bạn trả lời đủ bốn câu ở bước 'Câu chuyện'. Bạn vẫn có thể tự viết ngay bây giờ.|'ဇာတ်လမ်း' ၏ မေးခွန်းလေးခုလုံးကို ဖြေမှသာ AI မူကြမ်းကို သုံးနိုင်ပါသည်။ ကိုယ်တိုင်ရေးခြင်းကိုမူ ယခုလုပ်နိုင်ပါသည်။|AI qoralamasi “Hikoya”dagi toʻrtta savolga javob berilgach ochiladi. Oʻzingiz esa hozir ham yozishingiz mumkin.
시놉시스|Synopsis|故事梗概|Tóm tắt truyện|ဇာတ်လမ်းအကျဉ်း|Sinopsis
AI 초안 다시 쓰기|Redo AI draft|重新生成 AI 草稿|Viết lại bản nháp AI|AI မူကြမ်း ပြန်ရေးရန်|AI qoralamasini qayta yozish
AI 초안 쓰기|Write AI draft|生成 AI 草稿|Viết bản nháp AI|AI မူကြမ်း ရေးရန်|AI qoralamasini yozish
지금 적힌 로그라인과 시놉시스를 바꿉니다.|This replaces your current logline and synopsis.|将替换当前的一句话故事和梗概。|Thao tác này sẽ thay logline và tóm tắt hiện tại.|ယခုရေးထားသော logline နှင့် ဇာတ်လမ်းအကျဉ်းကို အစားထိုးပါမည်။|Hozirgi loglayn va sinopsis almashtiriladi.
시놉시스를 쓰고 있어요...|Writing the synopsis...|正在写故事梗概……|Đang viết tóm tắt...|ဇာတ်လမ်းအကျဉ်း ရေးနေပါသည်...|Sinopsis yozilmoqda...
로그라인 (한 문장 줄거리)|Logline (the story in one sentence)|一句话故事（Logline）|Logline (câu chuyện trong một câu)|Logline (တစ်ကြောင်းတည်းဖြင့် ဇာတ်လမ်း)|Loglayn (bir jumlada hikoya)
AI 초안에서 {n}% 달라졌어요.|{n}% different from the AI draft.|与 AI 草稿相比改动了 {n}%。|Khác {n}% so với bản nháp AI.|AI မူကြမ်းနှင့် {n}% ကွာခြားပါသည်။|AI qoralamasidan {n}% farq qiladi.
지금 적힌 시나리오를 바꿉니다.|This replaces your current screenplay.|将替换当前的剧本。|Thao tác này sẽ thay kịch bản hiện tại.|ယခုရေးထားသော ဇာတ်ညွှန်းကို အစားထိုးပါမည်။|Hozirgi ssenariy almashtiriladi.
시놉시스가 있어야 쓸 수 있어요.|You need a synopsis first.|需要先有故事梗概。|Cần có tóm tắt trước.|ဇာတ်လမ်းအကျဉ်း အရင်ရှိရပါမည်။|Avval sinopsis kerak.
장면을 나누고 대사를 쓰고 있어요...|Dividing scenes and writing dialogue...|正在划分场景并撰写对白……|Đang chia cảnh và viết lời thoại...|မြင်ကွင်းများ ခွဲပြီး စကားပြော ရေးနေပါသည်...|Sahnalar boʻlinib, dialog yozilmoqda...
시나리오 본문|Screenplay text|剧本正文|Nội dung kịch bản|ဇာတ်ညွှန်း စာသား|Ssenariy matni
장면 구분표|Scene breakdown|场景表|Bảng phân cảnh|မြင်ကွင်းဇယား|Sahnalar jadvali
시나리오의 'S#번호. 장소 / 시간'과 콘티를 읽어 자동으로 모읍니다. 장소별로 묶으면 촬영 순서를 짤 수 있어요.|Collected automatically from 'S#number. place / time' and your storyboard. Group by place to plan the shooting order.|根据“S#编号. 地点 / 时间”和分镜自动汇总。按地点归类即可安排拍摄顺序。|Tự động tổng hợp từ 'S#số. địa điểm / thời gian' và storyboard. Nhóm theo địa điểm để lên thứ tự quay.|ဇာတ်ညွှန်း၏ 'S#နံပါတ်. နေရာ / အချိန်' နှင့် စတိုရီဘုတ်မှ အလိုအလျောက် စုစည်းပါသည်။ နေရာအလိုက် စုလျှင် ရိုက်ကူးမည့်အစီအစဉ်ကို ဆွဲနိုင်ပါသည်။|Ssenariydagi “S#raqam. joy / vaqt” va storiborddan avtomatik yigʻiladi. Joy boʻyicha guruhlab, suratga olish tartibini tuzish mumkin.
고칠 때 확인할 것|Revision checklist|修改时的检查要点|Điều cần kiểm tra khi sửa|ပြင်ဆင်ရာတွင် စစ်ဆေးရန်|Tuzatishda tekshiring
다음: 콘티|Next: Storyboard|下一步：分镜|Tiếp: Storyboard|နောက်တစ်ဆင့်: စတိုရီဘုတ်|Keyingi: Storibord
화면 분위기|Visual mood|画面氛围|Không khí hình ảnh|ရုပ်ပုံ ခံစားမှု|Tasvir kayfiyati
예: 차분한 다큐 느낌, 낮은 채도|e.g. quiet documentary feel, muted colors|例：安静的纪录片感、低饱和度|VD: cảm giác tài liệu trầm lắng, màu nhạt|ဥပမာ: တည်ငြိမ်သော မှတ်တမ်းရုပ်ရှင်ပုံစံ၊ အရောင်မှိန်|Masalan: sokin hujjatli film kayfiyati, xira ranglar
컷 수|Number of shots|镜头数|Số cú máy|ရှော့အရေအတွက်|Kadrlar soni
지금 콘티를 지우고 새로 나누기|Delete this storyboard and make a new one|删除当前分镜并重新划分|Xóa storyboard hiện tại và chia lại|ယခုစတိုရီဘုတ်ကို ဖျက်ပြီး ပြန်ခွဲရန်|Joriy storibordni oʻchirib, qayta boʻlish
시나리오를 콘티로 나누기|Turn the screenplay into a storyboard|把剧本分成分镜|Chia kịch bản thành storyboard|ဇာတ်ညွှန်းကို စတိုရီဘုတ်အဖြစ် ခွဲရန်|Ssenariyni storibordga aylantirish
시나리오가 있어야 나눌 수 있어요.|You need a screenplay first.|需要先有剧本。|Cần có kịch bản trước.|ဇာတ်ညွှန်း အရင်ရှိရပါမည်။|Avval ssenariy kerak.
장면을 샷으로 나누고 있어요. 30초쯤 걸릴 수 있어요...|Breaking scenes into shots. This may take about 30 seconds...|正在把场景分成镜头，大约需要 30 秒……|Đang chia cảnh thành cú máy. Có thể mất khoảng 30 giây...|မြင်ကွင်းများကို ရှော့အဖြစ် ခွဲနေပါသည်။ စက္ကန့် ၃၀ ခန့် ကြာနိုင်ပါသည်...|Sahnalar kadrlarga boʻlinmoqda. Taxminan 30 soniya ketishi mumkin...
{n}컷, {s}초 분량을 담았어요. 그림은 샷 크기, 앵글, 움직임 값에 맞춰 앱이 직접 그립니다. 값을 바꾸면 그림도 바로 바뀌어요.|{n} shots, {s} seconds. The app draws each picture from the shot size, angle and movement. Change a value and the picture changes.|共 {n} 个镜头，{s} 秒。图像由应用根据景别、角度和运动绘制，修改数值后图像会立即变化。|{n} cú máy, {s} giây. Ứng dụng tự vẽ hình theo cỡ cảnh, góc máy và chuyển động. Đổi giá trị thì hình đổi ngay.|ရှော့ {n} ခု၊ {s} စက္ကန့်။ ပုံများကို ရှော့အရွယ်၊ ထောင့်၊ ကင်မရာလှုပ်ရှားမှုအတိုင်း အက်ပ်က ဆွဲပါသည်။ တန်ဖိုးပြောင်းလျှင် ပုံလည်း ချက်ချင်းပြောင်းပါသည်။|{n} ta kadr, {s} soniya. Rasmlarni ilova kadr oʻlchami, rakurs va harakatga qarab chizadi. Qiymatni oʻzgartirsangiz, rasm ham darhol oʻzgaradi.
샷 크기|Shot size|景别|Cỡ cảnh|ရှော့အရွယ်|Kadr oʻlchami
앵글|Angle|角度|Góc máy|ကင်မရာထောင့်|Rakurs
카메라 움직임|Camera movement|镜头运动|Chuyển động máy|ကင်မရာ လှုပ်ရှားမှု|Kamera harakati
화면|Action on screen|画面|Hình ảnh trên màn hình|မြင်ရသောအရာ|Ekrandagi harakat
대사|Dialogue|对白|Lời thoại|စကားပြော|Dialog
소리|Sound|声音|Âm thanh|အသံ|Tovush
이 구도를 고른 이유|Why I chose this composition|选择这个构图的理由|Lý do chọn bố cục này|ဤဖွဲ့စည်းပုံကို ရွေးရသည့် အကြောင်းရင်း|Bu kompozitsiyani tanlash sababi
컷 {n} 자세히: 장소, 인물, 길이, 그림 바꾸기|Shot {n} details: place, people, length, picture|镜头 {n} 详情：地点、人物、时长、更换图像|Chi tiết cú máy {n}: địa điểm, nhân vật, thời lượng, đổi hình|ရှော့ {n} အသေးစိတ်: နေရာ၊ လူ၊ ကြာချိန်၊ ပုံပြောင်းရန်|{n}-kadr tafsiloti: joy, odamlar, davomiyligi, rasmni almashtirish
샷 구성|Shot mix|镜头构成|Tỷ lệ cỡ cảnh|ရှော့ ဖွဲ့စည်းမှု|Kadrlar tarkibi
같은 샷 크기가 세 번 이상 이어져요: 컷 {x}. 크기나 앵글을 바꿔 보세요.|The same shot size repeats three times or more: shots {x}. Try another size or angle.|相同景别连续出现三次以上：镜头 {x}。试着更换景别或角度。|Cùng cỡ cảnh lặp lại từ ba lần trở lên: cú máy {x}. Hãy thử đổi cỡ cảnh hoặc góc máy.|တူညီသော ရှော့အရွယ် သုံးကြိမ်နှင့်အထက် ဆက်နေပါသည်: ရှော့ {x}။ အရွယ် သို့မဟုတ် ထောင့်ကို ပြောင်းကြည့်ပါ။|Bir xil kadr oʻlchami uch va undan koʻp marta ketma-ket keldi: {x}-kadrlar. Oʻlcham yoki rakursni oʻzgartirib koʻring.
장면 번호|Scene number|场号|Số cảnh|မြင်ကွင်းနံပါတ်|Sahna raqami
길이(초)|Length (sec)|时长（秒）|Thời lượng (giây)|ကြာချိန် (စက္ကန့်)|Davomiyligi (soniya)
장소|Place|地点|Địa điểm|နေရာ|Joy
시간|Time|时间|Thời gian|အချိန်|Vaqt
인물 수|Number of people|人数|Số nhân vật|လူအရေအတွက်|Odamlar soni
인물 나이|Age|人物年龄|Độ tuổi|အသက်အရွယ်|Yoshi
표정|Expression|表情|Nét mặt|မျက်နှာအမူအရာ|Yuz ifodasi
자세|Pose|姿势|Tư thế|ကိုယ်ဟန်အနေအထား|Holati
위치|Position|位置|Vị trí|တည်နေရာ|Joylashuvi
소품|Prop|道具|Đạo cụ|အသုံးအဆောင်ပစ္စည်း|Rekvizit
효과|Effect|效果|Hiệu ứng|အထူးပြုလုပ်ချက်|Effekt
머리|Hair|发型|Kiểu tóc|ဆံပင်|Soch
착용·행동|Gear / action|佩戴·动作|Đồ đeo / hành động|ဝတ်ဆင်မှု·လုပ်ဆောင်ချက်|Taqilgan narsa / harakat
영어 장면 묘사 (영상 프롬프트에 들어가요)|Scene description in English (used in the video prompt)|英文场景描述（用于视频提示词）|Mô tả cảnh bằng tiếng Anh (dùng trong prompt video)|အင်္ဂလိပ်ဘာသာဖြင့် မြင်ကွင်းဖော်ပြချက် (ဗီဒီယို prompt တွင် ပါမည်)|Sahnaning inglizcha tavsifi (video promptda ishlatiladi)
직접 그린 그림, 현장 사진, 다른 AI로 만든 이미지 넣기|Add your own drawing, a location photo or an image made elsewhere|添加自己的手绘、现场照片或其他 AI 生成的图片|Thêm hình tự vẽ, ảnh hiện trường hoặc ảnh tạo bằng AI khác|ကိုယ်တိုင်ဆွဲပုံ၊ နေရာဓာတ်ပုံ၊ အခြား AI ဖြင့် ပြုလုပ်ထားသောပုံ ထည့်ရန်|Oʻz rasmingiz, joy fotosurati yoki boshqa AI’da yaratilgan rasmni qoʻshish
이 그림 파일은 열 수 없어요. PNG나 JPG로 바꿔 주세요.|This image cannot be opened. Please use PNG or JPG.|无法打开此图片，请改用 PNG 或 JPG。|Không mở được hình này. Hãy dùng PNG hoặc JPG.|ဤပုံဖိုင်ကို ဖွင့်၍မရပါ။ PNG သို့မဟုတ် JPG သုံးပါ။|Bu rasm fayli ochilmadi. PNG yoki JPG ishlating.
AI 이미지|AI image|AI 图像|Ảnh AI|AI ပုံ|AI rasmi
이미지를 만들고 있어요...|Making the image...|正在生成图像……|Đang tạo ảnh...|ပုံ ပြုလုပ်နေပါသည်...|Rasm yaratilmoqda...
스케치로 되돌리기|Back to sketch|恢复草图|Trở lại bản phác|ပုံကြမ်းသို့ ပြန်ရန်|Eskizga qaytish
위로|Move up|上移|Lên|အပေါ်သို့|Yuqoriga
아래로|Move down|下移|Xuống|အောက်သို့|Pastga
컷 삭제|Delete shot|删除镜头|Xóa cú máy|ရှော့ ဖျက်ရန်|Kadrni oʻchirish
**컷 {n}** · 장면 {a} · {b}초|**Shot {n}** · Scene {a} · {b}s|**镜头 {n}** · 第 {a} 场 · {b} 秒|**Cú máy {n}** · Cảnh {a} · {b} giây|**ရှော့ {n}** · မြင်ကွင်း {a} · {b} စက္ကန့်|**{n}-kadr** · {a}-sahna · {b} soniya
컷 추가|Add a shot|添加镜头|Thêm cú máy|ရှော့ ထည့်ရန်|Kadr qoʻshish
다음: 프롬프트|Next: Prompts|下一步：提示词|Tiếp: Prompt|နောက်တစ်ဆင့်: Prompt|Keyingi: Prompt
콘티를 먼저 만들면 컷마다 프롬프트가 자동으로 나와요.|Make a storyboard first and a prompt appears for every shot.|先制作分镜，每个镜头都会自动生成提示词。|Hãy làm storyboard trước, prompt cho từng cú máy sẽ tự hiện ra.|စတိုရီဘုတ်ကို အရင်ပြုလုပ်လျှင် ရှော့တိုင်းအတွက် prompt အလိုအလျောက် ထွက်လာပါမည်။|Avval storibord tuzsangiz, har bir kadr uchun prompt avtomatik chiqadi.
콘티로 가기|Go to Storyboard|前往分镜|Đến Storyboard|စတိုရီဘုတ်သို့ သွားရန်|Storibordga oʻtish
컷마다 복사해서 쓰는 영상 AI에 붙여 넣으세요. 인물과 화풍 설명이 모든 컷에 똑같이 들어가 컷이 바뀌어도 같은 작품처럼 보이도록 돕습니다.|Copy each prompt into the video AI you use. The same character and style description goes into every shot, so the shots look like one film.|将每个提示词复制到您使用的视频 AI 中。每个镜头都包含相同的人物和画风描述，使作品保持统一。|Sao chép từng prompt vào AI video bạn dùng. Mô tả nhân vật và phong cách giống nhau ở mọi cú máy giúp phim thống nhất.|ရှော့တစ်ခုစီကို ကူးပြီး သင်သုံးသော ဗီဒီယို AI တွင် ထည့်ပါ။ ဇာတ်ကောင်နှင့် ပုံစံဖော်ပြချက် တူညီစွာပါသောကြောင့် ရှော့ပြောင်းသော်လည်း လက်ရာတစ်ခုတည်းကဲ့သို့ မြင်ရစေရန် ကူညီပါသည်။|Har bir promptni nusxalab, oʻzingiz ishlatadigan video AI’ga joylang. Qahramon va uslub tavsifi barcha kadrlarda bir xil boʻlib, film yaxlit koʻrinishiga yordam beradi.
인물 고정 묘사 (영어)|Character description (English)|人物固定描述（英文）|Mô tả nhân vật cố định (tiếng Anh)|ဇာတ်ကောင် ပုံသေဖော်ပြချက် (အင်္ဂလိပ်)|Qahramonning doimiy tavsifi (inglizcha)
화풍과 조명 (영어)|Style and lighting (English)|画风与灯光（英文）|Phong cách và ánh sáng (tiếng Anh)|ပုံစံနှင့် အလင်း (အင်္ဂလိပ်)|Uslub va yoritish (inglizcha)
영어 장면 묘사가 비어 있어 한국어 설명을 넣었어요. '콘티'의 컷 자세히에서 채울 수 있어요.|The English description is empty, so your own text was used. Fill it in under the shot details in 'Storyboard'.|英文描述为空，因此使用了您的原文。可在“分镜”的镜头详情中填写。|Mô tả tiếng Anh đang trống nên đã dùng nội dung của bạn. Bạn có thể điền ở phần chi tiết trong 'Storyboard'.|အင်္ဂလိပ်ဖော်ပြချက် မရှိသောကြောင့် သင့်စာသားကို ထည့်ထားပါသည်။ 'စတိုရီဘုတ်' ၏ ရှော့အသေးစိတ်တွင် ဖြည့်နိုင်ပါသည်။|Inglizcha tavsif boʻsh, shuning uchun oʻz matningiz qoʻyildi. Uni “Storibord”dagi kadr tafsilotida toʻldirishingiz mumkin.
프롬프트 전체 받기 (.txt)|Download all prompts (.txt)|下载全部提示词 (.txt)|Tải tất cả prompt (.txt)|Prompt အားလုံး ဒေါင်းလုဒ်လုပ်ရန် (.txt)|Barcha promptlarni yuklab olish (.txt)
다음: 창작 기록|Next: Creative log|下一步：创作记录|Tiếp: Nhật ký sáng tác|နောက်တစ်ဆင့်: ဖန်တီးမှု မှတ်တမ်း|Keyingi: Ijod jurnali
만드는 순서|How it works|创作步骤|Các bước thực hiện|ပြုလုပ်ရမည့် အဆင့်များ|Ish tartibi
다음: 저장·출력|Next: Save & export|下一步：保存·导出|Tiếp: Lưu & xuất|နောက်တစ်ဆင့်: သိမ်းရန်·ထုတ်ရန်|Keyingi: Saqlash va eksport
기획|Plan|策划|Ý tưởng|အစီအစဉ်|Reja
아직 비어 있는 부분: {x}. 지금 있는 내용만으로도 출력할 수 있어요.|Still empty: {x}. You can export what you have now.|尚未填写：{x}。现有内容也可以导出。|Phần còn trống: {x}. Bạn vẫn có thể xuất nội dung hiện có.|မဖြည့်ရသေးသောအပိုင်း: {x}။ ယခုရှိသည့်အတိုင်း ထုတ်နိုင်ပါသည်။|Hali boʻsh: {x}. Hozir bor narsani ham eksport qilish mumkin.
제작 노트 PDF|Production notes PDF|制作笔记 PDF|Sổ tay sản xuất PDF|ထုတ်လုပ်ရေးမှတ်စု PDF|Ishlab chiqarish daftari PDF
기획, 시나리오, 콘티, 촬영 계획, 프롬프트, 창작 기록을 한 권으로 묶습니다.|Your plan, screenplay, storyboard, shooting plan, prompts and creative log in one booklet.|将策划、剧本、分镜、拍摄计划、提示词和创作记录合为一册。|Gộp ý tưởng, kịch bản, storyboard, kế hoạch quay, prompt và nhật ký sáng tác thành một cuốn.|အစီအစဉ်၊ ဇာတ်ညွှန်း၊ စတိုရီဘုတ်၊ ရိုက်ကူးရေးအစီအစဉ်၊ prompt နှင့် ဖန်တီးမှုမှတ်တမ်းကို စာအုပ်တစ်အုပ်တည်း စုစည်းပါသည်။|Reja, ssenariy, storibord, suratga olish rejasi, promptlar va ijod jurnalini bitta kitobchaga jamlaydi.
PDF 만들기|Make PDF|生成 PDF|Tạo PDF|PDF ပြုလုပ်ရန်|PDF yaratish
PDF를 묶고 있어요...|Making the PDF...|正在生成 PDF……|Đang tạo PDF...|PDF ပြုလုပ်နေပါသည်...|PDF tayyorlanmoqda...
PDF 받기|Download PDF|下载 PDF|Tải PDF|PDF ဒေါင်းလုဒ်လုပ်ရန်|PDF’ni yuklab olish
작품 파일|Project file|作品文件|Tệp tác phẩm|လက်ရာဖိုင်|Asar fayli
나중에 이어서 고치거나 교수님께 제출할 때 씁니다. 왼쪽 메뉴에서 다시 열 수 있어요.|Use it to continue later or to hand in to your professor. Reopen it from the left menu.|用于日后继续修改或提交给教授，可在左侧菜单中重新打开。|Dùng để sửa tiếp sau này hoặc nộp cho giảng viên. Có thể mở lại ở menu bên trái.|နောက်မှ ဆက်ပြင်ရန် သို့မဟုတ် ဆရာ/ဆရာမထံ တင်ရန် သုံးပါသည်။ ဘယ်ဘက်မီနူးတွင် ပြန်ဖွင့်နိုင်ပါသည်။|Keyinroq davom ettirish yoki oʻqituvchiga topshirish uchun. Chap menyudan qayta ochish mumkin.
작품 파일 받기 (.json)|Download project file (.json)|下载作品文件 (.json)|Tải tệp tác phẩm (.json)|လက်ရာဖိုင် ဒေါင်းလုဒ်လုပ်ရန် (.json)|Asar faylini yuklab olish (.json)
시나리오 글|Screenplay text file|剧本文本|Tệp văn bản kịch bản|ဇာတ်ညွှန်း စာသားဖိုင်|Ssenariy matn fayli
한글이나 워드에 붙여 넣을 수 있는 텍스트입니다.|Plain text you can paste into a word processor.|可粘贴到文字处理软件的纯文本。|Văn bản thuần có thể dán vào phần mềm soạn thảo.|စာရေးဆော့ဖ်ဝဲတွင် ကူးထည့်နိုင်သော စာသားဖြစ်ပါသည်။|Matn muharririga joylash mumkin boʻlgan oddiy matn.
시나리오 받기 (.txt)|Download screenplay (.txt)|下载剧本 (.txt)|Tải kịch bản (.txt)|ဇာတ်ညွှန်း ဒေါင်းလုဒ်လုပ်ရန် (.txt)|Ssenariyni yuklab olish (.txt)
AI가 쓴 초안과 지금 작품을 비교해 내가 무엇을 바꿨는지 보여 줍니다. 숫자는 글자가 달라진 정도이고 작품의 점수가 아닙니다.|Compares the AI draft with your current work to show what you changed. The number shows how much the text differs. It is not a grade.|将 AI 草稿与当前作品进行比较，显示您的修改。数字表示文字差异程度，并非作品评分。|So sánh bản nháp AI với tác phẩm hiện tại để thấy bạn đã thay đổi gì. Con số là mức độ khác nhau của chữ, không phải điểm.|AI မူကြမ်းနှင့် ယခုလက်ရာကို နှိုင်းယှဉ်ပြီး သင်ဘာပြောင်းခဲ့သည်ကို ပြပါသည်။ ဂဏန်းသည် စာသားကွာခြားမှုသာဖြစ်ပြီး လက်ရာ၏ အမှတ်မဟုတ်ပါ။|AI qoralamasi bilan hozirgi asarni solishtirib, nimani oʻzgartirganingizni koʻrsatadi. Raqam matn farqini bildiradi, baho emas.
초안 없음|No AI draft|无草稿|Không có nháp|မူကြမ်း မရှိပါ|Qoralama yoʻq
시놉시스에서 바뀐 정도|Synopsis changed|梗概改动程度|Mức thay đổi tóm tắt|ဇာတ်လမ်းအကျဉ်း ပြောင်းလဲမှု|Sinopsisdagi oʻzgarish
시나리오에서 바뀐 정도|Screenplay changed|剧本改动程度|Mức thay đổi kịch bản|ဇာတ်ညွှန်း ပြောင်းလဲမှု|Ssenariydagi oʻzgarish
고치거나 뺀 AI 컷|AI shots revised or cut|修改或删除的 AI 镜头|Cú máy AI đã sửa hoặc bỏ|ပြင်ခဲ့သော သို့မဟုတ် ဖယ်ခဲ့သော AI ရှော့|Tuzatilgan yoki olib tashlangan AI kadrlari
완성 후 자기 점검|Self-check after finishing|完成后自我检查|Tự đánh giá sau khi hoàn thành|ပြီးဆုံးပြီးနောက် ကိုယ်တိုင်စစ်ဆေးခြင်း|Tugatgandan keyin oʻzini baholash
예시 작품에는 점검 결과가 없어요. 내 작품을 만들면 기록할 수 있습니다.|The example has no self-check. Create your own project to record one.|示例作品没有检查结果。创建自己的作品后即可记录。|Tác phẩm mẫu không có kết quả đánh giá. Hãy tạo tác phẩm của bạn để ghi lại.|နမူနာလက်ရာတွင် စစ်ဆေးမှုရလဒ် မရှိပါ။ ကိုယ်ပိုင်လက်ရာ ပြုလုပ်လျှင် မှတ်တမ်းတင်နိုင်ပါသည်။|Namuna asarda baholash natijasi yoʻq. Oʻz asaringizni yaratsangiz, yozib borishingiz mumkin.
닉네임 (실명 대신)|Nickname (not your real name)|昵称（请勿使用真名）|Biệt danh (không dùng tên thật)|အမည်ပြောင် (အမည်ရင်း မဟုတ်)|Taxallus (haqiqiy ism emas)
소감: AI와 만들면서 도움이 된 점, 불편했던 점|Comments: what helped and what was inconvenient about working with the AI|感想：使用 AI 创作时有帮助的地方和不便之处|Cảm nhận: điều hữu ích và điều bất tiện khi làm cùng AI|ထင်မြင်ချက်: AI နှင့် ပြုလုပ်ရာတွင် အထောက်အကူဖြစ်သည့်အချက်၊ အဆင်မပြေသည့်အချက်|Fikr: AI bilan ishlashda foydali va noqulay tomonlar
저장했어요. '저장·출력'에서 작품 파일을 받아 교수님께 제출하세요.|Saved. Download your project file in 'Save & export' and hand it in to your professor.|已保存。请在“保存·导出”中下载作品文件并提交给教授。|Đã lưu. Hãy tải tệp tác phẩm ở 'Lưu & xuất' và nộp cho giảng viên.|သိမ်းပြီးပါပြီ။ 'သိမ်းရန်·ထုတ်ရန်' တွင် လက်ရာဖိုင်ကို ဒေါင်းလုဒ်လုပ်ပြီး ဆရာ/ဆရာမထံ တင်ပါ။|Saqlandi. “Saqlash va eksport”da asar faylini yuklab olib, oʻqituvchiga topshiring.
문항|Item|项目|Mục|အကြောင်းအရာ|Band
시작 전|Before|开始前|Trước|မစတင်မီ|Boshlashdan oldin
완성 후|After|完成后|Sau|ပြီးဆုံးပြီးနောက်|Tugatgandan keyin
변화|Change|变化|Thay đổi|ပြောင်းလဲမှု|Oʻzgarish
작업 순서|Work history|操作顺序|Trình tự làm việc|လုပ်ဆောင်ခဲ့သည့် အစဉ်|Ish tarixi
시각|Time|时间|Thời điểm|အချိန်မှတ်|Qachon
한 일|What was done|操作内容|Việc đã làm|လုပ်ခဲ့သည့်အရာ|Bajarilgan ish
장면|Scene|场|Cảnh|မြင်ကွင်း|Sahna
말하는 인물|Speaking characters|说话人物|Nhân vật có thoại|စကားပြောသော ဇာတ်ကောင်|Gapiradigan qahramonlar
컷|Shots|镜头|Cú máy|ရှော့|Kadr
콘티(초)|Storyboard (sec)|分镜（秒）|Storyboard (giây)|စတိုရီဘုတ် (စက္ကန့်)|Storibord (soniya)
한국어 대본|Korean script|韩语剧本|Kịch bản tiếng Hàn|ကိုရီးယားဘာသာ ဇာတ်ညွှန်း|Koreyscha ssenariy
내 언어로 쓴 시나리오를 뜻을 바꾸지 않고 한국어로 옮깁니다. 배우와 스태프, 교수님과 함께 볼 때 쓰세요.|Translates the screenplay you wrote into Korean without changing its meaning. Use it with your cast, crew and professor.|将您用母语写的剧本原意不变地译成韩语，供演员、剧组和教授共同使用。|Dịch kịch bản bạn viết sang tiếng Hàn mà không đổi ý. Dùng khi làm việc với diễn viên, đoàn phim và giảng viên.|သင့်ဘာသာစကားဖြင့် ရေးထားသော ဇာတ်ညွှန်းကို အဓိပ္ပာယ်မပြောင်းဘဲ ကိုရီးယားဘာသာသို့ ပြန်ပါသည်။ သရုပ်ဆောင်၊ ရိုက်ကူးရေးအဖွဲ့၊ ဆရာ/ဆရာမတို့နှင့် အတူကြည့်ရန် သုံးပါ။|Oʻz tilingizda yozgan ssenariyni maʼnosini oʻzgartirmay koreyschaga oʻgiradi. Aktyorlar, guruh va oʻqituvchi bilan birga koʻrish uchun ishlating.
한국어로 옮기기|Translate into Korean|译成韩语|Dịch sang tiếng Hàn|ကိုရီးယားဘာသာသို့ ပြန်ရန်|Koreyschaga tarjima qilish
한국어로 옮기고 있어요...|Translating into Korean...|正在译成韩语……|Đang dịch sang tiếng Hàn...|ကိုရီးယားဘာသာသို့ ပြန်နေပါသည်...|Koreyschaga tarjima qilinmoqda...
배울 만한 한국어 표현|Useful Korean expressions|值得学习的韩语表达|Cách diễn đạt tiếng Hàn đáng học|လေ့လာသင့်သော ကိုရီးယား အသုံးအနှုန်းများ|Oʻrganishga arziydigan koreyscha iboralar
옮긴 문장이 내 뜻과 같은지 친구나 교수님과 한 번 읽어 보세요.|Read it once with a friend or your professor to check it says what you meant.|请与朋友或教授一起读一遍，确认译文符合您的原意。|Hãy đọc lại cùng bạn bè hoặc giảng viên để chắc rằng bản dịch đúng ý bạn.|ဘာသာပြန်ချက်သည် သင်ပြောလိုသည့်အတိုင်း ဟုတ်မဟုတ် သူငယ်ချင်း သို့မဟုတ် ဆရာ/ဆရာမနှင့် တစ်ခေါက် ဖတ်ကြည့်ပါ။|Tarjima aytmoqchi boʻlganingizga mosligini doʻstingiz yoki oʻqituvchingiz bilan bir marta oʻqib tekshiring.
영화 용어 한국어로 알기|Film terms in Korean|电影术语韩语对照|Thuật ngữ điện ảnh tiếng Hàn|ရုပ်ရှင်ဝေါဟာရများကို ကိုရီးယားဘာသာဖြင့် လေ့လာရန်|Koreyscha kino atamalari
한국어|Korean|韩语|Tiếng Hàn|ကိုရီးယားဘာသာ|Koreyscha
뜻|Meaning|意思|Nghĩa|အဓိပ္ပာယ်|Maʼnosi
지문|Action line|动作描写|Mô tả hành động|လှုပ်ရှားမှု ဖော်ပြချက်|Harakat tavsifi
로그라인|Logline|一句话故事|Logline|Logline|Loglayn
드라마|Drama|剧情|Tâm lý|ဒရာမာ|Drama
코미디|Comedy|喜剧|Hài|ဟာသ|Komediya
로맨스|Romance|爱情|Lãng mạn|အချစ်|Romantika
스릴러|Thriller|惊悚|Giật gân|သည်းထိတ်ရင်ဖို|Triller
공포|Horror|恐怖|Kinh dị|ထိတ်လန့်|Dahshat
SF·판타지|Sci-fi & fantasy|科幻·奇幻|Viễn tưởng|သိပ္ပံ·စိတ်ကူးယဉ်|Ilmiy fantastika va fentezi
다큐멘터리|Documentary|纪录片|Tài liệu|မှတ်တမ်းရုပ်ရှင်|Hujjatli film
광고·홍보|Advertising|广告·宣传|Quảng cáo|ကြော်ငြာ|Reklama
뮤직비디오|Music video|音乐视频|MV ca nhạc|တေးဂီတဗီဒီယို|Musiqiy klip
기타|Other|其他|Khác|အခြား|Boshqa
익스트림 롱샷|Extreme long shot|大远景|Đại toàn cảnh|အလွန်အဝေး ရှော့|Juda uzoq plan
롱샷|Long shot|远景|Viễn cảnh|အဝေး ရှော့|Uzoq plan
풀샷|Full shot|全景|Toàn cảnh|တစ်ကိုယ်လုံး ရှော့|Toʻliq boʻy plan
미디엄샷|Medium shot|中景|Trung cảnh|အလယ်အလတ် ရှော့|Oʻrta plan
웨이스트샷|Waist shot|中近景（腰部以上）|Cảnh ngang hông|ခါးအထက် ရှော့|Beldan yuqori plan
인서트샷|Insert shot|插入镜头|Cảnh chèn chi tiết|ကြားညှပ် အသေးစိတ်ရှော့|Detal kadri (insert)
바스트샷|Bust shot|近景（胸像）|Cận trung cảnh|ရင်ဘတ်အထက် ရှော့|Koʻkrakdan yuqori plan
클로즈업|Close-up|特写|Cận cảnh|အနီးကပ် ရှော့|Yirik plan
익스트림 클로즈업|Extreme close-up|大特写|Đặc tả|အလွန်အနီးကပ် ရှော့|Juda yirik plan
아이레벨|Eye level|平视|Ngang tầm mắt|မျက်လုံးအမြင့်|Koʻz darajasi
하이앵글|High angle|俯拍|Góc cao|အပေါ်မှ ငုံ့ရိုက်ထောင့်|Yuqoridan rakurs
로우앵글|Low angle|仰拍|Góc thấp|အောက်မှ မော့ရိုက်ထောင့်|Pastdan rakurs
버즈아이|Bird's-eye view|鸟瞰|Nhìn từ trên xuống|ငှက်မြင်ကွင်း (အပေါ်တည့်တည့်)|Qush nigohi
오버숄더|Over the shoulder|过肩镜头|Qua vai|ပခုံးကျော် ရှော့|Yelka osha
시점샷|Point of view|主观镜头|Góc nhìn nhân vật|ဇာတ်ကောင်၏ အမြင်|Qahramon nigohi
더치앵글|Dutch angle|倾斜镜头|Góc nghiêng|စောင်းထားသောထောင့်|Qiya rakurs
고정|Static|固定|Máy tĩnh|ကင်မရာ ငြိမ်|Qoʻzgʻalmas
팬|Pan|横摇|Lia ngang|ဘယ်ညာ လှည့်ရိုက်|Panorama (yonga)
틸트|Tilt|纵摇|Lia dọc|အပေါ်အောက် လှည့်ရိုက်|Tilt (tik burish)
줌인|Zoom in|推近变焦|Zoom vào|ဇူးမ်ဆွဲယူ|Zum yaqinlashtirish
줌아웃|Zoom out|拉远变焦|Zoom ra|ဇူးမ်ခွာ|Zum uzoqlashtirish
달리|Dolly in|推轨|Đẩy máy vào|ကင်မရာ ရှေ့တိုး|Kamera yaqinlashadi
트래킹|Tracking|跟拍|Máy chạy theo|နောက်လိုက် ရိုက်ကူး|Kuzatib borish
핸드헬드|Handheld|手持|Cầm tay|လက်ကိုင် ကင်မရာ|Qoʻlda ushlab
실내|Interior|室内|Trong nhà|အခန်းတွင်း|Xona ichi
사무실|Office|办公室|Văn phòng|ရုံးခန်း|Ofis
주방|Kitchen|厨房|Nhà bếp|မီးဖိုချောင်|Oshxona
화장실|Bathroom|洗手间|Phòng vệ sinh|ရေအိမ်|Hojatxona
교실|Classroom|教室|Lớp học|စာသင်ခန်း|Sinf xonasi
복도|Hallway|走廊|Hành lang|စင်္ကြံ|Yoʻlak
강당|Hall / gym|礼堂|Hội trường|ခန်းမ|Majlislar zali
운동장|Schoolyard|操场|Sân trường|ကျောင်းအားကစားကွင်း|Maktab maydoni
거리|Street|街道|Đường phố|လမ်း|Koʻcha
자연|Nature|自然|Thiên nhiên|သဘာဝ|Tabiat
단색 배경|Plain background|纯色背景|Nền trơn|တစ်ရောင်တည်း နောက်ခံ|Bir xil rangli fon
낮|Day|白天|Ngày|နေ့|Kunduzi
밤|Night|夜晚|Đêm|ည|Kechasi
왼쪽|Left|左|Trái|ဘယ်|Chap
가운데|Center|中间|Giữa|အလယ်|Oʻrta
오른쪽|Right|右|Phải|ညာ|Oʻng
없음|None|无|Không có|မရှိ|Yoʻq
휴대폰|Phone|手机|Điện thoại|ဖုန်း|Telefon
책·편지|Book / letter|书·信|Sách / thư|စာအုပ်·စာ|Kitob / xat
사진|Photograph|照片|Bức ảnh|ဓာတ်ပုံ|Fotosurat
문|Door|门|Cửa|တံခါး|Eshik
컵|Cup|杯子|Cốc|ခွက်|Piyola
카메라|Camera|相机|Máy ảnh|ကင်မရာ|Kamera
공|Ball|球|Quả bóng|ဘောလုံး|Toʻp
솜사탕|Cotton candy|棉花糖|Kẹo bông|သကြားဂွမ်း|Shakar paxta
고민통|Worry box|烦恼箱|Hộp tâm sự|စိတ်ပူပန်မှု ပုံး|Tashvishlar qutisi
버스|Bus|公交车|Xe buýt|ဘတ်စ်ကား|Avtobus
풍선 버스|Balloon bus|气球巴士|Xe buýt bóng bay|ပူဖောင်း ဘတ်စ်ကား|Sharli avtobus
모니터|Monitor|显示器|Màn hình|မော်နီတာ|Monitor
노트|Notebook|笔记本|Sổ tay|မှတ်စုစာအုပ်|Daftar
지운 노트|Notebook with a line crossed out|划掉一行的笔记本|Sổ có dòng bị xóa|စာကြောင်းခြစ်ထားသော မှတ်စုစာအုပ်|Yozuvi oʻchirilgan daftar
커피메이커|Coffee maker|咖啡机|Máy pha cà phê|ကော်ဖီစက်|Kofe qaynatgich
기타 소품|Other prop|其他道具|Đạo cụ khác|အခြား ပစ္စည်း|Boshqa rekvizit
어른|Adult|成人|Người lớn|လူကြီး|Katta odam
어린이|Child|儿童|Trẻ em|ကလေး|Bola
젤리 바닥|Jelly floor|果冻地面|Sàn thạch|ဂျယ်လီ ကြမ်းပြင်|Jele pol
반짝임|Glow|闪光|Lấp lánh|တောက်ပမှု|Yaltirash
그늘|Shadow|阴影|Bóng tối|အရိပ်|Soya
무표정|Neutral|无表情|Không biểu cảm|ခံစားချက်မပြ|Ifodasiz
웃음|Smile|笑|Cười|ပြုံးရယ်|Kulgi
놀람|Surprised|惊讶|Ngạc nhiên|အံ့သြ|Hayron
눈물|Tears|流泪|Rơi lệ|မျက်ရည်|Koʻz yoshi
눈 감음|Eyes closed|闭眼|Nhắm mắt|မျက်လုံးမှိတ်|Koʻzi yumuq
짧은 머리|Short hair|短发|Tóc ngắn|ဆံပင်တို|Kalta soch
단발|Bob|齐肩短发|Tóc ngang vai|ပခုံးထိ ဆံပင်|Yelkagacha soch
긴 머리|Long hair|长发|Tóc dài|ဆံပင်ရှည်|Uzun soch
헤드셋|Headset|耳麦|Tai nghe có mic|နားကြပ်မိုက်|Garnitura
통화 중|On the phone|打电话|Đang gọi điện|ဖုန်းပြောနေသည်|Telefonda gaplashmoqda
서 있음|Standing|站立|Đứng|မတ်တပ်ရပ်|Tik turgan
앉음|Sitting|坐着|Ngồi|ထိုင်|Oʻtirgan
뒷모습|From behind|背影|Nhìn từ sau|နောက်ကျော|Orqadan koʻrinish
Gemini API 키가 아직 없어요. 왼쪽 메뉴의 'AI 연결'을 확인해 주세요.|There is no Gemini API key yet. Check 'AI connection' in the left menu.|尚未设置 Gemini API 密钥，请查看左侧菜单的“AI 连接”。|Chưa có khóa API Gemini. Hãy xem 'Kết nối AI' ở menu bên trái.|Gemini API key မရှိသေးပါ။ ဘယ်ဘက်မီနူး၏ 'AI ချိတ်ဆက်မှု' ကို ကြည့်ပါ။|Gemini API kaliti hali yoʻq. Chap menyudagi “AI ulanishi”ni tekshiring.
왼쪽 메뉴의 'AI 연결'에 참여 코드를 입력해 주세요.|Enter the class code under 'AI connection' in the left menu.|请在左侧菜单的“AI 连接”中输入参与代码。|Hãy nhập mã lớp ở 'Kết nối AI' trong menu bên trái.|ဘယ်ဘက်မီနူး၏ 'AI ချိတ်ဆက်မှု' တွင် အတန်းကုဒ် ထည့်ပါ။|Chap menyudagi “AI ulanishi”ga dars kodini kiriting.
한 번 접속해서 쓸 수 있는 AI 횟수(20회)를 모두 썼어요. 직접 수정은 계속할 수 있어요.|You have used all 20 AI requests for this session. You can keep editing on your own.|本次访问的 20 次 AI 使用次数已用完，您仍可自行修改。|Bạn đã dùng hết 20 lượt AI của phiên này. Bạn vẫn có thể tự chỉnh sửa.|ယခုဝင်ရောက်မှုအတွက် AI အကြိမ် ၂၀ လုံး သုံးပြီးပါပြီ။ ကိုယ်တိုင် ဆက်ပြင်နိုင်ပါသည်။|Bu kirish uchun 20 ta AI soʻrovining hammasi ishlatildi. Oʻzingiz tahrirlashda davom etishingiz mumkin.
API 키가 올바르지 않거나 사용 권한이 없어요. 키를 다시 확인해 주세요.|The API key is wrong or has no permission. Please check it.|API 密钥不正确或没有权限，请重新确认。|Khóa API không đúng hoặc không có quyền. Hãy kiểm tra lại.|API key မမှန်ပါ သို့မဟုတ် အသုံးပြုခွင့် မရှိပါ။ ပြန်စစ်ပါ။|API kaliti notoʻgʻri yoki ruxsati yoʻq. Qayta tekshiring.
AI가 형식에 맞지 않는 답을 보냈어요. 한 번 더 눌러 주세요.|The AI sent an unusable answer. Please press the button again.|AI 返回的格式不正确，请再点一次。|AI trả lời sai định dạng. Hãy bấm lại một lần nữa.|AI က ပုံစံမမှန်သော အဖြေ ပေးခဲ့သည်။ နောက်တစ်ကြိမ် နှိပ်ပါ။|AI notoʻgʻri formatda javob berdi. Yana bir marta bosing.
오늘 AI 사용량을 다 썼어요. 내일 다시 쓰거나, 왼쪽 메뉴에 내 API 키를 넣어 이어서 할 수 있어요.|Today's AI limit is used up. Try again tomorrow, or enter your own API key in the left menu.|今天的 AI 额度已用完。请明天再试，或在左侧菜单输入自己的 API 密钥。|Hôm nay đã hết lượt dùng AI. Hãy thử lại ngày mai hoặc nhập khóa API của bạn ở menu bên trái.|ယနေ့အတွက် AI အသုံးပြုခွင့် ကုန်သွားပါပြီ။ မနက်ဖြန် ပြန်သုံးပါ သို့မဟုတ် ဘယ်ဘက်မီနူးတွင် ကိုယ်ပိုင် API key ထည့်ပါ။|Bugungi AI limiti tugadi. Ertaga qayta urining yoki chap menyuga oʻz API kalitingizni kiriting.
AI 서버가 응답하지 않아요. 잠시 뒤에 다시 눌러 주세요.|The AI server is not responding. Please try again shortly.|AI 服务器没有响应，请稍后再试。|Máy chủ AI không phản hồi. Hãy thử lại sau ít phút.|AI ဆာဗာ မတုံ့ပြန်ပါ။ ခဏနေမှ ပြန်နှိပ်ပါ။|AI serveri javob bermayapti. Birozdan keyin qayta bosing.
JJ 스타씬에서 저장한 파일이 아니에요.|This file was not saved from JJ Star Scene.|这不是由 JJ Star Scene 保存的文件。|Đây không phải tệp được lưu từ JJ Star Scene.|JJ Star Scene မှ သိမ်းထားသော ဖိုင် မဟုတ်ပါ။|Bu JJ Star Scene’dan saqlangan fayl emas.
"""
_D = {}
for _row in _TABLE.strip().split("\n"):
    _c = _row.split("|")
    assert len(_c) == 6, _row
    _D[_c[0]] = dict(zip(("en", "zh", "vi", "my", "uz"), _c[1:]))
_LONG = {
    "CHECK": {
        "ko": "- 주인공이 원하는 것이 첫 장면에서 보이나요?\n- 감정을 말로 설명한 대사가 있나요? 행동으로 바꿔 보세요.\n- 대사를 소리 내어 읽었을 때 그 인물의 말처럼 들리나요?\n- 우리가 실제로 구할 수 있는 장소와 소품인가요?\n- 없어도 이야기가 통하는 장면이 있나요?",
        "en": "- Can we see what the main character wants in the first scene?\n- Does any line explain a feeling in words? Turn it into action.\n- Read the dialogue aloud. Does it sound like that person?\n- Can we really get these places and props?\n- Is there a scene the story can do without?",
        "zh": "- 第一场戏能看出主人公想要什么吗？\n- 有没有用对白直接解释情感？请改成动作。\n- 把对白读出声，像这个人物说的话吗？\n- 这些场地和道具真的能找到吗？\n- 有没有删掉也不影响故事的场景？",
        "vi": "- Cảnh đầu có cho thấy nhân vật chính muốn gì không?\n- Có lời thoại nào giải thích cảm xúc không? Hãy đổi thành hành động.\n- Đọc to lời thoại, có giống cách nói của nhân vật không?\n- Ta có thể thật sự tìm được địa điểm và đạo cụ này không?\n- Có cảnh nào bỏ đi mà truyện vẫn hiểu được không?",
        "my": "- ပထမမြင်ကွင်းတွင် အဓိကဇာတ်ကောင် လိုချင်သည့်အရာကို မြင်ရသလား?\n- ခံစားချက်ကို စကားဖြင့် ရှင်းပြထားသော စကားပြော ရှိသလား? လှုပ်ရှားမှုဖြင့် ပြောင်းကြည့်ပါ။\n- စကားပြောကို အသံထွက်ဖတ်လျှင် ထိုဇာတ်ကောင်၏ စကားလို ကြားရသလား?\n- အမှန်တကယ် ရှာနိုင်သော နေရာနှင့် ပစ္စည်းများ ဟုတ်သလား?\n- မပါလည်း ဇာတ်လမ်းနားလည်နိုင်သော မြင်ကွင်း ရှိသလား?",
        "uz": "- Bosh qahramon nimani xohlashi birinchi sahnada koʻrinadimi?\n- Hissiyotni soʻz bilan tushuntirgan dialog bormi? Uni harakatga aylantiring.\n- Dialogni ovoz chiqarib oʻqiganda, oʻsha qahramon gapirayotgandek eshitiladimi?\n- Bu joy va rekvizitlarni haqiqatan topa olamizmi?\n- Olib tashlansa ham hikoya tushunarli qoladigan sahna bormi?"},
    "TIPS": {
        "ko": "**알아 두세요**\n- AI 버튼이 눌리지 않으면 '1 이야기'의 네 가지 질문에 모두 답을 써 주세요. 하나라도 비어 있으면 버튼이 회색이고 눌리지 않아요.\n- 창을 닫거나 새로고침하면 작품이 사라져요. 왼쪽 메뉴의 '지금까지 저장하기'로 저장하세요.\n- 다음에 이어서 하려면 왼쪽 메뉴에서 저장한 파일을 여세요. 메뉴가 안 보이면 왼쪽 위 ≫를 누르세요.",
        "en": "**Good to know**\n- If you can't press an AI button, answer all four questions in '1 Story'. The button stays gray until all four are filled in.\n- Your work disappears if you close or refresh the page. Use 'Save my work so far' in the left menu.\n- To continue later, open your saved file in the left menu. If you can't see the menu, press ≫ at the top left.",
        "zh": "**使用须知**\n- 如果 AI 按钮点不了，请先回答“1 故事”中的四个问题。只要有一个没填，按钮就是灰色的。\n- 关闭或刷新页面后作品会消失。请用左侧菜单的“保存目前的作品”保存。\n- 下次继续时，在左侧菜单打开保存的文件。看不到菜单时，请点左上角的 ≫。",
        "vi": "**Lưu ý**\n- Nếu không bấm được nút AI, hãy trả lời đủ bốn câu hỏi ở '1 Câu chuyện'. Còn thiếu một câu thì nút vẫn có màu xám.\n- Bài làm sẽ mất nếu bạn đóng hoặc tải lại trang. Hãy dùng 'Lưu bài làm đến đây' ở menu bên trái.\n- Để làm tiếp, mở tệp đã lưu ở menu bên trái. Nếu không thấy menu, nhấn ≫ ở góc trên bên trái.",
        "my": "**သိထားရန်**\n- AI ခလုတ်ကို နှိပ်မရလျှင် '1 ဇာတ်လမ်း' ရှိ မေးခွန်းလေးခုလုံးကို ဖြေပါ။ တစ်ခုလိုနေသေးလျှင် ခလုတ်သည် မီးခိုးရောင်ဖြစ်နေပါမည်။\n- စာမျက်နှာကို ပိတ်လျှင် သို့မဟုတ် refresh လုပ်လျှင် လက်ရာ ပျောက်ပါမည်။ ဘယ်ဘက်မီနူး၏ 'ယခုအထိ သိမ်းရန်' ဖြင့် သိမ်းပါ။\n- နောက်မှ ဆက်လုပ်ရန် ဘယ်ဘက်မီနူးတွင် သိမ်းထားသောဖိုင်ကို ဖွင့်ပါ။ မီနူး မမြင်ရလျှင် ဘယ်ဘက်အပေါ်ရှိ ≫ ကို နှိပ်ပါ။",
        "uz": "**Bilib qoʻying**\n- AI tugmasi bosilmasa, “1 Hikoya”dagi toʻrtta savolning hammasiga javob yozing. Bittasi boʻsh qolsa ham, tugma kulrang boʻlib turadi.\n- Sahifani yopsangiz yoki yangilasangiz, ishingiz yoʻqoladi. Chap menyudagi “Hozirgacha qilinganini saqlash” bilan saqlang.\n- Keyin davom ettirish uchun chap menyuda saqlangan faylni oching. Menyu koʻrinmasa, chap yuqoridagi ≫ ni bosing."},
    "FORM": {
        "ko": "S#1. 장소 / 낮\n\n화면에 보이는 행동\n\n인물 이름\n대사", "en": "S#1. Place / Day\n\nWhat we see on screen\n\nCharacter name\nDialogue",
        "zh": "S#1. 地点 / 白天\n\n画面中看到的动作\n\n人物姓名\n对白", "vi": "S#1. Địa điểm / Ngày\n\nHành động thấy trên màn hình\n\nTên nhân vật\nLời thoại",
        "my": "S#1. နေရာ / နေ့\n\nမျက်နှာပြင်တွင် မြင်ရသော လှုပ်ရှားမှု\n\nဇာတ်ကောင်အမည်\nစကားပြော", "uz": "S#1. Joy / Kunduzi\n\nEkranda koʻrinadigan harakat\n\nQahramon ismi\nDialog"},
}


def now():
    v = st.session_state.get("lang", "ko")
    return v if v in LANGS else "ko"


def T(s, /, **kw):
    g = now()
    v = _LONG[s][g] if s in _LONG else s if g == "ko" else _D.get(s, {}).get(g, s)
    return v.format(**kw) if kw else v


def both(s):
    """고르는 항목은 학생의 언어와 한국어를 함께 보여 주어 용어를 익히게 한다."""
    s = str(s)
    return s if now() == "ko" or s not in _D else f"{T(s)} ({s})"
