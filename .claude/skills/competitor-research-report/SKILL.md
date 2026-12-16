---
name: competitor-research-report
description: Compile competitor research outputs into a report organized by sections, written as a connected narrative. Use when the user wants to write up, present or summarize competitor research for stakeholders, "làm báo cáo", or "tổng hợp thành report".
---

# Competitor research report

**Type:** Rules

**Last Updated:** 16/12/2026

---

## Steps

1. **Inputs**: `competitor-list.md`, `competitor-evaluation.md` and `competitor-findings.md` in `02-research/competitors/`. If one is missing, ask the user to run it first. For part 1 also read `README.md`, `01-context/original/brief.md`, `01-context/product-draft.md`, `02-research/assumptions.md` and `02-research/interviews/` if they exist. Ask for what no file records: research period, audience, language.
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
| 2 | Competitor list | One compact table: competitor, type, tier, why selected; define Direct, Indirect, Deep, Watch before the table | `competitor-list` |
| 3 | Competitor insights | 4–7 numbered insights (see "Insights") | `competitor-evaluation`, `competitor-findings` |
| 4 | Key findings | 4.1 Nên giữ / làm; 4.2 Nên tránh / cân nhắc; 4.3 Danh sách tính năng (must-have, opportunity, USP candidates and what must be true) | `competitor-findings` tables 1, 2, 4 |
| 5 | Assumptions check (only if assumptions exist) | Each assumption: Supported / Contradicted / Not enough evidence, the signal behind it and how to confirm it; then new information no assumption covers | `assumptions.md`, `competitor-findings` |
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

### Insights

Order them so each builds on the one before: what competitors share, what users praise, what they complain about, where information is missing. Each insight has:

- A heading that is a takeaway sentence, not a topic label ("Số liệu sai làm người dùng mất niềm tin").
- A first sentence that links it to the previous insight.
- A small table of the counts behind it: `| What | Competitor | Count | Source |`.
- 2–3 short direct quotes with review ID and "nguồn" link, from different competitors or platforms when the inputs have them; fewer only if the inputs have no more, and say so.
- **Ý nghĩa:** what it means for the product. Say so when this is an inference.
- The source footnote.

Competitor research alone cannot prove an assumption about users: never use "True / False", and say what would confirm it (usually interviews).

## Writing

- Write in connected sentences that follow one another logically. Open each part with one sentence saying how it follows from the previous part.
- One idea per sentence; one idea per table cell or bullet.
- Say what the product or app does, not just a feature name: "app tự tính xem cả nhóm chuyển tiền cho nhau thế nào để số lần chuyển ít nhất", not "gợi ý bù trừ". "tất toán", "Concept test" and "Heuristic evaluation" stay as they are.
- Name the effect precisely: "ghi khoản chi nhanh chóng, ít bước", not "ghi khoản chi ngắn".
- In research questions, say what is being counted or asked; do not join two questions with "hoặc".
- Check `lesson-learned/` for writing mistakes already recorded.
- Follow the "nguồn" link and direct quote rules of `evaluating-competitors-products`.
- Match the user's language.

## Output

A markdown report in the user's language following "Structure". After saving, tell the user what they still need to provide or confirm (period, audience, any N/A that blocks a section). Convert to slides or Word only if asked.

## Check before finishing

- Every row of the input tables appears in the appendix (guaranteed when the script was used).
- Parts 1–6 have a "nguồn" link for each claim and each insight has its table and quotes.
- If an input is too thin to support this (no quotes, claims without links), say which one and suggest re-running that stage. Do not invent what is missing.

## Saving

Save to `02-research/competitors/competitor-research-report.md` with the project file header: `# Competitor research report (Tuần 2)`, `**Type:** Wiki`, `**Last Updated:** dd/mm/yyyy`, `---`. Ask before replacing an existing file.

## Rules

- Do not open raw files in `02-research/competitors/reviews/` unless the user asks or to verify one quote. Never copy raw reviews into the report.
- No new analysis. If compiling reveals a gap or contradiction in the inputs, report it to the user instead of resolving it.
- Competitor findings are hypotheses, not user evidence: no source ID (S01...). Interview results the user adds go in a separate, labeled section with source IDs and anonymized data.
- Headline numbers only from counts in the inputs, with the calculation shown.
