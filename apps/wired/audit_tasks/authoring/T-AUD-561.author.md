# T-AUD-561 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: handoff `C:/4DApp/handoffs/HANDOFF_20261211_2240.md` "What to distrust": the 9 OPEN corpus routes of the
T-AUD-532 survey Table B were accepted as honest deltas, not fixed. Tier 2 survey, Opus 5.5 medium headless.

### Verified context ###
1. The 9 ids of P0: `sed -n '/^## Table B/,/^## Table C/p' .../T-AUD-532_brettschneider_full_equation.md | grep '^| '`,
   class column `OPEN` without `(accept)` (2026-12-11). Four more are `OPEN (accept)`.
2. The survey Table B cells already name a missing path for CASE-045/CASE-048 (SF-005 from the Mode 06 margin),
   CSV-117 (rank INCOMPLETE_COMBUSTION over POA; ERR-MW-004), EXP-N005 (EF-008 vs SF-001).

### Rulings and the tradeoff that lost ###
- A survey before any fix. Lost: fix rows authored now from Table B cells alone (several share one missing path).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | counts block printed by every run_suite call (T-AUD-532 survey R4) |
| step 2 | DEFERRED | each id followed by `1` |
| step 3 | DEFERRED | only this row's files |

### Exclusivity ###
Writes only its survey, note and RESULT. May run in parallel with gaslab rows after 553 (it reads code only).

### Progress hook ###
T-AUD-561: survey of the 9 OPEN Table B corpus routes; classes + proposed fix rows; no code.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
