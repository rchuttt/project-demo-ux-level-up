# Research plan

| Field | Value |
|---|---|
| Type | Wiki |
| Version | v4 |
| Written by | AI, reviewed by user |
| Depends on | [Research-plan-v3.md](../archive/Research-plan-v3.md), [assumptions.md](../assumptions.md) |
| Created | 20/12/2026 |
| Last Updated | 26/12/2026 |

---

> v4: bản rút gọn của v3, chỉ giữ 5 mục. Chi tiết đầy đủ (coverage, screener, consent, heuristic evaluation từng việc) xem v3. Mục đánh dấu "cần xác nhận" là gợi ý của AI.

## 1. Research goal

Hiểu cách nhóm bạn bè 4–8 người đi chơi vài ngày hiện đang ghi, tính và chốt tiền, từ lúc ứng tiền đến lúc chuyển xong: làm gì, vì sao, chỗ nào khó, muốn khác điều gì.

Kết quả dùng để chốt: ghi chi tiêu ngay hay ghi bù, vai người giữ sổ, mô hình riêng tư, và tình huống khó nào đáng giải. Chỉ nghiên cứu cách làm hiện tại, không thiết kế sản phẩm mới.

## 2. Research questions

Mỗi câu phục vụ ít nhất một giả định High trong [assumptions.md](../assumptions.md). Competitor finding chỉ là giả thuyết từ review công khai, không phải bằng chứng.

| # | Research question | Method | Deliverable data it feeds | Decision it informs | Competitor finding (hypothesis) | Giả định High |
|---|---|---|---|---|---|---|
| R1 | Các khoản ứng tiền trong chuyến đi hiện được ghi lại như thế nào? | Interview (chính); heuristic evaluation chế độ máy bay (bổ sung) | Job steps và current flow; journey (hành động, nỗi đau); problems to solve | Ghi ngay hay ghi bù sau | Giới hạn số khoản mỗi ngày chặn việc ghi bù (Splitwise 16/40 review Google Play Mỹ); Settle Up được khen thêm khoản nhanh | A6, A10 |
| R2 | Ai giữ sổ chi tiêu của nhóm, và vai đó vận hành ra sao? | Interview, hỏi cả hai vai | Roles; JTBD (động lực, forces); journey từng vai | Vai người giữ sổ trong sản phẩm | Hai review Tricount trái hướng: người làm admin bị nghi ngờ, và người khen "không ai phải làm trưởng" | A9 |
| R3 | Nhóm chốt tiền cuối chuyến như thế nào? | Interview (chính); heuristic evaluation nợ chéo (bổ sung) | Job steps và current flow (nhánh, lỗi, cách xử lý); journey (nỗi đau); problems to solve (bước khó nhất, hậu quả) | Có đáng giải nợ chéo nhiều vòng không | Chưa có | A7, A12 |
| R4 | Nhóm trả tiền cho nhau như thế nào sau khi chốt? | Interview | Job steps (tool, thông tin vào ra, kết thúc thế nào); journey (touchpoint) | Có cần ghi nhận "đã trả" ngoài app hay không | Splitser 4/20 review chê không ghi nhận thanh toán ngoài app; thanh toán trong app chỉ chạy ở một số nước | A12 |
| R5 | User muốn cả nhóm thấy gì và giữ kín gì về chi tiêu của mình? | Interview (chính); heuristic evaluation xem ai thấy gì (bổ sung) | JTBD (cảm xúc, xã hội, lo ngại); journey (cảm xúc); problems to solve | Mô hình quyền xem; cân bằng riêng tư và minh bạch | Gần như không có dữ liệu đối thủ (3 review rải rác; 0/12 đối thủ có tính năng ẩn số người khác) | A13, A8 |
| R6 | Vì sao user dùng hoặc bỏ các công cụ ghi và chia tiền đã thử? | Interview (chính); heuristic evaluation dùng qua link không cần cài (bổ sung) | JTBD (lực kéo, lực đẩy, thói quen); current flow (tool); problems to solve (workaround) | Hình thức sản phẩm: web app không cần tài khoản có đáng làm không | Người rời Splitwise vì giới hạn miễn phí (6/40 Google Play Mỹ; 19/60 Trustpilot); khen và chê việc bắt buộc tài khoản | A4 |
| R7 | Bước nào trong việc ghi và chia tiền khó nhất với user? | Interview, tổng hợp từ các câu trên | Problems to solve (bước khó nhất, tần suất, hậu quả, workaround, điều muốn khác đi); journey (nỗi đau, cơ hội) | Tình huống khó nào đáng giải; thứ tự ưu tiên khi chọn hướng | Lời phàn nàn lặp lại ở đối thủ: giới hạn số khoản ghi (Splitwise 16/40), số cuối sai (Tricount 3/17, Splitwise 4/40), mất dữ liệu ở nhiều đối thủ | A7, A10 |
| R8 | Các khoản chi được ghi vào thời điểm nào? | Interview | Problems to solve (hậu quả của cách ghi); journey (cảm xúc cuối chuyến); JTBD (kết quả mong muốn) | Ghi ngay hay ghi bù sau; có đáng thiết kế quanh việc ghi nhanh không | Không có dữ liệu đối thủ về tác động lên không khí nhóm | A8, A6 |
| R9 | Nhóm tin con số cuối cùng dựa vào đâu? | Interview (chính); heuristic evaluation giải thích số cuối (bổ sung) | Problems to solve (hậu quả khi nghi ngờ số); journey (nỗi đau) | Có cần màn giải thích vì sao mình phải trả người đó không | Số cuối sai gây nghi ngờ ở Tricount (3/17 Trustpilot) và Splitwise (4/40) | A19 |

## 3. Methodology

- **Phỏng vấn (chính):** mỗi buổi khoảng 45 đến 60 phút, nhờ người tham gia kể lại chuyến đi gần nhất theo thứ tự thời gian (trước, trong, sau chuyến). Có ghi âm nếu được đồng ý, ghi chú ẩn danh (S01, S02...). Câu hỏi cụ thể xem [Interview questions](Interview-questions-v3.md).
- **Dùng thử app có sẵn (bổ sung):** tự dùng thử 3 đến 4 app chia tiền trên điện thoại (cần xác nhận: Spliit, Kittysplit, Settle Up, Splitwise), khoảng 2 đến 3 giờ. Xem app làm gì với nợ chéo, ai thấy gì, mất mạng, và có dùng được qua link không cần cài. Chỉ cho "có tín hiệu từ dùng thử", không kết luận Đúng hoặc Sai.
- **Chưa làm lượt này:** usability test (cần prototype), survey, quan sát một chuyến thật. Các giả định cần những cách này (tốc độ ghi "vài giây", niềm tin vào số cuối) giữ trạng thái "chưa kiểm tra".
- **Dữ liệu:** không thu thập tên thật, số điện thoại, số tài khoản; ví dụ dùng số liệu bịa (theo [data-rules.md](../../standard/data-rules.md)).

## 4. Who

- **Đối tượng:** người đi chơi nhóm qua đêm từ 2 ngày trở lên trong 3 tháng gần đây, nhóm 4–8 người, tuổi 18–35, có chung ít nhất một khoản chi và có người ứng tiền. Loại trừ: người làm thiết kế sản phẩm hoặc nghiên cứu người dùng, chuyến chỉ hai người.
- **Hai vai:** người giữ sổ (ghi và chốt tiền cho nhóm) và thành viên không giữ sổ.
- **Số lượng:** 4 người (cần xác nhận), gồm S01 đã có và 3 buổi mới, ít nhất 1 người giữ sổ và 1 thành viên. Dưới 5 người nên mọi kết quả ghi "tạm thời".
- **Cách tuyển:** mạng cá nhân, người vừa đi chơi nhóm, nhóm cộng đồng; có 1 người dự phòng.
- **Phần thưởng:** chưa chọn (cần xác nhận).

## 5. Steps và timeline

Từ 19/12 đến 23/12/2026.

| Ngày | Việc | Kết quả |
|---|---|---|
| 19/12 | Chuẩn bị: research plan, câu hỏi phỏng vấn, kế hoạch pilot (đã có bản nháp) | Plan và câu hỏi bản nháp |
| 20/12 | Chốt research questions, plan và câu hỏi; dùng thử app (2 đến 3 giờ); tuyển người và hẹn lịch; chạy pilot nếu có người phù hợp | Plan và câu hỏi chốt; ghi chú dùng thử; lịch phỏng vấn |
| 21/12 | Phỏng vấn buổi 1 (và buổi 2 nếu kịp), ghi chú ngay sau buổi | S02 (và S03) |
| 22/12 | Phỏng vấn các buổi còn lại, ghi chú; kiểm trường còn trống, hẹn hỏi bổ sung ngắn nếu cần | S03, S04; danh sách chỗ thiếu |
| 23/12 | Tổng hợp: bước theo từng vai, bước chung và biến thể, jobs to be done, journey, user flow hiện tại; cập nhật trạng thái giả định trong `assumptions.md` | Tổng hợp nghiên cứu, `assumptions.md` đã cập nhật |

Nếu thiếu người hoặc thiếu thời gian: giữ ít nhất 2 buổi phỏng vấn mới và ghi mọi kết quả là "tạm thời". Dừng phỏng vấn sớm nếu các buổi mới không thêm điều gì mới.
