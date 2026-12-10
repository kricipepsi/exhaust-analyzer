# T-AUD-387 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-385 (delta sweep COMPLETED; 36 cited documents without a tier). Tier 2, Opus 5.5 medium headless
(operator 2026-12-09: Opus for tier 2 while agy is out). Pattern T-AUD-289 (accepted).

### Verified context ###
1. `source_tiers/slices.csv` holds 18 rows of slice T-AUD-387 (`tiers.py delta T-AUD-386 T-AUD-387`, commit 982f3933).
2. `tiers.py build/check` unchanged since T-AUD-289 apart from the `delta` command (T-AUD-385).

### Rulings and the tradeoff that lost ###
- Agent-memory notes L0913-L0928 are X. Lost: D (would let a compilation count beside a second A-C source; the
  original it quotes is not in the register, so the quote cannot be checked at its source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `OK T-AUD-387: 18 documents, ...` after filling |
| step 2 | DEFERRED | only the three Files to touch |

### Exclusivity ###
Writes only TIERS_T-AUD-387.csv; the sibling slice writes its own file.

### Progress hook ###
T-AUD-387: source tiers, delta slice, 18 documents.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
