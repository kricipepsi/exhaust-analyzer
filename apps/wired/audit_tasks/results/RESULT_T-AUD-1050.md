# Result

## Status
completed

## Summary
Surveyed all 29 valid inside misses on the KR1 boundary grid under option (d) (293/322 = 91.0% inside match rate, 29 misses) using a read-only probe (`C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py`) against worktree HEAD `79831755`. Wrote `apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md` with a 6-group cause table summing to 29 (G1: 11, G2: 1, G3: 10, G4: 4, G5: 2, G6: 1), a 29-row per-point trace table, and the verbatim probe output. No code changes and no recommendations were made.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T15:10:28Z | 2026-12-19T15:16:50Z | 6.4 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1050.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1050.md` (CREATED)
- Outside worktree (authorized by R1 / lane rules): `C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py` (CREATED)

## Commands executed
1. First action, clock, and preconditions check (PowerShell): branch `agy/T-AUD-1050`, HEAD `79831755`, clean `git status`, `checked`.
2. Worktree Python import check: confirmed `gaslab.__file__` and `harness.__file__` resolve inside `C:\4DApp\.agy\T-AUD-1050`.
3. `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py` (from `labs/gaslab`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=C:/4DApp/.agy/T-AUD-1050/harness;C:/4DApp/.agy/T-AUD-1050/labs/gaslab`): exit 0, `Option (d) inside: 293/322 (91.0%), misses: 29`, group counts sum to 29.
4. Verification commands (Step 1, Step 2, Step 3).

## Validation evidence
Ran in Git Bash from `C:/4DApp/.agy/T-AUD-1050` (exit 0):
1. `grep -c '^## ' apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md` → `3` (expected `>= 2`).
2. `grep -c '^| ' apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md` → `38` (expected `>= 31`).
3. `git status --porcelain`:
```text
?? apps/wired/audit_tasks/progress_notes/T-AUD-1050.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-1050.md
?? apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md
```
Only this row's three authorized paths appear.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Steps 1, 2, 3 match expected after-states (see Validation evidence). |
| 2 | MET | R3 cause group counts sum to 29 (`11 + 1 + 10 + 4 + 2 + 1 = 29`), matching the measured 29 misses in `probe_kr1_misses.py` output. |

## Decisions the task did not specify
- Grouped the 29 misses into 6 mutually exclusive cause groups (G1–G6) based on the deciding pipeline stage (`_definitive_match` collision rule branches vs `_matching_fault_candidates` `lambda`/grammar/DTC exclusions vs `apply_differentiators` `dna_gate`).
- Placed the probe script under `C:/4DApp/recheck/scratch/t1050/lane/` per lane rules (override of `C:/4DApp/recheck/scratch/t1050/`).

## Pre-existing changes preserved
None (worktree started clean).

## Rollback
Delete the three created files in the worktree (`apps/wired/audit_tasks/results/T-AUD-1050_kr1_misses_survey.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1050.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1050.md`) and `C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py`.

## Remaining risks or uncertainties
None.
