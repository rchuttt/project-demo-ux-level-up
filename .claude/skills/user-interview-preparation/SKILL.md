---
name: user-interview-preparation
description: Prepare before user interviews and produce one file, a research plan (goals, research questions, recruiting, logistics, flow, pilot, synthesis), using competitor findings if available. Use when the user is about to interview users or asks for a research plan, research questions, a screener, "phỏng vấn người dùng", or "chuẩn bị phỏng vấn". Interview scripts and concrete questions are made by generate-interview-question.
---

# User interview preparation

| Field | Value |
|---|---|
| Type | Skills |
| Version | v8 |
| Last Updated | 29/12/2026 |

---

Produces **one file**: a *research plan* (what, who, how, when) that contains the *research questions* (the core unknowns the team wants answered). The interview script and the questions asked to participants are a separate skill, `generate-interview-question`, run after this one.

## Principles

- A **research question** is the core unknown the team wants to answer to guide the study. It is written for the team, not for the participant. Do not phrase it as something to ask aloud.
- An interview collects what people *say* (attitudes, memories), not what they *do*. To see behavior or test a design, use observation or a usability test instead, or combine them.
- The user decides who to interview and why. Draft options and ask them to confirm; never fill these in silently.
- Everything below is a draft for the user to edit. Do not invent participants, answers or findings.
- **Depth before breadth.** The main goal is the current behavior: each step of the job, why it is done that way, what is hard and what the participant wants to be different.
- **Timeline is the skeleton.** The researched activity is split into before → during → after.
- **Current state only.** Interviews give the current journey and flow. The future product flow is designed later, from the chosen concept.

## Target data

**Internal guidance only: never copy this section or its table into the output.** Use it to write and check the research questions. Together they must collect what the later deliverables need. Check the project's templates (for example `03-define/`, `04-ideate/`) and add their fields.

| Deliverable | Data needed |
|---|---|
| Job steps and current user flow | Ordered steps, triggers, actor, action, tool, information in and out, branches, errors and recovery, how it ends |
| User journey | Per stage: actions, touchpoints, feelings, pains, opportunities |
| Jobs to be done | Situation, motivation, desired outcome, how they know it is done; functional, emotional and social jobs; forces: push, pull, anxiety, habit |
| Problems to solve | Hardest step, frequency, consequence, workaround, what they want different |

## Steps

1. **Research goals.** Keep in mind the deliverables the data must feed (see Target data; do not write them out). Ask what the team needs to learn and which decision it informs. Write one concrete goal tied to a specific behavior or motivation. "Learn about users" is too broad.
   - Name the **researched activity** and where each phase starts and ends; ask the user to confirm. Example, splitting money on a group trip: before (planning, deposits, tickets paid in advance, how they were noted), during (who pays, who notes, when), after (totalling, transferring, disputes, unpaid debts).
2. **Review competitor research (if any).** Look in `02-research/competitors/` (`Competitor-findings-vN.md`, `Competitor-evaluation-vN.md`, `Competitor-list-vN.md`) and ask if it is elsewhere. If none, write "chưa có competitor research" and continue. Otherwise turn findings into topics, and tag each with a phase:

   | Finding | How to explore it |
   |---|---|
   | Recurring praise | Do our target users value this too, and why? |
   | Recurring complaints | Has the target user hit a similar problem, and what did they do? |
   | Missing or different features | What workarounds exist? (never "would you like feature X") |
   | Pricing, plans, free tier | Have they paid for this kind of product, and what decided it? |
   | Switching reasons, alternatives | What do they use now, why, and why did they switch? |
   | Substitutes (spreadsheets, chat groups) | How do they do it today, step by step? |
   | Happy or unhappy segments | Source for screener criteria and segment probes. |

   Treat every finding as a **hypothesis from public reviews** ("giả thuyết từ review công khai"), not evidence. Public reviews are biased (extreme opinions, little context), so they cannot be the only source of research questions.
3. **Research questions** (a section of the research plan, not a separate file). Write 5–8 questions, each a core unknown, not an interview question. Good: "Ai trong nhóm giữ sổ chi tiêu và vì sao họ nhận vai đó?" Bad: "Bạn có hay giữ sổ không?" For each:
   - Phase (before / during / after / across).
   - Which deliverable data it feeds (Target data) and the decision it informs.
   - Competitor finding behind it, if any (a hypothesis, not evidence).
   - Priority: **core** (the study fails without it) or **supporting**.
   - Keep 20–30% open for discovery: unknowns competitor research does not cover.
   - Every phase has at least one core question; every deliverable row in Target data is fed by at least one question. Do not add a question only to fill a cell.
4. **Recruit.**
   - Criteria: who must be in (must-have behaviors, context), who to exclude, how many groups.
   - Screener: 3–5 questions on behavior, not opinions, that do not reveal the "right" answer. With competitor research, ask what they use today (main competitor, a substitute, nothing) so the sample covers each.
   - Roles: list the roles that live the job differently (for example the one who keeps the accounts and a member). Each role has its own path, so recruit and question them separately.
   - Number: 5–7 per group, stop when new interviews bring no new insight. To build a journey, aim for at least 5 in total with 2 or more per role; with fewer, label every deliverable "tạm thời".
   - Sources: personal network, current or former users, community groups, street intercepts, paid panels. Plan incentives and 1–2 backups for no-shows.
5. **Logistics and roles.** Format (in person or remote), place or tool, about 45–60 min, one interviewer plus one note-taker, about 30 min between sessions. If alone, record.
6. **Consent and data.** Decide what to say about purpose, data use, recording, and the right to skip or stop. Demonstrations use made-up data; never capture real ledgers, chats or screens. Anonymize: no real names, phone numbers or account numbers in notes. Keep recordings, raw transcripts and photos in `02-research/interviews/raw/` (git-ignored); only anonymized notes (S01.md...) are committed.
7. **Interview flow**, same order every time, about 60 min (structure only; the words come from `generate-interview-question`):
   - Opening (~5 min), warm-up and overview (~5 min), walkthrough of the most recent instance (~30 min), jobs and difficulties (~10 min), playback (~5 min), wrap-up (~3 min). Adjust the split to where the decision lies.
8. **Pilot** once with a colleague or, better, a target user, after the questions exist. Time each part; check that the notes can be filled. Research goals do not change mid-study.
9. **Notes and sufficiency check.** One note per participant with a source ID (S01, S02...): steps in order, quotes, jobs and difficulties. Within a day, mark empty fields and plan a short follow-up.
10. **Synthesis plan.** In order: step list per role → common job steps and variations → jobs to be done ("Khi [tình huống], tôi muốn [động lực], để [kết quả]") → current journey → current user flow with branches. Every cell carries source IDs; an empty cell says "chưa có dữ liệu".

## Output

One `.md` file in the user's language: the research plan.

**1. Goals**: the researched activity, the three phases, the goal, and the decision it informs.

**2. Research questions**

| # | Research question | Phase | Priority | Deliverable data it feeds | Decision it informs | Competitor finding (hypothesis) |
|---|---|---|---|---|---|---|

Then two coverage tables:

| Deliverable data (from Target data) | Research question # |
|---|---|

| Phase (before / during / after) | Research question # (at least one core) |
|---|---|

And **open unknowns**: what the study should stay open to, with the share kept for discovery. If there is no competitor research, write "chưa có competitor research" in place of the last column's content.

**3. Participants**: criteria, roles, target number, sources, incentive, and the screener:

| Screener question | Answer that qualifies | Answer that disqualifies |
|---|---|---|

**4. Logistics**: format, length, roles, tools, schedule template, consent and anonymization plan.

**5. Interview flow**

| Part | Time | Purpose |
|---|---|---|

**6. Pilot, notes and synthesis**: pilot plan, note template, sufficiency check, synthesis plan.

**7. Readiness checklist**: goals confirmed, competitor research reviewed, research questions approved, each role has a path, screener ready, participants scheduled, consent script ready, recording set, anonymization plan set, interview questions made (`generate-interview-question`) and piloted.

## Saving

Save to `02-research/interviews/Research-plan-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row) (`# Research plan`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | Competitor-findings-vN.md (or None if it does not exist) |`, `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`). No date in the file name. If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Inputs named `…-vN.md` mean the latest version in the folder unless the user names one; in `Depends on` write the exact file names used. Never write into `02-research/interviews/`: it is for real interview notes (S01.md...), not preparation. Older `Interview-guide` files stay as they are.

## Rules

- Research questions are for the team: open, specific to a behavior or motivation, neutral. Never write the participant-facing questions here.
- Mark any assumption about participants or product as "cần xác nhận".
- Do not open raw files in `02-research/competitors/reviews/` unless the user asks. Use `Competitor-findings-vN.md` and `Competitor-evaluation-vN.md`.
- Competitor findings are hypotheses, not evidence: no source ID (S01...). After interviews, notes follow project rules: anonymized, with source IDs, no recordings committed.
- Match the user's language.
