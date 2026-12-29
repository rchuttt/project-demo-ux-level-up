# CLAUDE.md

| Field | Value |
|---|---|
| Type | Rules |
| Version | v14 |
| Written by | AI, reviewed by user |
| Depends on | None |
| Created | 12/12/2026 |
| Last Updated | 29/12/2026 |

---

Project học tập 6 tuần theo Design Thinking: **"Chia tiền nhóm đi chơi"**. Đề bài gốc ở `01-context/original/` (`brief.md`, `context.md`). Cấu trúc thư mục và trạng thái tuần hiện tại xem `README.md`.

`home.html` ở thư mục gốc là prototype chạy trên trình duyệt (GitHub Pages). `index.html` ở gốc là knowledge hub của project, không phải prototype. Các tài liệu prototype (`design-system.md`, `rules.md`, `assets/`) nằm ở `05-prototype/`. Vì `home.html` ở gốc, ảnh phải gọi bằng đường dẫn `05-prototype/assets/...`.

## Dữ liệu và nguồn

- **Không bịa dữ liệu nghiên cứu.** Không tự tạo phỏng vấn, trích dẫn, persona hay kết quả test. Chỉ dùng nội dung có trong `02-research/interviews/` và `06-test/sessions/`. Chưa có dữ liệu thì ghi "chưa có dữ liệu".
- Mỗi insight phải có trích dẫn và source ID (S01, S02...) trỏ về file trong `02-research/interviews/`.
- `01-context/original/context.md` chỉ là **giả thuyết khởi điểm**, không phải bằng chứng. Không trích nó như sự thật; chỉ coi một giả định là đúng khi đã có source ID trong `assumptions.md`.
- Dữ liệu phỏng vấn phải ẩn danh: không ghi tên thật, số điện thoại, số tài khoản. Không commit ghi âm/ảnh người phỏng vấn.
- Prototype chỉ dùng dữ liệu mẫu, không dữ liệu thật.
- Không đặt key/token trong code phía client. Không commit `.env`; chỉ commit `.env.example`.

## Việc của người dùng, không viết thay

Các quyết định và phần "bằng lời của bạn" thuộc về người dùng: nhóm người dùng, hình thức sản phẩm, phạm vi làm/không làm, tình huống khó được chọn (`01-context/product-draft.md`), `standard/data-rules.md`, và hướng được chọn trong `04-ideate/decision.md`. AI chỉ gợi ý hoặc hỏi lại, không tự điền trừ khi được yêu cầu rõ.

## Làm theo tuần

- Tiêu đề file không ghi số tuần. Không điền trước file của tuần sau khi chưa được yêu cầu.
- Quy trình không một chiều: khi test hoặc audit phát hiện lỗi, quay lại sửa tuần trước.
- **Sửa đúng layer** (`06-test/fixes.md`): lỗi nằm ở insight, persona hay concept thì sửa ở thư mục gốc tương ứng, không vá ở prototype.
- Khi sang tuần mới, cập nhật "Tuần hiện tại" trong `README.md`.

## Khi dựng prototype (Tuần 5)

- Tuân theo `05-prototype/design-system.md` và `05-prototype/rules.md`. Nếu `design-system.md` còn trống (màu, typography, spacing), dừng lại: hỏi hoặc đề xuất rồi chờ duyệt trước khi dựng.
- Chỉ dựng đúng flow ở `04-ideate/user-flow.md` và hướng ở `04-ideate/decision.md`.
- Chỉ dựng các tình huống khó đã chọn trong `product-draft.md`. Không thêm tính năng ngoài phạm vi (ví dụ đổi tiền tệ) nếu chưa nằm trong đó.
- Tiền tệ là VND, định dạng `150.000đ`.
- Phải có đủ các trạng thái: mặc định / loading / lỗi / rỗng.
- Mọi hành vi phải kiểm tra được trên trình duyệt (mở `home.html`).
- Riêng tư trong nhóm: người dùng xem phần của mình mà không lộ phần người khác (xem brief).

## Skill, agent và Git

- Skill và agent của project (yêu cầu Tuần 1, buổi 2) đặt trong `.claude/`. Cập nhật mục này khi đã tạo.
  - Output của các skill dưới đây lưu trong `02-research/`: competitor research ở `02-research/competitors/`, mọi file về phỏng vấn (research plan, interview questions, pilot plan, themes, synthesis) ở `02-research/interviews/` (đặt tên theo mục Versioning). Insights hub ở `02-research/insights-hub/` (gồm insight phỏng vấn `I..` và insight competitor research `IC..`, mã review thay cho source ID, không dùng IC để xác nhận giả định): `Interview-insights-vN.md` gồm mục "Cách đọc" và bảng danh sách, mỗi insight một file riêng. Ghi chú phỏng vấn thật (S01...) chỉ ở `02-research/interviews/transcipt/`.
  - `identify-competitors` (`.claude/skills/`): xác định và chọn đối thủ trực tiếp / gián tiếp cho Product Analysis, kèm lý do chọn và khía cạnh sản phẩm liên quan.
  - `evaluating-competitors-products` (`.claude/skills/`): so sánh sản phẩm của các đối thủ với nhau (tổng quan, tính năng, giá; phân tích sâu review từ nguồn uy tín theo nhiều yếu tố như chất lượng, thiết kế, hỗ trợ, giá trị, lý do rời bỏ). Chạy sau `identify-competitors`.
  - `user-interview-preparation` (`.claude/skills/`): chuẩn bị trước khi phỏng vấn người dùng, xuất 1 file research plan (mục tiêu, research questions là các câu hỏi nghiên cứu cốt lõi mà nhóm cần trả lời chứ không phải câu hỏi hỏi người tham gia, tuyển người tham gia, logistics, luồng phỏng vấn, pilot, ghi chú, tổng hợp).
  - `generate-interview-question` (`.claude/skills/`): chạy sau `user-interview-preparation`; từ research plan (gồm research questions) tạo file interview questions (kịch bản mở đầu/playback/kết thúc, step card, câu hỏi phỏng vấn cụ thể kèm probe, bảng coverage).
  - `competitor-findings` (`.claude/skills/`): tổng hợp kết quả từ `identify-competitors` và `evaluating-competitors-products` thành việc nên ưu tiên hoặc giữ, việc nên tránh hoặc cân nhắc, và điểm cần nghiên cứu sâu hơn kèm gợi ý phương pháp (deep interview, survey, quan sát, usability test, card sorting...).
  - `competitor-research-report` (`.claude/skills/`): biên soạn báo cáo competitor research (chia theo phần, viết liền mạch, có nguồn mỗi phần) từ đầu ra của ba skill trước. Chỉ tổng hợp, không phân tích lại.
  - Agent `competitor-researcher` (`.claude/agents/`): chạy bốn skill competitor theo thứ tự, dừng ở 2 điểm để người dùng duyệt (danh sách competitor; findings kèm chất lượng dữ liệu review). Mỗi lần agent trả về một checkpoint, phiên chính hiển thị cho người dùng và chờ trả lời, rồi tiếp tục cùng agent bằng `SendMessage`; không tự duyệt thay. Không gồm `user-interview-preparation`. Quyền được siết bằng hook `.claude/hooks/competitor-researcher-guard.py` (khai báo trong frontmatter agent): Write/Edit chỉ trong `02-research/competitors/`, Bash chỉ chạy 2 script của skill và lệnh đọc đơn giản.
- Không commit hoặc push khi chưa được yêu cầu.

## Quy ước viết

- Viết bằng tiếng Việt, ngắn gọn; giữ nguyên cấu trúc heading của các file template.
- Lesson-learned: một lỗi một file, tên `ten-ngan-gon.md` (không có ngày).
- Mọi file `.md` mới (trừ ngoại lệ bên dưới) phải có metadata ngay dưới tiêu đề `#` ở đầu file, trình bày dạng bảng `| Field | Value |`. Tên trường và giá trị viết bằng tiếng Anh, theo mẫu:

  ```
  # Tên file

  | Field | Value |
  |---|---|
  | Type | Rules |
  | Version | v1 |
  | Written by | AI |
  | Depends on | Competitor-list-v1.md |
  | Created | DD/MM/YYYY |
  | Sources | S01, S02 |
  | Last Updated | DD/MM/YYYY |

  ---
  ```

  - `Type`: loại tài liệu, ví dụ `Rules`, `Wiki`, `Skills`, `Agents`, `Lessons`, `Raw Sources`. Chọn loại phù hợp; chưa có thì thêm loại mới và dùng nhất quán.
  - `Version`: `v1`, `v2`... trùng với số version trong tên file. File nền (template ở thư mục `01-` đến `06-`) để `v1` và sửa tại chỗ.
  - `Written by`: `User`, `AI` hoặc `AI, reviewed by user`.
  - `Depends on`: các file mà file này được tạo ra từ đó, để biết khi sửa file gốc thì cập nhật file nào. Ghi đúng tên file (kèm version), nhiều file cách nhau bằng dấu phẩy; không phụ thuộc file nào thì ghi `None`.
  - `Sources`: chỉ thêm khi file có dữ liệu nghiên cứu; ghi source ID (S01, S02...) hoặc file nguồn. Không có dữ liệu thì bỏ dòng này.
  - `Created`: ngày tạo file, định dạng `DD/MM/YYYY`.
  - `Last Updated`: định dạng `DD/MM/YYYY`, cập nhật mỗi khi sửa nội dung file.
  - Ngoại lệ: file skill (`SKILL.md` trong `.claude/skills/`) và file trong `lesson-learned/` không dùng bộ metadata đầy đủ, chỉ có `Type`, `Version` và `Last Updated`. File skill giữ frontmatter YAML của skill ở trên cùng; đặt các trường này ngay dưới frontmatter.


## Versioning (file kết quả của task)

- File kết quả của task (competitor list, evaluation, findings, report, research plan, interview questions, review-coding, design principles...) đặt tên `Ten-file-vN.md`, ví dụ `Competitor-research-report-v1.md`. **Không ghi ngày vào tên file**; ngày tạo nằm ở trường `Created`.
- **Mỗi khi cập nhật một file kết quả đã có, hỏi trước: sửa file cũ (khuyên dùng) hay tạo version mới.** Đặt "sửa file cũ" là lựa chọn đầu tiên. Nếu bạn đã nói rõ trong yêu cầu thì làm theo, không hỏi lại.
  - Sửa file cũ: giữ nguyên tên và version, cập nhật `Last Updated`.
  - Tạo version mới: file mới với version kế tiếp (`v2`, `v3`...), giữ nguyên file cũ.
- **Archive:** khi một version mới của file research được tạo (competitor list, evaluation, findings, report, review-coding, research plan, interview questions), version cũ cùng loại chuyển vào `02-research/archive/` (một thư mục chung, tên file giữ nguyên). Thư mục gốc của file chỉ giữ version mới nhất. Sau khi chuyển, sửa lại link tương đối trong các file đang trỏ tới file cũ. Ngoại lệ: `Review-coding-vN` còn là đầu vào của version sau (xem `research-status.md`) thì giữ ngoài đến khi hết cần. Agent `competitor-researcher` bị hook chặn ngoài `02-research/competitors/` nên không tự chuyển; phiên chính chuyển sau khi agent xong.
- **File `.md` có bản HTML đi kèm:** khi cập nhật file `.md`, luôn cập nhật file HTML được tạo từ nó (hoặc trỏ tới nội dung của nó) trong cùng lượt, không cần hỏi lại. HTML không sửa tay mà tạo lại từ `.md`.
  - `theme.css` và `theme.js` ở thư mục gốc (màu, font, thanh trên cùng, đổi sáng/tối theo basecoatui.com) dùng chung cho `index.html` (nạp trực tiếp) và mọi trang HTML sinh ra (script build nhúng vào). Sửa hai file này xong thì chạy lại mọi script `.claude/scripts/build-*.py`.
  - Style chung của các trang HTML trong `02-research/` (Basecoat, cùng token với `index.html`) nằm ở `02-research/research.css`; các script nhúng file này vào trang, nên sửa CSS xong thì chạy lại cả ba script.
  - `02-research/interviews/Interview-synthesis-report-v1.md` → `02-research/interviews/Interview-synthesis-report-v1.html`: chạy `python3 .claude/scripts/build-interview-synthesis.py` ở thư mục gốc (script cũng cập nhật link dòng và quote trong `.md`; chạy lại khi sửa transcript).
  - `02-research/insights-hub/Interview-insights-v1.md` và các file insight → `02-research/insights-hub/Interview-insights-v1.html`: chạy `python3 .claude/scripts/build-interview-insights.py` ở thư mục gốc (chạy lại khi sửa bảng hoặc bất kỳ file insight nào).
  - `02-research/interviews/Interview-themes-v1.md` → `02-research/interviews/Interview-themes-v1.html`: chạy `python3 .claude/scripts/build-interview-themes.py` ở thư mục gốc. Khi đổi version hoặc cấu trúc heading của file `.md` thì sửa script theo.
- Bước sau dùng version mới nhất của file đầu vào, trừ khi bạn chỉ định version khác; `Depends on` ghi đúng tên file đã dùng.
- Ngoại lệ không cần hỏi: file skill (`SKILL.md`), file agent (`.claude/agents/`) và file trong `lesson-learned/` luôn sửa tại chỗ, không tạo file mới. Mỗi lần sửa nội dung thì tăng `Version` (v1 → v2 → v3...) và cập nhật `Last Updated`; tên file giữ nguyên.
- Không đổi tên các file nền ở `01-` đến `06-` (README và hub tham chiếu tên cố định); những file này sửa tại chỗ và có `Version: v1`. `research-status.md` là nhật ký, cũng sửa tại chỗ.
