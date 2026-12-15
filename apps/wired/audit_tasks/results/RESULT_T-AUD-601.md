# Result

## Status
completed

## Summary
The RPM ceiling of `ff_fuel_spark_cut_at_crank` is now 300 rpm (was 180) in the code (`freeze_frame_extractor.py:166`, docstring `:160`), in both DTC vocabularies (dtclab `:370`, comlab `:353`) and in the dtclab non-start wiki immobiliser row (`:57`, `150–300`). Three tests pin the change: the NEW test `test_t_aud_601_rpm_280_triggers` (red on BASE at `:303`, `assert False is True`), PIN `test_ol_fault_stationary_rpm_300_triggers` and PIN `test_rpm_301_suppresses`. The v7 corpus did not move: 0 cases changed and the per-dimension counts are identical. I re-keyed the four registers (one CHANGED line each, all on R1 lines, `gone 0`) and set the four claim values. `facts.py build` gave byte-identical FACTS files with unchanged status counts.

Branch: `audit-T-AUD-fixes-20261211` (`git -C repo branch --show-current`)

`git -C repo log --oneline 0ea0f0ec..HEAD` (before commit 3):
```
5c1294f8 chore(T-AUD-601): re-key four registers, RK0097/TD0638/CD0809 <= 300, TW0483 150-300; facts rebuilt unchanged
96c00e59 fix(T-AUD-601): cranking freeze-frame RPM ceiling 180 -> 300 (Denso/manuals 200-300 rpm), pin 280/300/301
d0fde139 T-AUD-602: authoring sidecar draft (rename-in-place map, register move to rehearse)
```
`d0fde139` is a Cowork commit (only `audit_tasks/authoring/T-AUD-602.author.md`). It landed during this row and is not mine. Commit 3 adds the note and this RESULT.

## Files changed
- Commit 1 `96c00e59`: `labs/dtclab/dtclab/core/freeze_frame_extractor.py`, `labs/dtclab/docs/DTC_VOCABULARY.md`, `labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md`, `labs/dtclab/wiki/10_nonstart_diagnostics.md`, `labs/dtclab/tests/unit/test_freeze_frame_extractor.py`.
- Commit 2 `5c1294f8`: `apps/wired/audit_tasks/codeaudit/{candidates_rest,claims_rest}.csv`, `apps/wired/audit_tasks/labaudit/{dtclab_wiki,dtclab_docs,comlab_docs}_{candidates,claims}.csv`.
- `FACTS.csv` and `FACT_MEMBERS.csv` were rebuilt byte-identical, so the commit does not include them.
- Commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-601.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-601.md`.

## Commands executed
First action, Preconditions, Verification 1-3 and 6-8 on BASE, the base corpus run twice, the red gate, the R1 edits, py_compile, ruff (also with `--select S`), pyright, Verification 1-5, commit 1, `resync_register.py` dry run and `--apply` for `rest-code dtclab-wiki dtclab-docs comlab-docs` with `--base 0ea0f0ec`, `C:/4DApp/recheck/t601_claims.py`, `facts.py build`, Verification 6-7, commit 2, then Verification 1-9 in full. The note has every command and its output.

## Validation evidence
- Step 1 dtclab: `593 passed` (base `592 passed`). Step 2 comlab: `1089 passed, 5 skipped` (same as base). Step 3 wired: `212 passed` (same as base). None prints `failed`.
- Step 4 per-dimension failure counts, before (`20261212_162727`, the second base run) and after (`20261212_163126`). Every count is the same:

  | dimension | before | after |
  |---|---|---|
  | fault_family | 55 | 55 |
  | fault_code | 83 | 83 |
  | state | 2 | 2 |
  | confidence | 87 | 87 |
  | perception_gap | 66 | 66 |
  | demotion_note_contains | 5 | 5 |

- Step 5 (BASE_RUN `20261212_162647` vs `20261212_163126`): no case lines, then `compared 314`. No case moved.
- Step 6: `CLAIMS OK` comlab, gaslab, rest, vinlab (4 lines). Step 7: `CLAIMS OK` dtclab/wiki, dtclab/docs, comlab/docs (3 lines).
- Step 8: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 2, DESIGN_PARAMETER 759, OPEN 108, PARTLY 744`. These are the same as the base: **no status count changed**.
- Step 9: `git status --porcelain` showed only the progress note (before commit 3).
- Absence of the old failure: on BASE, an OL_FAULT stationary frame at 280 rpm gave `ff_fuel_spark_cut_at_crank=False` (red gate). It now gives True (the NEW test passes).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on BASE (`:303`, `assert False is True`) and green after. PIN 300/301 pass. Steps 1-3: `593 passed`, `1089 passed, 5 skipped`, `212 passed` |
| 2 | MET | `git diff 0ea0f0ec --stat -- labs/dtclab/dtclab labs/dtclab/docs labs/dtclab/wiki labs/comlab/docs`: 4 files, 5+/5-. These are exactly the R1 lines (P0, P3, 2xP1, P2) |
| 3 | MET | Step 5 printed no moved case (`compared 314`). The before/after counts table is above |
| 4 | MET | Step 6: 4x `CLAIMS OK`. Step 7: 3x `CLAIMS OK`. Step 8: `OK facts` |

## Decisions the task did not specify
- I ran the base corpus a second time to get the base counts, because the First action sends its output to /dev/null. `BASE_RUN` stays the first folder. The T-AUD-557 pattern does the same.
- The `dtclab-docs` and `comlab-docs` resyncs re-key 2 claims each. The second claims are TD0637 and CD0808 (vehicle speed `0`). Their values do not change and R4 does not name them, so their `value` stays.
- The P3 docstring line has no register candidate, so no CHANGED line is expected for it. R1 explains every line the resync printed.

## Pre-existing changes preserved
The tree was clean at the First action. I did not touch Cowork commit `d0fde139`, which landed during the row.

## Rollback
`git -C repo revert <commit 3> 5c1294f8 96c00e59` on the task branch. Or, before a push, `git -C repo reset` to `d0fde139` on this branch only (never `main`).

## Remaining risks or uncertainties
- The corpus has no case with an OL_FAULT stationary frame between 181 and 300 rpm that changes a verdict, so this change has no corpus delta. The unit tests pin the behaviour.
- `RULINGS.csv` is Cowork's and I did not edit it. The facts status counts did not change.
