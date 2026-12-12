# Result

## Status
completed

## Summary
R1: NF-001 is pruned when `longft1` or `longft2` is at or past +/-10 %. A missing trim never disqualifies.
R2: CF-002 is out of the C2 failed-catalyst list. R3: 7 new tests. R7: the T-AUD-203 test follows R2.
R5: the comlab-code register is re-keyed (moved 27, changed 0, gone 0). The facts rebuild changed nothing.
The corpus moved exactly the three P2 cases, with no PASS -> FAIL.
This is round 2. Round 1 stopped on B43 (`T-AUD-587.blocker.json`), and R7 in this revision resolves it.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 03f89065..HEAD
5ade0427 docs(T-AUD-587): progress note and RESULT (amended to add this log; the final sha is the branch HEAD)
628bdee4 chore(T-AUD-587): re-key comlab-code register after the shim edit (moved 27, changed 0, gone 0)
4c0c4daa fix(T-AUD-587): NF-001 trim disqualifier; CF-002 out of the C2 catalyst list; T-AUD-203 test follows
```

## Files changed
- `labs/comlab/registry/integration_shim.py` (R1, R2; +6 -1)
- `labs/comlab/registry/tests/test_t_aud_587_nf001_trim_cf002_c2.py` (new, R3; 7 tests)
- `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py` (R7; +10 -1)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (R5,
  written by `resync_register.py --apply`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-587.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-587.md`
- Not changed: `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` and `FACT_MEMBERS.csv`. `facts.py build` rewrote them
  byte-identical.

## Commands executed
First action, Preconditions, Verification steps 1-7 exactly as written (base and after). Also:
`git apply C:/4DApp/recheck/T-AUD-587/T-AUD-587_r1r2.patch`; the red-gate pytest on the new file;
`$PY -I C:/4DApp/recheck/T-AUD-587/mutants587.py`; py_compile, ruff, `ruff --select S`, pyright on the three .py files;
`resync_register.py --register comlab-code --base 03f89065` (dry run, then `--apply`); `facts/facts.py build`;
`git diff 03f89065 --stat -- labs/comlab apps/wired/wired`.

## Validation evidence
- Step 1: base `1066 passed, 5 skipped`, after `1073 passed, 5 skipped`, no failed. `case_library.html` restored.
- Step 2: base `212 passed`, after `212 passed`.
- Step 3 (after run `20261212_113526`): fault_family 61, fault_code 90, state 2, confidence 93, perception_gap 66,
  demotion_note_contains 5. Base run `20261212_113329` (from its `failures_by_dimension`): 62, 91, 5, 95, 66, 5.
  Accuracy 122/275 -> 123/275.
- Step 4, every printed line:
  ```
  CASE-015 NF-001 -> CF-002 0.8 FAIL -> PASS
  EXT-232 NF-001 -> CF-002 0.8 FAIL -> FAIL
  EXT-233 NF-001 -> VL-001 0.85 FAIL -> FAIL
  compared 314
  ```
  P2 held exactly. No PASS -> FAIL. No parallel-row case moved.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447) and vinlab (135/135), before and after.
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449,
  DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`, before and after.
- Step 7: `git status --porcelain` after commit 3 prints nothing (no line for this row and no parallel-row file).
- Red gate on the base: 5 failed ((a), (b), (c), (d), (f)), 2 passed ((e), (g)). After: 7 passed.
- Mutants: M1 -> (a)-(d) fail; M2 -> (b); M3 -> (c); M4 -> (d); M5 -> (e); M6 -> (f). The shim was restored after.
- Register dry run: `moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3`. No CHANGED or GONE.
- Lint: ruff clean. `ruff -S` shows only S101 in the tests. pyright 0 errors. Deployed-layout `from wired import
  diagnose` OK.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Base red gate: (a) and (f) fail. After: (a)-(g) pass. M1-M6 each fail their named test (mutants587.py). Steps 1-2: no failed |
| 2 | MET | `git diff 03f89065 --stat -- labs/comlab apps/wired/wired`: `integration_shim.py`, `test_t_aud_587_nf001_trim_cf002_c2.py`, `test_t_aud_203_decel_co_not_cat.py` only |
| 3 | MET | Step 4 lines, both per-dimension count sets, and "P2 held" are listed above |
| 4 | MET | Four `CLAIMS OK` lines, `OK facts: ...` |

## Decisions the task did not specify
- Base per-dimension counts: the First action sends the base run's stdout to `/dev/null`. I read the counts from
  `failures_by_dimension` in its `results.json` (the same data that step 3 prints).
- "Only MOVED lines in `integration_shim.py`": `resync_register.py` prints only a summary. I proved the file scope from
  the applied CSV diff: every changed row names `integration_shim.py` (count of other rows: 0).
- R7's new test is parametrized over the four indices (not one test with a loop), to match the file's idiom.
- The facts build changed no file and no status count, so commit 2 holds only the three codeaudit CSVs.
- I reused the round-1 archive (patch and test file) after I checked it against R1-R3, as the Resume ruling allows.

## Pre-existing changes preserved
The tree was clean at the start. The round-1 `T-AUD-587.r1.md` and `T-AUD-587.blocker.json` (already committed in
03f89065) are unchanged.

## Rollback
`git -C repo revert` the three T-AUD-587 commits on `audit-T-AUD-fixes-20261211`, or
`git -C repo reset --hard 03f89065` on that branch only, never `main`.

## Remaining risks or uncertainties
- EXT-232 (CF-002) and EXT-233 (VL-001) still FAIL. Their oracle family is T-AUD-589, and EXT-233's VL-001 is
  T-AUD-590 (both out of scope).
- R1 applies to every NF-001 candidate with an LTFT at or past +/-10 %, in the corpus as well as in the app. On the v7
  corpus, only the P2 cases moved.
- `py_compile` created git-ignored `__pycache__` folders under `labs/comlab` (not in `git status --porcelain`).
