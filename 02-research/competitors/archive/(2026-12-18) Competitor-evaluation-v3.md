# Competitor evaluation

**Type:** Wiki

**Version:** v3

**Status:** Approved

**Written by:** AI

**Depends on:** (2026-12-18) Competitor-list-v4.md, (2026-12-18) Review-coding-v3.md, (2026-12-18) Competitor-evaluation-v2.md, (2026-12-18) Review-coding-v2.md

**Created:** 18/12/2026

**Last Updated:** 18/12/2026

---

**Phạm vi (người dùng chọn 18/12/2026):** toàn bộ nhóm Direct, không giới hạn 5 app, gồm 12 đối thủ: Splitwise, Tricount, Splid, Settle Up, Splitkaro, Splitser, Kittysplit, Splittr, Spliit, SplitPro, PartyTab và Chia Tiền Nhóm - Trip & Fun (nhóm thị trường Việt Nam, optional, được giữ theo yêu cầu). Google Sheets bị loại (người dùng sẽ phỏng vấn). Nhóm Substitute, Adjacent, Emerging (ví thanh toán, MoMo...) không phân tích lượt này. So sánh các đối thủ với nhau, không so với sản phẩm của bạn. Đây là "đánh giá công khai", không phải phỏng vấn, không có source ID.

**v3 khác v2 thế nào:** v2 làm phạm vi Việt Nam với 5 Deep. v3 thêm 8 đối thủ (Settle Up, Splitkaro, Splitser, Kittysplit, Splittr, Spliit, SplitPro, PartyTab; trong đó 3 app cuối không có review cửa hàng) và đọc thêm review Google Play Mỹ của Splitwise, Tricount, Splid. Dữ liệu cũ của v2 (219 review) giữ nguyên, không đọc lại. Review đã đọc mới: 221. Tổng đã đọc: 440. MoMo Chia tiền được chuyển ra khỏi phạm vi (nhóm Substitute).

**Cảnh báo chất lượng dữ liệu (đọc trước):**
- Không có app mới nào đạt mẫu core 60 review, trừ Splid Google Play Mỹ (60) và gần như Splitwise Google Play Mỹ (40). Các nguồn mới khác chỉ 20 review (Google Play, danh sách hết sau 20) hoặc 4 review (App Store công khai, không tải thêm).
- Splitwise Google Play Mỹ (40 review) dồn vào 33 ngày (14/11 đến 17/12/2026) và đúng lúc người dùng phàn nàn gần đây; Splid Mỹ (60) dồn vào 25 ngày. Dưới 6 tháng nên không có Trend, và một sự cố cập nhật có thể làm lệch.
- Settle Up (Google Play) chọn được "Newest". Splitkaro, Kittysplit, Splitser (Google Play) là thứ tự "liên quan" (Splitkaro chọn Newest không đổi được; Kittysplit và Splitser chưa thử đổi), không phải mẫu mới nhất, nên ghi `relevance`. Tricount Google Play Mỹ: tôi chọn nhầm sắp xếp "Rating", danh sách thu được hỗn hợp và không đại diện; chỉ dùng làm ví dụ và trích dẫn (stratum `high`, 3 review `low` xem trước).
- Số sao từng review không đọc được từ văn bản trang (chỉ có tổng và trong ảnh chụp). Không lọc được 1–2 sao theo review.
- Chạy script `count_themes.py` thất bại ở lần này: hook chặn đường dẫn vì thư mục làm việc của phiên là `.claude/`, không phải thư mục gốc. Các số đếm mới (mục 4b, 4c) được đếm bằng `grep -c` trên `Review-coding-v3.md` (mỗi review đếm một lần cho mỗi yếu tố); các số đếm cũ lấy từ lần chạy script ở v2. Cần chạy lại script khi hook cho phép.
- Phần lớn ô tính năng và giá lấy từ listing cửa hàng và website, chưa ai dùng thử app.

## 1. Overview

| Competitor | Founded | HQ | Target group | Use cases | Product overview | Source |
|---|---|---|---|---|---|---|
| Splitwise | N/A | Providence, Mỹ (theo Trustpilot) | Bạn bè, gia đình, bạn cùng phòng, nhóm đi chơi | • Chia tiền thuê nhà, hóa đơn<br>• Chuyến đi nhóm<br>• Nợ không chính thức | Android, iOS, web; chia đều, %, phần, số tiền; rút gọn nợ; Pro có OCR hóa đơn, quy đổi tiền tệ; Google Play Mỹ 3,9 sao, hơn 10 triệu lượt tải. | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Tricount | N/A | Hà Lan (nhà phát triển trả lời qua bunq; chưa kiểm chứng sở hữu) | Chuyến đi, bạn cùng phòng, cặp đôi | • Chia hóa đơn<br>• Dùng offline<br>• Nhiều tiền tệ | Listing: "100% miễn phí, không quảng cáo, không giới hạn", hơn 17 triệu người dùng (theo listing); Google Play Mỹ 4,6 sao; nút xuất CSV/PDF trong app đã bỏ theo trả lời của nhà phát triển. | ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US)) |
| Splid | N/A | N/A (nhà phát triển Nico Jersch) | Kỳ nghỉ, nhà chung, cặp đôi | • Chi tiêu nhóm<br>• Offline<br>• Xuất PDF/Excel | Không cần đăng ký, online hoặc offline, hơn 150 tiền tệ; Google Play 4,9 sao (88,4 nghìn). Excel xuất cần mua trong app. | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| Settle Up | N/A | N/A (Step Up Labs; chưa kiểm chứng nơi đặt trụ sở) | Du lịch, bạn cùng nhà, cặp đôi, người tổ chức sự kiện | • Chia theo trọng số<br>• Nhiều người cùng trả một khoản<br>• Chi từ hóa đơn dài | Android, iOS, web; offline; không cần mọi thành viên tải app; chia sẻ bằng link hoặc QR; quyền chỉ xem; Google Play 4,8 sao (51,3 nghìn), App Store Mỹ 4,8 (1,8 nghìn). | ([nguồn 1](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US), [nguồn 2](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)) |
| Splitkaro | N/A | Ấn Độ (Splitkaro Private Limited) | Bạn cùng phòng, chuyến đi, cặp đôi, văn phòng | • Chia theo món<br>• Nhập bill từ SMS, UPI, Swiggy, Zomato...<br>• Pool tiền trước chuyến đi | Android, iOS, web; free không giới hạn khoản chi, Premium tùy chọn; nhập số dư từ Splitwise; đăng nhập bằng số điện thoại (theo review); Google Play 4,4 (9,41 nghìn), App Store Ấn Độ 4,7 (3,8 nghìn). | ([nguồn 1](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US), [nguồn 2](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) |
| Splitser | N/A | Hà Lan theo suy luận (Splitser B.V., iDEAL, Bancontact; chưa kiểm chứng) | Nhóm bạn, gia đình, đội thể thao, sinh viên | • Chia chi phí chuyến đi<br>• Tất toán qua iDEAL/Bancontact<br>• Chi định kỳ | Cần tài khoản; mọi thành viên thêm/sửa/xóa khoản; offline; Google Play 4,7 (5,82 nghìn), hơn 1 triệu lượt tải; website nói 4 triệu người dùng (chưa kiểm chứng). | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |
| Kittysplit | N/A | Đức theo hình thức công ty (Kittysplit UG; chưa kiểm chứng) | Du lịch, đám cưới, cặp đôi, nhà chung | • Chia chuyến đi<br>• Chia theo trọng số<br>• Lịch sử thay đổi | Dùng bằng link, không cần app hoặc tài khoản; web, Android, iOS; free cơ bản, Super Kitty trả theo sự kiện; Google Play 5,0 (645), App Store Mỹ 5,0 (121). | ([nguồn 1](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US), [nguồn 2](https://apps.apple.com/us/app/kittysplit-split-group-costs/id6742316700)) |
| Splittr | N/A | N/A (RWichmann GmbH; chưa kiểm chứng nơi đặt trụ sở) | Du lịch, bạn cùng phòng | • Chia chuyến đi<br>• Chia theo $, %, trọng số<br>• Báo cáo từng người | Chỉ iPhone; không cần đăng ký; offline; xuất PDF/CSV; App Store Mỹ 4,8 (623). | ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) |
| Spliit | N/A | N/A | Nhóm bạn, người thích mã nguồn mở | • Chia chi phí nhóm<br>• Không tài khoản | Web (PWA) và app iPhone; mã nguồn mở MIT, khoảng 3,1 nghìn sao GitHub (đã kiểm 18/12/2026); không quảng cáo. Không có review cửa hàng. | ([nguồn 1](https://spliit.app), [nguồn 2](https://github.com/spliit-app/spliit)) |
| SplitPro | N/A | N/A | Người muốn tự lưu trữ | • Chia chi phí nhóm<br>• Tự host | Mã nguồn mở MIT, khoảng 1,5 nghìn sao GitHub; Product Hunt 4,0 (2 đánh giá). Không có review cửa hàng. | ([nguồn](https://github.com/oss-apps/split-pro)) |
| PartyTab | N/A | N/A | Nhóm đi chơi, bữa ăn | • Chia hóa đơn qua link<br>• Quét hóa đơn (Pro) | Web, free; Pro có quét hóa đơn (theo website, chưa kiểm chứng); không thấy trang cửa hàng hay review. | ([nguồn](https://partytab.app)) |
| Chia Tiền Nhóm - Trip & Fun (VN, optional) | N/A | N/A (VinKaTech Software; chưa rõ địa điểm) | Nhóm đi chơi, du lịch ở Việt Nam | • Ghi chi tiêu chuyến đi<br>• Xuất báo cáo | iOS và Android, tiếng Việt và tiếng Anh, miễn phí; bản cập nhật 28/10/2026 ghi thêm AI nhận diện bill và nhiều tiền tệ (theo listing). | ([nguồn 1](https://apps.apple.com/vn/app/id1665079610), [nguồn 2](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)) |

## 2. Features

N/A nghĩa là nguồn đã mở không nói. Đa số ô từ listing, chưa dùng thử. Spliit, SplitPro, PartyTab: tôi chỉ đọc mô tả ngắn, nên nhiều ô là N/A.

| Feature | Splitwise | Tricount | Splid | Settle Up | Splitkaro | Splitser | Kittysplit | Splittr | Spliit | SplitPro | PartyTab | Chia Tiền Nhóm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ghi chi tiêu nhóm và tự chia | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Chia không đều (%, phần, số tiền) | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) | Yes: trọng số ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | Yes ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) | N/A | N/A | N/A | N/A |
| Chia theo từng món | Partial: Pro quét và tách hóa đơn ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)); review: khó chia hóa đơn cho nhiều người (splitwise-googleplay-us#R008) | N/A | N/A | Partial: "thêm món từ hóa đơn dài" ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) | Yes: gán từng món cho người đã dùng ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) | N/A | N/A | N/A | N/A | N/A | Partial: Pro quét hóa đơn (chưa kiểm chứng) | Partial: "AI nhận diện bill" theo cập nhật, chưa kiểm chứng |
| Rút gọn nợ, ít lần chuyển nhất | Yes | N/A | Yes ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) | Yes ([nguồn](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) | N/A | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | Yes ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) | N/A | N/A | N/A | Partial |
| Không cần tài khoản | N/A | Partial: listing VN nói "không đăng ký", review nói đăng nhập lỗi | Yes ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) | Partial: người khác xem qua link không cần app ([nguồn](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)) | No: đăng nhập bằng số điện thoại (splitkaro-googleplay#R016) | No ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | Yes ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) | Yes ([nguồn](https://spliit.app)) | N/A | N/A | N/A (có đăng nhập; 2 review GP nói không vào được) |
| Riêng tư theo từng người | N/A (1 review: mỗi người thấy số nợ khác nhau, splitwise-trustpilot#R028) | N/A | N/A (1 review xin quyền chỉ xem: splid-googleplay-us#R062) | Partial: quyền chỉ xem, không phải ẩn số người khác ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) | N/A | N/A | Partial: Super Kitty có quyền chỉ xem ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | N/A | N/A | N/A | N/A | N/A |
| Sửa, xóa, lịch sử thay đổi | Yes: lịch sử sửa, khôi phục ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) | N/A | Partial: không có lịch sử (splid-appstore#R009) | Partial: thông báo thay đổi, lịch sử ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) | Partial: review nói chưa có audit trail (splitkaro-googleplay#R003) | Partial: ai cũng sửa; tất toán xong không sửa được (splitser-googleplay#R012) | Yes: "xem lịch sử mọi thay đổi" ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | N/A | N/A | N/A | N/A | N/A |
| Dùng offline | Yes | Yes | Yes | Yes | N/A | Yes ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) | N/A | Yes | N/A | N/A | N/A | N/A |
| Dùng trên web | Yes | No theo một review (chưa kiểm chứng) | N/A | Yes | Yes ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) | Partial: một review nói có bản trình duyệt (splitser-googleplay#R017) | Yes | No (chỉ iPhone) | Yes | Yes (tự host) | Yes | N/A |
| Xuất báo cáo | Yes: CSV | Partial: nhà phát triển nói nút xuất trong app đã bỏ, gửi qua email theo yêu cầu (tricount-googleplay-us#R001) | Yes: PDF, Excel là mua thêm | Yes: CSV; Excel là Premium | Yes: PDF là Premium | Partial: PDF; không có CSV (splitser-googleplay#R011, #R012) | Yes: bảng tính | Yes: PDF, CSV | N/A | N/A | N/A | Yes: Excel, PDF |
| Nhiều tiền tệ | Yes | Yes | Yes | Yes | N/A | Yes (hơn 150) | Yes (Super Kitty) | Yes | N/A | N/A | N/A | Yes theo cập nhật 10/2026 |
| Chuyển tiền trong app | Partial: Venmo, PayPal chỉ ở Mỹ, Paytm ở Ấn Độ | Partial: chỉ NL, DE, FR, BE (tricount-googleplay-us#R006) | N/A | N/A | Partial: link UPI ([nguồn](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) | Yes: iDEAL, Bancontact (chỉ một số nước EU, splitser-googleplay#R013) | N/A | Partial: link PayPal | N/A | N/A | N/A | N/A |
| Tiếng Việt | No | No | No | N/A | N/A | N/A | N/A | N/A (chỉ EN và DE) | N/A | N/A | N/A | Yes |

## 3. Pricing

| Competitor | Pricing model | Packages and price | Free plan / trial | Source (date checked) |
|---|---|---|---|---|
| Splitwise | Freemium, Pro thuê bao | Giá chính thức: N/A. Một review ghi Pro tăng từ 3 USD lên 5 USD mỗi tháng (review Google Play Mỹ ngày 24/02/2024 hiện trên trang chính, không nằm trong mẫu 40; chưa kiểm chứng) | Free giới hạn khoản nhập mỗi ngày; review 11/2026 ghi 3, 4 hoặc 5 khoản mỗi ngày (mâu thuẫn); bình luận của hãng: 4 khoản mỗi ngày (splitwise-googleplay-us#R035) | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) (18/12/2026) |
| Tricount | Miễn phí | N/A | Miễn phí, "không quảng cáo, không giới hạn" theo listing | ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US)) (18/12/2026) |
| Splid | Miễn phí, mua trong app | Splid Plus 3,99 GBP, 2 Groups 2,99 GBP (App Store UK); giá Mỹ: N/A | Miễn phí cơ bản; 1 review nói chỉ 2 danh sách rồi phải trả (splid-googleplay-us#R010) | ([nguồn](https://apps.apple.com/gb/app/splid-split-group-bills/id991473495)) (18/12/2026) |
| Settle Up | Freemium, Premium trả một lần cho cả nhóm | Giá: N/A (một kết quả tìm kiếm ghi Group Premium 39,99 USD và Lifetime 149,99 USD, chưa mở trang xác nhận: chưa kiểm chứng). Review App Store: "trả một lần cho nhóm, dùng được cho chuyến sau" | Free có quảng cáo; xuất và giao dịch không giới hạn (settleup-appstore#R002) | ([nguồn 1](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US), [nguồn 2](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)) (18/12/2026) |
| Splitkaro | Freemium, Premium tháng hoặc năm | Giá: N/A. Free: "không giới hạn khoản chi" theo listing; một review nói giới hạn quét hóa đơn 3 mỗi tháng (phản hồi của hãng, splitkaro-googleplay#R012) | Free; quét hóa đơn, nhập UPI, lấy đơn là có giới hạn, Premium bỏ giới hạn | ([nguồn 1](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US), [nguồn 2](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) (18/12/2026) |
| Splitser | Free, mua trong app | Giá: N/A. Phản hồi hãng: gỡ quảng cáo bằng một khoản mua nhỏ (splitser-googleplay#R013) | Free, giao dịch không giới hạn (review R005) | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) (18/12/2026) |
| Kittysplit | Free cơ bản, Super Kitty trả một lần theo sự kiện | Super Kitty 2,99 USD (đã kiểm ở bản v3 list, chưa mở lại) | "Luôn miễn phí cho sự kiện cơ bản" | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) (18/12/2026) |
| Splittr | Free, mua trong app, Premium | Lifetime 10,99 USD (từ list v3, chưa mở lại); có quảng cáo (splittr-appstore#R003) | Free có quảng cáo | ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) (18/12/2026) |
| Spliit | Miễn phí, mã nguồn mở | N/A | Miễn phí, không quảng cáo | ([nguồn](https://spliit.app)) (18/12/2026) |
| SplitPro | Miễn phí, mã nguồn mở, tự host | N/A | Miễn phí | ([nguồn](https://github.com/oss-apps/split-pro)) (18/12/2026) |
| PartyTab | Free, Pro | Giá Pro: N/A | Free | ([nguồn](https://partytab.app)) (18/12/2026) |
| Chia Tiền Nhóm | Miễn phí | N/A | Miễn phí | ([nguồn](https://apps.apple.com/vn/app/id1665079610)) (18/12/2026) |

## 4a. Review sources

"Chosen": Main là nguồn có nhiều review nhất, Second là nguồn thứ hai (quy tắc skill). Nguồn "đã đọc bổ sung" được đọc và mã hóa nhưng báo cáo riêng. Mọi con số "tổng" lấy từ trang công khai ngày 18/12/2026.

| Competitor | Platform | Total reviews | Review text readable? | Số review lấy được | Chosen | Reason |
|---|---|---|---|---|---|---|
| Splitwise | Google Play Mỹ | 195 nghìn | Có | 40 (Newest, danh sách hết) | Main | Nhiều review nhất |
| Splitwise | App Store | khoảng 30 nghìn rating (Mỹ, từ list v3) | Chỉ 10 hiện (bản VN) | 0 (Mỹ chưa đọc); 10 bản VN ở v2 | Second | Chưa đọc bản Mỹ vì trang công khai chỉ hiện vài review |
| Splitwise | Google Play VN | khoảng 194 nghìn | Có | 11 (v2, thứ tự liên quan) | đã đọc bổ sung | Bản VN |
| Splitwise | Trustpilot | 73 | Có | 60 (tiếng Anh, v2) | đã đọc bổ sung | Báo cáo riêng |
| Splitwise | G2, Capterra | N/A (không truy cập được) | Không | 0 | No | HTTP 403 và Security Check, không vượt qua (v2) |
| Tricount | Google Play Mỹ | 197 nghìn | Có | 23 (sắp xếp nhầm "Rating", extras) | Main | Nhiều review nhất; mẫu không đại diện |
| Tricount | Google Play VN | khoảng 197 nghìn | Có | 35 (v2, mới nhất, hết ở 02/2019) | đã đọc bổ sung | Bản VN |
| Tricount | App Store VN | 765 rating | Chỉ 10 hiện | 10 (v2) | Second | Nguồn thứ hai |
| Tricount | Trustpilot | 47 | Có | 17 (tiếng Anh, v2), 30 chưa đọc | đã đọc bổ sung | Công ty mời review |
| Splid | Google Play Mỹ | 88,4 nghìn | Có | 62 (60 Newest + 2 extras) | Main | Nhiều review nhất |
| Splid | App Store UK | 2,8 nghìn rating | Có | 10 (v2) | Second | Nguồn thứ hai |
| Splid | Google Play VN | khoảng 88 nghìn | Có | 11 (v2) | đã đọc bổ sung | Bản VN |
| Splid | App Store VN | 178 rating | Có | 10 (v2) | đã đọc bổ sung | Bản VN |
| Splid | Trustpilot | N/A | N/A | 0 | No | HTTP 404 (v2) |
| Settle Up | Google Play Mỹ | 51,3 nghìn | Có | 20 (Newest, danh sách hết) | Main | Nhiều review nhất |
| Settle Up | App Store Mỹ | 1,8 nghìn rating | Chỉ 4 hiện | 4 | Second | Nguồn thứ hai |
| Settle Up | Trustpilot | N/A | N/A | 0 | No | settleup.app HTTP 404 (chưa thử tên miền khác settleup.io) |
| Splitkaro | Google Play Mỹ | 9,41 nghìn | Có | 20 (thứ tự liên quan, danh sách hết) | Main | Nhiều review nhất |
| Splitkaro | App Store Ấn Độ | 3,8 nghìn rating | Chỉ 4 hiện | 4 | Second | Nguồn thứ hai; ngoài thị trường Việt Nam, ghi nhãn |
| Splitkaro | App Store Mỹ | 63 rating | Chưa mở | 0 | No | Ít rating, chưa đọc |
| Splitkaro | Trustpilot | N/A | N/A | 0 | No | splitkaro.com HTTP 404 |
| Splitser | Google Play Mỹ | 5,82 nghìn | Có | 20 (thứ tự liên quan, hết danh sách) | Main | Nhiều review nhất |
| Splitser | App Store | N/A (listing tồn tại, chưa mở trang) | Chưa mở | 0 | No | Chưa thử |
| Splitser | Trustpilot | N/A | N/A | 0 | No | splitser.com HTTP 404 |
| Kittysplit | Google Play Mỹ | 645 | Có | 20 (thứ tự liên quan, hết danh sách) | Main | Nhiều review nhất |
| Kittysplit | App Store Mỹ | 121 rating | Chỉ 4 hiện | 4 | Second | Nguồn thứ hai |
| Kittysplit | Trustpilot | N/A | N/A | 0 | No | HTTP 404 |
| Splittr | App Store Mỹ | 623 rating | Chỉ 4 hiện | 4 | Main | Nhiều rating nhất |
| Splittr | Google Play | N/A | Chưa kiểm tra | 0 | No | Có thông tin chưa kiểm chứng rằng app Android đã ngừng cập nhật |
| Spliit | App Store, Google Play | N/A | N/A | 0 | No | Không tìm thấy review cửa hàng; chỉ có GitHub stars (3,1 nghìn, không phải review) |
| SplitPro | Store, Trustpilot | N/A | N/A | 0 | No | Không có; Product Hunt 4,0 (2 đánh giá, dưới ngưỡng 20) |
| PartyTab | Store, Trustpilot | N/A | N/A | 0 | No | Không tìm thấy trang cửa hàng |
| Chia Tiền Nhóm | App Store VN | 469 rating | Chỉ 10 hiện | 10 (v2) | Main | Nhiều rating nhất |
| Chia Tiền Nhóm | Google Play VN | 121 | Có | 35 (v2, thứ tự liên quan) | Second | Nguồn thứ hai |
| Chia Tiền Nhóm | Trustpilot | N/A | N/A | 0 | No | Không có trang (v2) |

Chưa thử cho 7 app mới: G2, Capterra, Gartner, TrustRadius (consumer app; G2 và Capterra bị chặn ở lần thử trước với Splitwise).

Tổng review đã đọc: 440 = 219 (v1, v2) + 221 (v3: Settle Up GP 20 và AS 4, Splitkaro GP 20 và AS IN 4, Kittysplit GP 20 và AS 4, Splitser GP 20, Splittr AS 4, Splitwise GP Mỹ 40, Tricount GP Mỹ 23, Splid GP Mỹ 62).

## 4b. Customer reviews: summary

Ngưỡng "lặp lại" là 5 review core cùng nguồn. Nguồn `relevance`, `low`, `high` không phải core.

| Competitor | Platform | Rating (total, sampled) | Recurring praise | Recurring complaints | Source |
|---|---|---|---|---|---|
| Splitwise | Google Play Mỹ | 3,9 (195 nghìn, lấy 40, 14/11 đến 17/12/2026) | • Tính năng chia, tất toán dễ: 5/40 | • Giới hạn số khoản mỗi ngày, quảng cáo, ép nâng Pro: 16/40<br>• Lỗi (số sai, không cập nhật, mất tiến trình): 10/40<br>• Nói sẽ chuyển sang app khác: 6/40 | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Splitwise | Trustpilot | 2.0 (73, lấy 60, v2) | • Chuyến đi nhóm 6/60 | • Giá, giới hạn: 40/60<br>• Chuyển app: 19/60 | ([nguồn](https://www.trustpilot.com/review/splitwise.com)) |
| Tricount | Google Play Mỹ | 4,6 (197 nghìn, lấy 23, không đại diện) | Không tính (extras) | Không tính. Xuất CSV bị bỏ: 3/23 nhắc (R001, R002, R021); nhiều người trả một khoản: 2/23 (R004, R023) | ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US)) |
| Tricount | Google Play VN, Trustpilot, App Store VN | (v2) | Dễ dùng 5/35 GP, 7/17 TP | Lỗi ổn định 6/35 GP; số dư sai 3/17 TP | ([nguồn](https://www.trustpilot.com/review/tricount.com)) |
| Splid | Google Play Mỹ | 4,9 (88,4 nghìn, lấy 60 core, 23/11 đến 17/12/2026) | • Dễ dùng, đơn giản: 20/60<br>• Hợp chuyến đi, kỳ nghỉ, nhà chung: 11/60<br>• Miễn phí, không quảng cáo: 7/60 | Chưa đạt ngưỡng. Ai cũng sửa khoản của người khác 1/60 | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| Splid | Google Play VN, App Store VN và UK | (v2) | Dễ dùng 6/10 AS VN | Chưa đạt ngưỡng | ([nguồn](https://apps.apple.com/vn/app/splid-split-group-bills/id991473495?see-all=reviews)) |
| Settle Up | Google Play Mỹ | 4,8 (51,3 nghìn, lấy 20, 09/09 đến 14/12/2026) | • Hợp chuyến đi, du lịch, nhóm: 5/20 | Chưa đạt ngưỡng. Lỗi nhóm tự mở, mất nhóm: 3/20 (R005, R008, R011 quảng cáo) | ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) |
| Settle Up | App Store Mỹ | 4,8 (1,8 nghìn, lấy 4) | Chưa đạt ngưỡng | Chưa đạt ngưỡng | ([nguồn](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)) |
| Splitkaro | Google Play Mỹ | 4,4 (9,41 nghìn, lấy 20, `relevance`) | Không tính core. Nhập bill từ app giao đồ ăn: 3/20; chuyển từ Splitwise sang: 4/20 | Không tính core. Giá, giới hạn Premium: 4/20; lỗi: 2/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |
| Splitkaro | App Store Ấn Độ | 4,7 (3,8 nghìn, lấy 4) | Chưa đạt ngưỡng | Chưa đạt ngưỡng | ([nguồn](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) |
| Splitser | Google Play Mỹ | 4,7 (5,82 nghìn, lấy 20, `relevance`, 2019 đến 2026) | Không tính core. Free không giới hạn, thay Splitwise: 3/20 | Không tính core. Thiếu tính năng: 7/20; thanh toán trong app và ghi nhận ngoài app: 4/20 | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |
| Kittysplit | Google Play Mỹ | 5,0 (645, lấy 20, `relevance`) | Không tính core. Dễ dùng, giao diện, không ép tài khoản: 7/20 | Chưa đạt ngưỡng. Hiển thị số nợ không cập nhật 1/20; lag 1/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) |
| Kittysplit | App Store Mỹ | 5,0 (121, lấy 4) | Chưa đạt ngưỡng | Chưa đạt ngưỡng | ([nguồn](https://apps.apple.com/us/app/kittysplit-split-group-costs/id6742316700)) |
| Splittr | App Store Mỹ | 4,8 (623, lấy 4) | Chưa đạt ngưỡng | Chưa đạt ngưỡng. Quảng cáo có âm thanh 1/4 | ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804)) |
| Spliit, SplitPro, PartyTab | N/A | N/A | N/A | N/A | N/A |
| Chia Tiền Nhóm | App Store VN, Google Play VN | (v2) | Dễ dùng 4/10 AS | Lỗi truy cập, mất dữ liệu 8/35 GP (`relevance`) | ([nguồn](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)) |

## 4c. Customer reviews: by factor

Số đếm mới từ `grep -c` trên Review-coding-v3 (xem cảnh báo). Mẫu nhỏ và không đại diện; chỉ Splitwise Mỹ và Splid Mỹ đủ gần mẫu core. Cột nào N/A hoặc chưa có mẫu thì ghi N/A. Splitwise và Tricount: số cũ ở v2 được nhắc kèm. Cột Spliit, SplitPro, PartyTab bỏ vì không có review (N/A).

| Factor | Splitwise | Tricount | Splid | Settle Up | Splitkaro | Splitser | Kittysplit | Splittr | Chia Tiền Nhóm |
|---|---|---|---|---|---|---|---|---|---|
| Quality | Tiêu cực.<br>• Lỗi: 10/40 GP Mỹ (số nợ sai, không cập nhật, mất tiến trình quét)<br>"Don't know what this new update has done to my group. It's showing owe balance of only 1 member whereas we have 3 members in total." (splitwise-googleplay-us#R010) | Tiêu cực.<br>• Số dư sai 3/17 TP, 2/10 AS (v2); mất dữ liệu 6/35 GP VN<br>• Extras GP Mỹ: dữ liệu biến mất 2/23 (R002, R019)<br>"My active trip data suddenly vanished from the app" (tricount-googleplay-us#R002) | Tích cực nhẹ.<br>• Nhanh, chạy tốt: 3/60 GP Mỹ<br>"Tricky calculation done in seconds." (splid-googleplay-us#R008) | Tiêu cực nhẹ.<br>• Lỗi nhóm tự mở, mất nhóm: 2/20<br>"Groups disappear without any notification. Data is lost." (settleup-googleplay#R008) | Tiêu cực nhẹ.<br>• Crash, gói không ghi nhận: 2/20 (`relevance`)<br>"app crashes so when you reload it everything is lost" (splitkaro-googleplay#R012) | Tiêu cực nhẹ.<br>• Crash, tự đăng xuất, số dư không tự làm mới: 3/20 (`relevance`)<br>"downloaded the app, tried to log in. app crashes" (splitser-googleplay#R009) | Tích cực nhẹ.<br>• Ổn định: 2/20; lỗi số nợ không cập nhật 1/20; lag 1/20 (`relevance`)<br>"Whenever I delete an expense the owed amount goes up as it should but when I add new expenses it doesn't change at all." (kittysplit-googleplay#R009) | N/A | Tiêu cực: mất dữ liệu, không vào được app 8/35 GP VN (v2) |
| Design | Tiêu cực nhẹ.<br>• Quá phức tạp 1/40; mất tiến trình khi bấm Back ở màn quét 1/40; thông báo spam 1/40<br>"too complex" (splitwise-googleplay-us#R019) | Đan xen: dễ dùng 7/17 TP, 5/35 GP VN (v2); Mỹ extras: nút Share thay Invite gây nhầm 1/23 | Tích cực nhiều nhất.<br>• Dễ dùng, đơn giản: 20/60 GP Mỹ<br>"clean and simple as it should be." (splid-googleplay-us#R054) | Tích cực.<br>• Dễ dùng, dễ chia sẻ 2/20; thêm khoản nhanh nhất 1/4 AS; giao diện hơi cũ 1/4 AS<br>"Settle up by far has the fastest expense adding framework, because you can start by tapping the name of the person who paid." (settleup-appstore#R002) | Đan xen.<br>• Dễ dùng 3/20; phức tạp hơn trước, nút gửi bị che 3/20; bắt buộc đăng nhập số điện thoại 1/20 (`relevance`)<br>"it has become more complicated now to handle the app" (splitkaro-googleplay#R001) | Đan xen.<br>• Mọi người cùng nhập 1/20; không mặc định chia đều, phải chọn nhóm mỗi lần 1/20 (`relevance`)<br>"Expenses does not default to "Split equally", this is my most common option" (splitser-googleplay#R011) | Tích cực nhất nhóm mẫu nhỏ.<br>• Dễ dùng, giao diện, không ép tài khoản: 7/20 GP, 2/4 AS (`relevance`)<br>"nobody needs to create an account!" (kittysplit-googleplay#R018) | Chưa đạt ngưỡng | Dễ dùng 4/10 AS, 5/35 GP VN (v2) |
| Features | Đan xen.<br>• Khó chia hóa đơn nhiều người 1/40; muốn trả một phần 1/40; không chọn hướng tất toán 1/40<br>"Extremely hard to split a receipt across multiple people. one person needs to do everything." (splitwise-googleplay-us#R008) | Thiếu tính năng.<br>• Nhiều người trả một khoản: 2/23 extras; muốn ngày đến hạn, tìm kiếm, thập phân<br>"Currently, the "Paid by" section allows only one user to be selected for an expense." (tricount-googleplay-us#R004) | Tích cực.<br>• Đa tiền tệ, tất toán tiền mặt, báo cáo, gán khoản đúng người hưởng: 9/60<br>• Thiếu ảnh hóa đơn, tìm theo ngày: 2/60<br>"you can assign expenses to exactly who benefited from them" (splid-googleplay-us#R021) | Tích cực.<br>• Trọng số, nhiều tiền tệ 1/4 AS; thiếu số cố định, điều chỉnh khi chia 1/4 AS<br>"Ability to assign adjustments for sharing." (settleup-appstore#R003) | Tích cực nhất ở bill nhập tự động.<br>• Nhập bill từ app giao đồ ăn, quét hóa đơn: 3/20 GP, 1/4 AS (`relevance`)<br>• Thiếu: thu nhập, lưu trữ nhóm, audit trail, tag: 4/20<br>"It's very advance then overrated spiltwise." (splitkaro-googleplay#R003) | Thiếu tính năng nhiều nhất.<br>• Thiếu: chia khoản cho nhiều người trả, ghi nhận đã trả ngoài app, CSV, tổng nợ qua nhiều nhóm: 7/20 (`relevance`)<br>"it's really upsetting that there is no "settle payment" button" (splitser-googleplay#R014) | Tích cực.<br>• Nợ rõ ngay, gộp nợ, đa tiền tệ, ảnh hóa đơn: 6/20<br>• Thiếu chi định kỳ 1/20 (`relevance`)<br>"Nets all money owed to minimize the number of people in the group you have to pay" (kittysplit-googleplay#R008) | Tích cực.<br>• Chia theo trọng số, báo cáo từng người: 2/4 AS<br>"It gives a complete report of each expense by person/couple" (splittr-appstore#R001) | Xem v2 |
| Value for money | Tiêu cực rất rõ.<br>• Giới hạn khoản, quảng cáo, ép Pro: 16/40 GP Mỹ; 40/60 TP (v2)<br>"Only 3 expenses per day on free plan? No thanks." (splitwise-googleplay-us#R023) | Tích cực: miễn phí 1/23 extras; 3/17 TP (v2) | Tích cực nhẹ.<br>• Miễn phí, không quảng cáo: 7/60<br>• Chỉ 2 danh sách rồi phải trả: 1/60<br>"Thank you for being a non greedy splitwise." (splid-googleplay-us#R061) | Đan xen.<br>• Quảng cáo 1/20; premium một lần cho nhóm 1/4 AS<br>"Ads can be removed for a better experience." (settleup-googleplay#R011) | Đan xen.<br>• Giá premium tốt 3/20; giới hạn, gói không hiện 4/20 (`relevance`)<br>"I switched from splitwise as premium version is affordable." (splitkaro-googleplay#R019) | Đan xen.<br>• Free không giới hạn 2/20; quảng cáo Revolut 1/20 (`relevance`)<br>"I also like that the free version allows unlimited transactions" (splitser-googleplay#R005) | Tích cực.<br>• Phí một lần hợp lý 1/20; muốn mua một lần 1/20; không quảng cáo 2/20<br>"Monitisation is really fair and not predatory" (kittysplit-googleplay#R010) | Tiêu cực nhẹ.<br>• Quảng cáo có âm thanh 1/4 | N/A (miễn phí) |
| Integrations | Tiêu cực nhẹ.<br>• Android và iOS khác nhau khi sửa khoản 1/40; thanh toán trong app chậm 7/60 TP (v2) | Tiêu cực.<br>• Xuất CSV/PDF bị bỏ: 3/23 extras<br>"CSV and PDF export is no longer available in the app" (phản hồi của nhà phát triển cho tricount-googleplay-us#R001) | Tích cực nhẹ.<br>• Xuất PDF 1/60 | N/A | Tiêu cực nhẹ.<br>• Lo ngại quyền SMS và đăng nhập app đặt món 1/20 (`relevance`) | Tiêu cực.<br>• Không có CSV, PDF báo lỗi: 2/20; thanh toán chỉ ở EU: 1/20 (`relevance`)<br>"No csv export, would give 5 otherwise." (splitser-googleplay#R011) | Tích cực nhẹ.<br>• Xuất Excel 1/4 AS | N/A | Xuất file lỗi trên iPhone 2/10 AS (v2) |
| Support and docs | Tiêu cực.<br>• 4/60 TP (v2) | Mixed.<br>• Dev sửa trong một ngày 1/23 extras; hỗ trợ chỉ đề xuất CSV 1/23 | N/A | N/A | Tích cực.<br>• Hỗ trợ giải quyết: 1/20 GP, 1/4 AS<br>"the splitkaro team provided extensive support" (splitkaro-googleplay#R003) | N/A | N/A | Tiêu cực nhẹ: dev ít phản hồi 1/4 | Hỗ trợ nhanh 1/35 GP (v2) |
| Trust | Tiêu cực.<br>• Không thông báo thay đổi 7/60 TP (v2) | Tiêu cực.<br>• Mất dữ liệu, thành viên thấy số dư khác nhau: 3/23 extras (R002, R003, R019) | Đan xen.<br>• Ai cũng sửa khoản của người khác 1/60<br>"everyone can edit others payment" (splid-googleplay-us#R029) | Tiêu cực nhẹ.<br>• Nhóm biến mất 1/20 | Tiêu cực nhẹ.<br>• Chưa có audit trail 1/20; lo ngại quyền SMS 1/20 | N/A | Tích cực nhẹ.<br>• Không thu thập nhiều dữ liệu 1/20 | N/A | N/A |
| Fit | Tích cực: chuyến đi nhóm 6/60 TP; 2/40 GP Mỹ (nhà chung, du lịch) | Chuyến đi 3/35 GP VN, 2/17 TP | Tích cực.<br>• Chuyến đi, kỳ nghỉ, ký túc xá: 11/60 | Tích cực.<br>• Chuyến đi, du lịch dài ngày: 5/20 | Tích cực.<br>• Chuyến đi, nhóm đi chơi: 1/20; nhắm thị trường Ấn Độ (app giao đồ ăn, UPI) | Đan xen.<br>• Du lịch, nhóm bạn 2/20; không phù hợp ngoài EU 1/20 | Tích cực.<br>• Chuyến đi, kỳ nghỉ, cặp đôi, sinh viên: 6/20 | Tích cực: chuyến đi nhiều người 2/4 | Nhóm đi chơi 2/10 AS, 2/35 GP |
| Switching | Là nơi người dùng bỏ đi.<br>• Nói sẽ chuyển app: 6/40 GP Mỹ (khuyên Tricount 1/40; dựng app thay bằng AI 1/40); 19/60 TP (v2)<br>"latest version is completely unusable. Please try triucount app instead" (splitwise-googleplay-us#R038) | Là nơi người dùng chuyển đến: 2/17 TP (v2); 1/23 extras | Là nơi người dùng chuyển đến.<br>• Thay Splitwise: 2/60 core (R006, R017), thêm 1 ở extras (R061) | Là nơi người dùng chuyển đến: 1/20 ("better than Splitwise") | Là nơi người dùng chuyển đến.<br>• Rời Splitwise sang Splitkaro: 4/20 `relevance`; 1 review nói chuyển đi vì app phức tạp<br>"I moved on from Splitwise." (splitkaro-googleplay#R009) | Là nơi người dùng chuyển đến: 3/20 (thay Splitwise) `relevance`; 1/20 cân nhắc rời vì thiếu ghi nhận thanh toán | Là nơi người dùng chuyển đến: 1/20 (so với đối thủ giới hạn 4 khoản/ngày) | N/A | N/A |
| Trend | N/A (33 ngày, dưới 6 tháng); TP: giới hạn nhập vẫn là chủ đề chính trong 2026 (v2) | N/A | N/A (25 ngày) | N/A (3 tháng) | N/A | N/A (không đều 2019 đến 2026, `relevance`) | N/A | N/A | N/A |

## 5. Strengths and weaknesses

**Splitwise**
- Mạnh: tính năng sâu nhất (lịch sử sửa, tiền tệ, hóa đơn Pro, web, mục 2).
- Yếu: giới hạn khoản, quảng cáo, ép Pro: 16/40 GP Mỹ và 40/60 TP.
- Yếu: người dùng gọi tên đối thủ khi rời: Tricount, Splid, Splitser, Settle Up, Splitkaro (mục 4c, Switching).

**Tricount**
- Mạnh: miễn phí, dễ dùng (mục 4b).
- Yếu: số dư sai, mất dữ liệu (mục 4c); nút xuất đã bỏ khỏi app (nhà phát triển xác nhận, tricount-googleplay-us#R001).
- Yếu: chỉ một người trả cho mỗi khoản (2/23 extras).

**Splid**
- Mạnh: dễ dùng đạt ngưỡng lặp lại ở hai thị trường (20/60 GP Mỹ, 6/10 AS VN); không cần đăng ký, offline, miễn phí.
- Yếu: ai cũng sửa được khoản của người khác không có lịch sử (1/60 GP Mỹ, 1/10 AS VN); chưa có quyền chỉ xem, ảnh hóa đơn (xin 1/60).

**Settle Up**
- Mạnh: thêm khoản chi nhanh (cách chạm tên người trả, settleup-appstore#R002); trọng số; link xem không cần app.
- Yếu: lỗi nhóm tự mở và mất nhóm (2/20 GP); giao diện bị chê cũ (1/4 AS); quảng cáo ở bản free.

**Splitkaro**
- Mạnh: chia theo món và nhập bill từ app giao đồ ăn (3/20 GP; 1/4 AS); người dùng rời Splitwise sang (4/20, `relevance`).
- Yếu: bắt buộc đăng nhập bằng số điện thoại; lo ngại quyền SMS; giới hạn quét hóa đơn miễn phí; thiếu audit trail; phức tạp hơn theo người dùng cũ.
- Yếu: thiết kế cho thị trường Ấn Độ (UPI, app giao đồ ăn).

**Splitser**
- Mạnh: free không giới hạn khoản (2/20).
- Yếu: thanh toán chỉ ở một số nước EU, không ghi nhận thanh toán ngoài app (4/20), thiếu CSV, tổng nợ qua nhiều nhóm (7/20 thiếu tính năng, `relevance`); cần tài khoản.

**Kittysplit**
- Mạnh: dùng bằng link, không cần tài khoản; dễ dùng (7/20, `relevance`); gộp nợ, có lịch sử thay đổi.
- Yếu: số nợ không cập nhật 1/20, lag 1/20; ít review (645).

**Splittr**
- Mạnh: chia theo $, %, trọng số, báo cáo từng người (2/4 AS).
- Yếu: chỉ iPhone; quảng cáo có âm thanh (1/4); tình trạng Android chưa kiểm tra.

**Spliit, SplitPro, PartyTab**
- Chỉ có thông tin sản phẩm (web, mã nguồn mở, không tài khoản cho Spliit); không có review, nên không có điểm mạnh yếu theo người dùng. Mọi ô review N/A.

**Chia Tiền Nhóm - Trip & Fun (VN, optional)**
- Giữ nguyên kết quả v2: có tiếng Việt, miễn phí, dễ dùng; lỗi truy cập, mất dữ liệu 8/35 GP (`relevance`); xuất file lỗi iPhone 2/10 AS.

## Notes

- **Direct, Group**: theo Competitor-list-v4. **Partial**: có nhưng thiếu một phần hoặc nguồn mâu thuẫn.
- **Recurring**: ít nhất 5 review core cùng nguồn.
- **Core**: mẫu `recent` (Newest xác nhận). **relevance**: thứ tự liên quan hoặc mặc định của trang, không dùng làm core. **low, high**: extras, không đại diện.
- **TP, GP, AS**: Trustpilot, Google Play, App Store.
- **grep -c**: đếm số dòng khớp trên file mã hóa; mỗi review đếm một lần cho mỗi yếu tố, trừ vài trường hợp một review có hai dòng cùng yếu tố (Settle Up AS R002 design, Splitser GP R020 features) — ảnh hưởng không quá 1 ở các ô nhỏ.
