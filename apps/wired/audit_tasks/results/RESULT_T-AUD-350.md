# Result

## Status
completed

## Summary
Phase 7 FIX slice for `vacuum_leak.json` (RULINGS dispute FIX, CK0677 and CK0682). VL-001 map_kpa `gt 40.0` -> `gt 50.0`
(S036 healthy idle MAP 30-50 kPa; CK0445 already uses 50). VL-002 longft1 `ge 8.0` -> `ge 10.0` (S030 problem onset +10 %).
The NEW test `test_t_aud_350_fix_values` pins both values and VL-001 longft1 `ge 10.0`. The two old pins move to 50.0 and
10.0. The register is re-keyed: both claims are CONFIRMED. v7 corpus: no case moved.

## Files changed
- `labs/comlab/registry/rules/vacuum_leak.json` (2 value lines; commit 1)
- `labs/comlab/registry/tests/test_vacuum_leak_rules.py` (2 pins updated, NEW test; commit 1)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (resync: K3751, K3764 re-hashed; commit 2)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv`, `crosscheck_comlab.csv` (CK0677, CK0682; commit 2)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (CK0677, CK0682 CONFIRMED; commit 2)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (facts build: F0382, F0385; commit 2)
- `apps/wired/audit_tasks/progress_notes/T-AUD-350.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-350.md` (docs commit)
- Not changed: `retired.csv`, `FACT_MEMBERS.csv` (nothing retired; fact membership the same).

## Commands executed
- First action, Preconditions, base Verification steps 1, 2, 5, 6 and the base v7 run (`BASE_RUN: 20261210_003700`).
- Red gate: `pytest -q registry/tests/test_vacuum_leak_rules.py -k t_aud_350` on the base rule file.
- Rule edit with `json` (round-trip asserted byte for byte first); pins with `sed`; `py_compile`, `ruff check`,
  `ruff check --select S`, `pyright`.
- `resync_register.py --register comlab-code --base ac2757b636af9aa1e9304f01a57c5d2e5a6aa357` (dry run, then `--apply --drop-gone`).
- CSV edits with `C:/4DApp/recheck/t350_csv.py` (`csv` module, round-trip assert, line ending kept).
- `facts/facts.py build`; Verification steps 1-7; apps/ui tests.

## Validation evidence
- Step 1: `994 passed, 5 skipped` (base `993 passed, 5 skipped` + NEW test). No `failed`.
- Step 2: `200 passed` (base 200). No `failed`.
- Step 3, per-dimension failure counts before (`20261210_003700`) -> after (`20261210_004049`): fault_family 96 -> 96,
  fault_code 175 -> 175, state 8 -> 8, confidence 132 -> 132, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- Step 4: no case line; `compared 314`. Cases moved: none.
- Step 5: `CLAIMS OK group=comlab candidates 754 covered claims 808`, `group=gaslab 188/191`, `group=rest 406/447`, `group=vinlab 122/122`.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 113, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 272`.
  Changed counts vs base: CONFIRMED 111 -> 113, PARTLY 274 -> 272 (F0382 and F0385, PARTLY -> CONFIRMED). Others unchanged.
- Step 7: empty after the docs commit.
- Red gate: base failure `E       AssertionError: assert [('gt', 40.0)] == [('gt', 50.0)]` (intended reason).
- Resync dry run: `CHANGED K3751 ...vacuum_leak.json:36->36 "value": 50.0,`, `CHANGED K3764 ...:70->70 "value": 10.0,`,
  `moved 0 changed 2 gone 0`; base lines 36 and 70 are `"value": 40.0,` and `"value": 8.0,` (the edited lines).
- Report-only: apps/ui `138 passed` (baseline 138).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on base (line above), green after; step 1 `994 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff ac2757b6 -- labs/comlab/registry/rules/vacuum_leak.json`: only the two R1 value lines (R2, R3 no change) |
| 3 | MET | step 4 printed no case; counts before and after listed above |
| 4 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts`; CK0677 and CK0682 updated per R6 (none retired) |
| 5 | MET | step 7 empty after the docs commit; all commits on `audit-T-AUD-350` |

## Decisions the task did not specify
- R3 is a no-op: neither the VL-001 nor the VL-002 description states 40 kPa or 8 %.
- Register value forms `> 50.0` and `≥ 10.0`, as the file uses for `gt` and `ge`.
- The crosscheck note text is appended after a single space, as T-AUD-339 (CK0310) and T-AUD-346 (CK0352) did.
- RULINGS note `<old>`/`<new>` written as `> 40.0`/`> 50.0` and `>= 8.0`/`>= 10.0` (ASCII, as CK0310 and CK0352 did).
- The progress note and RESULT go in a third (docs) commit so that step 7 prints nothing, as T-AUD-346 did.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action. `case_library.html` was restored after each comlab run.

## Rollback
`git revert` the three commits on `audit-T-AUD-350`, or do not merge the branch. Nothing was pushed.

## Remaining risks or uncertainties
- The zero corpus delta means no v7 case sits in map_kpa (40, 50] kPa or longft1 [8, 10) % on a path where VL-001/VL-002
  decided the verdict; the corpus therefore does not exercise these edges.
- S036 notes 60 kPa with a larger cam; the 50 kPa edge can still fire on such healthy cars. The ruling chose 50; not changed here.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-350`

`git -C repo log --oneline ac2757b6..HEAD` (before the docs commit):
```
194049f9 T-AUD-350: register re-keyed (resync from ac2757b6: 2 changed, 0 gone); CK0677 > 50.0 and CK0682 >= 10.0 CONFIRMED; facts CONFIRMED 111 -> 113, PARTLY 274 -> 272
194592ee T-AUD-350: vacuum_leak FIX slice: VL-001 map_kpa > 40.0 -> > 50.0 (S036, CK0677); VL-002 longft1 >= 8.0 -> >= 10.0 (S030, CK0682); NEW test_t_aud_350_fix_values
```
The docs commit (`docs(T-AUD-350): progress note and RESULT`) follows on the same branch.
