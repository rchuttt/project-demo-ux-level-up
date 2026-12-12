# Data rules (Tuần 1)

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
- Mọi thành viên đều thấy tất cả khoản chi của nhau trong chuyến.
- Người giữ sổ cũng chỉ là một thành viên, không có quyền xem hay sửa khác người còn lại.
- Không có khoản "ẩn" trong nhóm. Riêng tư được giữ bằng cách không thu thập thông tin nhạy cảm (số tài khoản, tên ngân hàng/ví) và không công khai chuyến đi ra ngoài nhóm.

## Bí mật và key
- Không đặt key/token trong code phía client.
- Không commit `.env`; chỉ commit `.env.example` (hiện chưa cần biến môi trường nào).
- Nếu phát hiện lộ dữ liệu hoặc key: báo qua "Report a vulnerability" trên GitHub (xem `SECURITY.md`), không tạo public issue.
