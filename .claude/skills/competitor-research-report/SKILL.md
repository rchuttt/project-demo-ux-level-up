---
name: competitor-research-report
description: Compile competitor research outputs into a report organized by sections, written as a connected narrative. Use when the user wants to write up, present or summarize competitor research for stakeholders, "làm báo cáo", or "tổng hợp thành report".
---

# Competitor research report

| Field | Value |
|---|---|
| Type | Rules |
| Version | v9 |
| Last Updated | 29/12/2026 |

---

## Steps

1. **Inputs**: `Competitor-list-vN.md`, `Competitor-evaluation-vN.md` and `Competitor-findings-vN.md` in `02-research/competitors/`. If one is missing, ask the user to run it first. For part 1 also read `README.md`, `01-context/original/brief.md`, `01-context/product-draft.md`, `02-research/assumptions.md` and `02-research/interviews/` if they exist. Ask for what no file records: research period, audience, language.
2. **Compile, do not re-analyze.** Move content from the inputs into the structure below; add no competitors, findings, numbers or quotes. Grouping existing signals into insights is allowed; a new claim is not. Keep "N/A", "chưa kiểm chứng", confidence levels and "nguồn" links as they are, and label any inference "suy luận".
3. **Organize by sections, not pages.** Use numbered headings. Never use "Page N" or page references; refer to sections, insights or appendix letters.
4. **Readable main text, complete appendix.** Parts 1–6 use short paragraphs and compact tables, but keep the evidence: every claim has its "nguồn" link where it is made, not only in a footnote. The appendix holds the inputs in full (see "Appendix").
5. **Footnote every section**: `*Nguồn: …*` naming the input files, platforms, official pages and date checked.
6. **Show the numbers behind the method**: competitors, platforms, reviews read, research period, with the sum shown.

## Structure

Start with the report title, project, date and audience, then a table of contents ("Mục lục").

| # | Section | Content | Comes from |
|---|---|---|---|
| 1 | Tổng quan về project và nghiên cứu | 1.1 About project; 1.2 About research (1.2.1 Scope and method, 1.2.2 Hạn chế); 1.3 Kết quả tóm tắt | All inputs |
| 2 | Competitor list | One compact table: competitor, type, group, why selected, and whether it was analysed in depth; define Direct, Indirect and the groups before the table | `competitor-list` |
| 3 | Competitor insights | 4–7 numbered insights (see "Insights") | `competitor-evaluation`, `competitor-findings` |
| 4 | Key findings | 4.1 Nên giữ / làm; 4.2 Nên tránh / cân nhắc; 4.3 Danh sách tính năng (must-have, opportunity, USP candidates and what must be true) | `competitor-findings` tables 1, 2, 4 |
| 5 | Assumptions check | 5.1 Existing assumptions (from `assumptions.md`): verdict, signal, how to confirm; 5.2 New assumptions to verify (see "Assumptions check"); 5.3 Summary table of all assumptions | `assumptions.md`, `competitor-evaluation`, `competitor-findings` |
| 6 | Next steps | 6.1 Open questions with method and effort, most important first; 6.2 How results feed the next activity (inputs, outputs, participants) | `competitor-findings` table 3 |
| — | Appendix | A. Full competitor list; B. Full comparison (overview, features, pricing, reviews, strengths and weaknesses); C. Full findings, feature list, open questions; D. Source links; E. Glossary | All |

### Appendix

Never retype or condense the appendix: rewriting loses rows, links and quotes. After writing parts 1–6, append A–D with the script, which copies the inputs verbatim (use the same file versions the report was compiled from, e.g. `.draft.md`):

```
python3 .claude/skills/competitor-research-report/scripts/build_appendix.py LIST.md EVALUATION.md FINDINGS.md >> REPORT.md
```

Then write E. Glossary by hand.

### Part 1

- **About project**: the problem, goal, target users, product form and current stage, from `README.md`, `brief.md` and `product-draft.md`. Do not state anything from `context.md` as fact.
- **About research**: the question the research answers; then the steps in order (identify, compare, synthesize) with scope and counts; then the limitations. Say what has not been done yet (interviews: "chưa có dữ liệu" unless real notes S01... exist).
- **Kết quả tóm tắt**: the headline with its calculation, and what it suggests, in two short paragraphs.

### Assumptions check

Competitor research gives signals, not proof about users. Every row says what would confirm or reject it.

**5.1 Existing assumptions.** One row per assumption in `assumptions.md` (A1, A2...), keeping its ID and wording. If the file has no assumptions, say so and go to 5.2.

`| ID | Assumption | Verdict | Signal from competitor research | How to confirm |`

- Verdict is one of: **Supported** (signals agree), **Contradicted** (signals disagree), **Not enough evidence** (no relevant signal). Never "True / False", never "Đúng / Sai", and never write the status or source ID into `assumptions.md` from this report.
- Signal: count and "nguồn" link from the inputs, or "không có tín hiệu". Do not stretch a weak signal to fit.

**5.2 New assumptions to verify.** Assumptions the inputs suggest but `assumptions.md` does not yet have, so they can be verified later. Take them from findings, "must be true" conditions of the feature list, repeated complaints and gaps in the evaluation. Do not invent any without a signal behind it.

`| ID | New assumption | Why we think so (signal + nguồn) | How to verify | Method | Priority |`

- Number them N1, N2... so they do not clash with A-IDs. Write each as a statement about users or their behavior that can turn out wrong, not as a feature idea.
- Method: interview question, survey, observation, usability test or card sorting. Priority: High / Medium / Low, by how much the product direction depends on it.
- Label them "chưa kiểm chứng". Tell the user these are proposals: they decide which to add to `02-research/assumptions.md` (A-numbers), and the report does not edit that file.

**5.3 Summary.** One table counting existing and new assumptions by verdict (Supported / Contradicted / Not enough evidence / New), with the sum shown, and the 2–3 High-priority ones to verify first in interviews.

### Insights

Order them so each builds on the one before: what competitors share, what users praise, what they complain about, where information is missing. Each insight has:

- A heading that is a takeaway sentence, not a topic label ("Số liệu sai làm người dùng mất niềm tin").
- A first sentence that links it to the previous insight.
- A small table of the counts behind it: `| What | Competitor | Count | Source |`.
- 2–3 short direct quotes with review ID and "nguồn" link, from different competitors or platforms when the inputs have them; fewer only if the inputs have no more, and say so.
- **Ý nghĩa:** what it means for the product. Say so when this is an inference.
- The source footnote.

Competitor research alone cannot prove an assumption about users: never use "True / False", and say what would confirm it (usually interviews). See "Assumptions check".

## Writing

- Write in connected sentences that follow one another logically. Every sentence must carry data, an evidenced claim, or a limit of the data. No lead-in or bridge sentences about the report's own structure ("Phần này…", "Phần 3 cho…"); the contents and "Nguồn" lines do that.
- Neutral voice: do not address the reader ("bạn"), name who wrote or decides, or mention earlier rounds, tools or scripts ("lượt trước", "hook"). Say status by stage, e.g. "giai đoạn draft, sẽ hoàn thiện sau khi có dữ liệu phỏng vấn". Limits of data describe the data, not the tool.
- A heading or conclusion must not claim more than its table: name the exact feature that has the count, and say "chỉ có ở một phần các app" for the rest. Avoid jargon ("mức vào cửa", "phần lõi"); say "điều tối thiểu phải có".
- Before saving, search the report body for "phần này", "bạn", "lượt trước", "theo yêu cầu", "hook", "script"; each hit needs a reason to stay. Fix wording found in a copied appendix in its source file, then rerun the script.
- One idea per sentence; one idea per table cell or bullet.
- Say what the product or app does, not just a feature name: "app tự tính xem cả nhóm chuyển tiền cho nhau thế nào để số lần chuyển ít nhất", not "gợi ý bù trừ". "tất toán", "Concept test" and "Heuristic evaluation" stay as they are.
- Name the effect precisely: "ghi khoản chi nhanh chóng, ít bước", not "ghi khoản chi ngắn".
- In research questions, say what is being counted or asked; do not join two questions with "hoặc".
- Check `lesson-learned/` for writing mistakes already recorded.
- Follow the "nguồn" link and direct quote rules of `evaluating-competitors-products`.
- Every project file named as a source ("Nguồn:" lines, `Depends on`, inline mentions) is a clickable markdown link with a path relative to the report, URL-encoded (`%20` for space, `%28` `%29` for parentheses), so the reader can open it: `[`Competitor-list-v4.md`](Competitor-list-v4.md)`; files in `02-research/archive/` as `../archive/…`; project files as `../../README.md`, `../assumptions.md`. Link every mention, not only the first.
- Match the user's language.

## Output

A markdown report in the user's language following "Structure". After saving, tell the user what they still need to provide or confirm (period, audience, any N/A that blocks a section). Convert to slides or Word only if asked.

## Check before finishing

- Every row of the input tables appears in the appendix (guaranteed when the script was used).
- Part 5 covers every assumption in `assumptions.md` (none skipped) and each new assumption has a signal, a verification method and a priority.
- Parts 1–6 have a "nguồn" link for each claim and each insight has its table and quotes.
- Every file named as a source in parts 1–6 and in `Depends on` is a link, and every relative link opens an existing file (check with a script). Appendix text copied by the script stays verbatim.
- If an input is too thin to support this (no quotes, claims without links), say which one and suggest re-running that stage. Do not invent what is missing.

## Saving

Save to `02-research/competitors/Competitor-research-report-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row): `# Competitor research report`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | Competitor-list-vN.md, Competitor-evaluation-vN.md, Competitor-findings-vN.md |`, `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`. Name the file `Competitor-research-report-vN.md` (no date in the file name). If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Inputs named `…-vN.md` mean the latest version in the folder unless the user names one; in `Depends on` write the exact file names used.

## Rules

- Do not open raw files in `02-research/competitors/reviews/` unless the user asks or to verify one quote. Never copy raw reviews into the report.
- No new analysis. If compiling reveals a gap or contradiction in the inputs, report it to the user instead of resolving it.
- Competitor findings are hypotheses, not user evidence: no source ID (S01...). Interview results the user adds go in a separate, labeled section with source IDs and anonymized data.
- New assumptions (5.2) stay in the report as proposals; do not edit `assumptions.md` unless the user asks.
- Headline numbers only from counts in the inputs, with the calculation shown.
