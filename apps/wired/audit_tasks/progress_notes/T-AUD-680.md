# T-AUD-680 progress note

## Readiness

(a) Starting state matches. First action: no tracked-file change line; branch `audit-T-AUD-fixes-20261211`;
`absent`. Preconditions: `checked`, no `MISSING`. Tip `ba1adfd3` (`git rev-parse --short=8 HEAD`).
(b) Red state: `audit/ACCURACY_BASELINE_20261213.md` does not exist, so `check` must fail before `build` runs.
I run `check` once after the script exists and before `build` (result recorded under `## Log`).
(c) Independent derivation on run `20261213_192642` (one-liner over `results.json` + csv join): 275 accuracy cases
(R1), 127 PASS, 55 `fault_family` FAIL, 12 expected families, `total_run` 314, `crashes` 0. All equal P0..P3. No result
has `category == characterization`; the 19 characterization and 20 `invalid` rows all have `accuracy_excluded` true.
(d) No contradiction prevents implementation.
(e) Teach-back: a stdlib script with `build` (run the suite, write the report) and `check` (recompute every number
and table cell from the run the report names). The decisive check is `check` printing
`OK accuracy baseline: 275 cases, 127 passed, 12 families`, and `ERROR` naming misfire on the red copy.

## Assumptions worked past

- Top-3 column: R3 says "`verdict.fault_code` then the first two siblings with their `confidence_score`". I print all
  three as `<id> (<conf>)`; the first takes `verdict.confidence_score`. A missing code prints `none`.
- Named family empty/missing -> `none` (R2). A null verdict (none occur here) is treated as `none` too.
- Interface: `accuracy_baseline.py build` and `accuracy_baseline.py check [--report PATH]`; default report path is
  `audit/ACCURACY_BASELINE_20261213.md` resolved from the script location. `build` takes `--report` too.
- "Newest run" = lexically last `runs/<ts>/` directory holding a `results.json` (timestamps are `%Y%m%d_%H%M%S`).
- The report names its run by id; `check` reads `apps/wired/v7/runs/<id>/results.json`. `runs/` is git-ignored, so
  `check` depends on that local run directory still existing.
- Header tip sha is provenance of the build and is not re-checked: HEAD moved `ba1adfd3` -> `d372a6b8` during this
  session (T-AUD-662 commits by others), and Cowork's commit will move it again.
- `fault_code` column of the failing-cases table = the `fault_code` scoring dimension (PASS/FAIL/NA), matching the
  per-family `fault_code FAIL` column; the engine's code is already the first item of top-3.
- Confusion columns: named families that occur, sorted by name; rows in the per-family order; zero cells print `0`.

## Log

- Red: `check` before `build` -> `ERROR report missing: ...ACCURACY_BASELINE_20261213.md`, exit 1.
- First build -> run `20261213_193236`. Verification green. ruff `--select S`: S603/S607 on the two `subprocess` calls;
  a deleted failing row gave ~150 cascading positional ERROR lines. Fix: rows keyed on first cell + one order check;
  `shutil.which("git")`; `# noqa: S603` with the reason (fixed argv, no shell).
- Rebuild with final script -> run `20261213_193414` (35 s). Report also checks OK against Cowork's run
  `20261213_192642` (run id swapped in a scratch copy): tables are identical, the suite is deterministic.

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| 1 | `check \| tail -3` | `OK accuracy baseline: 275 cases, 127 passed, 12 families`, exit 0 |
| 2 | red copy misfire 69->68, `check --report` | `ERROR Per expected family row misfire col cases: report '68', recomputed '69'` and `ERROR Per expected family sum of 'cases' is 274, results.json total is 275`, exit 1 |
| 2b | red copy confusion ecu_fault/ecu_fault 16->15 | one ERROR naming that cell, exit 1 |
| 2c | red copy with row MECH-004 deleted | `ERROR Failing cases ... row MECH-004: missing from report`, exit 1 |
| 3 | `git status --porcelain` | own: note, report, `audit/accuracy_20261213/`; parallel slices: T-AUD-664/665/666 notes, `audit/recheck_20261213/findings_C5_C6.csv`, `probes_C5_C6/`, `probes_D1/` (left alone) |

Previous decisive failure (report absent -> `ERROR report missing`) is gone.

## CODE REVIEW

- py_compile (ast parse) OK; `py -m ruff check`: All checks passed; `py -m ruff check --select S`: All checks passed;
  pyright 1.1.410 with the venv: 0 errors, 0 warnings.
- Scope: four new files only; no engine, corpus, yardstick or ledger edit; stdlib only (argparse, csv, json, re,
  shutil, subprocess, sys, pathlib, typing). No `__pycache__` in `git status`.
- Not applicable: anti-orphan (no new field in labs/apps), baseline.sh/isolation (no lab code touched) -> NOT RUN, not in
  this row's Verification.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + build + verify | 2026-12-13T18:30:55Z | 2026-12-13T18:35:11Z | 4 | ABSENT |
