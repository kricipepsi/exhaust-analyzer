# Result

## Status
partial

All 7 document edits (R1–R5), register resync (`resync_register.py --apply --drop-gone`), and wiki facts rebuild succeeded. Verification step 1 prints nothing (P1 met). Verification step 3 reports `2 failed, 47 passed in 10.17s` (P2 not met): one failure (`test_gaslab_wiki_register_coverage`) is the allowed B137 exception on the new R4 line, and the other (`test_lab_register_check[gaslab-docs]`) reports 4 stale-claim errors (`GD0308`–`GD0311`) left on rewritten `DLD_GASLab.md` line 70 (now 68) and deleted line 65 (`GD0307`). `gaslab_docs_claims.csv` is restricted to `MODIFY: by step 2 only`, so Cowork must retire or update `GD0308`–`GD0311` after promote.

## Summary
- Removed or updated all 20 P1 references to `ranking.py`, `rank_candidates`, and `classify_top3` across the 7 GASLab docs per R1–R5.
- Kept `DLD_GASLab.md` line 46 change note (R5) and all `10_limited_scope_confidence.md` §10.5 text and numbers (R4).
- Ran `resync_register.py` for `gaslab-docs` and `wiki` with `--apply --drop-gone` and rebuilt `FACTS.csv`/`FACT_MEMBERS.csv`.
- Left `git` history untouched per lane rules (no commit, push, switch, or checkout).

## Files changed
- `labs/gaslab/docs/ADR_GASLab.md` (R3: lines 130, 252)
- `labs/gaslab/docs/BDD_GASLab.md` (R3: line 284)
- `labs/gaslab/docs/DLD_GASLab.md` (R1: line 17; R2: lines 65, 70, 304, 305, 320; R3: line 193)
- `labs/gaslab/docs/GAS_VOCABULARY.md` (R3: lines 178, 583)
- `labs/gaslab/docs/HLD_GASLab.md` (R3: line 150)
- `labs/gaslab/docs/LLD_GASLab.md` (R1: lines 17, 36)
- `labs/gaslab/wiki/10_limited_scope_confidence.md` (R1: lines 16, 21, 24, 25; R3: line 50; R4: §10.5 Status line)
- `apps/wired/audit_tasks/labaudit/gaslab_docs_candidates.csv` (step 2 only)
- `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv` (step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (step 2 only)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (step 2 only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1288.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1288.md` (created)

## Commands executed
- Baseline + preconditions + P1 grep (PowerShell) against `BASE=daa95e0d` (`daa95e0d88fe0b287f8ccee1db82058eb4d72850`).
- Verification step 1 (PowerShell `Select-String` equivalent of the pinned `grep`).
- Verification step 2: `resync_register.py --register gaslab-docs --base daa95e0d88fe0b287f8ccee1db82058eb4d72850 --apply --drop-gone`, `resync_register.py --register wiki --base daa95e0d88fe0b287f8ccee1db82058eb4d72850 --apply --drop-gone`, `facts.py build`.
- Verification step 3: `PYTHONPATH` import check + `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`.
- Diagnostic pytest run: `pytest -p no:cacheprovider -q -k "gaslab-docs" apps/wired/audit_tasks/test_t_aud_654_register_sweep.py` to capture the full `test_lab_register_check[gaslab-docs]` error text.
- Verification step 4: `git status --porcelain`.
- Read-only `git diff` inspection of gone claims in `gaslab_docs_claims.csv` and `claims.csv`.

## Validation evidence
- Step 1 (after edit): 0 lines printed. (Before edit on `daa95e0d`: 20 lines printed, matching P1.)
- Step 2:
  - `RESYNC gaslab-docs base=daa95e0d88fe0b287f8ccee1db82058eb4d72850 moved 250 changed 6 gone 2 claims re-keyed 303 crosscheck rows 0`
    - Gone: `GD0307` (`docs/DLD_GASLab.md:65`), `GD0428` (`docs/DLD_GASLab.md:320`).
  - `RESYNC wiki base=daa95e0d88fe0b287f8ccee1db82058eb4d72850 moved 31 changed 2 gone 2 claims re-keyed 29 crosscheck rows 0`
    - Gone: `W1031` (`wiki/10_limited_scope_confidence.md:21`), `W1032` (`wiki/10_limited_scope_confidence.md:25`).
  - `OK facts: 2217 facts, 4000 claims; domain code claims 964 each in one fact; status CONFIRMED 597, DESIGN_PARAMETER 810, PARTLY 810`
- Import check: `C:\4DApp\.agy\T-AUD-1288\labs\gaslab\gaslab\__init__.py`
- Step 3: `2 failed, 47 passed in 10.17s`
  - `FAILED apps\wired\audit_tasks\test_t_aud_654_register_sweep.py::test_gaslab_wiki_register_coverage`:
    - `MISSING wiki/10_limited_scope_confidence.md:71 Status: no code reads this ceiling since T-AUD-1287 removed ranking.py (the top-3 path).`
    - `COVERAGE GAP missing 1` (B137 soft finding)
  - `FAILED apps\wired\audit_tasks\test_t_aud_654_register_sweep.py::test_lab_register_check[gaslab-docs]`:
    - `ERROR GD0308: same_as GD0307 is not a claim_id of any register`
    - `ERROR GD0309: value number(s) ['12'] not in the line text`
    - `ERROR GD0310: value number(s) ['.90'] not in the line text`
    - `ERROR GD0311: value number(s) ['.33'] not in the line text`
    - `CLAIMS FAIL 4 error(s)`
- Step 4: `git status --porcelain` showed only the 13 modified files listed above plus `apps/wired/audit_tasks/progress_notes/T-AUD-1288.md` (and now this RESULT file).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 printed 0 lines after edit (20 lines on `BASE` `daa95e0d`). |
| 2 | NOT MET | Step 2 printed both `RESYNC` lines and `OK facts:`. Step 3 printed `2 failed, 47 passed`: `test_gaslab_wiki_register_coverage` (B137 soft finding on new line 71) and `test_lab_register_check[gaslab-docs]` (4 stale-claim errors `GD0308`–`GD0311` on rewritten DLD line 70 / deleted line 65, outside `MODIFY: by step 2 only`). |
| 3 | MET | `git status --porcelain` contains only paths listed in `### Files to touch ###`. |

## Decisions the task did not specify
- Kept `DLD_GASLab.md` line 193 cell scoped to `process()` CoC overrides (`co_low_idle`, `target_lambda_v112`; T-GASA-6) rather than rewriting the cell to name `rule_engine._coc_adjust_normal_bounds`.
- Inserted a blank line between the §10.5 heading and the new `Status:` line in `labs/gaslab/wiki/10_limited_scope_confidence.md`.
- Did not hand-edit `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv` to fix `GD0308`–`GD0311` because `### Files to touch ###` restricts it to `MODIFY: by step 2 only`.
- Marked status `partial` because `test_lab_register_check[gaslab-docs]` fails outside the B137 `COVERAGE GAP`/`MISSING` exception.
- Skipped git branch/log paste per `T-AUD-1288.go.txt` (Cowork promotes into `audit-T-AUD-fixes-20261211`).

## Pre-existing changes preserved
None; `git status --porcelain` was empty on `BASE` `daa95e0d`.

## Rollback
From `C:\4DApp\.agy\T-AUD-1288`, restore the 13 modified tracked files with `git restore -- <paths>` and delete the two created files (`progress_notes/T-AUD-1288.md`, `results/RESULT_T-AUD-1288.md`).

## Remaining risks or uncertainties
- Cowork must resolve `GD0308`–`GD0311` in `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv` (drop/retire stale claims from the rewritten `DLD_GASLab.md` line 70 and dropped `GD0307`) and re-run `test_t_aud_654_register_sweep.py`.
- Cowork must register the new `wiki/10_limited_scope_confidence.md:71` `Status:` line in the `wiki` register (B137 soft finding).
