"""화면 언어. 한국어 문장을 열쇠로 쓰고, 번역이 없으면 한국어를 그대로 보여 준다."""
import streamlit as st

LANGS = {"ko": "한국어", "en": "English", "zh": "中文", "vi": "Tiếng Việt"}
AI_NAME = {"ko": "한국어", "en": "영어(English)", "zh": "중국어 간체(简体中文)", "vi": "베트남어(Tiếng Việt)"}

# 한국어 | English | 中文 | Tiếng Việt
_TABLE = """
시작|Start|开始|Bắt đầu
이야기|Story|故事|Câu chuyện
시나리오|Screenplay|剧本|Kịch bản
콘티|Storyboard|分镜|Storyboard
영상 프롬프트|Video prompts|视频提示词|Prompt video
저장·출력|Save & export|保存·导出|Lưu & xuất
창작 기록|Creative log|创作记录|Nhật ký sáng tác
수업 모아보기|For the professor|教师汇总|Dành cho giảng viên
단계|Step|步骤|Bước
내 작품|My project|我的作品|Tác phẩm của tôi
내 첫 작품|My first project|我的第一部作品|Tác phẩm đầu tay
나|Me|我|Tôi
이어서 만들기 (저장한 .json 파일)|Continue (open your saved .json file)|继续创作（打开保存的 .json 文件）|Tiếp tục (mở tệp .json đã lưu)
지금까지 저장하기|Save my work so far|保存目前的作品|Lưu bài làm đến đây
새로고침하거나 창을 닫으면 작품이 사라져요. 중간중간 저장해 주세요.|Your work disappears if you refresh or close this page. Save often.|刷新或关闭页面后作品会消失，请随时保存。|Bài làm sẽ mất nếu bạn tải lại hoặc đóng trang. Hãy lưu thường xuyên.
AI 연결|AI connection|AI 连接|Kết nối AI
AI가 연결되어 있어요.|The AI is connected.|AI 已连接。|AI đã được kết nối.
참여 코드|Class code|参与代码|Mã lớp học
공용 AI가 아직 연결되지 않았어요. 예시 보기와 직접 쓰기는 모두 쓸 수 있어요.|The shared AI is not connected yet. You can still view the examples and write on your own.|公用 AI 尚未连接。您仍可以查看示例并自行写作。|AI dùng chung chưa được kết nối. Bạn vẫn có thể xem ví dụ và tự viết.
내 Gemini API 키 (선택)|My Gemini API key (optional)|我的 Gemini API 密钥（可选）|Khóa API Gemini của tôi (không bắt buộc)
이 접속에서만 쓰고 작품 파일에 저장하지 않아요. 공용 사용량이 끝났을 때 넣으세요.|Used only in this session and never saved in your project file. Use it when the shared limit runs out.|仅在本次访问中使用，不会保存到作品文件。公用额度用完时再填写。|Chỉ dùng trong phiên này và không lưu vào tệp tác phẩm. Hãy nhập khi hết lượt dùng chung.
이번 접속에서 AI를 {n}회 썼어요.|You have used the AI {n} times in this session.|本次访问已使用 AI {n} 次。|Bạn đã dùng AI {n} lần trong phiên này.
무료 Gemini에 넣은 글은 Google의 서비스 개선에 쓰일 수 있어요. 실명, 연락처, 공개 전 원고는 넣지 마세요.|Text sent to the free Gemini service may be used to improve Google's services. Do not enter real names, contact details or unpublished manuscripts.|输入免费 Gemini 的文字可能被用于改进 Google 服务。请勿输入真实姓名、联系方式或未公开的稿件。|Nội dung gửi đến Gemini miễn phí có thể được dùng để cải thiện dịch vụ của Google. Đừng nhập tên thật, thông tin liên lạc hoặc bản thảo chưa công bố.
예시 작품은 한국어로 되어 있어요.|The example project is written in Korean.|示例作品为韩语。|Tác phẩm mẫu được viết bằng tiếng Hàn.
문장을 장면으로, 장면을 샷으로|From sentence to scene, from scene to shot|从文字到场景，从场景到镜头|Từ câu chữ thành cảnh, từ cảnh thành cú máy
전주대학교 영화방송학과 학생을 위한 시나리오·콘티 창작 도구|A screenplay and storyboard tool for students of Film and Broadcasting at Jeonju University|为全州大学电影广播专业学生打造的剧本与分镜创作工具|Công cụ sáng tác kịch bản và storyboard cho sinh viên ngành Điện ảnh - Truyền hình, Đại học Jeonju
네 가지 질문에 내가 먼저 답한다|I answer four questions first|先由我回答四个问题|Tôi trả lời bốn câu hỏi trước
지문, 행동, 대사로 쓴다|Write in action lines and dialogue|用动作描写和对白来写|Viết bằng mô tả hành động và lời thoại
샷과 앵글을 고르고 이유를 적는다|Choose shots and angles, and say why|选择景别和角度，并写下理由|Chọn cỡ cảnh, góc máy và ghi lý do
컷마다 영상 AI용 문장을 만든다|Get a video-AI prompt for each shot|为每个镜头生成视频 AI 提示词|Tạo câu lệnh cho AI video theo từng cú máy
내 이야기로 시작하기|Start with my own story|从我的故事开始|Bắt đầu với câu chuyện của tôi
AI가 먼저 쓰지 않습니다. 네 가지 질문에 내가 먼저 답하면, 그 설정 안에서만 AI가 돕습니다.|The AI does not write first. You answer four questions, and the AI helps only within what you decided.|AI 不会先动笔。您先回答四个问题，AI 只在您的设定范围内提供帮助。|AI không viết trước. Bạn trả lời bốn câu hỏi trước, sau đó AI chỉ hỗ trợ trong phạm vi bạn đã đặt ra.
하던 작품 계속하기|Continue my project|继续我的作品|Tiếp tục tác phẩm đang làm
지금 작품을 지우고 새로 만들기|Delete this project and start over|删除当前作品并重新开始|Xóa tác phẩm hiện tại và làm mới
새 작품|New project|新作品|Tác phẩm mới
시작하기|Start|开始创作|Bắt đầu
완성된 예시|Finished example|完整示例|Ví dụ hoàn chỉnh
처음이라면 이렇게 쓰세요|New here? Here's how to use it|第一次使用？请看使用方法|Lần đầu dùng? Hãy làm như sau
지금 {n}단계 / 전체 {m}단계|Step {n} of {m}|第 {n} 步 / 共 {m} 步|Bước {n} / {m}
네 가지 질문에 내 생각을 짧게 적고, 'AI에게 질문 받기'를 눌러 생각을 정리해요.|Answer four short questions, then ask the AI for questions that help you organize your ideas.|简短回答四个问题，再让 AI 向你提问，帮助整理思路。|Trả lời ngắn bốn câu hỏi, rồi nhận câu hỏi từ AI để sắp xếp ý tưởng.
시놉시스와 시나리오 초안을 만든 뒤, 내 말로 고쳐요. 처음부터 직접 써도 돼요.|Draft a synopsis and screenplay, then rewrite them in your own words. You can also write from scratch.|生成故事梗概和剧本草稿后，用自己的话修改。也可以从头自己写。|Tạo bản nháp tóm tắt và kịch bản, rồi sửa theo cách của bạn. Bạn cũng có thể tự viết từ đầu.
시나리오를 컷으로 나누고, 샷과 앵글을 바꿔 보며 고른 이유를 적어요.|Break the screenplay into shots, try different sizes and angles, and note why you chose them.|把剧本分成镜头，尝试不同景别和角度，并写下选择的理由。|Chia kịch bản thành các cảnh quay, thử cỡ cảnh và góc máy, rồi ghi lý do lựa chọn.
컷마다 나온 영어 문장을 복사해 영상 AI에 붙여 넣어요.|Copy the English prompt for each shot and paste it into a video AI.|复制每个镜头的英文提示词，粘贴到视频 AI 中。|Sao chép câu lệnh tiếng Anh của từng cảnh và dán vào AI tạo video.
AI 초안에서 내가 얼마나 고쳤는지 보고, 마친 뒤 자기 점검을 해요.|See how much you changed the AI draft, then complete the self-check.|查看你对 AI 草稿修改了多少，完成后进行自我检查。|Xem bạn đã sửa bản nháp AI bao nhiêu, rồi tự đánh giá sau khi hoàn thành.
작품 파일과 제작 노트 PDF를 내려받아요.|Download your project file and the production notes PDF.|下载作品文件和制作笔记 PDF。|Tải tệp tác phẩm và PDF ghi chú sản xuất.
새 작품 만들기|Create a new project|创建新作品|Tạo tác phẩm mới
완성된 예시 먼저 보기|See a finished example first|先看完整示例|Xem trước ví dụ hoàn chỉnh
소설이 시나리오와 콘티로 바뀌는 과정을 봅니다. AI 사용량이 줄지 않아요.|See how a novel becomes a screenplay and storyboard. This does not use your AI limit.|查看小说如何变成剧本和分镜，不会消耗 AI 次数。|Xem tiểu thuyết trở thành kịch bản và storyboard như thế nào. Không tốn lượt dùng AI.
예시 고르기|Choose an example|选择示例|Chọn ví dụ
출간 소설을 각색한 드라마|A drama adapted from a published novel|改编自已出版小说的剧情片|Phim tâm lý chuyển thể từ tiểu thuyết đã xuất bản
실제 촬영된 어린이 판타지|A children's fantasy that was actually filmed|已实际拍摄的儿童奇幻片|Phim giả tưởng thiếu nhi đã được quay thật
하던 작품을 닫고 예시 열기|Close my project and open the example|关闭我的作品并打开示例|Đóng tác phẩm đang làm và mở ví dụ
예시 작품 열기|Open the example|打开示例作品|Mở tác phẩm mẫu
수업을 위해 교수자가 만든 도구이며, 전주대학교의 공식 서비스가 아닙니다.|Made by an instructor for class use. This is not an official service of Jeonju University.|本工具由授课教师为课堂制作，并非全州大学官方服务。|Công cụ do giảng viên làm cho lớp học, không phải dịch vụ chính thức của Đại học Jeonju.
시작 전 자기 점검 (1분)|Self-check before you start (1 min)|开始前自我检查（1 分钟）|Tự đánh giá trước khi bắt đầu (1 phút)
완성한 뒤 같은 문항에 다시 답해서 무엇이 늘었는지 비교합니다. 1 전혀 아니다, 5 매우 그렇다|You will answer the same items again at the end to see what has grown. 1 = not at all, 5 = very much|完成后再次回答相同问题，比较有哪些进步。1 完全不是，5 非常是|Bạn sẽ trả lời lại các mục này sau khi hoàn thành để so sánh tiến bộ. 1 = hoàn toàn không, 5 = rất đúng
점검 저장|Save self-check|保存检查|Lưu đánh giá
이야기의 구조(목표, 방해물, 변화)를 스스로 세울 수 있다|I can build a story structure (goal, obstacle, change) on my own|我能独立搭建故事结构（目标、障碍、变化）|Tôi có thể tự xây dựng cấu trúc truyện (mục tiêu, trở ngại, thay đổi)
시나리오 형식에 맞춰 장면을 쓸 수 있다|I can write scenes in screenplay format|我能按剧本格式写场景|Tôi có thể viết cảnh đúng định dạng kịch bản
장면을 여러 개의 샷으로 나눌 수 있다|I can break a scene into several shots|我能把一场戏分成多个镜头|Tôi có thể chia một cảnh thành nhiều cú máy
샷 크기와 앵글을 고른 이유를 설명할 수 있다|I can explain why I chose a shot size and angle|我能说明选择景别和角度的理由|Tôi có thể giải thích lý do chọn cỡ cảnh và góc máy
AI가 쓴 결과를 판단하고 고칠 수 있다|I can judge and revise what the AI writes|我能判断并修改 AI 写的内容|Tôi có thể đánh giá và chỉnh sửa kết quả của AI
작품 제목|Title|作品标题|Tên tác phẩm
장르|Genre|类型|Thể loại
길이(분)|Length (min)|时长（分钟）|Thời lượng (phút)
주제: 이 이야기로 하고 싶은 말|Theme: what I want to say with this story|主题：我想通过故事表达什么|Chủ đề: điều tôi muốn nói qua câu chuyện
누가 보나요? (관객)|Who will watch it? (audience)|给谁看？（观众）|Ai sẽ xem? (khán giả)
네 가지 질문|Four questions|四个问题|Bốn câu hỏi
누구의 이야기인가요?|Whose story is it?|这是谁的故事？|Đây là câu chuyện của ai?
이름, 나이, 이 사람의 버릇이나 결핍|Name, age, a habit or something this person lacks|姓名、年龄、习惯或缺失|Tên, tuổi, thói quen hoặc điều còn thiếu
무엇이 막고 있나요?|What stands in the way?|是什么在阻碍？|Điều gì đang cản trở?
사람, 상황, 시간, 혹은 자기 자신|A person, a situation, time, or themselves|人、处境、时间，或者自己|Một người, hoàn cảnh, thời gian hoặc chính bản thân
무엇을 간절히 원하나요?|What do they want badly?|迫切想要什么？|Nhân vật khao khát điều gì?
화면에 보이는 구체적인 목표|A concrete goal we can see on screen|能在画面中看到的具体目标|Mục tiêu cụ thể có thể thấy trên màn hình
끝에서 무엇이 달라지나요?|What is different at the end?|结尾有什么改变？|Cuối cùng điều gì thay đổi?
처음과 다른 선택이나 표정|A choice or an expression that differs from the beginning|与开头不同的选择或表情|Một lựa chọn hay nét mặt khác với lúc đầu
네 가지에 모두 답하면 AI 질문 받기와 다음 단계의 초안 쓰기가 열려요.|Answer all four to unlock questions from the AI and drafting in the next step.|回答全部四个问题后，即可获得 AI 提问并使用下一步的草稿功能。|Trả lời đủ bốn câu để mở phần câu hỏi của AI và viết nháp ở bước sau.
AI에게 질문 받기|Get questions from the AI|让 AI 向我提问|Nhận câu hỏi từ AI
답을 써 주지 않고, 더 생각할 질문 세 개를 돌려줘요.|It will not write answers. It gives you three questions to think about.|不会替您写答案，只给出三个值得思考的问题。|AI không viết câu trả lời mà đưa ra ba câu hỏi để bạn suy nghĩ thêm.
이야기를 읽고 질문을 고르고 있어요...|Reading your story and choosing questions...|正在阅读故事并挑选问题……|Đang đọc câu chuyện và chọn câu hỏi...
좋은 점|What works well|优点|Điểm tốt
내 메모: 질문에 대한 답, 떠오른 장면이나 대사|My notes: answers, scenes or lines that come to mind|我的笔记：对问题的回答、想到的场景或对白|Ghi chú của tôi: câu trả lời, cảnh hoặc lời thoại nảy ra
다음: 시나리오|Next: Screenplay|下一步：剧本|Tiếp: Kịch bản
AI 초안은 '이야기'의 네 가지 질문에 모두 답해야 쓸 수 있어요. 직접 쓰는 것은 지금도 됩니다.|AI drafts unlock after you answer the four questions in 'Story'. You can write on your own right now.|回答“故事”中的四个问题后才能使用 AI 草稿。现在也可以自己直接写。|Bản nháp AI chỉ mở khi bạn trả lời đủ bốn câu ở bước 'Câu chuyện'. Bạn vẫn có thể tự viết ngay bây giờ.
시놉시스|Synopsis|故事梗概|Tóm tắt truyện
AI 초안 다시 쓰기|Redo AI draft|重新生成 AI 草稿|Viết lại bản nháp AI
AI 초안 쓰기|Write AI draft|生成 AI 草稿|Viết bản nháp AI
지금 적힌 로그라인과 시놉시스를 바꿉니다.|This replaces your current logline and synopsis.|将替换当前的一句话故事和梗概。|Thao tác này sẽ thay logline và tóm tắt hiện tại.
시놉시스를 쓰고 있어요...|Writing the synopsis...|正在写故事梗概……|Đang viết tóm tắt...
로그라인 (한 문장 줄거리)|Logline (the story in one sentence)|一句话故事（Logline）|Logline (câu chuyện trong một câu)
AI 초안에서 {n}% 달라졌어요.|{n}% different from the AI draft.|与 AI 草稿相比改动了 {n}%。|Khác {n}% so với bản nháp AI.
지금 적힌 시나리오를 바꿉니다.|This replaces your current screenplay.|将替换当前的剧本。|Thao tác này sẽ thay kịch bản hiện tại.
시놉시스가 있어야 쓸 수 있어요.|You need a synopsis first.|需要先有故事梗概。|Cần có tóm tắt trước.
장면을 나누고 대사를 쓰고 있어요...|Dividing scenes and writing dialogue...|正在划分场景并撰写对白……|Đang chia cảnh và viết lời thoại...
시나리오 본문|Screenplay text|剧本正文|Nội dung kịch bản
장면 구분표|Scene breakdown|场景表|Bảng phân cảnh
시나리오의 'S#번호. 장소 / 시간'과 콘티를 읽어 자동으로 모읍니다. 장소별로 묶으면 촬영 순서를 짤 수 있어요.|Collected automatically from 'S#number. place / time' and your storyboard. Group by place to plan the shooting order.|根据“S#编号. 地点 / 时间”和分镜自动汇总。按地点归类即可安排拍摄顺序。|Tự động tổng hợp từ 'S#số. địa điểm / thời gian' và storyboard. Nhóm theo địa điểm để lên thứ tự quay.
고칠 때 확인할 것|Revision checklist|修改时的检查要点|Điều cần kiểm tra khi sửa
다음: 콘티|Next: Storyboard|下一步：分镜|Tiếp: Storyboard
화면 분위기|Visual mood|画面氛围|Không khí hình ảnh
예: 차분한 다큐 느낌, 낮은 채도|e.g. quiet documentary feel, muted colors|例：安静的纪录片感、低饱和度|VD: cảm giác tài liệu trầm lắng, màu nhạt
컷 수|Number of shots|镜头数|Số cú máy
지금 콘티를 지우고 새로 나누기|Delete this storyboard and make a new one|删除当前分镜并重新划分|Xóa storyboard hiện tại và chia lại
시나리오를 콘티로 나누기|Turn the screenplay into a storyboard|把剧本分成分镜|Chia kịch bản thành storyboard
시나리오가 있어야 나눌 수 있어요.|You need a screenplay first.|需要先有剧本。|Cần có kịch bản trước.
장면을 샷으로 나누고 있어요. 30초쯤 걸릴 수 있어요...|Breaking scenes into shots. This may take about 30 seconds...|正在把场景分成镜头，大约需要 30 秒……|Đang chia cảnh thành cú máy. Có thể mất khoảng 30 giây...
{n}컷, {s}초 분량을 담았어요. 그림은 샷 크기, 앵글, 움직임 값에 맞춰 앱이 직접 그립니다. 값을 바꾸면 그림도 바로 바뀌어요.|{n} shots, {s} seconds. The app draws each picture from the shot size, angle and movement. Change a value and the picture changes.|共 {n} 个镜头，{s} 秒。图像由应用根据景别、角度和运动绘制，修改数值后图像会立即变化。|{n} cú máy, {s} giây. Ứng dụng tự vẽ hình theo cỡ cảnh, góc máy và chuyển động. Đổi giá trị thì hình đổi ngay.
샷 크기|Shot size|景别|Cỡ cảnh
앵글|Angle|角度|Góc máy
카메라 움직임|Camera movement|镜头运动|Chuyển động máy
화면|Action on screen|画面|Hình ảnh trên màn hình
대사|Dialogue|对白|Lời thoại
소리|Sound|声音|Âm thanh
이 구도를 고른 이유|Why I chose this composition|选择这个构图的理由|Lý do chọn bố cục này
컷 {n} 자세히: 장소, 인물, 길이, 그림 바꾸기|Shot {n} details: place, people, length, picture|镜头 {n} 详情：地点、人物、时长、更换图像|Chi tiết cú máy {n}: địa điểm, nhân vật, thời lượng, đổi hình
샷 구성|Shot mix|镜头构成|Tỷ lệ cỡ cảnh
같은 샷 크기가 세 번 이상 이어져요: 컷 {x}. 크기나 앵글을 바꿔 보세요.|The same shot size repeats three times or more: shots {x}. Try another size or angle.|相同景别连续出现三次以上：镜头 {x}。试着更换景别或角度。|Cùng cỡ cảnh lặp lại từ ba lần trở lên: cú máy {x}. Hãy thử đổi cỡ cảnh hoặc góc máy.
장면 번호|Scene number|场号|Số cảnh
길이(초)|Length (sec)|时长（秒）|Thời lượng (giây)
장소|Place|地点|Địa điểm
시간|Time|时间|Thời gian
인물 수|Number of people|人数|Số nhân vật
인물 나이|Age|人物年龄|Độ tuổi
표정|Expression|表情|Nét mặt
자세|Pose|姿势|Tư thế
위치|Position|位置|Vị trí
소품|Prop|道具|Đạo cụ
효과|Effect|效果|Hiệu ứng
머리|Hair|发型|Kiểu tóc
착용·행동|Gear / action|佩戴·动作|Đồ đeo / hành động
영어 장면 묘사 (영상 프롬프트에 들어가요)|Scene description in English (used in the video prompt)|英文场景描述（用于视频提示词）|Mô tả cảnh bằng tiếng Anh (dùng trong prompt video)
직접 그린 그림, 현장 사진, 다른 AI로 만든 이미지 넣기|Add your own drawing, a location photo or an image made elsewhere|添加自己的手绘、现场照片或其他 AI 生成的图片|Thêm hình tự vẽ, ảnh hiện trường hoặc ảnh tạo bằng AI khác
이 그림 파일은 열 수 없어요. PNG나 JPG로 바꿔 주세요.|This image cannot be opened. Please use PNG or JPG.|无法打开此图片，请改用 PNG 或 JPG。|Không mở được hình này. Hãy dùng PNG hoặc JPG.
AI 이미지|AI image|AI 图像|Ảnh AI
이미지를 만들고 있어요...|Making the image...|正在生成图像……|Đang tạo ảnh...
스케치로 되돌리기|Back to sketch|恢复草图|Trở lại bản phác
위로|Move up|上移|Lên
아래로|Move down|下移|Xuống
컷 삭제|Delete shot|删除镜头|Xóa cú máy
**컷 {n}** · 장면 {a} · {b}초|**Shot {n}** · Scene {a} · {b}s|**镜头 {n}** · 第 {a} 场 · {b} 秒|**Cú máy {n}** · Cảnh {a} · {b} giây
컷 추가|Add a shot|添加镜头|Thêm cú máy
다음: 프롬프트|Next: Prompts|下一步：提示词|Tiếp: Prompt
콘티를 먼저 만들면 컷마다 프롬프트가 자동으로 나와요.|Make a storyboard first and a prompt appears for every shot.|先制作分镜，每个镜头都会自动生成提示词。|Hãy làm storyboard trước, prompt cho từng cú máy sẽ tự hiện ra.
콘티로 가기|Go to Storyboard|前往分镜|Đến Storyboard
컷마다 복사해서 쓰는 영상 AI에 붙여 넣으세요. 인물과 화풍 설명이 모든 컷에 똑같이 들어가 컷이 바뀌어도 같은 작품처럼 보이도록 돕습니다.|Copy each prompt into the video AI you use. The same character and style description goes into every shot, so the shots look like one film.|将每个提示词复制到您使用的视频 AI 中。每个镜头都包含相同的人物和画风描述，使作品保持统一。|Sao chép từng prompt vào AI video bạn dùng. Mô tả nhân vật và phong cách giống nhau ở mọi cú máy giúp phim thống nhất.
인물 고정 묘사 (영어)|Character description (English)|人物固定描述（英文）|Mô tả nhân vật cố định (tiếng Anh)
화풍과 조명 (영어)|Style and lighting (English)|画风与灯光（英文）|Phong cách và ánh sáng (tiếng Anh)
영어 장면 묘사가 비어 있어 한국어 설명을 넣었어요. '콘티'의 컷 자세히에서 채울 수 있어요.|The English description is empty, so your own text was used. Fill it in under the shot details in 'Storyboard'.|英文描述为空，因此使用了您的原文。可在“分镜”的镜头详情中填写。|Mô tả tiếng Anh đang trống nên đã dùng nội dung của bạn. Bạn có thể điền ở phần chi tiết trong 'Storyboard'.
프롬프트 전체 받기 (.txt)|Download all prompts (.txt)|下载全部提示词 (.txt)|Tải tất cả prompt (.txt)
다음: 창작 기록|Next: Creative log|下一步：创作记录|Tiếp: Nhật ký sáng tác
만드는 순서|How it works|创作步骤|Các bước thực hiện
다음: 저장·출력|Next: Save & export|下一步：保存·导出|Tiếp: Lưu & xuất
기획|Plan|策划|Ý tưởng
아직 비어 있는 부분: {x}. 지금 있는 내용만으로도 출력할 수 있어요.|Still empty: {x}. You can export what you have now.|尚未填写：{x}。现有内容也可以导出。|Phần còn trống: {x}. Bạn vẫn có thể xuất nội dung hiện có.
제작 노트 PDF|Production notes PDF|制作笔记 PDF|Sổ tay sản xuất PDF
기획, 시나리오, 콘티, 촬영 계획, 프롬프트, 창작 기록을 한 권으로 묶습니다.|Your plan, screenplay, storyboard, shooting plan, prompts and creative log in one booklet.|将策划、剧本、分镜、拍摄计划、提示词和创作记录合为一册。|Gộp ý tưởng, kịch bản, storyboard, kế hoạch quay, prompt và nhật ký sáng tác thành một cuốn.
PDF 만들기|Make PDF|生成 PDF|Tạo PDF
PDF를 묶고 있어요...|Making the PDF...|正在生成 PDF……|Đang tạo PDF...
PDF 받기|Download PDF|下载 PDF|Tải PDF
작품 파일|Project file|作品文件|Tệp tác phẩm
나중에 이어서 고치거나 교수님께 제출할 때 씁니다. 왼쪽 메뉴에서 다시 열 수 있어요.|Use it to continue later or to hand in to your professor. Reopen it from the left menu.|用于日后继续修改或提交给教授，可在左侧菜单中重新打开。|Dùng để sửa tiếp sau này hoặc nộp cho giảng viên. Có thể mở lại ở menu bên trái.
작품 파일 받기 (.json)|Download project file (.json)|下载作品文件 (.json)|Tải tệp tác phẩm (.json)
시나리오 글|Screenplay text file|剧本文本|Tệp văn bản kịch bản
한글이나 워드에 붙여 넣을 수 있는 텍스트입니다.|Plain text you can paste into a word processor.|可粘贴到文字处理软件的纯文本。|Văn bản thuần có thể dán vào phần mềm soạn thảo.
시나리오 받기 (.txt)|Download screenplay (.txt)|下载剧本 (.txt)|Tải kịch bản (.txt)
AI가 쓴 초안과 지금 작품을 비교해 내가 무엇을 바꿨는지 보여 줍니다. 숫자는 글자가 달라진 정도이고 작품의 점수가 아닙니다.|Compares the AI draft with your current work to show what you changed. The number shows how much the text differs. It is not a grade.|将 AI 草稿与当前作品进行比较，显示您的修改。数字表示文字差异程度，并非作品评分。|So sánh bản nháp AI với tác phẩm hiện tại để thấy bạn đã thay đổi gì. Con số là mức độ khác nhau của chữ, không phải điểm.
초안 없음|No AI draft|无草稿|Không có nháp
시놉시스에서 바뀐 정도|Synopsis changed|梗概改动程度|Mức thay đổi tóm tắt
시나리오에서 바뀐 정도|Screenplay changed|剧本改动程度|Mức thay đổi kịch bản
고치거나 뺀 AI 컷|AI shots revised or cut|修改或删除的 AI 镜头|Cú máy AI đã sửa hoặc bỏ
완성 후 자기 점검|Self-check after finishing|完成后自我检查|Tự đánh giá sau khi hoàn thành
예시 작품에는 점검 결과가 없어요. 내 작품을 만들면 기록할 수 있습니다.|The example has no self-check. Create your own project to record one.|示例作品没有检查结果。创建自己的作品后即可记录。|Tác phẩm mẫu không có kết quả đánh giá. Hãy tạo tác phẩm của bạn để ghi lại.
닉네임 (실명 대신)|Nickname (not your real name)|昵称（请勿使用真名）|Biệt danh (không dùng tên thật)
소감: AI와 만들면서 도움이 된 점, 불편했던 점|Comments: what helped and what was inconvenient about working with the AI|感想：使用 AI 创作时有帮助的地方和不便之处|Cảm nhận: điều hữu ích và điều bất tiện khi làm cùng AI
저장했어요. '저장·출력'에서 작품 파일을 받아 교수님께 제출하세요.|Saved. Download your project file in 'Save & export' and hand it in to your professor.|已保存。请在“保存·导出”中下载作品文件并提交给教授。|Đã lưu. Hãy tải tệp tác phẩm ở 'Lưu & xuất' và nộp cho giảng viên.
문항|Item|项目|Mục
시작 전|Before|开始前|Trước
완성 후|After|完成后|Sau
변화|Change|变化|Thay đổi
작업 순서|Work history|操作顺序|Trình tự làm việc
시각|Time|时间|Thời điểm
한 일|What was done|操作内容|Việc đã làm
장면|Scene|场|Cảnh
말하는 인물|Speaking characters|说话人物|Nhân vật có thoại
컷|Shots|镜头|Cú máy
콘티(초)|Storyboard (sec)|分镜（秒）|Storyboard (giây)
한국어 대본|Korean script|韩语剧本|Kịch bản tiếng Hàn
내 언어로 쓴 시나리오를 뜻을 바꾸지 않고 한국어로 옮깁니다. 배우와 스태프, 교수님과 함께 볼 때 쓰세요.|Translates the screenplay you wrote into Korean without changing its meaning. Use it with your cast, crew and professor.|将您用母语写的剧本原意不变地译成韩语，供演员、剧组和教授共同使用。|Dịch kịch bản bạn viết sang tiếng Hàn mà không đổi ý. Dùng khi làm việc với diễn viên, đoàn phim và giảng viên.
한국어로 옮기기|Translate into Korean|译成韩语|Dịch sang tiếng Hàn
한국어로 옮기고 있어요...|Translating into Korean...|正在译成韩语……|Đang dịch sang tiếng Hàn...
배울 만한 한국어 표현|Useful Korean expressions|值得学习的韩语表达|Cách diễn đạt tiếng Hàn đáng học
옮긴 문장이 내 뜻과 같은지 친구나 교수님과 한 번 읽어 보세요.|Read it once with a friend or your professor to check it says what you meant.|请与朋友或教授一起读一遍，确认译文符合您的原意。|Hãy đọc lại cùng bạn bè hoặc giảng viên để chắc rằng bản dịch đúng ý bạn.
영화 용어 한국어로 알기|Film terms in Korean|电影术语韩语对照|Thuật ngữ điện ảnh tiếng Hàn
한국어|Korean|韩语|Tiếng Hàn
뜻|Meaning|意思|Nghĩa
지문|Action line|动作描写|Mô tả hành động
로그라인|Logline|一句话故事|Logline
드라마|Drama|剧情|Tâm lý
코미디|Comedy|喜剧|Hài
로맨스|Romance|爱情|Lãng mạn
스릴러|Thriller|惊悚|Giật gân
공포|Horror|恐怖|Kinh dị
SF·판타지|Sci-fi & fantasy|科幻·奇幻|Viễn tưởng
다큐멘터리|Documentary|纪录片|Tài liệu
광고·홍보|Advertising|广告·宣传|Quảng cáo
뮤직비디오|Music video|音乐视频|MV ca nhạc
기타|Other|其他|Khác
익스트림 롱샷|Extreme long shot|大远景|Đại toàn cảnh
롱샷|Long shot|远景|Viễn cảnh
풀샷|Full shot|全景|Toàn cảnh
미디엄샷|Medium shot|中景|Trung cảnh
웨이스트샷|Waist shot|中近景（腰部以上）|Cảnh ngang hông
인서트샷|Insert shot|插入镜头|Cảnh chèn chi tiết
바스트샷|Bust shot|近景（胸像）|Cận trung cảnh
클로즈업|Close-up|特写|Cận cảnh
익스트림 클로즈업|Extreme close-up|大特写|Đặc tả
아이레벨|Eye level|平视|Ngang tầm mắt
하이앵글|High angle|俯拍|Góc cao
로우앵글|Low angle|仰拍|Góc thấp
버즈아이|Bird's-eye view|鸟瞰|Nhìn từ trên xuống
오버숄더|Over the shoulder|过肩镜头|Qua vai
시점샷|Point of view|主观镜头|Góc nhìn nhân vật
더치앵글|Dutch angle|倾斜镜头|Góc nghiêng
고정|Static|固定|Máy tĩnh
팬|Pan|横摇|Lia ngang
틸트|Tilt|纵摇|Lia dọc
줌인|Zoom in|推近变焦|Zoom vào
줌아웃|Zoom out|拉远变焦|Zoom ra
달리|Dolly in|推轨|Đẩy máy vào
트래킹|Tracking|跟拍|Máy chạy theo
핸드헬드|Handheld|手持|Cầm tay
실내|Interior|室内|Trong nhà
사무실|Office|办公室|Văn phòng
주방|Kitchen|厨房|Nhà bếp
화장실|Bathroom|洗手间|Phòng vệ sinh
교실|Classroom|教室|Lớp học
복도|Hallway|走廊|Hành lang
강당|Hall / gym|礼堂|Hội trường
운동장|Schoolyard|操场|Sân trường
거리|Street|街道|Đường phố
자연|Nature|自然|Thiên nhiên
단색 배경|Plain background|纯色背景|Nền trơn
낮|Day|白天|Ngày
밤|Night|夜晚|Đêm
왼쪽|Left|左|Trái
가운데|Center|中间|Giữa
오른쪽|Right|右|Phải
없음|None|无|Không có
휴대폰|Phone|手机|Điện thoại
책·편지|Book / letter|书·信|Sách / thư
사진|Photograph|照片|Bức ảnh
문|Door|门|Cửa
컵|Cup|杯子|Cốc
카메라|Camera|相机|Máy ảnh
공|Ball|球|Quả bóng
솜사탕|Cotton candy|棉花糖|Kẹo bông
고민통|Worry box|烦恼箱|Hộp tâm sự
버스|Bus|公交车|Xe buýt
풍선 버스|Balloon bus|气球巴士|Xe buýt bóng bay
모니터|Monitor|显示器|Màn hình
노트|Notebook|笔记本|Sổ tay
지운 노트|Notebook with a line crossed out|划掉一行的笔记本|Sổ có dòng bị xóa
커피메이커|Coffee maker|咖啡机|Máy pha cà phê
기타 소품|Other prop|其他道具|Đạo cụ khác
어른|Adult|成人|Người lớn
어린이|Child|儿童|Trẻ em
젤리 바닥|Jelly floor|果冻地面|Sàn thạch
반짝임|Glow|闪光|Lấp lánh
그늘|Shadow|阴影|Bóng tối
무표정|Neutral|无表情|Không biểu cảm
웃음|Smile|笑|Cười
놀람|Surprised|惊讶|Ngạc nhiên
눈물|Tears|流泪|Rơi lệ
눈 감음|Eyes closed|闭眼|Nhắm mắt
짧은 머리|Short hair|短发|Tóc ngắn
단발|Bob|齐肩短发|Tóc ngang vai
긴 머리|Long hair|长发|Tóc dài
헤드셋|Headset|耳麦|Tai nghe có mic
통화 중|On the phone|打电话|Đang gọi điện
서 있음|Standing|站立|Đứng
앉음|Sitting|坐着|Ngồi
뒷모습|From behind|背影|Nhìn từ sau
Gemini API 키가 아직 없어요. 왼쪽 메뉴의 'AI 연결'을 확인해 주세요.|There is no Gemini API key yet. Check 'AI connection' in the left menu.|尚未设置 Gemini API 密钥，请查看左侧菜单的“AI 连接”。|Chưa có khóa API Gemini. Hãy xem 'Kết nối AI' ở menu bên trái.
왼쪽 메뉴의 'AI 연결'에 참여 코드를 입력해 주세요.|Enter the class code under 'AI connection' in the left menu.|请在左侧菜单的“AI 连接”中输入参与代码。|Hãy nhập mã lớp ở 'Kết nối AI' trong menu bên trái.
한 번 접속해서 쓸 수 있는 AI 횟수(20회)를 모두 썼어요. 직접 수정은 계속할 수 있어요.|You have used all 20 AI requests for this session. You can keep editing on your own.|本次访问的 20 次 AI 使用次数已用完，您仍可自行修改。|Bạn đã dùng hết 20 lượt AI của phiên này. Bạn vẫn có thể tự chỉnh sửa.
API 키가 올바르지 않거나 사용 권한이 없어요. 키를 다시 확인해 주세요.|The API key is wrong or has no permission. Please check it.|API 密钥不正确或没有权限，请重新确认。|Khóa API không đúng hoặc không có quyền. Hãy kiểm tra lại.
AI가 형식에 맞지 않는 답을 보냈어요. 한 번 더 눌러 주세요.|The AI sent an unusable answer. Please press the button again.|AI 返回的格式不正确，请再点一次。|AI trả lời sai định dạng. Hãy bấm lại một lần nữa.
오늘 AI 사용량을 다 썼어요. 내일 다시 쓰거나, 왼쪽 메뉴에 내 API 키를 넣어 이어서 할 수 있어요.|Today's AI limit is used up. Try again tomorrow, or enter your own API key in the left menu.|今天的 AI 额度已用完。请明天再试，或在左侧菜单输入自己的 API 密钥。|Hôm nay đã hết lượt dùng AI. Hãy thử lại ngày mai hoặc nhập khóa API của bạn ở menu bên trái.
AI 서버가 응답하지 않아요. 잠시 뒤에 다시 눌러 주세요.|The AI server is not responding. Please try again shortly.|AI 服务器没有响应，请稍后再试。|Máy chủ AI không phản hồi. Hãy thử lại sau ít phút.
JJ 스타씬에서 저장한 파일이 아니에요.|This file was not saved from JJ Star Scene.|这不是由 JJ Star Scene 保存的文件。|Đây không phải tệp được lưu từ JJ Star Scene.
"""
_D = {}
for _row in _TABLE.strip().split("\n"):
    _c = _row.split("|")
    assert len(_c) == 4, _row
    _D[_c[0]] = dict(zip(("en", "zh", "vi"), _c[1:]))
_LONG = {
    "CHECK": {
        "ko": "- 주인공이 원하는 것이 첫 장면에서 보이나요?\n- 감정을 말로 설명한 대사가 있나요? 행동으로 바꿔 보세요.\n- 대사를 소리 내어 읽었을 때 그 인물의 말처럼 들리나요?\n- 우리가 실제로 구할 수 있는 장소와 소품인가요?\n- 없어도 이야기가 통하는 장면이 있나요?",
        "en": "- Can we see what the main character wants in the first scene?\n- Does any line explain a feeling in words? Turn it into action.\n- Read the dialogue aloud. Does it sound like that person?\n- Can we really get these places and props?\n- Is there a scene the story can do without?",
        "zh": "- 第一场戏能看出主人公想要什么吗？\n- 有没有用对白直接解释情感？请改成动作。\n- 把对白读出声，像这个人物说的话吗？\n- 这些场地和道具真的能找到吗？\n- 有没有删掉也不影响故事的场景？",
        "vi": "- Cảnh đầu có cho thấy nhân vật chính muốn gì không?\n- Có lời thoại nào giải thích cảm xúc không? Hãy đổi thành hành động.\n- Đọc to lời thoại, có giống cách nói của nhân vật không?\n- Ta có thể thật sự tìm được địa điểm và đạo cụ này không?\n- Có cảnh nào bỏ đi mà truyện vẫn hiểu được không?"},
    "TIPS": {
        "ko": "**알아 두세요**\n- AI 버튼이 흐리면 네 가지 질문에 모두 답했는지 확인하세요.\n- 창을 닫거나 새로고침하면 작품이 사라져요. 왼쪽 메뉴의 '지금까지 저장하기'로 저장하세요.\n- 다음에 이어서 하려면 왼쪽 메뉴에서 저장한 파일을 여세요. 메뉴가 안 보이면 왼쪽 위 ≫를 누르세요.",
        "en": "**Good to know**\n- If an AI button is grayed out, check that you answered all four questions.\n- Your work disappears if you close or refresh the page. Use 'Save my work so far' in the left menu.\n- To continue later, open your saved file in the left menu. If you can't see the menu, press ≫ at the top left.",
        "zh": "**使用须知**\n- 如果 AI 按钮是灰色的，请检查四个问题是否都已回答。\n- 关闭或刷新页面后作品会消失。请用左侧菜单的“保存目前的作品”保存。\n- 下次继续时，在左侧菜单打开保存的文件。看不到菜单时，请点左上角的 ≫。",
        "vi": "**Lưu ý**\n- Nếu nút AI bị mờ, hãy kiểm tra bạn đã trả lời đủ bốn câu hỏi chưa.\n- Bài làm sẽ mất nếu bạn đóng hoặc tải lại trang. Hãy dùng 'Lưu bài làm đến đây' ở menu bên trái.\n- Để làm tiếp, mở tệp đã lưu ở menu bên trái. Nếu không thấy menu, nhấn ≫ ở góc trên bên trái."},
    "FORM": {
        "ko": "S#1. 장소 / 낮\n\n화면에 보이는 행동\n\n인물 이름\n대사", "en": "S#1. Place / Day\n\nWhat we see on screen\n\nCharacter name\nDialogue",
        "zh": "S#1. 地点 / 白天\n\n画面中看到的动作\n\n人物姓名\n对白", "vi": "S#1. Địa điểm / Ngày\n\nHành động thấy trên màn hình\n\nTên nhân vật\nLời thoại"},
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
