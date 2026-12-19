# Competitor research report

**Type:** Wiki

**Version:** v1

**Status:** Approved

**Written by:** AI

**Depends on:** [(2026-12-18) Competitor-list-v4.md](%282026-12-18%29%20Competitor-list-v4.md), [(2026-12-18) Competitor-evaluation-v3.md](%282026-12-18%29%20Competitor-evaluation-v3.md), [(2026-12-18) Competitor-findings-v4.md](%282026-12-18%29%20Competitor-findings-v4.md), [02-research/assumptions.md](../assumptions.md)

**Created:** 18/12/2026

**Last Updated:** 19/12/2026

---

**Báo cáo:** Competitor research cho project "Chia tiền nhóm đi chơi" (sản phẩm tạm đặt tên Split Palz)
**Ngày:** 18/12/2026 (khoảng thời gian nghiên cứu: đến 18/12/2026)
**Người đọc:** người dùng (chủ project) và mentor
**Phạm vi:** toàn cầu; thị trường Việt Nam là phần optional (Chia Tiền Nhóm - Trip & Fun)

## Mục lục

1. Tổng quan về project và nghiên cứu
2. Competitor list
3. Competitor insights
4. Key findings
5. Assumptions check
6. Next steps
- Phụ lục A. Danh sách đối thủ đầy đủ
- Phụ lục B. So sánh đầy đủ: tổng quan, tính năng, giá, review
- Phụ lục C. Findings, feature list và câu hỏi mở đầy đủ
- Phụ lục D. Nguồn
- Phụ lục E. Thuật ngữ

---

## 1. Tổng quan về project và nghiên cứu

### 1.1 About project

Khi cả nhóm đi chơi, mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ và vé, nhưng hiếm khi ai ghi lại. Đến cuối chuyến, việc tính ai đã trả gì và ai còn nợ ai mất nhiều thời gian và dễ gây bất đồng (theo đề bài, [`01-context/original/brief.md`](../../01-context/original/brief.md)).

Mục tiêu của sản phẩm: ghi chi tiêu ngay khi phát sinh, chia tiền minh bạch, chốt nợ nhanh, và giữ được sự riêng tư của từng người.

Theo bản nháp [`01-context/product-draft.md`](../../01-context/product-draft.md) (giai đoạn draft, sẽ hoàn thiện sau khi có đủ dữ liệu nghiên cứu từ phỏng vấn):
- Người dùng: nhóm bạn bè đi chơi chung vài ngày, khoảng 4–8 người, tuổi 18–35, thường có một người giữ sổ.
- Hình thức: web app chạy trên điện thoại, không cần cài đặt hay tạo tài khoản.
- Job chính: ghi khoản ứng tiền dễ dàng lúc nào tiện cũng được, xem phần của mình mà không lộ phần người khác, để cuối chuyến không phải ngồi nhớ và tính lại.
- Hai tình huống khó đã chọn: riêng tư (xem phần của mình, kể cả với người giữ sổ) và nợ chéo nhiều vòng (A nợ B, B nợ C, C nợ A, app tính để cả nhóm chuyển tiền ít lần nhất).
- Giai đoạn hiện tại: Tuần 2. Đã có bản nháp sản phẩm và competitor research. Chưa có ghi chú phỏng vấn nên chưa có dữ liệu từ người dùng thật (chưa có dữ liệu).

*Nguồn: [`README.md`](../../README.md), [`01-context/original/brief.md`](../../01-context/original/brief.md), [`01-context/product-draft.md`](../../01-context/product-draft.md) (đọc ngày 18/12/2026).*

### 1.2 About research

**Câu hỏi nghiên cứu:** các app chuyên chia tiền nhóm hiện có làm gì, người dùng công khai khen và chê điều gì, và điều đó gợi ý gì cho Split Palz.

#### 1.2.1 Scope and method

Nghiên cứu đi theo ba bước.

1. **Xác định đối thủ.** Liệt kê 20 đối thủ trên toàn cầu: 12 Direct (app chuyên chia tiền nhóm) và 8 Indirect (ví thanh toán, bảng tính và tính năng chia tiền trong ví). Người dùng chọn phân tích sâu toàn bộ nhóm Direct, không giới hạn 5 app. Nhóm Indirect và Google Sheets không phân tích lượt này (xem 1.2.2).
2. **So sánh sản phẩm.** So sánh 12 đối thủ Direct về tổng quan, tính năng, giá, và đọc review công khai ở 3 loại nền tảng: Google Play, App Store, Trustpilot. G2 và Capterra thử với Splitwise nhưng bị chặn (HTTP 403, trang "Security Check"), không vượt qua.
3. **Tổng hợp.** Rút findings (nên giữ, nên tránh, danh sách tính năng, câu hỏi mở) và đối chiếu với 14 giả định trong [`02-research/assumptions.md`](../assumptions.md).

Số liệu của nghiên cứu:
- Đối thủ: 12 phân tích sâu + 8 chỉ liệt kê = 20.
- Review đã đọc: 440 = 219 (lượt đầu, phạm vi Việt Nam) + 221 (lượt mở rộng toàn cầu).
  - 219 = Chia Tiền Nhóm 45 (App Store VN 10 + Google Play VN 35) + Splitwise 81 (App Store VN 10 + Google Play VN 11 + Trustpilot 60) + Tricount 62 (App Store VN 10 + Google Play VN 35 + Trustpilot 17) + Splid 31 (App Store VN 10 + Google Play VN 11 + App Store UK 10).
  - 221 = Settle Up 24 + Splitkaro 24 + Kittysplit 24 + Splitser 20 + Splittr 4 + Splitwise Google Play Mỹ 40 + Tricount Google Play Mỹ 23 + Splid Google Play Mỹ 62.
- Spliit, SplitPro, PartyTab: 0 review (không có review cửa hàng).
- Khoảng thời gian của review: từ 2018 đến 17/12/2026; mẫu "mới nhất" chỉ phủ khoảng 25 đến 33 ngày gần cuối (xem 1.2.2).

#### 1.2.2 Hạn chế

- **Chưa có phỏng vấn.** Mọi nội dung dưới đây là "đánh giá công khai" và gợi ý, không phải bằng chứng từ người dùng. Không có mã S01...
- **Mẫu review nhỏ và lệch.** Chỉ Splid Google Play Mỹ (60 review mới nhất) và Splitwise Google Play Mỹ (40) gần mẫu 60 review của skill. Các nguồn mới khác chỉ có 20 review (Google Play, danh sách hết ở 20) hoặc 4 review (trang App Store công khai không tải thêm). Người đánh giá thường có ý kiến mạnh, nên số đếm chỉ là chỉ báo.
- **Mẫu `relevance`.** Splitkaro, Kittysplit, Splitser (Google Play) theo thứ tự "liên quan", không phải mới nhất. Tricount Google Play Mỹ: sắp xếp nhầm theo "Rating", chỉ dùng làm ví dụ.
- **Thời gian ngắn.** 60 review Splid Mỹ nằm trong 25 ngày, 40 review Splitwise Mỹ trong 33 ngày, nên không đánh giá được xu hướng (Trend: N/A) và một lần cập nhật có thể làm lệch.
- **Không đọc được số sao từng review**, nên không lọc được review 1–2 sao.
- **Số đếm một phần bằng `grep -c`.** `count_themes.py` không chạy lại được ở lượt mở rộng .Số đếm mới (221 review) đếm bằng `grep -c` trên [`Review-coding-v3.md`](%282026-12-18%29%20Review-coding-v3.md); số đếm cũ lấy từ lần chạy script ở lượt đầu. Sai lệch tối đa khoảng 1 ở các ô nhỏ.
- **Tính năng và giá chủ yếu từ listing và website**, chưa ai dùng thử app. Một số giá chưa kiểm chứng.
- **Loại khỏi lượt này:** nhóm ví thanh toán (Venmo, PayPal, Wise, Cash App, MoMo, Ví Ting) và Google Sheets (sẽ nghiên cứu bằng phỏng vấn). Vì vậy A5 chưa kiểm chứng được.
- Chưa thử G2, Capterra, Gartner, TrustRadius cho 7 app mới; Trustpilot không có trang cho các app mới (HTTP 404).
- App Store gợi ý thêm một số app (Banana Split, splyt, WeXpense, Sesterce, Cashinator, Splital, SplitPal) chưa được xác minh và chưa vào danh sách.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (đầu file, 4a), [`(2026-12-18) Competitor-list-v4.md`](%282026-12-18%29%20Competitor-list-v4.md); ngày kiểm tra 18/12/2026.*

### 1.3 Kết quả tóm tắt

Tín hiệu mạnh nhất là phản ứng với giới hạn ghi chi tiêu. Trong 40 review Google Play Mỹ mới nhất của Splitwise (14/11 đến 17/12/2026), 16 review phàn nàn giới hạn, quảng cáo hoặc bị ép nâng Pro (16 ÷ 40 = 40%), và 6 review nói sẽ chuyển sang app khác (6 ÷ 40 = 15%) ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)). Người rời đi gọi tên Tricount, Splid, Splitser, Settle Up, Splitkaro. Vì ít nhất 5 đối thủ khác nói miễn phí không giới hạn số khoản, "miễn phí, không giới hạn, dễ dùng" là điều tối thiểu một app chia tiền phải có, không phải điểm khác biệt.

Vì vậy, nếu sản phẩm cần điểm khác biệt thì phải tìm ở chỗ khác. Ứng viên có bằng chứng nhất là "số cuối đúng và giải thích được vì sao phải trả cho ai" (độ tin cậy Moderate). Riêng tư theo từng người và nợ chéo nhiều vòng, hai tình huống khó đã chọn, gần như không có dữ liệu đối thủ để kết luận, nên cần phỏng vấn. Tất cả là gợi ý từ nghiên cứu công khai ở giai đoạn draft.

*Nguồn: [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (Headline, bảng 1, bảng 4); [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (4b).*

---

## 2. Competitor list

Định nghĩa:
- **Direct**: trùng cả ba mặt: người dùng, job và giải pháp (app chuyên chia tiền nhóm).
- **Indirect**: trùng một phần. *Substitute*: cùng job, giải pháp khác. *Adjacent*: gần kề, như ví có tính năng chia tiền. *Emerging*: mới nổi.
- **Group**: nhóm đối thủ theo loại, không xếp hạng. Các nhóm: Direct (toàn cầu), Direct (thị trường Việt Nam, optional), Substitute, Adjacent, Emerging.

| Competitor | Type | Group | Why selected | Phân tích sâu? |
|---|---|---|---|---|
| Splitwise | Direct | Direct (toàn cầu) | Trùng cả ba mặt; giới hạn nhập mỗi ngày ở bản free, Pro thuê bao; khoảng 194 nghìn đánh giá Google Play | Có |
| Tricount | Direct | Direct (toàn cầu) | Trùng cả ba mặt; miễn phí; khoảng 197 nghìn đánh giá | Có |
| Splid | Direct | Direct (toàn cầu) | Trùng cả ba mặt; không cần đăng ký, offline; khoảng 88 nghìn đánh giá | Có |
| Settle Up | Direct | Direct (toàn cầu) | Trùng cả ba mặt; chia theo trọng số, quyền chỉ xem; 51,3 nghìn đánh giá | Có |
| Splitkaro | Direct | Direct (toàn cầu) | Trùng cả ba mặt; chia theo món, nhập bill từ SMS, UPI; 9,41 nghìn đánh giá | Có |
| Splitser | Direct | Direct (toàn cầu) | Trùng cả ba mặt; thanh toán qua ngân hàng châu Âu; 5,82 nghìn đánh giá | Có |
| Kittysplit | Direct | Direct (toàn cầu) | Trùng cả ba mặt; dùng qua link, không tài khoản; 645 đánh giá | Có |
| Splittr | Direct | Direct (toàn cầu) | Trùng job và giải pháp; chỉ iPhone; 623 đánh giá App Store Mỹ | Có |
| Spliit | Direct | Direct (toàn cầu) | Trùng cả ba mặt; mã nguồn mở, web, không tài khoản; không có review cửa hàng | Có (không có review) |
| SplitPro | Direct | Direct (toàn cầu) | Trùng giải pháp; mã nguồn mở, tự lưu trữ; không có review cửa hàng | Có (không có review) |
| PartyTab | Direct | Direct (toàn cầu) | Trùng cả ba mặt; web, chia hóa đơn qua link; chưa thấy review | Có (không có review) |
| Chia Tiền Nhóm - Trip & Fun | Direct | Direct (thị trường Việt Nam, optional) | Trùng cả ba mặt; có tiếng Việt; Google Play 121 đánh giá | Có |
| Venmo Groups | Substitute | Substitute | Ví thanh toán có chia nhóm (Mỹ, chưa kiểm chứng) | Không |
| PayPal - Split the bill | Substitute | Substitute | Tạo yêu cầu tiền cho từng người | Không |
| Wise - Bill Split | Adjacent | Adjacent | Chia từ một giao dịch đã trả | Không |
| Cash App - Pools | Emerging | Emerging | Góp trước (Mỹ, hiện trạng chưa kiểm chứng) | Không |
| MoMo - Chia tiền | Substitute | Substitute (Việt Nam, optional) | Gửi yêu cầu chia một tổng tiền | Không |
| Quỹ Nhóm MoMo | Substitute | Substitute (Việt Nam, optional) | Góp trước, số dư công khai | Không |
| Ví Ting | Adjacent | Adjacent (Việt Nam, optional) | Ví có "Chia tiền nhóm" | Không |
| Google Sheets (bảng tính chung) | Substitute | Substitute (cách làm thủ công) | Sẽ nghiên cứu qua phỏng vấn | Không |

12 Direct, 8 Indirect, tổng 20 đối thủ. Chi tiết, link và số liệu xác minh nằm ở Phụ lục A.

*Nguồn: [`(2026-12-18) Competitor-list-v4.md`](%282026-12-18%29%20Competitor-list-v4.md) (bảng Direct và Indirect), ngày kiểm tra 18/12/2026.*

---

## 3. Competitor insights

Review là đánh giá công khai, không phải phỏng vấn.

### Insight 1. Mọi app chuyên chia tiền nhóm đều có chức năng ghi khoản và tự chia theo người, nên đây là điều tối thiểu phải có

Cả 12 đối thủ Direct đều cho ghi khoản chi nhóm và tự chia theo người tham gia. Các chức năng khác (chia không đều, tự tính cách chuyển tiền ít lần nhất, không cần tài khoản) chỉ có ở một phần các app.

| What | Competitor | Count | Source |
|---|---|---|---|
| Ghi chi tiêu nhóm và tự chia | 12 Direct | 12/12 Yes | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Chia không đều (phần, %, số tiền) | Splitwise, Tricount, Splid, Settle Up, Splitkaro, Splitser, Kittysplit, Splittr | 8/12 Yes, 4 N/A | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| App tự tính cách chuyển tiền ít lần nhất | Splitwise, Splid, Settle Up, Splitkaro, Kittysplit, Splittr | 6/12 Yes, Chia Tiền Nhóm Partial, 5 N/A | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) |
| Không cần tài khoản | Splid, Kittysplit, Splittr, Spliit | 4/12 Yes, 2 Partial, 2 No | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) |

Quote:
- "Create a group, invite friends, enter expenses, done!" (tricount-trustpilot#R015) ([nguồn](https://www.trustpilot.com/review/tricount.com))
- "I liked how you can change the weighted shares for different expenses." (splittr-appstore#R004) ([nguồn](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804))
- "Nets all money owed to minimize the number of people in the group you have to pay" (kittysplit-googleplay#R008) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US))

**Ý nghĩa:** ghi khoản và chia theo người là thứ người dùng coi là mặc định, nên chỉ làm được bấy nhiêu thì chưa đủ để họ chọn sản phẩm này. Ô tính năng lấy từ listing, chưa dùng thử.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (mục 2), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 4 #1 đến #4, #6).*

### Insight 2. Người dùng khen nhất là dễ dùng, ghi nhanh và không bị ép tài khoản

Vì chức năng ghi khoản và tự chia đã giống nhau ở mọi app, điều người dùng nhắc nhiều nhất khi khen là việc dùng có dễ không.

| What | Competitor | Count | Source |
|---|---|---|---|
| Khen dễ dùng, đơn giản | Splid, Google Play Mỹ | 20/60 | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| Khen dễ dùng | Splid, App Store VN | 6/10 | ([nguồn](https://apps.apple.com/vn/app/splid-split-group-bills/id991473495?see-all=reviews)) |
| Khen dễ dùng | Tricount, Trustpilot | 7/17 | ([nguồn](https://www.trustpilot.com/review/tricount.com)) |
| Khen dễ dùng, giao diện, không ép tài khoản (`relevance`) | Kittysplit, Google Play Mỹ | 7/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) |
| Khen thêm khoản nhanh (chạm tên người trả) | Settle Up, App Store Mỹ | 1/4 | ([nguồn](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)) |

Quote:
- "Settle up by far has the fastest expense adding framework, because you can start by tapping the name of the person who paid." (settleup-appstore#R002) ([nguồn](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985))
- "clean and simple as it should be." (splid-googleplay-us#R054) ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US))
- "nobody needs to create an account!" (kittysplit-googleplay#R018) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US))

**Ý nghĩa:** giữ thao tác ghi khoản đơn giản, ít bước. Review không nêu số bước hay thời gian cụ thể, nên "ghi trong vài giây" chưa có dữ liệu.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (4b, 4c), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 1 #1).*

### Insight 3. Giới hạn số khoản và quảng cáo làm người dùng bỏ app

Ngược với điều được khen, điều bị chê nhiều nhất là giới hạn ghi chi tiêu ở Splitwise.

| What | Competitor | Count | Source |
|---|---|---|---|
| Phàn nàn giới hạn, quảng cáo, ép nâng Pro | Splitwise, Google Play Mỹ | 16/40 | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Phàn nàn giá, giới hạn | Splitwise, Trustpilot | 40/60 | ([nguồn](https://www.trustpilot.com/review/splitwise.com)) |
| Nói sẽ chuyển sang app khác | Splitwise, Google Play Mỹ | 6/40 | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Nói đã chuyển sang app khác | Splitwise, Trustpilot | 19/60 | ([nguồn](https://www.trustpilot.com/review/splitwise.com)) |
| Nói rõ miễn phí không giới hạn khoản | Tricount, Splitkaro, Splitser, Kittysplit, Settle Up | 5/12 đối thủ | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |

Quote:
- "Only 3 expenses per day on free plan? No thanks." (splitwise-googleplay-us#R023) ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US))
- "Zero communication about new daily limit" (splitwise-trustpilot#R038) ([nguồn](https://www.trustpilot.com/review/splitwise.com))
- "Thank you for being a non greedy splitwise." (splid-googleplay-us#R061, extras) ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US))

**Ý nghĩa:** giới hạn chặn đúng hành vi ghi nhiều khoản liền nhau, và người dùng đã có nhiều app miễn phí để chuyển sang. Nên tránh giới hạn, quảng cáo chờ và nhắc nâng cấp khi đang ghi.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (4b, 4c, mục 3), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 1 #2, bảng 2 #1, #2).*

### Insight 4. Số sai và mất dữ liệu làm người dùng mất niềm tin

Sau giá, nhóm phàn nàn thứ hai là app tính sai hoặc làm mất dữ liệu, vì app chia tiền chỉ có giá trị khi số cuối đúng.

| What | Competitor | Count | Source |
|---|---|---|---|
| Số sai hoặc không hiển thị | Splitwise, Google Play Mỹ | 4/40 | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Số dư hoặc kết quả chia sai | Tricount, Trustpilot; App Store VN | 3/17; 2/10 | ([nguồn](https://www.trustpilot.com/review/tricount.com)) |
| Lỗi nhóm tự mở, mất nhóm | Settle Up, Google Play Mỹ | 2/20 | ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) |
| Mất dữ liệu, lag, không tải khoản mới | Tricount, Google Play VN | 6/35 | ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=vi&gl=VN)) |
| Không vào được app, mất dữ liệu (`relevance`) | Chia Tiền Nhóm, Google Play VN | 8/35 | ([nguồn](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)) |

Quote:
- "Don't know what this new update has done to my group. It's showing owe balance of only 1 member whereas we have 3 members in total." (splitwise-googleplay-us#R010) ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US))
- "balances were wrong so I checked it in a spreadsheet and they were wrong" (tricount-trustpilot#R006) ([nguồn](https://www.trustpilot.com/review/tricount.com))
- "Groups disappear without any notification. Data is lost." (settleup-googleplay#R008) ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US))

**Ý nghĩa:** cần số cuối đúng và giải thích được. Kittysplit App Store có một review dùng xuất Excel để giải thích cách gộp nợ (kittysplit-appstore#R002), gợi ý nhu cầu "giải thích được" (suy luận). Các mẫu nhỏ và không đại diện.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (4b, 4c), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 1 #3, #4).*

### Insight 5. Thanh toán trong app phụ thuộc từng nước, còn việc ghi nhận "đã trả" ngoài app bị thiếu

Số đúng chưa đủ; bước cuối là trả tiền, và đây là chỗ các app khác nhau theo quốc gia.

| What | Competitor | Count | Source |
|---|---|---|---|
| Không ghi nhận được thanh toán ngoài app, hoặc ép trả trong app (`relevance`) | Splitser, Google Play Mỹ | 4/20 | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |
| Muốn trả một phần, muốn đổi hướng tất toán | Splitwise, Google Play Mỹ | 2/40 | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| Thanh toán trong app chậm hoặc khó | Splitwise, Trustpilot | 7/60 | ([nguồn](https://www.trustpilot.com/review/splitwise.com)) |
| Thanh toán trong app chỉ ở một số nước | Splitser (iDEAL, Bancontact), Tricount (NL, DE, FR, BE), Splitwise (Mỹ, Ấn Độ) | 3 đối thủ | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |

Quote:
- "it's really upsetting that there is no "settle payment" button" (splitser-googleplay#R014) ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US))
- "this app is really designed for the European market where it was developed, and not for elsewhere" (splitser-googleplay#R013) ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US))
- "cash settling made very easy" (splid-googleplay-us#R020, khen) ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US))

**Ý nghĩa:** không nên đặt thanh toán trong app làm chức năng trung tâm của sản phẩm (suy luận). Ghi nhận "đã trả" bằng tiền mặt hoặc chuyển khoản ngoài app là chức năng người dùng đòi ở hai đối thủ. Phù hợp với bản nháp sản phẩm (không làm thanh toán thật).

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (mục 2, 4c), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 1 #5, bảng 2 #5).*

### Insight 6. Ai được sửa khoản và có phải đăng nhập chưa có cách làm chung, người dùng chê cả hai hướng

Một khoản chi sai hay bị sửa lén là nguồn mất niềm tin tiếp theo, và cách app chia quyền khác nhau.

| What | Competitor | Count | Source |
|---|---|---|---|
| Ai cũng sửa được khoản của người khác, không có lịch sử | Splid Google Play Mỹ; App Store VN; App Store UK | 1/60; 1/10; 1/10 | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| Thiếu audit trail (lịch sử thay đổi) | Splitkaro, Google Play Mỹ (`relevance`) | 1/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |
| Tất toán xong không sửa được | Splitser, Google Play Mỹ (`relevance`) | 1/20 | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |
| Khen không ép tài khoản | Kittysplit, Google Play Mỹ; App Store Mỹ | 2/20; 1/4 | ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) |
| Chê đăng nhập bằng số điện thoại | Splitkaro, Google Play Mỹ (`relevance`) | 1/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |

Quote:
- "everyone can edit others payment, so if you have deceitful friends ... They can cheat you by editing their payments—or even yours." (splid-googleplay-us#R029) ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US))
- "this app does not provide audit trail like splitwise for entries" (splitkaro-googleplay#R003) ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US))
- "Loved kittysplit for years since they don't push for an account" (kittysplit-googleplay#R019) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US))

**Ý nghĩa:** cần quyết định ai được sửa và có ghi lịch sử hay không. Quyền sửa phụ thuộc có một người giữ sổ hay mọi người ngang quyền (A9), điều dữ liệu đối thủ chưa cho biết (suy luận). Về tài khoản, review chạm phần "tài khoản" của A4, chưa chạm phần "phải cài app".

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (4c, mục 2), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 2 #3, #4, bảng 4 #6, #9).*

### Insight 7. Riêng tư theo từng người và chia theo món gần như chưa có dữ liệu

Các insight trên đều có số đếm; hai chủ đề này gần như không có, và đây cũng là hai chỗ gắn với tình huống khó đã chọn.

| What | Competitor | Count | Source |
|---|---|---|---|
| Có tính năng riêng tư theo từng người (ẩn số người khác) | 12 Direct | 0/12 Yes; Settle Up, Kittysplit Partial (chỉ quyền chỉ xem); 10 N/A | ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) |
| Review nhắc riêng tư hoặc quyền chỉ xem | Splid App Store UK; Splitwise Trustpilot; Splid Google Play Mỹ | 3 review rải rác | ([nguồn](https://apps.apple.com/gb/app/splid-split-group-bills/id991473495?see-all=reviews)) |
| Chia theo từng món | Splitkaro Yes; Splitwise Pro, Settle Up, PartyTab, Chia Tiền Nhóm Partial; 7 N/A | 1/12 Yes, 4 Partial | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |
| Splitkaro: nhập món từ đơn đồ ăn (`relevance`) | Splitkaro, Google Play Mỹ | 3/20 | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |

Quote:
- "just show the bills that affect me" (splid-appstore-uk#R002) ([nguồn](https://apps.apple.com/gb/app/splid-split-group-bills/id991473495?see-all=reviews))
- "each person see a different owing and owed" (splitwise-trustpilot#R028) ([nguồn](https://www.trustpilot.com/review/splitwise.com))
- "Extremely hard to split a receipt across multiple people. one person needs to do everything." (splitwise-googleplay-us#R008) ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US))

**Ý nghĩa:** dữ liệu đối thủ yếu không có nghĩa nhu cầu thấp; chỉ là chưa biết. Cần phỏng vấn (A11, A13). Riêng tư (A13) và lịch sử sửa, minh bạch (A8) có thể mâu thuẫn nhau; xem phần 4.1.

*Nguồn: [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md) (mục 2, 4c), [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 3 #1, #2, bảng 4 #7, #12, mục "Mâu thuẫn giữa A8 và A13").*

---

## 4. Key findings

Đây là gợi ý ở giai đoạn draft; phạm vi sẽ chốt sau khi có dữ liệu phỏng vấn.

### 4.1 Nên giữ / làm

| # | Finding | Solve or Keep | Assumption | Confidence | Nguồn |
|---|---|---|---|---|---|
| 1 | Giữ thao tác ghi khoản chi đơn giản, ít bước | Keep | A10 (chỉ phần "ghi nhanh") | Strong | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| 2 | Giữ việc ghi khoản chi không bị giới hạn số lần, không buộc trả phí hay xem quảng cáo giữa chừng | Keep | A10; N2 | Strong | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| 3 | Giải quyết việc số nợ cuối cùng luôn đúng và kiểm tra được | Solve | A7 (chỉ "số sai gây tranh cãi"), A12 | Moderate | ([nguồn](https://www.trustpilot.com/review/tricount.com)) |
| 4 | Giải quyết việc không mất dữ liệu và luôn vào được nhóm | Solve | — | Moderate | ([nguồn](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)) |
| 5 | Giải quyết việc ghi "đã trả" bằng tiền mặt hoặc chuyển khoản ngoài app | Solve | A12 (chỉ "chuyển tiền") | Moderate | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |
| 6 | Giải quyết việc có giao diện tiếng Việt (chỉ khi nhắm thị trường Việt Nam) | Solve | — | Moderate (chỉ trong thị trường Việt Nam) | ([nguồn](https://apps.apple.com/vn/app/tricount-split-settle-bills/id349866256?see-all=reviews)) |

**Mâu thuẫn giữa A8 và A13.** Feature #9 (lịch sử sửa, thông báo khi khoản bị sửa, ứng với A8: minh bạch, ghi ngay) và Feature #12 (riêng tư theo từng người, ứng với A13) đi hai hướng: minh bạch muốn mọi người thấy mọi thay đổi, riêng tư muốn mỗi người chỉ thấy phần của mình. Dữ liệu đối thủ không cho biết app nào cân bằng được cả hai (ô tính năng riêng tư là N/A ở 10/12 đối thủ). Cần hỏi trong phỏng vấn: nhóm nào cần cả hai, ai được thấy gì, và người giữ sổ (A9) có được thấy tất cả không.

### 4.2 Nên tránh / cân nhắc

| # | Finding | Assumption | Confidence | Nguồn |
|---|---|---|---|---|
| 1 | Tránh giới hạn số khoản mỗi ngày, quảng cáo chờ và màn hình nhắc nâng cấp khi đang ghi | A10; N2 | Strong | ([nguồn](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)) |
| 2 | Tránh đổi chính sách mà không báo trước, tránh thông báo đẩy khuyến mãi | — | Moderate | ([nguồn](https://www.trustpilot.com/review/splitwise.com)) |
| 3 | Cân nhắc cho mọi thành viên sửa hoặc xóa khoản mà không có lịch sử hay thông báo; quyền sửa phụ thuộc có một người giữ sổ hay mọi người ngang quyền | A9, A8, A13 | Moderate (6 review, 4 đối thủ) | ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) |
| 4 | Cân nhắc buộc đăng nhập hoặc xin quyền nhạy cảm (số điện thoại, SMS) trước khi vào nhóm | A4 (chỉ phần "tài khoản") | Moderate | ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)) |
| 5 | Cân nhắc đặt thanh toán trong app làm tính năng trung tâm | A12, A5 (chưa kiểm chứng) | Moderate | ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)) |

### 4.3 Danh sách tính năng

| # | Feature | Group | Competitor coverage | Assumption | Confidence |
|---|---|---|---|---|---|
| 1 | Ghi chi tiêu nhóm và tự chia theo người tham gia | Must-have / Keep | 12/12 Yes | A8, A10 (phần "ghi nhanh") | Strong |
| 2 | Chia không đều (phần, % hoặc số tiền) | Must-have / Keep | 8/12 Yes | A11 (chỉ "không chỉ chia đều") | Moderate |
| 3 | Không giới hạn số khoản ghi | Must-have / Keep | 5/12 nói rõ; Splitwise No | A10; N2 | Strong |
| 4 | App tự tính cách chuyển tiền ít lần nhất | Must-have / Keep | 6/12 Yes, 1 Partial | A12, A7 | Moderate |
| 5 | Ghi nhận thanh toán ngoài app (tiền mặt, chuyển khoản) | Opportunity | Splid khen; Splitser Partial; 10 N/A | A12 (chỉ "chuyển tiền") | Moderate |
| 6 | Không cần tài khoản để tham gia | Opportunity | 4/12 Yes, 2 Partial, 2 No | A4 (chỉ "tài khoản") | Moderate |
| 7 | Chia theo từng món | Opportunity | 1/12 Yes, 4 Partial | A11; dữ liệu Weak, không có nghĩa nhu cầu thấp | Weak |
| 8 | Xuất hoặc chia sẻ bảng tổng kết cuối chuyến | Opportunity | 7/12 có | A12, A7 | Weak |
| 9 | Lịch sử sửa/xóa và thông báo khi khoản bị sửa | Opportunity | 2/12 Yes, 4 Partial | A8, A9; đi ngược A13 | Weak |
| 10 | Giao diện tiếng Việt (nếu nhắm Việt Nam) | Opportunity | Chỉ Chia Tiền Nhóm Yes | — | Moderate (VN) |
| 11 | Số cuối đúng và giải thích được vì sao phải trả cho ai | **USP candidate 1** | N/A (không có ô Features); phàn nàn ở Splitwise 4/40, Tricount 5 review, Kittysplit 1/20 | A7 (chỉ "số sai gây tranh cãi"), A12 | Moderate |
| 12 | Riêng tư theo từng người, kể cả với người giữ sổ | Chưa xếp nhóm (cần nghiên cứu) | 0/12 Yes; 10 N/A | A13, A9; đi ngược A8 | N/A |

**USP candidate 1: số cuối đúng và giải thích được.** Điều phải đúng để thành điểm khác biệt: người dùng kiểm tra được vì sao mình trả cho người đó và tin kết quả, trong tình huống nợ chéo nhiều vòng. Chưa xác nhận cho đến khi người dùng kiểm chứng (usability test với nợ chéo).

Chia sẻ kết quả bằng link thay vì file không phải USP, vì Kittysplit, Spliit, Settle Up đã cho xem bằng link không cần app.

### 4.4 Nhóm thị trường Việt Nam (optional): Chia Tiền Nhóm - Trip & Fun

Chia Tiền Nhóm thuộc nhóm thị trường Việt Nam (optional). Dữ liệu từ lượt đầu (45 review: App Store VN 10, Google Play VN 35):
- Có tiếng Việt, miễn phí; cập nhật 28/10/2026 ghi thêm AI nhận diện bill và nhiều tiền tệ (theo listing, chưa kiểm chứng hoạt động) ([nguồn](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)).
- Khen dễ dùng: 4/10 App Store, 5/35 Google Play (`relevance`) ([nguồn](https://apps.apple.com/vn/app/id1665079610)).
- Lỗi truy cập, mất dữ liệu: 8/35 Google Play (`relevance`, không phải mẫu core). Quote: "đang dùng bị lỗi mất hết data rồi" (chiatiennhom-googleplay#R016).
- Xuất file Excel, PDF lỗi trên iPhone: 2/10 App Store (chiatiennhom-appstore#R006, #R008).
- Thiếu tiếng Việt ở Splitwise, Tricount, Splid (ô tính năng); 4 review ở Tricount xin thêm tiếng Việt: 2/10 App Store VN, 2/35 Google Play VN. Quote: "Please add Vietnamese for this app" (tricount-appstore#R001) ([nguồn](https://apps.apple.com/vn/app/tricount-split-settle-bills/id349866256?see-all=reviews)).

**Ý nghĩa:** tiếng Việt là điều kiện cần nếu nhắm thị trường Việt Nam, nhưng đã có đối thủ Việt làm, nên chưa đủ làm điểm khác biệt.

*Nguồn: [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 1, 2, 4, mục "Mâu thuẫn giữa A8 và A13"); [`(2026-12-18) Competitor-evaluation-v2.md`](archive/%282026-12-18%29%20Competitor-evaluation-v2.md) (mục 4a, 4c, dùng lại cho nhóm Việt Nam).*

---

## 5. Assumptions check

Đối chiếu từng giả định trong [`02-research/assumptions.md`](../assumptions.md) với tín hiệu công khai. Competitor research chỉ cho tín hiệu, không chứng minh được điều gì về người dùng. Trạng thái giả định cần source ID phỏng vấn (S01...), hiện chưa có.

### 5.1 Existing assumptions

Verdict: **Supported** (tín hiệu cùng hướng), **Contradicted** (tín hiệu ngược), **Not enough evidence** (không có tín hiệu liên quan).

| ID | Assumption | Verdict | Signal from competitor research | How to confirm |
|---|---|---|---|---|
| A1 | Nhóm chat là cách phổ biến, nhưng tin trôi mất khó cộng lại cuối chuyến | Not enough evidence | Không có tín hiệu | Phỏng vấn: chuyến gần nhất ghi ở đâu, tin nhắn có trôi mất không |
| A2 | Ghi chú / bảng tính của một người: người khác không thấy ngay | Not enough evidence | Chỉ vài review nhắc bảng tính là cách cũ: Splitwise 3/60 Trustpilot ([nguồn](https://www.trustpilot.com/review/splitwise.com)); Kittysplit 1 review "tốt hơn Excel" (kittysplit-googleplay#R003) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)). Không nói người khác có thấy ngay hay không | Phỏng vấn, gồm cả Google Sheets bạn sẽ làm sau |
| A3 | Nhớ trong đầu chỉ ổn với chuyến nhỏ (chưa rõ "nhỏ" là mấy người) | Not enough evidence | Không có tín hiệu | Phỏng vấn: chuyến bao nhiêu người thì nhớ trong đầu không đủ |
| A4 | App chia chi tiêu có sẵn khó được cả nhóm dùng vì phải cài và tạo tài khoản | Not enough evidence | Chỉ có tín hiệu về phần "tài khoản": Kittysplit được khen không ép tài khoản 2/20 Google Play, 1/4 App Store ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)); Splitkaro bị chê đăng nhập số điện thoại 1/20 ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)); Chia Tiền Nhóm không đăng nhập được 2/35 ([nguồn](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)). Không có tín hiệu về "phải cài app" và về việc người dùng đã thử rồi bỏ | Heuristic evaluation (mở app qua link, không cài) rồi hỏi trong phỏng vấn người dùng đã từng thử |
| A5 | App ngân hàng / ví điện tử ít hỗ trợ ghi khoản chi trong chuyến | Not enough evidence | Không có tín hiệu: nhóm ví bị loại khỏi lượt này | Mở lại nhóm Substitute/Adjacent hoặc hỏi trong phỏng vấn |
| A6 | Mỗi người đều có lúc ứng tiền, nhưng hiếm khi ai ghi lại | Not enough evidence | Không có tín hiệu trực tiếp; một review nói giới hạn mỗi ngày gây khó khi ghi bù sau chuyến (splitwise-trustpilot#R025) | Diary study hoặc quan sát một chuyến; hoặc hỏi trong phỏng vấn |
| A7 | Tính tiền cuối chuyến mất nhiều thời gian và dễ gây bất đồng | Not enough evidence | Chỉ tín hiệu gián tiếp: app làm số sai gây tranh cãi (Tricount 3/17 Trustpilot, Splitwise 4/40) ([nguồn](https://www.trustpilot.com/review/tricount.com)). Đó là lỗi của app, không phải cách tính thủ công; không có tín hiệu về thời gian | Phỏng vấn: lần gần nhất tính cuối chuyến mất bao lâu, có cãi không |
| A8 | Ghi chi tiêu ngay khi phát sinh giúp chốt nợ nhanh và giữ không khí chuyến đi | Not enough evidence | Không có tín hiệu; gián tiếp: giới hạn mỗi ngày làm ghi dở (Splitwise 16/40). Mâu thuẫn với A13 (xem 4.1) | Phỏng vấn; diary study |
| A9 | Thường có một "người giữ sổ" đứng ra ghi và chốt | Not enough evidence | Hai review trái hướng: một người làm admin bị nhóm nghi ngờ khi số khác nhau (tricount-googleplay-us#R003); một review khen "không ai phải làm trưởng" (tricount-googleplay-us#R017) ([nguồn](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US)). Hai review là giai thoại | Phỏng vấn: ai ghi, ai chốt, kiểm tra sớm vì quyết định hình thức giải pháp |
| A10 | Người ứng tiền cần ghi trong vài giây, kể cả lúc khuya hoặc đang di chuyển | Supported | Chỉ phần "ghi nhanh": Splid dễ dùng 20/60 ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)); Settle Up khen thêm khoản nhanh nhất (settleup-appstore#R002) ([nguồn](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)); Splitser: một review muốn vào và ra thật nhanh (splitser-googleplay#R011). Không có tín hiệu về "vài giây", "lúc khuya", "đang di chuyển", offline | Phỏng vấn; heuristic evaluation chế độ máy bay |
| A11 | Nhóm cần chia theo món, không chỉ chia đều | Not enough evidence | Dữ liệu yếu: chỉ Splitkaro làm rõ (1/12 Yes); Splitkaro 3/20 khen nhập món từ đơn đồ ăn (`relevance`); Splitwise 1/40 khó chia hóa đơn ([nguồn](https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US)). Yếu không có nghĩa nhu cầu thấp | Phỏng vấn: bữa ăn gọi món khác nhau có thường xảy ra |
| A12 | Người giữ sổ muốn thấy ai nợ ai và chuyển tiền một lần là xong | Supported | Chỉ phần "thấy ai nợ ai": 6/12 đối thủ có app tự tính cách chuyển tiền ít lần nhất; Kittysplit review "See at a glance who owes what to whom" (kittysplit-googleplay#R005) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)). Không có tín hiệu về "người giữ sổ" hay "một lần là xong" | Usability test nợ chéo; phỏng vấn |
| A13 | Có người không muốn cả nhóm thấy toàn bộ chi tiêu của mình | Not enough evidence | 3 review rải rác (splid-appstore-uk#R002, splitwise-trustpilot#R028, splid-googleplay-us#R062); 0/12 đối thủ có tính năng ẩn số người khác. Mâu thuẫn với A8 (xem 4.1) | Phỏng vấn sâu; heuristic evaluation |
| A14 | Vấn đề giống nhau ở bạn bè, đồng nghiệp và gia đình | Not enough evidence | Dữ liệu không chia theo loại nhóm; vài review nhắc cặp đôi, bạn cùng phòng, đồng nghiệp rải rác | Phỏng vấn ít nhất hai loại nhóm |

### 5.2 New assumptions to verify

Đây là đề xuất, chưa kiểm chứng. Đã đưa vào [`02-research/assumptions.md`](../assumptions.md) với mã A15 đến A19 (N1 là A15, N2 là A16, N3 là A17, N4 là A18, N5 là A19).

| ID | New assumption | Why we think so (signal + nguồn) | How to verify | Method | Priority |
|---|---|---|---|---|---|
| N1 | Nhóm trả nhau bằng tiền mặt hoặc chuyển khoản ngoài app, nên cần ghi "đã trả" mà không đi qua thanh toán trong app | Splitser 4/20 ([nguồn](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)); Splitwise 2/40 | Hỏi: lần gần nhất cả nhóm trả nhau bằng cách nào, có app nào chen vào không | Interview question | Medium |
| N2 | Người dùng sẽ bỏ app khi bị giới hạn ghi chi tiêu và chuyển sang app miễn phí | Splitwise 6/40 Google Play Mỹ; 19/60 Trustpilot ([nguồn](https://www.trustpilot.com/review/splitwise.com)) | Phỏng vấn "switch": đã từng bỏ app nào và vì sao | Interview question | Medium |
| N3 | Người dùng thích trả một lần cho cả nhóm hơn thuê bao | Splid R061 (extras), Kittysplit R010, R011, Settle Up AS R001 (kittysplit-googleplay, settleup-appstore) ([nguồn](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)) | Hỏi mức trả và hình thức trả | Survey | Low |
| N4 | Nhóm muốn kiểm soát ai được sửa hoặc xóa khoản đã ghi (có thể chỉ người ghi hoặc người giữ sổ) | 6 review ở 4 đối thủ chê cả quá mở lẫn khóa quá chặt (splid-googleplay-us#R029, splitkaro-googleplay#R003, splitser-googleplay#R012) ([nguồn](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)) | Hỏi: ai được sửa, có cần xem lịch sử không | Interview question; usability test | High |
| N5 | Người dùng chỉ tin số cuối khi xem được vì sao mình phải trả cho người đó | Tricount 3/17 và Splitwise 4/40 số sai gây nghi ngờ; Kittysplit AS xuất Excel để giải thích (kittysplit-appstore#R002) ([nguồn](https://www.trustpilot.com/review/tricount.com)) | Cho xem kết quả nợ chéo và hỏi người dùng có hiểu và tin không | Usability test | High |

### 5.3 Summary

| Verdict | Số giả định |
|---|---|
| Supported | 2 (A10, A12; chỉ một phần mỗi giả định) |
| Contradicted | 0 |
| Not enough evidence | 12 (A1 đến A9, A11, A13, A14) |
| New (đề xuất) | 5 (N1 đến N5) |
| **Tổng** | 2 + 0 + 12 + 5 = 19 |

Cần kiểm chứng trước trong phỏng vấn (High):
1. **A13 cùng mâu thuẫn với A8** (xem 4.1), vì đây là tình huống khó 1 đã chọn và dữ liệu đối thủ gần như trống.
2. **N4 và A9** (ai được sửa, có người giữ sổ không), vì quyết định hình thức giải pháp và quyền xem.
3. **N5** (số cuối giải thích được), vì là USP candidate duy nhất có bằng chứng.

*Nguồn: [`02-research/assumptions.md`](../assumptions.md) (đọc 18/12/2026); [`(2026-12-18) Competitor-evaluation-v3.md`](%282026-12-18%29%20Competitor-evaluation-v3.md); [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (cột Assumption, bảng 3).*

---

## 6. Next steps

### 6.1 Open questions

| # | Câu hỏi | Method | Effort | Giả định |
|---|---|---|---|---|
| 1 | Người dùng có muốn và chấp nhận riêng tư theo từng người, kể cả với người giữ sổ không? | Deep user interview | Medium | A13, A8, A9 |
| 2 | Các app hiện có xử lý riêng tư và nợ chéo nhiều vòng thế nào trong thực tế? | Heuristic evaluation (Splitwise, Splid, Settle Up, Kittysplit, Spliit) | Low | A13, A12 |
| 3 | Người giữ sổ hiện làm gì (nhóm chat, Google Sheets, ghi tay, app) và vì sao bỏ app chia tiền? | Deep interview, gồm câu hỏi "switch" | Medium | A9, A4, N2 |
| 4 | Nhóm ghi khoản chi lúc phát sinh hay ghi bù sau? | Diary study ngắn hoặc quan sát; thấp: hỏi trong phỏng vấn #3 | Medium–High | A6, A8 |
| 5 | Phần "phải cài app" của A4: app nào dùng qua web hoặc link, người dùng đã thử rồi bỏ chưa? | Heuristic evaluation (Kittysplit, Spliit, Settle Up, PartyTab), rồi hỏi trong phỏng vấn | Low–Medium | A4 |
| 6 | Phần offline, mất sóng của A10 | Deep interview, rồi heuristic evaluation chế độ máy bay | Low–Medium | A10 |
| 7 | Vấn đề có giống nhau ở bạn bè, đồng nghiệp, gia đình không? | Deep interview với ít nhất hai loại nhóm | Medium | A14 |
| 8 | A1, A2, A3: nhóm chat, bảng tính, nhớ trong đầu | Deep interview (kể cả Google Sheets) | Medium | A1, A2, A3 |
| 9 | A5: app ngân hàng, ví có ít hỗ trợ ghi khoản chi không? | Mở lại nhóm Substitute/Adjacent, hoặc hỏi trong phỏng vấn | Low–Medium | A5 |
| 10 | Người dùng sẵn sàng trả bao nhiêu, cho điều gì? | Survey ngắn | Medium | N3 |
| 11 | Chia theo món có thường xảy ra không? | Phỏng vấn (bữa ăn gọi món khác nhau) | Medium | A11 |
| 12 | Mẫu review còn nhỏ, lệch; Spliit, SplitPro, PartyTab không có review; còn app chưa vào danh sách | Review mining mở rộng, chạy lại `count_themes.py`, mở rộng danh sách | Low | — |

### 6.2 How results feed the next activity

- **Hoạt động tiếp theo:** phỏng vấn 2 đến 3 người đã từng đi chơi nhóm (theo brief), dùng skill `user-interview-preparation`.
- **Đầu vào:** các giả định A1 đến A14 (chưa kiểm tra); giả định mới N1 đến N5 (A15 đến A19 trong [`assumptions.md`](../assumptions.md)); câu hỏi 1, 3, 4, 7, 8, 11 ở bảng 6.1; mâu thuẫn A8–A13.
- **Người tham gia:** người đi chơi nhóm 18–35 tuổi, có người từng làm người giữ sổ; nếu muốn kiểm A14, ít nhất hai loại nhóm (bạn bè và đồng nghiệp hoặc gia đình). Người dùng Google Sheets cho A2.
- **Đầu ra:** ghi chú phỏng vấn ẩn danh có source ID (S01...) trong `02-research/interviews/`; khi đó mới cập nhật trạng thái giả định (Đúng/Sai/Chưa đủ dữ liệu kèm source ID) và rút insight.
- **Việc không cần người:** heuristic evaluation (câu hỏi 2, 5, 6) có thể làm trước, nhanh, không cần tuyển người.

*Nguồn: [`(2026-12-18) Competitor-findings-v4.md`](%282026-12-18%29%20Competitor-findings-v4.md) (bảng 3, Notes); [`01-context/original/brief.md`](../../01-context/original/brief.md) (Practice flow, tuần 2).*

---
## Phụ lục A. Danh sách đối thủ đầy đủ

### Competitor list

**Type:** Wiki

**Version:** v4

**Status:** Draft

**Written by:** AI

**Depends on:** (2026-12-18) Competitor-list-v3.md

**Created:** 18/12/2026

**Last Updated:** 18/12/2026

---

**Sản phẩm (1 dòng):** Web app trên điện thoại cho nhóm bạn bè 4–8 người (18–35 tuổi) đi chơi vài ngày; job: ghi khoản ứng tiền dễ, lúc nào cũng được, xem phần của mình mà không lộ phần người khác, cuối chuyến biết chuyển/nhận bao nhiêu (nguồn: `01-context/product-draft.md`, `01-context/original/brief.md`).

**Phạm vi:** toàn cầu, tập trung vào app chuyên chia tiền nhóm. Việt Nam là nhóm thị trường tùy chọn (optional) trong báo cáo.

**v4 khác v3:** theo skill mới, bỏ cột Tier (Deep/Watch) và dùng cột Group, không xếp hạng hay cắt danh sách. Danh sách đối thủ và số liệu xác minh giữ nguyên từ v3 (bảng xác minh đầy đủ với nền tảng, giá, lượng đánh giá, nguồn nằm trong `(2026-12-18) Competitor-list-v3.md`). Mục này thêm: nhóm được người dùng chọn phân tích sâu.

**Nhóm được chọn phân tích sâu (người dùng quyết định 18/12/2026):**
- **Direct (toàn cầu)**: toàn bộ 11 app, không giới hạn 5 app.
- **Direct, thị trường Việt Nam (optional)**: chỉ Chia Tiền Nhóm - Trip & Fun (giữ trong evaluation, findings và report; dùng lại 45 review đã đọc).
- **Không phân tích lượt này:** Substitute, Adjacent, Emerging (ví thanh toán: Venmo, PayPal, Wise, Cash App Pools, MoMo...), và Google Sheets (người dùng sẽ nghiên cứu qua phỏng vấn).

#### Direct competitors

| Competitor | Geographic areas | Group | Why selected | Related aspect |
|---|---|---|---|---|
| **Splitwise**<br>[splitwise.com](https://www.splitwise.com) | Toàn cầu. | Direct (toàn cầu), được chọn | Overlap: user, job, solution. Khác: giới hạn nhập mỗi ngày bản free, Pro thuê bao. Google Play khoảng 194 nghìn đánh giá. | Core feature / Pricing / User reviews |
| **Tricount**<br>[tricount.com](https://www.tricount.com) | Toàn cầu, 37 ngôn ngữ. | Direct (toàn cầu), được chọn | Overlap: user, job, solution. Khác: miễn phí không giới hạn. Google Play khoảng 197 nghìn. | Core feature / User experience |
| **Splid**<br>[splid.app](http://www.splid.app) | Toàn cầu. | Direct (toàn cầu), được chọn | Overlap: user, job, solution. Khác: không cần đăng ký, offline. Google Play khoảng 88 nghìn. | Core feature / User experience |
| **Settle Up**<br>[settleup.app](https://settleup.app) | Toàn cầu. | Direct (toàn cầu), được chọn | Overlap: cả ba mặt. Khác: thêm khoản từ hóa đơn dài, quyền chỉ xem, không cần mọi người tải app, có quảng cáo. Google Play 51,3 nghìn. | Core feature / Business model |
| **Splitkaro**<br>N/A (chưa mở site chính thức; có [App Store IN](https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695)) | Ấn Độ, đã ra mắt Mỹ (theo release notes). | Direct (toàn cầu), được chọn | Overlap: user, job, solution. Khác: chia theo món, nhập khoản từ SMS/UPI, quét hóa đơn. Google Play 9,41 nghìn. | Core feature / Business model |
| **Splitser**<br>[splitser.com](https://www.splitser.com) | Hà Lan, châu Âu. | Direct (toàn cầu), được chọn | Overlap: cả ba mặt. Khác: thanh toán qua ngân hàng châu Âu. Google Play 5,82 nghìn. | Core feature / Channel |
| **Kittysplit**<br>[kittysplit.com](https://kittysplit.com) | Toàn cầu, 8 ngôn ngữ. | Direct (toàn cầu), được chọn | Overlap: cả ba mặt. Khác: dùng qua link, ẩn danh. Google Play 645, App Store US 121. | User experience |
| **Splittr**<br>[App Store](https://apps.apple.com/us/app/splittr-expense-splitting/id588332804) | Toàn cầu. | Direct (toàn cầu), được chọn | Overlap: job, solution. Khác: chỉ iPhone. App Store US 623. | Core feature |
| **Spliit**<br>[spliit.app](https://spliit.app) | Toàn cầu. | Direct (toàn cầu), được chọn | Overlap: cả ba mặt. Khác: mã nguồn mở, web, không tài khoản. GitHub 3,1 nghìn sao; không có review cửa hàng. | Core feature / Business model |
| **SplitPro**<br>[github.com/oss-apps/split-pro](https://github.com/oss-apps/split-pro) | Tự lưu trữ, toàn cầu. | Direct (toàn cầu), được chọn | Overlap: solution. Khác: mã nguồn mở, cần đăng nhập. GitHub khoảng 1,5 nghìn sao. | Business model |
| **PartyTab**<br>[partytab.app](https://partytab.app) | Toàn cầu (web). | Direct (toàn cầu), được chọn | Overlap: cả ba mặt. Khác: web, link chia sẻ, Pro có quét hóa đơn. Chưa thấy review. | User experience |
| **Chia Tiền Nhóm - Trip & Fun**<br>N/A (chỉ [App Store](https://apps.apple.com/vn/app/id1665079610) và [Google Play](https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN)) | Việt Nam. | Direct (thị trường Việt Nam, optional), được chọn | Overlap: cả ba mặt. Khác: thị trường VN, có tiếng Việt. Google Play 121 đánh giá. | Core feature / User reviews |

#### Indirect competitors (không phân tích lượt này)

| Competitor | Geographic areas | Subtype | Group | Why selected | Related aspect |
|---|---|---|---|---|---|
| **Venmo Groups**<br>[venmo.com](https://venmo.com) | Mỹ (chưa kiểm chứng). | Substitute | Substitute, không chọn | Ví thanh toán có chia nhóm. | Channel |
| **PayPal - Split the bill**<br>[paypal.com](https://www.paypal.com/us/cshelp/article/how-do-i-split-a-bill-using-paypal-help279) | Mỹ, Canada. | Substitute | Substitute, không chọn | Tạo yêu cầu tiền cho từng người. | Channel |
| **Wise - Bill Split**<br>[wise.com](https://wise.com/help/articles/3GkUXJQe1vpSH5PZVpx82y/how-do-i-split-a-transaction) | Toàn cầu. | Adjacent | Adjacent, không chọn | Chia từ một giao dịch đã trả. | Channel |
| **Cash App - Pools**<br>[cash.app](https://cash.app/press/cash-app-launches-pools-for-group-payments) | Mỹ (hiện trạng chưa kiểm chứng). | Emerging | Emerging, không chọn | Góp trước. | Channel |
| **MoMo - Chia tiền**<br>[momo.vn](https://www.momo.vn) | Việt Nam. | Substitute | Substitute (thị trường VN, optional), không chọn | Gửi yêu cầu chia một tổng tiền. | Channel |
| **Quỹ Nhóm MoMo**<br>[momo.vn/tai-chinh/quy-nhom](https://www.momo.vn/tai-chinh/quy-nhom) | Việt Nam. | Substitute | Substitute (VN, optional), không chọn | Góp trước, số dư công khai. | Problem solved |
| **Ví Ting**<br>[tingapp.vn](https://tingapp.vn) | Việt Nam. | Adjacent | Adjacent (VN, optional), không chọn | Ví có "Chia tiền nhóm". | Core feature |
| **Google Sheets (bảng tính chung)**<br>Không có link | Toàn cầu. | Substitute | Substitute (cách làm thủ công), không chọn | Người dùng sẽ nghiên cứu qua phỏng vấn sau. | Problem solved |

#### Chưa đưa vào bảng (chưa xác minh)

- Google Pay (trang trợ giúp ghi "Singapore only", trang tôi mở bị 404), Zelle (không thấy tính năng chia bill), Lightsplit (chỉ trong một review Trustpilot), Divy It Up, Splitman, SplitHub, PeerSplit, SplitMyExpenses, SplitPatron, Splital, Cashinator, SaySplit: chưa kiểm chứng.

#### Notes

- **Direct**: trùng cả ba mặt: người dùng, job, giải pháp. **Indirect**: trùng một phần; *Substitute* (cùng job, giải pháp khác), *Adjacent*, *Emerging*.
- **Group**: nhóm để người dùng chọn phân tích sau; không xếp hạng.
- **N/A**: đã tìm nhưng không thấy. **Chưa kiểm chứng**: có thấy nhưng chưa xác nhận.

## Phụ lục B. So sánh đầy đủ: tổng quan, tính năng, giá, review

### Competitor evaluation

**Type:** Wiki

**Version:** v3

**Status:** Draft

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

#### 1. Overview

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

#### 2. Features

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

#### 3. Pricing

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

#### 4a. Review sources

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

#### 4b. Customer reviews: summary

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

#### 4c. Customer reviews: by factor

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

#### 5. Strengths and weaknesses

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

#### Notes

- **Direct, Group**: theo Competitor-list-v4. **Partial**: có nhưng thiếu một phần hoặc nguồn mâu thuẫn.
- **Recurring**: ít nhất 5 review core cùng nguồn.
- **Core**: mẫu `recent` (Newest xác nhận). **relevance**: thứ tự liên quan hoặc mặc định của trang, không dùng làm core. **low, high**: extras, không đại diện.
- **TP, GP, AS**: Trustpilot, Google Play, App Store.
- **grep -c**: đếm số dòng khớp trên file mã hóa; mỗi review đếm một lần cho mỗi yếu tố, trừ vài trường hợp một review có hai dòng cùng yếu tố (Settle Up AS R002 design, Splitser GP R020 features) — ảnh hưởng không quá 1 ở các ô nhỏ.

## Phụ lục C. Findings, feature list và câu hỏi mở đầy đủ

### Competitor findings

**Type:** Wiki

**Version:** v4

**Status:** Draft

**Written by:** AI

**Depends on:** (2026-12-18) Competitor-list-v4.md, (2026-12-18) Competitor-evaluation-v3.md, (2026-12-18) Competitor-findings-v3.md, 02-research/assumptions.md

**Created:** 18/12/2026

**Last Updated:** 18/12/2026

---

**Sản phẩm:** Split Palz (tạm đặt), web app trên điện thoại cho nhóm bạn bè 4–8 người đi chơi, 18–35 tuổi. Core job: ghi khoản ứng tiền dễ lúc nào cũng được, xem phần của mình mà không lộ phần người khác, cuối chuyến biết chuyển/nhận bao nhiêu. Mọi mục dưới đây là gợi ý từ nghiên cứu công khai, không phải bằng chứng từ người dùng.

**v4 khác v3:** thêm cột "Assumption" ở cả bốn bảng để đối chiếu với `02-research/assumptions.md` (A1–A14), thêm mục "Mâu thuẫn giữa A8 và A13", nối Avoid #3 và Feature #9 với A9, ghi rõ Feature #7 (A11), và thêm 5 dòng vào bảng 3. Số liệu, nguồn, quote không đổi so với v3 (không thu thập thêm review). Chia Tiền Nhóm vẫn nằm trong findings.

**Lưu ý về giả định:** findings này không đánh dấu giả định nào là "Đúng" hay "Sai". Theo quy ước project, trạng thái giả định cần source ID phỏng vấn (S01...); dữ liệu đối thủ chỉ là ghi chú bổ sung. Cột Assumption chỉ nói dữ liệu đối thủ chạm tới phần nào của giả định, và phần nào chưa.

**Headline:** Thị trường đã đông (11 app chuyên chia tiền nhóm trên toàn cầu) và người dùng đổi app dễ khi bị chặn ghi chi tiêu: 16/40 review Google Play Mỹ gần đây của Splitwise phàn nàn giới hạn hoặc quảng cáo, 6/40 nói sẽ chuyển, và họ gọi tên Tricount, Splid, Splitser, Settle Up, Splitkaro. Vì vậy "miễn phí, không giới hạn, dễ dùng" là mức vào cửa, không phải điểm khác biệt. Hai tình huống khó của bạn (riêng tư theo từng người, nợ chéo nhiều vòng) gần như không có dữ liệu đối thủ để kết luận.

#### 1. Prioritize / Keep

| # | Theme | Finding | Solve or Keep | Basis | Assumption | Evidence and reasoning | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | Dễ dùng | Giữ thao tác ghi khoản chi đơn giản, ít bước | Keep | User voice | A10. Dữ liệu đối thủ chỉ chạm phần "ghi nhanh"; chưa chạm "vài giây", "lúc khuya hoặc đang di chuyển" (không review nào nói) | • Quan sát: Splid, dễ dùng, đơn giản ở 20/60 review Google Play Mỹ ([nguồn 1](https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US)); 6/10 App Store VN ([nguồn 2](https://apps.apple.com/vn/app/splid-split-group-bills/id991473495?see-all=reviews)). Tricount 7/17 Trustpilot ([nguồn 3](https://www.trustpilot.com/review/tricount.com)). Kittysplit 7/20 Google Play, mẫu `relevance` ([nguồn 4](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)). Settle Up: thêm khoản nhanh bằng cách chạm tên người trả, 1/4 App Store ([nguồn 5](https://apps.apple.com/us/app/settle-up-group-expenses/id737534985)).<br>• Trích dẫn: "Settle up by far has the fastest expense adding framework, because you can start by tapping the name of the person who paid." (settleup-appstore#R002)<br>• Lập luận: Vì nhiều đối thủ được khen chung ở yếu tố này trên nhiều nền tảng và thị trường, và job của bạn là ghi nhanh lúc nào cũng được, nên đây là mức vào cửa. Review không nêu số bước cụ thể. | Strong |
| 2 | Giá và giới hạn | Giữ việc ghi khoản chi không bị giới hạn số lần và không buộc trả phí hay xem quảng cáo giữa chừng | Keep | User voice, Market pattern | A10 (ghi nhiều khoản liền nhau); xem mục Ghi nhận bên dưới. Chưa chạm A4 | • Quan sát: Splitwise, 16/40 review Google Play Mỹ (14/11 đến 17/12/2026) phàn nàn giới hạn, quảng cáo, ép nâng Pro ([nguồn 1](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)); 40/60 Trustpilot ([nguồn 2](https://www.trustpilot.com/review/splitwise.com)). Người rời nói chuyển sang Tricount, Splid, Splitser, Settle Up, Splitkaro (Review-coding-v3, yếu tố Switching). Ít nhất 5 đối thủ khác nói free không giới hạn khoản: Tricount, Splitkaro, Splitser, Kittysplit, Settle Up (listing và review).<br>• Trích dẫn: "Only 3 expenses per day on free plan? No thanks." (splitwise-googleplay-us#R023)<br>• Lập luận: Vì giới hạn chặn đúng hành vi ghi nhiều khoản liền nhau và bị người dùng bỏ đi vì nó, trong khi nhiều đối thủ đã bỏ giới hạn, nên không giới hạn là điều phải giữ, không phải lợi thế riêng. | Strong |
| 3 | Độ chính xác số cuối | Giải quyết việc số nợ cuối cùng luôn đúng và kiểm tra được | Solve | User voice | A7, A12. Dữ liệu chỉ chạm phần "số sai gây tranh cãi"; chưa chạm "mất nhiều thời gian" (không review nào đo thời gian tính) và chưa chạm "chuyển tiền một lần là xong" | • Quan sát: Splitwise, 4/40 review Google Play Mỹ nói số sai hoặc không hiển thị (R004, R010, R012, R021) ([nguồn 1](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US)); Tricount 3/17 Trustpilot, 2/10 App Store (v2) ([nguồn 2](https://www.trustpilot.com/review/tricount.com)); Kittysplit 1/20 số nợ không đổi khi thêm khoản ([nguồn 3](https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US)); Tricount GP Mỹ: thành viên thấy số dư khác nhau 1/23 extras.<br>• Trích dẫn: "Don't know what this new update has done to my group. It's showing owe balance of only 1 member whereas we have 3 members in total." (splitwise-googleplay-us#R010)<br>• Lập luận: Vì sổ chung chỉ có giá trị khi số cuối đúng, và lỗi này lặp ở 4 đối thủ, nên cần số đúng và giải thích được. Đây gắn với tình huống khó nợ chéo nhiều vòng của bạn. Kittysplit App Store: xuất Excel hữu ích khi thành viên không hiểu cách gộp nợ (kittysplit-appstore#R002), gợi ý "giải thích được" là nhu cầu thật (suy luận). | Moderate |
| 4 | Độ ổn định, mất dữ liệu | Giải quyết việc không mất dữ liệu và luôn vào được nhóm | Solve | User voice | — (không giả định nào nói về mất dữ liệu; liên quan gián tiếp A8: ghi ngay chỉ hữu ích nếu dữ liệu còn) | • Quan sát: Tricount, 6/35 Google Play VN (v2) và 2/23 extras Google Play Mỹ (R002, R019). Settle Up, 2/20 Google Play ([nguồn 1](https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US)). Splitwise 10/40 lỗi các loại. Splitser 3/20 (crash, tự đăng xuất; `relevance`). Chia Tiền Nhóm 8/35 Google Play VN (`relevance`).<br>• Trích dẫn: "Groups disappear without any notification. Data is lost." (settleup-googleplay#R008)<br>• Lập luận: Vì lỗi mất dữ liệu lặp lại ở 5 đối thủ khác nhau, và app chia tiền chứa dữ liệu cả chuyến, nên đây là thứ người dùng sẽ trừng phạt. Các mẫu nhỏ và không đại diện. | Moderate |
| 5 | Ghi nhận thanh toán ngoài app, tiền mặt | Giải quyết việc ghi "đã trả" bằng tiền mặt hoặc chuyển khoản ngoài app mà không phải đi qua thanh toán trong app | Solve | User voice | A12. Dữ liệu chỉ chạm phần "chuyển tiền", chưa chạm "người giữ sổ muốn thấy ai nợ ai" | • Quan sát: Splitser, 4/20 review (`relevance`) nói không ghi nhận được thanh toán ngoài app, ép trả trong app hoặc chỉ ở một số nước EU ([nguồn 1](https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US)). Splitwise, 1/40 muốn đổi hướng tất toán (R036), 1/40 muốn trả một phần (R002). Splid, 1/60 khen "cash settling made very easy" (R020).<br>• Trích dẫn: "it's really upsetting that there is no "settle payment" button" (splitser-googleplay#R014)<br>• Lập luận: Vì thanh toán trong app chỉ chạy ở một số nước (Splitser: EU; Tricount: NL, DE, FR, BE; Splitwise: Mỹ, Ấn Độ) và chia tiền nhóm thường kết thúc bằng tiền mặt hoặc chuyển khoản, nên ghi nhận ngoài app là chức năng cần có. | Moderate |
| 6 | Ngôn ngữ (chỉ khi nhắm thị trường Việt Nam) | Giải quyết việc có giao diện tiếng Việt đầy đủ | Solve | User voice, Market pattern | — | • Quan sát: v2: Tricount thiếu tiếng Việt ở 2/10 App Store VN và 2/35 Google Play VN; Splitwise, Splid, Tricount đều No; Chia Tiền Nhóm có. v3: 7 đối thủ mới có ô tiếng Việt là N/A (chưa kiểm).<br>• Trích dẫn: "Please add Vietnamese for this app" (tricount-appstore#R001)<br>• Lập luận: Chỉ có ý nghĩa nếu bạn chọn nhóm thị trường Việt Nam (optional). Với phạm vi toàn cầu, đây không phải ưu tiên. | Moderate (chỉ trong thị trường Việt Nam) |

#### 2. Avoid / Reconsider

| # | Theme | Finding | Basis | Assumption | Evidence and reasoning | Confidence |
|---|---|---|---|---|---|---|
| 1 | Giới hạn, quảng cáo, nhắc nâng cấp khi ghi | Tránh giới hạn số khoản mỗi ngày, quảng cáo chờ và màn hình nhắc nâng cấp khi đang ghi | User voice | A10; xem mục Ghi nhận. Chưa chạm A4 | • Quan sát: Splitwise, 16/40 Google Play Mỹ và 40/60 Trustpilot; một review nhắc chờ 10 giây quảng cáo cho 2 trong 4 khoản (splitwise-googleplay-us#R039). Splitkaro, giới hạn quét hóa đơn miễn phí làm 1 review gọi là "Scam" (splitkaro-googleplay#R012). 6/40 Splitwise nói sẽ chuyển.<br>• Trích dẫn: "Used to be a fairly useful app but now you can't add more than 4 expenses a day without paying" (splitwise-googleplay-us#R039)<br>• Lập luận: Vì người dùng rời đi vì chính điều này và đối thủ miễn phí đã sẵn, nên hạn chế ghi là tổn thương trực tiếp tới hành vi cốt lõi. | Strong |
| 2 | Thông báo thay đổi, thông báo spam | Tránh đổi chính sách mà không báo trước, và tránh thông báo đẩy khuyến mãi | User voice | — | • Quan sát: Splitwise Trustpilot 7/60 không thông báo thay đổi (v2); Google Play Mỹ 1/40 thông báo spam, 1/40 bị "bombarded with ads and push notifications".<br>• Trích dẫn: "Zero communication about new daily limit" (splitwise-trustpilot#R038)<br>• Lập luận: Người dùng phản ứng mạnh khi bị bất ngờ; nên nói rõ miễn phí và trả phí từ đầu (suy luận). | Moderate |
| 3 | Quyền sửa, xóa | Cân nhắc cho mọi thành viên sửa hoặc xóa khoản chi mà không có lịch sử hay thông báo | User voice | A9 (quyết định chính), A8, A13. Quyền sửa phụ thuộc có một người giữ sổ hay mọi người ngang quyền; dữ liệu đối thủ không cho biết nhóm thực tế theo kiểu nào | • Quan sát: Splid, 1/60 Google Play Mỹ ("they can cheat you by editing their payments") và 1/10 AS VN, 1/10 AS UK; Splitwise 1/60 Trustpilot; Splitkaro 1/20 thiếu audit trail (`relevance`); Splitser, "tất toán xong không sửa được" 1/20.<br>• Trích dẫn: "everyone can edit others payment, so if you have deceitful friends ... They can cheat you by editing their payments—or even yours." (splid-googleplay-us#R029)<br>• Lập luận: Vì nhiều đối thủ khác nhau có review chê cả hai hướng (quá mở, hoặc khóa quá chặt), và nếu nhóm có một người giữ sổ (A9) thì có thể chỉ người đó sửa, còn nếu mọi người ngang quyền thì cần lịch sử để kiểm, nên cần quyết định ai được sửa và có lịch sử không (suy luận). | Moderate (6 review, 4 đối thủ) |
| 4 | Bắt buộc tài khoản, số điện thoại, quyền SMS | Cân nhắc buộc đăng nhập hoặc xin quyền nhạy cảm trước khi vào nhóm | User voice | A4, chỉ phần "tài khoản". Chưa chạm phần "phải cài app" và chưa biết người dùng đã thử rồi bỏ hay chưa | • Quan sát: Splitkaro, 1/20 chê bắt buộc đăng nhập bằng số điện thoại (R016), 1/20 lo ngại app truy cập tài khoản đặt món và SMS (R017) (`relevance`). Chia Tiền Nhóm 2/35 không đăng nhập được; Tricount 1/35; Splitwise Trustpilot 1/60 cần số điện thoại từng người. Ngược lại, Kittysplit khen "không ép tài khoản": 2/20 Google Play, 1/4 App Store.<br>• Trích dẫn: "nobody needs to create an account!" (kittysplit-googleplay#R018)<br>• Lập luận: Vì bản nháp của bạn dựa vào việc cả nhóm vào được dễ dàng, và review ở 5 đối thủ có cả chê bước đăng nhập lẫn khen việc bỏ nó, nên nên hạn chế bước này (suy luận). | Moderate |
| 5 | Thanh toán trong app như tính năng chính | Cân nhắc đặt thanh toán trong app làm trung tâm | Market pattern, User voice | A12 (phần "chuyển tiền một lần"); A5 chưa kiểm chứng vì ví điện tử, app ngân hàng bị loại khỏi lượt này | • Quan sát: Splitser (iDEAL, Bancontact) và Tricount (Requests) chỉ có ở một số nước EU; Splitwise (Venmo, PayPal) chỉ ở Mỹ; 7/60 Trustpilot Splitwise nói thanh toán trong app chậm hoặc khó (v2). Một review Splitser chê quảng cáo Revolut và thanh toán không chạy ở nước mình (splitser-googleplay#R013).<br>• Trích dẫn: "this app is really designed for the European market where it was developed, and not for elsewhere" (splitser-googleplay#R013)<br>• Lập luận: Vì thanh toán phụ thuộc từng quốc gia, đưa vào làm lõi sẽ không dùng được ngoài thị trường đó (suy luận). | Moderate |

#### Mâu thuẫn giữa A8 và A13

Feature #9 (lịch sử sửa/xóa và thông báo, ứng với A8: minh bạch, ghi ngay) và Feature #12 (riêng tư theo từng người, ứng với A13) mâu thuẫn với nhau. Minh bạch (A8) đòi cả nhóm cùng thấy mọi khoản chi và mọi thay đổi; riêng tư (A13) đòi mỗi người chỉ thấy phần của mình. Hai yêu cầu này khó đạt trọn vẹn cùng lúc: tăng cái này thì giảm cái kia. Dữ liệu đối thủ không cho biết có app nào cân bằng cả hai: ô Features của #12 là N/A ở 10/12 đối thủ, và Settle Up, Kittysplit chỉ có quyền chỉ xem (không ẩn số người khác). Đây là điểm cần hỏi trong phỏng vấn: nhóm nào cần cả hai, ai được thấy gì, và người giữ sổ (A9) có được thấy tất cả không. Giả định A8 và A13 vẫn là "Chưa kiểm tra".

#### 3. Needs further research

| # | Open question | Why it is unclear | Assumption | Suggested method | Why this method | Effort | What to ask or test |
|---|---|---|---|---|---|---|---|
| 1 | Người dùng có muốn và chấp nhận riêng tư theo từng người, kể cả với người giữ sổ không? | Không review nào chê hay khen riêng tư; chỉ 1 review UK muốn chọn danh tính (splid-appstore-uk#R002), 1 review nói mỗi người thấy số nợ khác nhau gây tranh cãi (splitwise-trustpilot#R028), 1 review xin quyền chỉ xem (splid-googleplay-us#R062). Ô Features là N/A ở 10/12 đối thủ | A13, A8, A9 | Deep user interview | Cần "vì sao" và động cơ | Medium | Lần gần nhất chia tiền, bạn có ngại ai biết số của mình không? Người giữ sổ cần thấy gì để yên tâm? |
| 2 | Các app hiện có xử lý riêng tư, nợ chéo nhiều vòng thế nào trong thực tế? | Chỉ có listing; Spliit, SplitPro, PartyTab và nhiều ô khác N/A | A13, A12 | Heuristic evaluation (dùng thử Splitwise, Splid, Settle Up, Kittysplit, Spliit) | Nhanh, không cần tuyển người; Spliit, Kittysplit không cần tài khoản | Low | Tạo nhóm 4 người, nợ chéo A, B, C; ghi ai thấy gì, có giải thích được số cuối không |
| 3 | Người giữ sổ hiện làm gì (nhắn tin nhóm, Google Sheets, ghi tay, app) và vì sao bỏ app chia tiền? | Chưa có phỏng vấn; dữ liệu công khai chỉ cho thấy người rời Splitwise sang Tricount, Splid, Splitser, Settle Up, Splitkaro hoặc bảng tính | A9, A4; xem mục Ghi nhận | Deep interview, gồm câu hỏi "chuyển đổi" (cũng là cách nghiên cứu Google Sheets, bạn đã nói sẽ làm) | Hiểu workaround và lý do bỏ | Medium | Chuyến đi gần nhất: ai ghi, ở đâu, đã bỏ app nào và vì sao |
| 4 | Nhóm có ghi khoản chi lúc phát sinh hay ghi bù sau? | Giả định lớn nhất của bạn; review chỉ cho thấy giới hạn mỗi ngày gây khó khi ghi bù sau chuyến (splitwise-trustpilot#R025) | A6, A8 | Diary study ngắn hoặc quan sát một chuyến đi | Cần hành vi thực | Medium–High; phương án thấp: hỏi trong phỏng vấn #3 | Khi nào ghi, bao lâu sau, sót khoản nào |
| 5 | Người dùng sẵn sàng trả bao nhiêu, và cho điều gì? | Chỉ có giá do người dùng tự nêu; mô hình trả một lần cho cả nhóm được khen ở Settle Up, Kittysplit, Splid, Splitser (nhiều review xin "trả một lần thay vì thuê bao") | — | Survey ngắn | Hỏi "bao nhiêu người", mức trả | Medium | Nếu app miễn phí có giới hạn, bạn chấp nhận gì? Trả một lần hay thuê bao? |
| 6 | Thiếu review của Spliit, SplitPro, PartyTab (không có review cửa hàng) | Không có tiếng nói người dùng; GitHub stars không phải đánh giá | — | Review mining mở rộng (GitHub issues, Reddit, Product Hunt) | Rẻ | Low | Tìm phàn nàn và yêu cầu tính năng; không dùng số sao như đánh giá |
| 7 | Mẫu review còn nhỏ và lệch | Chỉ Splid Mỹ (60) và Splitwise Mỹ (40) gần mẫu core; Tricount Mỹ chọn sai sắp xếp; chưa đọc App Store Mỹ của Splitwise/Tricount/Splid, Splitser, Splitkaro Mỹ; G2/Capterra chưa thử với app mới | — | Review mining mở rộng, chạy lại `count_themes.py` | Hoàn thiện độ phủ và kiểm số đếm | Low | Đọc lại Tricount GP Mỹ sắp xếp "Newest"; đọc Trustpilot ngôn ngữ khác (13 Splitwise, 30 Tricount) |
| 8 | Các app khác chưa vào danh sách | App Store gợi ý Banana Split, splyt, WeXpense, Sesterce, Cashinator, Splital, SplitPal; chưa xác minh | — | Mở rộng danh sách (chạy lại `identify-competitors`) | Tránh bỏ sót | Low | Xác minh nền tảng, giá, lượng review |
| 9 | Phần "phải cài app" của A4: app nào dùng được qua web hoặc link, người dùng đã thử rồi bỏ chưa? | Review chỉ chạm phần tài khoản. Ô "Dùng trên web" trong Features có 7 Yes/Partial nhưng chưa ai dùng thử; một review nói Tricount không dùng trên máy tính (chưa kiểm chứng) | A4 | Heuristic evaluation (Kittysplit, Spliit, Settle Up, PartyTab: mở bằng link trên điện thoại, không cài app) rồi hỏi trong phỏng vấn | Nhanh để biết app nào thật sự dùng được không cài; phỏng vấn để biết có từng thử và bỏ | Low–Medium | Người nhận link có xem và thêm khoản được không cần cài, cần tài khoản? Bạn từng thử app nào cho cả nhóm và vì sao bỏ? |
| 10 | Phần offline, mất sóng của A10 | Dữ liệu đối thủ chỉ nói "offline: Yes" ở listing (Splitwise, Tricount, Splid, Settle Up, Splitser, Splittr), không review nào nói về lúc khuya, đang di chuyển hay mất sóng | A10 | Deep interview, rồi heuristic evaluation chế độ máy bay | Cần biết tình huống thật trước khi thử | Low–Medium | Lần gần nhất bạn cần ghi mà không có mạng là khi nào, bạn làm gì? Thử ghi khoản ở chế độ máy bay: khoản có giữ và đồng bộ lại không? |
| 11 | A5: app ngân hàng, ví điện tử có ít hỗ trợ ghi khoản chi trong chuyến không? | Nhóm ví (Venmo, PayPal, MoMo, Wise...) bị loại khỏi lượt này theo lựa chọn của bạn, nên chưa kiểm chứng. Competitor-list-v4 chỉ liệt kê, chưa phân tích | A5 | Mở lại nhóm Substitute/Adjacent (chạy lại evaluation) hoặc hỏi trong phỏng vấn | Chỉ cần phân tích khi bạn muốn kiểm chứng A5 | Low–Medium | Bạn đã từng dùng tính năng chia tiền của ví hoặc ngân hàng chưa, vì sao dùng hoặc không? |
| 12 | A14: vấn đề có giống nhau ở bạn bè, đồng nghiệp, gia đình không? | Findings và dữ liệu đối thủ không chia theo loại nhóm; vài review nhắc cặp đôi, bạn cùng phòng, đồng nghiệp rải rác (Fit) nhưng không so sánh | A14 | Deep interview với ít nhất hai loại nhóm | Cần so sánh kỳ vọng giữa các nhóm | Medium | Chuyến gần nhất đi với ai? Với đồng nghiệp hoặc gia đình có khác không, khác ở đâu? |
| 13 | A1, A2, A3: nhóm chat, bảng tính, nhớ trong đầu | Dữ liệu đối thủ không nói về các cách làm này, chỉ có vài review nhắc Excel hoặc bảng tính khi rời Splitwise (Splitwise 3/60 TP) và Kittysplit (1 review, "tốt hơn Excel") | A1, A2, A3 | Deep interview (chỉ qua phỏng vấn, kể cả Google Sheets bạn sẽ làm sau) | Cần hành vi và lý do cụ thể | Medium | Chuyến gần nhất ghi ở đâu? Khi nào tin nhắn trôi mất? Chuyến bao nhiêu người thì nhớ trong đầu không đủ? |

#### 4. Feature list

Gợi ý, bạn quyết định phạm vi. Coverage lấy từ bảng Features của Competitor-evaluation-v3 (12 đối thủ), phần lớn từ listing, chưa dùng thử.

| # | Feature | Group | Competitor coverage | What users say | Assumption | Why it belongs here | Confidence | Next check |
|---|---|---|---|---|---|---|---|---|
| 1 | Ghi chi tiêu nhóm và tự chia theo người tham gia | Must-have / Keep | 12/12 Yes | • Dễ dùng: Splid 20/60 GP Mỹ; Tricount 7/17 TP<br>"Create a group, invite friends, enter expenses, done!" (tricount-trustpilot#R015) | A8, A10 (chỉ phần "ghi nhanh") | Mọi đối thủ có và được khen. | Strong | N/A |
| 2 | Chia không đều (theo phần, % hoặc số tiền) | Must-have / Keep | 8/12 Yes (Splitwise, Tricount, Splid, Settle Up, Splitkaro, Splitser, Kittysplit, Splittr); 4 N/A | • Khen: Settle Up (trọng số), Splittr (shares) 2/4 AS<br>"I liked how you can change the weighted shares for different expenses." (splittr-appstore#R004) | A11 (chỉ phần "không chỉ chia đều"; chưa phần "chia theo món") | Hơn một nửa đối thủ có. | Moderate | Heuristic evaluation |
| 3 | Không giới hạn số khoản ghi | Must-have / Keep | 5/12 nói rõ (Tricount, Splitkaro, Splitser, Kittysplit, Settle Up); Splitwise No (giới hạn) | • Splitwise 16/40 GP Mỹ phàn nàn giới hạn<br>"Only 3 expenses per day on free plan? No thanks." (splitwise-googleplay-us#R023) | A10; xem mục Ghi nhận | Mức vào cửa vì người dùng rời đi khi bị giới hạn. | Strong | Survey (bảng 3 #5) |
| 4 | Gợi ý cách chuyển tiền ít lần nhất (bù trừ) | Must-have / Keep | 6/12 Yes (Splitwise, Splid, Settle Up, Splitkaro, Kittysplit, Splittr); Chia Tiền Nhóm Partial; 5 N/A | • Phàn nàn độ đúng: Tricount 3/17 TP, 2/10 AS; Splitwise 4/40 GP Mỹ<br>"Nets all money owed to minimize the number of people in the group you have to pay" (kittysplit-googleplay#R008) | A12 (phần "chuyển tiền một lần"), A7 | Một nửa có (6 Yes, 1 Partial); trùng tình huống nợ chéo; nhưng độ đúng đang là điểm yếu. | Moderate | Heuristic evaluation |
| 5 | Ghi nhận thanh toán ngoài app (tiền mặt, chuyển khoản) | Opportunity | Splid (khen), Splitser (Partial, bị chê); các ô còn lại N/A | • Splitser 4/20 (`relevance`); Splitwise 2/40<br>"it's really upsetting that there is no "settle payment" button" (splitser-googleplay#R014) | A12 (chỉ phần "chuyển tiền") | Cách hoạt động bị chê ở hai đối thủ; thanh toán trong app không chạy ở mọi nước. | Moderate | Phỏng vấn: nhóm trả nhau bằng cách nào |
| 6 | Không cần tài khoản để tham gia | Opportunity | 4/12 Yes (Splid, Kittysplit, Splittr, Spliit); 2 Partial; 2 No (Splitkaro, Splitser); 4 N/A | • Kittysplit khen 2/20 GP, 1/4 AS; Splitkaro chê đăng nhập số điện thoại 1/20<br>"Loved kittysplit for years since they don't push for an account" (kittysplit-googleplay#R019) | A4, chỉ phần "tài khoản"; chưa phần "phải cài app" (bảng 3 #9) | Một nửa số đối thủ không làm và có review cả hai chiều; liên quan giả định "không tài khoản" của bạn. | Moderate | Phỏng vấn, test prototype |
| 7 | Chia theo từng món | Opportunity | 1/12 Yes (Splitkaro); 4 Partial (Splitwise Pro, Settle Up, PartyTab, Chia Tiền Nhóm); 7 N/A | • Splitkaro: nhập món từ đơn đồ ăn 3/20 GP (`relevance`); Splitwise 1/40 khó chia hóa đơn nhiều người<br>"Extremely hard to split a receipt across multiple people. one person needs to do everything." (splitwise-googleplay-us#R008) | A11. Dữ liệu đối thủ yếu (Weak: ít review, nhiều ô N/A). Điều này không có nghĩa nhu cầu thấp: nhu cầu chia theo món cần kiểm tra qua phỏng vấn theo A11 | Ít đối thủ làm; nhưng Splitkaro làm gắn với app giao đồ ăn Ấn Độ nên khó áp dụng ngoài đó. Nằm ngoài hai tình huống khó bạn đã chọn; bạn quyết định. | Weak | Phỏng vấn: bữa ăn gọi món khác nhau có thường xảy ra (A11) |
| 8 | Xuất hoặc chia sẻ bảng tổng kết cuối chuyến | Opportunity | 7/12 có (Yes: Splitwise, Splid, Settle Up, Splitkaro, Kittysplit, Splittr, Chia Tiền Nhóm); Tricount, Splitser Partial; 3 N/A | • Tricount bỏ nút xuất (3/23 extras nhắc); Splitser thiếu CSV 2/20; Chia Tiền Nhóm xuất lỗi iPhone 2/10 AS<br>"CSV and PDF export is no longer available in the app" (phản hồi của nhà phát triển cho tricount-googleplay-us#R001) | A12, A7 (chỉ phần chốt cuối chuyến) | Nhiều app có nhưng review chê cách hoạt động hoặc thiếu. | Weak | Phỏng vấn: cuối chuyến nhóm gửi kết quả thế nào |
| 9 | Lịch sử sửa/xóa và thông báo khi khoản bị sửa | Opportunity | 2/12 Yes (Splitwise, Kittysplit); 4 Partial (Splid, Settle Up, Splitkaro, Splitser); 6 N/A | • Splid 1/60 GP Mỹ, 1/10 AS VN; Splitkaro 1/20; Splitwise 1/60 TP<br>"this app does not provide audit trail like splitwise for entries" (splitkaro-googleplay#R003) | A8 (minh bạch); A9 (quyền sửa phụ thuộc có một người giữ sổ hay mọi người ngang quyền, xem Avoid #3); đi ngược A13 (xem mục Mâu thuẫn) | Cách hoạt động bị chê ở ba đối thủ. | Weak | Phỏng vấn: ai được sửa? Có một người giữ sổ không? |
| 10 | Giao diện tiếng Việt (nếu nhắm Việt Nam) | Opportunity | Chỉ Chia Tiền Nhóm Yes; Splitwise, Tricount, Splid No; 8 N/A | • Thiếu tiếng Việt: Tricount 2/10 AS VN, 2/35 GP VN<br>"Please add Vietnamese for this app" (tricount-appstore#R001) | — | Chỉ trong thị trường Việt Nam (optional). | Moderate (VN) | Phỏng vấn |
| 11 | Số cuối đúng và giải thích được vì sao phải trả cho ai (USP candidate 1) | USP candidate | Coverage: N/A (không có ô Features); phàn nàn ở Splitwise 4/40, Tricount 5 review, Kittysplit 1/20 | • Tricount 3/17 TP, 2/10 AS; Splitwise 4/40 GP Mỹ; Kittysplit AS: xuất Excel để giải thích cách gộp nợ<br>"began to suspect the balances were wrong" (tricount-trustpilot#R006) | A7 (chỉ phần "số sai gây tranh cãi"; chưa "mất thời gian"), A12 | Phàn nàn lặp lại ở ba đối thủ, gắn tình huống nợ chéo nhiều vòng. Cần đúng: người dùng kiểm tra được vì sao mình trả cho người đó. | Moderate | Usability test: đổi người trả, nợ chéo |
| 12 | Riêng tư theo từng người, kể cả với người giữ sổ | Chưa xếp nhóm (cần nghiên cứu, bảng 3 #1) | 0/12 Yes; Settle Up, Kittysplit Partial (chỉ quyền chỉ xem, không ẩn số người khác); 10 N/A | • Chỉ 3 review nhắc rải rác (xem bảng 3 #1) | A13; A9. Đi ngược A8 (xem mục Mâu thuẫn) | Skill: hầu hết ô N/A nên chưa biết coverage, chuyển sang bảng 3. Đây vẫn là điểm có thể khác biệt theo brief. | N/A | Bảng 3 #1, #2 |

USP candidate "chia sẻ kết quả bằng link thay vì file" của v2 đã bị bỏ khỏi USP: Kittysplit, Spliit, Settle Up đã cho xem bằng link không cần app, nên không còn là điểm hiếm.

#### Ghi nhận về giả định chưa có trong assumptions.md

Competitor research gợi ý một giả định mà `assumptions.md` chưa có: nhiều người dùng "dùng app có sẵn rồi bỏ sang app khác khi bị giới hạn" (Splitwise 6/40 Google Play Mỹ và 19/60 Trustpilot nói chuyển đi; họ gọi tên Tricount, Splid, Splitser, Settle Up, Splitkaro). Chưa kiểm chứng; cần phỏng vấn "chuyển đổi" để biết người dùng đã bỏ app nào và vì sao.

#### Notes

- **Solve**: vấn đề lặp lại ở nhiều đối thủ mà chưa được giải. **Keep**: điểm mạnh được khen hoặc đối thủ đều có.
- **User voice**: điều người đánh giá nói. **Market pattern**: hầu hết đối thủ làm giống nhau (từ bảng Overview, Features, Pricing).
- **Must-have / Keep**: hơn một nửa đối thủ có (hoặc đang là mức vào cửa). **Opportunity**: cách hoạt động bị chê lặp lại hoặc nhu cầu được đáp ứng kém. **USP candidate**: cơ hội mà hầu hết đối thủ thiếu, liên quan người dùng và job; chưa xác nhận cho đến khi người dùng kiểm chứng.
- **Assumption**: mã giả định A1–A14 trong `02-research/assumptions.md`; "—" là không có giả định tương ứng. Cột này chỉ nối, không đổi trạng thái giả định.
- **Confidence**: Strong (nhiều đối thủ và nền tảng đồng ý, hoặc một nguồn đạt ngưỡng lặp lại nhiều), Moderate (vài nguồn), Weak (một nguồn hoặc suy luận).
- **Deep interview**: phỏng vấn sâu. **Heuristic evaluation**: tự đánh giá giao diện theo tiêu chí. **Usability test**: người thật làm nhiệm vụ trên sản phẩm. **Diary study**: người dùng ghi nhật ký theo thời gian. **Survey**: khảo sát số đông. **Review mining**: đọc thêm review công khai.
- `relevance` = mẫu theo thứ tự "liên quan", không phải mới nhất, không dùng làm core.
- Gợi ý bước tiếp theo: skill `user-interview-preparation` cho bảng 3 #1, #3, #4, #10, #12, #13.

## Phụ lục D. Link nguồn

### D.1 File liên quan

| File | Nội dung | Dùng ở phần |
|---|---|---|
| [Competitor list v4](%282026-12-18%29%20Competitor-list-v4.md) | Danh sách đối thủ Direct / Indirect và lý do chọn | Phụ lục A |
| [Competitor evaluation v3](%282026-12-18%29%20Competitor-evaluation-v3.md) | So sánh tổng quan, tính năng, giá, review, điểm mạnh / yếu | Phụ lục B |
| [Competitor findings v4](%282026-12-18%29%20Competitor-findings-v4.md) | Nên giữ / tránh, feature list, điểm cần nghiên cứu sâu | Phụ lục C, mục 4 |
| [Review coding v3](%282026-12-18%29%20Review-coding-v3.md) | Mã hóa review theo yếu tố | Phụ lục B (4b, 4c) |
| [Review coding v2](%282026-12-18%29%20Review-coding-v2.md) | Bản review coding trước (tham khảo) | Tham khảo |
| [Thư mục reviews](reviews/) | Review gốc theo từng app và nền tảng | Phụ lục B (4a) |
| [Research status](research-status.md) | Nhật ký trạng thái nghiên cứu | Tổng quan |
| [Assumptions](../assumptions.md) | Giả định A1–A14 dùng để đối chiếu | Mục 5 |
| [Thư mục archive](archive/) | Các version cũ của list, evaluation, findings, review coding | Tham khảo |

### D.2 Link nguồn bên ngoài

- https://www.splitwise.com
- https://www.tricount.com
- http://www.splid.app
- https://settleup.app
- https://apps.apple.com/in/app/splitkaro-split-expenses/id1573115695
- https://www.splitser.com
- https://kittysplit.com
- https://apps.apple.com/us/app/splittr-expense-splitting/id588332804
- https://spliit.app
- https://github.com/oss-apps/split-pro
- https://partytab.app
- https://apps.apple.com/vn/app/id1665079610
- https://play.google.com/store/apps/details?id=com.vinkatech.splitmoney&hl=vi&gl=VN
- https://venmo.com
- https://www.paypal.com/us/cshelp/article/how-do-i-split-a-bill-using-paypal-help279
- https://wise.com/help/articles/3GkUXJQe1vpSH5PZVpx82y/how-do-i-split-a-transaction
- https://cash.app/press/cash-app-launches-pools-for-group-payments
- https://www.momo.vn
- https://www.momo.vn/tai-chinh/quy-nhom
- https://tingapp.vn
- https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=US
- https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=US
- https://play.google.com/store/apps/details?id=splid.teamturtle.com.splid&hl=en&gl=US
- https://play.google.com/store/apps/details?id=cz.destil.settleup&hl=en&gl=US
- https://apps.apple.com/us/app/settle-up-group-expenses/id737534985
- https://play.google.com/store/apps/details?id=com.bsquare.splitkaro&hl=en&gl=US
- https://play.google.com/store/apps/details?id=nl.wiebetaaltwat.webapp&hl=en&gl=US
- https://play.google.com/store/apps/details?id=com.kittysplit&hl=en&gl=US
- https://apps.apple.com/us/app/kittysplit-split-group-costs/id6742316700
- https://github.com/spliit-app/spliit
- https://apps.apple.com/gb/app/splid-split-group-bills/id991473495
- https://www.trustpilot.com/review/splitwise.com
- https://www.trustpilot.com/review/tricount.com
- https://apps.apple.com/vn/app/splid-split-group-bills/id991473495?see-all=reviews

## Phụ lục E. Thuật ngữ

- **Direct / Indirect**: đối thủ trùng cả ba mặt (người dùng, job, giải pháp) / trùng một phần. **Substitute, Adjacent, Emerging**: cùng job nhưng giải pháp khác / gần kề / mới nổi. **Group**: nhóm đối thủ để chọn phân tích sâu.
- **Solve / Keep**: vấn đề lặp lại mà chưa được giải / điểm mạnh được khen hoặc đối thủ đều có.
- **Must-have, Opportunity, USP candidate**: tính năng hơn một nửa đối thủ có hoặc đang là mức vào cửa / cách làm bị chê lặp lại hoặc nhu cầu được đáp ứng kém / cơ hội mà hầu hết đối thủ thiếu, chưa xác nhận cho đến khi người dùng kiểm chứng.
- **User voice / Market pattern**: điều người đánh giá nói / hầu hết đối thủ làm giống nhau.
- **Confidence**: Strong (nhiều đối thủ và nền tảng đồng ý), Moderate (vài nguồn), Weak (một nguồn hoặc suy luận).
- **Supported / Contradicted / Not enough evidence**: tín hiệu cùng hướng / ngược hướng / không có tín hiệu liên quan với giả định. Không phải Đúng hay Sai.
- **Core, relevance, low, high**: mẫu 60 review mới nhất / mẫu theo thứ tự "liên quan", không dùng làm core / extras 1–2 sao / extras 4–5 sao.
- **GP, AS, TP**: Google Play, App Store, Trustpilot.
- **Tất toán**: chốt và trả hết các khoản nợ trong nhóm. **Audit trail**: lịch sử ghi lại ai sửa hay xóa gì. **Paywall**: tính năng phải trả tiền mới dùng.
- **Deep interview**: phỏng vấn sâu. **Heuristic evaluation**: tự đánh giá giao diện theo tiêu chí. **Usability test**: người thật làm nhiệm vụ trên sản phẩm. **Diary study**: người dùng ghi nhật ký theo thời gian. **Survey**: khảo sát số đông. **Review mining**: đọc thêm review công khai.
- **N/A**: đã tìm nhưng không thấy. **Chưa kiểm chứng**: có thấy nhưng chưa xác nhận.
