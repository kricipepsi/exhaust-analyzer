# Result

## Status
completed

## Summary
I read all of `apps/ui/app.py` (1106 lines) against the charter (S1, S8, B1, B7, the 7 classes). I ruled both leads
(L1 CONFIRMED as D1, with the CoC part REJECTED; L2 CONFIRMED as D2 and D3). I recorded 6 defects, all reproduced by
Streamlit `AppTest` probes: D5 HIGH (symptom widgets hidden when DNA / VIN is unticked; a symptom changes the verdict),
D2, D3, D4 and D6 MEDIUM, and D1 LOW. The three `app.py` leads that T-AUD-677 handed to this row (`:434`, `:628`,
`:751`) are D5, D6 and D3.

## Files changed
- `audit/logic_20261213/areas/T-AUD-780.md` (new)
- `audit/logic_20261213/probes/T-AUD-780/D1.py` .. `D6.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-780.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-780.md` (new, this file)

## Commands executed
- First action: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`,
  `check_area.py T-AUD-780 --list | wc -l` -> parallel-row files only, `audit-T-AUD-fixes-20261211`, `f361b40d`, `1`.
- Preconditions loop -> `checked`, no `MISSING`.
- Scratch exploration under `C:/4DApp/recheck/scratch/T-AUD-780/` (AppTest and direct `diagnose` comparisons).
- Each probe: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python -X utf8 audit/logic_20261213/probes/T-AUD-780/D<n>.py`.
- `py -m ruff check audit/logic_20261213/probes/T-AUD-780/` -> `All checks passed!`
- Verification steps 1-3 (below).

## Validation evidence
- Step 1: `OK area T-AUD-780: 1 modules read, 6 defects (6 reproduced, 0 unreproduced)`, `exit=0`.
- Step 2: `ERROR missing module apps/ui/app.py`, `exit=1`.
- Step 3 `git status --porcelain`:
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-780.md
  ?? audit/LOGIC_BASELINE_20261213.md
  ?? audit/logic_20261213/areas/T-AUD-780.md
  ?? audit/logic_20261213/merge_areas.py
  ?? audit/logic_20261213/probes/T-AUD-780/
  ```
  plus this RESULT. `audit/LOGIC_BASELINE_20261213.md` and `audit/logic_20261213/merge_areas.py` belong to a parallel
  row (not mine), and I left them alone.
- The previous decisive failure (no area file, so no OK line) is gone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, `exit=0` |
| 2 | MET | Step 2 output above, `exit=1` |
| 3 | MET | `## Leads` rules L1 (CONFIRMED D1; CoC part REJECTED, FieldMap §2) and L2 (CONFIRMED D2, D3); the reviewer confirms by reading |
| 4 | MET | `git diff f361b40d --name-only` lists only T-AUD-778/779 files and `apps/wired/audit_tasks/PROGRESS.md`, all from Cowork's commits `26237102..a0528b07` for other rows. It lists 0 paths of this row, because my files are untracked and match Files to touch. |

## Decisions the task did not specify
- No commit. The Deliverables name no commit, and Cowork committed the sibling rows (`cec9d904` "committed by
  Cowork"). Step 3 allows "this row's files".
- The probes use Streamlit `AppTest` to exercise the real form, as AGENTS.md § Validation asks for the UI. Streamlit is
  an app dependency in the venv.
- D6: FieldMap §2/§12 states the downstream gate for FF B1S1, but the code's own help text says it is the upstream
  sensor. I recorded the defect against the code's text (R3 allows the docstring as a source) and listed the spec
  conflict as an out-of-scope lead for Cowork.
- Default triage radios (`Always`/`Running`) are not recorded as a defect. On 4 tried payloads they changed no verdict,
  and FieldMap §4.4 gives these selectors no unset option.

## Pre-existing changes preserved
I did not touch the parallel-row files `audit/LOGIC_BASELINE_20261213.md` and `audit/logic_20261213/merge_areas.py`.

## Rollback
All files are new and untracked. Remove the four paths listed under Files changed. No tracked file changed.

## Remaining risks or uncertainties
- D3, D4 and D6 severity: the verdict did not change on the few payloads I tried (D6 not tried). A wider sweep could
  raise them to HIGH.
- D4 depends on how Streamlit 1.59.0 resolves keyed widget state. The probe pins the observed behaviour on this
  version.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline f361b40d..HEAD
a0528b07 T-AUD-778, T-AUD-779: accept (ledger)
cec9d904 audit(T-AUD-778): COMLab schemas logic area file, 12 defects with probes, result (committed by Cowork)
b68eb6da audit(T-AUD-779): result
26237102 audit(T-AUD-779): lab contract modules logic area file, 7 defects with probes, note
```
(No commit of this row; the four commits above are Cowork's for other rows.)
