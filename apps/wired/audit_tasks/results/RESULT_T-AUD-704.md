# Result

## Status
completed

## Summary
Narrowed `labs/vinlab/vinlab/overlay/switches.py::derive_upstream_o2_type` so MY 2001–2010 `PORT_INJECTION` petrol cars without an explicit `o2_type` hint fall through to `UpstreamO2Type.NARROWBAND` (while `GDI` from 2001, `PORT_INJECTION` from 2011, and explicit `WB`/`NB` hints remain unchanged). Added the five R2 unit tests (`test_t_aud_704_pfi_o2_default.py`), confirmed the red gate on `BASE` (`0dc72776`), applied the R3(a)–(c) re-pins (recorded as soft `SCOPE` findings in `T-AUD-704.blocker.json`), and verified all gates green.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-19T18:53:25Z | 2026-12-19T18:58:18Z | 4.9 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/vinlab/vinlab/overlay/switches.py` (modified: R1)
- `labs/vinlab/tests/unit/test_t_aud_704_pfi_o2_default.py` (created: R2)
- `labs/vinlab/tests/unit/test_switches.py` (modified: R3(a))
- `labs/vinlab/tests/unit/test_decoder.py` (modified: R3(b))
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1357K0F17697151.json` (modified: R3(c))
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1BB0FCF23935016.json` (modified: R3(c))
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1CB05CF25935016.json` (modified: R3(c))
- `apps/wired/audit_tasks/progress_notes/T-AUD-704.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-704.blocker.json` (created: soft SCOPE findings for R3(a)–(c))
- `apps/wired/audit_tasks/results/RESULT_T-AUD-704.md` (created)

## Commands executed
- Baseline & after-state `audit/recheck_20261213/probes_C5_C6/F-C6-6.py`
- Red-gate `pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_704_pfi_o2_default.py` on `BASE` (`0dc72776`)
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on touched `.py` files
- Baseline & after-state pytest suites: `labs/vinlab`, `labs/obdlab`, `labs/gaslab`, and `harness/tests` (fast)
- `git restore harness/harness_tasks/progress_notes/T-TH-1_boundary_report.md harness/harness_tasks/progress_notes/T-TH-2_overlap_report.md`
- `validate_blocker_record.py` on `apps/wired/audit_tasks/progress_notes/T-AUD-704.blocker.json`
- `git status --porcelain`

## Validation evidence
- **Red gate on `BASE` (`0dc72776`):** `2 failed, 3 passed in 0.35s` (`test_pfi_2005_no_hint_defaults_to_narrowband` and `test_pfi_2010_no_hint_defaults_to_narrowband` returned `WIDEBAND_AFR` instead of `NARROWBAND`; all three PIN tests passed).
- **Inner loop:** `py_compile` exit 0; `ruff check` All checks passed; `ruff check --select S` All checks passed; `pyright` 0 errors, 0 warnings.
- **Step 1 (`F-C6-6.py`):** Base `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 430` -> After `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 11`.
- **Step 2 (`labs/vinlab`):** Base `452 passed, 8 skipped in 11.73s` -> After `457 passed, 8 skipped in 13.21s`.
- **Step 3 (`labs/obdlab`):** Base `675 passed in 2.16s` -> After `675 passed in 2.39s`.
- **Step 4 (`labs/gaslab`):** Base `672 passed, 1 skipped, 5 deselected in 36.76s` -> After `672 passed, 1 skipped, 5 deselected in 35.51s`.
- **Step 5 (`harness/tests` fast):** Base `60 passed, 1 skipped, 2 deselected in 89.21s (0:01:29)` -> After `60 passed, 1 skipped, 2 deselected in 91.24s (0:01:31)`.
- **Step 6 (`git status --porcelain`):** Only authorized write-scope files (uncommitted per lane rules; Cowork commits on promotion).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | All Verification steps 1–6 print their expected after-state (Step 1: `431; WIDEBAND_AFR: 11`; Step 2: `457 passed, 8 skipped`; Step 3: `675 passed`; Step 4: `672 passed, 1 skipped, 5 deselected`; Step 5: `60 passed, 1 skipped, 2 deselected`; Step 6: write-scope only). |
| 2 | MET | Decisive NEW tests `(a)` and `(b)` failed on `BASE` (`0dc72776`) returning `WIDEBAND_AFR` instead of `NARROWBAND`, while PIN cases `(c)`–`(e)` passed (`2 failed, 3 passed in 0.35s`); after R1 all 5 pass (`5 passed in 0.33s`). |
| 3 | MET | Only paths in `### Files to touch ###` plus `T-AUD-704.blocker.json` (authorized by header for R3 soft SCOPE findings) were modified/created; no commits run per lane rules (Cowork commits on promotion). |

## Decisions the task did not specify
- The task file contained a duplicated mid-file block (lines 68–114) whose repeated R3 omitted `test_renault_2002_petrol` and the three golden JSON fixtures; followed the complete R3(a)–(c) (lines 59–68) matching `### Files to touch ###`.
- Renamed `test_post_2001_injected_petrol_defaults_to_wideband` to `test_post_2001_injected_petrol_defaults_to_narrowband` per R3(a).

## Pre-existing changes preserved
None (worktree started clean at `0dc72776`). Rewritten harness reports `T-TH-1_boundary_report.md` and `T-TH-2_overlap_report.md` were restored via `git restore`.

## Rollback
`git restore labs/vinlab/vinlab/overlay/switches.py labs/vinlab/tests/unit/test_switches.py labs/vinlab/tests/unit/test_decoder.py labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1357K0F17697151.json labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1BB0FCF23935016.json labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1CB05CF25935016.json` and remove the newly created test, progress note, blocker JSON, and result files.

## Remaining risks or uncertainties
None.
