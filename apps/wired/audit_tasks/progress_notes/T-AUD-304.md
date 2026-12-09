# Progress Note: T-AUD-304

## Readiness Challenge
- (a) Starting state matches task: `git status --porcelain` was clean before `ruling.py build T-AUD-304`, which wrote `RULING_T-AUD-304.csv` and `EVIDENCE_T-AUD-304.md` with 23 claims (P0). Branch is `agy/T-AUD-304` (expected per lane rules; Cowork promotes into `audit-T-AUD-304`).
- (b) Test fails for intended reason: `ruling.py check T-AUD-304` would fail before ruling because all 23 `verdict` cells in `RULING_T-AUD-304.csv` are currently empty.
- (c) Independently derived decisive expected value compared with test: 23 claims in `RULING_T-AUD-304.csv`, each requiring a valid verdict (`CONFIRMED`, `PARTLY`, `CONTRADICTED`, or `OPEN`), matching `local_id`/tier rules (R3), verbatim quote >= 15 chars present in source (R4), `source_value` and `note` >= 10 chars (R5), so `ruling.py check T-AUD-304` prints `OK T-AUD-304: 23 claims, ...` (P1) and exits 0.
- (d) No contradiction or missing decision prevents implementation: R1–R6 and `EVIDENCE_T-AUD-304.md` define all ruling rules and cited evidence paths.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-304.csv` with all 23 claims ruled (verdict, local_id, verbatim quote, source_value, note) per R1–R6, plus this progress note and `RESULT_T-AUD-304.md`. Its decisive check is `ruling.py check T-AUD-304` printing P1 and exiting 0, with `git status --porcelain` showing only the four authorised files.

## Assumptions worked past
- Lane rules in `T-AUD-304.go.txt` override the dispatch header: running in worktree `C:\4DApp\.agy\T-AUD-304` on branch `agy/T-AUD-304`, no git commits/branching, and skipping git branch/log paste in RESULT.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| start / First action to Verification | 2026-12-09T16:25:22Z | 2026-12-09T16:27:18Z | 1.94 | ABSENT |

## VERIFICATION GATE
- `ruling.py check T-AUD-304`: `OK T-AUD-304: 23 claims, CONFIRMED=0 PARTLY=19 CONTRADICTED=0 OPEN=4` (exit 0).
- `git status --porcelain`: checked at Verification; only the four authorised files in `### Files to touch ###` are present.

## CODE REVIEW
- All 23 claims in `RULING_T-AUD-304.csv` edited via Python `csv` module, preserving all non-ruling columns and row order (R1).
- Verdicts follow R2–R3: `PARTLY` (19) for condition/tier/NON-PETROL/range differences; `OPEN` (4: W0728, W0898, W0902, W0956) where no cited document speaks to the quantity under the condition; `CONFIRMED=0`, `CONTRADICTED=0`.
- Verbatim quotes >= 15 chars verified by `ruling.py check T-AUD-304` against the cited documents (R4).
- Each `source_value` and `note` states the source's value, unit, and condition difference (R5).
