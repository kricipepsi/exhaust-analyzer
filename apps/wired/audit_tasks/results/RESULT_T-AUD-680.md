# Result

## Status
completed

## Summary
New stdlib script `audit/accuracy_20261213/accuracy_baseline.py` with two modes. `build` runs
`apps/wired/v7/run_suite.py` (35 s) and writes `audit/ACCURACY_BASELINE_20261213.md` from the newest run. `check`
recomputes the totals and every table cell from the run the report names, and also checks the per-family sums
against the `results.json` totals. The report is built from run `20261213_193414` with tip `d372a6b8` in its header.
It also checks OK against Cowork's pinned run `20261213_192642`, so the tables are deterministic. All pinned values
reproduce: P0 275/127, P1 55, P2 12, P3 314/0, P4 misfire 69/61 and ecu_fault 31/16.

Per-family table (from the report):

| family | cases | all-dims PASS | family PASS | family FAIL | fault_code FAIL |
|---|---|---|---|---|---|
| misfire | 69 | 41 | 61 | 8 | 13 |
| lean_condition | 42 | 26 | 34 | 8 | 11 |
| rich_mixture | 34 | 21 | 31 | 3 | 4 |
| ecu_fault | 31 | 3 | 16 | 15 | 21 |
| catalyst_failure | 23 | 11 | 20 | 3 | 7 |
| sensor_fault | 23 | 0 | 15 | 8 | 15 |
| no_fault | 19 | 17 | 19 | 0 | 0 |
| cam_timing | 10 | 5 | 7 | 3 | 5 |
| exhaust_leak | 10 | 0 | 9 | 1 | 1 |
| non_starter | 6 | 3 | 5 | 1 | 1 |
| mechanical_wear | 5 | 0 | 0 | 5 | 5 |
| ignition_fault | 3 | 0 | 3 | 0 | 0 |
| total | 275 | 127 | 220 | 55 | 83 |

The five largest off-diagonal confusion cells (expected -> named). Six cells tie at 2 for fifth place, so all of them
are listed:

| rank | expected | named | cases |
|---|---|---|---|
| 1 | ecu_fault | rich_mixture | 11 |
| 2 | lean_condition | catalyst_failure | 5 |
| 2 | misfire | catalyst_failure | 5 |
| 4 | sensor_fault | rich_mixture | 4 |
| 5 (tie) | cam_timing | misfire | 2 |
| 5 (tie) | ecu_fault | catalyst_failure | 2 |
| 5 (tie) | lean_condition | sensor_fault | 2 |
| 5 (tie) | rich_mixture | misfire | 2 |
| 5 (tie) | sensor_fault | catalyst_failure | 2 |
| 5 (tie) | mechanical_wear | catalyst_failure | 2 |

`catalyst_failure` is the most common wrong name (18 of the 55 family FAILs). `mechanical_wear` is never named
(0/5).

## Files changed
- `repo/audit/accuracy_20261213/accuracy_baseline.py` (new, 294 lines)
- `repo/audit/ACCURACY_BASELINE_20261213.md` (new, 114 lines, UTF-8, LF)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-680.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-680.md` (new)

Not committed (the task's Routing says Cowork commits at review).

## Commands executed
- First action and Preconditions as written: no tracked change, `audit-T-AUD-fixes-20261211`, `absent`, `checked`.
- Independent derivation of P0..P3 on `runs/20261213_192642/results.json` (venv python one-liner).
- Red: `$PY -I -B audit/accuracy_20261213/accuracy_baseline.py check` before build -> `ERROR report missing`, exit 1.
- `timeout -k 5 280 $PY -I -B audit/accuracy_20261213/accuracy_baseline.py build` (twice; final run `20261213_193414`).
- Verification steps 1-3 as written, plus two extra red copies (confusion cell, deleted failing row).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.

## Validation evidence
- Step 1: `OK accuracy baseline: 275 cases, 127 passed, 12 families`, exit 0.
- Step 2: `ERROR Per expected family row misfire col cases: report '68', recomputed '69'` /
  `ERROR Per expected family sum of 'cases' is 274, results.json total is 275`, `exit=1`.
- Extra red: confusion `ecu_fault/ecu_fault` 16->15 -> one ERROR on that cell, exit 1. Row `MECH-004` deleted -> `ERROR
  Failing cases (fault_family FAIL) row MECH-004: missing from report`, exit 1.
- Previous decisive failure (`ERROR report missing`) no longer occurs.
- Step 3 `git status --porcelain`: this row's files are `audit/ACCURACY_BASELINE_20261213.md`,
  `audit/accuracy_20261213/` and `apps/wired/audit_tasks/progress_notes/T-AUD-680.md` (and this RESULT, written after the
  run). The parallel slices' files, left alone: `apps/wired/audit_tasks/progress_notes/T-AUD-664.md`, `T-AUD-665.md`,
  `T-AUD-666.md`, `audit/recheck_20261213/findings_C5_C6.csv`, `audit/recheck_20261213/probes_C5_C6/` and
  `audit/recheck_20261213/probes_D1/`.
- ruff: All checks passed (both); pyright: 0 errors, 0 warnings.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above (275 = P0 cases, 127 = P0 passed, 12 = P2) |
| 2 | MET | Step 2 output above, exit 1, both lines name misfire / the cases sum |
| 3 | MET | Per-family table and the off-diagonal cells in `## Summary` |

## Decisions the task did not specify
- Top-3 cells are `<id> (<conf>)` for all three items. The first item uses `verdict.confidence_score`. A missing id
  prints `none` and a missing confidence prints `n/a`.
- The `fault_code` column of the failing-cases table is the `fault_code` scoring dimension (PASS/FAIL/NA). The engine's
  code is already in top-3.
- Totals are a `total | value` table, so `check` parses them the same way as the other tables. The table also holds
  `expected families` (P2).
- Confusion columns are the named families that occur, sorted by name. Rows follow the per-family order. Zero cells
  print `0`.
- Per-family sort: cases descending, then name.
- `check` does not re-check the tip sha in the header. It records the build, and HEAD moved from `ba1adfd3` to
  `d372a6b8` during this session (other rows' commits). `check` compares rows by first-cell key and then checks row
  order once, so a deleted row gives one ERROR instead of a cascade.
- "Newest run" means the lexically last `runs/<ts>/` that holds a `results.json`. `build` fails if the suite exits
  non-zero or writes no new run.
- `# noqa: S603` on two subprocess calls with fixed argv (no shell). git is resolved with `shutil.which` (S607).

## Pre-existing changes preserved
The parallel slices' untracked files listed above were not touched. No tracked file was changed.

## Rollback
Delete the four new untracked files (`audit/accuracy_20261213/`, `audit/ACCURACY_BASELINE_20261213.md`, the note and
this RESULT). The new run directories under the git-ignored `apps/wired/v7/runs/` are `20261213_193236` and
`20261213_193414`.

## Remaining risks or uncertainties
- `check` depends on the git-ignored run directory `apps/wired/v7/runs/20261213_193414/`. If someone deletes it,
  `check` prints `ERROR run named by the report not found` until `build` runs again.
- The rebuild and check commands in the report header hard-code `C:/4DApp/.venv/Scripts/python.exe`.

Branch: `git -C repo branch --show-current` -> `audit-T-AUD-fixes-20261211`. No commit made, so there is no
`<base>..HEAD` log for this row. HEAD is `d372a6b8` (moved from `ba1adfd3` by the T-AUD-662 commits, not by this row).
