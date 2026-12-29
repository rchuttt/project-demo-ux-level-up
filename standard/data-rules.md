# Data rules

| Field | Value |
|---|---|
| Type | Rules |
| Version | v1 |
| Written by | User |
| Depends on | None |
| Created | 12/12/2026 |
| Last Updated | 18/12/2026 |

---

> Viết bằng lời của bạn: dữ liệu nào được thu thập, lưu ở đâu, ai được xem.

## Dữ liệu phỏng vấn
- Thu thập: vai trò trong nhóm (người giữ sổ / thành viên), loại nhóm (bạn bè / đồng nghiệp / gia đình), số người và số ngày của chuyến đi, cách họ ghi và chia tiền, trích dẫn lời nói.
- Không thu thập: tên thật, số điện thoại, số tài khoản, tên ngân hàng/ví, địa chỉ, ảnh khuôn mặt.
- Ẩn danh bằng mã S01, S02... Không ghi bảng đối chiếu mã với tên vào repo.
- Nếu người được phỏng vấn nhắc tên người khác trong nhóm, ghi là "bạn A", "đồng nghiệp B".
- Xin phép trước khi ghi chép và ghi âm. Người được phỏng vấn có quyền rút lại bất cứ lúc nào.
- Ghi âm: có.
  - Lưu trên máy cá nhân, ngoài thư mục project (không đưa lên repo; `.gitignore` đã chặn mp3/m4a/wav/mp4).
  - Chỉ dùng để chép lại ghi chú. Chép xong thì xoá, tối đa 30 ngày sau buổi phỏng vấn.
  - Không gửi file ghi âm cho người khác.
- Ghi chú phỏng vấn nằm trong `02-research/interviews/`, chỉ chứa nội dung đã ẩn danh.

## Dữ liệu trong prototype
- Chỉ dùng dữ liệu mẫu: tên bịa (ví dụ "Minh", "Lan"), số tiền giả, chuyến đi giả.
- Không dùng tên, số liệu hay hình ảnh của người đã phỏng vấn hay người thật.
- Prototype chạy phía client, không gửi dữ liệu đi đâu. Không có đăng nhập, thanh toán thật hay số tài khoản thật.
- Được lưu tạm trong trình duyệt (localStorage) để tải lại trang không mất dữ liệu mẫu. Dữ liệu chỉ nằm trên máy người dùng, không lên repo.
  - Chỉ lưu dữ liệu mẫu.
  - Có nút "Đặt lại dữ liệu mẫu" để xoá và khôi phục.
  - Hiện dòng nhắc "Dữ liệu chỉ lưu trên máy này" và không yêu cầu nhập thông tin thật.

## Quyền xem (riêng tư trong nhóm)
- Khoản chi chung của cả nhóm (phòng, xe): cả nhóm đều thấy.
- Khoản cá nhân hoặc chia riêng: chỉ người liên quan thấy phần của mình, không thấy phần của người khác.
- Tổng kết cuối chuyến: mỗi người chỉ thấy số mình nợ hoặc được nhận và chuyển cho ai. Khi hai người giao dịch trực tiếp thì cả hai biết số tiền của giao dịch đó.
- Người giữ sổ chỉ thấy tổng chi của cả nhóm và trạng thái đã chốt hay chưa. Không thấy số của từng cá nhân.
- Dữ liệu mẫu trong prototype cũng theo đúng quy tắc này, để test được tình huống riêng tư.
- Không thu thập thông tin nhạy cảm (số tài khoản, tên ngân hàng/ví) và không công khai chuyến đi ra ngoài nhóm.

## Dữ liệu với AI
- Được đưa cho AI:
  - Tài liệu project đã ẩn danh: đề bài, bản nháp sản phẩm, insight, persona.
  - Ghi chú phỏng vấn đã ẩn danh (S01, S02...), mọi tên đã thay bằng "bạn A", "đồng nghiệp B".
  - Dữ liệu mẫu trong prototype (tên bịa, số tiền giả), code và screenshot prototype.
  - Thông tin công khai về đối thủ, dùng cho các skill competitor.
- Không được đưa cho AI:
  - File ghi âm và bản gỡ băng thô chưa ẩn danh.
  - Tên thật, số điện thoại, số tài khoản, tên ngân hàng/ví, địa chỉ, ảnh khuôn mặt của người được phỏng vấn.
  - Bảng đối chiếu mã S01... với tên người thật (nếu có giữ, chỉ giữ ngoài repo).
  - File `.env`, key, token.
  - Dữ liệu chi tiêu thật của mình hoặc của bạn bè.
- Ẩn danh xong rồi mới đưa cho AI. Không nhờ AI ẩn danh giúp, vì lúc đó dữ liệu thô đã đến AI.
- Khi xin phép phỏng vấn, nói rõ ghi chú đã ẩn danh có thể được xử lý bằng công cụ AI.
- Nếu lỡ đưa nhầm dữ liệu chưa ẩn danh cho AI: dừng ngay, xoá khỏi repo nếu đã lưu vào file, và ghi lại thành một file trong `lesson-learned/`.

## Bí mật và key
- Không đặt key/token trong code phía client.
- Không commit `.env`; chỉ commit `.env.example` (hiện chưa cần biến môi trường nào).
- Nếu phát hiện lộ dữ liệu hoặc key: báo qua "Report a vulnerability" trên GitHub (xem `SECURITY.md`), không tạo public issue.
