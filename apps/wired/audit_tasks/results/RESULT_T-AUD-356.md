# Result

## Status
completed

## Summary
Read-only survey `apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md` answers Q1-Q6 of R1 with
`path:line` quotes and command outputs. Findings:
- The cylinder count already reaches the shim (`metadata["cylinder_count"]`, `lab_pipeline_aggregator.py:554`).
- An unknown count (decoder `0`) arrives as a fabricated `4` (`composition.py:437`), so the shim cannot see
  "unknown" today.
- The proposed gate is `(o2 − 0.5) × n < 21.0`, anchored on S040 `:262-263`, as derived pid `o2_rise_x_cylinders`
  beside `_maf_per_litre`. It abstains on an unknown count, which needs a new optional decoded-count metadata field
  (the T-AUD-393 pattern).
- At n = 6 the gate equals today's `< 4.0`, so CSV-120 (6-cyl, o2 3.5) keeps its pass. Three 3/4-cylinder misfire
  cases newly pass the O2 leg, but each carries a P030x DTC, which blocks MW-007.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-356.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-356.md` (CREATE)

## Commands executed
- First action and Preconditions (verbatim from the task): clean tree, branch `audit-T-AUD-356`, P0-P2 lines, `checked`.
- `git grep` for `cylinder_count`, `"pid": "o2"`, `MW-007\|cylinder_count` in tests, CK0484/CK0488/CK0514/CK0528.
- `python -I C:/4DApp/recheck/T-AUD-356/q3.py labs/comlab/registry/rules` (o2 rule rows).
- `PYTHONDONTWRITEBYTECODE=1 python -I C:/4DApp/recheck/T-AUD-356/q4.py apps/wired/v7/data/cases_petrol_v7.csv`,
  plus `q4b.py` and `q4c.py` (corpus decode, DTC/HC legs, unknown-count cases).
- `python -I -c` threshold arithmetic for n = 3, 4, 6, 8.
- Verification steps 1-2.

## Validation evidence
```
$ grep -n "^## Q[1-6]" apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md
11:## Q1 Source and unknown
61:## Q2 Path to the rule
84:## Q3 Consumers
114:## Q4 Corpus
169:## Q5 Design
228:## Q6 Tests and register
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-356.md
?? apps/wired/audit_tasks/surveys/T-AUD-356_mw007_o2_cylinders.md
```
(Run before this RESULT was written; after it, the third line is `?? apps/wired/audit_tasks/results/RESULT_T-AUD-356.md`.)
Previous decisive failure (no survey file, step 1 empty) is absent.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints six headings `## Q1`-`## Q6` (above) |
| 2 | MET | each section cites `path:line` with a quote or gives a command and output (e.g. Q1 `models.py:194`, Q2 `integration_shim.py:489`, Q3 q3.py output, Q4 q4.py output, Q5 `S040.md:262-263`, Q6 `test_mechanical_wear_rules.py:255-265`) |
| 3 | MET | step 2 lists only the three write-scope paths, uncommitted |

## Decisions the task did not specify
- Formula form: `0.5 + 21/n` (S040's arithmetic verbatim) written as `(o2 − 0.5) × n < 21.0`. I rejected `24/n`
  because it scales the baseline with n. Derived pid name `o2_rise_x_cylinders` is my choice.
- A heuristic cylinder count (no flag in `VinDNA`) is treated as known. It affects 19 corpus cases, all 3-cylinder
  `smart`. Cowork should confirm.
- S066's "V8" and "4-cyl about 5 %" are not in the verbatim excerpt (`S066.md:7`); I cite them through
  `verdicts.csv:465` and use them only as a cross-check (soft finding, recorded in the note).
- Left the three files uncommitted. The task allows either, and prior read-only rows were committed by Cowork.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
Delete the three untracked files (nothing committed, no tracked file changed).

## Remaining risks or uncertainties
- OPEN: how the v7 runner routes the 8 `YearOutOfScopeError` cases when the fallback DNA (confidence `NONE`) should
  hit ERR-ABORT-004. The settling command is in Q4. None of the 8 is a misfire or wear case.
- The ruling's numbers are pre-catalyst. S040's post-catalyst O2 was 0.44 % (`S040.md:68-69`). Whether corpus
  `gas_o2` is pre- or post-cat is not stated in the corpus; the gate inherits that uncertainty unchanged from today.
- "MW-007 does not newly fire on any corpus case" is by reading the DTC leg, not by a suite run; the build's suite
  settles it.
- CSV-120's `expected_fault_code` is `MF-001`, yet it is MW-007's `passes_cases`. I only observed this; it is
  outside scope.

Branch and log (no commit made):
```
$ git -C repo branch --show-current
audit-T-AUD-356
$ git -C repo log --oneline a0369f3c..HEAD
(empty)
```
