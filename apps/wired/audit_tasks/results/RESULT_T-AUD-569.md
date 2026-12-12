# Result

## Status
completed

## Summary
OBDLab's bank-2 trims (`shrtft2`, `longft2`) now pass through `composition._run_obdlab`, `OBDLiveDataPayload` and the shim `_PID_DISPATCH`. They are live only and gated with bank 1 in `_GATED_LIVE_TRIMS`. Rule LC-001 has two new bank-2 rows (`ge 10.0`, SUGGESTIVE). On the v7 corpus only case_008 moved: fault_family `sensor_fault -> lean_condition` (dimension FAIL -> PASS). P4 held.

## Files changed
- Commit 1 `bb53fb70`: `apps/wired/wired/composition.py`, `labs/comlab/comlab/schemas/ingestion.py`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/rules/lean_condition.json`, `labs/comlab/registry/tests/test_t_aud_569_bank2_trims.py` (new).
- Commit 2 `03da8b52`: `apps/wired/audit_tasks/codeaudit/{candidates_comlab,candidates_rest,claims_comlab,claims_rest,crosscheck_comlab}.csv`. `facts.py build` produced no content change in `FACTS.csv` or `FACT_MEMBERS.csv` (no git diff), so commit 2 does not include them.
- Commit 3: this RESULT, the progress note and `progress_notes/T-AUD-569.blocker.json` (soft record).

## Commands executed
First action, Preconditions, Verification steps 1-7 (base and after), `resync_register.py` dry run and `--apply` for `comlab-code` and `rest-code` with `--base 65b84e56`, `facts.py build`, py_compile, ruff, ruff `--select S`, pyright, the deployed-layout import check. The exact outputs are in the progress note.

## Validation evidence
- Step 1: base `1057 passed, 5 skipped`; after `1060 passed, 5 skipped`.
- Step 2: base and after `212 passed`.
- Step 3 per-dimension counts (accuracy cases), base run `20261212_011105` -> after run `20261212_011343`:
  - fault_family 86 -> 85
  - fault_code 149 -> 149
  - state 7 -> 7
  - confidence 111 -> 111
  - perception_gap 67 -> 67
  - demotion_note_contains 5 -> 5
- Step 4: `case_008 sensor_fault -> lean_condition 1.0 -> 1.0 FAIL -> FAIL`, then `compared 314`. case_008 is the only case printed. Its outcome stays FAIL on fault_code, confidence and demotion_note_contains (out of scope; T-AUD-574 owns fault_code).
- Step 5: `CLAIMS OK group=comlab candidates 745 covered claims 795`, `CLAIMS OK group=gaslab candidates 188 covered claims 191`, `CLAIMS OK group=rest candidates 406 covered claims 447`, `CLAIMS OK group=vinlab candidates 135 covered claims 135`.
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`. No status count changed.
- R5 dry runs: `RESYNC comlab-code base=65b84e56 moved 151 changed 0 gone 0 claims re-keyed 84 crosscheck rows 59`; `RESYNC rest-code base=65b84e56 moved 6 changed 0 gone 0 claims re-keyed 4 crosscheck rows 0`. No CHANGED or GONE line.
- Red gate: the new test failed 3/3 on the base (`KeyError: 'longft2'`, `assert 0 == 1`, `assert None == 26.0`) and passes 3/3 after.
- The previous decisive failure is gone: the case_008 fault_family dimension was `FAIL` in the base run and is `PASS` after.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | new test: 3 failed on the base, 3 passed after; steps 1-2 print no failure |
| 2 | MET | `git diff 65b84e56 --stat -- apps/wired/wired labs/comlab/comlab labs/comlab/registry/integration_shim.py labs/comlab/registry/rules` lists only the four files |
| 3 | MET | counts and case list above; P4 held |
| 4 | MET | four `CLAIMS OK` lines, `OK facts` |

## Decisions the task did not specify
- Blocking gate value in the test: `ENGINE_COLD`. Any value other than `VALID` blocks (`_trims_blocked`).
- The test also checks that `shrtft2` is in `_PID_DISPATCH` and `_GATED_LIVE_TRIMS`, so it covers both new keys.
- The mandated `--apply` rewrote `crosscheck_comlab.csv`, but Files to touch does not list it. I committed it in commit 2, because step 5 fails on a stale crosscheck line. This is a SOFT SCOPE finding in `progress_notes/T-AUD-569.blocker.json`.
- Ingestion comment layout: the task's comment text, after the closing `)`, as the neighbour fields do.

## Pre-existing changes preserved
The working tree was clean at the start. No files from a parallel row appeared.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for commits 3, 2 and 1 on `audit-T-AUD-fixes-20261211`. To revert only the crosscheck file: `git -C C:/4DApp/repo restore --source 65b84e56 apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`. That makes step 5 fail.

## Remaining risks or uncertainties
- pyright reports 6 errors in `composition.py` (lines 271, 659-669). The base file has the same 6, so this change did not add them.
- LC-002/LC-003 do not read bank 2 yet. That is out of scope and a candidate follow-up.
- case_008 still fails on fault_code, confidence and demotion_note_contains.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 65b84e56..HEAD
<commit 3: this file>  docs(T-AUD-569): progress note, soft blocker record and RESULT
03da8b52 chore(T-AUD-569): re-key comlab-code and rest-code registers after bank-2 trim edits
bb53fb70 fix(T-AUD-569): bank-2 fuel trims reach the registry; LC-001 reads them
```
Commit 3's sha changes when this file is amended into it. Read it with `git -C C:/4DApp/repo log --oneline -1`.
