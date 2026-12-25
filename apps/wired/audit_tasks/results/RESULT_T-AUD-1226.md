# Result

## Status
completed

## Summary
Removed the symptom prior from `COMLab`'s `FaultAtlasRouter` (R2), removed the 10 prior-only tests and added the 3 R3c regression tests (R3), updated `COMLab-F` in the proposals registry (R4), and resynced/repaired the `comlab-code` register and rebuilt `FACTS.csv` / `FACT_MEMBERS.csv` (R5). Complaint text no longer changes any rule score or verdict; the routing-tag discriminator and `_rechoice_rule_id` remain intact.

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py` (modified: R2, +3/-107 lines)
- `labs/comlab/tests/test_t_aud_671_d15.py` (deleted via `git rm`: R3a)
- `labs/comlab/tests/unit/test_symptom_prior.py` (deleted via `git rm`: R3a)
- `labs/comlab/tests/unit/test_t_aud_671_d3_prior_rechoice.py` (deleted via `git rm`: R3a)
- `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` (modified: R3b, +0/-18 lines)
- `labs/comlab/tests/unit/test_t_aud_1226_no_symptom_prior.py` (created: R3c, copied verbatim from `C:/4DApp/recheck/scratch/sim1226/test_t_aud_1226_no_symptom_prior.py`)
- `labs/comlab/comlab/config/proposals/entries.yaml` (modified: R4, +2/-2 lines)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified: step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified: steps 5–6)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified: steps 5–6)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (modified: step 6)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (modified: step 6)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1226.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1226.md` (created)

## Commands executed
All Python/pytest runs used `C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`, and `PYTHONPATH` pointing to the worktree's `apps/wired`, `apps/ui`, and all 7 labs (`-I` only on `resync_register.py`, `patch_1226d.py`, `facts.py`).
- First action / preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, import check for `wired` and `comlab`, precondition file existence loop.
- Red gate (base): `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1226_no_symptom_prior.py` from `labs/comlab`.
- Deletions: `git rm labs/comlab/tests/test_t_aud_671_d15.py labs/comlab/tests/unit/test_symptom_prior.py labs/comlab/tests/unit/test_t_aud_671_d3_prior_rechoice.py`.
- Static checks: `py_compile`, `py -m ruff check --select F`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Verification steps 1–9 (steps 2–4 and 9 in parallel; steps 5–7 sequential).
- `git restore labs/comlab/registry/docs/case_library.html` after step 2.

## Validation evidence
- Base (red gate, Step 1 before R2): `1 failed, 2 passed in 0.53s` (`test_symptom_does_not_change_the_verdict[running_rough]` failed with `AssertionError: assert 'ZZ-002' == 'ZZ-001'`, log showed `symptom_prior v2: boosted ZZ-002 score 0.750 → 0.850`).
- `py_compile`: exit 0.
- `ruff check --select F`, `ruff check`, `ruff check --select S`: `All checks passed!` (exit 0).
- `pyright`: `0 errors, 0 warnings, 0 informations` (expected `venvPath \agent_workspace` stderr warning).
- Step 1: `3 passed in 1.55s`
- Step 2: `1559 passed, 5 skipped in 27.54s` (`labs/comlab/registry/docs/case_library.html` restored)
- Step 3: `389 passed in 105.36s (0:01:45)`
- Step 4: `Accuracy Cases: 132/274 passed (48.18%)`
- Step 5: `RESYNC comlab-code base=a802be8eec801b13968fc70d73b3828837e58f5f moved 26 changed 0 gone 7 claims re-keyed 22 crosscheck rows 1`
- Step 6: `register repaired` / `OK facts: 2236 facts, 4042 claims; domain code claims 971 each in one fact; status CONFIRMED 597, DESIGN_PARAMETER 829, PARTLY 810`
- Step 7: `49 passed in 21.85s`
- Step 8: `git status --porcelain` shows only the 14 paths in `### Files to touch ###`
- Step 9: `193 passed in 53.10s`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–9 all produced the exact expected after-states listed above. |
| 2 | MET | `test_symptom_does_not_change_the_verdict[running_rough]` failed on base `a802be8e` (`1 failed, 2 passed in 0.53s`) and passed after R2 (`3 passed in 1.55s`); the 2 `PIN` cases passed on both. |
| 3 | MET | `git status --porcelain` lists only the 14 paths named in `### Files to touch ###` (no commits made per lane rules; Cowork commits on promotion). |

## Decisions the task did not specify
- Worktree base is `a802be8e` (`agy/T-AUD-1226`) instead of `f9dda08c` (`audit-T-AUD-fixes-20261211`); no commits or branch switches performed per lane rules.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
`git restore` modified files, `git restore --staged --worktree` deleted files, and remove the 3 newly created untracked files (`test_t_aud_1226_no_symptom_prior.py`, `T-AUD-1226.md`, `RESULT_T-AUD-1226.md`).

## Remaining risks or uncertainties
- Dead feed (`config/symptom_prior.yaml`, `_csv_primary_symptom` in `apps/ui/ui_payload.py` and `apps/wired/wired/composition.py`, and `apps/ui/tests/test_t_aud_4j_symptom_tag.py`) remains in place out of scope (owned by T-AUD-1239).
- Note: git branch/log paste skipped per lane rules.
