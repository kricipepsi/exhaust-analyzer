# Result

## Status
completed

## Summary
NORMAL_OPERATION O2 box widened from `max: 0.35` to `max: 0.5` (R1, claim W1479), pinned by the NEW test
`test_t_aud_372_normal_o2_band` (red on BASE, green after). The v7 corpus delta is exactly P5: `era2_017` only.
The gaslab `wiki` register is re-keyed (C1257) and W1479 reads `0.0 – 0.5`; claims and facts checks print OK.

BASE: `36fae6a9`. BASE_RUN: `20261210_094612`. After run: `20261210_094958`.

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: line 100, the R1 line only (commit 1).
- `repo/labs/gaslab/tests/unit/test_ontology.py`: NEW `test_t_aud_372_normal_o2_band` (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/candidates.csv`: C1257 re-keyed by `resync_register.py --apply` (commit 2).
- `repo/labs/gaslab/audit_tasks/wikiaudit/claims.csv`: W1479 `value` `0.0 – 0.35` -> `0.0 – 0.5` (commit 2).
- `FACTS.csv`, `FACT_MEMBERS.csv`: rebuilt by `facts/facts.py build`, byte-identical, so not changed.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-372.md`, this RESULT (commit 3).

## Commands executed
- First action, Preconditions, Verification steps 1, 2, 3, 6, 7 and the base `v7/run_suite.py` (as the task states).
- `pytest -q tests/unit/test_ontology.py -k t_aud_372` on BASE with only the test added (red gate).
- `sed -i '100s|…|…|' labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (R1).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on the test file.
- `resync_register.py --register wiki --base 36fae6a9` (dry run), then with `--apply`.
- Python `csv` read/write of `claims.csv` (asserted the old value `0.0 – 0.35` and one match; LF kept).
- `facts/facts.py build`, then Verification steps 1-8.

## Validation evidence
- Red gate on BASE: `1 failed, 12 deselected`; `assert signature["o2"] == {"min": 0.0, "max": 0.5}`, `{'max': 0.35} != {'max': 0.5}`.
- Step 1: `284 passed, 2 skipped, 4 deselected` (P1 283 + the NEW test). Step 2: `1002 passed, 5 skipped` (P2).
  Step 3: `200 passed` (P3). No `failed` in any.
- Step 4, per-dimension failure counts, before (BASE_RUN) -> after:

| dimension | before | after |
|---|---|---|
| fault_family | 94 | 93 |
| fault_code | 175 | 175 |
| state | 10 | 10 |
| confidence | 131 | 132 |
| perception_gap | 75 | 75 |
| demotion_note_contains | 5 | 5 |

- Step 5, every printed case:
  `era2_017 exhaust_leak -> lean_condition FAIL -> FAIL {'fault_family': 'FAIL', 'fault_code': 'FAIL', 'state': 'PASS', 'confidence': 'PASS', 'perception_gap': 'PASS', 'demotion_note_contains': 'NA'} -> {'fault_family': 'PASS', 'fault_code': 'FAIL', 'state': 'PASS', 'confidence': 'FAIL', 'perception_gap': 'PASS', 'demotion_note_contains': 'NA'}`,
  then `compared 314`. This is P5 exactly.
- R5 dry run: `CHANGED C1257 gaslab/data/gas_lab_ontology.yaml:100->100 o2:  { min: 0.0, max: 0.5 }    # vocab: GAS_VOCABULARY §10.4 normal_post_cat; T-AUD-372`
  and `RESYNC wiki base=36fae6a9 moved 0 changed 1 gone 0 claims re-keyed 1 crosscheck rows 0 (dry run)`. No GONE line.
- Facts build: no status count changed. Before and after: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266
  (2087 facts, 3803 claims). W1479 stays in F0275 (CONFIRMED, ruled T-AUD-352).
- Step 6: `CLAIMS OK` for comlab, gaslab, rest, vinlab. Step 7: `OK facts: 2087 facts, 3803 claims; …`.
- Step 8: run after commit 3, see the git lines below.
- `git diff 36fae6a9 -- labs/gaslab/gaslab`: only the `-`/`+` pair of ontology line 100.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | red gate on BASE (`1 failed`); step 1 `284 passed`; steps 1-3 no `failed` |
| 2 | MET | `git diff 36fae6a9 -- labs/gaslab/gaslab` shows only the R1 line |
| 3 | MET | table and step 5 line above |
| 4 | MET | step 6 four `CLAIMS OK`; step 7 `OK facts` |
| 5 | MET | step 8 `git status --porcelain` empty after commit 3 (below) |

## Decisions the task did not specify
- One alignment space added after `}` on the R1 line, so the comment `#` stays in its column (`0.5` is one character
  shorter than `0.35`). The value and the comment text are exactly as R1 states.
- The NEW test cites S023 line 47 in its inline comment, matching the T-AUD-369 test's citation style.
- `FACTS.csv` and `FACT_MEMBERS.csv` were rebuilt but did not change, so commit 2 holds only the two changed CSVs.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action. `case_library.html` was restored after each step 2.
The untracked v7 run folders are git-ignored and are not in the tree status.

## Rollback
On `audit-T-AUD-372`: `git reset --hard 36fae6a9` (task branch only), or `git revert` the three commits.

## Remaining risks or uncertainties
- P4 counts 13 v7 cases that fail NORMAL on O2 0.4-0.5, but only `era2_017` changes its graded fault_family or
  dimensions. That matches P5 (the expected set). The other 12 must reach their verdict through another path; I did not
  investigate them (out of scope, row T-AUD-374 owns the width tie-break).
- `era2_017` confidence moved PASS -> FAIL: an honest delta per R4, not refitted.

## git
`git -C repo branch --show-current`:
```
audit-T-AUD-372
```
`git -C repo log --oneline 36fae6a9..HEAD` before commit 3 (commit 3 adds this RESULT and the note, so it cannot list its own sha):
```
188f2a3a chore(T-AUD-372): re-key gaslab wiki register for O2 line; W1479 value 0.0 - 0.5
720e95a7 fix(T-AUD-372): NORMAL_OPERATION O2 max 0.35 -> 0.5 with pin test (W1479)
```
