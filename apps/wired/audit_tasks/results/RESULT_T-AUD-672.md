# Result

## Status
completed

## Summary
Completed the full read-only logic audit of all 4 COMLab registry-shim modules (`labs/comlab/registry/__init__.py`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/shim/__init__.py`, `labs/comlab/registry/shim/payload_mirrors.py`; 1,880 lines total) against `audit/logic_20261213/CHARTER.md`. Charter lead **L1** is `CONFIRMED (D1)`. Documented **15 logic defects** (11 `HIGH`, 3 `MEDIUM`, 1 `LOW`), all 15 reproduced by standalone probes `D1.py`..`D15.py`, plus 4 out-of-scope leads assigned to `T-AUD-775`, `T-AUD-776`, and `T-AUD-778`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T10:06:02Z | 2026-12-14T10:18:04Z | 12.0 | ABSENT |

## Files changed
- `audit/logic_20261213/areas/T-AUD-672.md` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D1.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D2.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D3.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D4.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D5.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D6.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D7.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D8.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D9.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D10.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D11.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D12.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D13.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D14.py` (CREATED)
- `audit/logic_20261213/probes/T-AUD-672/D15.py` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-672.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-672.md` (CREATED)
- Outside worktree (git-ignored scratch red demo authorised by Verification step 2): `C:/4DApp/recheck/scratch/T-AUD-672_red.md`

## Commands executed
- First action & Preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-672`), `git rev-parse --short=8 HEAD` (`8882c086`), `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-672 --list` (4 files, 1,880 lines), defect-class count (`7`), preconditions check (`checked`).
- Red baseline check: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-672` (`ERROR no area file ...`, `exit=1`).
- Static checks on probes: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (all `exit=0`, 0 errors).
- Verification Step 1: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-672`
- Verification Step 2: Red copy created at `C:/4DApp/recheck/scratch/T-AUD-672_red.md` with first `## Modules read` row removed, then `check_area.py T-AUD-672 --md C:/4DApp/recheck/scratch/T-AUD-672_red.md --no-probes`
- Verification Step 3: `git status --porcelain` and `git diff HEAD --stat`

## Validation evidence
- **Verification Step 1:** `OK area T-AUD-672: 4 modules read, 15 defects (15 reproduced, 0 unreproduced)` (`exit=0`).
- **Verification Step 2 (red demo):** `ERROR missing module labs/comlab/registry/__init__.py` (`exit=1`).
- **Verification Step 3:** `git diff HEAD --stat` empty (no tracked files modified); `git status --porcelain` lists only this row's newly created files (`apps/wired/audit_tasks/progress_notes/T-AUD-672.md`, `audit/logic_20261213/areas/`, `audit/logic_20261213/probes/`, plus this RESULT file).
- **Static checks on probes (`D1.py`–`D15.py`):** `py_compile` exit `0`, `ruff check` `All checks passed!` (`exit=0`), `ruff check --select S` `All checks passed!` (`exit=0`), `pyright` `0 errors, 0 warnings, 0 informations` (`exit=0`).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification Step 1 printed `OK area T-AUD-672: 4 modules read, 15 defects (15 reproduced, 0 unreproduced)` and exited `0` (after confirming red baseline `ERROR no area file` exit `1`). |
| 2 | MET | Verification Step 2 printed `ERROR missing module labs/comlab/registry/__init__.py` and exited `1` on `C:/4DApp/recheck/scratch/T-AUD-672_red.md`. |
| 3 | MET | `## Leads` in `audit/logic_20261213/areas/T-AUD-672.md` rules L1 as `CONFIRMED (D1)` with reason and `labs/comlab/registry/integration_shim.py:906` (`:629`, `:1080`). |
| 4 | MET | `git diff HEAD --stat` is empty and `git status --porcelain` shows only paths authorised by `### Files to touch ###`. |

## Decisions the task did not specify
- **Probes import path resolution:** Each probe inserts `Path(__file__).resolve().parents[4] / <subdir>` (`apps/ui`, `apps/wired`, `labs/comlab`) at `sys.path[:0]` so the probe always tests the checkout it resides in (satisfying the agy worktree lane requirement and R5).
- **Split direct-call defects D14 and D15:** Recorded `_translate_to_output` (`line 1478`) and `_non_starter_gate` (`line 1407`) as separate `MEDIUM` rows with distinct probes so each row maps 1:1 to a single `file:line` for the T-AUD-679 merge.
- **Excluded intentional behaviours pinned by tests:** Verified `lift_cap` (`test_t_aud_364_ceiling.py`), C3-vs-C6 precedence (`integration_shim.py:1015`), and `_strict_support` (`test_t_aud_590`) against existing tests/comments and excluded them from defects; logged `VL-003` (`base_weight 0.85 > confidence_ceiling 0.80`) under `## Out-of-scope leads` (`T-AUD-776`).

## Pre-existing changes preserved
None (`git status --porcelain` was clean at baseline; no parallel-row files present).

## Rollback
No tracked files were modified. Rollback is removing the untracked files created under `audit/logic_20261213/areas/T-AUD-672.md`, `audit/logic_20261213/probes/T-AUD-672/`, `apps/wired/audit_tasks/progress_notes/T-AUD-672.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-672.md` (and the git-ignored scratch file `C:/4DApp/recheck/scratch/T-AUD-672_red.md`).

## Remaining risks or uncertainties
- **D6 vs D7 reconciliation:** D6 (`EF-005`/`MF-006`/`RM-003` unreachable because `sample_validity == "INVALID"` clears `chemistry_state`) and D7 (`INVALID` gas sample still feeding raw gas PIDs into fault rules like `MF-001`) pull on the same `sample_validity == "INVALID"` boundary; the downstream fix row should decide explicitly whether `SAMPLE_INVALID`-gated rules are retired or explicitly exempted alongside `invalid_input` rules (`II-001`/`II-002`).
- **D12 lower RPM bound:** The exact lower idle RPM cutoff for `_maf_per_litre` (e.g. `>= 400` cranking boundary vs `>= 650` stabilised idle per `OBDLab_KG_Wiki.md:14`) should be confirmed when authoring the fix row; `D12.py` tests `rpm = 0` (engine off), which is unambiguously off warm idle.
