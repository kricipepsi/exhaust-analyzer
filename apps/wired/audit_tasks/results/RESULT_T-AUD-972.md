# Result

## Status
completed

## Summary
`CATALYST_NOT_LIGHTING_OFF` now has the RULING_963 963-Q13 failed-catalyst band: hc 75-400, co 0.5-2.0,
co2 12.5-14.7, o2 0.3-1.7, lambda 0.98-1.02. nox and the `has_catalyst` dna_gate are unchanged. A warm-idle
failed-catalyst reading is that box on a car with a catalyst and is not that box without one. R1 had two side effects,
and both are resolved as in the approved plan (correction 1):
- The collision audit no longer reports the CNLO/TIMING_RETARDED pair (specificity ratio 0.97 -> 0.36), so the pair
  left the exact `gate_exposed_t_aud_934` set.
- The WORN_ENGINE grid probe moved to CO 0.6 / O2 0.25 (GAS_WIKI §7.16), out of the WORN_VALVE_SEALS box, so it no
  longer rests on a 0.01 rank tie that R1's median-width shift flipped.
No new unresolved pair appears.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: CNLO hc, co, co2, o2 and lambda lines (208-211, 213).
- `labs/gaslab/tests/unit/test_validators.py`: one set entry removed, with a 2-line reason comment.
- `labs/gaslab/tests/fixtures/synthetic_grid.py`: WORN_ENGINE probe input and its comment.
- `labs/gaslab/tests/unit/test_t_aud_972_catalyst_failed_box.py` (NEW, 15 cases).
- `apps/wired/audit_tasks/progress_notes/T-AUD-972.md`, its `.blocker.json` (soft finding, plan phase), and this file.

## Commands executed
- First action, Preconditions, Verification 1-4 (on BASE and after; output in the note).
- Red run: `pytest -q tests/unit/test_t_aud_972_catalyst_failed_box.py` on the BASE ontology.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on
  the 3 `.py` files; import sanity; `$PY audit/tools/isolation.py`; `bash audit/tools/baseline.sh`.
- `git add <4 paths>`; `git ... commit -m "fix(T-AUD-972): ..." -- <4 paths>`.

## Validation evidence
- Step 1: base `no tests ran`; after `15 passed in 0.41s`.
- Step 2: base `452 passed, 1 skipped, 4 deselected`; after `467 passed, 1 skipped, 4 deselected in 36.17s`.
- Step 3: lines 208, 209, 210, 211, 213 carry `T-AUD-972 (963-Q13)`.
- Step 4: after the last commit, `git status --porcelain` shows nothing for this row's files.
- Red on BASE: `13 failed, 2 passed`. (a) cases: expected `CATALYST_NOT_LIGHTING_OFF`, got `UNCLASSIFIED`.
- Previous decisive failures (R1 alone: `WORN_ENGINE not reachable by any edge probe`; collision audit `6 overlapping
  pairs`) are absent: both tests pass in step 2.
- ruff clean; ruff S: S101 only (23 in `test_validators.py`, unchanged from base; 7 in the new pytest file); pyright
  `0 errors`; `baseline.sh`: all 9 suites pass, isolation `violations: 1` (a pre-existing comlab test import, not this
  row; skill limit 4).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above |
| 2 | MET | red run on BASE: `test_a_failed_catalyst_band_with_catalyst[gases0]` and `[gases1]` FAILED, `UNCLASSIFIED` (note § Redispatch) |
| 3 | MET | `git show --stat 2d243a98`: the 4 code paths; the last commit holds the note, `.blocker.json` and RESULT |

## Decisions the task did not specify
- R2 (a): the task says the audit "gains" the pair; it loses it. The pair left the expected set (soft finding,
  `progress_notes/T-AUD-972.blocker.json`; approved in correction 1).
- Edge cases cover all ten R1 edges, including the unchanged hc 75, co 0.5 and o2 0.3; lambda edges use readings
  within 0.005 inside the bound, because lambda is computed.
- `_classify` takes the gases as a positional dict (pyright: `**gases` could bind `has_catalyst`).
- The probe comment's old "lambda ≈ 0.972" was wrong (it was 0.9995); the new comment gives 0.984.
- The `.blocker.json` is committed with the note, so that Step 4 shows a clean tree.

## Pre-existing changes preserved
None existed at the plan start (clean tree). At redispatch, the tree held only this row's note and record.

## Rollback
`git -C C:/4DApp/repo revert <last commit> 2d243a98` on `audit-T-AUD-fixes-20261211`. Do not touch `main`.

## Remaining risks or uncertainties
- E4 (accepted, T-AUD-987): idle-only readings in the WORN_ENGINE ∩ WORN_VALVE_SEALS overlap (about hc 120-260,
  co 0.2-0.4, o2 <= 0.2) now give WORN_VALVE_SEALS. No test asserts that idle-only verdict.
- E5 (accepted, T-AUD-987): readings exactly on CO 0.50 or O2 0.30 go to narrower boxes by rank.
- 252 grid readings move INCOMPLETE_COMBUSTION -> CNLO (co2 12.5-13.0, cat fitted), inside the 963-Q13 band.
- The wiki and the claim registers still give the old band; Cowork resyncs them (out of scope).
- `C:/4DApp/recheck/T-AUD-972/` holds the plan-phase simulation copy; nothing reads it.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 272b068a..HEAD
2d243a98 fix(T-AUD-972): CATALYST_NOT_LIGHTING_OFF to the 963-Q13 failed-catalyst band; collision set and WORN_ENGINE probe follow
(+ the docs commit that adds this file; hash in the progress note's last line is not possible before it exists)
```
