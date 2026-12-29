# IC1. Chỉ cần nhập khoản chi là app tính ra ai nợ ai

| Field | Value |
|---|---|
| Type | Wiki |
| Version | v1 |
| Written by | AI, reviewed by user |
| Depends on | Competitor-research-report-v1.md, Competitor-findings-v4.md, kittysplit-googleplay.md, splittr-appstore.md, tricount-trustpilot.md |
| Created | 29/12/2026 |
| Sources | tricount-trustpilot#R015, splittr-appstore#R004, kittysplit-googleplay#R008 |
| Last Updated | 29/12/2026 |

---

Cách đọc bảng quote, thang đánh giá và giới hạn chung: [Interview insights](Interview-insights-v1.md#cách-đọc).

## Insight statement

Người đi chơi theo nhóm, thay nhau trả, cần chỉ nhập khoản chi, ai tham gia, ai trả là xong, để app tự tính ra mỗi người tiêu bao nhiêu và ai nợ ai.

## Diễn giải

Đây là mức tối thiểu người dùng coi là đương nhiên: chỉ làm được bấy nhiêu thì chưa có gì khác các app đang có (suy luận).

Cả 12 đối thủ Direct đều cho ghi khoản chi nhóm và tự chia theo người tham gia. Các chức năng khác chỉ có ở một phần: chia không đều 8/12, tự tính cách chuyển tiền ít lần nhất 6/12 (Chia Tiền Nhóm một phần), không cần tài khoản 4/12 (2 một phần, 2 không).

Ô tính năng lấy từ trang cửa hàng và website, chưa ai dùng thử app.

## Source

| Competitor | Mã | Loại | Quote |
|---|---|---|---|
| Tricount (Trustpilot) | [tricount-trustpilot#R015](../competitors/reviews/tricount-trustpilot.md#L36) | Ủng hộ | Best app to split expenses. Best app to split expenses with friends on the go. Create a group, invite friends, enter expenses, done! Super transparent and I love the emojis they added recently. |
| Splittr (App Store) | [splittr-appstore#R004](../competitors/reviews/splittr-appstore.md#L24) | Ủng hộ | Just came back from a week in Nashville with a group of 6 (2 we're a couple, the other 4 single) taking turns buying rounds, dinner, tickets etc. Typed in the expenses, who participated, who paid and boom it was done. Easy to name each expense and the app auto fills date and time entered. At the end the app figured out how much everyone spent and who owed who. I liked how you can change the weighted shares for different expenses. For example an Uber costs the same for a couple or a single so as we had a couple we could adjust for that type of situation. Already set up my trip to Spain and live how the app converts Euros to Dollars. |
| Kittysplit (Google Play) | [kittysplit-googleplay#R008](../competitors/reviews/kittysplit-googleplay.md#L28) | Ủng hộ | Brilliant app for splitting group costs. Nets all money owed to minimize the number of people in the group you have to pay and so flexible on how costs are split. Bonus: No Ads! Having tried competing apps, this is by far the best and the one that my friends & I always use now when travelling together. Most recent competing app I tried has limit of 4 expenses you can add per day and doesn't do a good job to net the amounts owed, so had to pay small amounts to almost everyone, which was a hassle. |

## Evidence strength và severity

- **Evidence strength:** High. Findings đánh giá Strong cho tính năng ghi và tự chia; 12/12 đối thủ có.
- **Severity:** —. Đây là mức tối thiểu phải có, không phải một khó khăn.

## Limitation

- Số liệu tính năng từ listing, chưa dùng thử.
- Không cho biết người dùng chọn app này thay app kia vì đâu.

## Cần làm thêm

- [ ] Heuristic evaluation: dùng thử cách chia không đều và gộp nợ của vài app.

Nguồn tổng hợp: [Competitor research report](../competitors/Competitor-research-report-v1.md) (mục 3, Insight 2), Competitor-findings-v4.md (bảng 4 #1–#4, #6).
