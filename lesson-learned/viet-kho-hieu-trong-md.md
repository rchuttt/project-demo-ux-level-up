# Viết nội dung khó hiểu trong file .md

| Field | Value |
|---|---|
| Type | Lessons |
| Version | v1 |
| Last Updated | 18/12/2026 |

---

## Chuyện gì đã xảy ra

Trong `02-research/competitors/competitor-findings.md`, AI dùng thuật ngữ rút gọn mà người đọc không hiểu ngay. Hai chỗ bị hỏi lại:

- "Gợi ý bù trừ" (Finding ở bảng Prioritize / Keep).
- "Chia cho người vắng một phần chuyến hoặc mặc định chia cho cả nhóm xảy ra thường xuyên đến mức nào?" (Open question ở bảng Needs further research).

## Vì sao khó hiểu

- Dùng tên gọi ngắn (một cụm danh từ) thay vì nói việc đó là gì: "bù trừ" chưa cho biết app làm gì cho người dùng.
- Một câu ghép hai ý khác nhau bằng chữ "hoặc", nên người đọc không biết hỏi về ý nào.
- Hỏi "thường xuyên đến mức nào" nhưng không nói rõ đang đếm cái gì.
- Người đọc là người làm sản phẩm, không phải chuyên gia tài chính hay nghiên cứu. Họ cần hiểu ngay mà không phải hỏi lại.

## Cách viết đúng

1. **Nói việc app làm, không chỉ nói tên tính năng.** Dùng động từ và kết quả.
   - Thay "gợi ý bù trừ" bằng "app tự tính xem cả nhóm chuyển tiền cho nhau thế nào để số lần chuyển ít nhất".
2. **Một câu một ý.** Hai tình huống khác nhau thì tách thành hai câu hoặc hai dòng.
3. **Câu hỏi nghiên cứu nói rõ đối tượng và cách đếm.**
   - Thay "xảy ra thường xuyên đến mức nào" bằng "trong một chuyến đi, bao nhiêu khoản chi chia cho cả nhóm và bao nhiêu khoản chỉ chia cho vài người?".
4. **Thêm ví dụ ngắn** khi phải dùng từ chuyên môn lần đầu (ví dụ A nợ B, B nợ C, C nợ A).
5. **Kiểm tra lại trước khi lưu:** đọc từng Finding và Open question, tự hỏi "một người chưa biết dự án có hiểu ngay câu này không?". Nếu không thì viết lại.

## Giữ nguyên các từ này

Các từ sau đã được người dùng xác nhận là giữ nguyên, không cần diễn giải lại: "tất toán", "Concept test", "Heuristic evaluation". Với các từ khác (ví dụ "tách món", "paywall") nên diễn giải khi viết cho người đọc không chuyên.

## Áp dụng cho

Mọi skill ghi ra file .md cho người đọc (`competitor-findings`, `evaluating-competitors-products`, `competitor-research-report`, `user-interview-preparation`), kể cả khi skill cho phép dùng thuật ngữ ngắn.
