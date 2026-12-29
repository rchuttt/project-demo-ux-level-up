# Design principles: Split Palz

| Field | Value |
|---|---|
| Type | Wiki |
| Version | v3 |
| Written by | AI, reviewed by user |
| Depends on | S01.md, S02.md, S03.md, Competitor-research-report-v1.md |
| Created | 22/12/2026 |
| Sources | S01, S02, S03, Competitor-research-report-v1.md |
| Last Updated | 22/12/2026 |

---

Less math, more memories: splitting money should never get in the way of the trip. Use these five principles to make and review every design decision in Split Palz. When two of them conflict, the one listed first wins.

## 1. Accurate

**Every amount adds up, and nothing gets lost.** Money is involved, so every number must be exact: what people paid always matches what is split between them, and what they recorded stays recorded.

*This does not mean asking users to confirm every entry.*

- Do all balances add up to exactly zero?
- Is any remainder from rounding assigned by a clear rule?
- Are likely input errors caught before they affect any balance?
- If the connection drops or the page closes, is the entry still there?

## 2. Quick & Simple

**Record first, detail later.** An expense can be saved with the minimum the split needs and completed afterwards. Every action takes as few steps as possible.

*This does not mean skipping information the split needs.*

- Can this be done with fewer taps, fields or screens?
- Can people do it on the move, without interrupting the trip?
- Can a first-time user start right away?

## 3. Transparent

**No number without an explanation, no change without a trace.** Users can trace and double-check how any amount was reached, and see who changed it and when.

*This does not mean showing other people's numbers, or locking entries so mistakes cannot be fixed.*

- Can users see which expenses make up this amount?
- Can they see how each expense was split?
- If something looks wrong, can they locate and correct it?
- Can people see who edited or deleted an expense that affects them?
- Can a wrong change be undone?

## 4. Automated

**The product does the math, not the user.** Whatever the product can calculate, it calculates automatically, keeping manual work to a minimum.

*This does not mean locking the result: people can still override it.*

- Are users ever asked to calculate something manually?
- Can the product fill in this information instead of asking for it?
- Does everything update automatically when an expense changes?
- Can users see and override what was calculated for them?

## 5. Flexible

**Equal by default, adaptable to every group.** Groups split money in different ways. The equal split is the default, and other methods are one step away.

*This does not mean adding an option for every case.*

- Can people be included in or excluded from a single expense?
- Can unequal shares be handled when the group needs them?
- Does the equal split remain just as quick?
