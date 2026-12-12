# Result

## Status
blocked

## Summary
R1-R3 are done and committed (commit 1 `13603243`). `_match_gas_profile` no longer emits `WORN_PISTON_RINGS` or
`FLAT_CAM`. `_DHC_RINGS_MIN`, `_FLATCAM_ELEV_O2_MIN`, the two literals, their `_GAS_FAMILY` entries and the
`elev_o2` parameter are removed. `elev_o2` was read only by the flat-cam branch, so the parameter and its
`frame.gas_o2` argument in `_delta_gas` are gone. The two renamed tests were red on the base and are green now. The
wiki rows are replaced.
R4 is applied in the working tree but **not committed**. Both claims checks print OK. `facts.py check` fails on
CK0010/CK0012 rows that `RULINGS.csv` (Cowork's, R5) and `crosscheck_comlab.csv` still hold. R4 does not explain this,
so it is a hard hand-back under R6. See `progress_notes/T-AUD-611.md` `## Blocked` and `progress_notes/T-AUD-611.blocker.json`.

## Files changed
Committed (commit 1, `13603243`):
- `labs/comlab/comlab/analytics/delta_engine.py` (R1)
- `labs/comlab/tests/unit/test_delta_engine.py` (R2)
- `labs/comlab/wiki/11_two_point_delta.md` (R3)
Uncommitted, in the working tree (R4, waiting for Cowork's ruling):
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
- `apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv`, `comlab_wiki_claims.csv`
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`, `FACT_MEMBERS.csv`
Commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-611.md`, `progress_notes/T-AUD-611.blocker.json`, this file.

## Commands executed
- First action, Preconditions (`checked`), Verification steps 1-4 as the baseline.
- `pytest -q tests/unit/test_delta_engine.py -k t_aud_611` on the base: 2 failed (lines 452, 483).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
- `resync_register.py --register comlab-code --base 3aac9ffb` (dry run, `--apply`, `--apply --drop-gone`);
  `--register comlab-wiki` (dry run, `--apply`).
- A Python `csv` edit of 4 values in `comlab_wiki_claims.csv`.
- `facts/facts.py build`, `facts/facts.py check`; Verification steps 1-5.

## Validation evidence
- Step 1: `1089 passed, 5 skipped in 10.06s`; there is no `failed` (baseline `1089 passed, 5 skipped`).
- Step 2: no output.
- Step 3: `CLAIMS OK group=comlab candidates 743 covered claims 793` (was 745/795: K0010/K0012 dropped), gaslab
  188/191, rest 406/447, vinlab 135/135.
- Step 4: `CLAIMS OK comlab/wiki candidates 512 covered claims 592`. Before the value edit it printed
  `CLAIMS FAIL 4 error(s)` (CW0438, CW0439, CW0440, CW0444). The facts check gives:
  ```
  FAIL crosscheck_comlab.csv CK0010 claim_id: CK0010 is in no register
  FAIL crosscheck_comlab.csv CK0012 claim_id: CK0012 is in no register
  FAIL RULINGS.csv CK0010: anchor is in no fact
  FAIL RULINGS.csv CK0012: anchor is in no fact
  ```
- Facts status counts after the build (FACTS.csv, HEAD vs tree): CONTRADICTED 6 -> 4, OPEN 67 -> 69, CONFIRMED 469,
  DESIGN_PARAMETER 760, PARTLY 777 unchanged. `OK facts` is not printed, so those counts were not confirmed by the check.
- Step 5: only this row's files.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | base: 2 failed (`test_delta_engine.py:452`, `:483`); after: step 1 `1089 passed, 5 skipped`, no `failed` |
| 2 | MET | step 2 grep prints nothing (rc 1) |
| 3 | NOT MET | four `CLAIMS OK` and the wiki `CLAIMS OK`, but `facts.py check` prints 4 FAIL lines (rc 1), not `OK facts` |

## Decisions the task did not specify
- `elev_o2`: removed from `_match_gas_profile` and its `frame.gas_o2` argument removed from `_delta_gas`, because no
  other branch read it.
- Elevated-O₂ test: actual profile `RICH_ATTENUATING` (Δλ +0.070 ≥ +0.05), family `None`. The test asserts both, plus
  the task's two inequality asserts.
- The rising-HC test drops the old `confidence == 0.92` assert. R2 lists exactly three asserts.
- CW0438 (`≥ +100`), CW0439 (`100–150`), CW0440 (`> 300`), CW0444 (`≥ ~2.5`): the new lines hold no measured number.
  "The line's own value" was read as the line's text `not diagnosed`. Claim id, class, unit, condition and suspect
  are kept. Cowork may prefer to retire these claims as T-AUD-513 did for CW0445-0447.
- `_match_gas_profile` collapses `if d_hc is not None:` plus the inner valve check into one condition (same logic).
- P3 line 469 was read as 470 (soft STALE-ANCHOR in the blocker record).

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). No parallel-row file appeared.

## Rollback
- Commit 1: `git -C repo revert 13603243` on the task branch (or reset the task branch, never `main`).
- Uncommitted R4: `git -C repo restore <the 7 files above>`.

## Remaining risks or uncertainties
- Cowork must rule on RULINGS.csv CK0010/CK0012. In the T-AUD-513 pattern the RULINGS rows are removed and
  `retired.csv` rows are added. Alternatively the rulings move onto the wiki claims CW0438/CW0444. After that, drop
  the crosscheck rows CK0010/CK0012, rerun `facts.py build` and `check`, and commit 2.
- The two facts that were CONTRADICTED now read OPEN (CONTRADICTED 6 -> 4, OPEN 67 -> 69), because their ruling
  anchor is gone.
- pyright: 17 errors on untouched lines (Optional access at `delta_engine.py:320-323,479-484`, test helper kwargs
  at `test_delta_engine.py:110-116`). None is new.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 3aac9ffb..HEAD
13603243 fix(T-AUD-611): delta engine no longer names worn rings or flat cam from a rising HC
```
(Commit 3, with the note, blocker record and this RESULT, follows; see the progress note.)
