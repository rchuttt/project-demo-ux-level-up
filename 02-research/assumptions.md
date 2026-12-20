# Assumptions

**Type:** Wiki

**Version:** v2

**Written by:** AI

**Depends on:** 01-context/original/context.md, 01-context/original/brief.md, [(2026-12-18) Competitor-research-report-v1.md](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), [(2026-12-18) Competitor-findings-v4.md](archive/%282026-12-18%29%20Competitor-findings-v4.md), [(2026-12-18) Competitor-evaluation-v3.md](archive/%282026-12-18%29%20Competitor-evaluation-v3.md)

**Created:** 12/12/2026

**Last Updated:** 20/12/2026

---

> V1: Giả thuyết khởi điểm lấy từ `01-context/original/context.md` và `01-context/original/brief.md`. Chưa phải sự thật, cần kiểm tra bằng phỏng vấn.
>
> V2: Update thêm Assumption dựa trên competitor research.

## Cách chấm Priority

Priority cho biết giả định nào nên kiểm tra sớm trong nghiên cứu. Điểm Impact và Bằng chứng trong các bảng bên dưới là điểm AI gợi ý, chờ người dùng duyệt.

**Priority score = Impact + Bằng chứng** (từ 2 đến 6).

### 1. Impact

Câu hỏi để chấm: nếu giả định này sai thì điều gì phải đổi?

| Điểm | Định nghĩa | Nếu sai thì |
|---|---|---|
| **3 (Cao)** | Là nền của vấn đề, người dùng hoặc hình thức giải pháp | Phải đổi nhóm người dùng, vấn đề cần giải hoặc hướng sản phẩm |
| **2 (Vừa)** | Quyết định một tính năng hoặc một tình huống khó cụ thể | Phải đổi hoặc bỏ tính năng đó, hướng chung vẫn giữ |
| **1 (Thấp)** | Chi tiết bổ trợ, chỉ ảnh hưởng cách trình bày hoặc thứ tự ưu tiên | Chỉ chỉnh nhỏ, không đổi phạm vi |

### 2. Bằng chứng (mức bất định)

Điểm càng cao thì càng ít bằng chứng, nên càng cần kiểm tra. Tín hiệu từ competitor research chỉ tính là bằng chứng gián tiếp, chưa phải bằng chứng từ người dùng của project.

| Điểm | Mức |
|---|---|
| 3 | Chưa có dữ liệu, hoặc các nguồn mâu thuẫn nhau (ví dụ A8 và A13) |
| 2 | Có tín hiệu gián tiếp (competitor research) hoặc chỉ 1 nguồn phỏng vấn |
| 1 | Từ 2 nguồn phỏng vấn trở lên cùng chiều (S01, S02...) |

### 3. Quy đổi và quy tắc

| Điểm | Priority |
|---|---|
| 5 đến 6 | **High**: đưa vào phỏng vấn đầu tiên |
| 4 | **Medium**: hỏi nếu còn thời gian, hoặc chỉ cần thêm một câu trong buổi đã có |
| 2 đến 3 | **Low**: để sau hoặc bỏ qua |

- Giả định chỉ nhằm xác nhận một quyết định đã chốt thì hạ một mức.
- Chi phí kiểm tra không cộng vào điểm, chỉ dùng để chọn cách làm. Nếu rẻ (thêm một câu vào buổi phỏng vấn sắp có) thì hỏi luôn, kể cả khi điểm thấp. Nếu đắt (cần prototype, survey hoặc tuyển thêm người) thì chỉ làm khi điểm cao.

## Giả định về cách mọi người đang làm

| # | Giả định | Impact | Bằng chứng | Priority | Nguồn giả định | Quote từ tài liệu gốc | Phương pháp / cách kiểm tra |
|---|---|---|---|---|---|---|---|
| A1 | Nhóm chat là cách phổ biến, nhưng tin trôi mất khó cộng lại cuối chuyến | 1 | 3 | Medium (4) | [context.md](../01-context/original/context.md) | "Tin trôi mất, khó cộng lại cuối chuyến" (mục 2, bảng cách làm) | Phỏng vấn: hỏi chuyến gần nhất ghi khoản chi ở đâu, cuối chuyến có phải lục lại tin nhắn không |
| A2 | Ghi chú / bảng tính của một người: người khác không thấy ngay | 1 | 3 | Medium (4) | [context.md](../01-context/original/context.md) | "Một người nhập hết, người khác không thấy ngay" (mục 2, bảng cách làm) | Phỏng vấn: ai giữ ghi chú hoặc bảng tính, người khác xem được lúc nào |
| A3 | Nhớ trong đầu chỉ ổn với chuyến nhỏ (chưa rõ "nhỏ" là mấy người) | 1 | 3 | Medium (4) | [context.md](../01-context/original/context.md) | "Đỡ phiền khi chuyến đi nhỏ" và "Nhóm nhỏ đến mức nào thì cách này còn ổn? [to confirm]" (mục 2, bảng cách làm) | Phỏng vấn: hỏi chuyến gần nhất bao nhiêu người, có nhớ nổi không; so sánh cách làm giữa chuyến nhỏ và chuyến đông |
| A4 | App chia chi tiêu có sẵn khó được cả nhóm dùng vì phải cài và tạo tài khoản (chưa chắc người dùng đã thử rồi bỏ) | 3 | 3 | High (6) | [context.md](../01-context/original/context.md) | "Mọi người phải cài và tạo tài khoản" và "Vì sao người bạn phỏng vấn đã thử rồi bỏ? [to confirm]" (mục 2, bảng cách làm) | Phỏng vấn: đã thử app nào, bỏ ở bước nào; usability test bước tham gia nhóm trên prototype |
| A5 | App ngân hàng / ví điện tử ít hỗ trợ ghi khoản chi trong chuyến | 1 | 3 | Medium (4) | [context.md](../01-context/original/context.md) | "Ít hỗ trợ ghi lại khoản chi trong chuyến" (mục 2, bảng cách làm) | Phỏng vấn: có dùng app ngân hàng / ví để ghi khoản chi nhóm không; nhóm tự xem thử tính năng của app (desk check) |

## Giả định về vấn đề và nhu cầu

| # | Giả định | Impact | Bằng chứng | Priority | Nguồn giả định | Quote từ tài liệu gốc | Phương pháp / cách kiểm tra |
|---|---|---|---|---|---|---|---|
| A6 | Trong chuyến đi, mỗi người đều có lúc ứng tiền, nhưng hiếm khi ai ghi lại | 3 | 3 | High (6) | [brief.md](../01-context/original/brief.md) | "mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ và vé, nhưng hiếm khi ai ghi lại" (Problem statement) | Phỏng vấn: kể lại chuyến gần nhất ai ứng tiền, có ghi lại không; có thể bổ sung survey ngắn để đếm tỷ lệ |
| A7 | Tính tiền cuối chuyến mất nhiều thời gian và dễ gây bất đồng | 3 | 3 | High (6) | [brief.md](../01-context/original/brief.md) | "việc tính xem ai đã trả gì và ai còn nợ ai thường mất nhiều thời gian và dễ gây bất đồng" (Problem statement) | Phỏng vấn: kể lại lần chốt tiền gần nhất (mất bao lâu, có tranh cãi không, kết thúc ra sao) |
| A8 | Ghi chi tiêu ngay khi phát sinh giúp chốt nợ nhanh và giữ không khí chuyến đi | 3 | 3 | High (6) | [brief.md](../01-context/original/brief.md) | "giúp ghi chi tiêu ngay khi phát sinh, chia tiền minh bạch và chốt nợ nhanh, cả nhóm sẽ bớt phải tính toán và giữ được không khí của chuyến đi" (Problem statement) | Phỏng vấn: so sánh chuyến có ghi ngay với chuyến chỉ chốt cuối; sau này usability test xem ghi ngay có làm phiền không |
| A9 | Thường có một "người giữ sổ" đứng ra ghi và chốt | 3 | 3 | High (6) | [brief.md](../01-context/original/brief.md) | "người giữ sổ muốn chia đúng theo món" (Scenarios); "Người giữ sổ tìm lại khoản chi bằng cách nào?" ([context.md](../01-context/original/context.md), mục 2) | Phỏng vấn: hỏi ai là người ghi và chốt trong các chuyến gần đây; có thể bổ sung survey để đếm |
| A10 | Người ứng tiền cần ghi trong vài giây, kể cả lúc khuya hoặc đang di chuyển | 3 | 2 | High (5) | [brief.md](../01-context/original/brief.md) | "Khi một người ứng tiền taxi lúc nửa đêm, họ muốn ghi khoản đó trong vài giây để không quên." (Scenarios) | Phỏng vấn: hỏi bối cảnh lúc ứng tiền (ở đâu, mấy giờ, có mạng không); usability test đo thời gian ghi một khoản trên prototype |
| A11 | Nhóm cần chia theo món, không chỉ chia đều | 1 | 3 | Medium (4) | [brief.md](../01-context/original/brief.md) | "Khi cả nhóm ăn chung nhưng mỗi người gọi món khác nhau, người giữ sổ muốn chia đúng theo món, để không ai phải trả phần của người khác." (Scenarios) | Phỏng vấn: kể các khoản chi mà không phải ai cũng dùng; survey ngắn đếm tần suất chia đều và chia không đều |
| A12 | Người giữ sổ muốn thấy ai nợ ai và chuyển tiền một lần là xong | 3 | 2 | High (5) | [brief.md](../01-context/original/brief.md) | "Khi về đến nhà, người giữ sổ muốn thấy ai còn nợ ai và chuyển tiền một lần là xong, để nhóm không phải nhắn tin qua lại nhiều vòng." (Scenarios) | Phỏng vấn: hỏi cách chốt và chuyển tiền hiện tại; usability test màn kết quả trên prototype |
| A13 | Có người không muốn cả nhóm thấy toàn bộ chi tiêu của mình | 3 | 3 | High (6) | [brief.md](../01-context/original/brief.md) | "Khi một người không muốn cả nhóm thấy toàn bộ chi tiêu của mình, họ muốn xem được phần của mình mà không lộ phần của người khác." (Scenarios) | Phỏng vấn tình huống: có khoản chi nào bạn không muốn cả nhóm thấy không; sau này concept test cách hiển thị phần riêng |
| A14 | Vấn đề giống nhau ở bạn bè, đồng nghiệp và gia đình (context.md cho rằng mỗi loại nhóm có kỳ vọng khác nhau) | 1 | 3 | Medium (4) | [brief.md](../01-context/original/brief.md) | "Người dùng có thể là bạn bè, đồng nghiệp hoặc gia đình." ([brief.md](../01-context/original/brief.md)); "cùng một cách chia có thể hợp với nhóm này nhưng làm nhóm khác khó chịu" ([context.md](../01-context/original/context.md), mục 1) | Phỏng vấn người ở nhiều loại nhóm khác nhau rồi so sánh câu trả lời giữa các loại nhóm |

## Giả định mới từ competitor research

Đề xuất từ [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), mục 5.2 (mã N1 đến N5 trong report). Tín hiệu lấy từ review công khai của app chia tiền nhóm, chưa phải bằng chứng từ người dùng của project, nên điểm Bằng chứng là 2. Report chỉ ghi số lượng review, không có câu trích nguyên văn, nên cột Quote để trống.

| # | Giả định | Impact | Bằng chứng | Priority | Nguồn giả định | Quote từ tài liệu gốc | Phương pháp / cách kiểm tra |
|---|---|---|---|---|---|---|---|
| A15 | Nhóm trả nhau bằng tiền mặt hoặc chuyển khoản ngoài app, nên cần ghi "đã trả" mà không đi qua thanh toán trong app | 2 | 2 | Medium (4) | [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), N1: Splitser 4/20 review, Splitwise 2/40 | Chưa có quote | Phỏng vấn: hỏi trả nhau bằng cách nào, có nhờ app thanh toán không |
| A16 | Người dùng sẽ bỏ app khi bị giới hạn ghi chi tiêu và chuyển sang app miễn phí | 1 | 2 | Low (3) | [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), N2: Splitwise 6/40 review Google Play Mỹ, 19/60 review Trustpilot | Chưa có quote | Phỏng vấn: có từng bỏ app vì giới hạn hoặc quảng cáo không; chỉ hỏi với người đã dùng app chia tiền |
| A17 | Người dùng thích trả một lần cho cả nhóm hơn thuê bao | 1 | 2 | Low (3) | [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), N3: review của Splid, Kittysplit, Settle Up | Chưa có quote | Phỏng vấn hoặc survey ngắn về mức sẵn lòng trả và cách trả; có thể để sau khi chốt hướng sản phẩm |
| A18 | Nhóm muốn kiểm soát ai được sửa hoặc xóa khoản đã ghi (có thể chỉ người ghi hoặc người giữ sổ) | 2 | 2 | Medium (4) | [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), N4: 6 review ở 4 đối thủ chê cả quá mở lẫn khóa quá chặt | Chưa có quote | Phỏng vấn tình huống: có từng ghi sai hoặc bị sửa khoản không, ai nên được sửa; concept test các mức quyền |
| A19 | Người dùng chỉ tin số cuối khi xem được vì sao mình phải trả cho người đó | 3 | 2 | High (5) | [Competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md), N5: Tricount 3/17 và Splitwise 4/40 review nói số sai gây nghi ngờ | Chưa có quote | Phỏng vấn: có từng nghi ngờ số tiền phải trả không, làm gì để kiểm lại; usability test màn chi tiết khoản nợ |

Nguồn giả định: [context.md](../01-context/original/context.md) / [brief.md](../01-context/original/brief.md) / [competitor research report](competitors/%282026-12-18%29%20Competitor-research-report-v1.md).

## Bảng priority để nghiên cứu trước

Chỉ liệt kê giả định mức **High** (điểm 5 đến 6, Impact + Bằng chứng), xếp theo điểm giảm dần. Giả định Medium và Low xem trong các bảng giả định ở trên. Các giả định cùng điểm xếp theo mã, không phải theo thứ tự ưu tiên giữa chúng.

| Điểm | Priority | # | Giả định (rút gọn) | Impact | Bằng chứng | Ghi chú khi nghiên cứu |
|---|---|---|---|---|---|---|
| 6 | **High** | A4 | Phải cài app và tạo tài khoản nên app có sẵn khó được cả nhóm dùng | 3 | 3 | Phần "phải cài" kiểm thêm bằng dùng thử app qua link, không cài |
| 6 | **High** | A6 | Ai cũng có lúc ứng tiền nhưng hiếm khi ai ghi lại | 3 | 3 | Hỏi trong phần kể lại chuyến gần nhất |
| 6 | **High** | A7 | Tính tiền cuối chuyến mất thời gian, dễ bất đồng | 3 | 3 | Hỏi lần chốt tiền gần nhất: mất bao lâu, có tranh cãi không |
| 6 | **High** | A8 | Ghi ngay khi phát sinh giúp chốt nợ nhanh, giữ không khí chuyến đi | 3 | 3 | Kéo ngược A13, nên hỏi cùng một phần với A13 |
| 6 | **High** | A9 | Thường có một "người giữ sổ" ghi và chốt | 3 | 3 | Quyết định hình thức giải pháp; hỏi cả người giữ sổ và thành viên |
| 6 | **High** | A13 | Có người không muốn cả nhóm thấy toàn bộ chi tiêu của mình | 3 | 3 | Hỏi bằng tình huống cụ thể; cần cân với A8 |
| 5 | **High** | A10 | Cần ghi trong vài giây, kể cả lúc khuya hoặc đang di chuyển | 3 | 2 | Tín hiệu gián tiếp chỉ phần "ghi nhanh"; "vài giây" cần usability test sau |
| 5 | **High** | A12 | Người giữ sổ muốn thấy ai nợ ai và chuyển tiền một lần là xong | 3 | 2 | Tín hiệu gián tiếp chỉ phần "thấy ai nợ ai"; chưa chạm "người giữ sổ" và "một lần là xong" |
| 5 | **High** | A19 | Chỉ tin số cuối khi xem được vì sao mình phải trả | 3 | 2 | Phỏng vấn cho biết có từng nghi ngờ số hay không; kết luận về niềm tin cần usability test sau |

**Điểm cần lưu ý khi kiểm tra:** A8 (chia minh bạch) và A13 (giữ riêng tư) có thể kéo ngược nhau, cần hỏi nhóm nào cần cân bằng cả hai. Điểm Impact và Bằng chứng là gợi ý của AI, chờ người dùng duyệt; sau mỗi buổi phỏng vấn, điểm Bằng chứng của giả định liên quan giảm và bảng này cần xếp lại.
