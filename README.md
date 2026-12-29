# Split the bill

| Field | Value |
|---|---|
| Type | Rules |
| Version | v1 |
| Written by | AI, reviewed by user |
| Depends on | None |
| Created | 12/12/2026 |
| Last Updated | 29/12/2026 |

---

Project học tập 6 tuần theo quy trình Design Thinking: đi từ một vấn đề thật (chia tiền khi đi chơi nhóm) đến một prototype chạy trên trình duyệt đã được test với người thật.

## Trạng thái

- Tuần hiện tại: 3 (Define), 21–27/12/2026
- Đã có: bản nháp sản phẩm (`01-context/product-draft.md`), chuẩn dùng chung (`standard/`: design principles, business principles, data rules), knowledge hub, competitor research (`02-research/competitors/`), research plan, câu hỏi phỏng vấn và ghi chú 3 buổi phỏng vấn (S01–S03). Chưa có file insight; các file ở `03-define/` còn là mẫu. Tuần 4–6 chưa bắt đầu.
- Repo: <https://github.com/rchuttt/project-demo-ux-level-up>
- Trang live (GitHub Pages): _(điền sau khi bật GitHub Pages)_
  - Knowledge hub: `index.html` ở thư mục gốc, trang chủ của site.
  - Prototype: `home.html` ở thư mục gốc, link là `<link trang live>/home.html`. Chưa có file, sẽ được dựng ở Tuần 5.

## Sản phẩm giải quyết vấn đề gì

Khi cả nhóm đi chơi, mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ và vé, nhưng hiếm khi ai ghi lại. Đến cuối chuyến, việc tính ai đã trả gì và ai còn nợ ai mất nhiều thời gian và dễ gây bất đồng.

Mục tiêu của sản phẩm: **ghi chi tiêu dễ dàng, lúc nào tiện cũng được, chia tiền minh bạch và chốt nợ nhanh**, để cả nhóm bớt phải tính toán và giữ được không khí chuyến đi. Giải pháp cần đơn giản, dễ dùng khi đang đi và giữ được sự riêng tư của từng người.

> Nhóm người dùng, hình thức sản phẩm và phạm vi do mình tự chọn và giải thích trong `01-context/product-draft.md`. Hiện đó là bản nháp: web app chạy trên điện thoại cho nhóm bạn bè 4–8 người (18–35 tuổi), tạm đặt tên **Split Palz**. Bản nháp sẽ được chỉnh lại sau khi phỏng vấn.

### Bốn tình huống cần giải

1. **Ghi nhanh:** ứng tiền taxi lúc nửa đêm, ghi lại trong vài giây để không quên.
2. **Chia theo món:** cả nhóm ăn chung nhưng gọi món khác nhau, chia đúng từng người, không ai trả phần của người khác.
3. **Chốt nợ:** về đến nhà, thấy ngay ai nợ ai và chuyển tiền một lần là xong.
4. **Riêng tư:** xem được phần của mình mà không lộ chi tiêu của người khác.

## Cách dùng project này

Project đi theo thứ tự từ trên xuống dưới, mỗi tuần một thư mục. Làm xong thư mục trước rồi mới sang thư mục sau, vì mỗi bước dựa vào kết quả của bước trước.

1. Đọc đề bài ở `01-context/original/brief.md` và `context.md`.
2. Mỗi tuần, mở thư mục tương ứng và điền các file mẫu (template) bên trong.
3. Khi phỏng vấn, copy `02-research/interviews/_template.md` thành `02-research/interviews/transcipt/S01.md`, `S02.md`... rồi điền.
4. Khi test, copy `06-test/sessions/_template.md` cho mỗi người tham gia.
5. Mỗi lần mắc lỗi, ghi lại một file trong `lesson-learned/`.
6. Xem tài liệu dưới dạng trang web: mở `index.html` (knowledge hub) bằng trình duyệt, hoặc vào link trang live ở trên.
7. Xem prototype (từ Tuần 5): mở `home.html` bằng trình duyệt, hoặc vào `<link trang live>/home.html`.

## Hướng dẫn từng thư mục

### `01-context/` · Tuần 1 · Chuẩn bị
| File | Dùng để |
|---|---|
| `original/brief.md`, `original/context.md` | Đề bài gốc và bối cảnh. Chỉ đọc, không sửa. |
| `product-draft.md` | Bản nháp: nhóm người dùng, sản phẩm là gì, job chính, phạm vi làm/không làm, tình huống khó được chọn. |

### `standard/` · Chuẩn dùng chung
| File | Dùng để |
|---|---|
| `Design-principles-v3.md` | Design principles, xếp theo thứ tự ưu tiên. |
| `Business-principles-v1.md` | Business principles: các giới hạn và ưu tiên thiết kế không được phá. |
| `data-rules.md` | Dữ liệu nào được thu thập, lưu ở đâu, ai được xem. |

### `02-research/` · Tuần 2 · Empathize
| File | Dùng để |
|---|---|
| `interviews/Research-plan-v4.md` | Research plan: mục tiêu, research questions, method, tuyển người, luồng phỏng vấn. |
| `assumptions.md` | Giả định cần kiểm tra, kèm trạng thái và nguồn xác nhận. |
| `competitors/` | Báo cáo competitor research và review thu thập được. |
| `interviews/` | Mọi file về phỏng vấn: research plan, câu hỏi, pilot, mẫu ghi chú, themes, synthesis. |
| `interviews/Interview-themes-v1.html` | Trích dẫn phỏng vấn gom theo chủ đề (tạo từ file `.md` cùng tên). |
| `interviews/Interview-synthesis-report-v1.html` | Tổng hợp phỏng vấn (tạo từ file `.md` cùng tên). |
| `interview-insights/` | Danh sách insight (`Interview-insights-v1.md`), mỗi insight một file kèm quote nguồn, và trang `.html` tạo từ chúng. |
| `interviews/transcipt/` | Ghi chú phỏng vấn đã ẩn danh, mỗi người một file (S01, S02...). |
| `archive/` | Các version cũ của file research. |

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

Prototype chạy được nằm ở **`home.html` ngoài thư mục gốc** (không nằm trong `05-prototype/`), để GitHub Pages hiển thị trực tiếp. Ảnh trong prototype gọi bằng đường dẫn `05-prototype/assets/...`. `index.html` không phải prototype mà là knowledge hub.

### `06-test/` · Tuần 6 · Test
| File | Dùng để |
|---|---|
| `audit.md` | Audit prototype cùng AI. |
| `test-plan.md` | Kế hoạch test với 3–5 người thật. |
| `sessions/` | Ghi chú từng buổi test, mỗi người một file. |
| `fixes.md` | Các chỗ đã sửa và sửa ở layer nào. |
| `handoff/spec.md`, `handoff/edge-cases.md` | Gói bàn giao cho người triển khai. |

### `lesson-learned/`
Ghi lại mỗi lỗi đã mắc, một lỗi một file, tên `ten-ngan-gon.md`.

### `.claude/skills/`
Skill của project (Tuần 1, buổi 2), dùng cho giai đoạn nghiên cứu. Output lưu trong `02-research/`; file về phỏng vấn lưu ở `02-research/interviews/`, ghi chú phỏng vấn thật ở `02-research/interviews/transcipt/`.

| Skill | Dùng để |
|---|---|
| `identify-competitors` | Xác định và chọn đối thủ trực tiếp / gián tiếp. |
| `evaluating-competitors-products` | So sánh sản phẩm đối thủ (tính năng, giá, review). Chạy sau `identify-competitors`. |
| `competitor-findings` | Tổng hợp thành việc nên ưu tiên, nên tránh và điểm cần nghiên cứu sâu. |
| `competitor-research-report` | Biên soạn báo cáo competitor research theo từng phần, viết liền mạch, có nguồn. |
| `user-interview-preparation` | Chuẩn bị phỏng vấn, xuất research plan. |
| `generate-interview-question` | Tạo kịch bản và câu hỏi phỏng vấn từ research plan. |

Agent `competitor-researcher` (`.claude/agents/`) chạy bốn skill competitor theo thứ tự và dừng ở hai điểm để người dùng duyệt.

### Các file ở thư mục gốc
- `index.html`: knowledge hub, trang chủ của site. Đọc các file `.md` của project ngay trên trình duyệt.
- `home.html`: prototype chạy trên trình duyệt (dựng ở Tuần 5, chưa có).
- `CLAUDE.md`: hướng dẫn cho AI khi làm việc trong project này.
- `SECURITY.md`: cách báo lỗ hổng bảo mật.
- `.env.example`: mẫu biến môi trường (không chứa key thật).
- `.gitignore`: chặn `.env` và file ghi âm.

## Sáu tuần

| Tuần | Giai đoạn | Kết quả |
|---|---|---|
| 1 | Context | Project folder, bản nháp sản phẩm, data rules, trang live |
| 2 | Empathize | Competitor research, research plan, câu hỏi phỏng vấn, 2–3 phỏng vấn, insight có source ID |
| 3 | Define | Persona, journey map, opportunity, problem brief |
| 4 | Ideate | 3+ solution, 2 concept, quyết định, user flow |
| 5 | Prototype | Prototype chạy trên trình duyệt, design system, rules |
| 6 | Test | Audit, test 3–5 người, sửa, handoff |

## Quy ước

- Mỗi insight phải có source ID (S01, S02...) trỏ về file trong `02-research/interviews/`.
- Dữ liệu người phỏng vấn phải ẩn danh: không ghi tên thật, số điện thoại, số tài khoản.
- Prototype (`home.html`) chỉ dùng dữ liệu mẫu, không dùng dữ liệu thật.
- Không commit `.env` hay key thật. Chỉ commit `.env.example`.
- Lesson-learned đặt tên `ten-ngan-gon.md`.
