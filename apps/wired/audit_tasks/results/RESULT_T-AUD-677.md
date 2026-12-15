# Result

## Status
completed

## Summary
I read `apps/ui/ui_payload.py` (1468 lines) in full against CHARTER B1/B7 and the 7 defect classes. L1..L3 are all CONFIRMED, and I found 2 more defects. That gives 5 defects (D1..D5), each with a probe that prints `REPRO` and exits 0. D3 is HIGH: the UI tags every (`rough_idle_shudder`, `constant_vibration_shudder`) run with `running_rough`, which the corpus leaves blank on 250 of 307 such rows. On `era1_005` this lifts MF-001 and MF-002 to 1.0, a tie with the winner LC-001. D1, D2, D4 and D5 are MEDIUM. The area file also lists 3 out-of-scope leads in `app.py` for T-AUD-780.

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-677.md` (created)
- `repo/audit/logic_20261213/probes/T-AUD-677/D1.py` .. `D5.py` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-677.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-677.md` (this file)

## Commands executed
- First action and Preconditions (see the note's `## Readiness`).
- `PYTHONDONTWRITEBYTECODE=1 timeout -k 5 280 $PY -X utf8 audit/logic_20261213/check_area.py T-AUD-677`
- The Verification step-2 red demo, exactly as the task gives it, and `git status --porcelain`.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the probes.
- A corpus count over `apps/wired/v7/data/cases_petrol_v7.csv`, and an `era1_005` diagnose comparison with and without the UI tag.

## Validation evidence
- Step 1: `OK area T-AUD-677: 1 modules read, 5 defects (5 reproduced, 0 unreproduced)`, `exit=0`. The previous failure (`ERROR no area file`) is gone.
- Step 2: `ERROR missing module apps/ui/ui_payload.py`, `exit=1`.
- Step 3, after commit `9887a796`: this row's note and RESULT, plus `?? apps/wired/audit_tasks/progress_notes/T-AUD-723.md`. That file belongs to a parallel row; it appeared during the session and I did not touch it.
- Probe outputs: for example, `REPRO D3 era1_005 MF-001 sibling confidence 1.0 with the UI tag 'running_rough' vs 0.951 with the corpus's blank tag`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints the OK line, `exit=0` |
| 2 | MET | Step 2 prints `ERROR missing module apps/ui/ui_payload.py`, `exit=1` |
| 3 | MET | `## Leads` rules L1, L2 and L3 (all CONFIRMED; the "basic runs" part of L1 is rejected, with `app.py:434`) |
| 4 | MET | `git show --stat 9887a796` lists only the area file and D1..D5. `git diff 5ac76c43 --stat` also lists the T-AUD-675/676 files and `PROGRESS.md`, but those come from Cowork's commits `bc0f307c`, `ca408402` and `261c3ff7`, made after BASE on the shared branch. They are not mine. |

## Decisions the task did not specify
- L1 severity: MEDIUM, because `app.py:434` makes the drop reachable only by a direct call (R4).
- L3 expected behaviour: sourced from `symptom_prior.yaml` (a blank tag is neutral, and the purity was measured on tagged rows) and from the corpus count. No domain number was invented. Class 6 (a fallback that invents a signal), and HIGH because sibling confidences change on a UI-reachable input.
- D5: class 7 (write order: the later ungated write wins).
- Commit: the area file and the probes are committed on the task branch (`9887a796`), as T-AUD-676 did. The note and the RESULT stay uncommitted for Cowork.
- The area header records tip `261c3ff7` and BASE `5ac76c43`, because HEAD moved during the session (Cowork's ledger commits). The audited code is unchanged.

## Pre-existing changes preserved
At the start, T-AUD-675's 3 untracked paths were present. I left them alone, and Cowork committed them during the session (`bc0f307c`).

## Rollback
`git -C C:/4DApp/repo revert 9887a796` (or drop it before the merge), and delete the uncommitted note and RESULT.

## Remaining risks or uncertainties
- D3: whether the 250 blank corpus tags are deliberate signal or missing labels is a corpus-provenance question. The prior's own header treats blank as neutral, and the area file rests on that.
- D5: I did not show a verdict change, so it is MEDIUM.
- Time: 4.8 min measured by the clock. Context: ABSENT.

Branch: `audit-T-AUD-fixes-20261211`
`git -C repo log --oneline 5ac76c43..HEAD`:
```
9887a796 audit(T-AUD-677): UI payload logic area file, 5 defects with probes
261c3ff7 T-AUD-675, T-AUD-676: accept (ledger)
bc0f307c audit(T-AUD-675): DTCLab logic area file, 5 defects with probes, result (committed by Cowork)
ca408402 docs(T-AUD-676): result
```
