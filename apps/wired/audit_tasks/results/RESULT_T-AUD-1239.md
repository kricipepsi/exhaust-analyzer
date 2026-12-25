# Result

## Status
completed

## Summary
Removed the dead `csv_primary_symptom` symptom-prior feed per [[T-AUD-1239]] (R2a–R2e, R3), resynced the `comlab-code`, `rest-code`, and `gaslab-code` codeaudit registers against `BASE=b1437895aeaa6ab98831067272021ef6147264d7`, dropped the 22 crosscheck rows for gone claims `CK1593`–`CK1614` via `patch_1239d.py`, and rebuilt `FACTS.csv` / `FACT_MEMBERS.csv`. No `git commit` was run (lane rule: Cowork commits and promotes into `audit-T-AUD-fixes-20261211`).

## Files changed
- `labs/comlab/comlab/config/symptom_prior.yaml` (DELETED via `git rm`, unstaged commit)
- `apps/ui/ui_payload.py` (MODIFIED: deleted `_csv_primary_symptom` and its call/comment/if in `build_diagnose_payload`, +0/-15 lines)
- `apps/wired/wired/composition.py` (MODIFIED: deleted `csv_symptom` copy into `symptom_dna["_csv_primary_symptom"]`, +0/-4 lines)
- `apps/wired/v7/load_corpus.py` (MODIFIED: removed `"csv_primary_symptom"` from triage field tuple at line 109, +1/-1 lines)
- `apps/ui/tests/test_ui.py` (MODIFIED: updated comment at line 148 referencing T-AUD-1226, +1/-1 lines)
- `apps/ui/tests/test_t_aud_4j_symptom_tag.py` (DELETED via `git rm`, unstaged commit)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFIED by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFIED by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFIED by `patch_1239d.py`)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (MODIFIED by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (MODIFIED by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_wired.csv` (MODIFIED by `resync_register.py`)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFIED by `facts.py build`)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFIED by `facts.py build`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1239.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1239.md` (CREATED)

## Commands executed
- First action & Preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`, file existence checks, import origin check (`wired`, `ui_payload`, `comlab` all from `C:\4DApp\.agy\T-AUD-1239\`), baseline Step 1 grep.
- `git rm labs/comlab/comlab/config/symptom_prior.yaml apps/ui/tests/test_t_aud_4j_symptom_tag.py`
- Verification step 1 + `py -m ruff check --select F apps/ui/ui_payload.py apps/wired/wired/composition.py apps/wired/v7/load_corpus.py`
- Verification step 2: `labs/comlab` `pytest -p no:cacheprovider -q` + `git restore labs/comlab/registry/docs/case_library.html`
- Verification step 3: `apps/wired` `pytest -p no:cacheprovider -q`
- Verification step 4: `apps/wired` `v7/run_suite.py` (`Accuracy Cases`)
- Verification step 5: `resync_register.py --register <r> --base b1437895aeaa6ab98831067272021ef6147264d7 --apply --drop-gone` for `comlab-code`, `rest-code`, `gaslab-code`
- Verification step 6: `patch_1239d.py <worktree>` + `labs/gaslab/audit_tasks/wikiaudit/facts/facts.py build`
- Verification step 7: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
- Verification step 8: `git status --porcelain`
- Verification step 9: `apps/ui` `pytest -p no:cacheprovider -q tests`

All pytest/python runs used `C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, and worktree `PYTHONPATH` (except `-I` for resync, `patch_1239d.py`, and `facts.py`).

## Validation evidence
- **Baseline Step 1** (on `b1437895`):
  - `apps/ui/ui_payload.py:1015:def _csv_primary_symptom(tier_1: str | None, tier_2: str | None, engine_state: str | None) -> str | None:`
  - `apps/ui/ui_payload.py:1091:        csv_symptom = _csv_primary_symptom(t1_internal, t2_internal, eng_internal)`
  - `apps/ui/ui_payload.py:1093:            triage["csv_primary_symptom"] = csv_symptom`
  - `apps/wired/wired/composition.py:219:    csv_symptom = triage.get("csv_primary_symptom")`
  - `apps/wired/wired/composition.py:221:        symptom_dna["_csv_primary_symptom"] = csv_symptom`
  - `apps/wired/v7/load_corpus.py:109:    for f in ("tier_1", "tier_2", "occurs_during", "engine_state", "load_state", "csv_primary_symptom"):`
  - `labs/comlab/comlab/config/symptom_prior.yaml`
  - `end`
- **Step 1 (after)**: `end` (exit 0)
- **Ruff (`--select F`)**: `All checks passed!` (exit 0)
- **Step 2 (P1, comlab)**: `1562 passed, 5 skipped in 13.85s` (exit 0); `case_library.html` restored
- **Step 3 (P2, wired)**: `389 passed in 84.99s (0:01:24)` (exit 0)
- **Step 4 (P3, v7)**: `Accuracy Cases: 132/274 passed (48.18%)` (exit 0)
- **Step 5 (resync)**:
  - `RESYNC comlab-code base=b1437895aeaa6ab98831067272021ef6147264d7 moved 0 changed 0 gone 38 claims re-keyed 0 crosscheck rows 0` (exit 0)
  - `RESYNC rest-code base=b1437895aeaa6ab98831067272021ef6147264d7 moved 21 changed 0 gone 0 claims re-keyed 11 crosscheck rows 9` (exit 0)
  - `RESYNC gaslab-code base=b1437895aeaa6ab98831067272021ef6147264d7 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0` (exit 0)
- **Step 6 (repair + facts)**:
  - `register repaired: crosscheck rows dropped 22` (exit 0)
  - `OK facts: 2216 facts, 4018 claims; domain code claims 969 each in one fact; status CONFIRMED 597, DESIGN_PARAMETER 809, PARTLY 810` (exit 0)
- **Step 7 (P4, register sweep)**: `49 passed in 12.37s` (exit 0)
- **Step 8 (`git status --porcelain`)**: exact 14 modified/deleted files + `apps/wired/audit_tasks/progress_notes/T-AUD-1239.md` (and this RESULT file created after Step 8)
- **Step 9 (P5 after, ui)**: `189 passed in 30.88s` (exit 0)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–9 all returned exit 0 and matched P1–P5 after-states and expected RESYNC/repair/facts lines. |
| 2 | MET | Step 1 printed 7 lines plus `end` on `BASE` (`b1437895`) and only `end` after edits. |
| 3 | MET | Step 8 `git status --porcelain` shows only paths listed in `### Files to touch ###` (plus this RESULT file). No commit created per lane rules. |

## Decisions the task did not specify
- Skipped `git branch --show-current` / `git log --oneline` paste in RESULT per lane rules (`agy/T-AUD-1239` worktree; Cowork promotes and commits into `audit-T-AUD-fixes-20261211`).
- Used PowerShell equivalents for Verification steps (`Select-String`, `Test-Path`, `Push-Location`/`Pop-Location`) with explicit worktree `PYTHONPATH`.

## Pre-existing changes preserved
- None (`git status --porcelain` was clean on `BASE`). Out-of-scope files (`cases_petrol_v7.csv`, fixtures, `proposals/entries.yaml`, `test_t_aud_364_router_ceiling.py`) untouched.

## Rollback
- In the worktree: `git restore --staged --worktree .` and remove untracked `progress_notes/T-AUD-1239.md` and `results/RESULT_T-AUD-1239.md`.

## Remaining risks or uncertainties
- None. Note that `apps/ui/tests/test_t_aud_4j_symptom_tag.py` and `labs/comlab/comlab/config/symptom_prior.yaml` are staged as deleted (`D`) via `git rm` without commit, ready for Cowork promotion.
