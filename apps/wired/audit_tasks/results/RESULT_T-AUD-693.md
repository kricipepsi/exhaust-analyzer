# Result

## Status
completed

## Summary
Retired the unused DTCLab Phase-2 scorer (`labs/dtclab/dtclab/ranking.py`, `labs/dtclab/dtclab/family_map.py`) and its four unit test modules (`test_classify_top3.py`, `test_family_map.py`, `test_rank_candidates.py`, `test_t_aud_675_d2_ranking_dna_gate.py`) via `git rm`, with no other code changes (R1–R3). Recorded one soft precheck finding in `apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json` (validated `OK`) because the literal R2 grep matches 15 unrelated `labs/gaslab/` files (`gaslab.ranking.rank_candidates` / `classify_top3`, zero `dtclab` imports).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T23:42:14Z | 2026-12-18T23:46:57Z | 4.7 | ABSENT |

## Files changed
- `labs/dtclab/dtclab/ranking.py` (deleted via `git rm`)
- `labs/dtclab/dtclab/family_map.py` (deleted via `git rm`)
- `labs/dtclab/tests/unit/test_classify_top3.py` (deleted via `git rm`)
- `labs/dtclab/tests/unit/test_family_map.py` (deleted via `git rm`)
- `labs/dtclab/tests/unit/test_rank_candidates.py` (deleted via `git rm`)
- `labs/dtclab/tests/unit/test_t_aud_675_d2_ranking_dna_gate.py` (deleted via `git rm`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-693.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json` (created, soft finding)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-693.md` (created)

## Commands executed
- Baseline git & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-693`), `git rev-parse --short HEAD` (`508e0b41`), existence check on all 6 R1 files (`checked`).
- `PYTHONPATH` import check: `C:/4DApp/.venv/Scripts/python.exe -c "import dtclab; print(dtclab.__file__)"` -> `C:\4DApp\.agy\T-AUD-693\labs\dtclab\dtclab\__init__.py`.
- R2 grep on `BASE` and after `git rm`: `grep -rn` / `grep -rl` for `"dtclab.ranking\|dtclab.family_map\|rank_candidates\|classify_top3\|ROUTING_TAG_TO_FAMILY\|families_for_tags"` across `labs apps --include="*.py"`, plus `dtclab`-specific grep and `--exclude-dir="gaslab"` grep, and `grep -rn "dtclab" labs/gaslab --include="*.py"`.
- Blocker validation: `FOURDAPP_REPO=$PWD C:/4DApp/.venv/Scripts/python.exe C:/4DApp/.claude/skills/recording-implementer-handback-blockers/checkers/validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json` -> `OK`.
- Deletion: `git rm labs/dtclab/dtclab/ranking.py labs/dtclab/dtclab/family_map.py labs/dtclab/tests/unit/test_classify_top3.py labs/dtclab/tests/unit/test_family_map.py labs/dtclab/tests/unit/test_rank_candidates.py labs/dtclab/tests/unit/test_t_aud_675_d2_ranking_dna_gate.py`.
- Baseline & post-delete pytest suites (`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`, worktree `PYTHONPATH`):
  - `labs/dtclab`: `618 passed` (base) -> `565 passed in 4.82s` (after); `--collect-only` on the 4 deleted test files confirmed `53 tests collected`.
  - `labs/comlab`: `1332 passed, 5 skipped` (base) -> `1332 passed, 5 skipped in 10.31s` (after), with `git restore -- labs/comlab/registry/docs/case_library.html`.
  - `apps/wired`: `327 passed` (base) -> `327 passed in 81.66s (0:01:21)` (after).
- Final status check: `git status --porcelain`.

## Validation evidence
- **Step 1 (R2 grep):**
  - On `BASE`: matched the 6 R1 `labs/dtclab/` files (99 lines) plus 15 unrelated `labs/gaslab/` files (gaslab's own `gaslab.ranking.rank_candidates` / `classify_top3`, zero `dtclab` imports).
  - After `git rm`: literal grep lists only the 15 `labs/gaslab/` files; `--exclude-dir="gaslab"` prints nothing (`EXIT=1`); `dtclab`-specific grep (`dtclab\.ranking\|dtclab\.family_map\|ROUTING_TAG_TO_FAMILY\|families_for_tags`) prints nothing (`EXIT=1`).
- **Step 2 (`labs/dtclab` pytest):** `565 passed in 4.82s` (0 failed, 0 errors; exact 53-test reduction from `618 passed`).
- **Step 3 (`labs/comlab` pytest):** `1332 passed, 5 skipped in 10.31s` (0 failed, 0 errors; `case_library.html` restored via `git restore`).
- **Step 4 (`apps/wired` pytest):** `327 passed in 81.66s (0:01:21)` (0 failed, 0 errors).
- **Step 5 (`git status --porcelain`):** only the 6 staged `git rm` deletions and the 3 task artefact files in write scope (uncommitted per lane rules; Cowork commits on promotion).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 2–4 match exact expected after-states (`565 passed`, `1332 passed, 5 skipped`, `327 passed`); Step 1 has zero hits outside unrelated `labs/gaslab/` (soft finding recorded in `T-AUD-693.blocker.json`); Step 5 shows only write-scope changes (uncommitted per lane rules). |
| 2 | MET (with soft finding) | Outside `labs/gaslab/` (whose `gaslab.ranking` defines its own `rank_candidates`/`classify_top3` with zero `dtclab` imports), the R2 grep on `BASE` lists only the 6 R1 files and after `git rm` prints nothing (`EXIT=1`). Soft finding recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json` (`validate_blocker_record.py` -> `OK`). |
| 3 | MET | `git status --porcelain` touches only paths in `### Files to touch ###` plus the header-authorised `.blocker.json` sibling. |

## Decisions the task did not specify
- **R2 grep collision with `labs/gaslab/`:** Triaged as a `soft` finding in `apps/wired/audit_tasks/progress_notes/T-AUD-693.blocker.json` (`stopped: false`, `blocks_first_edit: false`) rather than halting, because `labs/gaslab/` has zero `dtclab` imports (verified via `grep -rn "dtclab" labs/gaslab --include="*.py"`), so proceeding with the R1 deletion causes no data loss or rework and Cowork can verify from the recorded grep outputs.
- **Worktree lane overrides (`T-AUD-693.go.txt`):** Did not run `git commit`, `git push`, `git switch`, or `git checkout`; used `git rm` (without commit) and `git restore` for `case_library.html`; omitted the git branch/log paste from this RESULT.

## Pre-existing changes preserved
None (working tree was clean at `BASE` `508e0b41`).

## Rollback
From the worktree root: `git restore --staged --worktree labs/dtclab/dtclab/ranking.py labs/dtclab/dtclab/family_map.py labs/dtclab/tests/unit/test_classify_top3.py labs/dtclab/tests/unit/test_family_map.py labs/dtclab/tests/unit/test_rank_candidates.py labs/dtclab/tests/unit/test_t_aud_675_d2_ranking_dna_gate.py` and remove the three created artefact files under `apps/wired/audit_tasks/`.

## Remaining risks or uncertainties
- Cowork's audit probes (`audit/recheck_20261213/probes_C3/` and `audit/scratch/C3/test_c3_probes.py`) will now fail to import `dtclab.ranking` / `dtclab.family_map`, as explicitly noted in `### Out of scope ###`.
- DTCLab docs describing the Phase-2 scorer remain for T-AUD-1025 (`### Out of scope ###`).
