# Result

## Status
completed

## Summary
Classified all 60 non-auto candidates in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` into `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` as `VK0001`–`VK0060` (`NON_DOMAIN=1`, `RULE_OF_THUMB=59`, `suspect=2`, `same_as_wiki=0`), checked citations against `labs/vinlab/decypher.md`, and verified against `check_code_claims.py`.

## Files changed
- `apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` (modified: appended 60 claim rows `VK0001`–`VK0060`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-42.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-42.md` (created)

## Commands executed
- Baseline & preconditions: `git branch --show-current`, `git status --porcelain`, `check_code_claims.py --group vinlab --files 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py'`, precondition file existence checks.
- Generated `claims_vinlab.csv` from `candidates_vinlab.csv` (slice 1).
- Verification step 1: `C:/4DApp/.venv/Scripts/python.exe -I check_code_claims.py --group vinlab --files 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py'`
- Verification step 2: out-of-slice candidate check on `claims_vinlab.csv`
- Verification step 3: `git diff -- apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` removed-line count and `git status --porcelain`

## Validation evidence
- Step 1:
  ```
  classes NON_DOMAIN=1 RULE_OF_THUMB=59
  suspect 2 same_as_wiki 0
  CLAIMS OK group=vinlab scope=labs/vinlab/vinlab/overlay/cylinder_heuristic.py candidates 60 covered claims 60
  ```
- Step 2: `0`
- Step 3: `0` removed lines; `git status --porcelain` lists only `claims_vinlab.csv` modified and `T-AUD-42.md` (plus this `RESULT_T-AUD-42.md`) untracked.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P2 and no `ERROR` line | MET | `CLAIMS OK group=vinlab scope=labs/vinlab/vinlab/overlay/cylinder_heuristic.py candidates 60 covered claims 60` |
| 2. Step 2 prints `0` (no out-of-slice rows) | MET | `0` |
| 3. Note discloses `classes`, `suspect`, `same_as_wiki`, empty `citation` (`0`), "citation not found" (`14`), and lists every `suspect` claim with reason | MET | Recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-42.md` (`VK0024`, `VK0059`) |
| 4. Only `claims_vinlab.csv` changes, by appended rows (step 3: `0` removed lines) | MET | `0` removed lines in `git diff` |

## Decisions the task did not specify
- Resolved `docs/decypher.md` / `decypher.md` to `labs/vinlab/decypher.md` by file name in `labs/vinlab/`.
- Counted the 14 claims whose only citation is `T-VL-7 task spec` / `T-VL-7 task spec displacement band table` as "citation not found" because no `T-VL-7` spec file exists in the clone.
- Classified `K0075` (`len(code) >= 3 and code[1].isdigit() and code[2].isdigit()`) as `NON_DOMAIN` (string length/index guard per R2).

## Pre-existing changes preserved
- None (clean working tree at start).

## Rollback
- `git restore apps/wired/audit_tasks/codeaudit/claims_vinlab.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-42.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-42.md`.

## Remaining risks or uncertainties
- `T-VL-7 task spec` is not present in the clone; its displacement-band and family-set values are mirrored in `labs/vinlab/wiki/11_engine_resolution.md` §11.5 and `labs/vinlab/wiki/12_brand_cylinder_rules.md`, which are scheduled for cross-check in `T-AUD-44`.
