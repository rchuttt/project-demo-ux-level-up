# Chia tiền nhóm đi chơi

Project học tập 6 tuần theo quy trình Design Thinking: đi từ một vấn đề thật (chia tiền khi đi chơi nhóm) đến một prototype chạy trên trình duyệt đã được test với người thật.

## Trạng thái

- Tuần hiện tại: 1 (Context)
- Link trang live: _(điền sau khi bật GitHub Pages)_
- Prototype: `index.html` ở thư mục gốc, hiện là trang placeholder. Bản thật được dựng ở Tuần 5.

## Sản phẩm giải quyết vấn đề gì

Khi cả nhóm đi chơi, mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ và vé, nhưng hiếm khi ai ghi lại. Đến cuối chuyến, việc tính ai đã trả gì và ai còn nợ ai mất nhiều thời gian và dễ gây bất đồng.

Mục tiêu của sản phẩm: **ghi chi tiêu ngay khi phát sinh, chia tiền minh bạch và chốt nợ nhanh**, để cả nhóm bớt phải tính toán và giữ được không khí chuyến đi. Giải pháp cần đơn giản, dễ dùng khi đang đi và giữ được sự riêng tư của từng người.

> Nhóm người dùng, hình thức sản phẩm (app, tính năng hay quy trình) và phạm vi cụ thể sẽ do mình tự chọn và giải thích trong `01-context/product-draft.md`. File này đang để trống, sẽ được điền và chỉnh lại sau khi phỏng vấn.

### Bốn tình huống cần giải

1. **Ghi nhanh:** ứng tiền taxi lúc nửa đêm, ghi lại trong vài giây để không quên.
2. **Chia theo món:** cả nhóm ăn chung nhưng gọi món khác nhau, chia đúng từng người, không ai trả phần của người khác.
3. **Chốt nợ:** về đến nhà, thấy ngay ai nợ ai và chuyển tiền một lần là xong.
4. **Riêng tư:** xem được phần của mình mà không lộ chi tiêu của người khác.

## Cách dùng project này

Project đi theo thứ tự từ trên xuống dưới, mỗi tuần một thư mục. Làm xong thư mục trước rồi mới sang thư mục sau, vì mỗi bước dựa vào kết quả của bước trước.

1. Đọc đề bài ở `01-context/original/brief.md` và `context.md`.
2. Mỗi tuần, mở thư mục tương ứng và điền các file mẫu (template) bên trong.
3. Khi phỏng vấn, copy `02-research/interviews/_template.md` thành `S01.md`, `S02.md`... rồi điền.
4. Khi test, copy `06-test/sessions/_template.md` cho mỗi người tham gia.
5. Mỗi lần mắc lỗi, ghi lại một file trong `lesson-learned/`.
6. Xem prototype: mở `index.html` bằng trình duyệt, hoặc vào link trang live ở trên.

## Hướng dẫn từng thư mục

### `01-context/` · Tuần 1 · Chuẩn bị
| File | Dùng để |
|---|---|
| `original/brief.md`, `original/context.md` | Đề bài gốc và bối cảnh. Chỉ đọc, không sửa. |
| `product-draft.md` | Bản nháp: nhóm người dùng, sản phẩm là gì, job chính, phạm vi làm/không làm, giả định lớn nhất. |
| `data-rules.md` | Dữ liệu nào được thu thập, lưu ở đâu, ai được xem. |

### `02-research/` · Tuần 2 · Empathize
| File | Dùng để |
|---|---|
| `principles.md`, `business-question.md` | Nguyên tắc nghiên cứu và câu hỏi kinh doanh cần trả lời. |
| `assumptions.md`, `research-questions.md` | Giả định cần kiểm tra và câu hỏi phỏng vấn. |
| `interviews/` | Ghi chú phỏng vấn 2–3 người, mỗi người một file (S01, S02...). |
| `insights.md` | Insight rút ra, mỗi insight trỏ về source ID. |

### `03-define/` · Tuần 3 · Define
| File | Dùng để |
|---|---|
| `persona.md` | Chân dung người dùng, dựa trên phỏng vấn. |
| `journey-map.md` | Hành trình từ lúc ứng tiền đến lúc chốt tiền. |
| `opportunities.md` | Các cơ hội cải thiện tìm được. |
| `problem-brief.md` | Tóm tắt vấn đề sẽ giải. |

### `04-ideate/` · Tuần 4 · Ideate
| File | Dùng để |
|---|---|
| `solutions.md` | Ít nhất 3 solution cho một opportunity. |
| `concepts/concept-a.md`, `concept-b.md` | Hai concept khác nhau về giả định. |
| `decision.md` | Hướng được chọn và lý do. |
| `user-flow.md` | Flow 5–7 màn hình của hướng được chọn. |

### `05-prototype/` · Tuần 5 · Prototype
| File | Dùng để |
|---|---|
| `design-system.md` | Màu, typography, spacing, component chính, các trạng thái. |
| `rules.md` | Quy tắc cho AI khi dựng prototype. |
| `assets/` | Hình ảnh, icon dùng trong prototype. |

Prototype chạy được nằm ở **`index.html` ngoài thư mục gốc**, để GitHub Pages hiển thị trực tiếp.

### `06-test/` · Tuần 6 · Test
| File | Dùng để |
|---|---|
| `audit.md` | Audit prototype cùng AI. |
| `test-plan.md` | Kế hoạch test với 3–5 người thật. |
| `sessions/` | Ghi chú từng buổi test, mỗi người một file. |
| `fixes.md` | Các chỗ đã sửa và sửa ở layer nào. |
| `handoff/spec.md`, `handoff/edge-cases.md` | Gói bàn giao cho người triển khai. |

### `lesson-learned/`
Ghi lại mỗi lỗi đã mắc, một lỗi một file, tên `YYYY-MM-DD-ten-ngan-gon.md`.

### Các file ở thư mục gốc
- `index.html`: prototype chạy trên trình duyệt.
- `CLAUDE.md`: hướng dẫn cho AI khi làm việc trong project này.
- `SECURITY.md`: cách báo lỗ hổng bảo mật.
- `.env.example`: mẫu biến môi trường (không chứa key thật).

## Sáu tuần

| Tuần | Giai đoạn | Kết quả |
|---|---|---|
| 1 | Context | Project folder, bản nháp sản phẩm, data rules, trang live |
| 2 | Empathize | Nguyên tắc, business question, 2–3 phỏng vấn, insight có source ID |
| 3 | Define | Persona, journey map, opportunity, problem brief |
| 4 | Ideate | 3+ solution, 2 concept, quyết định, user flow |
| 5 | Prototype | Prototype chạy trên trình duyệt, design system, rules |
| 6 | Test | Audit, test 3–5 người, sửa, handoff |

## Quy ước

- Mỗi insight phải có source ID (S01, S02...) trỏ về file trong `02-research/interviews/`.
- Dữ liệu người phỏng vấn phải ẩn danh: không ghi tên thật, số điện thoại, số tài khoản.
- Prototype chỉ dùng dữ liệu mẫu, không dùng dữ liệu thật.
- Không commit `.env` hay key thật. Chỉ commit `.env.example`.
- Lesson-learned đặt tên `YYYY-MM-DD-ten-ngan-gon.md`.
