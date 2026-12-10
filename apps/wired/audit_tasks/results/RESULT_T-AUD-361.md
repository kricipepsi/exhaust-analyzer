# Result

## Status
completed

## Summary
MF-004's hc row in `labs/comlab/registry/rules/misfire.json` moved from `lt 50.0` to `le 35.0` (S023 healthy warm-idle
HC 0-35 ppm; = wiki W0402 and CF-002, T-AUD-346). The NEW test `test_t_aud_361_fix_values` pins it: red on the base,
green after. R2 and R3 changed nothing (no DTC row; MF-004's description states no HC number). The v7 corpus moved no
case. The register is re-keyed: K3213 changed, CK0524 updated in claims and crosscheck, the F0134 ruling on CK0352
re-noted to T-AUD-361, and facts rebuilt with unchanged status counts. All gates pass.

## Files changed
- `labs/comlab/registry/rules/misfire.json` (MF-004 hc operator and value; 2 lines)
- `labs/comlab/registry/tests/test_misfire_rules.py` (NEW `test_t_aud_361_fix_values`)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (K3213 re-hashed by resync)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (CK0524 value `≤ 35.0`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (CK0524 code_value `≤ 35.0`, note appended)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (CK0352: row T-AUD-361, note appended)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (F0134 ruling cell: T-AUD-346 -> T-AUD-361; from `facts.py build`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-361.md`, this RESULT
- Not changed: `FACT_MEMBERS.csv`, `retired.csv` (the build left them identical; no claim retired).

## Commands executed
First action, Preconditions, Verification steps 1-7 as written in the task (Git Bash, `$PY` = venv python);
`resync_register.py --register comlab-code --base 4e5e379b` (dry run, then `--apply --drop-gone`);
`git show 4e5e379b:labs/comlab/registry/rules/misfire.json | sed -n '228p'`; `facts/facts.py build`; py_compile,
`py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the test file; `apps/ui` pytest.

## Validation evidence
| step | base (BASE 4e5e379b) | after |
|---|---|---|
| 1 comlab | `1000 passed, 5 skipped` | `1001 passed, 5 skipped` (no failed) |
| 2 apps/wired | `200 passed` | `200 passed` (no failed) |
| 3 fault_family | 96 | 96 |
| 3 fault_code | 175 | 175 |
| 3 state | 10 | 10 |
| 3 confidence | 132 | 132 |
| 3 perception_gap | 75 | 75 |
| 3 demotion_note_contains | 5 | 5 |
| 4 moved cases | - | none; `compared 314` (base run 20261210_014334, after run 20261210_014655) |
| 5 | 4 x CLAIMS OK | 4 x CLAIMS OK (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 | OK facts; CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266 | same; no status count changed |
| apps/ui (report-only) | baseline 138 | `138 passed` |

Red gate on base: `assert ('lt', 50.0) == ('le', 35.0)` (the previous edge still present). That failure is gone after the edit.
Resync dry run: `CHANGED K3213 misfire.json:228->228 "value": 35.0,`, `moved 0 changed 1 gone 0`; the base line 228
is `"value": 50.0,`, the line edited, so the pairing is correct.
Lint: ruff clean; `--select S` shows only S101 asserts (the file's existing pytest pattern); pyright 0 errors.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | red on base (line above), green after; step 1 `1001 passed, 5 skipped`, step 2 `200 passed`, no failed |
| 2 | MET | `git diff 4e5e379b -- labs/comlab/registry/rules/misfire.json`: only MF-004 hc `operator` and `value` |
| 3 | MET | no case printed by step 4 (`compared 314`); per-dimension counts before/after in the table above |
| 4 | MET | four `CLAIMS OK`, `OK facts`; CK0524 updated (claims, crosscheck), F0134 ruling re-noted on CK0352 |
| 5 | MET | `git status --porcelain` empty after commit 3 (pasted below) |

## Decisions the task did not specify
- Crosscheck note source text: `S023 healthy warm-idle HC 0-35 ppm; = wiki W0402 and CF-002 (T-AUD-346)`, the R1 source
  column without its instruction clause about F0134.
- Claims value written `≤ 35.0`, the form CK0352 (same quantity, same edge) already uses.
- The note and RESULT committed as a third commit (`docs(T-AUD-361)`), as T-AUD-346 did, so that step 7 prints nothing.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action. `case_library.html` was restored after each step 1.

## Rollback
`git revert` the branch's commits (72065ce1, 442a0ccc and the docs commit) on `audit-T-AUD-361`.

## Remaining risks or uncertainties
- F0134 still lists `CK0524=CONTRADICTED` as a code member under a CONFIRMED ruling (the member verdict is the
  crosscheck MISMATCH against the old value). The guard for that is row T-AUD-365 (out of scope).
- The v7 corpus moved no case: no synthetic case sits with MF-004 hc in 35-50 ppm.

## Git
```
$ git -C repo branch --show-current
audit-T-AUD-361
$ git -C repo log --oneline 4e5e379b..HEAD
<docs commit: this one, amended to hold these lines>
442a0ccc chore(T-AUD-361): re-key register for MF-004 hc <= 35.0 (CK0524); re-note CK0352 ruling; rebuild facts
72065ce1 fix(T-AUD-361): MF-004 hc lt 50.0 -> le 35.0 (S023 healthy warm-idle HC 0-35 ppm); pin test
$ git -C repo status --porcelain
(empty)
```
