---
name: competitor-findings
description: Turn competitor research into findings: what to prioritize or keep, what to avoid, a feature list (must-have, opportunity, USP candidates), and what needs deeper research with a suggested method. Use after competitor research, or when the user asks for competitor insights, takeaways, risks, or what to research next.
---

# Competitor findings

| Field | Value |
|---|---|
| Type | Rules |
| Version | v8 |
| Last Updated | 29/12/2026 |

---

## Steps

1. **Inputs**: `02-research/competitors/Competitor-list-vN.md` and `Competitor-evaluation-vN.md`. If either is missing, ask the user to run the earlier skill first; never fill the gap from memory. Ask what product or feature the findings are for, and who the target user is and what core job it serves (needed to judge what could be a selling point).
2. **List the signals**: recurring praise and complaints, feature gaps, pricing patterns, switching reasons, trend, which segments are happy or unhappy, what competitors' features and design have in common.
3. **Cross-check.** A signal seen across several competitors or platforms is stronger than one seen once. Signals that conflict, rest on one source, or are "N/A" are not conclusions: send them to research.
4. **Label the basis**: *User voice* (what reviewers say) or *Market pattern* (most competitors do the same thing, seen in the Features, Pricing and Overview tables).
5. **Group by theme** (e.g. information display, navigation, guidance and warnings, pricing, trust) instead of one flat list.
6. **Sort into three buckets:**
   - **Prioritize / Keep**: *Solve* = a problem that recurs across competitors and is still unsolved. *Keep* = a strength users repeatedly praise and likely expect.
   - **Avoid / Reconsider**: choices that repeatedly cause complaints, trust or pricing backlash, declining sentiment, or a trade-off where one segment loves what another hates.
   - **Needs research**: weak, conflicting or missing evidence, and anything asking *why*, *how many* or *how much*.
7. **Write each finding as a chain**: Quan sát (what the research shows, with counts and links) → Lập luận (why that leads to this conclusion for the user's job) → Kết luận. If a step is your inference, label it "suy luận" and cap confidence at Weak.
8. **Rank** each bucket by how many competitors show the signal and how much it affects the user's job.
9. **Suggest a research method** for each open question: name the question type (why, how many, can they do it, how to organize, would they pay, over time, in a group), pick from the guide below, give one main method (a second only if it covers a gap the first leaves), state the effort, and add a low-effort option if time, budget or access to users is unknown.
10. **Build the feature list** from the Features table and review findings. Count how many compared competitors offer each feature (Yes or Partial) and place it in one group ("most" = more than half; always show counts):
    - **Must-have / Keep**: most competitors offer it, or reviews repeatedly praise it. Leaving it out would be noticed.
    - **Opportunity**: reviews repeatedly criticize how it works, or a recurring need is met poorly or not at all. Room to do better, not yet a differentiator.
    - **USP candidate**: an opportunity that (a) most competitors lack or do poorly, (b) matters to the target user and core job, ideally tied to a recurring complaint or switching reason, and (c) is not a must-have. At most 3, each with what would have to be true for it to work as a selling point.
    A feature nobody offers may be proposed only if reviews show an unmet need behind it (recurring complaint, workaround, switching reason); phrase it as the need to explore, not an invented feature. If the Features table is "N/A" for most competitors, coverage is unknown: move the feature to table 3.

## Method guide

| Type of question | Suggested method | Effort |
|---|---|---|
| Why, how, context, motivation, workarounds, decisions | Deep user interview (including "switch" interviews) | Medium |
| What people actually do vs say | Contextual inquiry / field observation; diary study | Medium–High |
| How common, how much it matters, preference | Survey (including Kano for feature value) | Medium |
| Can users complete the task | Usability test on competitor products; heuristic evaluation (quick, no recruiting) | Low–Medium |
| How to organize information or menus | Card sorting, tree testing | Low–Medium |
| Willingness to pay, price level | Pricing survey (Van Westendorp, conjoint), concept test | Medium |
| Is the idea attractive before building | Concept test, prototype test, fake door, Wizard of Oz | Low–Medium |
| Behavior at scale (only if usage data exists) | Analytics review | Low if data exists |
| Group decisions and dynamics | Observe a group doing the task; focus group (beware groupthink) | Medium |
| More coverage of public voice | Extend review mining to forums, social groups, more platforms (still hypotheses) | Low |

Combine in order when needed: interview or observation first to find options, survey or test next to measure them. People often say they want something and then do not use or pay for it, so prefer a behavioral method when a finding depends on actual behavior.

## Output

In the user's language, in this order:

**Headline**: 1–2 sentences with the main takeaway. Add a number only if computed from the research counts, with the calculation shown (e.g. "21/34 lời phàn nàn thuộc nhóm hiển thị thông tin"); never borrow a percentage from elsewhere.

**1. Prioritize / Keep**

| # | Theme | Finding | Solve or Keep | Basis | Evidence and reasoning | Confidence |
|---|---|---|---|---|---|---|

**2. Avoid / Reconsider**

| # | Theme | Finding | Basis | Evidence and reasoning | Confidence |
|---|---|---|---|---|---|

**3. Needs further research**

| # | Open question | Why it is unclear | Suggested method | Why this method | Effort | What to ask or test |
|---|---|---|---|---|---|---|

**4. Feature list** (final summary of what to build, keep and differentiate on; rows ordered by group)

| # | Feature | Group | Competitor coverage | What users say | Why it belongs here | Confidence | Next check |
|---|---|---|---|---|---|---|---|

- **Group**: Must-have / Keep, Opportunity, or USP candidate.
- **Competitor coverage**: e.g. "3/4: A, B (Yes), C (Partial); D: No"; "N/A" where the Features table has no information.
- **What users say**: recurring praise or complaints about it, with counts and "nguồn" links, one per line, plus one direct quote when reviews mention it.
- **Why it belongs here**: one or two sentences applying the group rule.
- **Next check**: what would confirm it (for a USP candidate, usually an interview or survey from table 3), or "N/A".

**Evidence and reasoning** cell, always these lines (`<br>` with "•"):
• Quan sát: what the research shows, naming competitors, platforms and counts; each observation has its own "nguồn" link.
• Trích dẫn: at least one direct review quote with its ID and link, copied from the evaluation or `Review-coding-vN.md`; if there is none (e.g. a Market pattern), write "không có quote" and why.
• Lập luận: "Vì … nên …".

**Finding** is one sentence starting with an action verb (Giữ, Giải quyết, Tránh, Cân nhắc, Làm rõ) and naming the specific thing, e.g. "Sắp xếp lại danh mục chức năng để người dùng tìm được lựa chọn nhanh hơn", not "Tối ưu trải nghiệm".

- **Confidence**: Strong (several competitors and platforms agree), Moderate (a few sources), Weak (one source or an inference).
- **Why it is unclear**: conflicting, one source, N/A, segment difference, or a why/how-many question.

**Notes**: define only the terms used (Solve, Keep, Must-have, Opportunity, USP candidate, User voice, Market pattern, confidence levels, each method suggested). A USP candidate comes from competitor research only and is not confirmed until users validate it.

If table 3 includes interviews, suggest `user-interview-preparation` next.

## Saving

Save to `02-research/competitors/Competitor-findings-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row): `# Competitor findings`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | Competitor-list-vN.md, Competitor-evaluation-vN.md |`, `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`. Name the file `Competitor-findings-vN.md` (no date in the file name). If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Inputs named `…-vN.md` mean the latest version in the folder unless the user names one; in `Depends on` write the exact file names used. Never write into `02-research/interviews/` or `02-research/interview-insights/`: they need real interview source IDs, which competitor findings do not have.

## Writing rules

- Plain, short sentences, one idea each. A theme or finding title must not claim more than its counts, and no jargon ("mức vào cửa", "phần lõi"). No mixed-language shorthand; no vague words ("tối ưu", "cải thiện trải nghiệm") without saying what exactly.
- One idea per line in cells, "nguồn" links after each claim, direct quotes preferred (as in `evaluating-competitors-products`).
- A reader can follow each finding from research to conclusion without opening another file. Do not shorten evidence to save space.

## Rules

- No finding without an observation and a reason; if it cannot be traced to the research tables, drop it or move it to table 3.
- Do not open raw files in `02-research/competitors/reviews/` unless the user asks or to verify one quote. Use `Competitor-evaluation-vN.md` and `Review-coding-vN.md`.
- Use only what is in the research outputs; never add competitors, features, ratings, quotes or percentages from memory, or from what "most apps usually have". Carry over "N/A" and "chưa kiểm chứng" as they are.
- Findings are hypotheses from public research, not user evidence: no source ID (S01...).
- The user decides scope and what to build; findings, the feature list and USP candidates are suggestions ("gợi ý").
- Match the user's language.
