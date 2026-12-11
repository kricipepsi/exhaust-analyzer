# Result

## Status
completed

## Summary
Survey `apps/wired/audit_tasks/surveys/T-AUD-561_open_routes.md` has one section per P0 case, with its reading,
expected labels, current verdict and failing dimensions, the `file.py::function` and quoted condition that decide it,
the source of its label, and an R2 class. It also has six fix rows (P1–P6).

Classes: RANK 2 (CASE-045, CASE-048), MISSING_PATH 1 (case_008), CASE 6 (CSV-117, EXP-N005, EXP-N014, EXP-N023,
MECH-005, case_044). Table B was corrected where the code disagrees. CASE-045 and CASE-048 have their sensor path (the
C6 Mode 06 path fires), but they lose 0.95 to 0.951 to `MF-001`, which fires on two SUGGESTIVE gas rows. In case_008,
Δλ uses OBD λ 1.0, not 1.03, and the missing piece is bank-2 trims. MECH-005's chemistry is `POA_SIGNATURE`.

Two code fixes were measured over all 293 accuracy cases with an in-memory harness (control V0: 0 flips):
- **P1:** C6-scoped prune of suggestive-only `MF-001`/`CF-001`. +2 (CASE-045, CASE-048), −0.
- **P2:** bank-2 trims to `LC-001`. +1 (case_008), −0.

The unscoped prune (V1) is a wash at +13/−13 and is rejected. Cross-cutting fact: `fault_code` cannot PASS for any of
these rows, because `score_case` compares taxonomy `ERR-*` codes with registry rule ids (`run_suite.py:158`).

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-561_open_routes.md` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-561.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-561.md` (new)
- Run-time, git-ignored: `apps/wired/v7/runs/20261212_000202/`, `apps/wired/v7/runs/20261212_001607/`.
- Throwaway scripts (outside the clone): `C:/4DApp/recheck/T-AUD-561/{probe.py,whatif.py,variants.py,suite*.txt}`.

## Commands executed
- First action and Preconditions (verbatim from the task): clean status, branch `audit-T-AUD-fixes-20261211`, BASE
  `a64858f6`, `contracts.py:25 HC_FACTOR 0.0006`, 9 P0 ids; `checked`, no `MISSING`.
- Verification step 1 (twice): `cd apps/wired && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 280 $PY -B v7/run_suite.py`
  (timeout 280 s, not 600, to stay under the 5-minute command limit; each run took about 1 min).
- `probe.py <id> <rules>` for all 9 ids; `whatif.py` for CSV-117 (rpm 850) and EXP-N005 (ground drop 0.25).
- `variants.py {V0,V1,V2,V1V2,V3,V4} v7/runs/20261212_000202/results.json`.
- Verification steps 2 and 3; `git diff a64858f6 --stat`; `git log a64858f6..HEAD`.

## Validation evidence
- Step 1: `fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5`
  (run `20261212_000202`). Re-run on HEAD `efb6f79f` (`20261212_001607`) gives the same block, with 0 differing
  accuracy cases (dimensions, code, confidence).
- Step 2: each of the 9 ids followed by `1`. (The file did not exist before this row.)
- Step 3, before commit: `?? apps/wired/audit_tasks/progress_notes/T-AUD-561.md`,
  `?? apps/wired/audit_tasks/surveys/T-AUD-561_open_routes.md`, `?? apps/wired/audit_tasks/results/RESULT_T-AUD-561.md`,
  plus the parallel row's `?? apps/wired/audit_tasks/progress_notes/T-AUD-534.md` (left alone).
  Step 3 after the commit: in the chat report. This file is part of that commit.
- Harness control: `variants.py V0` printed `accuracy cases 293 family FAIL->PASS 0 [] PASS->FAIL 0 []`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification step 2: each id `1`; each section has a `**Class:**` line (RANK / MISSING_PATH / CASE) and a `file.py::function` anchor. |
| 2 | MET | § Proposals table, column "source line it rests on", is filled for P1–P6, and column "fixes (P0)" names the cases. |
| 3 | MET (on the recorded reading) | `git show --stat HEAD` lists only the three files. `git diff a64858f6 --stat` also lists files of the parallel rows T-AUD-541/534/548/564, which were committed on this branch after BASE. `git diff a64858f6 --stat -- <three paths>` lists only the three files. |

## Decisions the task did not specify
- Classes are decided on `fault_family`. `fault_code` cannot PASS in any form (namespace mismatch, `run_suite.py:158`).
- "Cases it could move" is a measured count over 293 accuracy cases (in-memory monkeypatch, V0 control), not an
  estimate. P3–P6 are data proposals and were not run.
- Where Table B's cell disagreed with the code (CASE-045/048 class, case_008 Δλ source, MECH-005 chemistry), the
  survey corrects it and states the correction.
- The master source file `cases/cases_petrol_master_v5.csv` is not in the clone (`ABSENT`). Label sources are the
  row's `oracle_source_ref`, `library_conclusion` and `viability_note`, plus the cited wiki and planning lines.
- Criterion 3 reading (above). Not filed as a blocker record: it surfaced at the finish, from parallel commits, not as
  a spec defect before the first edit.
- Verification step 1 ran with `timeout 280` in place of `600`, to obey the 5-minute command limit.

## Pre-existing changes preserved
Parallel-row files seen during the session and not touched: `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`,
`labs/gaslab/tests/unit/test_ontology.py`, `labs/gaslab/tests/unit/test_rank_candidates.py`,
`labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md` (since committed by T-AUD-534), and
`apps/wired/audit_tasks/progress_notes/T-AUD-534.md`.

## Rollback
`git revert <this row's commit>` on `audit-T-AUD-fixes-20261211`, or `git rm` the three files. No code, data or test
changed.

## Remaining risks or uncertainties
- P1's flips were measured with the guard as a monkeypatch on `_score_rule`. The real edit's placement inside the C6
  block, and its interaction with C3/C4/C5 precedence, needs a test of its own.
- P2's measure injected the row's bank-2 trims at `_build_observation`. The real change spans 4 files (composition
  mirror, COMLab payload, dispatch, rule). After P2, case_008 still fails confidence (1.0 vs 0.30–0.65) and the
  "bank 2 lean" demotion note.
- EXP-N005 needs two changes (the data and the guard widened to C3). The second was not measured.
- Later parallel commits can shift these numbers. The survey is valid at `efb6f79f`.

## Branch and log
- `git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`
- `git -C repo log --oneline a64858f6..HEAD` before this row's commit: the parallel rows' commits only (`efb6f79f`
  T-AUD-534 down to `f30725f1` T-AUD-548, plus `0899cbbb`). This row adds one commit,
  `docs(T-AUD-561): open-routes survey, progress note and result`. Its sha is in the chat report, because this file
  is inside that commit.
