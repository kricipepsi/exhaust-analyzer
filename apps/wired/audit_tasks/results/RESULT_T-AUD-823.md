# Result

## Status
completed

## Summary
`FaultAtlasRouter.apply_catalyst_damage_override()` now returns the analytics unchanged when `request.has_catalyst` is
false (wiki 02: `has_catalyst` is the catalyst-damage override gate). A de-catted car with a flashing MIL and P0301 no
longer gets a forced `CRITICAL_IMMEDIATE_STOP`. Probe D10 changed from REPRO to NOREPRO.

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py`: a 3-line guard at the top of `apply_catalyst_damage_override` (commit 1).
- `labs/comlab/tests/unit/test_t_aud_671_d10_override_no_cat.py`: NEW, 2 tests (commit 1).
- `apps/wired/audit_tasks/progress_notes/T-AUD-823.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-823.blocker.json`
  (soft-only, header-authorised), `apps/wired/audit_tasks/results/RESULT_T-AUD-823.md` (commit 2).

## Commands executed
- First action, Preconditions, Verification steps 1-3 on BASE and after (exact commands from the task).
- `pytest -q tests/unit/test_t_aud_671_d10_override_no_cat.py` on BASE (red gate).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
- `cd apps/wired && pytest -q -p no:cacheprovider`; deployed-layout import; `audit/tools/isolation.py`.
- `validate_blocker_record.py` on the blocker record → `OK`.

## Validation evidence
- Step 1: base `REPRO D10 de_cat=True+mil_flashing+P0301 severity='CRITICAL_IMMEDIATE_STOP' vs non-override severity when has_catalyst=False`; after `NOREPRO D10 de_cat=True severity='WARNING_DEGRADED_PERFORMANCE'`. The previous decisive failure (REPRO) is gone.
- Step 2: base `1170 passed, 5 skipped`; after `1172 passed, 5 skipped in 15.75s`, no failed or error.
- Step 3: after commit 1, no line for this row's code files. Parallel-row lines present and left alone:
  `apps/wired/audit_tasks/progress_notes/T-AUD-819.blocker.json`, `apps/wired/audit_tasks/progress_notes/T-AUD-819.md`,
  `apps/wired/audit_tasks/results/RESULT_T-AUD-819.md`.
- Red gate on BASE: `E AssertionError: assert 'CRITICAL_IMMEDIATE_STOP' == 'WARNING_DEGRADED_PERFORMANCE'` (test (a)); test (b) passed.
- pyright `0 errors`; ruff clean; S101 ×2 (test asserts, same as sibling D9 test); wired `284 passed`; import ok; isolation `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-states above |
| 2 | MET | Test (a) fails on BASE with the line above (the guard-dropped mutant is the BASE function); test (b) is the passing control by design |
| 3 | MET (soft finding 2) | `git show --stat 4d78f548` lists only the 2 code paths; `git diff 0963452f --stat -- <this row's 5 paths>` lists only them; whole-branch `git diff $BASE --stat` also shows parallel rows' commits (T-AUD-810 `15b5acbc`, `d415eab9`, `fb43c37c`, T-AUD-817 `41e67317`, `f427f546`, T-AUD-809 `f0e691c2`) |

## Decisions the task did not specify
- The base count is 1170, not 1150 (soft finding 1). I used the measured value.
- Criterion 3 under parallel commits (soft finding 2): I proved scope per commit and per path.
- The test reuses `_make_request` from `tests.unit.test_fault_atlas_router` (an existing pattern) and sets `has_catalyst`
  by `model_copy`.
- I committed the soft-only `T-AUD-823.blocker.json` in commit 2 with the note. The header authorises the write.

## Pre-existing changes preserved
Parallel-row files (T-AUD-819 note, blocker record and RESULT) are untouched and unstaged.

## Rollback
`git revert <commit 2> 4d78f548` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The stage D wiring is T-AUD-824 (out of scope).
- The claim registers and wiki CSVs are for Cowork to resync.

## Branch and log
See the appended lines below.

`git -C repo branch --show-current`:
```
audit-T-AUD-fixes-20261211
```
`git -C repo log --oneline 0963452f..HEAD` (before commit 2, the docs commit for this note and RESULT; the commits that are not 4d78f548 belong to parallel rows and Cowork):
```
f0e691c2 audit: T-AUD-809 precheck: probe base text after 803 (VVT_FAILURE now DTC-gated -> UNCLASSIFIED)
4d78f548 fix(T-AUD-823): catalyst-damage override changes nothing when has_catalyst is false (T-AUD-671 D10)
fb43c37c ledger: T-AUD-810 accepted (score 4; Codex REDESIGN overruled: variable O2/lambda bands, guard tests)
d415eab9 docs(T-AUD-810): progress note, blocker records and result
f427f546 ledger: T-AUD-817 accepted (score 4; B68 correction; probe NOREPRO, registry 733)
41e67317 docs(T-AUD-817): progress note and RESULT
15b5acbc fix(T-AUD-810): Rule 7.6 lambda precondition removes only CATALYST_NOT_LIGHTING_OFF; OVERWHELMED kept when 2500 RPM reading meets its vector (T-AUD-673 D8)
```
