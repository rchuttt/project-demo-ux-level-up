# CLAUDE.md

**Type:** Rules

**Last Updated:** 16/12/2026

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

Các quyết định và phần "bằng lời của bạn" thuộc về người dùng: nhóm người dùng, hình thức sản phẩm, phạm vi làm/không làm, tình huống khó được chọn (`01-context/product-draft.md`), `01-context/data-rules.md`, và hướng được chọn trong `04-ideate/decision.md`. AI chỉ gợi ý hoặc hỏi lại, không tự điền trừ khi được yêu cầu rõ.

## Làm theo tuần

- Mỗi file ghi tuần của nó trong tiêu đề. Không điền trước file của tuần sau khi chưa được yêu cầu.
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
  - Output của các skill dưới đây lưu trong `02-research/`: competitor research ở `02-research/competitors/`, interview guide ở `02-research/interview-guide.md`. Không ghi vào `02-research/interviews/` (chỉ dành cho ghi chú phỏng vấn thật, S01...).
  - `identify-competitors` (`.claude/skills/`): xác định và chọn đối thủ trực tiếp / gián tiếp cho Product Analysis, kèm lý do chọn và khía cạnh sản phẩm liên quan.
  - `evaluating-competitors-products` (`.claude/skills/`): so sánh sản phẩm của các đối thủ với nhau (tổng quan, tính năng, giá; phân tích sâu review từ nguồn uy tín theo nhiều yếu tố như chất lượng, thiết kế, hỗ trợ, giá trị, lý do rời bỏ). Chạy sau `identify-competitors`.
  - `user-interview-preparation` (`.claude/skills/`): chuẩn bị trước khi phỏng vấn người dùng (mục tiêu nghiên cứu, tuyển người tham gia, luồng phỏng vấn, interview guide, pilot, ghi chú).
  - `competitor-findings` (`.claude/skills/`): tổng hợp kết quả từ `identify-competitors` và `evaluating-competitors-products` thành việc nên ưu tiên hoặc giữ, việc nên tránh hoặc cân nhắc, và điểm cần nghiên cứu sâu hơn kèm gợi ý phương pháp (deep interview, survey, quan sát, usability test, card sorting...).
  - `competitor-research-report` (`.claude/skills/`): biên soạn báo cáo competitor research (chia theo phần, viết liền mạch, có nguồn mỗi phần) từ đầu ra của ba skill trước. Chỉ tổng hợp, không phân tích lại.
  - Agent `competitor-researcher` (`.claude/agents/`): chạy bốn skill competitor theo thứ tự, dừng ở 2 điểm để người dùng duyệt (danh sách competitor; findings kèm chất lượng dữ liệu review). Phiên chính chuyển kết quả cho người dùng và chờ trả lời, không tự duyệt thay. Không gồm `user-interview-preparation`.
- Không commit hoặc push khi chưa được yêu cầu.

## Quy ước viết

- Viết bằng tiếng Việt, ngắn gọn; giữ nguyên cấu trúc heading của các file template.
- Lesson-learned: một lỗi một file, tên `YYYY-MM-DD-ten-ngan-gon.md`.
- Mọi file `.md` mới phải có phần **Type** và **Last Updated** ngay dưới tiêu đề `#` ở đầu file, theo mẫu của các file hiện có:

  ```
  # Tên file

  **Type:** Rules

  **Last Updated:** DD/MM/YYYY

  ---
  ```

  - `Type` là loại tài liệu, ví dụ: `Rules`, `Skills`. Chọn loại phù hợp với file; chưa có loại phù hợp thì thêm loại mới và dùng nhất quán.
  - `Last Updated` theo định dạng `DD/MM/YYYY`, cập nhật mỗi khi sửa nội dung file.
  - File skill (`SKILL.md` trong `.claude/skills/`) giữ frontmatter YAML của skill ở trên cùng; đặt Type và Last Updated ngay dưới frontmatter.
