# Result

## Status
completed

## Summary
I read the 4 in-scope wired modules (`__init__.py`, `composition.py`, `run_case.py`, `tracing.py`; 998 lines) in full against the CHARTER. The result is `audit/logic_20261213/areas/T-AUD-676.md`.
- Leads: L1 CONFIRMED (D1, D2). L2 REJECTED: GASLab has no reader of the `2.0`/`4` defaults, and the view requires both fields. L3 REJECTED: DTCLab treats a `None` view, `NONE` and `PARTIAL` the same way (`routing_tag_mapper.py:105-116`), and `model_year` is a required `int`.
- Defects, all 4 reproduced with probes:
  - D1 (class 5, MEDIUM): an out-of-range gas value raises from `diagnose` instead of a `FATAL_INCOMPLETE` abort.
  - D2 (class 5, MEDIUM): a non-boolean C3/C9 OBD flag raises a `ValidationError`.
  - D3 (class 4, LOW): the `_derive_horizon` branch in `_diagnose` is dead.
  - D4 (class 4, LOW): the `number_of_banks` override has no reader, although its comment names one.
- Out-of-scope leads, 2: `vinlab/decoder.py:725` (T-AUD-678) and `gaslab/rule_engine.py:179` (T-AUD-673).

## Files changed
- `audit/logic_20261213/areas/T-AUD-676.md` (new)
- `audit/logic_20261213/probes/T-AUD-676/D1.py`, `D2.py`, `D3.py`, `D4.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-676.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-676.md` (this file, new)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && check_area.py T-AUD-676 --list | wc -l` → only T-AUD-674 parallel files, `audit-T-AUD-fixes-20261211`, `5b2f3e45`, `4`.
- Preconditions → `checked`, no `MISSING`. P2 grep → `7`. `wc -l` on the list → `998 total`.
- Each probe run alone, plus control copies with valid values (in `C:/4DApp/recheck/scratch/T-AUD-676/`).
- Verification steps 1-3, `py -m ruff check` (+ `--select S`) and `py -m pyright --pythonpath ...` on the probes.

## Validation evidence
- Step 1 (before the area file existed): `ERROR no area file ...T-AUD-676.md`, `exit=1`.
- Step 1 (after, and again after the commit): `OK area T-AUD-676: 4 modules read, 4 defects (4 reproduced, 0 unreproduced)`, `exit=0`.
- Step 2: `ERROR missing module apps/wired/wired/__init__.py`, `exit=1`.
- Step 3 after the commit: `?? apps/wired/audit_tasks/progress_notes/T-AUD-675.md`, `?? audit/logic_20261213/areas/T-AUD-675.md`, `?? audit/logic_20261213/probes/T-AUD-675/`. These belong to the parallel row T-AUD-675; I did not touch them. This RESULT goes in a second commit, `docs(T-AUD-676): result`.
- Probes: D1..D4 each print `REPRO D<n> ...` and exit 0. Controls: D1 with `gas_hc=180` and D2 with `True` print `NOREPRO ... degradation_mode=FULL_FUSION` and exit 1.
- ruff: `All checks passed!` (both runs). pyright: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1: `OK area T-AUD-676: 4 modules read, 4 defects (4 reproduced, 0 unreproduced)`, `exit=0` |
| 2 | MET | Step 2: `ERROR missing module apps/wired/wired/__init__.py`, `exit=1` |
| 3 | MET (by reading) | `## Leads` rules L1 CONFIRMED (D1, D2), L2 REJECTED, L3 REJECTED, each with `file:line` |
| 4 | MET (with a note) | `git diff 5b2f3e45 --stat` also lists the parallel commits that landed on the branch during the session (`7dab60fa`, `dbee4258`, `28191cd8`, `664c99b0`: T-AUD-674 files and 4 register CSVs). `git diff --stat 664c99b0 HEAD` lists only the 6 T-AUD-676 paths. |

## Decisions the task did not specify
- Severity of L1: MEDIUM, not HIGH. The Streamlit widgets bound the gas fields to the schema limits (`apps/ui/ui_payload.py:15-26`, `app.py:485-508`). The raw exception therefore needs `build_diagnose_payload` fed with out-of-widget values, or a direct call.
- Class 5 for D1/D2 (the S3 gate contract drifts from the lab and schema bounds). Class 6 does not fit: nothing invents success.
- I split L1 into D1 (gas, reachable through `build_diagnose_payload`) and D2 (booleans, direct call only), so each probe turns green on its own fix.
- I committed the row's files on `audit-T-AUD-fixes-20261211`, following the T-AUD-674 lane convention and Verification step 3 ("nothing after the lane commit"). No push.
- The area header records tip `5b2f3e45`, the sha I audited. `git diff 5b2f3e45 HEAD --stat -- apps/wired/wired` is empty.

## Pre-existing changes preserved
The untracked T-AUD-675 files (note, area file, probes) and the T-AUD-674 files committed by the parallel lane. None of them was staged or edited.

## Rollback
`git revert 5ac76c43` and the following `docs(T-AUD-676): result` commit on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- D3 is dead only for the 3 producers that exist now. A legacy payload without `resolved_horizon` would reach the branch again.
- The `WIDEBAND_NB_SIM` lead needs a domain source (no live web). Cowork decides whether to write a research prompt.
- Context usage: ABSENT (no meter).

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 5b2f3e45..HEAD
5ac76c43 audit(T-AUD-676): wired composition logic area file, 4 defects with probes
664c99b0 T-AUD-674: accept (ledger)
28191cd8 docs(T-AUD-674): result
dbee4258 audit(T-AUD-674): OBDLab logic area file, 17 defects with probes
7dab60fa registers resynced after T-AUD-718/761/735: rest-code (2 changed), comlab-docs (14 moved, 3 gone dropped, C1971 NON_DOMAIN added), comlab-code (1 moved); sweep 49 passed
```
Only `5ac76c43` is this row's commit.
