# Result

## Status
completed

## Summary
Completed the `T-AUD-1136` survey of `EL-001`, the C4 `LEAK` gate, `G5` (`CO .09/.10`, `NOx 100/101`), and `G03` (`20%`/`40%` ambient-air dilution) at base `826d2f40` (zero diff vs `c5930e09` on the five surveyed files).
Reproduced P1 verbatim (`A12 STFT falls   EL-001 0.95 banner=warning`, exact score `0.951`), showed why each boundary flips, documented that no app input separates an intake leak from a pre-cat exhaust leak, scanned all `293` viable v7 rows (`10` `EXHAUST_AIR_LEAK`, `28` `LEAN_MIXTURE` with `26` `LC-001`/`LC-002` and `2` `EF-002`, `11` C4 non-None with `7` `LEAK`, `1` non-excess-air `EL-001` `EXP-N030`), and authored one `Proposed row:` block (tier `3`) replacing the `T-AUD-1163` scope.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---:|---|
| survey, corpus scan, report, and note | 2026-12-26T01:16:46Z | 2026-12-26T01:20:57Z | 4.18 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1136_el001_c4_leak.md` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1136.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1136.md` (CREATED)

No source, rule, wiki, test, ledger, or CSV files were modified. No files were written outside `C:\4DApp\.agy\T-AUD-1136`.

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1136`), `git rev-parse --short HEAD` (`826d2f40`), `git diff --stat c5930e09..HEAD -- <5 surveyed files>` (empty), `Test-Path` on survey dir, `cases_petrol_v7.csv`, and `probe.py` (all `True`).
- Preauth shim check: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/preauth/probe.py C:/4DApp/.agy/T-AUD-1136 healthy` (shim resolved inside worktree).
- Q1 form probe (verified verbatim): reproduced `A12 STFT falls`, variants, `G5` `CO .09/.10`, `G5` `NOx 100/101`, and `G03` `20%`/`40%` dilution with GASLab state, validity, lambda, triangle sums, C4, and C5 spies.
- Q3 corpus scan (task-74, 28 s): ran all `293` viable v7 rows through `wired.composition.diagnose`, plus CSV gas-math breakdown script for the `10` `EXHAUST_AIR_LEAK` rows, `11` C4 rows, and `28` `LEAN_MIXTURE` rows.
- STE prose check: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/.claude/skills/writing-simplified-technical-prose/checkers/ste_check.py --json apps/wired/audit_tasks/surveys/T-AUD-1136_el001_c4_leak.md` (`0` hits across all 9 categories, `110` sentences).
- Closing `### Verification ###` steps 1–4 executed from PowerShell right after this file was written (outputs reported in the final response).

## Validation evidence
- **P1:** `A12 STFT falls   EL-001 0.95 banner=warning` (exact `0.951`, `g=NORMAL_OPERATION/VALID`, `lam=1.007`, `sum=15.45`, `csum=15.25`, `c4=LEAK`, `c5=SENSOR_HEALTH_UNPROVEN_ABSTAIN`).
- **P2:** `apps/wired/audit_tasks/surveys/T-AUD-1136_el001_c4_leak.md` exists with `4` headings matching `^## Q[0-9]` (`## Q1`, `## Q2`, `## Q3`, `## Q4`) and `1` `Proposed row:` line.
- **STE check:** `sentences=110 over20=0 over25=0 modal=0 perfect=0 semicolon=0 contraction=0 latin=0 filler=0 term_variant=0`.
- **Q1 verbatim check:** every row in the Q1 table matched the script output identically.
- **Ranking specificity:** `EXHAUST_AIR_LEAK` `27.151` vs `LEAN_MIXTURE` `76.593` vs `EXHAUST_AIR_LEAK_UPSTREAM` `110.948`.
- **Corpus summary (`293` viable):** `10` `EXHAUST_AIR_LEAK` (all `EL-001`, all `co + co2 < 12.0` waived), `11` C4 non-None (`7` `LEAK`, `3` `PERSIST_LEAN`, `1` `PERSIST_BIAS`), `1` extra `EL-001` (`EXP-N030`, `POA_SIGNATURE`), `28` `LEAN_MIXTURE` (`24` `LC-001`, `2` `LC-002`, `2` `EF-002`), `0` `EL-002`/`EL-003`/`VL-*`.

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | The report answers every R2 question, or marks it `OPEN` with the reason. | MET | `## Q1`, `## Q2`, `## Q3`, `## Q4` all answered in `apps/wired/audit_tasks/surveys/T-AUD-1136_el001_c4_leak.md` with one `Proposed row:` block replacing `T-AUD-1163`. |
| 2 | Each number in the report re-runs from the command beside it. | MET | Q1 command re-ran verbatim and matched all 11 rows; Q3 counts matched task-74 and the CSV gas-math script. |
| 3 | This row's commits touch only paths named in `### Files to touch ###`. | MET | No commits made (per `T-AUD-1136.go.txt`); `git status --porcelain` shows only the three authorised paths. |

## Decisions the task did not specify
- Used inline Python heredocs rather than saving throwaway scripts under `C:/4DApp/recheck/scratch/1136/`, because `T-AUD-1136.go.txt` forbids writing outside `C:\4DApp\.agy\T-AUD-1136`.
- Read `G03` (`20%`/`40%` ambient-air dilution) inputs from `C:/4DApp/recheck/scratch/gaslab_astra_20261224/REPORT.md` as referenced by `PROGRESS.md` row `T-AUD-1163`, because `gaslab_20261224/REPORT.md` covers only the two `G5` edge pairs (`CO .09/.10`, `NOx 100/101`).
- Reported both moved-case counts in Q3 (`10` if only `EXHAUST_AIR_LEAK`/C4 `LEAK` move; `36` if uncorroborated `LEAN_MIXTURE` `LC-001`/`LC-002` also move) and recommended the `36`-case scope in Q4 so `G5` and `G03` return the same excess-air answer.
- Skipped git branch/log paste and made no commit, per `T-AUD-1136.go.txt`.

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
Delete the three created files under `apps/wired/audit_tasks/`. No tracked files were modified.

## Remaining risks or uncertainties
- Updating `cases_petrol_v7.csv` expectations for the `10` `exhaust_leak` and up to `26` `lean_condition`/`sensor_fault` rows is a Cowork decision for the tier-3 fix row (Q4).
- `PDF-HI-007` and `TC-048` (`2` of the `10` `EXHAUST_AIR_LEAK` rows) also carry synthetic `gas_nox == 0` and are queued for exclusion under `T-AUD-1265` (from `T-AUD-1141`).
- `CSV-129`, `CSV-130`, `EXT-238`, and `EXT-239` carry `P0411` (secondary air injection) with `0/0` trims; the fix row should confirm whether `P0411` gets its own verdict or stays in the excess-air bucket.
- No local primary source establishes a `delta_stft <= -8.0` threshold distinguishing exhaust leak from intake leak (`NO LOCAL SOURCE`).
