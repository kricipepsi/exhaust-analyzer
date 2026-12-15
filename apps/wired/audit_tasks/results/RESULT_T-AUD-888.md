# Result

## Status
completed

## Summary
`FaultAtlasRouter.route()` now multiplies the symptom-prior weight by the `load_state` modifier from
`config/symptom_prior.yaml` (`mappings.<symptom>.modifiers`), then caps it at `max_symptom_prior_weight` (wiki 10
§RULE_SYMPTOM_PRIOR, T-COMV2-CTXMOD-1). An absent or unmapped `load_state` keeps the unmodified weight. The unread
`_load_taxonomy_backbone` loader, its `__init__` call and `_DEFAULT_TAXONOMY_PATH` are removed (no reader). The two
config-load success logs drop from `warning` to `info`; the missing or bad-file warnings stay. Probe D15 goes from
`REPRO` to `NOREPRO` (0.85 vs 0.90).

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 28666d97..HEAD
5cf93421 fix(T-AUD-888): symptom-prior boost applies load_state modifier under max_symptom_prior_weight (T-AUD-671 D15)
cff818e7 test(T-AUD-871): R3 re-pin ... (parallel row T-AUD-871, not this row)
9c854b70 fix(T-AUD-871): ... (parallel row T-AUD-871, not this row)
```
Commit 2 (this note and RESULT) follows 5cf93421 on the same branch.

## Files changed
- `repo/labs/comlab/comlab/core/fault_atlas_router.py` (MODIFY, R1): +9 / -39.
- `repo/labs/comlab/tests/test_t_aud_671_d15.py` (CREATE, R2): 1 decisive test, 2 guards.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-888.md` (CREATE).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-888.md` (CREATE).
- No R3 re-pin: no existing test failed.

## Commands executed
- First action, Preconditions, Verification steps 1-3 on BASE `28666d97` and after the fix (from `C:/4DApp/repo`).
- `pytest -p no:cacheprovider -q tests/test_t_aud_671_d15.py` (from `labs/comlab`) on BASE, fix and two mutants.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files.
- Deployed-layout import sanity; `audit/tools/isolation.py`.

## Validation evidence
- Step 1: base `REPRO D15 score_idle=0.85 == score_accel=0.85 ...`; after `NOREPRO D15 score_idle=0.85, score_accel=0.90, unused_attrs=False`.
- Step 2: base `1273 passed, 5 skipped`; after `1278 passed, 5 skipped in 17.71s` = 1273 + 3 new + 2 from parallel
  row T-AUD-871 (commits 9c854b70, cff818e7). No `failed`, no `error`. The previous decisive failure (REPRO) is absent.
- Step 3: no line for this row's files after its commits. Parallel-row lines left alone: `apps/ui/app.py`,
  `labs/gaslab/gaslab/rule_engine.py`, `apps/ui/tests/test_t_aud_780_d4.py`, `labs/gaslab/tests/test_t_aud_673_d17.py`,
  `apps/wired/audit_tasks/progress_notes/T-AUD-871.md`, `T-AUD-871.blocker.json`, `T-AUD-884.md`,
  `T-AUD-884.blocker.json`, `T-AUD-890.md`.
- Red gate on BASE: `E assert 0.09999999999999998 == 0.15000000000000002 ± 1.5e-07` in
  `test_load_state_modifier_changes_boost_under_cap` (`1 failed, 2 passed`).
- Mutants: R1 reverted -> the decisive test fails; cap line removed -> `test_modified_boost_is_capped` fails.
- ruff: All checks passed. ruff S: router clean, test file S101 only (pytest `assert`). pyright: 0 errors.
  Import sanity: ok. isolation: `violations: 0`.
- `bash audit/tools/baseline.sh`: NOT RUN (the task's Verification does not name it; the comlab suite, the only suite
  that covers the touched file, ran in full).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 above print the after-state each names. |
| 2 | MET | Decisive test fails on BASE with the modifier-unread line above; guards pass on BASE. |
| 3 | MET | `git show --stat 5cf93421`: only `fault_atlas_router.py` and `test_t_aud_671_d15.py`; commit 2 only the note and RESULT. |

## Decisions the task did not specify
- The cap applies to the modified boost (`min(prior_weight x modifier, max_symptom_prior_weight)`), not to the final
  score. Reason: R2 says "prior boosts, each at or under `max_symptom_prior_weight`", and the probe expects 0.85/0.90.
- Absent, `None` or unmapped `load_state`, or a mapping with no `modifiers`: unmodified `prior_weight`. Reason: no
  number in code, and no fabricated context.
- `_DEFAULT_TAXONOMY_PATH` was removed with the loader: its only reader was the loader.
- The `route()` decision logs (`symptom_prior v2: ...`) stay `warning`: they are not config-load logs.
- Verification step 2 ran with `timeout 290` in place of `600` (5-minute command limit); the suite takes about 20 s.

## Pre-existing changes preserved
Parallel-row files listed under Step 3 were not staged or edited. Commits were made by pathspec.

## Rollback
`git -C repo revert 5cf93421` (and the note/RESULT commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Pre-existing `0.65` defaults in `__init__` and `raw.get("max_symptom_prior_weight", 0.65)` remain (out of this
  row's scope).
- Claim registers and wiki audit CSVs that cite `_taxonomy_backbone` or the D15 defect need Cowork's resync (out of scope).
