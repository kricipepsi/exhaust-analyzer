# Result

## Status
completed

## Summary
Raised `VL-003`'s `confidence_ceiling` in `labs/comlab/registry/rules/vacuum_leak.json` from `0.8` to `0.9` (R1) so it exceeds `VL-003`'s own `base_weight` (0.85) and `VL-001`'s `confidence_ceiling` (0.85), allowing `VL-003` to lead `VL-001` on its full lean evidence reading (`MAP 60`, `LTFT 25`, `STFT 20`, `LEAN_MIXTURE`). Added `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py` with 2 tests covering the lean reading comparison and the `confidence_ceiling >= base_weight` invariant across `vacuum_leak.json` (R2). No existing tests failed, so no R3 re-pins were needed.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-16T22:26:44Z | 2026-12-16T22:28:28Z | 1.7 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/vacuum_leak.json` (MODIFY: `VL-003` `"confidence_ceiling": 0.8` -> `0.9`, +1/-1 line)
- `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py` (CREATE: 2 tests per R2)
- `apps/wired/audit_tasks/progress_notes/T-AUD-872.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-872.md` (CREATE)

## Commands executed
- First action (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`) and Preconditions check.
- `PYTHONPATH` import verification (`registry.__file__` inside worktree `C:\4DApp\.agy\T-AUD-872\labs\comlab\registry\__init__.py`).
- Probe `audit/logic_20261213/probes/T-AUD-776/D8.py` on BASE and after R1.
- Full registry suite (`pytest -p no:cacheprovider -q`) on BASE and after R1/R2, followed by `git restore labs/comlab/registry/docs/case_library.html`.
- Red gate on BASE: `pytest -p no:cacheprovider -q tests/test_t_aud_872_vl003_ceiling.py`.
- Inner loop on `test_t_aud_872_vl003_ceiling.py`: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Final `### Verification ###` steps (registry suite, `git restore labs/comlab/registry/docs/case_library.html`, `git status --porcelain`).

## Validation evidence
- Verification Step 1 (registry suite):
  - BASE: `774 passed, 5 skipped in 4.36s`
  - After: `776 passed, 5 skipped in 3.28s` (BASE 774 + 2 NEW tests, 0 failed, 0 errors).
- Verification Step 2: `git restore labs/comlab/registry/docs/case_library.html` (no output; restores CRLF rewrite by `test_render_case_library.py`).
- Verification Step 3: `git status --porcelain` shows only the 4 write-scope paths above (uncommitted per worktree lane rules; Cowork commits on promotion).
- Red gate / Mutant (BASE = exact revert of R1): `2 failed in 0.43s`:
  - `test_vl003_leads_vl001_on_probe_lean_reading`: `AssertionError: Expected VL-003 (0.8) > VL-001 (0.85) on probe lean reading`
  - `test_every_vacuum_leak_rule_ceiling_at_least_base_weight`: `AssertionError: VL-003: confidence_ceiling 0.8 < base_weight 0.85`
  - After R1: `2 passed in 0.34s` (previous decisive failures absent).
- Probe `audit/logic_20261213/probes/T-AUD-776/D8.py`:
  - BASE: `REPRO D8 lean MAP 60 trims 25/20 -> VL-001 0.85 > VL-003 0.8; RICH_MIXTURE MAP 60 -> VL-003 0.8 vs VL-003 leads only with its LEAN_MIXTURE row (description: large-bore leak with LEAN_MIXTURE)` (exit 0)
  - After: `NOREPRO D8` (exit 1; `D8.py:32` requires `vl1 > vl3 and vl3_rich is not None`, so once `vl3 = 0.9 > vl1 = 0.85`, the probe prints `NOREPRO D8` even though the `RICH_MIXTURE` part remains for T-AUD-998).
- Static checks on `test_t_aud_872_vl003_ceiling.py`: `py_compile` exit 0, `ruff check` `All checks passed!`, `ruff check --select S` 5 x `S101` (`assert` in pytest) only, `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification Step 1 `776 passed, 5 skipped` (base `774 passed, 5 skipped` + 2 NEW tests), Step 2 restores `case_library.html` with no output, Step 3 `git status --porcelain` shows only the 4 write-scope paths (worktree lane does not commit). |
| 2 | MET | Red gate on BASE `0541d451` failed both tests for the exact R1 reason (`Expected VL-003 (0.8) > VL-001 (0.85)` and `VL-003: confidence_ceiling 0.8 < base_weight 0.85`); recorded in `T-AUD-872.md`. |
| 3 | MET | Only paths in `### Files to touch ###` were modified/created (`vacuum_leak.json`, `test_t_aud_872_vl003_ceiling.py`, `T-AUD-872.md`, `RESULT_T-AUD-872.md`); no R3 re-pins required. |

## Decisions the task did not specify
- `T-AUD-872.go.txt` lane rules applied: used `git restore` instead of `git checkout --`, skipped `git commit` and the git branch/log paste in this RESULT.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
`git restore labs/comlab/registry/rules/vacuum_leak.json` and remove `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-872.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-872.md` (or discard the worktree changes prior to promotion).

## Remaining risks or uncertainties
- `VL-003`'s `map_kpa gt 50` gate and firing on `RICH_MIXTURE` remain intentionally unchanged per R1 (tracked under T-AUD-998).
- Serial dependency: T-AUD-869 (schema validator rejecting `base_weight > confidence_ceiling`) can now run after this row is promoted.

## Cowork review note (2026-12-17)
- Second review (Opus 5.5, lane): APPROVE, recheck/reviews/T-AUD-872_review.md. comlab 1295 passed, 5 skipped.
- Probe T-AUD-776/D8 prints `NOREPRO D8` after this fix (its REPRO needs the lean AND the rich defect); the rich-side defect stays open in T-AUD-998, which measures from VL-003 0.85 on the rich reading.
