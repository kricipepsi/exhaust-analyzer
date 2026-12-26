# Result

## Status
partial

## Summary
The code, tests and register resync are done and committed. Criterion 3 fails for v7: it prints `125/270`, and the task pins
`128/270`. The drop comes from R1 itself, so no correct implementation of R1 meets the pin on the present v7 corpus. It needs
a ruling from Cowork.

- 259 of the 314 v7 cases use the synthetic VIN `WBA4W9C5ZLYYYYYYY` (code L, engine row outside its window). R1 makes it
  raise, so those cases run on the fallback DNA.
- `EXT-224`, `MECH-002` and `PDF-4G-03` go PASS to FAIL, only on `perception_gap`. Their top fault code is unchanged.
- P2 was measured with the edited copy on `PYTHONPATH`. `v7/run_suite.py:22-32` puts the clone's own `labs/vinlab` ahead of
  `PYTHONPATH`, so that command form tests the unedited decoder.

Ruling needed: re-pin v7 at 125, or move the v7 corpus to a VIN that still decodes (a new row; the corpus is not in this
task's write scope). A corpus change was not measured.

## Files changed
- `labs/vinlab/vinlab/decoder.py` (R1)
- `labs/vinlab/tests/unit/`: `test_decoder.py`, `test_euro_unknown_horizon.py`, `test_h1_diesel_map_rows.py`,
  `test_t_vina_11c_weak_share.py`, `test_type_code_year.py`, `test_vindna_roundtrip.py`, `test_vref_year_window.py`,
  `test_wmi_brands.py`, `test_year_scope.py`; new `test_t_aud_1331_cyclic_year_vref.py`
- deleted: `labs/vinlab/tests/fixtures/vindna_pre_refactor/WBA4W9C5ZLYYYYYYY.json`
- `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_vinlab.csv` (R4)
- the progress note, its `.blocker.json` and this file

## Commands executed
`### First action ###`, `### Preconditions ###`, Verification 1-7 on the base and after the commits, `applyB.py`,
`resync_register.py --register vinlab-code --base d0747fa7 --apply`, `check_code_claims.py --group vinlab`, py_compile, ruff,
pyright, the mutant run, and v7 on exported trees of single commits.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 vinlab | `462 passed, 8 skipped` | `471 passed, 8 skipped` |
| 2 wired | `391 passed` | `391 passed` |
| 3 dnalab | `27 passed` | `27 passed` |
| 4 ui | `214 passed` | `214 passed` |
| 5 v7 | `128/270` | **`125/270`** |
| 6 sweep | `49 passed` | `49 passed` |

v7 attribution: `d0747fa7` 128; `d0747fa7` plus only this row's decoder 125; `5199677f` (parallel rows, before this row) 128;
`c65928e3` 125; `961da680` 125.

```text
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline d0747fa7..HEAD      (before the commit of this file)
05af5f9f T-AUD-1334 (t1, inline): ...           parallel row
961da680 chore(T-AUD-1331): vinlab-code register resync (17 moved)
c65928e3 fix(T-AUD-1331): a cyclic year code L-T holds only when the applied vref.db row covers the year
5199677f T-AUD-1304: author ...                 parallel row
52c1e44f Ledger: T-AUD-1333 accepted ...        parallel row
faeffae9 T-AUD-1333: ...                        parallel row
69a7fbdf T-AUD-1333 (t1, inline): ...           parallel row
```

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | `471 passed, 8 skipped` = 462 - 1 + 1 + 9. Deleted: the `WDBED30DXLB097097-1990` param of `test_north_american_form_keeps_the_year` (replaced by a test that pins the error). Nine new cases in the T-AUD-1331 file. The round-trip param was replaced one for one |
| 2 | MET | new file `9 passed`; with R1 step 3 removed in a scratch copy `4 failed, 5 passed`, the four case (a) VINs |
| 3 | **NOT MET** | wired 391, dnalab 27 with no skip and ui 214 equal P2; v7 `125/270`, not `128/270` |
| 4 | MET | `49 passed`; `CLAIMS OK group=vinlab candidates 133 covered claims 133` |
| 5 | MET for this row's commits | `git show --stat` of `c65928e3` and `961da680` lists only authorised paths. `git diff d0747fa7 --stat` also lists files of the parallel rows T-AUD-1333, 1334 and 1304 |

## Decisions the task did not specify
- The round-trip check keeps one inline payload (`VF7SA5FR8AW511081`, from the BASE decoder). Deleting the only fixture leaves
  an empty parametrize, which is a ninth skip.
- `test_engine_resolved_not_below_base` still counts VINs whose cycle is unresolved. It tests engine resolution, which does not
  read the year. The pinned counts are unchanged.
- `ZAC`, `3C4` and `LSJ` have no in-scope real VIN in the vinlab files, so only the year letter was changed; the comments say so.
- Both commits stay in place while v7 waits for a ruling. They are local and easy to revert.

## Pre-existing changes preserved
Files of the parallel rows (T-AUD-1333, 1334, 1304, 1317) were in `git status` at different times. None was staged or edited.

Shared-index mix-up: this row's note, blocker record and RESULT were staged when the parallel T-AUD-1317 session committed, so
they are inside its commit `4e4b354d`. Their content is intact. The history was not rewritten, because the branch is shared.

## Rollback
`git revert 961da680 c65928e3`. Do not revert `4e4b354d` for this row: it is T-AUD-1317's work.

## Remaining risks or uncertainties
- v7 no longer exercises a decoded car in 259 of its 314 cases, so 125 is not a like-for-like score against 128. The verdict
  block differs in some field for 47 of the 314 cases.
- A real 1990-1996 car with a code L-T and no applied vref.db row now gets basic mode. That is the task's intent. In the VINs
  quoted in the vinlab files and tests (1621), 185 decode differently after R1.
- The `_resolve_year` docstring still says "L is 1990, never 2020"; R1 allowed no other decoder edit.
- `audit/tools/baseline.sh` was NOT RUN (not in this task's Verification).
