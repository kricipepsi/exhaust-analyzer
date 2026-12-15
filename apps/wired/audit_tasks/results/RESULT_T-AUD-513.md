# Result

## Status
completed

## Summary
The COMLab delta engine no longer diagnoses `EGR_STUCK_CLOSED` from a no-load ΔNOx rise (option a, R1). The `_DNOX_EGR_MIN`
constant and its `_match_gas_profile` branch are removed. `test_gas_egr_stuck_closed` is rewritten in place: the same readings
now give the profile `NONE`. The P1 wiki line says that a no-load delta cannot see an EGR fault and that a loaded test is needed.
CK0013 and CW0445 (and CW0446/CW0447, which shared candidate C0659) are retired, the comlab registers are re-keyed and the facts are
rebuilt. Two SOFT findings are in `progress_notes/T-AUD-513.blocker.json` (`stopped: false`, validator `OK`).

## Files changed
- Commit 1 `4ae9d1cb`: `labs/comlab/comlab/analytics/delta_engine.py` (−3 lines), `labs/comlab/tests/unit/test_delta_engine.py`,
  `labs/comlab/wiki/11_two_point_delta.md` (line 88).
- Commit 2 `6ef21c8d`: `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv`,
  `apps/wired/audit_tasks/labaudit/comlab_wiki_{candidates,claims}.csv`,
  `labs/gaslab/audit_tasks/wikiaudit/{RULINGS,retired,FACTS,FACT_MEMBERS}.csv`.
- Commit 3: `progress_notes/T-AUD-513.md`, `progress_notes/T-AUD-513.blocker.json`, this RESULT.

## Commands executed
- First action and Preconditions (see the note); redispatch baseline of Verification 1, 2, 4, 5, 6.
- Red gate: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_delta_engine.py -k egr`.
- `resync_register.py --register comlab-code --base 40729230` and `--register comlab-wiki` (dry runs); a Python `csv` script for C2;
  `resync_register.py --register comlab-code --base 40729230 --apply --drop-gone`; `--register comlab-wiki --base 40729230 --apply`;
  `facts/facts.py build`.
- Verification steps 1-7; py_compile, `py -m ruff check`, `ruff --select S`, pyright (diffed against base), import sanity, `audit/tools/isolation.py`.

## Validation evidence
- Red: on base code, `1 failed`: `assert sig.gas.gas_profile == "NONE"` → `AssertionError: assert 'EGR_STUCK_CLOSED' == 'NONE'`.
  After the edit: `28 passed`. The previous decisive failure is gone.
- 1: `1057 passed, 5 skipped` (base the same = P2). 2: `212 passed` (base the same).
- 3: no `_DNOX_EGR_MIN` line; `88:| EGR stuck-closed | not diagnosed: a no-load delta cannot see an EGR fault; a loaded test is needed | delta-relations/07 |`.
- 4: `CLAIMS OK` for comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135.
- 5: `CLAIMS OK comlab/wiki candidates 512 covered claims 592`.
- 6: `OK facts: 2087 facts, 3811 claims; domain code claims 923 each in one fact; status CONFIRMED 303, CONTRADICTED 3, DESIGN_PARAMETER 714, OPEN 558, PARTLY 509`.
- Status counts that changed (`facts.py build`): facts 2089 → 2087; claims 3815 → 3811; domain code claims 924 → 923;
  **CONTRADICTED 4 → 3** (F0012 = CK0013+CW0445); **OPEN 559 → 558** (F0618 = CW0446). CONFIRMED, DESIGN_PARAMETER and PARTLY are unchanged.
- 7: `git status --porcelain` before commit 3 showed only the untracked progress notes of T-AUD-506 (`T-AUD-506.md`, `T-AUD-506.blocker.json`,
  not mine, left alone) and this row's note and blocker record.
- Task-end gate: ruff `All checks passed`; `ruff --select S` 82 × S101 (base 81, +1 = the new test assert); pyright 17 errors,
  the same set as base (diffed); import sanity `import ok`; isolation `violations: 4`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red-gate failing line above; after: `28 passed`; steps 1-2 `1057 passed, 5 skipped` / `212 passed`, no `failed` |
| 2 | MET | step 3: `grep -n '_DNOX_EGR_MIN' …delta_engine.py` prints nothing |
| 3 | MET | step 3: line 88 has no `ΔNOx ≥` and no threshold; only the chunk id `delta-relations/07` (C3) |
| 4 | MET | steps 4/5/6: four `CLAIMS OK`, `CLAIMS OK comlab/wiki …`, `OK facts: …` |

## Decisions the task did not specify
- Retired CW0446 (NOx 1500) and CW0447 (NOx 2800) together with CW0445. All three hang on candidate C0659, which R4 removes, and
  the new line has no number for them (blocker finding 2, SOFT). None has a RULINGS row.
- `crosscheck_comlab.csv` was rewritten through `csv` (C2), so row CK0365 lost one unneeded quote pair. That lets
  `resync_register.py` pass its round-trip check, and no parsed value changed (blocker finding 1, SOFT).
- `retired.csv` does not round-trip through csv (13 lines), so the four rows were appended and the file was not rewritten.
- The `retired.csv` reasons embed the removed raw CSV lines (claim, RULINGS, crosscheck, candidate) so that their content is kept.
- `_match_gas_profile` keeps its now-unread `d_nox` parameter. `GasProfileLit` and `_GAS_FAMILY` keep `EGR_STUCK_CLOSED` (approved plan C2, out of scope).
- The resync base stays `40729230`, although HEAD moved (995d3844 and 9e7eda33 touch no comlab file).

## Pre-existing changes preserved
- T-AUD-506 files: its commits 995d3844 and 8e5ca045 on the branch; untracked `progress_notes/T-AUD-506.md` and `T-AUD-506.blocker.json`. None staged or edited.
- `research_prompts/slices.csv:570` (`T-AUD-269,CK0013`), a historical record, is left as is. `local_ruling/RULING_T-AUD-446.csv` rows for CW0446/CW0447 (historical, OPEN) are left as is.

## Rollback
`git -C C:/4DApp/repo revert <commit-3> 6ef21c8d 4ae9d1cb` on `audit-T-AUD-fixes-20261211` (or revert only 6ef21c8d to restore the registers).

## Remaining risks or uncertainties
- `EGR_STUCK_CLOSED` stays in `GasProfileLit` and `_GAS_FAMILY` in delta_engine.py with no producer in that module. A later cleanup or a loaded-test feature should decide whether to keep them.
- `delta-relations/07` (the source chunk) may still state the ΔNOx ≥ +800 rule. This row did not touch the chunk text.

## git
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 40729230..HEAD   (before commit 3)
6ef21c8d fix(T-AUD-513): comlab registers re-keyed, CK0013/CW0445-0447 retired, facts rebuilt (CONTRADICTED 4 -> 3, OPEN 559 -> 558)
4ae9d1cb fix(T-AUD-513): drop no-load dNOx EGR stuck-closed diagnosis, pin test, wiki line
8e5ca045 chore(T-AUD-506): resync wiki and gaslab-code registers; W1671 value 0.0 - 0.5; facts rebuilt (no change)
9e7eda33 T-AUD-513: plan approved with corrections C1-C3
995d3844 fix(T-AUD-506): EGR_DILUTION_MISFIRE CO 0.0-0.5, requires_dtc skipped in bound matching, pin test
```
Commit 3 (note, blocker record, RESULT) follows on the same branch. No push.
