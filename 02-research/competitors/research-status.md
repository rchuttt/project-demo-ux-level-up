# Research status

**Type:** Wiki

**Version:** v1

**Status:** Approved

**Written by:** AI

**Depends on:** None

**Created:** 18/12/2026

**Last Updated:** 19/12/2026

---

## Brief

- App: Split Palz (tạm đặt), web app trên điện thoại chia tiền nhóm đi chơi
- Target user: nhóm bạn bè 4–8 người, 18–35 tuổi, thường có người giữ sổ
- Core job: ghi khoản ứng tiền dễ lúc nào cũng được, xem phần của mình không lộ phần người khác, cuối chuyến biết chuyển/nhận bao nhiêu
- Thị trường: TOÀN CẦU (người dùng đổi phạm vi ngày 18/12/2026); Việt Nam chỉ là phần tùy chọn (optional) trong báo cáo
- Research period: chưa nêu; dùng dữ liệu tại 18/12/2026
- Audience báo cáo: chưa nêu (giả định: người dùng và mentor)
- Ngôn ngữ: tiếng Việt

## Trạng thái

| Stage | State | Ghi chú của người dùng |
|---|---|---|
| 1. Identify (v4, theo skill mới: Group thay Tier) | ĐÃ DUYỆT list và nhóm phân tích (18/12/2026). File: `(2026-12-18) Competitor-list-v4.md` (dùng Competitor-list-v3). Nhóm chọn: toàn bộ Direct toàn cầu (11 app) và Chia Tiền Nhóm (Direct, thị trường VN optional, giữ trong evaluation, findings và report). Không phân tích: Substitute, Adjacent, Emerging (ví), Google Sheets (người dùng sẽ phỏng vấn) | Duyệt bởi người dùng |
| 1. Identify (v3, bị thay bởi v4) | v3. File: `(2026-12-18) Competitor-list-v3.md` (dùng Competitor-list-v2 và v1). Bỏ Venmo khỏi Deep theo phản hồi người dùng (Venmo là ví, không phải app chuyên). Đề xuất Deep: Splitwise, Tricount, Splid, Settle Up, Splitkaro. Watch: Splitser, Kittysplit, Spliit, Splittr (và SplitPro, PartyTab). Ví và VN ở mục phụ | Chưa duyệt |
| 1. Identify (v2, bị thay bởi v3) | v2 không còn là bản mới nhất. File: `(2026-12-18) Competitor-list-v2.md`; dùng lại Competitor-list-v1 (9 đối thủ giữ nguyên, các mục VN chuyển nhóm VN optional). Đề xuất Deep mới: Splitwise, Tricount, Splid, Settle Up (Step Up Labs), Venmo Groups | Chưa duyệt. |
| 1. Identify (v1, phạm vi VN) | Đã duyệt (18/12/2026), bị thay phạm vi. File: `(2026-12-18) Competitor-list-v1.md` | Giữ Deep 5 (Chia Tiền Nhóm, Splitwise, Tricount, Splid, MoMo Chia tiền); không bổ sung đối thủ; audience báo cáo: người dùng và mentor; research period đến 18/12/2026 |
| 2. Evaluate | Evaluate v2 làm theo phạm vi VN cũ, được giữ để tái sử dụng (11 file review, Review-coding-v2); sẽ cần bản mới cho Deep toàn cầu sau khi duyệt checkpoint A. Trạng thái cũ: v2 xong, chờ duyệt cùng checkpoint B. File mới nhất: `(2026-12-18) Competitor-evaluation-v2.md`, `(2026-12-18) Review-coding-v2.md`, `reviews/` (11 file). Dùng Competitor-list-v1. v1 (`Competitor-evaluation-v1.md`, `Review-coding-v1.md`) giữ nguyên, không ghi đè; v1 chỉ đọc 5 nguồn, 51 review | Người dùng yêu cầu kiểm tra mọi nguồn review; v2 làm theo yêu cầu đó |
| 3. Findings | v2 chờ duyệt checkpoint B. File mới nhất: `(2026-12-18) Competitor-findings-v2.md`. Dùng Competitor-list-v1, Competitor-evaluation-v2. v1 giữ nguyên | |
| 2. Evaluate (v3, Direct toàn cầu, 12 đối thủ) | Xong, chờ duyệt checkpoint B. File: `(2026-12-18) Competitor-evaluation-v3.md`, `(2026-12-18) Review-coding-v3.md` (221 review mới, 11 nguồn mới); dùng Competitor-list-v4, Review-coding-v2 và Competitor-evaluation-v2 (219 review cũ, không đọc lại). `reviews/` thêm 11 file. Script `count_themes.py` không chạy được (hook chặn vì thư mục làm việc `.claude/`), số đếm mới dùng `grep -c`. Loại Google Sheets, nhóm Substitute/Adjacent/Emerging | Chờ duyệt |
| 3. Findings (v3) | Xong, chờ duyệt checkpoint B. File: `(2026-12-18) Competitor-findings-v3.md` (dùng Competitor-list-v4, Competitor-evaluation-v3). Giữ Chia Tiền Nhóm (nhóm VN, optional) | Chờ duyệt |
| 3. Findings (v4) | Xong, chờ duyệt. File: `(2026-12-18) Competitor-findings-v4.md` (dùng Competitor-list-v4, Competitor-evaluation-v3, Competitor-findings-v3, `02-research/assumptions.md` A1–A16). Thêm cột Assumption, mục mâu thuẫn A10/A15, nối A11, 5 dòng mới ở bảng 3 (A4 cài app, A12 offline, A5, A16, A1–A3). Không đánh dấu giả định Đúng/Sai; không sửa assumptions.md. Thay v3 | Chờ duyệt |
| 4. Report (v1) | Xong, chờ người dùng xem. File: `(2026-12-18) Competitor-research-report-v1.md` (dùng Competitor-list-v4, Competitor-evaluation-v3 và số liệu v2 tái sử dụng cho Chia Tiền Nhóm, Competitor-findings-v4, `02-research/assumptions.md`). Audience: người dùng và mentor; research period đến 18/12/2026; phạm vi toàn cầu, Việt Nam optional; giữ Chia Tiền Nhóm (4.4). Phụ lục A–D từ `build_appendix.py`, E viết tay. Không sửa assumptions.md | Chờ duyệt |

Các version cũ (list v1–v3, evaluation v1–v2, findings v1–v3, review-coding v1) nằm trong `archive/`. Thư mục ngoài chỉ giữ version mới nhất, cộng `Review-coding-v2.md` vì Review-coding-v3 chỉ chứa 221 review mới và dựa vào v2 cho 219 review cũ.

Đánh số lại giả định (18/12/2026): `assumptions.md` đã xóa A6, A7 cũ (ô trống) nên A8 đến A16 cũ thành A6 đến A14. Competitor-research-report-v1 và Competitor-findings-v4 đã đổi theo (vd. riêng tư A15 thành A13, minh bạch A10 thành A8). Gợi ý "bỏ app khi bị giới hạn" nằm ở N2 trong báo cáo, không gắn với giả định nào trong assumptions.md.
