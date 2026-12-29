---
name: identify-competitors
description: Find and select direct and indirect competitors for product analysis, with why each was chosen. Use when the user asks for competitors, competitor research, competitive landscape, "đối thủ", or alternatives, even without saying direct/indirect.
---

# Identify competitors

| Field | Value |
|---|---|
| Type | Rules |
| Version | v5 |
| Last Updated | 29/12/2026 |

---

## Steps

1. Confirm the product in one line: user, job to be done, delivery. Ask only if missing.
2. **Widen first.** List everything the user could use for the same job: similar products, adjacent ones, new entrants, and manual workarounds (spreadsheets, chat groups). Sources: Google, app stores, review sites, social media, user interviews.
3. **Sort by overlap** on user, job and solution:
   - **Direct**: overlaps on all three.
   - **Indirect**: overlaps on some, with a subtype: *Substitute* (same job, different solution), *Adjacent* (similar solution, different user or segment), *Emerging* (new entrant moving toward the same users).
4. **Group**: put each competitor in one group so the user can choose which to analyse later. Use the type from step 3 (Direct, Substitute, Adjacent, Emerging). Add a market group (e.g. a local market the user marks as optional) when the scope covers several markets. Do not rank or cut competitors into tiers; list every verified one, mixing established players and startups. If the list has more than about 10, say so and let the user trim it.

## Output

Two tables, Direct first; skip a table with no entries.

**Direct competitors**

| Competitor | Geographic areas | Group | Why selected | Related aspect |
|---|---|---|---|---|

**Indirect competitors**

| Competitor | Geographic areas | Subtype | Group | Why selected | Related aspect |
|---|---|---|---|---|---|

- **Competitor**: name in bold, then the website on a new line in the same cell with `<br>`, e.g. `**Splitwise**<br>[splitwise.com](https://www.splitwise.com)`. Link only the official page; if none is found write "N/A", never guess a URL. Manual workarounds have no link.
- **Geographic areas**: where it actually serves users (e.g. Vietnam, Southeast Asia, global), from its site or app store listing, and whether it serves the target market.
- **Why selected**: the overlap on user, job and solution, then the key difference, e.g. "Overlap: user (nhóm bạn đi chơi), job (ghi chi tiêu và chia tiền), solution (app tính nợ tự động). Khác: cần tài khoản cho mọi thành viên." Direct overlaps on all three; indirect says which overlap and which differ.
- **Related aspect**: Problem solved / Target user / Core feature / Pricing / User experience / User reviews / Business model / Channel.

End with a short **Notes** section defining only the terms used in the tables (from the definitions above).

## Saving

Save to `02-research/competitors/Competitor-list-vN.md` with the project file header (metadata as a `| Field | Value |` table with a `|---|---|` row): `# Competitor list`, `| Type | Wiki |`, `| Version | vN |`, `| Written by | AI |`, `| Depends on | None |`, `| Created | dd/mm/yyyy |`, `| Last Updated | dd/mm/yyyy |`, `---`. Name the file `Competitor-list-vN.md` (no date in the file name). If an earlier version exists, ask the user whether to edit it (recommended) or create the next version; see "Versioning" in `CLAUDE.md`. Inputs named `…-vN.md` mean the latest version in the folder unless the user names one; in `Depends on` write the exact file names used.

## Rules

- Never invent products or facts. "N/A" means the research found nothing; "chưa kiểm chứng" means something was found but not confirmed (keep the source link). Never swap them.
- A substitute based on user behavior needs an interview source ID (S01...); otherwise write "chưa có dữ liệu". `context.md` is a hypothesis, not evidence.
- Match the user's language.
