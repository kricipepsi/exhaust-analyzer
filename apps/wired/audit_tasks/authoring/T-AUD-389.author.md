# T-AUD-389 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-385/386/387 (delta sweep, tiers of the 36 new cited documents). `ruling.py --profile delta slices
T-AUD-388 T-AUD-389 T-AUD-390`: 77 claims of 123 FOUND have a best cited tier A-D (B 26, C 51); 46 rest only on X
documents (agent-memory notes) and stay OPEN for research prompts. Tier 2, Opus 5.5 medium headless. Pattern
T-AUD-297 (accepted), with the T-AUD-334 "different quantity" clause.

### Verified context ###
1. `slices_delta.csv` holds 26 rows of slice T-AUD-389.
2. `ruling.py --profile delta build/check` reads `delta-sweep-20261210` units `*_d*.md` (T-AUD-385).

### Rulings and the tradeoff that lost ###
- Verdict rules as T-AUD-297/334. Lost: ruling the X-only claims from the memory notes (not checkable at source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `OK T-AUD-389: 26 claims, ...` after filling |
| step 2 | DEFERRED | only the four Files to touch |

### Exclusivity ###
Writes only RULING_T-AUD-389.csv and EVIDENCE_T-AUD-389.md; sibling slices write their own.

### Progress hook ###
T-AUD-389: delta ruling slice 2/3, 26 claims.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
