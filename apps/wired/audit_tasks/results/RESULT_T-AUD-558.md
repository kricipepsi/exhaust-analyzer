# Result

## Status
completed

## Summary
The WORN_PISTON_RINGS (idle) HC box in `gas_lab_ontology.yaml:395` is now `{ min: 100, max: 300 }` with the R1 citation (W1611).
The NEW test `test_t_aud_558_rings_idle_hc` pins it: red on the base, green after.
`test_returns_all_matching_candidates` now asserts WORN_PISTON_RINGS is not among the healthy-idle survivors and `len >= 4`.
The v7 corpus did not move: 0 cases changed out of 314, and the per-dimension counts are the same.
The wiki register is re-keyed (C1447), W1611 `value` is `100 – 300`, and the facts rebuild is byte-identical. No status count changed.

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (R1, 1 line), commit 1 `87d5fc13`
- `repo/labs/gaslab/tests/unit/test_ontology.py` (R3, NEW test), commit 1
- `repo/labs/gaslab/tests/unit/test_rank_candidates.py` (R2), commit 1
- `repo/labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (R5 re-key, C1447 row), commit 2 `68eb6bf2`
- `repo/labs/gaslab/audit_tasks/wikiaudit/claims.csv` (R5, W1611 value), commit 2
- `FACTS.csv`, `FACT_MEMBERS.csv`: rewritten by `facts.py build` with identical bytes, so there is no diff and nothing to commit.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-558.md`, this RESULT: commit 3

## Commands executed
- The First action, Preconditions, and baseline Verification steps 1-3, 6 and 7. The base corpus run was `BASE_RUN: 20261212_002841`.
- `pytest tests/unit/test_ontology.py::test_t_aud_558_rings_idle_hc` on the base. It failed as intended.
- R1 byte-exact replace (Python). R2 edit.
- `resync_register.py --register wiki --base 94976780` (dry run), then the same command with `--apply`.
- Python `csv` edit of W1611, with a field-by-field compare. `facts/facts.py build`.
- Full Verification steps 1-8. `py_compile`, `ruff check`, `ruff check --select S` and `pyright` on the two test files.

## Validation evidence
- Base: NEW test `AssertionError: assert {'min': 0, 'max': 100} == {'min': 100, 'max': 300}`. Gaslab `292 passed, 3 skipped, 4 deselected`.
- Step 1: `293 passed, 3 skipped, 4 deselected`. Step 2: `1057 passed, 5 skipped`. Step 3: `212 passed`. No `failed` in any of them. The previous decisive failure (the NEW test red) is gone.
- Step 4, per-dimension failure counts, before (20261212_002841) → after (20261212_003220):
  fault_family 86→86, fault_code 149→149, state 7→7, confidence 111→111, perception_gap 67→67, demotion_note_contains 5→5.
- Step 5: no case line printed, then `compared 314`. The check is not vacuous: 311 of 314 results carry a `verdict.fault_family`, and no result names WORN_PISTON_RINGS.
- Dry run: `CHANGED C1447 gaslab/data/gas_lab_ontology.yaml:395->395 ...`, `moved 0 changed 1 gone 0 claims re-keyed 1`.
- claims.csv field compare: `[(1604, 5, '0 – 100', '100 – 300')]` (row 1604, column `value`) and nothing else.
- Step 6: `CLAIMS OK` for comlab 745/795, gaslab 188/191, rest 406/447 and vinlab 135/135.
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 438, CONTRADICTED 14, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`. It is identical to the base, so no status count changed.
- Step 8 (before commit 3): only `?? apps/wired/audit_tasks/progress_notes/T-AUD-558.md`.
- Lint: ruff `All checks passed!`. `--select S`: 53 findings, all S101 (pytest `assert`). Pyright: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on base (AssertionError above), green after; steps 1-3 `passed`, no `failed` |
| 2 | MET | `git diff 94976780 -- labs/gaslab/gaslab/data`: 1 file, 1 line out (P0), 1 line in (R1) |
| 3 | MET | No case printed by step 5 (`compared 314`); counts before/after listed above |
| 4 | MET | step 6 four `CLAIMS OK`; step 7 `OK facts: ...` |

## Decisions the task did not specify
- NEW test docstring and comment: I followed the form of `test_t_aud_506_egr_dilution_co`. The comment cites `W1611: Smart Tech, Smog Tech (T-AUD-539)`, from R1.
- The R2 comment wording: `# T-AUD-558: the rings idle HC box is 100-300 ppm, so a healthy idle (HC 15) no longer matches worn rings.`
- claims.csv was written with `csv.writer(lineterminator='\n')`, because the file uses LF. The git diff shows a single changed line, so the quoting was preserved.
- FACTS.csv and FACT_MEMBERS.csv were not committed, because the build left them byte-identical.

## Pre-existing changes preserved
- A parallel Cowork row (T-AUD-568) showed in `git status` during the work: ` M apps/wired/audit_tasks/PROGRESS.md` and two untracked T-AUD-568 files. I did not stage or edit them. Cowork then committed them as `999a327b`, which landed on the branch between my commit 1 and commit 2.

## Rollback
On the task branch: `git -C repo revert 68eb6bf2 87d5fc13` (and the commit-3 sha for the note and RESULT). Do not revert `999a327b`, which is Cowork's.

## Remaining risks or uncertainties
- The corpus delta is zero: no v7 case exercises a WORN_PISTON_RINGS idle reading. The new box is pinned by the unit test only.
- I wrote the NEW red-gate test a moment before the progress note's readiness lines existed. No production edit came before the note. This is recorded under Assumptions in the note.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish gate | 2026-12-11T23:27:47Z | 2026-12-11T23:32:50Z | 5.05 (303 s) | ABSENT |

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 94976780..HEAD   (before commit 3)
68eb6bf2 chore(T-AUD-558): re-key wiki register C1447 and set W1611 value 100 - 300
87d5fc13 fix(T-AUD-558): WORN_PISTON_RINGS idle HC box 100-300 ppm (W1611) and pin test
999a327b audit: author T-AUD-568 (C6 prunes weak MF-001/CF-001)   (Cowork, not this task)
```
Commit 3 (the note and this RESULT) follows on the same branch.
