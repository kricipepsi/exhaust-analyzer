# Result

## Status
completed

## Summary
Rechecked the 27 findings of slice C5_C6 (F-C5-1..13, F-C6-1..14) on today's tree (branch
`audit-T-AUD-fixes-20261211`, HEAD 84ba6b6ea495). Each finding has one row in
`repo/audit/recheck_20261213/findings_C5_C6.csv` and one probe in `probes_C5_C6/<finding_id>.py`.

Verdict counts: **FIXED 22, PARTLY 3, STILL_PRESENT 2, OBSOLETE 0** (`check_slice.py C5_C6` prints
`OK slice C5_C6: 27 findings; FIXED 22, PARTLY 3, STILL_PRESENT 2`).

- PARTLY: F-C6-1 (horizon fixed, euro category still EURO_1), F-C6-5 (N47 rejected; D4EA-V and K9K A7 still petrol),
  F-C6-7 (non-NA bypass fixed; 1FA-filed-GERMANY and position-9 `0` still skip the NA check digit).
- STILL_PRESENT: F-C5-6, F-C6-6 (both HIGH, below).

## Still present (HIGH)
- **F-C5-6** `apps/ui/app.py:964` / `:967`: "Confidence Rating" still shows `meta.processing_confidence_rating`.
  Evidence: `python probes_C5_C6/F-C5-6.py` -> `test_f6_confidence_band_vs_score FAIL: of 311: ('Low Certainty', 'HIGH', False) x34 e.g. era1_008:CF-001:1.00; ('Low Certainty', 'HIGH', True) x38`.
  Line unchanged since 8463d217 (2026-07-19 build).
- **F-C6-6** `labs/vinlab/vinlab/overlay/switches.py:27-30`: year >= 2001 and GDI/PORT_INJECTION -> WIDEBAND_AFR.
  Evidence: `python probes_C5_C6/F-C6-6.py` -> `derive_upstream_o2_type(2003, 'PORT_INJECTION', '') = WIDEBAND_AFR; real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 430`.
  T-AUD-215 (b32769da) kept the rule as a "measured default" and changed only the comment.

PARTLY HIGH rows (also feed T-AUD-669): F-C6-1 (`decoder.py:693` EURO_1 default; 418 of 431 2001-2010 decodes are
EURO_1), F-C6-5 (`vds_engine_map.csv:8960` K9K A7 PORT_INJECTION; KNAJE55107K123456 D4EA-V decodes as petrol).

## OBSOLETE
None.

## Seen, not in scope
- `apps/ui/ui_payload.py:986-990` `validate_widgets` requires bank-1 trims only, but `apps/wired/wired/composition.py:373-374`
  requires `shrtft2`/`longft2` when `number_of_banks == 2`. On a 2-bank HIGH decode (JF1GG9LK43G020691, Subaru boxer)
  with bank-2 trims blank, the form passes validation (`issues []`) and the run ends as a red `OBD_INPUT_INCOMPLETE`
  abort ("Enter: shrtft2, longft2, or untick OBDLab"), not a field warning.

## Files changed
- `repo/audit/recheck_20261213/findings_C5_C6.csv` (new, 27 rows)
- `repo/audit/recheck_20261213/probes_C5_C6/F-C5-1.py` .. `F-C5-13.py`, `F-C6-1.py` .. `F-C6-14.py` (new, 27 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-664.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-664.md` (this file)

## Commands executed
- First action / preconditions (status empty, branch, `ERROR findings_C5_C6.csv missing`, `27`, `checked`).
- `python -m pytest -q -p no:cacheprovider -rA audit/scratch/C6` -> 7 failed, 44 passed in 6.98s.
- `python -m pytest -q -p no:cacheprovider -rA audit/scratch/C5` -> 8 failed, 11 passed in 209.11s.
- `python -B audit/recheck_20261213/probes_C5_C6/<id>.py` for all 27 ids (outputs quoted in the csv `evidence` column).
- `git log --format='%h %s'` subject scan for each finding id; `git log -S` for `def validate_widgets`, `running_rough`,
  `_symptom_without_vin`, `_year_to_horizon(model_year)`, `processing_confidence_rating`, `return UpstreamO2Type.WIDEBAND_AFR`.
- `py -m ruff check` and `py -m ruff check --select S` on `probes_C5_C6/` -> All checks passed.
- Verification steps 1 and 2.

## Validation evidence
```
$ timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C5_C6 | tail -3
OK slice C5_C6: 27 findings; FIXED 22, PARTLY 3, STILL_PRESENT 2
```
Previous decisive failure `ERROR findings_C5_C6.csv missing`: absent.
`git status --porcelain`: this row's csv, `probes_C5_C6/`, note and RESULT; the parallel slices' `T-AUD-665.md`,
`T-AUD-666.md`, `probes_D1/`; and `T-AUD-680.md`, `audit/ACCURACY_BASELINE_20261213.md`, `audit/accuracy_20261213/`
(another row's files, absent at First action, not in the T-AUD-661..668 list). All others left alone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK slice C5_C6: 27 findings; FIXED 22, PARTLY 3, STILL_PRESENT 2` |
| 2 | MET | Verdict counts in Summary; `## Still present (HIGH)` lists F-C5-6 and F-C6-6 with evidence; `## OBSOLETE`: none |

## Decisions the task did not specify
- Per-finding probes re-run the October probe functions by name (R4) and add a direct check where the October probe no
  longer exercises the finding on today's code. Each such case is named in the probe docstring and the csv `note`
  (F-C5-3, -7, -8, -10, -11; F-C6-4, -11).
- F-C5-6: STILL_PRESENT rather than PARTLY. The label defect reproduces; only one example (abstained -> High Assurance)
  has 0 corpus cases today.
- F-C6-10: FIXED, because the report's `expected` allows "or the docs stop claiming it". Path B still has 0 rows (noted).
- F-C6-11: the 8 remaining "18 pairs" lines are ADR history (ADR-0003, superseded); counted as not a defect.
- `fix_commit` for STILL_PRESENT rows records `none:` plus the `git log -S` command and its result.
- When several commits fixed one finding, `fix_commit` holds the main commit and `note` names the others.

## Pre-existing changes preserved
The tree was clean at First action. The parallel and other-row files listed under Validation evidence were not touched.

## Rollback
No commit (the task says Cowork commits at review). To undo: delete `audit/recheck_20261213/findings_C5_C6.csv`,
`audit/recheck_20261213/probes_C5_C6/`, the note and this RESULT (all untracked).

## Remaining risks or uncertainties
- The C5 widget helper `c5_lib.base_widgets()` is the October copy of the app's widget dict. The run-level probes rely on
  it; F-C5-1, -2, -11 also drive the real app with AppTest, which agrees.
- F-C5-3's new probe rests on one real VIN (JF1GG9LK43G020691). It is the only HIGH + WIDEBAND_AFR decode in the first
  scan of the real-VIN list.
- The October C5/C6 scratch probes are stale for 7 findings (see Decisions); T-AUD-669 should not read their colour as the
  verdict.

Branch: `git -C repo branch --show-current` -> `audit-T-AUD-fixes-20261211`. This row made no commit.
`git -C repo log --oneline 84ba6b6e..HEAD` lists 11 commits made by Cowork during this session (shared branch), none by
this row: d372a6b8, 1b742b4d (T-AUD-662), ba1adfd3, 136abec0 (T-AUD-661), 105d3318 (T-AUD-680 authored), 70383551,
d0cab88e (T-AUD-663), 85599e71, 40c553de (T-AUD-683), 84b972f5, cd499015 (T-AUD-684).
`git diff --stat 84ba6b6e..HEAD -- apps/ui apps/wired/wired labs/vinlab labs/symptomlab labs/comlab/comlab audit/scratch/C5 audit/scratch/C6 audit/FINDINGS.md`
is empty, so the probes' evidence (run on 84ba6b6e) holds on HEAD d372a6b8. `RESULT_T-AUD-680.md` also appeared
(another row; left alone).
