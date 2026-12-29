---
name: generate-interview-question
description: Generate the interview script and the concrete questions asked to participants, from an existing research plan (which contains the research questions). Use after user-interview-preparation, or when the user asks for interview questions, an interview script, a discussion guide, "câu hỏi phỏng vấn" or "kịch bản phỏng vấn".
---

# Generate interview question

| Field | Value |
|---|---|
| Type | Skills |
| Version | v5 |
| Last Updated | 29/12/2026 |

---

Turns the *research questions* in the research plan (what the team wants to learn) into the *interview questions* (what is said to participants), with the scripts. Run after `user-interview-preparation`.

## Inputs

Latest versions in `02-research/interviews/` unless the user names others:

- `Research-plan-vN.md` (required): research questions, researched activity, phases, roles, interview flow and timing, consent and anonymization plan. If missing, stop and suggest running `user-interview-preparation` first.
- `Competitor-findings-vN.md` (optional), as hypotheses only.

## Principles

- An interview collects what people *say*, not what they *do*. Ask about specific past events, not opinions or hypotheticals.
- Everything is a draft for the user to edit. Do not invent participants, answers or findings.
- **Timeline is the skeleton.** Questions follow the researched activity: before → during → after, walking through the most recent real instance step by step.
- **Review factors are a check, not a source of questions.** Run them after the questions are written. Their names are never said to the participant.
- Never copy the research question as-is: it is the team's unknown, not the participant's question.

## Step card

For the interviewer only, not read aloud. Fill one per step the participant describes: trigger → who → action → tool → information in/out → why this way → feeling → difficulty (how often, consequence) → workaround → what if it goes wrong → next step. Ask only for the empty fields, in the participant's words.

## Review factors

The same 12 factors as in `evaluating-competitors-products`, turned into behavior angles. They apply to whatever the participant uses (app, chat, notes, spreadsheet, memory), not only to apps.

| Factor | Covers in reviews | Interview angle |
|---|---|---|
| Quality | reliability, bugs, crashes, speed, accuracy | A time something was wrong, missing, slow or had to be redone |
| Design | UI, ease of use, learning curve, onboarding | The first time they or others tried this way; who did not follow |
| Features | what users love, missing features, depth versus simplicity | What works well; what they work around |
| Value for money | price versus worth, billing problems, hidden fees | Time and effort spent; anything paid, unexpected fees |
| Support and docs | response time, helpfulness, documentation | Who or what they turned to when they did not know how |
| Integrations and compatibility | other tools, import/export, platforms and devices | Moving information between tools or devices; sharing it out |
| Updates | release pace, regressions after updates | A change in the tool or way of doing it that got in the way |
| Scale | large data, many users, big teams | What differs when there are more people, days or items |
| Trust | security, privacy, data loss, account and refund issues | Who can see or change what; anything lost or doubted |
| Fit | which segments and use cases are happiest or unhappiest | Situations or groups where this way works or does not |
| Switching | why users leave, alternatives they name | What they did before, what made them change or stay |
| Trend | newer versus older reviews in the sample | The latest time compared with earlier times |

Coverage rules:

- Every factor is covered by a question or probe, or marked "N/A" with a reason. No silent gaps.
- Every phase (before, during, after) has at least one must-ask question.
- Do not add a question only to fill a factor cell. When depth and factor coverage compete, keep depth and mark N/A.

## Steps

1. **Read the inputs.** Confirm the researched activity, phases, roles and time split with the user if anything is unclear.
2. **Draft questions** from the research questions, phase by phase, with a version per role where the path differs. Each research question gets at least one interview question.
3. **Rewrite every closed question** ("có… không?") as an open one about a specific past event ("Kể về lần gần nhất bạn…").
4. **Limit** to about 15–18 questions per participant; depth comes from step cards and probes, not from more questions.
5. **Ladder** each topic: specific event → details (when, where, with whom) → why → consequence → what they did next → alternatives and decision criteria.
6. **Keep 20–30% for open discovery** on unknowns the research questions leave open.
7. **Avoid leading.** Do not name competitors, factors, or repeat review complaints ("bạn có thấy X phiền không?" becomes "kể lần gần nhất bạn gặp tình huống đó"). Ask unaided first; name competitors or show screens only near the end, and only if the user wants a direct comparison.
8. **Mark** must-ask and nice-to-have, and what to cut if time runs out.
9. **Optional demonstration:** ask them to handle a few made-up items the way they usually do, and note what they actually do.
10. **Write the scripts:** opening (purpose, no right or wrong answers, consent, recording, right to skip or stop; follow the plan's consent section), playback (read the step list back; the participant corrects and fills gaps), wrap-up ("Còn điều gì bạn muốn chia sẻ thêm không?", thanks, permission to follow up).
11. **Check coverage:** map each question to a research question, then run the factor and phase rules above. Cut questions that map to nothing (open-discovery excepted).

## Output

One `.md` file in the user's language:

**1. Scripts**: opening, playback, wrap-up, and the step card.

**2. Questions**: per part from the plan's interview flow (walkthrough split into Before, During, After; then jobs and difficulties):

| # | Question | Role | Must-ask? | Research question # | Competitor finding | Follow-ups and probes (depth ladder) |
|---|---|---|---|---|---|---|

**3. Coverage**: three tables.

| Research question # | Question # |
|---|---|

| Factor (all 12) | Question # | Note or N/A reason |
|---|---|---|

| Phase | Must-ask question # |
|---|---|

**4. Cut list**: what to drop first if time runs out.

**5. Readiness check**: no closed questions, no leading questions, every research question and factor covered or marked N/A, guide piloted (or "chưa pilot").

## Saving

Save to `02-research/interviews/Interview-questions-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row) (`# Interview questions`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | Research-plan-vN.md |` (exact name used), `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`). No date in the file name. If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Never write into `02-research/interviews/`.

## Rules

- Questions are open-ended, about specific past events, and neutral; no hint of an answer. Use plain language the participant would use, not research jargon.
- Mark any assumption about participants or product as "cần xác nhận".
- Competitor findings are hypotheses, not evidence: no source ID (S01...).
- Match the user's language.
