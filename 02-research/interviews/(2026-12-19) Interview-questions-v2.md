# Interview questions

**Type:** Wiki

**Version:** v2

**Status:** Draft

**Written by:** AI

**Depends on:** [(2026-12-19) Interview-questions-v1.md](%282026-12-19%29%20Interview-questions-v1.md), [(2026-12-19) Research-plan-v2.md](../%282026-12-19%29%20Research-plan-v2.md), [(2026-12-18) Competitor-findings-v4.md](../competitors/%282026-12-18%29%20Competitor-findings-v4.md)

**Created:** 19/12/2026

**Last Updated:** 19/12/2026

---

> Bản draft cho user chỉnh, sửa sau buổi phỏng vấn thử đầu tiên (chưa có ghi chú S01 trong repo). Thay đổi so với v1: gộp 18 câu thành 13 câu trong một bảng, bỏ chia before, during, after khỏi bảng (khung đó chỉ dùng để kiểm coverage); mỗi câu hỏi một chủ đề; câu hỏi về tình huống có thể chưa từng xảy ra thì hỏi "đã từng chưa" trước rồi mới xin kể; thêm câu hỏi trực tiếp về app khác đã tìm hiểu hoặc đã bỏ. Cột "Competitor finding" chỉ là giả thuyết từ review công khai, dùng để người phỏng vấn biết điều cần lắng nghe, không đọc ra và không nêu tên đối thủ khi hỏi.

## 1. Scripts

### Opening (khoảng 5 phút)

> Cảm ơn bạn đã dành thời gian. Mình đang tìm hiểu cách các nhóm bạn đi chơi chung ghi chi tiêu và chia tiền. Mình không đánh giá cách làm của bạn, và không có câu trả lời đúng hay sai. Mình chỉ muốn nghe chuyện đã xảy ra ở chuyến đi của bạn.
>
> Trước khi bắt đầu, mình nói rõ vài điều:
> - Buổi này khoảng 45 đến 60 phút. Mình xin phép ghi chú và ghi âm để chép lại cho đúng. Bản ghi âm chỉ lưu trên máy mình và sẽ xóa sau khi chép xong.
> - Ghi chú sẽ được ẩn danh: không ghi tên, số điện thoại hay số tài khoản của bạn. Khi nhắc người khác trong nhóm, bạn cứ nói "bạn A", "đồng nghiệp B". Ghi chú đã ẩn danh có thể được xử lý bằng công cụ AI.
> - Câu nào bạn không muốn trả lời thì bỏ qua được. Bạn dừng lại hoặc rút lại bất cứ lúc nào cũng được.
> - Bạn không cần đưa mình xem sổ chi tiêu, tin nhắn hay màn hình thật. Nếu cần ví dụ, mình dùng số liệu bịa.
>
> Bạn có đồng ý để mình ghi âm không? Bạn có câu hỏi gì trước khi mình bắt đầu không?

Chỉ bắt đầu ghi âm sau khi người tham gia đồng ý.

### Playback (khoảng 5 phút)

> Mình đọc lại những gì mình hiểu về chuyến đi của bạn, bạn sửa giúp mình chỗ nào chưa đúng hoặc còn thiếu nhé.
>
> [Đọc lại các bước theo thứ tự thời gian, mỗi bước nêu ai làm, dùng gì, chỗ khó.]
>
> Chỗ nào mình hiểu sai? Có bước nào mình bỏ sót không?

### Wrap-up (khoảng 3 phút)

> Còn điều gì bạn muốn chia sẻ thêm về chuyện chia tiền của nhóm mà mình chưa hỏi không?
>
> Cảm ơn bạn rất nhiều. Nếu mình cần hỏi thêm một vài điểm ngắn, mình có thể liên hệ lại bạn không? Bạn có người nào trong nhóm đi cùng mà bạn nghĩ mình nên nói chuyện không?

### Step card (chỉ người phỏng vấn dùng, không đọc ra)

Mỗi bước người tham gia mô tả điền một thẻ. Chỉ hỏi tiếp các ô còn trống, bằng lời của họ.

| Trường | Ghi |
|---|---|
| Trigger | Điều gì khiến bước này bắt đầu |
| Who | Ai làm |
| Action | Làm gì |
| Tool | Dùng gì (nhóm chat, ghi chú, bảng tính, app, nhớ trong đầu, khác) |
| Information in/out | Thông tin lấy từ đâu, đưa cho ai |
| Why this way | Vì sao làm như vậy |
| Feeling | Cảm giác lúc đó |
| Difficulty | Khó ở đâu, bao lâu một lần, hậu quả |
| Workaround | Đã làm gì để đỡ |
| What if it goes wrong | Nếu sai hoặc thiếu thì xử lý thế nào |
| Next step | Bước tiếp theo |

## 2. Questions

13 câu trong một bảng, theo thứ tự một cuộc trò chuyện tự nhiên (nhóm và chuyến, khoản chi, ghi lại, chốt số, trả nhau, riêng tư, cách chia, công cụ, chỗ khó, mở). Thời gian ước lượng (chưa đo): khoảng 50 đến 55 phút nếu hỏi hết, khoảng 40 phút nếu chỉ hỏi các câu Must.

Vai: **GS** = người giữ sổ, **TV** = thành viên, **Cả hai** = hỏi cả hai vai. "Người giữ sổ" là cách gọi của nhóm nghiên cứu; khi nói với người tham gia, dùng cách họ tự gọi (thủ quỹ, người lo tiền...).

**Ba quy tắc khi hỏi, để không bắt người tham gia lặp lại:**

1. **Nghe trước, hỏi sau.** Trước khi hỏi một câu, xem người tham gia đã trả lời ý đó ở câu trước chưa. Đã trả lời thì không hỏi lại: nói "bạn vừa kể X, mình hiểu đúng không?" rồi chỉ hỏi phần còn thiếu, hoặc bỏ cả câu. Cột "Bỏ qua nếu" ghi sẵn điều kiện.
2. **Câu Gate hỏi "đã từng chưa" trước.** Câu có nhãn **Gate** gồm hai bước: (a) hỏi đã từng gặp tình huống đó chưa; (b) nếu rồi thì xin kể lần gần nhất. Nếu chưa, không ép kể; chỉ hỏi câu thay thế ghi ở cột probe.
3. **Probe chỉ để hỏi phần còn trống trên step card.** Không đọc hết probe của một câu.

| # | Question | Role | Must-ask? | Follow-ups and probes (chỉ hỏi phần chưa nghe) | Competitor finding (hypothesis) | Bỏ qua nếu | Research question # |
|---|---|---|---|---|---|---|---|
| Q1 | Kể về chuyến đi chơi nhóm gần nhất của bạn: bạn đi với ai, mấy người, mấy ngày? Trong chuyện chi tiêu của chuyến đi đó, bạn đóng vai trò gì? | Cả hai | Must | Nhóm quen nhau thế nào (bạn bè, đồng nghiệp, gia đình)? Ai đứng ra rủ, ai lo chuyện tiền? Nếu nhóm lớn hơn hoặc nhỏ hơn thì chuyện tiền khác gì? | Chưa có | Không bỏ | **R2:** Ai giữ sổ, vì sao nhận vai đó, những người còn lại tham gia hoặc kiểm tra thế nào<br>**R8:** Khi cách chia khác nhau, điều gì làm nhóm dễ hoặc khó chịu, khác nhau thế nào giữa các loại nhóm |
| Q2 | Trong chuyến đó, có những khoản nào là chi chung cho cả nhóm, và ai là người trả trước từng khoản vậy? Bạn kể cả những khoản phải trả từ trước chuyến như đặt cọc, vé, phòng nhé. | Cả hai | Must | Khoản nào trả trước chuyến, khoản nào tại chỗ? Với khoản trả trước: ai trả, vì sao là người đó, báo cho nhóm bằng cách nào? Nhóm bàn cách chia khoản đó lúc nào, ai chốt, có ai không đồng ý không? Có khoản chỉ một vài người dùng không? | Chưa có | Q1 đã kể đủ khoản chi và người trả | **R1:** Mỗi khoản ứng tiền được ghi (hoặc không) ở đâu, lúc nào, do ai, và vì sao bị bỏ sót<br>**R5:** Trước chuyến, khoản nào trả trước, ai trả, nhóm thống nhất cách chia ra sao |
| Q3 | Mỗi khi có ai đó trả một khoản trong chuyến, nhóm bạn thường ghi lại khoản đó ở đâu, bằng cách nào, và ai là người ghi? Thường là ghi vào lúc nào? | GS: "Bạn thường ghi các khoản đó như thế nào?". TV: "Khi bạn trả một khoản, bạn thường báo cho ai và báo bằng cách nào?" | Must | Lúc đó bạn đang ở đâu, đang làm gì? Ghi ngay hay ghi bù, cách bao lâu? Khoản không ghi thì vì sao? GS: vì sao là bạn, bạn được nhờ hay tự nhận? TV: bạn xem được sổ không, bạn tin số trong sổ đến mức nào? Có ai kiểm tra lại người ghi không? | Giới hạn số khoản ghi mỗi ngày làm việc ghi bị dở (Splitwise 16/40 review Google Play Mỹ); Settle Up được khen thêm khoản nhanh. Hai review Tricount trái hướng: người làm admin bị nghi ngờ, và người khen "không ai phải làm trưởng" | Q2 đã kể rõ cách ghi | **R1:** Mỗi khoản ứng tiền được ghi (hoặc không) ở đâu, lúc nào, do ai, và vì sao bị bỏ sót<br>**R2:** Ai giữ sổ, vì sao nhận vai đó, những người còn lại tham gia hoặc kiểm tra thế nào |
| Q4 | **Gate:** (a) Trong chuyến đó hoặc những chuyến khác, bạn đã bao giờ gặp trường hợp có khoản bị quên, bị sót, hoặc ghi rồi mà phải sửa hay xóa đi chưa? (b) Nếu rồi, bạn kể mình nghe lần gần nhất nhé. | Cả hai | Must | Khoản gì, bao nhiêu? Ai nhớ ra, nhớ ra lúc nào? Sau đó xử lý ra sao, ai sửa, người khác biết bằng cách nào? Có ai chịu thiệt hoặc thắc mắc không? Chuyện này xảy ra cách bao lâu một lần? Nếu chưa từng: làm sao nhóm chắc không có khoản nào bị sót? | 6 review ở 4 đối thủ chê quyền sửa quá mở hoặc quá chặt | Q3 đã kể lần cụ thể | **R1:** Mỗi khoản ứng tiền được ghi (hoặc không) ở đâu, lúc nào, do ai, và vì sao bị bỏ sót<br>**R2:** Ai giữ sổ, vì sao nhận vai đó, những người còn lại tham gia hoặc kiểm tra thế nào<br>**R3:** Cuối chuyến nhóm cộng và chốt tiền từng bước thế nào, mất bao lâu, sai hoặc tranh cãi ở đâu |
| Q5 | Chuyến đi kết thúc rồi, mọi người đã về. Bạn kể mình nghe nhóm đã làm những gì, từ lúc đó đến khi có con số mỗi người cần trả nhé? | Cả hai | Must | Ai bắt đầu, vào lúc nào? Số liệu lấy từ đâu, gom thế nào? Tính bằng cách nào, mất bao lâu, nhắn qua lại mấy lần? Con số cuối gửi cho cả nhóm bằng cách nào, bạn biết là đã xong bằng cách nào? So với những chuyến trước thì lần này khác gì? | Chưa có | Không bỏ | **R3:** Cuối chuyến nhóm cộng và chốt tiền từng bước thế nào, mất bao lâu, sai hoặc tranh cãi ở đâu |
| Q6 | **Gate:** (a) Có lần nào con số cuối cùng khiến ai đó thắc mắc, hoặc nhóm phải kiểm tra hay tính lại không? (b) Nếu có, bạn kể mình nghe lần gần nhất nhé. | Cả hai | Must | Chuyện gì bị lệch, ai phát hiện, kiểm tra bằng cách nào? Kết quả cuối ra sao, nhóm cảm thấy thế nào? Lúc đó điều gì giúp nhóm tin con số? Nếu chưa từng: nhóm biết con số cuối đúng bằng cách nào? | Số cuối sai gây nghi ngờ ở Tricount (3/17 Trustpilot) và Splitwise (4/40) | Q5 đã kể lần bị lệch | **R3:** Cuối chuyến nhóm cộng và chốt tiền từng bước thế nào, mất bao lâu, sai hoặc tranh cãi ở đâu |
| Q7 | Sau khi có con số, mọi người trả tiền cho nhau bằng cách nào? Và làm sao cả nhóm biết ai đã trả, ai chưa? | Cả hai | Must | Tiền mặt, chuyển khoản hay cách khác (chỉ hỏi loại sau khi người tham gia tự kể)? Có ai nhắc không, nhắc thế nào? Có người chưa trả không, rồi sao? Có phí hay bất tiện nào không? | Splitser 4/20 review chê không ghi nhận thanh toán ngoài app | Q5 đã kể đến lúc trả xong | **R4:** Nhóm trả nhau bằng cách nào, và việc đã trả được xác nhận ra sao |
| Q8 | Trong nhóm, ai có thể xem các khoản chi của chuyến đi, và xem bằng cách nào? Bạn đã bao giờ muốn giữ riêng một khoản nào đó, hoặc muốn xem mà không xem được chưa? Nếu có, bạn kể mình nghe lần gần nhất nhé. | Cả hai | Must | Lúc đó bạn làm gì, vì sao? Ai biết, ai không biết khoản đó? GS: bạn biết những gì về chi tiêu từng người, bạn cần biết đến đâu? TV: bạn có muốn người giữ sổ biết khoản đó không, vì sao? Chỉ hỏi "giữ kín hoặc cùng thấy" sau khi người tham gia tự nhắc. | Gần như không có dữ liệu đối thủ về riêng tư theo từng người | Không bỏ (nhưng bỏ phần xem được nếu Q3 đã kể) | **R6:** User muốn cả nhóm thấy gì và giữ kín gì, hiện xử lý ra sao |
| Q9 | **Gate:** (a) Trong chuyến đó hoặc những chuyến khác, có khoản nào nhóm không chia đều cho mọi người không? (b) Nếu có, bạn kể mình nghe lần gần nhất nhé. | Cả hai | Nice-to-have | Vì sao không chia đều? Ai tính, tính bằng cách nào, mất bao lâu? Ai thấy phiền? Chỉ khi người tham gia bí: gợi ví dụ mỗi người gọi một món khác, hoặc có người đi không đủ cả chuyến. Với nhóm khác (đồng nghiệp, gia đình) bạn thấy việc này khác gì? Nếu chưa từng: nhóm bạn mặc định chia thế nào? | Chia theo món: chỉ 1/12 đối thủ làm rõ; dữ liệu yếu | Q2 hoặc Q5 đã kể | **R8:** Khi cách chia khác nhau, điều gì làm nhóm dễ hoặc khó chịu, khác nhau thế nào giữa các loại nhóm |
| Q10 | Ngoài cách nhóm bạn đang dùng, bạn đã từng tìm hiểu hoặc thử app nào khác chuyên để ghi chép, chia tiền chưa? | Cả hai | Must | **Nếu rồi:** app nào, biết qua đâu, dùng bao lâu, dùng cho chuyến nào? Vì sao không dùng nữa (hoặc vì sao vẫn dùng)? Có phải trả tiền hoặc tạo tài khoản không? Ai trong nhóm không theo kịp? **Nếu đã bỏ:** lúc đó nhóm chuyển sang cách nào? **Nếu chưa từng:** vì sao chưa (chưa nghe tới, thấy không cần, ngại cài hay tạo tài khoản)? Bạn có từng nghĩ tới việc dùng không, điều gì khiến bạn không làm? | Người rời Splitwise vì giới hạn miễn phí (6/40 Google Play Mỹ; 19/60 Trustpilot); khen và chê việc bắt buộc tài khoản | Người tham gia đã tự kể app ở Q3 đến Q7 (chỉ hỏi phần còn thiếu) | **R7:** Đã dùng công cụ nào để ghi và chia tiền, vì sao dùng, vì sao bỏ |
| Q11 | Nhìn lại những gì bạn vừa kể, bước nào khiến bạn thấy tốn công hoặc khó chịu nhất? Bạn kể mình nghe lần gần nhất bạn gặp chuyện đó nhé. | Cả hai | Must | Chuyện xảy ra mấy lần, hậu quả là gì (mất tiền, mất thời gian, mất lòng)? Bạn đã làm gì để đỡ? Cách bạn làm có điểm nào đang hiệu quả, điểm nào phải chữa cháy? Nếu đổi được một điều ở bước đó thì là điều gì? | Giới hạn số khoản ghi, số cuối sai, mất dữ liệu ở nhiều đối thủ | Không bỏ (nhắc lại điều người tham gia đã kể rồi hỏi, không hỏi lại từ đầu) | **R9:** Bước nào khó hoặc tốn công nhất, đã xử lý ra sao, muốn điều gì khác đi |
| Q12 | Ngoài bạn và người giữ sổ, còn ai khác có phần trong chuyện tiền của chuyến đó không, ví dụ ai đó trả giúp, mời cả nhóm, đi nhờ, hoặc bị bỏ ngoài? | Cả hai | Nice-to-have (discovery) | Người đó làm gì, vì sao họ làm? Mọi người phản ứng thế nào? Có ai bị bỏ ngoài chuyện này không? | Chưa có | Người tham gia đã nhắc người đó ở câu trước | (mở, không gắn câu hỏi nghiên cứu) |
| Q13 | Trong chuyện tiền của các chuyến đi nhóm, có tình huống nào khiến nhóm bất ngờ hoặc khó xử mà mình chưa hỏi tới không? Bạn kể mình nghe với nhé. | Cả hai | Nice-to-have (discovery) | Chuyện gì xảy ra, với ai? Lúc đó nhóm làm gì, cảm giác của bạn thế nào? Sau đó có gì thay đổi không? | Chưa có | Người tham gia đã kể tình huống như vậy ở câu trước | (mở, không gắn câu hỏi nghiên cứu) |

### Demonstration tùy chọn (cần xác nhận; không dùng ở pilot đầu tiên)

Sau Q10, nếu người tham gia còn thời gian: đưa 3 khoản bịa (ví dụ taxi, bữa ăn, vé vào cổng; số tiền và tên giả) và xin họ ghi lại hoặc chia như họ thường làm, trên công cụ họ hay dùng. Ghi lại họ thực sự làm gì (mở đâu, ghi gì, bỏ qua gì), không hỏi họ nghĩ gì. Không chụp hoặc quay màn hình thật.

## 3. Coverage

Bảng dưới dùng để kiểm sau khi viết câu hỏi, không phải để chia lại câu hỏi theo giai đoạn.

**Coverage 1: research question và câu hỏi**

| Research question # | Question # |
|---|---|
| **R1:** Mỗi khoản ứng tiền được ghi (hoặc không) ở đâu, lúc nào, do ai, và vì sao bị bỏ sót | Q2, Q3, Q4 |
| **R2:** Ai giữ sổ, vì sao nhận vai đó, những người còn lại tham gia hoặc kiểm tra thế nào | Q1, Q3, Q4 |
| **R3:** Cuối chuyến nhóm cộng và chốt tiền từng bước thế nào, mất bao lâu, sai hoặc tranh cãi ở đâu | Q4, Q5, Q6 |
| **R4:** Nhóm trả nhau bằng cách nào, và việc đã trả được xác nhận ra sao | Q7 |
| **R5:** Trước chuyến, khoản nào trả trước, ai trả, nhóm thống nhất cách chia ra sao | Q2 |
| **R6:** User muốn cả nhóm thấy gì và giữ kín gì, hiện xử lý ra sao | Q8 |
| **R7:** Đã dùng công cụ nào để ghi và chia tiền, vì sao dùng, vì sao bỏ | Q10 |
| **R8:** Khi cách chia khác nhau, điều gì làm nhóm dễ hoặc khó chịu, khác nhau thế nào giữa các loại nhóm | Q1, Q9 |
| **R9:** Bước nào khó hoặc tốn công nhất, đã xử lý ra sao, muốn điều gì khác đi | Q11 (cộng các probe "khó ở đâu, làm gì để đỡ" ở Q3 đến Q7) |
| (mở, không gắn câu hỏi nghiên cứu) | Q12, Q13, và câu hỏi trong Wrap-up |

**Coverage 2: 12 review factor** (chỉ người phỏng vấn dùng, không nói tên factor cho người tham gia)

| Factor | Question # | Note or N/A reason |
|---|---|---|
| Quality | Q4, Q6 | Lần sai, thiếu hoặc phải tính lại |
| Design | Q3, Q10 (probe) | Ai không theo kịp khi nhóm đổi cách làm |
| Features | Q11 | Cách làm có điểm nào hiệu quả, điểm nào phải chữa cháy |
| Value for money | Q10 (probe), Q5 | Phí, tài khoản, thời gian bỏ ra |
| Support and docs | Q10 (probe), Q3 (probe) | Không biết làm thì hỏi ai. Bỏ nếu hết giờ: chỉ là probe |
| Integrations and compatibility | Q5, Q7 | Lấy số liệu từ nhiều nơi, gửi kết quả cho nhóm |
| Updates | Q10 (probe) | Vì sao bỏ: có thay đổi nào của công cụ làm cách cũ không dùng được. Dữ liệu yếu, chấp nhận |
| Scale | Q1 (probe), Q9 | Nhóm lớn hơn, nhỏ hơn, chuyến dài hơn |
| Trust | Q3, Q4, Q6, Q8 | Ai thấy hoặc sửa gì, số đúng đến mức nào |
| Fit | Q1, Q8, Q9 | Loại nhóm, tình huống hợp hoặc không hợp |
| Switching | Q10 | App đã thử, lý do bỏ hoặc giữ |
| Trend | Q5 (probe), Q10 | Lần gần nhất so với các lần trước |

**Coverage 3: giai đoạn và câu must-ask** (khung before, during, after chỉ để kiểm đủ bước)

| Phase | Must-ask question # |
|---|---|
| Before | Q2 (phần khoản trả trước chuyến) |
| During | Q2, Q3, Q4 |
| After | Q5, Q6, Q7 |
| Across (chỗ khó, riêng tư, công cụ) | Q8, Q10, Q11 |

## 4. Cut list

Cắt theo thứ tự này nếu hết giờ (cắt từ trên xuống):
1. Demonstration tùy chọn.
2. Q13, Q12 (discovery, nice-to-have). Giữ câu hỏi trong Wrap-up.
3. Q9 (R8, supporting).
4. Rút bớt probe ở các câu Must, nhưng giữ Q2 đến Q8, Q10, Q11.

## 5. Readiness check

- [x] Không có câu hỏi đóng ở phần xin kể. Ba câu Gate (Q4, Q6, Q9) và một phần câu Q8 hỏi "đã từng chưa" có chủ đích, chỉ để quyết định có xin kể hay không; Q10 mở bằng câu có/không rồi rẽ nhánh
- [x] Không có câu dẫn dắt: không nêu tên đối thủ, không nêu tên review factor, không lặp lại lời phàn nàn từ review. Loại công cụ và cách trả tiền chỉ nêu sau khi người tham gia đã tự kể
- [x] Mỗi research question từ R1 đến R9 có ít nhất một câu hỏi
- [x] 12 factor đều có câu hoặc probe phủ. Support and docs, Updates chỉ ở mức probe, dữ liệu sẽ yếu
- [x] Before, During, After đều có câu Must
- [x] 13 câu cho mỗi người, trong đó 2 câu discovery (Q12, Q13) cộng câu trong Wrap-up, khoảng 3/14 (21%), gần mức 20% đến 30% của skill
- [x] Mỗi câu một chủ đề, có cột "Bỏ qua nếu" để không hỏi lại điều người tham gia đã trả lời
- [ ] Chưa pilot lại với bản v2. Cần chạy, bấm giờ và kiểm tra step card điền được
- [ ] Chưa xác nhận: số người và vai tham gia (xem research plan, mục 3); phần demonstration tùy chọn
- [ ] [Pilot-plan-v1](%282026-12-19%29%20Pilot-plan-v1.md) còn bảng thời gian theo Q1 đến Q18 của v1, cần cập nhật theo v2
