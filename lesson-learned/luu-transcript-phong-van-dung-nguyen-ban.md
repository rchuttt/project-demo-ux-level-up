# Lưu transcript phỏng vấn phải đúng nguyên bản

**Type:** Lessons

**Version:** v1

**Last Updated:** 19/12/2026

---

## Chuyện gì đã xảy ra

Khi chuyển bản gỡ băng phỏng vấn (S01) từ Notion sang file `.md`, bản đầu không giữ đúng nguyên bản. Người dùng hỏi lại và yêu cầu đảm bảo không thay đổi, không thêm bớt so với file gỡ băng. Các lỗi:

1. **Sắp xếp lại theo chủ đề,** làm lệch thứ tự hội thoại gốc (phần Đài Loan, gợi ý thêm, Splitwise, Notes, chia đều bị đảo vị trí).
2. **Gộp và rút gọn lời nói,** bỏ nhiều câu của người phỏng vấn.
3. **Thêm tiêu đề chủ đề** không có trong bản gốc.
4. **Thêm thông tin suy ra,** ví dụ "Hình thức: gọi online".
5. **Chọn một nghĩa cho chỗ gỡ băng không rõ,** ví dụ "50 phút… 10 phút" bị đổi thành 10 phút.

## Vì sao là lỗi

- File trong thư mục phỏng vấn là dữ liệu thô (Raw Sources). Insight sau này trích dẫn từ đây kèm source ID, nên bản tóm lược làm trích dẫn không còn kiểm chứng được.
- Sắp xếp lại làm mất mạch: người đọc không biết câu trả lời nào là phản ứng với câu hỏi nào, và câu nào do người phỏng vấn dẫn dắt.
- Bản đã "dọn" cho dễ đọc lẫn với phần suy luận của AI, khó phân biệt đâu là lời người tham gia, đâu là do AI thêm.
- Phân tích thuộc bước sau, không thuộc bước lưu transcript.

## Cách làm đúng

1. **Giữ đúng thứ tự và đủ lượt hỏi–đáp** của bản gốc. Không gộp, không rút gọn, không thêm tiêu đề chủ đề.
2. **Chỉ làm các thao tác cơ học,** và ghi rõ chúng ở đầu phần ghi chú gốc:
   - tách lượt nói và gắn nhãn PV / NTG theo ngữ cảnh (nói rõ nhãn là suy ra);
   - sửa lỗi nhận dạng giọng nói ở mức từ (ví dụ "nốt" → note, "chip" → trip);
   - bỏ tiếng đệm đứng một mình và tên người (ẩn danh).
3. **Chỗ không chắc thì đánh dấu `[?]`,** không tự chọn một nghĩa.
4. **Không thêm thông tin không có trong bản gốc** vào phần metadata. Chỉ ghi điều chính transcript nói, hoặc ghi "chưa có dữ liệu".
5. **Để trống phần phân tích** ("Hành vi quan sát được", "Điều bất ngờ") cho tới bước phân tích, ghi "Chưa điền".
6. **Rà trước khi báo xong:** đối chiếu thứ tự các đoạn và số lượt hỏi–đáp với file gốc. Khi báo cáo cho người dùng, nói rõ chỗ nào còn khác nguyên bản.

## Áp dụng cho

Mọi file ghi chú phỏng vấn thật (`02-research/interviews/transcipt/S0X.md`) và các transcript test (`06-test/sessions/`). Bản tóm tắt hay phân tích là file riêng, ghi nguồn S0X.
