# Result

## Status
completed

## Summary
`_build_fallback_vin_dna` now sets `resolved_horizon` with `_derive_horizon(euro)`. `euro = "EURO_6"` is the same local
that fills `euro_emission_category`. All three `vin_dna` producers in `_diagnose` (`decode_vin`, `build_vehicle_dna`,
the fallback) always set `resolved_horizon`, so the dead guard in `_diagnose` is removed. `_derive_horizon` is kept.
The probe moves from `REPRO D3` to `NOREPRO D3`.

## Files changed
- `apps/wired/wired/composition.py` (R1): guard removed; fallback horizon derived.
- `apps/wired/tests/test_t_aud_676_d3.py` (NEW, R2): 2 NEW cases (decisive diagnose-level counting patch; sentinel
  patch on the fallback builder) and 1 PIN case.
- `apps/wired/audit_tasks/progress_notes/T-AUD-894.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-894.md`.

## Commands executed
First action, Preconditions, Verification steps 1-3 (on BASE and after), the new test file on BASE (red), the mutant
(`git show 4b135685:apps/wired/wired/composition.py > ...`, then `git restore`), `py_compile`, `ruff check`,
`ruff check --select S`, `pyright` (on the file and on a BASE copy under `C:/4DApp/recheck/T-AUD-894/`), deployed-layout
import. The exact output lines are in the progress note.

## Validation evidence
- Step 1: base `REPRO D3 _derive_horizon calls=0 over 3 VIN paths ...`; after `NOREPRO D3 _derive_horizon called 1 times`.
- Step 2: base `313 passed in 70.39s`; after `316 passed in 76.10s` (313 + 3 NEW). No `failed`, no `error`.
- Previous decisive failure absent: the probe does not print `REPRO`; the decisive test does not fail with
  `assert [] == ['EURO_6']`.
- Step 3: no line for this row's code or test file. Remaining lines are parallel rows:
  `apps/wired/audit_tasks/progress_notes/T-AUD-889.md`, `T-AUD-889.blocker.json`, `results/RESULT_T-AUD-889.md`,
  `labs/comlab/tests/test_t_aud_774_d6.py`. Left alone.
- Mutant (BASE `composition.py`): both NEW cases fail, PIN passes (`2 failed, 1 passed`).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D3`; Step 2 `316 passed`; Step 3 has no line for this row |
| 2 | MET | on BASE: `AssertionError: assert [] == ['EURO_6']` in `test_bad_vin_horizon_comes_from_derive_horizon` |
| 3 | MET | `git show --stat 3b27e493`: only `composition.py` and the NEW test; the docs commit has only the note and RESULT. No R3 re-pin was necessary. |

## Decisions the task did not specify
- A local `euro = "EURO_6"` holds the fallback euro, so both keys have one source. R1 says "the fallback euro value of
  the same dict"; a dict literal cannot read its own key while it is built.
- Guard removed after a check of every producer (note § Producers). The twin guard in
  `apps/wired/fl_tasks/capture_upstream_evidence.py:120` is outside the write scope: reported, not touched.
- Two NEW cases, not one. The diagnose-level case is decisive. The builder-level sentinel case proves that the returned
  value is used, not only that the call occurs.

## Pre-existing changes preserved
Parallel-row files and commits not touched (T-AUD-887, 889, 890, 897, 905, and the 774 D6 test). Commits by explicit
pathspec.

## Rollback
On the task branch: `git -C C:/4DApp/repo revert <docs commit> 3b27e493`.

## Remaining risks or uncertainties
- pyright: 7 pre-existing errors in `composition.py`, the same on BASE; none on a changed line.
- `ruff --select S` flags S101 on the test's `assert` lines, as on every existing pytest file.
- The mutant step set the tracked `composition.py` to BASE content for one pytest run (about 3 s) before `git restore`.
  A parallel row that read the file at that time saw BASE content.
- `baseline.sh` and `isolation.py`: NOT RUN. They are not in `### Verification ###`, and no lab code changed.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 4b135685..HEAD` after commit 1 (other lines are parallel rows and Cowork):
```
b4f13336 audit: overnight rows - directory scope entries end in / (impl_guard reads a bare token as a file; T-AUD-890 hand-back)
3b27e493 fix(T-AUD-894): fallback VIN DNA derives resolved_horizon via _derive_horizon; drop dead guard (T-AUD-676 D3)
91e1c029 docs(T-AUD-887): progress note and RESULT
23293e05 test(T-AUD-887): re-pin test_routing_notices_follow_the_flags in test_t_aud_10d_result_panels.py to the corrected D14 notice
8c228815 fix(T-AUD-887): cold-start notice claims no down-weight (T-AUD-671 D14)
274e93d6 docs(T-AUD-897): progress note and RESULT
1299e7e9 fix(T-AUD-897): delta engine labels an untrusted pair SINGLE_POINT (T-AUD-774 D4)
ec25aaf0 test(T-AUD-890): R3 re-pin test_rule_engine::test_coc_lambda_clamped_to_sane_floor_ceiling (inverted window keeps generic, T-AUD-673 D17); applied by Cowork, guard scope defect
467ad794 docs(T-AUD-905): progress note and RESULT
```
This row's commits: `3b27e493` and the `docs(T-AUD-894)` commit.
