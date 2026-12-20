# Research plan

**Type:** Wiki

**Version:** v2

**Written by:** AI

**Depends on:** [(2026-12-18) Competitor-findings-v4.md](competitors/%282026-12-18%29%20Competitor-findings-v4.md), [(2026-12-18) Competitor-evaluation-v3.md](competitors/%282026-12-18%29%20Competitor-evaluation-v3.md), [(2026-12-18) Competitor-list-v4.md](competitors/%282026-12-18%29%20Competitor-list-v4.md), [(2026-12-18) Competitor-research-report-v1.md](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), [assumptions.md](assumptions.md), [brief.md](../01-context/original/brief.md), [context.md](../01-context/original/context.md), [product-draft.md](../01-context/product-draft.md), [data-rules.md](../01-context/data-rules.md)

**Created:** 19/12/2026

**Last Updated:** 20/12/2026

---

> v2: rút gọn kế hoạch cho 1 đến 2 ngày nghiên cứu và sắp lại theo năm phần What, Why, How, Who, When and where. Bản draft cho người dùng chỉnh. Mọi mục đánh dấu "cần xác nhận" là gợi ý của AI, chưa phải quyết định. Chưa có phỏng vấn nên chưa có dữ liệu từ người dùng thật. Câu hỏi phỏng vấn cụ thể nằm ở bước sau, skill `generate-interview-question`.
>
> Rà lại ngày 20/12/2026 theo bảng priority trong [assumptions.md](assumptions.md): mọi giả định High (A4, A6, A7, A8, A9, A10, A12, A13, A19) phải có ít nhất một research question Core, và cột "Giả định" của mỗi câu chỉ ghi giả định High. Mỗi research question chỉ còn một câu hỏi lớn; các câu hỏi nhỏ (hoàn cảnh, thời gian, số vòng nhắn, số lần chuyển, ai sửa, bỏ ở bước nào...) chuyển sang interview questions. Bảng đổi mã (mã cũ trước 20/12/2026 → mã mới): R1 đến R4 giữ nguyên; R6 → R5; R7 → R6; R9 → R7; R10 → R8; R5 và R8 cũ đã bỏ; R9 mới (tin con số cuối, tách từ A19).

## 1. What: câu hỏi nghiên cứu và mục tiêu

### 1.1 Research goals

**Hoạt động được nghiên cứu:** chia tiền khi cả nhóm đi chơi chung vài ngày, chia thành ba giai đoạn (cần xác nhận):

| Giai đoạn | Bắt đầu | Kết thúc | Ví dụ nội dung |
|---|---|---|---|
| Before (trước chuyến) | Nhóm bắt đầu lên kế hoạch | Ngày khởi hành | Đặt cọc, mua vé hoặc phòng trả trước, ai trả, thỏa thuận cách chia |
| During (trong chuyến) | Ngày khởi hành | Ngày về | Ai trả tại chỗ, ai ghi, ghi ở đâu và lúc nào, khoản bị sót |
| After (sau chuyến) | Ngày về | Tất cả đã chuyển xong | Cộng tổng, chia lại, chuyển tiền, tranh cãi, nợ chưa trả |

**Mục tiêu (cần xác nhận):** hiểu cách nhóm bạn bè 4–8 người đi chơi vài ngày hiện đang ghi, tính và chốt tiền, từng bước từ lúc ứng tiền đến lúc chuyển xong. Bao gồm lý do làm như vậy, chỗ khó, và điều user muốn khác.

**Phạm vi:** chỉ trạng thái hiện tại. Luồng của sản phẩm tương lai thiết kế sau, từ concept được chọn. Giai đoạn Before không có câu Core riêng, chỉ ghi nhận nếu người tham gia tự kể.

### 1.2 Research questions

Competitor research chỉ cho giả thuyết từ review công khai, không phải bằng chứng ([báo cáo](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), mục 5). Cột "Giả định" trỏ về mã trong [assumptions.md](assumptions.md). Mỗi câu hỏi đủ cụ thể để biết khi nào đã có câu trả lời, làm được trong 1 đến 2 ngày, và dùng được cho quyết định ở cột "Decision it informs".

| # | Research question | Phase | Priority | Method | Deliverable data it feeds | Decision it informs | Competitor finding (hypothesis) | Giả định |
|---|---|---|---|---|---|---|---|---|
| R1 | Các khoản ứng tiền trong chuyến đi hiện được ghi lại như thế nào? | During | Core | Interview (chính); heuristic evaluation chế độ máy bay (bổ sung) | Job steps và current flow; journey (hành động, nỗi đau); problems to solve | Ghi ngay hay ghi bù sau | Giới hạn số khoản mỗi ngày chặn việc ghi bù (Splitwise 16/40 review Google Play Mỹ); Settle Up được khen thêm khoản nhanh | A6, A10 |
| R2 | Ai giữ sổ chi tiêu của nhóm, và vai đó vận hành ra sao? | During | Core | Interview, hỏi cả hai vai | Roles; JTBD (động lực, forces); journey từng vai | Vai người giữ sổ trong sản phẩm | Hai review Tricount trái hướng: người làm admin bị nghi ngờ, và người khen "không ai phải làm trưởng" | A9 |
| R3 | Nhóm chốt tiền cuối chuyến như thế nào? | After | Core | Interview (chính); heuristic evaluation nợ chéo (bổ sung) | Job steps và current flow (nhánh, lỗi, cách xử lý); journey (nỗi đau); problems to solve (bước khó nhất, hậu quả) | Có đáng giải nợ chéo nhiều vòng không | Chưa có | A7, A12 |
| R4 | Nhóm trả tiền cho nhau như thế nào sau khi chốt? | After | Core | Interview | Job steps (tool, thông tin vào ra, kết thúc thế nào); journey (touchpoint) | Có cần ghi nhận "đã trả" ngoài app hay không | Splitser 4/20 review chê không ghi nhận thanh toán ngoài app; thanh toán trong app chỉ chạy ở một số nước | A12 |
| R5 | User muốn cả nhóm thấy gì và giữ kín gì về chi tiêu của mình? | Across | Core | Interview (chính); heuristic evaluation xem ai thấy gì (bổ sung) | JTBD (cảm xúc, xã hội, lo ngại); journey (cảm xúc); problems to solve | Mô hình quyền xem; cân bằng riêng tư và minh bạch | Gần như không có dữ liệu đối thủ (3 review rải rác; 0/12 đối thủ có tính năng ẩn số người khác) | A13, A8 |
| R6 | Vì sao user dùng hoặc bỏ các công cụ ghi và chia tiền đã thử? | Across | Core | Interview (chính); heuristic evaluation dùng qua link không cần cài (bổ sung) | JTBD (lực kéo, lực đẩy, thói quen); current flow (tool); problems to solve (workaround) | Hình thức sản phẩm: web app không cần tài khoản có đáng làm không | Người rời Splitwise vì giới hạn miễn phí (6/40 Google Play Mỹ; 19/60 Trustpilot); khen và chê việc bắt buộc tài khoản | A4 |
| R7 | Bước nào trong việc ghi và chia tiền khó nhất với user? | Across | Core | Interview, tổng hợp từ các câu trên | Problems to solve (bước khó nhất, tần suất, hậu quả, workaround, điều muốn khác đi); journey (nỗi đau, cơ hội) | Tình huống khó nào đáng giải; thứ tự ưu tiên khi chọn hướng | Lời phàn nàn lặp lại ở đối thủ: giới hạn số khoản ghi (Splitwise 16/40), số cuối sai (Tricount 3/17, Splitwise 4/40), mất dữ liệu ở nhiều đối thủ | A7, A10 |
| R8 | Các khoản chi được ghi vào thời điểm nào? | Across | Core | Interview | Problems to solve (hậu quả của cách ghi); journey (cảm xúc cuối chuyến); JTBD (kết quả mong muốn) | Ghi ngay hay ghi bù sau; có đáng thiết kế quanh việc ghi nhanh không | Không có dữ liệu đối thủ về tác động lên không khí nhóm | A8, A6 |
| R9 | Nhóm tin con số cuối cùng dựa vào đâu? | After | Core | Interview (chính); heuristic evaluation giải thích số cuối (bổ sung) | Problems to solve (hậu quả khi nghi ngờ số); journey (nỗi đau) | Có cần màn giải thích vì sao mình phải trả người đó không | Số cuối sai gây nghi ngờ ở Tricount (3/17 Trustpilot) và Splitwise (4/40) | A19 |

**Kế hoạch giữ mở (khoảng 25%):** bốn nhóm điều chưa biết mà cuộc phỏng vấn cần để ngỏ, và competitor research không phủ.
- Vai khác ngoài người giữ sổ và thành viên (ví dụ người trả giúp cả nhóm, người đi nhờ).
- Cách làm mà `assumptions.md` và bảng cách làm trong [context.md](../01-context/original/context.md) chưa có (context.md khuyên tự tìm thêm ít nhất hai cách).
- Khoản chi hoặc tình huống ngoài bảy tình huống khó trong context.md.
- Điều bất ngờ về cảm xúc: ngại, nể, mời, không muốn tính.

**Coverage 1: deliverable data và câu hỏi**

| Deliverable data | Research question # |
|---|---|
| Job steps và current user flow | R1, R3, R4 |
| User journey | R1, R3, R4, R5, R7, R8, R9 |
| Jobs to be done | R2, R5, R6, R8 |
| Problems to solve | R1, R3, R5, R6, R7, R8, R9 |

**Coverage 2: giai đoạn và câu hỏi**

| Phase | Research question # (ít nhất một core) |
|---|---|
| During | R1, R2 (core) |
| After | R3, R4, R9 (core) |
| Across | R5, R6, R7, R8 (core) |

**Coverage 3: giả định High và research question** (kiểm lại ngày 20/12/2026; mỗi giả định High có ít nhất một câu Core)

| Giả định High (điểm) | Câu Core chính | Câu bổ sung | Phần giả định mà câu hỏi chạm tới | Phần chưa kiểm được trong 1–2 ngày |
|---|---|---|---|---|
| A4 phải cài app và tạo tài khoản (6) | R6 | R7 | Đã thử app nào, bỏ ở bước nào, ai không theo kịp | Phần "phải cài" kiểm thêm bằng heuristic evaluation (dùng qua link) |
| A6 ai cũng ứng tiền nhưng hiếm khi ghi lại (6) | R1 | R8 | Ai ứng, ghi hay không, vì sao sót | Tỷ lệ cần survey, không làm lượt này |
| A7 chốt tiền cuối chuyến mất thời gian, dễ bất đồng (6) | R3 | R7 | Mất bao lâu, mấy vòng nhắn, có tranh cãi không | Không |
| A8 ghi ngay giúp chốt nhanh, giữ không khí (6) | R8 | R1, R5 | Ghi vào lúc nào (ngay, cuối ngày, cuối chuyến); cân với riêng tư | Chỉ có dữ liệu người kể lại; không thay được usability test |
| A9 thường có người giữ sổ (6) | R2 | R1 | Có người giữ sổ không, vì sao, ai kiểm tra | Cần cả hai vai trong mẫu |
| A13 có người không muốn cả nhóm thấy hết (6) | R5 | R2 | Muốn giấu gì, đã xử lý ra sao | Cách hiển thị phần riêng cần concept test, để sau |
| A10 ghi trong vài giây, kể cả khuya hoặc di chuyển (5) | R1 | R7 | Hoàn cảnh lúc ứng tiền, mất bao lâu, mất mạng thì sao | "Vài giây" cần usability test |
| A12 thấy ai nợ ai, chuyển một lần là xong (5) | R3, R4 | R7 | Số vòng nhắn, số lần chuyển, cách trả | Người giữ sổ thấy đủ chưa cần usability test |
| A19 chỉ tin số cuối khi xem được vì sao (5) | R9 | R3, R7 | Có nghi ngờ số không, dựa vào đâu để tin | Kết luận về niềm tin cần usability test |

Giả định Medium và Low không có câu hỏi riêng; chuyển sang "chưa kiểm lượt này" trong `assumptions.md`. Nếu người tham gia tự kể thì ghi nhận, không hỏi.

## 2. Why: mục tiêu của dự án

Phần này nối nghiên cứu với điều dự án cần quyết định. Chưa có phỏng vấn stakeholder nên chưa có lời của người ra quyết định; phần "người dùng kết quả" và "thước đo" dưới đây là gợi ý, cần xác nhận.

**Mục tiêu của sản phẩm** (từ [brief.md](../01-context/original/brief.md), như trích trong `assumptions.md`): giúp ghi chi tiêu ngay khi phát sinh, chia tiền minh bạch và chốt nợ nhanh, để cả nhóm bớt phải tính toán và giữ được không khí của chuyến đi. Nghiên cứu này kiểm xem điều đó có đúng với cách nhóm bạn bè đang làm không, trước khi chọn hướng giải pháp.

**Quyết định cần thông tin từ nghiên cứu này:**

| Quyết định | Câu hỏi trả lời | Giả định liên quan |
|---|---|---|
| Hình thức ghi chi tiêu nào hợp với nhóm: ghi ngay lúc phát sinh hay ghi bù sau, và ai ghi (giả định lớn nhất trong [product-draft.md](../01-context/product-draft.md)) | R1, R8 | A6, A8, A10 |
| Vai người giữ sổ trong sản phẩm, vì quyết định hình thức giải pháp | R2 | A9 |
| Mô hình riêng tư: ai được thấy gì, kể cả với người giữ sổ, cân với nhu cầu minh bạch | R5 | A13, A8 |
| Có cần sản phẩm dùng qua link, không bắt cài app và tạo tài khoản không | R6 | A4 |
| Tình huống khó nào đáng giải: riêng tư, nợ chéo nhiều vòng, hay tình huống khác nhóm thực sự gặp | R3, R4, R7, R9 | A7, A10, A12, A19 |

**Thước đo của nghiên cứu (cần xác nhận):** mỗi giả định High có ít nhất một nguồn phỏng vấn trả lời, ghi nhận "Đúng", "Sai" hoặc "chưa rõ" kèm source ID trong `assumptions.md`; mỗi quyết định ở bảng trên có đủ dữ liệu để chọn, hoặc ghi rõ còn thiếu gì.

**Giới hạn cần nói với người đọc:** chỉ có 1 đến 2 ngày và khoảng 4 người, nên kết quả là tín hiệu ban đầu, không phải kết luận chắc.

## 3. How: phương pháp

**Tóm tắt (dễ hiểu):** nói chuyện riêng với vài người vừa đi chơi nhóm, nhờ họ kể lại chuyến gần nhất từ lúc ứng tiền đến lúc trả xong; bên cạnh đó tự dùng thử vài app chia tiền trên điện thoại để xem app thực sự làm được gì. Tổng cộng khoảng 2 ngày.

### 3.1 Method và phạm vi 1–2 ngày

Chỉ có 1 đến 2 ngày, nên chỉ chọn hai method: **interview** (chính) và **heuristic evaluation** (bổ sung, tự làm một mình, không cần tuyển người). Các method khác để lại và ghi lý do bên dưới.

| Method | Làm lượt này | Phục vụ | Công sức ước tính | Ghi chú |
|---|---|---|---|---|
| Interview (kể lại chuyến gần nhất) | Có | R1 đến R9; các giả định High (A10, A12, A19 chỉ phần nghe kể) | Khoảng 1 giờ mỗi buổi, thêm 30 phút ghi chú | Method duy nhất cho hành vi và lý do. S01 đã có, cần thêm 3 buổi |
| Heuristic evaluation (dùng thử 3 đến 4 app trên điện thoại) | Có | R1 (mất sóng), R3 (nợ chéo), R9 (giải thích số cuối), R5 (ai thấy gì), R6 (dùng qua link, không cài); A4, A10, A12, A13, A19 | Khoảng 2 đến 3 giờ | Dùng thử Spliit, Kittysplit, Settle Up, Splitwise (cần xác nhận). Không cần người, làm được trước hoặc song song với phỏng vấn |
| Usability test | Không | A12, A19 với người dùng thật | Cần prototype | Để sau Tuần 5, khi có prototype. A12 và A19 giữ trạng thái "chưa kiểm tra" |
| Diary study hoặc quan sát một chuyến | Không | R1 (ghi lúc nào) | Nhiều ngày, theo một chuyến thật | Không đủ thời gian. R1 chỉ có dữ liệu "người kể lại", ghi rõ giới hạn này khi tổng hợp |
| Survey (tần suất, mức trả) | Không | R4, R7 | Cần thiết kế và đủ mẫu | Mẫu nhỏ nên không có ý nghĩa thống kê |
| Review mining mở rộng, mở rộng danh sách đối thủ | Không | Câu hỏi 12 của competitor report | Thấp nhưng không phải việc phỏng vấn | Thuộc competitor research, không đưa vào plan này |

**Heuristic evaluation, việc cụ thể (cần xác nhận):**
1. **Nợ chéo và số cuối (R3, R9):** tạo nhóm 4 người với nợ chéo A, B, C; ghi app có rút gọn số lần chuyển không, và có giải thích được vì sao mình phải trả người đó không.
2. **Riêng tư (R5):** ghi mỗi vai (người tạo nhóm, thành viên) thấy được gì về khoản của người khác.
3. **Mất sóng (R1, A10):** bật chế độ máy bay, thêm khoản, rồi bật lại mạng; ghi khoản có giữ và đồng bộ không, và mất bao nhiêu bước để ghi một khoản.
4. **Không cần cài app (R6, A4):** mở bằng link trên điện thoại; ghi người nhận link xem và thêm khoản được không, có cần tài khoản không.

Kết quả ghi vào một file riêng (ví dụ `(YYYY-MM-DD) Heuristic-evaluation-v1.md` ở `02-research/`, cần xác nhận), không ghi vào `02-research/interviews/` vì thư mục này chỉ dành cho ghi chú phỏng vấn thật. Heuristic evaluation chỉ cho biết app làm gì, không cho biết người dùng thật nghĩ gì, nên chỉ được ghi "có tín hiệu từ dùng thử" cho giả định, không ghi "Đúng" hoặc "Sai".

**Coverage 4: method và giả định**

| Giả định | Interview | Heuristic evaluation | Ghi chú |
|---|---|---|---|
| A4 (phải cài app) | R6 (đã thử và bỏ chưa) | Có | Phần "phải cài" kiểm bằng dùng thử |
| A10 (ghi trong vài giây, khuya, mất sóng) | R1 (nghe kể) | Có (chế độ máy bay) | Phần "vài giây" chỉ kiểm được bằng usability test, để sau |
| A12 (thấy ai nợ ai, chuyển một lần xong) | R3, R4 | Có (nợ chéo) | Phần người giữ sổ thấy đủ chưa cần usability test |
| A13 (không muốn cả nhóm thấy hết) | R5 | Có (ai thấy gì) | Interview cho "vì sao", dùng thử cho "app cho phép gì" |
| A19 (tin số cuối khi giải thích được) | R9 | Có (giải thích số cuối) | Cần usability test để kết luận về niềm tin |
| A6, A7, A8, A9 | R1, R3, R8, R2 | Không | Chỉ interview |

### 3.2 Interview flow

Cùng thứ tự cho mọi buổi, khoảng 58 phút. Chỉ là cấu trúc; lời và câu hỏi cụ thể do `generate-interview-question` tạo.

| Part | Time | Purpose |
|---|---|---|
| Mở đầu | 5 phút | Giới thiệu mục đích, xin phép ghi âm, nhắc quyền dừng |
| Khởi động và tổng quan | 5 phút | Nhóm, chuyến gần nhất, vai của người tham gia |
| Kể lại chuyến gần nhất theo thời gian | 30 phút | Đi qua before, during, after: từng bước, ai làm, dùng gì, thông tin vào ra, khi sai thì xử lý ra sao (R1 đến R4); cuối phần này so sánh chuyến ghi ngay với chuyến chốt cuối (R8) |
| Việc cần làm và chỗ khó | 10 phút | Điều user muốn khác, riêng tư, cách dùng công cụ và lý do bỏ (R6) |
| Nhắc lại tóm tắt | 5 phút | Người phỏng vấn tóm tắt các bước, người tham gia sửa |
| Kết thúc | 3 phút | Cảm ơn, hỏi điều chưa nói, ai khác nên nói chuyện |

Điều chỉnh tỉ lệ nếu cần: phần kể lại chuyến chiếm nhiều nhất vì quyết định nằm ở các bước ghi và chốt tiền.

### 3.3 Pilot, ghi chú và tổng hợp

**Pilot (sau khi đã có câu hỏi phỏng vấn):** chạy một buổi với đồng nghiệp hoặc, tốt hơn, một người đúng tiêu chí. Bấm giờ từng phần và kiểm tra mẫu ghi chú điền được. Mục tiêu nghiên cứu không đổi giữa chừng.

**Ghi chú:** mỗi người một file `S01.md`, `S02.md`... ẩn danh theo mẫu [_template.md](interviews/_template.md): vai, loại nhóm, chuyến được nhắc tới, các bước theo thứ tự, trích dẫn nguyên văn khi có thể, điều quan sát được, điều bất ngờ.

**Kiểm tra đủ dữ liệu:** trong vòng một ngày sau buổi, đánh dấu trường còn trống (bước nào chưa có, vai nào chưa có đường đi) và hẹn hỏi bổ sung ngắn.

**Tổng hợp theo thứ tự:**
1. Danh sách bước theo từng vai.
2. Bước chung và các biến thể.
3. Jobs to be done: "Khi [tình huống], tôi muốn [động lực], để [kết quả]".
4. Journey hiện tại ([journey-map.md](../03-define/journey-map.md)).
5. User flow hiện tại, có nhánh.

Mọi ô có source ID. Dữ liệu từ heuristic evaluation ghi nguồn là file heuristic evaluation, không dùng mã S0X. Ô nào chưa có thì ghi "chưa có dữ liệu". Kết quả phỏng vấn mới được cập nhật trạng thái giả định (Đúng hoặc Sai kèm source ID) trong `assumptions.md`. Kết quả heuristic evaluation chỉ được ghi "Có tín hiệu từ dùng thử" kèm tên file.

## 4. Who: người tham gia

Mọi mục trong phần này là gợi ý, cần xác nhận. Nhóm người dùng đã chọn ở [product-draft.md](../01-context/product-draft.md): nhóm bạn bè đi chơi vài ngày, 4–8 người, 18–35 tuổi, thường có người giữ sổ.

**Tiêu chí vào (cần xác nhận):**
- Đi chơi nhóm qua đêm, từ hai ngày trở lên, trong khoảng ba tháng gần đây (còn nhớ chi tiết).
- Nhóm từ 4 đến 8 người, có chung ít nhất một khoản chi (phòng, xe, bữa ăn) và có người ứng tiền.
- Tuổi 18–35.

**Loại trừ (cần xác nhận):** chuyến đi chỉ hai người; người chưa từng tham gia việc chia tiền chung; người làm nghề thiết kế sản phẩm hoặc nghiên cứu người dùng; người thân hoặc bạn thân của người phỏng vấn nếu muốn tránh thiên lệch.

**Vai (mỗi vai có đường đi riêng, phỏng vấn riêng):**

| Vai | Vì sao tách |
|---|---|
| Người giữ sổ (ghi và chốt tiền cho nhóm) | Đi qua cả ba giai đoạn, trải qua rõ nhất việc ghi, tính, nhắc và chốt |
| Thành viên (không giữ sổ) | Có góc nhìn khác về việc bị hỏi tiền, tin vào số cuối, riêng tư |

**Số lượng:**
- Brief yêu cầu 2 đến 3 người. Skill khuyến nghị ít nhất 5 người để dựng journey, mỗi vai từ 2 người. Chỉ có 1 đến 2 ngày nên v2 giảm mục tiêu.
- Đề xuất (cần xác nhận): tổng 4 người, gồm S01 (đã phỏng vấn, người giữ sổ và thành viên) và 3 buổi mới: ít nhất 1 người giữ sổ và ít nhất 1 thành viên không giữ sổ. Nếu chỉ kịp 2 đến 3 người thì dừng ở đó.
- Với ít hơn 5 người, mọi deliverable ghi "tạm thời".
- Loại nhóm: ưu tiên nhóm bạn bè (theo product-draft). Nếu người tham gia có kinh nghiệm với nhóm đồng nghiệp hoặc gia đình thì ghi nhận, không cần thêm buổi.
- Dừng khi các buổi mới không thêm điều gì mới.

**Cách tuyển:** mạng cá nhân, người đi chơi nhóm gần đây, nhóm cộng đồng. Chưa dùng nền tảng tuyển người. Chuẩn bị 1 người dự phòng.

**Đền đáp (cần xác nhận):** [chưa chọn].

**Screener** (hỏi về hành vi, không để lộ câu trả lời "đúng"):

| Screener question | Answer that qualifies | Answer that disqualifies |
|---|---|---|
| Chuyến đi chơi nhóm gần nhất của bạn là khi nào, đi mấy người, mấy ngày? | Trong ba tháng gần đây, 4 đến 8 người, từ hai ngày trở lên | Hơn ba tháng, hoặc chỉ hai người, hoặc đi trong ngày |
| Trong chuyến đó, khoản nào là của chung cả nhóm và ai đã trả trước? | Kể được ít nhất một khoản chung và người trả trước | Không có khoản chung, hoặc không nhớ |
| Chuyến đó, tiền được ghi và chia bằng cách nào? | Có một cách bất kỳ, kể cả "nhớ trong đầu" hoặc "không ghi" | Không tham gia việc chia tiền |
| Trong việc ghi và tính tiền của nhóm, bạn làm gì? | Có phần việc rõ (giữ sổ, hoặc là người được tính tiền cho) | Không biết nhóm tính tiền thế nào |
| Bạn đã dùng gì để ghi hoặc chia tiền nhóm (nhóm chat, bảng tính, app chia chi tiêu, ví hoặc app ngân hàng, không dùng gì)? | Bất kỳ lựa chọn nào; chỉ dùng để phân bổ mẫu cho mỗi cách làm | Không có. Việc loại người làm thiết kế sản phẩm hoặc nghiên cứu người dùng hỏi riêng khi liên hệ |

## 5. When and where: lịch và logistics

- **Hình thức:** gặp trực tiếp hoặc gọi video (cần xác nhận). Mỗi buổi khoảng 45 đến 60 phút, cách nhau khoảng 30 phút.
- **Vai trò:** một người phỏng vấn và một người ghi chú. Nếu làm một mình, ghi âm.
- **Công cụ:** công cụ gọi video hoặc máy ghi âm; mẫu ghi chú [_template.md](interviews/_template.md).
- **Lịch gợi ý cho 1 đến 2 ngày (cần xác nhận):**

| Khi nào | Việc |
|---|---|
| Ngày 1, buổi sáng | Heuristic evaluation (2 đến 3 giờ); rà bộ câu hỏi, thêm câu hỏi mất sóng vào R1 |
| Ngày 1, buổi chiều đến ngày 2, buổi sáng | 3 buổi phỏng vấn, mỗi buổi khoảng 60 phút, thêm 30 phút ghi chú sau buổi; buổi đầu tiên coi như pilot nếu người tham gia đúng tiêu chí |
| Ngày 2, buổi chiều | Tổng hợp theo thứ tự ở mục 3.3; cập nhật `assumptions.md` |

  Nếu chỉ có 1 ngày: làm heuristic evaluation và 2 buổi phỏng vấn, tổng hợp ghi "tạm thời".

**Đồng ý và dữ liệu** (theo [data-rules.md](../01-context/data-rules.md)):
- Trước buổi, nói rõ: mục đích nghiên cứu; sẽ ghi chú và ghi âm, xin phép trước; quyền bỏ qua câu hỏi hoặc dừng bất cứ lúc nào; ghi chú đã ẩn danh có thể được xử lý bằng công cụ AI.
- Không thu thập tên thật, số điện thoại, số tài khoản, tên ngân hàng hoặc ví, địa chỉ, ảnh khuôn mặt. Khi nhắc người khác trong nhóm, ghi "bạn A", "đồng nghiệp B".
- Khi cần cho xem ví dụ, dùng dữ liệu bịa. Không chụp hoặc quay sổ chi tiêu, tin nhắn hay màn hình thật.
- Ghi âm lưu trên máy cá nhân, ngoài thư mục project, chép xong thì xóa (tối đa 30 ngày). Không gửi cho người khác.
- Ghi chú ẩn danh (S01, S02...) lưu trong `02-research/interviews/`.

## 6. Readiness checklist

- [ ] Mục tiêu và ba giai đoạn đã được xác nhận
- [ ] Competitor research đã xem lại
- [ ] Research questions và method đã được duyệt
- [ ] Mỗi vai có đường đi riêng
- [ ] Tiêu chí, số lượng người và loại nhóm đã xác nhận
- [ ] Screener sẵn sàng
- [ ] Người tham gia đã hẹn lịch
- [ ] Lời mời và nội dung đồng ý sẵn sàng
- [ ] Công cụ ghi âm sẵn sàng
- [ ] Kế hoạch ẩn danh sẵn sàng
- [ ] Câu hỏi phỏng vấn đã tạo bằng `generate-interview-question`
- [ ] Câu hỏi về mất sóng đã có trong bộ câu hỏi (R1)
- [ ] Đã chọn app và việc cho heuristic evaluation
- [ ] Đã chạy pilot
