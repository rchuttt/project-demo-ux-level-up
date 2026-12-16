---
name: user-interview-preparation
description: Prepare before user interviews: research goals, recruiting, logistics, interview flow, a step-by-step behavior guide (feeding job steps, JTBD, journey and user flow) and pilot, using competitor findings if available. Use when the user is about to interview users or asks for interview questions, a screener, "phỏng vấn người dùng", or "chuẩn bị phỏng vấn".
---

# User interview preparation

**Type:** Rules

**Last Updated:** 16/12/2026

---

## Principles

- An interview collects what people *say* (attitudes, memories), not what they *do*. To see behavior or test a design, use observation or a usability test instead, or combine them.
- The user decides who to interview and why. Draft options and ask them to confirm; never fill these in silently.
- Everything below is a draft for the user to edit. Do not invent participants, answers or findings.
- **Depth before breadth.** The main goal is the current behavior: each step of the job, why it is done that way, what is hard and what the participant wants to be different.
- **Timeline is the skeleton.** Questions follow the researched activity: before → during → after, walking through the most recent real instance step by step.
- **Review factors are a check, not a source of questions.** Run them after the guide is built. Their names are never said to the participant.
- **Current state only.** Interviews give the current journey and flow. The future product flow is designed later, from the chosen concept.

## Target data

**Internal guidance only: never copy this section or its table into the output document.** Use it to write and check the questions. The guide must collect what the later deliverables need. Check the project's templates (for example `03-define/`, `04-ideate/`) and add their fields.

| Deliverable | Data needed |
|---|---|
| Job steps and current user flow | Ordered steps, triggers, actor, action, tool, information in and out, branches, errors and recovery, how it ends |
| User journey | Per stage: actions, touchpoints, feelings, pains, opportunities |
| Jobs to be done | Situation, motivation, desired outcome, how they know it is done; functional, emotional and social jobs; forces: push, pull, anxiety, habit |
| Problems to solve | Hardest step, frequency, consequence, workaround, what they want different |

**Step card**, filled for each step the participant describes: trigger → who → action → tool → information in/out → why this way → feeling → difficulty (how often, consequence) → workaround → what if it goes wrong → next step. Ask only for the empty fields, in the participant's words; do not read the card aloud.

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

1. **Research goals.** Keep in mind the deliverables the data must feed (see Target data; do not write them out). Ask what the team needs to learn and which decision it informs. Write one concrete goal tied to a specific behavior or motivation, then 3–5 research questions. "Learn about users" is too broad.
   - Name the **researched activity** and where each phase starts and ends; ask the user to confirm. Example, splitting money on a group trip: before (planning, deposits, tickets paid in advance, how they were noted), during (who pays, who notes, when), after (totalling, transferring, disputes, unpaid debts).
2. **Review competitor research (if any).** Look in `02-research/competitors/` (`competitor-findings.md`, `competitor-evaluation.md`, `competitor-list.md`) and ask if it is elsewhere. If none, write "chưa có competitor research" and continue. Otherwise turn findings into topics, and tag each with a phase and a factor:

   | Finding | How to explore it |
   |---|---|
   | Recurring praise | Do our target users value this too, and why? |
   | Recurring complaints | Ask about the last time they hit a similar problem and what they did. |
   | Missing or different features | Ask about workarounds, not "would you like feature X". |
   | Pricing, plans, free tier | Have they paid for this kind of product, and what decided it? |
   | Switching reasons, alternatives | What do they use now, why, and why did they switch? |
   | Substitutes (spreadsheets, chat groups) | Walk through how they do it today, step by step. |
   | Happy or unhappy segments | Source for screener criteria and segment probes. |

   Treat every finding as a **hypothesis from public reviews** ("giả thuyết từ review công khai"), not evidence. Public reviews are biased (extreme opinions, little context), so they cannot be the only source of topics.
3. **Recruit.**
   - Criteria: who must be in (must-have behaviors, context), who to exclude, how many groups.
   - Screener: 3–5 questions on behavior, not opinions, that do not reveal the "right" answer. With competitor research, ask what they use today (main competitor, a substitute, nothing) so the sample covers each.
   - Roles: list the roles that live the job differently (for example the one who keeps the accounts and a member). Each role has its own path, so recruit and question them separately.
   - Number: 5–7 per group, stop when new interviews bring no new insight. To build a journey, aim for at least 5 in total with 2 or more per role; with fewer, label every deliverable "tạm thời".
   - Sources: personal network, current or former users, community groups, street intercepts, paid panels. Plan incentives and 1–2 backups for no-shows.
4. **Logistics and roles.** Format (in person or remote), place or tool, about 45–60 min, one interviewer plus one note-taker, about 30 min between sessions. If alone, record.
5. **Consent and data.** Decide what to say about purpose, data use, recording, and the right to skip or stop. Demonstrations use made-up data; never capture real ledgers, chats or screens. Anonymize: no real names, phone numbers or account numbers in notes. Keep recordings, raw transcripts and photos in `02-research/interviews/raw/` (git-ignored); only anonymized notes (S01.md...) are committed.
6. **Interview flow**, same order every time, about 60 min:
   - Opening (~5 min): introduce yourself, purpose, no right or wrong answers, consent.
   - Warm-up and overview (~5 min): context, role, then a quick list of everything they did, in order. This list is the skeleton for the walkthrough.
   - Walkthrough (~30 min): before, during, after of the most recent instance, filling step cards. Adjust the split to where the decision lies.
   - Jobs and difficulties (~10 min): hardest step, what goes well, what matters, earlier ways and what made them change or stay.
   - Playback (~5 min): read the step list back; the participant corrects and fills gaps.
   - Wrap-up (~3 min): "Còn điều gì bạn muốn chia sẻ thêm không?", thanks, permission to follow up.
7. **Interview guide**, built in this order:
   1. Draft questions from the target data, phase by phase, with a version per role where the path differs.
   2. Rewrite every closed question ("có… không?") as an open one about a specific past event ("Kể về lần gần nhất bạn…").
   3. Keep about 15–18 questions per participant; depth comes from step cards and probes, not from more questions.
   4. Map each question to a phase, research question, deliverable and, if available, a competitor finding. Cut those that map to nothing (open-discovery questions excepted).
   5. **Ladder** each topic: specific event → details (when, where, with whom) → why → consequence → what they did next → alternatives and decision criteria.
   6. **Reserve 20–30% for open discovery** on topics competitor research does not cover.
   7. **Avoid leading.** Do not name competitors, factors, or repeat review complaints ("bạn có thấy X phiền không?" becomes "kể lần gần nhất bạn gặp tình huống đó"). Ask unaided first; name competitors or show screens only near the end, and only if the user wants a direct comparison.
   8. Mark **must-ask** and **nice-to-have**, and what to cut if time runs out.
   9. Optional demonstration: ask them to handle a few made-up items the way they usually do, and note what they actually do.
   10. Check the factor coverage rules.
8. **Pilot** once with a colleague or, better, a target user. Time each part; check that the step cards can be filled. Research goals do not change mid-study.
9. **Notes and sufficiency check.** One note per participant with a source ID (S01, S02...): step cards in order, quotes, jobs and difficulties. Within a day, mark empty step-card fields and ask a short follow-up.
10. **Synthesis plan.** In order: step list per role → common job steps and variations → jobs to be done ("Khi [tình huống], tôi muốn [động lực], để [kết quả]") → current journey → current user flow with branches. Every cell carries source IDs; an empty cell says "chưa có dữ liệu".

## Output

One document in the user's language:

**1. Goals**: the researched activity, the three phases, then:

| Research question | Why it matters / decision it informs |
|---|---|

**2. Competitor research findings** (skip if none; say "chưa có competitor research")

| Finding | Source | Hypothesis | What we need to learn | Phase | Factor | Question type |
|---|---|---|---|---|---|---|

**3. Participants**: criteria, target number, sources, incentive, and the screener:

| Screener question | Answer that qualifies | Answer that disqualifies |
|---|---|---|

**4. Logistics**: format, length, roles, tools, schedule template, consent and anonymization plan.

**5. Interview flow**

| Part | Time | Purpose |
|---|---|---|

**6. Interview guide**: opening script, step card, then per part (walkthrough split into Before, During, After), jobs and difficulties, and playback script:

| # | Question | Role | Must-ask? | Research question | Competitor finding | Follow-ups and probes (depth ladder) |
|---|---|---|---|---|---|---|

**7. Coverage**: three tables.

| Deliverable data | Question # |
|---|---|

| Factor (all 12) | Question # | Note or N/A reason |
|---|---|---|

| Topic (research question or competitor finding; include the open-discovery share) | Question # |
|---|---|

**8. Pilot, notes and synthesis**: pilot plan, note template (step cards), sufficiency check, synthesis plan.

**9. Readiness checklist**: goals and deliverables confirmed, competitor research reviewed, each role has a path, target data mapped to questions, no closed questions, 12 factors covered or marked N/A, screener ready, participants scheduled, consent script ready, guide piloted, recording set, anonymization plan set.

## Saving

Save to `02-research/interview-guide.md` with the project file header: `# Interview guide (Tuần 2)`, `**Type:** Wiki`, `**Last Updated:** dd/mm/yyyy`, `---`. Ask before replacing an existing file. Never write into `02-research/interviews/`: it is for real interview notes (S01.md...), not preparation.

## Rules

- Questions are open-ended, about specific past events, and neutral; no hint of an answer. Use plain language the participant would use, not research jargon.
- Mark any assumption about participants or product as "cần xác nhận".
- Do not open raw files in `02-research/competitors/reviews/` unless the user asks. Use `competitor-findings.md` and `competitor-evaluation.md`.
- Competitor findings are hypotheses, not evidence: no source ID (S01...). After interviews, notes follow project rules: anonymized, with source IDs, no recordings committed.
- Match the user's language.
