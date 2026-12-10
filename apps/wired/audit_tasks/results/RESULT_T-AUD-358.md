# Result

## Status
completed

## Summary
The GASLab NORMAL_OPERATION NOx box (ontology line 101) and the two wiki lines (05_fault_atlas_part_a.md:39, :158) now
read 50 ppm, which matches NF-001/NF-002. The NEW test `test_t_aud_358_normal_nox` pins the ontology value. It failed on
the base and passes now. The v7 corpus moved one case (CSV-121). The gaslab `wiki` register is re-keyed and the claim
values are set. Steps 6 and 7 print OK.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-358
$ git -C repo log --oneline 9c94e36f..HEAD
<commit 3: progress note and RESULT>
1b9d4ec6 chore(T-AUD-358): re-key gaslab wiki register for NOx 50 ppm (W0406, W0526, W1480)
af7e57fc fix(T-AUD-358): NORMAL_OPERATION NOx max 50 ppm in ontology and wiki, pinned by test
```
(Commit 3 holds this file, so its sha cannot be written here. Read it with `git -C repo log --oneline -3`.)

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: line 101 `nox: { min: 0,   max: 50 }     # vocab: GAS_VOCABULARY §10.5 normal_idle; T-AUD-358`
- `repo/labs/gaslab/wiki/05_fault_atlas_part_a.md`: line 39 `NOₓ ≤ 50 ppm`, line 158 `NOₓ ≤ 50,`
- `repo/labs/gaslab/tests/unit/test_ontology.py`: NEW `test_t_aud_358_normal_nox` after `test_t_aud_372_normal_o2_band`
- `repo/labs/gaslab/audit_tasks/wikiaudit/candidates.csv`: C0377, C0429, C1258 re-keyed (by `resync_register.py --apply`)
- `repo/labs/gaslab/audit_tasks/wikiaudit/claims.csv`: W1480 `0 – 50`, W0406 `≤ 50`, W0526 `≤ 50`
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-358.md`, this file (created)
- `FACTS.csv` and `FACT_MEMBERS.csv`: `facts.py build` rewrote them byte-identical, so there is no diff.

## Commands executed
- First action, Preconditions, and Verification steps 1, 2, 3, 6 and 7 on the base. Then `v7/run_suite.py` on the base (BASE_RUN `20261210_112420`).
- Red run: `pytest -q tests/unit/test_ontology.py -k t_aud_358` (from `labs/gaslab`).
- `sed` for the three R1 lines; commit 1.
- `resync_register.py --register wiki --base 9c94e36f` (dry run), then `--apply`. Python `csv` for claims.csv. `facts.py build`. Commit 2.
- Verification steps 1-8 in full; `git diff --stat 9c94e36f -- labs/gaslab/gaslab labs/gaslab/wiki`; ruff, ruff `--select S`, pyright, and py_compile on the test file.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 gaslab | 285 passed, 2 skipped, 4 deselected | 286 passed, 2 skipped, 4 deselected |
| 2 comlab | 1002 passed, 5 skipped | 1002 passed, 5 skipped |
| 3 wired | 200 passed | 200 passed |
| 4 fault_family | 91 | 91 |
| 4 fault_code | 156 | 156 |
| 4 state | 8 | 8 |
| 4 confidence | 114 | 115 |
| 4 perception_gap | 75 | 75 |
| 4 demotion_note_contains | 5 | 5 |
| 6 | 4 × CLAIMS OK | 4 × CLAIMS OK (gaslab candidates 188 covered claims 191) |
| 7 | OK facts: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267 | identical |

Step 5 (after vs `20261210_112420`):
```
CSV-121 vacuum_leak -> exhaust_leak None -> None FAIL -> FAIL
compared 314
```
CSV-121 is the case from Cowork's rehearsal. Its confidence dimension failure count is +1 (114 -> 115). Per R4, the
case is not refitted.

Red gate: `E AssertionError: assert {'min': 0, 'max': 100} == {'min': 0, 'max': 50}`. No other test failed.

Dry run: `CHANGED C0377 wiki/05_fault_atlas_part_a.md:39`, `CHANGED C0429 ...:158`,
`CHANGED C1258 gaslab/data/gas_lab_ontology.yaml:101`; `moved 0 changed 3 gone 0 claims re-keyed 13 crosscheck rows 0`.

Facts: no status count changed (CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267 before and after).
F0276 after the build: conflict `CK0538=W0406 CK0547=W0406`, status `PARTLY` (note `ruled T-AUD-320 (RULINGS.csv CK0538)`).
Both are unchanged.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | The NEW test is red on the base (assertion above) and green after. Steps 1-3 show no failure (286/1002/200 passed). |
| 2 | MET | `git diff --stat 9c94e36f -- labs/gaslab/gaslab labs/gaslab/wiki`: 2 files, 3 insertions(+), 3 deletions(-), which are the three R1 lines |
| 3 | MET | Validation evidence: CSV-121 and the per-dimension counts before and after |
| 4 | MET | Step 6: four `CLAIMS OK`. Step 7: `OK facts: 2087 facts, 3803 claims; ...` |
| 5 | MET | Step 8 after commit 3: empty `git status --porcelain` |

## Decisions the task did not specify
- BASE = `9c94e36f` (the First action sha). P1-P3 name `141ba57e`. The only commit between them adds the task file and sidecar, and the base counts equal P1-P3.
- Comment alignment on ontology line 101: I padded with one extra space so the `#` column stays where it was.
- I did not commit FACTS.csv or FACT_MEMBERS.csv: the build reproduced them byte-identical, so there was nothing to commit.

## Pre-existing changes preserved
None existed: the tree was clean at the First action. The ignored `__pycache__` folders under `wikiaudit/` were there before and I did not touch them.

## Rollback
On `audit-T-AUD-358`: `git -C repo revert <commit3> 1b9d4ec6 af7e57fc`, or reset the branch to `9c94e36f`. Never touch `main`.

## Remaining risks or uncertainties
- F0276 still shows `conflict CK0538=W0406 CK0547=W0406` and status `PARTLY`, although code and wiki now both hold 50 ppm.
  `conflict` comes from crosscheck `MISMATCH` rows and `status` comes from the RULINGS.csv CK0538 ruling
  (`facts/facts.py:98-108,147-148,154`). Both are outside this row's write scope. Cowork must re-judge the crosscheck
  rows and the ruling to close the fact.
- CSV-121 now fails on confidence (an honest delta per R4).
