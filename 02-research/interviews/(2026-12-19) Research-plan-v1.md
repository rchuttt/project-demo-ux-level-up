# Research plan

**Type:** Wiki

**Version:** v1

**Status:** Draft

**Written by:** AI

**Depends on:** [(2026-12-18) Competitor-findings-v4.md](../competitors/%282026-12-18%29%20Competitor-findings-v4.md), [(2026-12-18) Competitor-evaluation-v3.md](../competitors/%282026-12-18%29%20Competitor-evaluation-v3.md), [(2026-12-18) Competitor-list-v4.md](../competitors/%282026-12-18%29%20Competitor-list-v4.md), [(2026-12-18) Competitor-research-report-v1.md](../competitors/%282026-12-18%29%20Competitor-research-report-v1.md), [assumptions.md](../assumptions.md), [brief.md](../../01-context/original/brief.md), [context.md](../../01-context/original/context.md), [product-draft.md](../../01-context/product-draft.md), [data-rules.md](../../01-context/data-rules.md)

**Created:** 19/12/2026

**Last Updated:** 19/12/2026

---

> Bản draft cho người dùng chỉnh. Mọi mục đánh dấu "cần xác nhận" là gợi ý của AI, chưa phải quyết định. Chưa có phỏng vấn nên chưa có dữ liệu từ người dùng thật. Câu hỏi phỏng vấn cụ thể nằm ở bước sau, skill `generate-interview-question`.

## 1. Goals

**Hoạt động được nghiên cứu:** chia tiền khi cả nhóm đi chơi chung vài ngày, chia thành ba giai đoạn (cần xác nhận):

| Giai đoạn | Bắt đầu | Kết thúc | Ví dụ nội dung |
|---|---|---|---|
| Before (trước chuyến) | Nhóm bắt đầu lên kế hoạch | Ngày khởi hành | Đặt cọc, mua vé hoặc phòng trả trước, ai trả, thỏa thuận cách chia |
| During (trong chuyến) | Ngày khởi hành | Ngày về | Ai trả tại chỗ, ai ghi, ghi ở đâu và lúc nào, khoản bị sót |
| After (sau chuyến) | Ngày về | Tất cả đã chuyển xong | Cộng tổng, chia lại, chuyển tiền, tranh cãi, nợ chưa trả |

**Mục tiêu (cần xác nhận):** hiểu cách nhóm bạn bè 4–8 người đi chơi vài ngày hiện đang ghi, tính và chốt tiền, từng bước từ lúc ứng tiền đến lúc chuyển xong. Bao gồm lý do làm như vậy, chỗ khó, và điều user muốn khác.

**Quyết định cần thông tin từ nghiên cứu này:**
- Hình thức ghi chi tiêu nào hợp với nhóm: ghi ngay lúc phát sinh hay ghi bù sau, và ai ghi (giả định lớn nhất trong [product-draft.md](../../01-context/product-draft.md)).
- Vai người giữ sổ trong sản phẩm, vì quyết định hình thức giải pháp (A9).
- Mô hình riêng tư: ai được thấy gì, kể cả với người giữ sổ (A13), cân với nhu cầu minh bạch (A8).
- Tình huống khó nào đáng giải: riêng tư, nợ chéo nhiều vòng, hay tình huống khác nhóm thực sự gặp.

**Phạm vi:** chỉ trạng thái hiện tại. Luồng của sản phẩm tương lai thiết kế sau, từ concept được chọn.

## 2. Research questions

Competitor research chỉ cho giả thuyết từ review công khai, không phải bằng chứng ([báo cáo](../competitors/%282026-12-18%29%20Competitor-research-report-v1.md), mục 5). Cột "Giả định" trỏ về mã trong [assumptions.md](../assumptions.md).

| # | Research question | Phase | Priority | Deliverable data it feeds | Decision it informs | Competitor finding (hypothesis) | Giả định |
|---|---|---|---|---|---|---|---|
| R1 | Trong chuyến đi gần nhất, mỗi khoản ứng tiền được ghi lại (hoặc không) ở đâu, lúc nào, do ai, và điều gì khiến khoản bị bỏ sót? | During | Core | Job steps và current flow; journey (hành động, nỗi đau); problems to solve | Ghi ngay hay ghi bù sau | Giới hạn số khoản mỗi ngày chặn việc ghi bù (Splitwise 16/40 review Google Play Mỹ); Settle Up được khen thêm khoản nhanh | A6, A8, A10 |
| R2 | Ai trong nhóm giữ sổ chi tiêu, vì sao user nhận vai đó, và những người còn lại tham gia hay kiểm tra việc ghi như thế nào? | During | Core | Roles; JTBD (động lực, forces); journey từng vai | Vai người giữ sổ trong sản phẩm; ai được sửa hoặc xóa khoản đã ghi | Hai review Tricount trái hướng: người làm admin bị nghi ngờ khi số khác nhau, và người khen "không ai phải làm trưởng"; 6 review ở 4 đối thủ chê quyền sửa quá mở hoặc quá chặt | A9, A18 |
| R3 | Cuối chuyến, nhóm cộng tổng và chốt tiền từng bước thế nào, mất bao lâu, chỗ nào sai, phải làm lại hoặc gây tranh cãi? | After | Core | Job steps và current flow (nhánh, lỗi, cách xử lý); journey (nỗi đau); problems to solve (bước khó nhất, hậu quả) | Có đáng giải nợ chéo nhiều vòng không | Số cuối sai gây nghi ngờ ở Tricount (3/17 Trustpilot) và Splitwise (4/40) | A7, A12, A19 |
| R4 | Nhóm trả nhau bằng cách nào (tiền mặt, chuyển khoản, app) và việc "đã trả" được xác nhận ra sao? | After | Core | Job steps (tool, thông tin vào ra, kết thúc thế nào); journey (touchpoint) | Có cần ghi nhận "đã trả" ngoài app hay không | Splitser 4/20 review chê không ghi nhận thanh toán ngoài app; thanh toán trong app chỉ chạy ở một số nước | A15, A5 |
| R5 | Trước chuyến, khoản nào được trả trước (đặt cọc, vé, phòng), ai trả, và nhóm thống nhất cách chia ra sao? | Before | Core | Job steps (trigger, tác nhân); JTBD (tình huống); journey giai đoạn đầu | Chuyến đi bắt đầu ghi từ lúc nào, và ai quyết định cách chia | Chưa có | A6, A14 |
| R6 | User muốn cả nhóm thấy gì và giữ kín gì về chi tiêu của mình, và hiện đã xử lý chuyện này ra sao? | Across | Core | JTBD (cảm xúc, xã hội, lo ngại); journey (cảm xúc); problems to solve | Mô hình quyền xem; cân bằng riêng tư và minh bạch | Gần như không có dữ liệu đối thủ (3 review rải rác; 0/12 đối thủ có tính năng ẩn số người khác) | A13, A8 |
| R7 | User đã dùng công cụ nào để ghi và chia tiền (nhóm chat, bảng tính, app chia tiền, ví, không gì cả), vì sao dùng, và vì sao bỏ? | Across | Supporting | JTBD (lực kéo, lực đẩy, thói quen); current flow (tool); problems to solve (workaround) | Hình thức sản phẩm: web app không cần tài khoản có đáng làm không | Người rời Splitwise vì giới hạn miễn phí và chuyển sang app khác (6/40 Google Play Mỹ; 19/60 Trustpilot); khen và chê việc bắt buộc tài khoản | A1, A2, A3, A4, A16, A17 |
| R8 | Khi cách chia khác nhau (chia theo món, một người vắng một phần chuyến, một người mời cả bữa), điều gì làm nhóm dễ chịu hoặc khó chịu, và việc này khác nhau thế nào giữa bạn bè, đồng nghiệp, gia đình? | Across | Supporting | Problems to solve (tần suất, hậu quả); JTBD (xã hội); persona | Có nên đưa chia theo món và các trường hợp lẻ vào phạm vi | Chỉ Splitkaro làm rõ chia theo món (1/12 đối thủ); dữ liệu yếu, không có nghĩa nhu cầu thấp | A11, A14 |
| R9 | Ở từng giai đoạn, bước nào khó, tốn công hoặc gây khó chịu nhất với cách làm hiện tại, user đã xử lý ra sao, và user muốn điều gì khác đi? | Across | Core | Problems to solve (bước khó nhất, tần suất, hậu quả, workaround, điều muốn khác đi); journey (nỗi đau, cơ hội) | Tình huống khó nào đáng giải; thứ tự ưu tiên khi chọn hướng | Lời phàn nàn lặp lại ở đối thủ: giới hạn số khoản ghi (Splitwise 16/40 review Google Play Mỹ), số cuối sai (Tricount 3/17, Splitwise 4/40), mất dữ liệu ở nhiều đối thủ | A7, A10, A19 |

**Kế hoạch giữ mở (khoảng 25%):** bốn nhóm điều chưa biết mà cuộc phỏng vấn cần để ngỏ, và competitor research không phủ.
- Vai khác ngoài người giữ sổ và thành viên (ví dụ người trả giúp cả nhóm, người đi nhờ).
- Cách làm mà `assumptions.md` và bảng cách làm trong [context.md](../../01-context/original/context.md) chưa có (context.md khuyên tự tìm thêm ít nhất hai cách).
- Khoản chi hoặc tình huống ngoài bảy tình huống khó trong context.md.
- Điều bất ngờ về cảm xúc: ngại, nể, mời, không muốn tính.

**Coverage 1: deliverable data và câu hỏi**

| Deliverable data | Research question # |
|---|---|
| Job steps và current user flow | R1, R3, R4, R5 |
| User journey | R1, R3, R4, R5, R6, R9 |
| Jobs to be done | R2, R5, R6, R7 |
| Problems to solve | R1, R3, R6, R7, R8, R9 |

**Coverage 2: giai đoạn và câu hỏi**

| Phase | Research question # (ít nhất một core) |
|---|---|
| Before | R5 (core) |
| During | R1, R2 (core) |
| After | R3, R4 (core) |
| Across | R6, R9 (core), R7, R8 |

**Giả định không thể kiểm bằng phỏng vấn (cần phương pháp khác):** phỏng vấn chỉ thu điều người ta nói. Các phần sau cần quan sát hoặc dùng thử:
- A10: "vài giây", lúc khuya, đang di chuyển, mất sóng. Dùng heuristic evaluation hoặc usability test.
- A4 phần "phải cài app": heuristic evaluation (mở app qua link).
- A19, A12: usability test với kết quả nợ chéo.
- A5 (app ngân hàng, ví): hỏi trong R7, nhưng nhóm ví chưa được phân tích trong competitor research.

## 3. Participants

Mọi mục trong phần này là gợi ý, cần xác nhận. Nhóm người dùng đã chọn ở [product-draft.md](../../01-context/product-draft.md): nhóm bạn bè đi chơi vài ngày, 4–8 người, 18–35 tuổi, thường có người giữ sổ.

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
- Brief yêu cầu 2 đến 3 người. Để dựng journey, skill khuyến nghị ít nhất 5 người, mỗi vai từ 2 người.
- Đề xuất (cần xác nhận): 5 người, gồm 3 người giữ sổ và 2 thành viên. Nếu chỉ làm 2 đến 3 người thì mọi deliverable ghi "tạm thời".
- Loại nhóm: ưu tiên nhóm bạn bè (theo product-draft). Nếu muốn kiểm A14, thêm ít nhất một người có kinh nghiệm với nhóm đồng nghiệp hoặc gia đình.
- Dừng khi các buổi mới không thêm điều gì mới.

**Nguồn tuyển:** mạng cá nhân, người đi chơi nhóm gần đây, nhóm cộng đồng. Phần thưởng (cần xác nhận): [chưa chọn]. Chuẩn bị 1 đến 2 người dự phòng.

**Screener** (hỏi về hành vi, không để lộ câu trả lời "đúng"):

| Screener question | Answer that qualifies | Answer that disqualifies |
|---|---|---|
| Chuyến đi chơi nhóm gần nhất của bạn là khi nào, đi mấy người, mấy ngày? | Trong ba tháng gần đây, 4 đến 8 người, từ hai ngày trở lên | Hơn ba tháng, hoặc chỉ hai người, hoặc đi trong ngày |
| Trong chuyến đó, khoản nào là của chung cả nhóm và ai đã trả trước? | Kể được ít nhất một khoản chung và người trả trước | Không có khoản chung, hoặc không nhớ |
| Chuyến đó, tiền được ghi và chia bằng cách nào? | Có một cách bất kỳ, kể cả "nhớ trong đầu" hoặc "không ghi" | Không tham gia việc chia tiền |
| Trong việc ghi và tính tiền của nhóm, bạn làm gì? | Có phần việc rõ (giữ sổ, hoặc là người được tính tiền cho) | Không biết nhóm tính tiền thế nào |
| Bạn đã dùng gì để ghi hoặc chia tiền nhóm (nhóm chat, bảng tính, app chia chi tiêu, ví hoặc app ngân hàng, không dùng gì)? | Bất kỳ lựa chọn nào; chỉ dùng để phân bổ mẫu cho mỗi cách làm | Không có. Việc loại người làm thiết kế sản phẩm hoặc nghiên cứu người dùng hỏi riêng khi liên hệ |

## 4. Logistics

- **Hình thức:** gặp trực tiếp hoặc gọi video (cần xác nhận). Mỗi buổi khoảng 45 đến 60 phút, cách nhau khoảng 30 phút.
- **Vai trò:** một người phỏng vấn và một người ghi chú. Nếu làm một mình, ghi âm.
- **Công cụ:** công cụ gọi video hoặc máy ghi âm; mẫu ghi chú [_template.md](_template.md).
- **Lịch:** [chưa chọn]. Mẫu: buổi 1 và 2 là pilot, các buổi sau làm theo lịch, giữ một khung dự phòng.

**Đồng ý và dữ liệu** (theo [data-rules.md](../../01-context/data-rules.md)):
- Trước buổi, nói rõ: mục đích nghiên cứu; sẽ ghi chú và ghi âm, xin phép trước; quyền bỏ qua câu hỏi hoặc dừng bất cứ lúc nào; ghi chú đã ẩn danh có thể được xử lý bằng công cụ AI.
- Không thu thập tên thật, số điện thoại, số tài khoản, tên ngân hàng hoặc ví, địa chỉ, ảnh khuôn mặt. Khi nhắc người khác trong nhóm, ghi "bạn A", "đồng nghiệp B".
- Khi cần cho xem ví dụ, dùng dữ liệu bịa. Không chụp hoặc quay sổ chi tiêu, tin nhắn hay màn hình thật.
- Ghi âm lưu trên máy cá nhân, ngoài thư mục project, chép xong thì xóa (tối đa 30 ngày). Không gửi cho người khác.
- Ghi chú ẩn danh (S01, S02...) lưu trong `02-research/interviews/`.

## 5. Interview flow

Cùng thứ tự cho mọi buổi, khoảng 58 phút. Chỉ là cấu trúc; lời và câu hỏi cụ thể do `generate-interview-question` tạo.

| Part | Time | Purpose |
|---|---|---|
| Mở đầu | 5 phút | Giới thiệu mục đích, xin phép ghi âm, nhắc quyền dừng |
| Khởi động và tổng quan | 5 phút | Nhóm, chuyến gần nhất, vai của người tham gia |
| Kể lại chuyến gần nhất theo thời gian | 30 phút | Đi qua before, during, after: từng bước, ai làm, dùng gì, thông tin vào ra, khi sai thì xử lý ra sao (R1 đến R5) |
| Việc cần làm và chỗ khó | 10 phút | Điều user muốn khác, riêng tư, cách chia khác nhau (R6, R8), cách dùng công cụ và lý do bỏ (R7) |
| Nhắc lại tóm tắt | 5 phút | Người phỏng vấn tóm tắt các bước, người tham gia sửa |
| Kết thúc | 3 phút | Cảm ơn, hỏi điều chưa nói, ai khác nên nói chuyện |

Điều chỉnh tỉ lệ nếu cần: phần kể lại chuyến chiếm nhiều nhất vì quyết định nằm ở các bước ghi và chốt tiền.

## 6. Pilot, notes and synthesis

**Pilot (sau khi đã có câu hỏi phỏng vấn):** chạy một buổi với đồng nghiệp hoặc, tốt hơn, một người đúng tiêu chí. Bấm giờ từng phần và kiểm tra mẫu ghi chú điền được. Mục tiêu nghiên cứu không đổi giữa chừng.

**Ghi chú:** mỗi người một file `S01.md`, `S02.md`... ẩn danh theo mẫu [_template.md](_template.md): vai, loại nhóm, chuyến được nhắc tới, các bước theo thứ tự, trích dẫn nguyên văn khi có thể, điều quan sát được, điều bất ngờ.

**Kiểm tra đủ dữ liệu:** trong vòng một ngày sau buổi, đánh dấu trường còn trống (bước nào chưa có, vai nào chưa có đường đi) và hẹn hỏi bổ sung ngắn.

**Tổng hợp theo thứ tự:**
1. Danh sách bước theo từng vai.
2. Bước chung và các biến thể.
3. Jobs to be done: "Khi [tình huống], tôi muốn [động lực], để [kết quả]".
4. Journey hiện tại ([journey-map.md](../../03-define/journey-map.md)).
5. User flow hiện tại, có nhánh.

Mọi ô có source ID. Ô nào chưa có thì ghi "chưa có dữ liệu". Kết quả phỏng vấn mới được cập nhật trạng thái giả định (Đúng hoặc Sai kèm source ID) trong `assumptions.md`.

## 7. Readiness checklist

- [ ] Mục tiêu và ba giai đoạn đã được xác nhận
- [ ] Competitor research đã xem lại
- [ ] Research questions đã được duyệt
- [ ] Mỗi vai có đường đi riêng
- [ ] Tiêu chí, số lượng người và loại nhóm đã xác nhận
- [ ] Screener sẵn sàng
- [ ] Người tham gia đã hẹn lịch
- [ ] Lời mời và nội dung đồng ý sẵn sàng
- [ ] Công cụ ghi âm sẵn sàng
- [ ] Kế hoạch ẩn danh sẵn sàng
- [ ] Câu hỏi phỏng vấn đã tạo bằng `generate-interview-question`
- [ ] Đã chạy pilot
