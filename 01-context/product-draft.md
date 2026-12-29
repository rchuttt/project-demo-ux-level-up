# Bản nháp sản phẩm

| Field | Value |
|---|---|
| Type | Wiki |
| Version | v1 |
| Written by | User |
| Depends on | None |
| Created | 12/12/2026 |
| Last Updated | 18/12/2026 |

---

> Bản nháp đầu tiên, sẽ được sửa sau khi phỏng vấn. Viết bằng lời của bạn.

## Nhóm người dùng tôi chọn
Nhóm bạn bè đi chơi chung vài ngày (khoảng 4–8 người), thường có một người giữ sổ cho cả nhóm. Độ tuổi 18–35, quen dùng điện thoại và web app.
Lý do: đây là kiểu chuyến đi có nhiều khoản chi chung và nhiều người ứng tiền khác nhau, đúng tình huống trong brief. Nhóm tuổi này quen thao tác trên điện thoại nên không cần hướng dẫn nhiều.

## Sản phẩm là gì
Một web app chạy trên điện thoại, không cần cài đặt hay tạo tài khoản. Cả nhóm mở chung một chuyến đi, ghi các khoản chi vào sổ chung (ngay lúc phát sinh hoặc ghi bù sau). Mỗi người chỉ thấy phần của mình, và cuối chuyến biết mình cần chuyển hoặc nhận bao nhiêu và với ai.

## Job chính của người dùng
Khi cả nhóm đi chơi và có người ứng tiền, tôi muốn có một chỗ chung để ghi lại khoản đó dễ dàng, lúc nào tiện cũng được, và xem được phần của mình mà không lộ phần người khác, để cuối chuyến không phải ngồi nhớ, tính lại hay công khai chi tiêu của mình.

## Phạm vi (làm / không làm)
- Làm:
  - Ghi một khoản chi nhanh gọn: ai trả, bao nhiêu, cho việc gì, chia cho ai.
  - Ghi bù khoản chi của những lúc trước, và sửa hoặc xoá khoản đã ghi.
  - Chia theo từng người tham gia, kể cả khi có người vắng một phần chuyến.
  - Quyền xem theo từng người:
    - Khoản chi chung của cả nhóm (phòng, xe): cả nhóm thấy.
    - Khoản cá nhân hoặc chia riêng: chỉ người liên quan thấy phần của mình.
    - Tổng kết cuối chuyến: mỗi người chỉ thấy số mình nợ hoặc được nhận và chuyển cho ai, không thấy số của người khác.
    - Người giữ sổ chỉ thấy tổng chi của cả nhóm và trạng thái đã chốt hay chưa, không thấy số của từng cá nhân.
  - Hệ thống tự tính bù trừ để số lần chuyển tiền ít nhất, không cần ai xem số của từng người.
- Không làm:
  - Đổi tiền tệ, chỉ dùng VND.
  - Thanh toán hay chuyển tiền thật, đăng nhập, tài khoản.
  - Nhắc nhở hay ép người dùng phải ghi ngay.

## Tình huống khó tôi chọn giải (1–2 cái)
1. **Riêng tư:** xem phần của mình mà không lộ phần người khác, kể cả với người giữ sổ. (Tình huống 4 trong brief.)
2. **Nợ chéo nhiều vòng:** A nợ B, B nợ C, C nợ A thì bù trừ để cả nhóm chuyển tiền ít lần nhất, mà không ai phải xem số của người khác. (Tình huống 3 trong brief.)

## Giả định lớn nhất cần kiểm tra
Nhóm sẽ ghi lại các khoản chi vào sổ chung nếu việc ghi đủ dễ, không cần ghi ngay mà ghi lúc nào cũng được. Nếu họ không ghi thì sản phẩm không có dữ liệu để chia.
Giả định phụ:
- Ghi bù sau vẫn đủ đầy đủ, không sót khoản (người ghi còn nhớ).
- Người dùng chấp nhận không thấy số của người khác, và người giữ sổ chấp nhận không thấy số của từng cá nhân.
- Cả nhóm dùng được mà không cần cài app hay tạo tài khoản (liên quan A4 trong `assumptions.md`).
- Nhóm 18–35 tuổi dùng web app trên điện thoại không gặp khó khăn.
