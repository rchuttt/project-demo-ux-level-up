# Review coding

**Type:** Wiki

**Version:** v3

**Status:** Approved

**Written by:** AI

**Depends on:** (2026-12-18) Competitor-list-v4.md, (2026-12-18) Review-coding-v2.md

**Created:** 18/12/2026

**Last Updated:** 18/12/2026

---

v3 chỉ chứa 221 review của 11 nguồn mới (Settle Up, Splitkaro, Kittysplit, Splitser, Splittr trên Google Play và App Store; Splitwise, Tricount, Splid trên Google Play Mỹ). 219 review cũ nằm ở `(2026-12-18) Review-coding-v2.md`; để giữ token, không chép lại. Chạy `count_themes.py` riêng cho từng file rồi cộng theo nguồn (các nguồn của v2 và v3 không trùng). Mỗi review mã hóa một lần.

Stratum: `recent` = mẫu core, sắp xếp Newest đã xác nhận (Settle Up GP, Splitwise GP Mỹ, Splid GP Mỹ). `relevance` = thứ tự "liên quan" hoặc thứ tự mặc định của trang công khai, không dùng làm core (Splitkaro, Kittysplit, Splitser trên Google Play; mọi danh sách App Store công khai). `low` / `high` = extra. Tricount GP Mỹ: 3 review `low` (xem trước, số sao suy ra từ nội dung) và 20 review `high` (sắp xếp nhầm, không đại diện).

| Review | Stratum | Factor | Sentiment | Specific feature or detail |
|---|---|---|---|---|
| settleup-googleplay#R001 | recent | quality | mixed | còn lỗi cần trau chuốt (không nêu cụ thể) |
| settleup-googleplay#R002 | recent | none | positive | - |
| settleup-googleplay#R003 | recent | features | positive | biết ai phải hoàn tiền bao nhiêu |
| settleup-googleplay#R004 | recent | design | positive | dễ dùng |
| settleup-googleplay#R005 | recent | quality | negative | nhóm ngẫu nhiên tự mở; thành viên đã tham gia không thêm được vào khoản chi |
| settleup-googleplay#R005 | recent | updates | negative | trở nên không dùng được gần đây |
| settleup-googleplay#R006 | recent | none | positive | - |
| settleup-googleplay#R007 | recent | none | positive | - |
| settleup-googleplay#R008 | recent | trust | negative | nhóm biến mất không báo, mất dữ liệu |
| settleup-googleplay#R009 | recent | design | positive | dễ chia sẻ chi tiêu |
| settleup-googleplay#R009 | recent | fit | positive | du lịch, sự kiện, bữa ăn |
| settleup-googleplay#R010 | recent | none | positive | - |
| settleup-googleplay#R011 | recent | value | negative | quảng cáo |
| settleup-googleplay#R012 | recent | features | positive | quản lý chi tiêu trong nhóm |
| settleup-googleplay#R013 | recent | switching | positive | tốt hơn Splitwise |
| settleup-googleplay#R014 | recent | fit | positive | chuyến đi xe máy |
| settleup-googleplay#R015 | recent | none | mixed | - |
| settleup-googleplay#R016 | recent | none | positive | - |
| settleup-googleplay#R017 | recent | fit | positive | chuyến đi đường dài |
| settleup-googleplay#R018 | recent | fit | positive | nhóm 3 người dùng khoảng 1 năm |
| settleup-googleplay#R019 | recent | fit | positive | đi du lịch dài ngày với bạn |
| settleup-googleplay#R020 | recent | none | positive | - |
| splitkaro-googleplay#R001 | relevance | design | negative | phức tạp hơn trước |
| splitkaro-googleplay#R001 | relevance | switching | negative | có app khác dễ nhập hơn |
| splitkaro-googleplay#R002 | relevance | features | negative | thiếu thu nhập, dark mode, lưu trữ nhóm, web app, nhiều tag, lifetime premium |
| splitkaro-googleplay#R002 | relevance | value | negative | xin gói premium trọn đời |
| splitkaro-googleplay#R003 | relevance | support | positive | đội hỗ trợ xử lý số dư lệch |
| splitkaro-googleplay#R003 | relevance | features | positive | lấy bill từ Zepto, Blinkit, Zomato |
| splitkaro-googleplay#R003 | relevance | trust | negative | không có audit trail như Splitwise |
| splitkaro-googleplay#R003 | relevance | switching | positive | hơn Splitwise |
| splitkaro-googleplay#R004 | relevance | design | positive | dễ dùng, giao diện gọn |
| splitkaro-googleplay#R004 | relevance | features | positive | quét hóa đơn, nhận món từ đơn online |
| splitkaro-googleplay#R005 | relevance | fit | positive | chuyến đi và đi chơi nhóm |
| splitkaro-googleplay#R005 | relevance | features | positive | tính tức thì, không cần theo dõi tất toán thủ công |
| splitkaro-googleplay#R006 | relevance | value | positive | đã mua premium |
| splitkaro-googleplay#R006 | relevance | features | negative | muốn cài mặc định người trả |
| splitkaro-googleplay#R007 | relevance | features | positive | nhiều tính năng mới |
| splitkaro-googleplay#R007 | relevance | switching | positive | tốt hơn app chia tiền khác |
| splitkaro-googleplay#R008 | relevance | features | negative | muốn tự chuyển số dư pool về nhóm khi đóng pool |
| splitkaro-googleplay#R009 | relevance | switching | positive | đã rời Splitwise |
| splitkaro-googleplay#R009 | relevance | features | negative | muốn bảng ghi chú |
| splitkaro-googleplay#R010 | relevance | design | positive | dễ dùng |
| splitkaro-googleplay#R011 | relevance | value | negative | mua premium nhưng app chạy không đúng |
| splitkaro-googleplay#R011 | relevance | design | negative | quá phức tạp, muốn đơn giản |
| splitkaro-googleplay#R011 | relevance | support | negative | gửi yêu cầu tính năng vào danh sách chờ |
| splitkaro-googleplay#R012 | relevance | quality | negative | app crash, mất dữ liệu quét |
| splitkaro-googleplay#R012 | relevance | value | negative | quét hóa đơn giới hạn mỗi tháng, phải trả để chia lại |
| splitkaro-googleplay#R012 | relevance | design | negative | nút gửi bị che bởi thanh nút |
| splitkaro-googleplay#R013 | relevance | features | positive | nhập bill từ Zepto, Zomato, Swiggy, Blinkit |
| splitkaro-googleplay#R013 | relevance | switching | positive | rời Splitwise |
| splitkaro-googleplay#R013 | relevance | value | positive | premium rẻ, đáng tiền |
| splitkaro-googleplay#R014 | relevance | design | positive | dễ hiểu, dễ dùng |
| splitkaro-googleplay#R015 | relevance | none | positive | - |
| splitkaro-googleplay#R016 | relevance | design | negative | bắt buộc đăng nhập bằng số điện thoại |
| splitkaro-googleplay#R017 | relevance | trust | negative | lo ngại app truy cập tài khoản đặt món và SMS |
| splitkaro-googleplay#R018 | relevance | value | negative | đã đăng ký tháng nhưng không hiện, giới hạn 5 bill |
| splitkaro-googleplay#R018 | relevance | quality | negative | gói đăng ký không được ghi nhận |
| splitkaro-googleplay#R019 | relevance | switching | positive | rời Splitwise |
| splitkaro-googleplay#R019 | relevance | value | positive | premium giá hợp lý |
| splitkaro-googleplay#R020 | relevance | features | mixed | xin thêm nhập đơn Amazon Now |
| kittysplit-googleplay#R001 | relevance | quality | positive | chạy ổn định |
| kittysplit-googleplay#R001 | relevance | value | positive | mua Super Kitty |
| kittysplit-googleplay#R002 | relevance | features | positive | chia chi tiêu nhóm đơn giản |
| kittysplit-googleplay#R003 | relevance | switching | positive | tốt hơn bảng Excel |
| kittysplit-googleplay#R003 | relevance | design | positive | giao diện đẹp, không quảng cáo |
| kittysplit-googleplay#R004 | relevance | fit | positive | chuyến đi nhóm, sự kiện |
| kittysplit-googleplay#R005 | relevance | features | positive | xem ngay ai nợ ai |
| kittysplit-googleplay#R005 | relevance | fit | positive | kỳ nghỉ nhóm |
| kittysplit-googleplay#R006 | relevance | design | positive | dễ điều hướng |
| kittysplit-googleplay#R007 | relevance | trust | positive | không thu thập nhiều dữ liệu như đối thủ |
| kittysplit-googleplay#R008 | relevance | features | positive | gộp nợ để giảm số người phải trả; chia linh hoạt |
| kittysplit-googleplay#R008 | relevance | value | positive | không quảng cáo |
| kittysplit-googleplay#R008 | relevance | switching | positive | đối thủ giới hạn 4 khoản/ngày, gộp nợ kém |
| kittysplit-googleplay#R009 | relevance | quality | negative | không cập nhật số tiền nợ khi thêm khoản chi |
| kittysplit-googleplay#R010 | relevance | value | positive | thu phí một lần hợp lý |
| kittysplit-googleplay#R010 | relevance | features | negative | xin chi định kỳ |
| kittysplit-googleplay#R010 | relevance | fit | positive | cặp đôi |
| kittysplit-googleplay#R011 | relevance | design | positive | giao diện sạch |
| kittysplit-googleplay#R011 | relevance | value | negative | muốn mua một lần trọn đời |
| kittysplit-googleplay#R012 | relevance | quality | negative | trễ giữa lúc nhập và lúc hiển thị |
| kittysplit-googleplay#R012 | relevance | design | negative | hơi khó hiểu |
| kittysplit-googleplay#R013 | relevance | design | positive | dễ thương, dùng được |
| kittysplit-googleplay#R014 | relevance | features | positive | đa tiền tệ, ảnh hóa đơn |
| kittysplit-googleplay#R014 | relevance | fit | positive | đi chơi cơ quan |
| kittysplit-googleplay#R015 | relevance | features | positive | tính toán dễ |
| kittysplit-googleplay#R016 | relevance | design | positive | dễ dùng |
| kittysplit-googleplay#R017 | relevance | quality | positive | không lỗi |
| kittysplit-googleplay#R017 | relevance | fit | positive | sinh viên |
| kittysplit-googleplay#R018 | relevance | design | positive | không cần tạo tài khoản |
| kittysplit-googleplay#R019 | relevance | design | positive | không ép tài khoản |
| kittysplit-googleplay#R020 | relevance | features | positive | nhiều loại tiền tệ |
| kittysplit-googleplay#R020 | relevance | fit | positive | cặp đôi |
| splitser-googleplay#R001 | relevance | features | positive | ảnh hóa đơn, không cần liên kết ngân hàng |
| splitser-googleplay#R001 | relevance | fit | positive | chuyến đi, đội thể thao, sự kiện |
| splitser-googleplay#R002 | relevance | quality | negative | tab số dư phải làm mới thủ công |
| splitser-googleplay#R003 | relevance | fit | positive | đi nghỉ cùng bạn |
| splitser-googleplay#R004 | relevance | switching | positive | thay thế Splitwise |
| splitser-googleplay#R004 | relevance | value | positive | phần core không bị paywall |
| splitser-googleplay#R004 | relevance | features | negative | không chia một khoản cho nhiều người trả |
| splitser-googleplay#R005 | relevance | features | positive | chia đều, tỉ lệ hoặc số tiền cụ thể |
| splitser-googleplay#R005 | relevance | value | positive | bản free không giới hạn giao dịch |
| splitser-googleplay#R005 | relevance | switching | positive | hơn Splitwise |
| splitser-googleplay#R006 | relevance | quality | positive | tính chính xác, có phép tính |
| splitser-googleplay#R006 | relevance | value | positive | miễn phí |
| splitser-googleplay#R007 | relevance | none | positive | - |
| splitser-googleplay#R008 | relevance | fit | positive | du lịch cùng bạn hoặc gia đình |
| splitser-googleplay#R009 | relevance | quality | negative | crash khi đăng nhập |
| splitser-googleplay#R010 | relevance | design | positive | mọi người cùng nhập thông tin |
| splitser-googleplay#R011 | relevance | integrations | negative | không có xuất CSV |
| splitser-googleplay#R011 | relevance | design | negative | không mặc định chia đều; phải chọn nhóm mỗi lần mở; animation chậm |
| splitser-googleplay#R011 | relevance | value | positive | app miễn phí tốt nhất |
| splitser-googleplay#R012 | relevance | switching | positive | rời Splitwise vì khóa tính năng |
| splitser-googleplay#R012 | relevance | features | negative | tất toán xong không sửa được |
| splitser-googleplay#R012 | relevance | integrations | negative | PDF báo lỗi, muốn CSV |
| splitser-googleplay#R013 | relevance | integrations | negative | tất toán qua ngân hàng chỉ ở một số nước EU |
| splitser-googleplay#R013 | relevance | value | negative | quảng cáo Revolut, gỡ bằng mua trong app |
| splitser-googleplay#R013 | relevance | fit | negative | thiết kế cho thị trường châu Âu |
| splitser-googleplay#R014 | relevance | features | negative | không có nút ghi nhận đã trả ngoài app |
| splitser-googleplay#R014 | relevance | switching | negative | cân nhắc đổi app |
| splitser-googleplay#R015 | relevance | features | negative | xin biểu đồ chi theo danh mục |
| splitser-googleplay#R016 | relevance | features | positive | chi định kỳ đã được thêm |
| splitser-googleplay#R016 | relevance | design | negative | giao diện hơi cơ bản |
| splitser-googleplay#R017 | relevance | quality | negative | tự đăng xuất, không nhớ mật khẩu |
| splitser-googleplay#R018 | relevance | features | negative | không ghi nhận khoản đã trả bằng cách khác |
| splitser-googleplay#R019 | relevance | features | negative | không lưu email khi dùng lại nhóm |
| splitser-googleplay#R019 | relevance | design | negative | tên khó thuyết phục người khác dùng |
| splitser-googleplay#R020 | relevance | features | negative | ép trả trong app, không ghi tiền mặt |
| splitser-googleplay#R020 | relevance | features | negative | không có tổng nợ qua nhiều nhóm |
| splittr-appstore#R001 | relevance | features | positive | đa tiền tệ; chia theo $, %, trọng số; báo cáo từng người |
| splittr-appstore#R001 | relevance | fit | positive | chuyến đi 17 ngày, 5 cặp |
| splittr-appstore#R002 | relevance | features | negative | muốn gộp thành viên thành nhóm gia đình; thêm Venmo, Zelle |
| splittr-appstore#R002 | relevance | features | positive | shares, báo cáo thống kê, trang tất toán |
| splittr-appstore#R003 | relevance | value | negative | quảng cáo có âm thanh |
| splittr-appstore#R003 | relevance | support | negative | nhà phát triển phản hồi ít hơn trước |
| splittr-appstore#R004 | relevance | features | positive | đổi trọng số theo từng khoản |
| splittr-appstore#R004 | relevance | fit | positive | nhóm đi chơi 6 người |
| kittysplit-appstore#R001 | relevance | design | positive | giao diện rõ ràng |
| kittysplit-appstore#R001 | relevance | value | mixed | đang dùng bản miễn phí |
| kittysplit-appstore#R002 | relevance | features | positive | xuất Excel khi thành viên không hiểu cách gộp nợ |
| kittysplit-appstore#R002 | relevance | design | positive | người khác không cần cài app |
| kittysplit-appstore#R003 | relevance | fit | positive | chuyến đi nhóm |
| kittysplit-appstore#R003 | relevance | features | positive | không phải chuyển Venmo nhiều lần |
| kittysplit-appstore#R004 | relevance | design | positive | không cần tài khoản |
| splitkaro-appstore#R001 | relevance | features | positive | nạp món từ đơn Swiggy, Zomato, Big Basket |
| splitkaro-appstore#R002 | relevance | features | negative | muốn theo dõi chi tiêu cá nhân |
| splitkaro-appstore#R003 | relevance | none | positive | - |
| splitkaro-appstore#R004 | relevance | support | positive | hỗ trợ nhanh, có người thật |
| splitkaro-appstore#R004 | relevance | design | mixed | giao diện chưa tốt nhất |
| splitkaro-appstore#R004 | relevance | value | positive | giá phải chăng |
| settleup-appstore#R001 | relevance | features | positive | trọng số cho từng người; đa tiền tệ |
| settleup-appstore#R001 | relevance | value | positive | mua premium một lần cho cả nhóm |
| settleup-appstore#R002 | relevance | design | positive | thêm khoản chi nhanh nhất (chạm tên người trả) |
| settleup-appstore#R002 | relevance | value | positive | xuất và giao dịch không giới hạn không bị paywall |
| settleup-appstore#R002 | relevance | design | negative | giao diện hơi cũ |
| settleup-appstore#R003 | relevance | features | negative | muốn số cố định, điều chỉnh khi chia, nhóm trả chung |
| settleup-appstore#R003 | relevance | support | negative | không phản hồi đề xuất |
| settleup-appstore#R004 | relevance | fit | positive | chuyến đi nhóm |
| splitwise-googleplay-us#R001 | recent | value | negative | thuê bao năm |
| splitwise-googleplay-us#R002 | recent | features | negative | muốn trả một phần khi thêm khoản chi |
| splitwise-googleplay-us#R003 | recent | quality | negative | sửa khoản không cập nhật |
| splitwise-googleplay-us#R004 | recent | quality | negative | chia sai |
| splitwise-googleplay-us#R005 | recent | value | negative | ép nâng cấp bản trả phí |
| splitwise-googleplay-us#R006 | recent | none | positive | - |
| splitwise-googleplay-us#R007 | recent | value | negative | giới hạn 4 khoản mỗi ngày |
| splitwise-googleplay-us#R007 | recent | updates | negative | trước đây tốt, nay đã đổi nhiều |
| splitwise-googleplay-us#R008 | recent | features | negative | chia hóa đơn cho nhiều người khó, một người phải làm hết |
| splitwise-googleplay-us#R009 | recent | none | positive | - |
| splitwise-googleplay-us#R010 | recent | quality | negative | sau cập nhật chỉ hiện số nợ của 1 trong 3 thành viên |
| splitwise-googleplay-us#R010 | recent | updates | negative | lỗi sau cập nhật mới |
| splitwise-googleplay-us#R011 | recent | quality | negative | nhiều lỗi |
| splitwise-googleplay-us#R012 | recent | quality | negative | số tiền thêm vào nhóm không hiển thị |
| splitwise-googleplay-us#R013 | recent | value | negative | quảng cáo, thông báo, chức năng hạn chế |
| splitwise-googleplay-us#R013 | recent | switching | negative | tự dựng app thay thế bằng AI |
| splitwise-googleplay-us#R014 | recent | design | negative | thông báo spam, không chỉnh được chi tiết |
| splitwise-googleplay-us#R015 | recent | value | negative | quảng cáo; phải chờ 1 ngày hoặc trả tiền để thêm hơn 5 khoản |
| splitwise-googleplay-us#R015 | recent | updates | negative | trước đây không vấn đề, nay nhiều quảng cáo |
| splitwise-googleplay-us#R016 | recent | value | negative | ép trả phí |
| splitwise-googleplay-us#R016 | recent | switching | negative | dùng Excel thay thế |
| splitwise-googleplay-us#R017 | recent | value | negative | giới hạn số khoản chi |
| splitwise-googleplay-us#R018 | recent | quality | negative | nút Back ở màn quét hóa đơn xóa hết tiến trình không xác nhận |
| splitwise-googleplay-us#R018 | recent | design | negative | mất tiến trình khi bấm Back |
| splitwise-googleplay-us#R019 | recent | design | negative | quá phức tạp |
| splitwise-googleplay-us#R020 | recent | features | positive | chia và tất toán không cãi nhau |
| splitwise-googleplay-us#R021 | recent | quality | negative | tính toán sai |
| splitwise-googleplay-us#R022 | recent | none | positive | - |
| splitwise-googleplay-us#R023 | recent | value | negative | 3 khoản mỗi ngày ở bản free |
| splitwise-googleplay-us#R024 | recent | value | negative | thêm paywall vào app cơ bản |
| splitwise-googleplay-us#R025 | recent | value | negative | quảng cáo |
| splitwise-googleplay-us#R025 | recent | features | positive | hữu ích |
| splitwise-googleplay-us#R026 | recent | features | positive | chia chi phí và theo dõi tiền nhóm |
| splitwise-googleplay-us#R026 | recent | fit | positive | bạn cùng phòng |
| splitwise-googleplay-us#R027 | recent | value | negative | giới hạn khoản chi chuyến đi khiến bản free vô dụng |
| splitwise-googleplay-us#R028 | recent | none | negative | - |
| splitwise-googleplay-us#R029 | recent | value | negative | bản free gần như không dùng được |
| splitwise-googleplay-us#R029 | recent | switching | negative | chuyển app khác |
| splitwise-googleplay-us#R030 | recent | none | mixed | - |
| splitwise-googleplay-us#R031 | recent | value | negative | giới hạn số khoản chi |
| splitwise-googleplay-us#R032 | recent | quality | negative | sửa khoản trên Android không thêm người mới được như iOS |
| splitwise-googleplay-us#R032 | recent | integrations | negative | Android và iOS khác nhau |
| splitwise-googleplay-us#R033 | recent | features | positive | nhập số tiền đã trả, đánh dấu người tham gia |
| splitwise-googleplay-us#R033 | recent | design | positive | dễ cho nhóm |
| splitwise-googleplay-us#R034 | recent | value | negative | bản free không dùng được, nhảy sang Pro quá dốc, xin nhiều bậc giá |
| splitwise-googleplay-us#R034 | recent | switching | negative | người dùng sẽ tìm app khác |
| splitwise-googleplay-us#R035 | recent | quality | negative | giới hạn ngày bị trừ dù không thêm khoản |
| splitwise-googleplay-us#R036 | recent | features | negative | không chọn được hướng tất toán (bạn trả trước) |
| splitwise-googleplay-us#R037 | recent | value | negative | ép nâng cấp ở mọi trang |
| splitwise-googleplay-us#R038 | recent | quality | negative | bản mới không dùng được |
| splitwise-googleplay-us#R038 | recent | switching | negative | khuyên dùng Tricount |
| splitwise-googleplay-us#R039 | recent | value | negative | giới hạn 4 khoản/ngày; quảng cáo chờ 10 giây |
| splitwise-googleplay-us#R039 | recent | switching | negative | tìm app ít tham hơn |
| splitwise-googleplay-us#R040 | recent | features | positive | chia dễ, có nhắc nhở |
| splitwise-googleplay-us#R040 | recent | fit | positive | du lịch nhóm |
| tricount-googleplay-us#R001 | low | integrations | negative | không có xuất CSV/PDF |
| tricount-googleplay-us#R001 | low | trust | negative | không lưu được bản sao ngoài app |
| tricount-googleplay-us#R002 | low | trust | negative | dữ liệu chuyến đi biến mất giữa chuyến |
| tricount-googleplay-us#R002 | low | support | negative | hỗ trợ chỉ đề xuất xuất CSV |
| tricount-googleplay-us#R002 | low | switching | negative | chuyển sang app khác ngay |
| tricount-googleplay-us#R003 | low | quality | negative | không xóa được người khỏi khoản chi; hoàn tiền bị nhân đôi |
| tricount-googleplay-us#R003 | low | features | negative | không lọc theo thành viên |
| tricount-googleplay-us#R003 | low | trust | negative | thành viên thấy số dư khác nhau |
| tricount-googleplay-us#R003 | low | support | negative | đội không xử lý lỗi |
| tricount-googleplay-us#R003 | low | switching | negative | dùng thay Splitwise nhưng khó hơn |
| tricount-googleplay-us#R004 | high | features | negative | nhiều người trả một khoản |
| tricount-googleplay-us#R005 | high | design | negative | nút Invite đổi thành Share gây nhầm |
| tricount-googleplay-us#R005 | high | value | positive | bản free ít giới hạn |
| tricount-googleplay-us#R006 | high | features | negative | thêm ngày đến hạn và nhắc |
| tricount-googleplay-us#R007 | high | features | negative | Insights không hiện chi tiết trong danh mục |
| tricount-googleplay-us#R008 | high | quality | negative | sau cập nhật không sửa được bill, bị đăng xuất |
| tricount-googleplay-us#R008 | high | updates | positive | đã sửa sau cập nhật |
| tricount-googleplay-us#R009 | high | fit | positive | chuyến đi một tuần nhiều bạn |
| tricount-googleplay-us#R009 | high | features | positive | ghi chi tiêu cá nhân |
| tricount-googleplay-us#R010 | high | support | positive | phản hồi nhanh |
| tricount-googleplay-us#R011 | high | quality | negative | app hỏng vài ngày |
| tricount-googleplay-us#R011 | high | support | positive | dev sửa trong một ngày |
| tricount-googleplay-us#R011 | high | switching | positive | thay thế Splitwise |
| tricount-googleplay-us#R012 | high | features | negative | đặt tiền tệ gợi ý |
| tricount-googleplay-us#R013 | high | value | positive | miễn phí |
| tricount-googleplay-us#R013 | high | switching | positive | hơn đối thủ |
| tricount-googleplay-us#R014 | high | design | positive | giao diện sạch |
| tricount-googleplay-us#R015 | high | features | negative | tìm kiếm theo tên khoản |
| tricount-googleplay-us#R016 | high | features | positive | đính kèm ảnh hóa đơn (đã được thêm) |
| tricount-googleplay-us#R017 | high | features | positive | mọi người cùng sửa và xem số dư, không ai phải làm trưởng |
| tricount-googleplay-us#R017 | high | fit | positive | dùng với bạn bè |
| tricount-googleplay-us#R018 | high | support | positive | hỗ trợ tốt |
| tricount-googleplay-us#R018 | high | quality | negative | lỗi đồng bộ nhỏ |
| tricount-googleplay-us#R019 | high | quality | negative | lỗi không mở được app |
| tricount-googleplay-us#R019 | high | trust | negative | không lấy lại được dữ liệu |
| tricount-googleplay-us#R020 | high | design | positive | giao diện đơn giản |
| tricount-googleplay-us#R021 | high | integrations | negative | xuất Excel |
| tricount-googleplay-us#R022 | high | features | negative | phần chia thập phân |
| tricount-googleplay-us#R023 | high | features | negative | nhiều người trả; nhật ký thay đổi |
| splid-googleplay-us#R001 | recent | features | positive | đa tiền tệ |
| splid-googleplay-us#R002 | recent | value | positive | đề nghị đừng thương mại hóa |
| splid-googleplay-us#R002 | recent | design | positive | đề nghị đừng đổi giao diện |
| splid-googleplay-us#R003 | recent | value | positive | không quảng cáo, không premium |
| splid-googleplay-us#R004 | recent | value | positive | miễn phí |
| splid-googleplay-us#R004 | recent | quality | positive | chạy tốt |
| splid-googleplay-us#R005 | recent | design | positive | dễ dùng |
| splid-googleplay-us#R006 | recent | switching | positive | thay Splitwise |
| splid-googleplay-us#R007 | recent | fit | positive | tiền ăn trưa |
| splid-googleplay-us#R008 | recent | quality | positive | tính toán phức tạp trong vài giây |
| splid-googleplay-us#R009 | recent | design | positive | dễ dùng |
| splid-googleplay-us#R010 | recent | value | negative | chỉ tạo 2 danh sách rồi phải trả |
| splid-googleplay-us#R011 | recent | fit | positive | chuyến đi |
| splid-googleplay-us#R011 | recent | design | positive | dễ dùng |
| splid-googleplay-us#R012 | recent | design | positive | kết quả rõ ràng, không gây rối |
| splid-googleplay-us#R012 | recent | integrations | positive | xuất PDF |
| splid-googleplay-us#R013 | recent | none | positive | - |
| splid-googleplay-us#R014 | recent | design | positive | giao diện đơn giản |
| splid-googleplay-us#R014 | recent | fit | positive | chi phí du lịch |
| splid-googleplay-us#R015 | recent | fit | positive | chuyến đi, bữa tối, dự án nhỏ |
| splid-googleplay-us#R015 | recent | design | positive | dễ dùng |
| splid-googleplay-us#R016 | recent | fit | positive | chuyến đi |
| splid-googleplay-us#R017 | recent | switching | positive | "non-greedy splitwise" |
| splid-googleplay-us#R017 | recent | value | positive | không tham |
| splid-googleplay-us#R018 | recent | none | positive | - |
| splid-googleplay-us#R019 | recent | features | positive | đa tiền tệ |
| splid-googleplay-us#R019 | recent | fit | positive | giữ theo dõi chuyến đi |
| splid-googleplay-us#R020 | recent | features | positive | tất toán tiền mặt |
| splid-googleplay-us#R021 | recent | features | positive | gán khoản chi đúng người hưởng; gợi ý khoản chuyển |
| splid-googleplay-us#R021 | recent | design | positive | dễ, trực quan |
| splid-googleplay-us#R022 | recent | fit | positive | ký túc xá, phòng trọ |
| splid-googleplay-us#R023 | recent | none | positive | - |
| splid-googleplay-us#R024 | recent | features | positive | báo cáo |
| splid-googleplay-us#R025 | recent | value | positive | không quảng cáo, không thuê bao |
| splid-googleplay-us#R026 | recent | none | positive | - |
| splid-googleplay-us#R027 | recent | none | positive | - |
| splid-googleplay-us#R028 | recent | fit | positive | đi chơi với bạn |
| splid-googleplay-us#R028 | recent | features | positive | ai trả gì |
| splid-googleplay-us#R029 | recent | trust | mixed | ai cũng sửa được khoản của người khác |
| splid-googleplay-us#R030 | recent | none | positive | - |
| splid-googleplay-us#R031 | recent | features | negative | xin ảnh hóa đơn |
| splid-googleplay-us#R032 | recent | design | positive | dễ dùng, dễ tính |
| splid-googleplay-us#R033 | recent | none | positive | - |
| splid-googleplay-us#R034 | recent | design | positive | dễ thêm khoản chi |
| splid-googleplay-us#R034 | recent | features | positive | chia sẻ với bạn |
| splid-googleplay-us#R035 | recent | design | positive | không gây rối |
| splid-googleplay-us#R036 | recent | none | positive | - |
| splid-googleplay-us#R037 | recent | none | positive | - |
| splid-googleplay-us#R038 | recent | design | positive | đơn giản, không đau đầu |
| splid-googleplay-us#R039 | recent | quality | positive | nhanh, đáng tin |
| splid-googleplay-us#R040 | recent | fit | positive | kỳ nghỉ |
| splid-googleplay-us#R040 | recent | design | positive | khá trực quan |
| splid-googleplay-us#R041 | recent | none | positive | - |
| splid-googleplay-us#R042 | recent | none | positive | - |
| splid-googleplay-us#R043 | recent | none | positive | - |
| splid-googleplay-us#R044 | recent | fit | positive | chuyến đi |
| splid-googleplay-us#R044 | recent | design | positive | đơn giản |
| splid-googleplay-us#R045 | recent | none | positive | - |
| splid-googleplay-us#R046 | recent | features | positive | ai trả gì, ai nợ ai |
| splid-googleplay-us#R047 | recent | none | positive | - |
| splid-googleplay-us#R048 | recent | none | positive | - |
| splid-googleplay-us#R049 | recent | design | positive | đơn giản |
| splid-googleplay-us#R050 | recent | features | negative | tìm theo ngày |
| splid-googleplay-us#R050 | recent | design | positive | đơn giản dễ dùng |
| splid-googleplay-us#R051 | recent | value | positive | miễn phí |
| splid-googleplay-us#R052 | recent | none | positive | - |
| splid-googleplay-us#R053 | recent | features | positive | chia chi phí |
| splid-googleplay-us#R054 | recent | design | positive | gọn, đơn giản |
| splid-googleplay-us#R055 | recent | none | positive | - |
| splid-googleplay-us#R056 | recent | design | positive | đơn giản |
| splid-googleplay-us#R057 | recent | design | positive | đơn giản |
| splid-googleplay-us#R058 | recent | none | positive | - |
| splid-googleplay-us#R059 | recent | fit | positive | đi chơi với bạn |
| splid-googleplay-us#R060 | recent | value | positive | miễn phí |
| splid-googleplay-us#R060 | recent | design | positive | đơn giản, dễ dùng |
| splid-googleplay-us#R061 | high | switching | positive | thay Splitwise |
| splid-googleplay-us#R061 | high | value | positive | muốn trả một lần thay vì thuê bao |
| splid-googleplay-us#R062 | high | features | negative | quyền chỉ xem; trường ghi chú |
| splid-googleplay-us#R062 | high | value | positive | dùng premium |
