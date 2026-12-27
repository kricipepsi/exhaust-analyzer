# Result

## Status
completed

## Summary
OBDLab no longer converts alternate-unit inputs (`_f`, `_psi`, `_inhg`, `_lbmin`). `validate_and_convert` now works on a plain copy of the raw inputs; every canonical-unit input keeps its checks.
No diagnosis changed: 0 of 586 v7 records moved. OBDLab goes from 565 to 504 tests, as the survey predicted.

One deviation: the v7 comparison ran in memory on the clone, not on an exported tree (Decision 1).

Time: implement and verify, 2026-12-27T08:28:35Z to 2026-12-27T08:37:33Z, 9.0 min, context ABSENT (not shown).

## Files changed
- `65d756a5` deletion (4 files, +8 -220):
  - production: `labs/obdlab/obdlab/core/pid_ingestion_validator.py`;
  - tests, in `labs/obdlab/tests/`: `test_t_aud_674_d9.py` (deleted), `unit/test_pid_ingestion_validator.py`, `unit/test_t_aud_692_units.py`.
- `76c4793b` register (6 files): `candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`, `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`. `labaudit/` needed no change.
- Last commit: this file and the progress note.

### Deleted tests (61 cases; paths from `labs/obdlab/tests/`)
- `unit/test_pid_ingestion_validator.py` (53): `test_convert_fahrenheit_to_celsius`, `test_convert_psi_to_kpa`, `test_convert_inhg_to_kpa`, `test_convert_lbmin_to_gps`,
  `test_canonical_takes_precedence_over_alternate`, `test_alternate_unit_rejects_non_numeric` (44 cases), `test_alternate_unit_none_is_absent` (4 cases).
- `test_t_aud_674_d9.py` (6, the whole file): `test_coolant_none_canonical_converts_fahrenheit`, `test_coolant_none_canonical_after_alternate_converts`, `test_map_none_canonical_converts_inhg`,
  `test_map_none_canonical_after_alternate_converts`, `test_guard_present_canonical_wins`, `test_guard_both_none_stays_none`.
- `unit/test_t_aud_692_units.py` (2): `test_r2_manifold_vacuum_inhg_gauge_to_absolute_map`, `test_r2_manifold_vacuum_inhg_non_positive_map_raises`.

### Re-pinned tests
None. The survey's log lists none for row 7.

## Commands executed
The First action and the Preconditions (`checked`, no `MISSING`); all six Verification steps before the first edit and at `76c4793b`; `resync_register.py --register rest-code --base 0e9ac7ac --apply --drop-gone`;
`facts.py build` and `check`; `check_code_claims.py --group rest`; an inline v7 record comparison; ruff, pyright, `isolation.py` and the deployed-layout import.

## Validation evidence

| step | before the first edit | at `76c4793b` |
|---|---|---|
| 1 obdlab | `565 passed` | `504 passed` |
| 2 wired | `401 passed` | `401 passed` |
| 3 ui | `214 passed` | `214 passed` |
| 4 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 5 register sweep | `1 failed, 48 passed`, then `49 passed` on a rerun | `49 passed` |
| 6 status | six register files of T-AUD-1344 only | this row's progress note only, before its commit |

The one red sweep came while T-AUD-1344 was writing its register files in the same clone. I did not capture the failed test's name, so that cause is inferred from the timing and the green rerun.

v7 per record (293 viable cases, basic and full mode), HEAD validator against the validator of `65d756a5^`:
```
cases 293 records 586 586 moved 0 EXC 0 validator calls {'base': 570, 'head': 570}
control base PIDValidationError manifold_vacuum_inhg=40 converts to non-positive absolute MAP -34.13 kPa (must be > 0)
control head {'manifold_vacuum_inhg': 40, ...}
```
The control shows that the two runs used different validators.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | MET | 565 to 504 (-61), no `failed`; each deleted test is named above |
| 2 | MET | wired 401 and ui 214, both equal to base, no `failed` |
| 3 | MET, by another method | `125/270` before and after; 0 of 586 records moved. Measured on the clone and in memory, not on an exported tree (Decision 1) |
| 4 | MET | sweep `49 passed`; `CLAIMS OK group=rest candidates 352 covered claims 387` |
| 5 | MET | `git show --stat` of both commits lists only paths in Files to touch; the last commit holds the two reports |

## Decisions the task did not specify
1. **v7 without an exported tree.** `impl_guard` refused a write under `C:/4DApp/recheck/` because the path is not in Files to touch, so I exported nothing. I loaded the old validator from git into memory and ran all 586 records
   with each version in one process. This isolates this row's one production file; it does not test an export of the whole tree.
2. **`OW0029`.** Its fact went `OPEN`, but `RK0026` had a verdict and no ruling to re-anchor. I carried the verdict over as a ruling (`PARTLY`, row T-AUD-388), as T-AUD-1308 did for `OW0115`.
3. **Text made false by the cut**, only in files of row 7: three docstrings of the validator, the docstrings of the two test files, two section headings, and the imports and path constant left unused in `test_t_aud_692_units.py`.
   The method keeps its name `validate_and_convert`, as in the survey's tree.
4. I committed with an explicit pathspec, because another row shares the index.

## Pre-existing changes preserved
The tree was clean at the start. T-AUD-1344 ran beside this row: its commits `90861ba8` and `2e96d20f` are untouched. My register step started after `2e96d20f`.

## Rollback
`git revert` of this row's commits, newest first. This row pushed nothing. If a later row has rebuilt the facts by then, run `facts.py build` instead of reverting `FACTS.csv` and `FACT_MEMBERS.csv`.

## Remaining risks or uncertainties
- **An alternate-unit key is now ignored, not converted or refused.** `manifold_vacuum_inhg=40` used to be refused and now passes through unread. No caller sends such a key today; the survey records this change (`G1_SPLIT.md` § 2).
- **Docs:** the OBDLab wiki and docs still describe the conversions. They stay until T-AUD-1360 (R4).
- **Old verdicts:** `verdicts.csv` still holds rows for the dropped `RK0026` and `RK0473`. The facts no longer use them, and the file is outside the write scope.

## Branch and log
Only `65d756a5` and `76c4793b` are from this row.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 0e9ac7ac..HEAD      (before the commit that holds this file)
76c4793b chore(T-AUD-1364): rest-code register resync (8 moved, 7 claims of the unit conversions dropped with their crosscheck rows); 5 decisions re-anchored to OW0027-OW0031; facts rebuilt, 2138
5e0107ce Ledger: T-AUD-1344 accepted (Opus APPROVE WITH CORRECTIONS -> 1347)
65d756a5 refactor(T-AUD-1364): delete OBDLab's alternate-unit conversions (_f, _psi, _inhg, _lbmin; no sender) and their 61 tests
2e96d20f T-AUD-1344: comlab-code register resync (10 claims of the deleted detector dropped with 5 crosscheck and 3 ruling rows); facts 2139
90861ba8 T-AUD-1344: delete detect_compensated_rich and CompensatedRichResult (no production caller) and their 18 tests
402b3cbd T-AUD-1359 authored (OBD G1 slice 8)
```
