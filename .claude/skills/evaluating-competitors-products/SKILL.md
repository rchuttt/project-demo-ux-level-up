---
name: evaluating-competitors-products
description: Compare competitors' products on features, pricing and customer reviews for product analysis. Use after identifying competitors, or when the user asks to compare, benchmark or review competitor products, or "đối thủ làm tốt/dở chỗ nào".
---

# Evaluating competitors' products

| Field | Value |
|---|---|
| Type | Rules |
| Version | v5 |
| Last Updated | 29/12/2026 |

---

## Steps

1. **Inputs**: `02-research/competitors/Competitor-list-vN.md` and the user's job. **Before any analysis, ask the user which competitor groups (and, if they want, which competitors within a group) to analyse in depth.** List the groups from the list file with their competitors and a rough cost (reviews to read), give a recommendation, and wait for the answer; never pick the groups yourself. Compare competitors with each other only, not with the user's own product.
2. **Collect** overview, features and pricing from official sites and help docs, each fact with a source link.
3. **Reviews** are the only basis for judging how a product performs in use. Choose sources and sample as in "Review data". Competitors in groups the user did not select get rating and total count only; their review themes are "N/A".
4. **Code each sampled review once** into `Review-coding-vN.md`, then take every count from the counting script, never by eye. Spot-check about 10 coded rows against the raw reviews. Judge only by what reviewers say about the user's job; if reviews do not cover a factor, write "N/A".

## Review factors

Pick 6–10 that matter to the user's job. Quality and design are only two of them.

- **Quality**: reliability, bugs, crashes, speed, accuracy.
- **Design**: UI, ease of use, learning curve, onboarding.
- **Features**: what users love, missing features they ask for, depth versus simplicity.
- **Value for money**: price versus worth, billing problems, hidden fees.
- **Support and docs**: response time, helpfulness, documentation.
- **Integrations and compatibility**: other tools, import/export, platforms and devices.
- **Updates**: release pace, regressions after updates.
- **Scale**: large data, many users, big teams.
- **Trust**: security, privacy, data loss, account and refund issues.
- **Fit**: which segments and use cases are happiest or unhappiest.
- **Switching**: why users leave, alternatives they name.
- **Trend**: newer versus older reviews in the sample; "N/A" if the sample spans under 6 months.

## Review data

Raw reviews are stored so every count and quote can be checked, and kept small so reading stays cheap.

**Choose sources** per selected competitor. Do not default to the easiest platform (usually the App Store): that biases the data toward one audience.
1. List the platforms where the product is listed: App Store, Google Play, Trustpilot, G2, Capterra, Gartner Peer Insights, TrustRadius. Consumer apps tend to have most reviews on the stores or Trustpilot, business software on G2, Capterra, Gartner or TrustRadius; check each instead of assuming.
2. Read each platform's total review count from its public page and whether review text is readable. If only a ratings count is shown, use it and say so; if nothing, "N/A".
3. Main source = most reviews, second source = second most. Never more than two. Skip a platform with under 20 reviews unless nothing else exists.
4. If a high-volume platform is blocked or needs a login, record "N/A (không truy cập được)" (with the count if visible) and move to the next by volume. Do not stop at the first platform that works.
5. Record every platform checked in the "Review sources" table.

**Sample** per competitor per platform:
- **Core**: the 60 most recent reviews with text (stratum `recent`), whatever their rating. All counts (X/60) use this sample only; if fewer exist, take all.
- **Extras, only when needed**: if the core has under 15 reviews rated 1–2 stars, add the most recent ones up to about 15 (`low`); if under 10 rated 4–5 stars, up to about 10 (`high`). Extras give themes and quotes only. Report them separately ("trong 15 review 1–2 sao…"), never in core counts, because they are not a fair share. With no rating filter, scan at most 300 recent reviews and say how many you found.
- Reviews with no text count toward the platform total but are not sampled. Drop duplicates and obvious spam. Store each review in full, exactly as written: never shorten, summarize or paraphrase.
- A theme is "recurring" only with at least 5 core reviews. Fewer is an anecdote: quotable, not a pattern.
- **Record the context** in the file header and "Review sources": the date range (under 30 days means a recent update or incident may skew it), the platform's average rating and star distribution (from the page), and the storefront or region (match the target market, e.g. Vietnam; if too few reviews, use another and label it).
- The sample is not representative: reviewers lean toward strong opinions, and with 60 reviews a share carries roughly ±13 percentage points even for a random sample, which this is not. Counts are indicators; say so in limitations.

**Files** (under `02-research/competitors/`):
- `reviews/<competitor>-<platform>.md`: a header (source link, date fetched, total ratings, number fetched, sampling rules, context above) and the table `| ID | Date | Rating | Stratum | Reviewer | Text |`. IDs are `R001`…, cited as `<competitor>-<platform>#R014`.
- `Review-coding-vN.md`: one row per review and factor, `| Review | Stratum | Factor | Sentiment | Specific feature or detail |`. Sentiment is positive, negative or mixed. Every sampled review gets at least one row; use Factor `none` when it names no factor, so the denominator stays correct.

**Anonymization.** Write the reviewer as the first two characters of the display name plus `*` (e.g. "Tr*"); the full name never reaches the file. Replace emails, phone numbers, personal names and account numbers in the text with "[ẩn]". No usernames, profile links or photos.

**Getting reviews**
- Use only what is publicly viewable and permitted; never bypass logins, paywalls or bot protection.
- The App Store's public review feed returned nothing when tested on 15/12/2026, so do not rely on it. Use an export (CSV, copy from a review tool) if the user has one; otherwise read the public pages within the caps above (this passes through your context, which is why the caps matter).
- If a page shows only the start of a long review ("Read more", "…"), open the full review and store the full text. If it cannot be reached, store what is shown plus "[nguồn chỉ hiển thị một phần]", so the cut is clearly the source's.

**Reading and counting**
- Read each sample once to write `Review-coding-vN.md`. Afterwards use only `Review-coding-vN.md` and the script; reopen raw files only when the user asks or to verify one quote.
- Count with `python3 .claude/skills/evaluating-competitors-products/scripts/count_themes.py "02-research/competitors/Review-coding-vN.md"`. It prints distinct-review counts per factor, sentiment and specific feature, for each source and stratum.
- Cite review IDs next to quotes, e.g. `"…" (tricount-appstore#R014)`.

## Output

**Links.** Every claim ends with its source as a link whose text is just "nguồn", in parentheses, pointing to the exact page. Several sources are numbered: `([nguồn 1](https://...), [nguồn 2](https://...))`. Never use the platform or page name as link text; say the platform in plain words if it matters.
- Do: `Yes: tự gộp hoàn tiền, review nói không tắt được ([nguồn](https://apps.apple.com/...))`
- Don't: `... ([App Store](https://apps.apple.com/...))`

Each table ends with a Source column using the same links. Only link pages you opened; never build a URL from memory.

**Missing information.** If the research finds nothing for a cell, write "N/A" (founding year, HQ, target group, use cases, features, prices, ratings, themes, quotes). Never guess, infer from similar products, or leave a cell blank; a claim without a source is not stated. If something was found but not confirmed (one weak source, conflicts, outdated page), state it, mark "chưa kiểm chứng" and keep the link. Never swap the two markers.

**1. Overview**

| Competitor | Founded | HQ | Target group | Use cases | Product overview | Source |
|---|---|---|---|---|---|---|

- **Target group**: who the product is aimed at (segment, role, company or team size, expertise).
- **Use cases**: what those users do with it, one per line. Do not mix the two: "nhóm bạn đi chơi" is a target group, "chia hóa đơn sau chuyến đi" is a use case.

**2. Features**: features as rows, competitors as columns; each cell Yes / Partial / No plus a source link.

**3. Pricing**

| Competitor | Pricing model | Packages and price | Free plan / trial | Source (date checked) |
|---|---|---|---|---|

"Contact sales" only when the official page says so; "N/A" when nothing was found. Never estimate.

**4a. Review sources**

| Competitor | Platform | Total reviews (date checked) | Review text readable? | Chosen | Reason |
|---|---|---|---|---|---|

Every platform checked. Chosen is Main, Second or No; Reason is one short line.

**4b. Customer reviews: summary**

| Competitor | Platform | Rating (total ratings, sampled, date) | Recurring praise | Recurring complaints | Source |
|---|---|---|---|---|---|

One row per competitor per platform; each theme with its count, one per line.

**4c. Customer reviews: by factor**

| Factor | Competitor A | Competitor B | ... |
|---|---|---|---|

Each cell, in order: a sentiment sentence, main themes with counts (one per line), a direct quote, a source link; "N/A" if reviews do not cover the factor. Add rows for **Switching** and **Trend**.

**5. Strengths and weaknesses**: per competitor, 3–5 bullets each, every bullet traceable to a row above.

**Notes**: define only the terms used (Partial, and the groups analysed).

## Writing review cells

- **One idea per line**, never joined by commas. In cells use `<br>` and "•".
  - Do: `• Tính năng được thích (22/60)<br>• Dễ dùng (16/60)<br>• Miễn phí, không quảng cáo (8/60)`
  - Don't: `Tính năng được thích (22/60), dễ dùng (16/60), miễn phí không quảng cáo (8/60)`
- **Full, connected sentences**, no fragments or mixed-language shorthand: "Các ý kiến đan xen, nghiêng nhiều hơn về tiêu cực", not "Mixed, nghiêng tiêu cực".
- **Name the specific feature.** When reviewers praise or criticize "tính năng", say which one whenever reviews mention it, with its own count: "Tính năng được khen (7/17):" then "• Chia hóa đơn theo món (4/17)", "• Nhắc nợ tự động (3/17)". Same for "dễ dùng" or "hỗ trợ": add which screen, step or channel when stated. If no review names it, write "(review không nêu cụ thể tính năng nào)". Never guess a feature name.
- **Say where each count comes from**: "ghi nhận ở 11/60 review gần nhất trên App Store và 5/60 trên Trustpilot", not "11/60 App Store, 5/60 Trustpilot".
- **Prefer direct quotes**, in the original language, in quotation marks, short, anonymous, with a link. Paraphrase only to connect quotes.

## Saving

Save to `02-research/competitors/Competitor-evaluation-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row): `# Competitor evaluation`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | Competitor-list-vN.md |`, `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`. Save the coding file as `Review-coding-vN.md` (same version as the evaluation) and `reviews/` in the same folder, with the same header. Name the file `Competitor-evaluation-vN.md` (no date in the file name). If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Inputs named `…-vN.md` mean the latest version in the folder unless the user names one; in `Depends on` write the exact file names used. `reviews/` is third-party raw data and git-ignored: never commit or force-add it.

## Rules

- Never invent features, prices, ratings or reviews.
- Prices and ratings change: always show the date checked.
- Public reviews are not interviews: label them "đánh giá công khai", no source ID (S01...). `context.md` is not evidence.
- Match the user's language.
