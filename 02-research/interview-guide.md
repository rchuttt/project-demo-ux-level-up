# Interview guide (Tuần 2)

**Type:** Wiki

**Last Updated:** 16/12/2026

---

> Bản nháp để bạn sửa. Chỗ ghi **(cần xác nhận)** là giả định của AI. File này không chứa dữ liệu phỏng vấn.

Đã chốt: 3 người, bạn phỏng vấn một mình, gọi online. Trọng tâm: việc ghi khoản chi và quyền riêng tư.

## 1. Mục tiêu

Hiểu nhóm bạn 18–35 tuổi đã ghi và chia tiền thế nào trong chuyến đi gần nhất: họ làm từng bước ra sao và vì sao, chỗ nào khó, khoản nào bị sót, và họ muốn ai thấy số của ai. Kết quả dùng để giữ hoặc sửa hai phần trong `01-context/product-draft.md`: **ghi bù** (ghi lại sau) và **quyền xem theo từng người**.

| Mã | Câu hỏi nghiên cứu | Vì sao cần / ảnh hưởng quyết định nào | Giả định liên quan |
|---|---|---|---|
| RQ1 | Trong chuyến gần nhất, khoản chi được ghi lại bằng cách nào, lúc nào, ai ghi? | Kiểm tra giả định lớn nhất: nhóm có chịu ghi vào sổ chung không. | A1, A2, A3 |
| RQ2 | Khoản nào bị quên hoặc phải ghi bù, vì sao, hậu quả ra sao? | Ghi bù có đủ đầy đủ không. | Giả định phụ trong product-draft |
| RQ3 | Cuối chuyến, nhóm tính và trả nhau thế nào, điều gì khiến họ tin hoặc không tin con số? | Cách hiển thị kết quả chốt nợ. | Tình huống 3 trong brief |
| RQ4 | Ai thấy số của ai, và có khoản nào người ta không muốn người khác thấy? | Giữ hay sửa quy tắc quyền xem, kể cả với người giữ sổ. | Tình huống 4 trong brief |
| RQ5 | Nhóm đã dùng công cụ gì, vì sao chọn, vì sao bỏ? | Web app không cài đặt, không tài khoản có đáng làm không. | A4, A5 |

## 2. Gợi ý từ nghiên cứu đối thủ

Đây là **giả thuyết từ review công khai**, không phải bằng chứng. Không nói các điều này với người được phỏng vấn. Nguồn: `competitors/competitor-findings.md`.

| Mã | Phát hiện | Giả thuyết | Cần biết | Câu |
|---|---|---|---|---|
| F1 | App ghi ít bước được khen, app phức tạp bị chê | Nhóm chỉ ghi khi việc ghi nhanh | Lúc trả tiền, điều gì xảy ra với khoản đó | 7 |
| F2 | Số dư sai, hoặc mỗi người thấy một số, bị phàn nàn | Người dùng cần tự kiểm tra được số của mình | Họ dựa vào đâu để tin con số | 13 |
| F3 | Splitwise bị chê vì giới hạn bản miễn phí | Giới hạn khi đang đi làm người ta bỏ app | Vì sao đổi công cụ | 6, 18 |
| F4 | Đối thủ cho vào nhóm bằng link hoặc QR | Phải tạo tài khoản làm người ta ngại | Chuyện gì xảy ra khi rủ cả nhóm dùng | 6 |
| F5 | Chưa đối thủ nào có dữ liệu về quyền chỉ xem phần của mình | Chưa rõ có ai cần | Hiện ai thấy gì, ai ngại gì | 11, 14 |
| F6 | Ít dữ liệu về khoản chỉ chia cho vài người | Đây là chuyện thường gặp | Khoản nào không chia cả nhóm | 10 |

## 3. Người tham gia

**Cần có**
- 18–35 tuổi.
- Đi chơi với nhóm bạn trong 3 tháng gần đây, ít nhất 2 ngày, khoảng 4–8 người.
- Trong chuyến có tiền chung phải chia lại.

**Loại ra**
- Chuyến có một người bao hết, không ai trả lại.
- Người thiết kế UX hoặc đang làm app chia tiền (cần xác nhận).

**Cơ cấu 3 người**
- S01: người giữ sổ.
- S02: thành viên (không ghi sổ).
- S03: vai trò nào cũng được, ưu tiên nhóm khác hoặc cách ghi khác hai người trước.
- Nên lấy 3 người từ 3 nhóm khác nhau. Chuẩn bị thêm 1–2 người dự phòng.
- **Giới hạn:** 3 người chỉ cho bản nháp, nên mọi journey, job steps, JTBD ghi là **tạm thời**. Để chắc hơn cần 5–6 người, mỗi vai trò từ 2 người trở lên (cần bạn quyết định).

**Tìm ở đâu:** bạn bè, đồng nghiệp, người quen giới thiệu. Tránh người đã nghe bạn kể về ý tưởng sản phẩm.

**Cảm ơn:** một ly nước hoặc voucher nhỏ (cần xác nhận).

**Tin nhắn mời**
> Mình đang làm bài tập tìm hiểu cách mọi người lo chuyện tiền khi đi chơi nhóm. Bạn có khoảng 60 phút gọi online kể mình nghe về chuyến gần nhất không? Không có câu trả lời đúng sai.

**Câu hỏi lọc người tham gia** (hỏi trước khi hẹn)

| # | Câu hỏi | Nhận | Loại |
|---|---|---|---|
| L1 | Lần gần nhất bạn đi chơi qua đêm với bạn bè là khi nào? | Trong 3 tháng | Lâu hơn |
| L2 | Chuyến đó mấy người, mấy ngày? | 4–8 người, từ 2 ngày | Dưới 4, trên 8, hoặc đi trong ngày |
| L3 | Tiền ăn, xe, phòng trong chuyến đó được trả thế nào? | Có người trả trước rồi chia lại, hoặc góp quỹ | Một người bao hết |
| L4 | Trong chuyến đó, bạn đã làm gì liên quan đến tiền? | Bất kỳ: trả trước, ghi lại, tính, chuyển trả (dùng để xếp vai trò) | Không dính gì đến tiền |
| L5 | Nhóm bạn ghi hoặc tính bằng gì? (tin nhắn, ghi chú, bảng tính, app, không ghi, khác) | Mọi câu trả lời (dùng để chọn 3 người khác nhau) | Không loại |
| L6 | Bạn bao nhiêu tuổi? | 18–35 | Ngoài khoảng này |

## 4. Tổ chức

- **Hình thức:** gọi online, khoảng 60 phút, bạn vừa hỏi vừa ghi.
- **Lịch:** cách nhau ít nhất 30 phút để chép lại ngay khi còn nhớ.

| Mã | Vai trò | Ngày, giờ | Dự phòng |
|---|---|---|---|
| S01 | Người giữ sổ | | |
| S02 | Thành viên | | |
| S03 | | | |

- **Công cụ:** một app gọi, một thiết bị ghi âm, file mẫu `interviews/_template.md`.
- **Chỉ ghi âm, không ghi hình.** Nhiều app gọi ghi cả video, nên dùng app ghi âm riêng.

**Lời xin phép** (đọc trước khi ghi âm)
> Mình đang tìm hiểu cách các nhóm bạn lo chuyện tiền khi đi chơi. Mình xin ghi âm để chép lại, file chỉ mình nghe và sẽ xoá sau khi chép, chậm nhất 30 ngày. Ghi chú không có tên thật, số điện thoại hay số tài khoản, và có thể được xử lý bằng công cụ AI. Bạn có thể bỏ qua câu nào không muốn trả lời, dừng bất cứ lúc nào, hoặc rút lại câu trả lời sau này. Bạn đồng ý chứ?

**Ẩn danh** (theo `01-context/data-rules.md`)
- Lưu file ghi âm ngoài thư mục project.
- Ghi người khác là "bạn A", "bạn B".
- Không ghi địa điểm cụ thể, tên ngân hàng hay tên ví. Viết "ví điện tử", "app ngân hàng".
- Không chụp màn hình sổ chi hay đoạn chat thật.
- Ẩn danh xong rồi mới đưa cho AI.

## 5. Trình tự buổi phỏng vấn

| Phần | Thời gian | Mục đích |
|---|---|---|
| Mở đầu | 5 phút | Giới thiệu, xin phép |
| Khởi động và kể lướt | 5 phút | Bối cảnh, vai trò, danh sách việc đã làm |
| Đi lại chuyến: Trước | 7 phút | Bàn tiền, khoản trả trước, chọn cách ghi |
| Đi lại chuyến: Trong | 13 phút | Trả, ghi, sót, chia riêng |
| Đi lại chuyến: Sau | 10 phút | Gom, tính, chuyển trả, kết thúc |
| Việc cần làm và khó khăn | 10 phút | Khó nhất, quan trọng nhất, cách cũ |
| Đọc lại các bước | 7 phút | Người được hỏi sửa và bổ sung |
| Kết | 3 phút | Hỏi thêm, cảm ơn |

## 6. Bộ câu hỏi

**Lời mở đầu**
> Cảm ơn bạn đã dành thời gian. Mình muốn nghe chuyện thật bạn đã trải qua, không kiểm tra gì cả và không có đúng sai. Mình sẽ hỏi khá kỹ từng việc bạn làm, kể cả những việc nhỏ.

Sau đó đọc lời xin phép ở mục 4.

**Phiếu bước** (để bạn nhìn, không đọc cho người được hỏi). Mỗi việc họ kể, điền đủ các ô, ô nào trống mới hỏi:

| Ô | Câu hỏi sâu |
|---|---|
| Kích hoạt | Chuyện gì khiến bạn làm việc đó lúc ấy? |
| Ai, làm gì | Ai làm? Làm gì trước, gì sau? |
| Công cụ | Làm trên cái gì, ở đâu? |
| Thông tin vào, ra | Lấy số từ đâu? Làm xong thì nó nằm ở đâu, ai biết? |
| Vì sao | Sao lại làm cách đó? |
| Cảm xúc | Lúc đó bạn thấy thế nào? |
| Khó khăn | Đoạn đó có gì xảy ra ngoài ý muốn? Bao lâu gặp một lần? Rồi sao? |
| Xoay xở | Bạn xử lý thế nào? |
| Khi sai | Nếu từng làm sai hay làm lỡ, chuyện đó ra sao? |
| Bước tiếp | Xong rồi thì sao nữa? |

Câu gợi thêm: "Kể thêm về đoạn đó." · "Ý bạn là sao?" · "Điều đó quan trọng với bạn thế nào?" Im lặng vài giây trước khi hỏi tiếp.

Cột **Vai**: Chung = hỏi mọi người; Giữ sổ hoặc Thành viên = chỉ hỏi đúng vai. Mỗi người được hỏi 18 câu.

### Khởi động và kể lướt

| # | Câu hỏi | Vai | Bắt buộc | RQ | F | Hỏi sâu |
|---|---|---|---|---|---|---|
| 1 | Kể mình nghe về nhóm bạn hay đi chơi cùng. | Chung | ✅ | Bối cảnh | | Quen nhau thế nào? Đi chung bao lâu một lần? |
| 2 | Chuyến gần nhất diễn ra thế nào? | Chung | ✅ | Bối cảnh | | Mấy người, mấy ngày? Ai lo việc gì? Bạn làm gì liên quan đến tiền? (để chọn vai) |
| 3 | Từ lúc bắt đầu tính chuyện đi đến lúc tiền nong xong xuôi, bạn đã làm những việc gì? Kể lướt theo thứ tự. | Chung | ✅ | Khám phá mở | | Ghi danh sách việc; chưa đào sâu. |

### Trước chuyến đi

| # | Câu hỏi | Vai | Bắt buộc | RQ | F | Hỏi sâu |
|---|---|---|---|---|---|---|
| 4 | Trước ngày đi, nhóm đã nói với nhau những gì về tiền? | Chung | Nên có | Khám phá mở | | Ai mở lời? Thống nhất gì? Sau đó diễn ra thế nào? |
| 5 | Kể về một khoản phải trả trước ngày đi, từ lúc phát sinh đến khi được ghi lại. | Chung | ✅ | RQ1 | | Điền phiếu bước. Tốn thêm gì ngoài khoản đó? Nếu không có khoản nào: ai lo đặt phòng, đặt xe, làm thế nào? |
| 6 | Cách ghi và tính cho chuyến đó được chọn thế nào? | Chung | ✅ | RQ5 | F3, F4 | Ai chọn? Lần đầu rủ cả nhóm làm theo ra sao, ai không theo? Chuyện trả phí cho công cụ thì sao? Nếu dùng app: từ lúc bắt đầu dùng, app đổi gì mà bạn để ý? |

### Trong chuyến đi

| # | Câu hỏi | Vai | Bắt buộc | RQ | F | Hỏi sâu |
|---|---|---|---|---|---|---|
| 7 | Kể về một lần có người trả tiền cho cả nhóm, từ lúc trả đến khi khoản đó được ghi lại. | Chung | ✅ | RQ1 | F1 | Điền phiếu bước. Hôm nhiều khoản hay đông người thì khác gì? |
| 8a | Hết một ngày đi chơi, bạn làm gì với các khoản trong ngày? | Giữ sổ | ✅ | RQ1 | | Đoạn nào tốn công nhất? Lấy số của người khác trả bằng cách nào? |
| 8b | Trong chuyến, bạn biết phần tiền của mình bằng cách nào? | Thành viên | ✅ | RQ1, RQ4 | | Lúc nào bạn muốn biết? Muốn biết mà chưa biết thì làm gì? |
| 9 | Kể về một lần một khoản bị thiếu, nhớ sai hoặc phải ghi lại sau. | Chung | ✅ | RQ2 | | Phát hiện thế nào? Tìm ở đâu, hỏi ai? Mất bao lâu? Kết thúc ra sao? Nếu chưa gặp: các khoản được gom và đối chiếu thế nào? |
| 10 | Kể về một khoản không chia đều cho cả nhóm. | Chung | Nên có | RQ3 | F6 | Ai quyết định cách chia? Được ghi khác thế nào? Ai không rõ thì hỏi ai? |
| 11 | Trong những khoản bạn đã trả, khoản nào không nằm trong chỗ ghi chung? Chuyện là thế nào? | Chung | ✅ | RQ4 | F5 | Vì sao? Ai biết? Được phép bỏ qua. |

### Sau chuyến đi

| # | Câu hỏi | Vai | Bắt buộc | RQ | F | Hỏi sâu |
|---|---|---|---|---|---|---|
| 12a | Từ lúc chuyến đi kết thúc đến khi khoản cuối được trả xong, bạn đã làm gì? | Giữ sổ | ✅ | RQ3 | | Điền phiếu bước. Chuyển số từ chỗ ghi sang chỗ trả tiền thế nào, trên máy gì? Phí gì phát sinh? Nhắc người chưa trả ra sao? |
| 12b | Sau chuyến đi, bạn biết mình phải trả bao nhiêu và trả xong như thế nào? | Thành viên | ✅ | RQ3 | | Điền phiếu bước. Nhận số qua đâu? Trả cho ai, mấy lần? Phí gì phát sinh? |
| 13 | Khi con số được đưa ra, chuyện gì xảy ra tiếp theo? | Chung | ✅ | RQ3 | F2 | Ai hỏi lại điều gì? Kiểm tra bằng cách nào? Số lẻ xử lý sao? |
| 14 | Lúc tính tiền, bạn xem được những gì, người khác xem được gì? | Chung | ✅ | RQ4 | F5 | Vì sao làm vậy? Bạn thoải mái hay không thoải mái để ai biết phần của mình, kể một lần? |
| 15 | Làm sao bạn biết chuyện tiền của chuyến đó đã xong? | Chung | ✅ | RQ3 | | Còn khoản nào treo? Ai theo dõi? Để lâu thì sao? |

### Việc cần làm và khó khăn (chỉ hỏi sau khi đã đi hết chuyến)

| # | Câu hỏi | Vai | Bắt buộc | RQ | F | Hỏi sâu |
|---|---|---|---|---|---|---|
| 16 | Trong những việc vừa kể, đoạn nào bạn thấy khó hoặc mất công nhất? | Chung | ✅ | Khám phá mở | | Bao lâu gặp một lần? Hậu quả? Đang xoay xở thế nào? Muốn đoạn đó diễn ra khác ra sao? Đoạn nào thì đang ổn? |
| 17 | Với chuyện tiền trong chuyến đó, điều gì quan trọng nhất với bạn? | Chung | ✅ | Khám phá mở | | Vì sao? Khi điều đó không được thì bạn thấy thế nào? Bạn muốn người khác thấy mình thế nào trong chuyện tiền? |
| 18 | Ở những chuyến trước, chuyện ghi và chia tiền được làm thế nào? | Chung | ✅ | RQ5 | F3 | Khác gì chuyến này? Điều gì khiến đổi? Điều gì giữ bạn ở cách đang làm? Khi đổi, bạn lo gì? Nhóm nào cách này không ổn? |

**Đọc lại các bước**
> Mình đọc lại các việc bạn vừa kể theo thứ tự. Chỗ nào sai hoặc thiếu, bạn sửa giúp mình.

**Làm thử** (nếu còn giờ): đưa 4–5 khoản bịa, nhờ họ ghi và chia như vẫn làm, trên một trang trống. Không chụp hay quay màn hình.

**Lời kết**
> Còn điều gì bạn muốn chia sẻ thêm không? Cảm ơn bạn. Nếu muốn rút lại phần nào, cứ nhắn mình. Nếu mình cần hỏi thêm một hai ý, mình nhắn bạn được không?

**Không nên hỏi**
- "Bạn có thấy ghi chép phiền không?" (gợi sẵn câu trả lời)
- "Nếu có app chỉ cho bạn xem phần của mình thì bạn dùng không?" (hỏi về tương lai)
- Không nhắc tên app đối thủ và không kể ý tưởng sản phẩm trong suốt buổi.

**Nếu thiếu giờ:** bỏ làm thử, rồi câu 4 và 10. Giữ phần đọc lại các bước.

## 7. Kiểm tra độ phủ

**Theo đầu ra**

| Dữ liệu cho | Câu |
|---|---|
| Job steps | 3, 5, 7, 8a/8b, 12a/12b, đọc lại |
| Rẽ nhánh và lỗi trong user flow | 9, 10, 11, 13, ô "Khi sai" |
| Journey: touchpoint, cảm xúc, nỗi đau, cơ hội | Phiếu bước, 16 |
| Jobs to be done | 6, 15, 16, 17, 18 |

**Theo review factor** (chỉ để soát, không đọc tên factor)

| Factor | Câu | Ghi chú |
|---|---|---|
| Quality | 9, 13 | |
| Design | 6, 16 | |
| Features | 5, 7, 8a, 8b | |
| Value for money | 5, 6, 12a, 12b | |
| Support and docs | 9, 10 | Chỉ ở câu hỏi sâu "hỏi ai" |
| Integrations and compatibility | 7, 12a | |
| Updates | 6 | N/A nếu nhóm không dùng app |
| Scale | 2, 7 | |
| Trust | 9, 11, 13, 14 | |
| Fit | 1, 2, 18 | |
| Switching | 6, 18 | |
| Trend | 18 | N/A nếu mới đi với nhóm một chuyến |

**Theo câu hỏi nghiên cứu**

| Chủ đề | Câu |
|---|---|
| RQ1: ghi chép | 5, 7, 8a, 8b |
| RQ2: quên, ghi bù | 9 |
| RQ3: chốt nợ, tin số | 10, 12a, 12b, 13, 15 |
| RQ4: ai thấy gì | 8b, 11, 14 |
| RQ5: công cụ | 6, 18 |
| F1–F6 | xem mục 2 |
| Khám phá mở | 3, 4, 16, 17 (4/18 câu, khoảng 22%) |

Chưa hỏi: xuất sổ ra Excel/PDF, vì ngoài phạm vi hiện tại.

## 8. Phỏng vấn thử, ghi chú và tổng hợp

**Phỏng vấn thử:** làm 1 lần với một người quen từng đi chơi nhóm, không tính vào S01–S03. Bấm giờ từng phần; kiểm tra phiếu bước có điền được không, câu nào phải giải thích lại, ghi âm có rõ không.

**Ghi chú:** mỗi người một file `interviews/S0X.md` theo `_template.md`. Trong mục "Hành vi quan sát được", ghi các bước theo thứ tự:

| Bước | Giai đoạn | Kích hoạt | Ai, làm gì | Công cụ | Vào / ra | Vì sao | Cảm xúc | Khó khăn | Xoay xở | Khi sai | Bước tiếp |
|---|---|---|---|---|---|---|---|---|---|---|---|

Ghi điều người ta nói và làm, không ghi nhận xét của bạn. Trích nguyên văn đánh dấu bằng `>`.

**Kiểm tra đủ dữ liệu** (trong ngày, sau mỗi buổi): ô nào của bước chính còn trống thì nhắn hỏi thêm; không có câu trả lời thì ghi "chưa có dữ liệu".

**Tổng hợp** (sau đủ 3 buổi), theo thứ tự:
1. Danh sách bước theo từng vai.
2. Job steps chung và các biến thể.
3. Jobs to be done: "Khi [tình huống], tôi muốn [động lực], để [kết quả]".
4. Journey hiện tại (`03-define/journey-map.md`).
5. User flow hiện tại, có rẽ nhánh. Đây không phải flow sản phẩm của `04-ideate/user-flow.md`.

Ô nào cũng kèm source ID. Gắn nhãn trích dẫn để gom chủ đề:

| Nhãn | Nội dung |
|---|---|
| GHI | Cách và lúc ghi khoản chi |
| SÓT | Quên, ghi bù |
| CHỐT | Tính và trả nợ |
| TIN | Tin hay nghi con số |
| RIÊNG | Ai thấy gì |
| CÔNGCỤ | Công cụ, lý do chọn hoặc bỏ |
| KHÁC | Điều bất ngờ |

Sau đó cập nhật `assumptions.md` (kèm source ID) và `insights.md`. Ba người chỉ cho tín hiệu ban đầu, chưa đủ để nói điều gì là phổ biến.

## 9. Danh sách sẵn sàng

- [x] Đã chốt trọng tâm, số người, hình thức
- [x] Đã xem competitor research
- [x] Mỗi vai trò có câu hỏi riêng ở đoạn khác nhau
- [x] Dữ liệu cho từng đầu ra đã gắn với câu hỏi
- [x] Câu hỏi chính đều là câu mở
- [x] Đủ 12 review factor (hoặc ghi N/A kèm lý do)
- [x] Có câu hỏi lọc, lời xin phép, kế hoạch ẩn danh
- [ ] Bạn đã đọc và duyệt câu hỏi nghiên cứu, bộ câu hỏi
- [ ] Đã hẹn đủ 3 người
- [ ] Đã phỏng vấn thử
- [ ] Đã thử ghi âm trên thiết bị sẽ dùng
