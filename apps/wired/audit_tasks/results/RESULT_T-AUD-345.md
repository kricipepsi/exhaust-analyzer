# Result

## Status
completed

## Summary
`integration_shim.py::_score_rule` now calls C2 TRUE_RICH at a total idle trim of `<= -15.0`. The old edge was `<= -10.0`. The change is one line with the R1 comment. The NEW test `test_t_aud_345_c2_rich_edge` failed on the base for the intended reason and passes now. The comlab register is re-keyed: K0316 CHANGED at 969, CK0283 is `≤ -15.0`. CK0283, CK0244 and CK0268 are ruled CONFIRMED in RULINGS.csv per R2/R6, and FACTS.csv is rebuilt. Two v7 cases moved, both with an idle total in (-15, -10]. Per R5 they are reported here and not refitted.

## Files changed
- `labs/comlab/registry/integration_shim.py`: R1, line 969 only.
- `labs/comlab/registry/tests/test_t_aud_345_c2_rich_edge.py`: NEW (R4).
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`: K0316 re-keyed by `resync_register.py --apply`.
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv`: CK0283 value `≤ -15.0`.
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: CK0283 code_value `≤ -15.0`, note appended.
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: CK0244, CK0268 and CK0283 rows.
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build`. FACT_MEMBERS.csv did not change.
- `apps/wired/audit_tasks/progress_notes/T-AUD-345.md` and this RESULT.

## Commands executed
- First action, Preconditions, and Verification steps 1-7 exactly as written. The base run of steps 1, 2, 5 and 6 and the base v7 run (`BASE_RUN: 20261210_002026`) came first.
- `pytest -q registry/tests/test_t_aud_345_c2_rich_edge.py` on the base (red) and after the edit (green, inside step 1).
- `resync_register.py --register comlab-code --base 66808a22` as a dry run, then with `--apply`. `git show 66808a22:labs/comlab/registry/integration_shim.py | sed -n '969p'`.
- CSV edits: `C:/4DApp/recheck/T-AUD-345/edit_register.py` (csv module, `lineterminator="\r\n"`).
- `facts/facts.py build`.
- Task-end gate: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, pyright 1.1.410, the import sanity one-liner, and the `apps/ui` pytest.

## Validation evidence
- Red: `AssertionError: assert 1.0 is None` at `assert _score_rule(rule, _obs(-6.0, -6.0)) is None` (base 66808a22).
- Step 1: `992 passed, 5 skipped` (base 991 passed, 5 skipped, plus the NEW test). No failed.
- Step 2: `200 passed` (base 200). No failed.
- Step 3, before → after: fault_family 94→96, fault_code 175→175, state 8→8, confidence 133→132, perception_gap 75→75, demotion_note_contains 5→5.
- Step 4 (base `20261210_002026` → `20261210_002429`):
  - `EXT-217 rich_mixture -> misfire FAIL -> FAIL`: idle -4.7 + -9.6 = -14.3. Expected rich_mixture. fault_family PASS→FAIL, confidence FAIL→PASS.
  - `case_015 rich_mixture -> sensor_fault FAIL -> FAIL`: idle -5.4 + -8.4 = -13.8. Expected rich_mixture. fault_family PASS→FAIL.
  - `compared 314`.
- R6 dry run: `CHANGED K0316 labs/comlab/registry/integration_shim.py:969->969 ...`, `moved 0 changed 1 gone 0 claims re-keyed 1`. Base line 969: `is_rich = c2_idle_trim <= -10.0`.
- Step 5: `CLAIMS OK` for comlab (754/808), gaslab (188/191), rest (406/447) and vinlab (122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 110, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 275`.
- Facts status counts that changed from the base step 6 run: **CONFIRMED 107 → 110** and **PARTLY 278 → 275**. The other counts did not change.
- Step 7: no output after the final commit (re-checked after the docs commit).
- Report-only: apps/ui `138 passed` (baseline 138). Import sanity `import ok`. pyright 0 errors. ruff check: All checks passed.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Red line above on the base. Green in step 1 (`992 passed, 5 skipped`). Step 2 `200 passed`. |
| 2 | MET | `git diff 66808a22 -- labs/comlab/registry/integration_shim.py` shows only the R1 line. |
| 3 | MET | Both step 4 cases and the before/after counts are listed above. |
| 4 | MET | Four `CLAIMS OK` lines and `OK facts`. RULINGS rows CK0244/CK0268 (`kept: ...`) and CK0283 (`Stale verdict: ...`) are CONFIRMED, with fix_value and dispute empty and row T-AUD-345. |
| 5 | MET | `git status --porcelain` prints nothing on `audit-T-AUD-345` after the docs commit. |

## Decisions the task did not specify
- The progress note and this RESULT are committed as a third commit (docs). Criterion 5 and step 7 need a clean tree, and the task names only commits 1 and 2.
- The crosscheck note is appended with one space as separator.
- The crosscheck `line` column for CK0283 (958, already stale on the base) was left unchanged. R6 names only code_value and note.
- S101 (`assert`) from `ruff --select S` on the NEW test is accepted as the pytest idiom of this folder. `test_t_aud_110` gives the same.
- P1 is 991 on my base, not 986. My own base run is the baseline, as the task allows.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action. The untracked v7 run folders are under the git-ignored `apps/wired/v7/runs/`.

## Rollback
On `audit-T-AUD-345`: `git reset --hard 66808a22` (task branch only), or `git revert` the three commits.

## Remaining risks or uncertainties
- The corpus moves 2 rich_mixture cases off their family (fault_family failures 94→96). Their idle totals, -14.3 and -13.8, now sit in the healthy band by the ruling. Whether these synthetic cases should carry rich evidence elsewhere is for Cowork. I refitted nothing (R5).
- The CK0268 RULINGS FIX value also named the LTFT band (CK0322/0325/0326). With this row set to CONFIRMED, only T-AUD-357 now tracks that band (task Out of scope).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-345
$ git -C repo log --oneline 66808a22..HEAD   (run before the docs commit)
9adcb541 audit(T-AUD-345): re-key comlab register for C2 rich edge; rule CK0283/CK0244/CK0268 CONFIRMED; rebuild facts
d8377a51 fix(T-AUD-345): C2 idle trim calls rich at <= -15 % total, with NEW RM-001 edge test
```
The third commit, `docs(T-AUD-345): progress note and RESULT`, adds this file and the note. It is HEAD on `audit-T-AUD-345`. Its sha cannot appear in the file it commits.
