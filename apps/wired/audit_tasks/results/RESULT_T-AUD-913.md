# Result

## Status
completed

## Summary
`DtcLabDnaView.model` is now `str | None = None`. `_build_dtc_dna_view` no longer passes the fabricated `str(vin_dna.get("model") or "")`, so a decoded VIN (no `model` key) gives `view.model is None`. `make` is unchanged. The class docstring marks `make` and `model` as "carried, not read by DTCLab". The D4 probe prints `NOREPRO D4`.

## Files changed
- `labs/dtclab/dtclab/schemas/dna_view.py`: the `model` field and one class docstring line (commit `dca673c8`).
- `apps/wired/wired/composition.py`: removed the one `model=` argument at `:836` (commit `dca673c8`).
- `apps/wired/tests/test_t_aud_779_d4.py`: NEW, 3 tests (commit `dca673c8`).
- `apps/wired/tests/test_t_aud_4d_dtc_dna_view.py`: R3 re-pin of `test_view_carries_confidence_and_equipment`, line 28 `== ""` → `is None` (commit `6e6fafeb`).
- `apps/wired/audit_tasks/progress_notes/T-AUD-913.md`, `T-AUD-913.blocker.json` (soft-only, validator `OK`), this RESULT (commit 2).

## Commands executed
- First action, Preconditions, Verification 1-4 on BASE `3e96f021` (output in the note § Baseline).
- `pytest tests/test_t_aud_779_d4.py` on BASE (red), and on the R1 mutant (`git checkout 3e96f021 -- <2 source files>`, then `git checkout HEAD -- …`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the touched files; pyright on a HEAD copy of `composition.py` under `C:\4DApp\recheck\T-AUD-913\` for comparison.
- Verification 1-4 after the fix.

## Validation evidence
- Step 1: base `REPRO D4 DtcLabDnaView(make='CHRYSLER', model='') ...`; after `NOREPRO D4 view=DtcLabDnaView(make='CHRYSLER', model=None, ...) readers=[]`.
- Step 2 (labs/dtclab): base `618 passed`; after `618 passed in 7.19s` (no new dtclab test in this row).
- Step 3 (apps/wired): base `319 passed`; after `322 passed in 48.22s` (319 + 3 NEW, 0 failed, 0 error).
- Step 4: no line for this row's code or test files after the commits. Lines that remain are not this row's: `M apps/wired/audit_tasks/DISPATCH.md`, `M apps/wired/audit_tasks/PROGRESS.md`, `?? apps/wired/audit_tasks/T-AUD-984_logic_fix_dispatch_drop_alias_orphans_984(1).md`, `?? apps/wired/audit_tasks/authoring/T-AUD-984.author.md`. These are Cowork's concurrent T-AUD-984 authoring and ledger writes (commit `131f7a99` landed during the row). I left them alone.
- Red gate on BASE: `E       AssertionError: assert '' is None`, `1 failed, 2 passed`. The mutant (R1 reverted) gives the same failure.
- ruff: All checks passed (plain and `--select S`). pyright: 7 errors in `composition.py` (lines 283, 401, 758-768), identical in the HEAD copy, so 0 new.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification 1-4 after-state above: NOREPRO D4; 618 passed; 322 passed = 319 + 3 NEW; no row file in `git status` |
| 2 | MET | `test_view_model_is_none_for_decoded_vin` fails on BASE with `AssertionError: assert '' is None` (note § Readiness (b)); guards pass on BASE |
| 3 | MET | `git show --stat dca673c8 6e6fafeb`: the 3 R1/R2 paths, plus the R3 re-pin commit on `apps/wired/tests/test_t_aud_4d_dtc_dna_view.py` |

## Decisions the task did not specify
- R1 names `Optional[str]`. I wrote `str | None = None`, because `Optional` needs a new `typing` import, and the write scope allows "the `model` field and the class docstring only". The two forms are the same type.
- The docstring also says "``model`` is None when no model is known", next to the required "carried, not read by DTCLab" mark.
- The R3 re-pin is committed after the fix commit, so `dca673c8` alone has that one old test red. Commit `6e6fafeb` closes it.
- Soft findings (`progress_notes/T-AUD-913.blocker.json`, `stopped: false`): STALE-ANCHOR `composition.py` `:770` → `:836`; SCOPE R3 re-pin of `test_t_aud_4d_dtc_dna_view.py:28`.

## Pre-existing changes preserved
At the start the tree was clean. Concurrent Cowork changes (`DISPATCH.md`, `PROGRESS.md`, the T-AUD-984 files) were not touched or staged. All commits use explicit pathspecs.

## Rollback
`git revert 6e6fafeb dca673c8` on `audit-T-AUD-fixes-20261211`, or `git restore --source=3e96f021 -- <paths>`.

## Remaining risks or uncertainties
- A consumer that serialises `DtcLabDnaView` now sees `"model": null` in place of `""`. No reader of `.model` exists in `labs/dtclab/dtclab` (the probe's `readers()` is empty), and the wired suite is green.
- Verification steps 1-3 ran on the working tree just before the commits. The committed content is the same.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 3e96f021..HEAD
131f7a99 audit: author T-AUD-984 (drop alias-orphan dispatch keys; CLEAN, ready PASS); register T-AUD-986   (Cowork)
6e6fafeb test(T-AUD-913): re-pin test_t_aud_4d_dtc_dna_view.py test_view_carries_confidence_and_equipment to model is None (R3, T-AUD-779 D4)
dca673c8 fix(T-AUD-913): DtcLabDnaView.model is None when no model is known, not a fabricated '' (T-AUD-779 D4)
8811adb2 audit: accept T-AUD-903 908   (Cowork)
b7bf952a ... 09ae9136   (Cowork commits for T-AUD-903/908/912/985)
```
The commit-2 (note + result) sha is printed by its commit command; it is the commit that adds this file.
