# Result

## Status
completed

## Summary
The O2_SENSOR_BIASED_LOW box moves to the RULING_963 / mass-balance bounds: co 1.8-7.6, co2 10.3-14.1, λ 0.80-0.95
(R1). A new separator `_separate_o2_bias_low_by_trim` in `classify()` sits after the T-AUD-979 high-side separator and
before the rank, and lets the fuel trim decide the pair against RICH_MIXTURE (R2):
- above +5.0 → O2_SENSOR_BIASED_LOW (RICH_MIXTURE dropped)
- at or below +5.0 → the sensor fault is dropped
- no trim → the sensor fault is dropped when RICH_MIXTURE is a candidate

This implements the approved plan: n = 27 new tests, four named existing-test edits, A1 kept.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: O2_SENSOR_BIASED_LOW co, co2, lambda (lines 272, 273, 276).
- `labs/gaslab/gaslab/rule_engine.py`: new `_separate_o2_bias_low_by_trim`, called in `classify()`.
- `labs/gaslab/tests/unit/test_t_aud_975_rich_vs_o2_low.py`: NEW, 27 cases.
- `labs/gaslab/tests/unit/test_rule_engine.py`:
  - `test_o2_bias_calibrated_by_sensor_type` and `test_o2_bias_default_when_type_absent`: the NB reading moves to co
    3.69 / co2 12.88, inside the R1 box.
  - `test_wideband_o2_bias_low_realistic_sample_is_emitted`: `fuel_trim=15.0`.
- `labs/gaslab/tests/unit/test_t_aud_673_d12_rank_passes_dna.py`: `fuel_trim=15.0` on `classify`.
- `apps/wired/audit_tasks/progress_notes/T-AUD-975.md`, `T-AUD-975.blocker.json` (soft-only, from the plan stop), and
  this RESULT.

## Commands executed
- First action, preconditions and Verification 2-3 on BASE `3e96f021` (plan phase; output in the note).
- Red gate: pytest of the new test on the unedited engine → `12 failed, 15 passed`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, and
  `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 4 touched .py files.
- Verification steps 1-4; mutants M1 and M2 (temporary edits, each undone with `git restore`).
- `from wired import diagnose` import sanity; `audit/tools/isolation.py`; `bash audit/tools/baseline.sh`; anti-orphan grep.

## Validation evidence
- V1: `27 passed in 0.45s` (base: file absent, `no tests ran`).
- V2: `452 passed, 1 skipped, 4 deselected in 37.39s` (base: `425 passed, 1 skipped, 4 deselected`; 425 + 27 = 452).
  No `failed` or `error`.
- V3:
  ```
  272:      co:  { min: 1.8, max: 7.6 }    # wiki: GAS_WIKI §7.14 — moderate–high increase, vocab: GAS_VOCABULARY §10.2 mild_rich; T-AUD-975
  273:      co2: { min: 10.3, max: 14.1 }  # wiki: GAS_WIKI §7.14 — slight decrease; T-AUD-975
  276:      lambda: { min: 0.80, max: 0.95 } # wiki: GAS_WIKI §7.14 — < 1.0 (rich); T-AUD-975
  ```
- V4: after the last commit, see `## Branch and log`.
- The previous decisive failure is gone. On BASE, NARROWBAND λ 0.82 / 0.85 / 0.90 with `fuel_trim=+15` gave
  RICH_MIXTURE, and WIDEBAND λ 0.82 with no trim gave O2_SENSOR_BIASED_LOW by rank. Both now follow the trim (V1).
- Mutants: M1 (revert R1) `10 failed`; M2 (separator ignores trim) `9 failed`. Both killed.
- ruff clean; ruff-S clean on `rule_engine.py` (the test files carry only S101 pytest asserts); pyright `0 errors`;
  import `ok`; isolation `violations: 1` (pre-existing comlab test, ≤ 4).
- `baseline.sh`: every package passes. Its exit 1 comes from that isolation line.
- Collision audit `test_collision_audit_no_unresolved_overlaps` passes unchanged. `find_uncovered_overlaps` goes from
  94 to 86, with no new pair.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | V1 `27 passed`; V2 `452 passed, 1 skipped, 4 deselected`; V3 the three R1 lines; V4 clean for this row (below) |
| 2 | MET (3 of 4, per F3 soft finding) | NARROWBAND (c) λ 0.82 / 0.85 / 0.90 fail on the unedited engine (failure lines in the note). λ 0.93 already passes on BASE: the old box holds it (F3) |
| 3 | MET | `git show --stat be54b370` lists only the 5 code/test/ontology paths. The last commit holds only the note, the blocker record and this RESULT |

## Decisions the task did not specify
- hc 80 in the R3 readings, not 150 (F1: hc 150 is above the box's hc max 100). The plan review accepted it.
- λ 0.93 is left out of (a)/(b) and of the WIDEBAND (c) cases (F2: above RICH_MIXTURE co2 max 13.0, T-AUD-971 scope).
- A1: with no trim and no RICH_MIXTURE candidate, O2_SENSOR_BIASED_LOW is kept (R2 wording). Cowork kept this. The
  resulting C1 risk belongs to T-AUD-971.
- The low-side "chemistry state" set is {RICH_MIXTURE} only (A2).
- Two `KNOWN_NEAR_IDENTICAL` exemptions in `test_validators.py` no longer overlap. I left them inert, not removed.
- The soft blocker record from the plan stop is committed with the note, so `git status` stays clean for this row.

## Pre-existing changes preserved
At the redispatch start, `git status` showed only this row's note and blocker record. No other file was touched. The
parallel rows' commits (T-AUD-903/908/912/913/984/985 and Cowork resyncs, `3e96f021..30705b63`) are untouched.

## Rollback
`git revert <last commit> be54b370` on `audit-T-AUD-fixes-20261211`, or revert only `be54b370` to undo the behaviour
change and keep the notes.

## Remaining risks or uncertainties
- C1 (plan review): without a trim, a NARROWBAND rich reading at λ ≈ 0.88-0.95 with co2 13.0-14.1 is now
  O2_SENSOR_BIASED_LOW (before: UNCLASSIFIED). It stays live until T-AUD-971 widens RICH_MIXTURE co2.
- WIDEBAND λ 0.85 (engine λ 0.8504 at hc 80) sits 0.0004 above the calibrated λ max 0.85. The test pins it as
  outside, from the engine's value.
- Scratch left in `C:/4DApp/recheck/T-AUD-975/` (copy, sim scripts, baseline log); Cowork may delete it.
- Context usage: ABSENT (no meter available).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 30705b63..HEAD   (before the docs commit)
be54b370 fix(T-AUD-975): O2_SENSOR_BIASED_LOW box to 963-Q16 bounds; fuel trim separates it from RICH_MIXTURE
8d58ac5c audit: T-AUD-886 survey on the ledger row
6062bd13 audit: T-AUD-986 survey on the ledger row (re-scored 3, split per layer)
3f46c3fd audit: T-AUD-975 plan approval record and second plan review evidence; header regenerated
7dcf1d8f audit: T-AUD-975 plan correction 1 (approval record) and second plan review evidence; header regenerated
```
This row's commits are `be54b370` and the `docs(T-AUD-975)` commit that carries this file. Both are on
`audit-T-AUD-fixes-20261211`. The four `audit:` commits are Cowork's and landed during the redispatch.

Time: plan phase 7 min (23:39:53Z-23:47:33Z); redispatch 6 min (23:54:37Z-00:01:30Z). Both under the 40 min
estimate.
