# Result

## Status
completed

## Summary
`G1_SPLIT.md` splits G1 into 8 ordered rows, each measured on a copy at BASE `5e3c6ee3`. After all 8: OBDLab 492 passed (from 675), wired 401 (from 403),
v7 125/270 with 0 of 586 records moved, about 800 production lines less. Kept: Gates 5 and 6, seven loader inputs and the `freeze_frame_pids` field.
Rulings needed: Q1 (logset "default shape" gate) before row 2, Q2 (wiki and docs) before row 1, Q3 (MAP range in `check_case.py`) before row 6.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| survey | 2026-12-27T00:06:29Z | 2026-12-27T01:01:53Z | 55.4 | ABSENT (not shown) |

## Files changed
- `C:/4DApp/recheck/scratch/simp_obdlab_20261226/G1_SPLIT.md` (created, scratch)
- `C:/4DApp/recheck/scratch/t1349/` (created, scratch, 2.6 GB of copies; `trees/r1` to `trees/r8` hold the finished rows)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1349.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1349.md` (created)

## Commands executed
In `t1349/`: `units.py`, `rows.py 1..8`, `measure.py <copy> quick|full|light|compat`, `loader_probe.py`, `cmp.py`, `table.py`, `readers.py`, `defshape.py`,
`build_split.py`. Also the register sweep and `test_check_case.py` on copies, and the task's First action, Preconditions and Verification.

## Validation evidence
- Verification step 1: `9` headings (at least 5 expected).
- Verification step 2: no tracked file of this row. Lines seen: `M PROGRESS.md` (not this row's), `?? T-AUD-1341.blocker.json` (leftover), and this row's own note.
- NOT RUN: wired on 7 copies that are not proposed; COMLab, registry and UI suites; the register resync; pyright.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | five R2 sections in `G1_SPLIT.md`, each with commands and output |
| 2 | MET | section 4 table: OBDLab, wired and v7 were run on `trees/r1` to `trees/r8`; the unit runs are in section 3; logs in `t1349/logs/` |
| 3 | MET | `git status --porcelain` shows no tracked file of this row |

## Decisions the task did not specify
- The row pass lines include a real test migration on the copies (`rows.py`), not only a list of failing tests.
- `freeze_frame_pids` is kept, although `g1.diff` deletes it: without the field, a bad loader value goes from a refusal to green.
- The logset "default shape" gate was re-pinned to the definition in `conftest.py`. This is Q1, not a ruling.
- The finite check on the bank-2 trims stays, although `g1.diff` deletes it.
- Row times are 10 to 25 min, below the 20-40 min asked for, based on T-AUD-1317 (12.3 min measured). Neighbouring rows can be merged.

## Pre-existing changes preserved
Files of T-AUD-1323 and T-AUD-1322 (since committed by their sessions), `PROGRESS.md` and `T-AUD-1341.blocker.json` were not touched.

## Rollback
`git revert` of this row's commit. The scratch files can stay.

## Remaining risks or uncertainties
- HEAD moved to `1197e1c8` (T-AUD-1322) during the survey. No line of `labs/obdlab` changed, but `composition.py` did: measure the v7 and wired pins again when authoring each row.
- The loader probe uses narrowband cars, so for the wideband parts of rows 4 and 5 the evidence is the v7 corpus and the suites.
- `test_check_case.py::test_g_range_2500_fail` is already red at BASE (the HC cap of T-AUD-1307). It needs its own fix.
- One measuring command ran 5 min 34 s, over the 5-minute limit.

## Branch and log
```
audit-T-AUD-fixes-20261211
8fed7f87 Ledger: T-AUD-1322 accepted (Opus APPROVE); T-AUD-1302 done-superseded by 1322; T-AUD-1352/1353 registered
1197e1c8 docs(T-AUD-1322): progress note and RESULT
c48d39b2 chore(T-AUD-1322): resync the gaslab-code, rest-code and wiki registers and facts after the certificate window deletion
f3dc3a56 fix(T-AUD-1322): one healthy lambda and CO window for every car; certificate windows, TIMING_RETARDED and FLAT_CAMSHAFT boxes deleted
5079b0b5 T-AUD-1322: author (GAS G1 one lambda window; absorbs 1302)
3afc3b93 Ledger: T-AUD-1323 accepted (Opus APPROVE high; ui pin corrected); T-AUD-1351 registered; 1246 note
5df90cee T-AUD-1323 correction (Cowork, review F1): test_ui.py MW-002 fixture re-pinned to RM-001 (worn seals not separable by gas); ui 214 passed
290f3102 docs(T-AUD-1323): progress note, soft blocker record and RESULT
5472ca6a docs(T-AUD-1323): _candidate_rank docstring no longer names the deleted box
4746869a chore(T-AUD-1323): resync the gaslab-code and wiki registers and facts after the wear route deletion
323b417d T-AUD-1350 registered (research prompt for OBD G2/G5 disputes)
```
This row's commit is the one that adds this file. The commits listed belong to other sessions on the same branch.
