# Result

## Status
completed

## Summary
The OBDLab logic area file `audit/logic_20261213/areas/T-AUD-674.md` lists all 12 in-scope modules and rules lead L1 as
`CONFIRMED (D1)`. It records 17 defects, D1-D17, each with a probe that reproduces it: 2 HIGH (D2, D3), 13 MEDIUM and
2 LOW. The agy lane did the full read and wrote D1-D17, then stopped on quota. Cowork copied that work to this branch.
This headless session re-checked it:
- every one of the 40 cited `file:line` locations against HEAD;
- every probe;
- the sources behind the two HIGH rows.

The re-check made the D2, D3 and D7 summaries more precise and updated the tip sha. It also added `# noqa: E402` to the
probe imports. It changed no defect row.

HIGH rows:
- D2: when the fuel-system status is absent, the code fills in `CL`, so the closed-loop gate passes. Through `diagnose`,
  the verdict changes from `NF-001` to `LC-001`.
- D3: an impossible narrowband voltage such as 14.7 V is clamped to a valid lambda, which changes the verdict from
  `NF-001` to `SF-001`.

## Files changed
Commit `dbee4258`:
- `audit/logic_20261213/areas/T-AUD-674.md` (new)
- `audit/logic_20261213/probes/T-AUD-674/D1.py` .. `D17.py` (new, 17 files)
- `apps/wired/audit_tasks/progress_notes/T-AUD-674.md` (new)

Second commit (`docs(T-AUD-674): result`), after the first so it can quote it:
- `apps/wired/audit_tasks/results/RESULT_T-AUD-674.md` (this file)

## Commands executed
- First action and Preconditions (see the note's readiness line (a)).
- `git diff --stat 8882c086 HEAD -- labs/obdlab apps/wired/wired/composition.py apps/ui/ui_payload.py audit/logic_20261213/check_area.py audit/logic_20261213/CHARTER.md`: empty, so the agy base and HEAD hold the same in-scope code.
- Each probe run alone: `$PY -X utf8 audit/logic_20261213/probes/T-AUD-674/D<n>.py`.
- `sed -n <line>p` on each cited location.
- Verification steps 1-3 as written.
- `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 17 probes.

## Validation evidence
- Step 1: `OK area T-AUD-674: 12 modules read, 17 defects (17 reproduced, 0 unreproduced)`, `exit=0` (run again after the commit with the same output).
- Step 2: `ERROR missing module labs/obdlab/obdlab/__init__.py`, `exit=1`.
- Step 3, after the commit: `?? apps/wired/audit_tasks/progress_notes/T-AUD-675.md` and `?? .../T-AUD-676.md`. Both
  belong to parallel rows and I left them alone.
- Probes: 17/17 print `REPRO D<n> ...` and exit 0.
- Lint: ruff `All checks passed!`, ruff S `All checks passed!`, pyright `0 errors, 0 warnings`.
- The previous decisive failure is gone: before the area file existed, the checker exited 1 with `ERROR no area file`
  (recorded by the agy run). It now exits 0.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, exit 0 |
| 2 | MET | Step 2 output above, exit 1 |
| 3 | MET | `## Leads` rules L1 `CONFIRMED (D1)` and cites `sensor_signal_translator.py:258`, `:236`, `:256`, `:257` (reviewer to confirm by reading) |
| 4 | MET (with a note) | `git diff 5b2f3e45 --stat` also lists 4 CSVs under `apps/wired/audit_tasks/{codeaudit,labaudit}/`. They come from parallel commit `7dab60fa` ("registers resynced after T-AUD-718/761/735"), which landed on this branch during the session. `git diff --stat 7dab60fa HEAD` lists only the 19 T-AUD-674 paths. |

## Decisions the task did not specify
- I continued from the copied agy files and did not start over, because the Cowork note in the progress note
  authorises it. The untracked files at the start are a stop (d) by the letter. I ruled it SOFT and wrote no blocker
  JSON, because the reviewer can compare these files with the agy worktree.
- The tip sha is the current HEAD, `5b2f3e45`, and the header also names the agy base `8882c086`. The in-scope code is
  identical on both.
- D2 keeps HIGH even though `labs/obdlab/docs/DLD_OBDLab.md:229` documents "default CL when absent". The skill makes
  the wiki (§9) the domain truth over a design doc. The summary now names this conflict.
- D3 keeps HIGH and class 2. Wiki §6.7 documents the clamp only for a pinned sensor, not for a value no narrowband
  sensor can output. The repo's own bound is `ui_payload.py:68-69` (0.0-1.0 V).
- I added `# noqa: E402` to the probes and did not move their imports. The `sys.path` insert that R5 requires must run
  before the imports, and the probes' behaviour stays the same.
- I committed the RESULT in a second commit, after the first, so that the RESULT can quote the first commit.

## Pre-existing changes preserved
- Parallel commit `7dab60fa` and the untracked notes `T-AUD-675.md` and `T-AUD-676.md` are not touched.

## Rollback
`git -C C:/4DApp/repo revert dbee4258` on `audit-T-AUD-fixes-20261211`, and delete this RESULT file. Neither touches
`main`.

## Remaining risks or uncertainties
- This session did not re-read the 12 modules end to end for new defects. It relies on the agy run's full read and
  checks every cited line and probe.
- D3 depends on `build_diagnose_payload` passing 14.7 through. The Streamlit widget bounds in `app.py` may block that
  value in the live UI, but R3 counts what the builder can build. Composition's missing range check is listed under
  `## Out-of-scope leads` (T-AUD-676).
- Several summaries (D11, D15, D17) group more than one sub-finding. T-AUD-679 may want to split them.
- Time: the clock shows 2026-12-14T11:00:03Z to 11:03:53Z for this session. Context use is ABSENT. The agy phase has no
  recorded times.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 5b2f3e45..HEAD
dbee4258 audit(T-AUD-674): OBDLab logic area file, 17 defects with probes
7dab60fa registers resynced after T-AUD-718/761/735: rest-code (2 changed), comlab-docs (14 moved, 3 gone dropped, C1971 NON_DOMAIN added), comlab-code (1 moved); sweep 49 passed
```
`7dab60fa` is not this task's commit. It is a parallel register resync on the same branch.
