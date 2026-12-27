# Result

## Status
completed

## Summary
GASLab no longer names `TIMING_RETARDED` or `FLAT_CAMSHAFT`. The harness HC range is 0-30000, and its pins match the current GASLab.
The harness fast suite has 0 failed (base: 4 failed). Round 1 stopped at the precheck (`progress_notes/T-AUD-1361.blocker.json`); correction 1 (B153) settled all six findings.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-27T08:06:37Z | 2026-12-27T08:16:57Z | 10.3 | ABSENT (1, not shown to the session) |
| implement | 2026-12-27T08:18:46Z | 2026-12-27T08:24:19Z | 5.5 | ABSENT (1, not shown to the session) |

## Files changed
- R1: `labs/gaslab/gaslab/contracts.py` (two members; docstring count 37 -> 35), `labs/gaslab/gaslab/family_map.py` (two entries).
- R3: `labs/gaslab/tests/fixtures/descriptor.py`, `harness/harness/generators/overlap.py` (HC 20000 -> 30000).
- R5: `codeaudit/candidates_gaslab.csv`, `claims_gaslab.csv`, `crosscheck_gaslab.csv` (19 rows moved, none dropped). `facts.py build` gave the same output, so `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv` and `labaudit/` have no change.
- This row's progress note, blocker record and RESULT.

Changed tests (none deleted, none skipped):

| file | test | change |
|---|---|---|
| `test_ontology.py` | `test_29_fault_entries` | the two names leave the exceptions |
| `test_resolution.py` | `test_no_orphan_after_resolution` | same |
| `test_rule_engine_reachability.py` | set `DEFERRED_UNREACHABLE` | same |
| `test_validators.py` | the test that asserts the `missing` set (dtc_gated and wear) | same |
| `test_contracts.py` | `test_chemical_signature_has_36_values`, `test_chemical_signature_is_36_value` | 37 -> 35 |
| `harness/tests/test_descriptor.py` | `test_gaslab_descriptor_loads` | 23 -> 19 fields; four wear signatures excluded (T-AUD-1323) |
| `harness/tests/test_boundary.py` | `test_boundary_gaslab_run` | 1050 -> 870 cases |
| `harness/tests/test_overlap.py` | `test_gaslab_overlap_run` | 35 -> 29 boxes, 595 -> 406 pairs |
| `harness/tests/test_overlap.py` | `test_coverage_gap_single_box_covers_all`, `test_coverage_gap_identical_boxes_both_count` | box HC maximum 20000 -> 30000 |

## Commands executed
Verification steps 1-8, `resync_register.py --register gaslab-code --base 077b37ba --apply --drop-gone`, `facts.py build`, `check_code_claims.py` for gaslab and rest, ruff, pyright, `py_compile`.

## Validation evidence
| step | tree | base | after |
|---|---|---|---|
| 1 gaslab | clone | 670 passed, 1 skipped, 5 deselected | 670 passed, 1 skipped, 5 deselected |
| 1b comlab | clone | 1585 passed, 5 skipped | 1585 passed, 5 skipped |
| 2 harness fast | clone | 4 failed, 56 passed, 1 skipped, 2 deselected | **60 passed, 0 failed**, 1 skipped, 2 deselected |
| 3 wired | base: clone; after: export | 401 passed | 401 passed |
| 4 ui | base: clone; after: export | 214 passed | 214 passed |
| 5 v7 | export | 125/270 | 125/270 |
| 6 grep | clone | 4 lines | only `grep-done` |
| 7 sweep | export, then clone | 49 passed | 49 passed in both |
| claims gaslab, rest | export | not measured alone (part of step 7) | `CLAIMS OK` for both |
| 8 status | clone | - | before the last commit: this row's three note files and two of T-AUD-1358 |

"Export" after the change is `C:/4DApp/recheck/T-AUD-1361_precheck/final`: `0dd3c01d` plus the three register files of `5c859c5e`, so it holds no T-AUD-1358 change.
`PYTHONPATH` named its labs for steps 3 and 4, and `gaslab.__file__` printed the export path.
The previous decisive failures are gone: the four harness tests that failed on the base pass.
Lint of the 12 files: ruff 1 (E402), ruff S without S101 1 (S311), pyright 7 errors. The export of `329e3524` gives the same counts.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 2: 60 passed, 0 failed |
| 2 | MET | step 1: 670 passed, equal to base |
| 3 | MET | steps 3-5: 401, 214, 125/270, equal to base |
| 4 | MET | step 6: only `grep-done` |
| 5 | MET | step 7: 49 passed; `CLAIMS OK group=gaslab`, `CLAIMS OK group=rest` |
| 6 | MET | `git show --stat` of `0dd3c01d` and `5c859c5e`: only listed paths. The last commit holds the note, this RESULT and the blocker record, which the dispatch header authorises |

## Decisions the task did not specify
1. The `contracts.py:34` docstring count goes 37 -> 35, because the cut makes it false.
2. The box count in the `test_gaslab_overlap_run` docstring goes 34 -> 29, with the pins.
3. The "36" in the names and docstrings of the two `test_contracts.py` tests stays. It was stale before this row, and a rename changes test ids.
4. Steps 3, 4, 5 and 7 ran on an export with only this row's change, because T-AUD-1358 was live in the clone.
5. Step 6 first matched two stale `.pyc` caches. `py_compile` of the two edited files refreshed them.

## Pre-existing changes preserved
The parallel row T-AUD-1358 worked in the same clone. I staged and edited none of its files.

## Rollback
`git revert 5c859c5e 0dd3c01d` on this branch.

## Remaining risks or uncertainties
- The two slow harness tests are out of scope: NOT RUN.
- CT-006 in COMLab still reads COMLab's own `TIMING_RETARDED` member (T-AUD-1363).
- Throwaway copies remain in `C:/4DApp/recheck/T-AUD-1361_precheck/` and `C:/4DApp/recheck/T-AUD-1361_scripts/`.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 077b37ba..HEAD`, before the last commit (note, blocker record and this RESULT):
```
17f6694c chore(T-AUD-1358): rest-code register resync (13 moved, RK0079, RK0081, RK0088 and RK0089 dropped with their crosscheck rows and two same_as); facts rebuilt, 2144
5c859c5e chore(T-AUD-1361): gaslab-code register resync (19 moved, none dropped); facts rebuilt, unchanged
2bdda37f refactor(T-AUD-1358): delete OBDLab's six unread payload echo fields (load, MAP, IAT, TPS, misfire counts, LTFT cells); check_case reads the MAP range from the bounds JSON
0dd3c01d refactor(T-AUD-1361): delete GASLab TIMING_RETARDED and FLAT_CAMSHAFT (no box, no emitter); harness HC range 30000 and pins to 29 boxes, 19 fields
```
