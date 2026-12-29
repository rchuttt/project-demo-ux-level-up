# Báo cáo chỉ viết những gì thu thập được

| Field | Value |
|---|---|
| Type | Lessons |
| Version | v1 |
| Last Updated | 18/12/2026 |

---

## Chuyện gì đã xảy ra

Báo cáo competitor research có nhiều câu không phải dữ liệu thu thập được. Người dùng yêu cầu bỏ hoặc sửa. Các nhóm câu bị sửa:

1. **Câu dẫn đầu mục và câu nối giữa các phần.**
   - "Phần này giới thiệu project và nghiên cứu, để các phần sau đọc được mà không cần mở file khác."
   - "Phần 1 nói…; phần này…", "Phần 4 đã nêu findings…; phần này đối chiếu…", "Phần 5 chỉ ra…; phần này là việc nên làm tiếp."
2. **Chi tiết quy trình của AI,** không liên quan kết quả: "(hook chặn vì thư mục làm việc)", "Cần chạy lại script".
3. **Câu nhắc ai viết hoặc ai quyết định:** "(do chủ project viết, sẽ chỉnh sau phỏng vấn)", "bạn quyết định…", "theo yêu cầu của bạn".
4. **Nhắc lại lịch sử làm việc:** "USP … của lượt trước đã bị bỏ".

## Vì sao là lỗi

- Báo cáo đọc độc lập, nên câu về cách tổ chức hay lịch sử làm việc không cho người đọc thêm thông tin nào về đối thủ hay người dùng.
- Câu "bạn quyết định" và "của bạn" gắn báo cáo vào một cuộc trò chuyện. Báo cáo cần giọng trung tính vì có người đọc khác (mentor).
- "Sẽ chỉnh sau phỏng vấn" nghe như bản nháp của một người, trong khi trạng thái thật là giai đoạn draft đang chờ dữ liệu phỏng vấn.
- Chi tiết công cụ làm loãng phần giới hạn dữ liệu, là phần người đọc cần nhất.

## Cách viết đúng

1. **Mỗi câu phải mang dữ liệu, nhận định có bằng chứng, hoặc giới hạn của dữ liệu.** Câu chỉ nói báo cáo được tổ chức thế nào thì bỏ. Mục lục và phần "Nguồn" đã làm việc đó.
2. **Giọng trung tính,** không xưng "bạn" và không gọi tên người viết hay người quyết định.
3. **Trạng thái nói bằng giai đoạn.** Dùng: "giai đoạn draft, sẽ hoàn thiện sau khi có đủ dữ liệu nghiên cứu từ phỏng vấn". Không dùng: "do chủ project viết, sẽ chỉnh sau".
4. **Giới hạn dữ liệu nói về dữ liệu,** không nói về công cụ. Ghi "số đếm một phần lấy bằng `grep -c`, sai lệch tối đa khoảng 1", không ghi lý do hook chặn.
5. **Không nhắc lịch sử làm việc.** Ghi kết luận hiện tại và lý do bằng dữ liệu, ví dụ "không phải USP vì Kittysplit, Spliit, Settle Up đã cho xem bằng link".
6. **Rà trước khi lưu:** tìm trong báo cáo các từ "phần này", "bạn", "lượt trước", "theo yêu cầu", "hook", "script" và tên người. Mỗi chỗ tìm thấy phải có lý do ở lại.

## Áp dụng cho

`competitor-research-report` và mọi báo cáo tổng hợp cho người đọc khác. Phụ lục chép nguyên văn từ file nguồn thì sửa ở file nguồn, rồi chạy lại script phụ lục.
