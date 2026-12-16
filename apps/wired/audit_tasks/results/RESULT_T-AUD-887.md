# Result

## Status
completed

## Summary
The `cold_start_mode` routing notice no longer claims a down-weight that no code applies (T-AUD-671 D14). It now reads
exactly "Cold-start symptom noted — the diagnosis is for a warm engine at idle; no rule was re-weighted." The
`LabRoutingDirective` class docstring no longer names `fault_atlas_router` as a reader of `cold_start_mode`; it says the
flag is read only by the UI routing notice. New regression test `apps/ui/tests/test_t_aud_671_d14.py`. Probe D14 now
prints `NOREPRO D14 read_in_routing=False`.

## Files changed
- `apps/ui/ui_payload.py` (`ROUTING_NOTICES` `cold_start_mode` text, 1 line), commit `8c228815`
- `labs/comlab/comlab/schemas/vocabulary.py` (`LabRoutingDirective` consumer line, `:603-604`), commit `8c228815`
- `apps/ui/tests/test_t_aud_671_d14.py` (NEW, 2 tests), commit `8c228815`
- `apps/ui/tests/test_t_aud_10d_result_panels.py` (R3 re-pin of `test_routing_notices_follow_the_flags`, 1 line),
  commit `23293e05`
- `apps/wired/audit_tasks/progress_notes/T-AUD-887.md`, this RESULT (commit 2 of the Deliverables)

## Commands executed
- First action, Preconditions, Verification steps 1-4 (on BASE `0ac512b8`, and after), as written in the task, except
  that the suites ran with `timeout 280` in place of `600` (5-minute contract cap).
- `pytest -p no:cacheprovider -q tests/test_t_aud_671_d14.py` from `apps/ui` (red run on BASE; mutant run).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 4 `.py` files.
- `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"` → `import ok`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe | `REPRO D14 cold_start_mode=True UI claims warm-only rules down-weighted, ...` | `NOREPRO D14 read_in_routing=False` |
| 2 apps/ui | `167 passed` | `169 passed` (no failed, no error) |
| 3 labs/comlab | `1278 passed, 5 skipped` | `1280 passed, 5 skipped`; `1278 passed, 5 skipped` with T-AUD-897's new `tests/test_t_aud_774_d4.py` ignored |
| 4 git status | parallel-row lines only | no line for this row's files after commit 2; parallel-row lines only |

Previous decisive failure absent: the probe no longer prints `REPRO`, and the notice has no "down-weighted" text.
Red run on BASE: `E AssertionError: assert 'down-weighted' not in 'Cold-start ...wn-weighted.'` (1 failed, 1 passed).
Mutant (R1 reverted): same decisive failure. Lint: ruff clean; ruff S clean on production files (S101 in tests only);
pyright `0 errors, 0 warnings, 0 informations`.

Base counts differ from authoring (165 → 167 UI, 1273 → 1278 comlab) because parallel rows have committed tests. One
transient step-3 run printed `1 failed, 1279 passed` while T-AUD-897 was mid-edit on `delta_engine.py`. The rerun after
its commit `1299e7e9` had no failure.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 after-state above |
| 2 | MET | red-run failure line above, recorded in the note |
| 3 | MET | `git show --stat 8c228815 23293e05`: only the 4 code/test paths in Files to touch (23293e05 is the R3 re-pin); commit 2 holds the note and this RESULT |

## Decisions the task did not specify
- R1 names "the `RoutingDirective` docstring"; the class is `LabRoutingDirective` (`vocabulary.py:598`). I edited its
  consumer line. Kept `fault_atlas_router (suppress_mode06_ui)` because R1 removes only `cold_start_mode` from it.
- Consumer line wording: "cold_start_mode is read only by the UI routing notice (apps/ui/ui_payload.py
  ROUTING_NOTICES)."
- Guard test `test_no_notice_without_cold_start` added beside the decisive case (passes on BASE, as criterion 2 allows).
- R3 soft SCOPE finding recorded in the note and here; I wrote no blocker JSON, because there was no hand-back.

## Pre-existing changes preserved
Parallel-row files left alone: `apps/wired/wired/composition.py` (M), `apps/wired/audit_tasks/progress_notes/T-AUD-894.md`
(??), `apps/wired/tests/test_t_aud_676_d3.py` (??); earlier `labs/gaslab/tests/unit/test_rule_engine.py`,
`labs/comlab/comlab/analytics/delta_engine.py`, `labs/comlab/tests/test_t_aud_774_d4.py` and the T-AUD-884/890/897/905
notes, since committed by their rows.

## Rollback
`git -C repo revert <commit-2> 23293e05 8c228815` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The `cold_start_mode` attribute docstring (`vocabulary.py:620-621`) still says "fault_atlas_router activates
  cold-start hypothesis branch". R1 authorised the consumer line only, so it now contradicts the class docstring.
  This needs a follow-up row.
- `audit/tools/baseline.sh`: NOT RUN (not in this task's Verification).

## Branch and log
`git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 0ac512b8..HEAD` (before commit 2; the shared branch also holds parallel rows' commits):
```
23293e05 test(T-AUD-887): re-pin test_routing_notices_follow_the_flags in test_t_aud_10d_result_panels.py to the corrected D14 notice
8c228815 fix(T-AUD-887): cold-start notice claims no down-weight (T-AUD-671 D14)
274e93d6 docs(T-AUD-897): progress note and RESULT
1299e7e9 fix(T-AUD-897): delta engine labels an untrusted pair SINGLE_POINT (T-AUD-774 D4)
ec25aaf0 test(T-AUD-890): R3 re-pin test_rule_engine::test_coc_lambda_clamped_to_sane_floor_ceiling (inverted window keeps generic, T-AUD-673 D17); applied by Cowork, guard scope defect
467ad794 docs(T-AUD-905): progress note and RESULT
4b135685 fix(T-AUD-905): SF-004 description claims MAF over-report only; low edge is LC-003's (T-AUD-776 D13)
63ffb178 docs(T-AUD-884): progress note, blocker record and RESULT
23d845d3 docs(T-AUD-890): progress note, blocker record and RESULT
```
This row's commits: `8c228815`, `23293e05`, and the docs commit that adds this file.
