# Result

## Status
completed

## Summary
EGR_STUCK_OPEN now has idle CO 0.0–2.5 % (GASWIKI-06B, 963-Q18). Above `ungated_co_max` 0.5 the candidate survives
only with a VALID 2500 RPM reading that normalises (λ inside the NORMAL_OPERATION band, HC and CO below idle). The new
helper `_egr_co_band_normalised` runs at step 1b of `apply_differentiators`. The pairwise R4 rule
`_resolve_egr_rich_misfire_cosurvival` (correction 1, option B) gives the reading to RICH_MISFIRE when both survive,
co > 0.5 and HC > `collision_rule.rich_ndir_hc_min`. Both rules are in the shared filter, so `classify()` and
`rank_candidates()` agree.

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: EGR_STUCK_OPEN co max 2.5, `normalises_at_2500_rpm: true`, `ungated_co_max: 0.5`
- `repo/labs/gaslab/gaslab/resolution.py`: the two helpers and their two calls in `apply_differentiators`
- `repo/labs/gaslab/tests/unit/test_ontology.py`: `test_t_aud_534_egr_stuck_open_co` re-pinned to `{"min": 0.0, "max": 2.5}`
- `repo/labs/gaslab/tests/unit/test_validators.py`: comment on the `("EGR_STUCK_OPEN", "RICH_MISFIRE")` entry
- `repo/labs/gaslab/tests/unit/test_t_aud_982_egr_co_gate.py`: NEW, 12 tests (cases a-k + the case g premise)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-982.md`, this RESULT

## Commands executed
- First action, Preconditions, Verification 1-5 on BASE and after (outputs in the note)
- Red run of the new file on BASE code; `C:/4DApp/recheck/scratch/t982/{sim,pairs,mutants}.py` (all in memory, read-only on the repo)
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 4 touched `.py` files; the deployed-layout `from wired import diagnose` import

## Validation evidence
| step | BASE (`dcaf90f8`) | after |
|---|---|---|
| 1 | `no tests ran` (file absent) | `12 passed in 0.47s` |
| 2 | `583 passed, 1 skipped, 4 deselected` | `595 passed, 1 skipped, 4 deselected in 34.13s` |
| 3 | `322 passed` | `322 passed in 31.65s` |
| 4 | `0`, `0` | resolution.py `4`, ontology `3` |
| 5 | clean | only the Files-to-touch paths (committed in `90ca0d69`; note and RESULT untracked) |

Previous decisive failure absent: on BASE code the new file gave `2 failed, 10 passed` (a → INCOMPLETE_OXIDATION, k →
UNCLASSIFIED); after, 12 passed. All six mutants are killed (gate → b, HC fall → d, CO fall → e, λ band → f,
validity → g, R4 → j). ruff: clean; ruff S: resolution.py clean, test files 65 × S101 (`assert` in pytest tests);
pyright: 0 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-5 after-state above, as the task expects |
| 2 | MET | red run on BASE code: `test_egr_co_gate[a]`, `[k]` FAILED; after: 12 passed |
| 3 | MET | `git show --stat 90ca0d69`: 5 files, all in Files to touch; plus the note and RESULT |

## Decisions the task did not specify
- R4 mechanism: option B, pairwise (approved in correction 1). Option A dropped 168 more EGR captures with no RICH_MISFIRE rival.
- R5: the one new pair `(EGR_STUCK_OPEN, O2_SENSOR_BIASED_LOW)` (they touch at hc == 100) is resolved by the
  collision audit's specificity gap (ratio 0.0105 < 0.95). No `REASONING_RESOLVED` entry (correction 1). The
  `(EGR_STUCK_OPEN, RICH_MISFIRE)` pair stays in `gate_exposed_t_aud_934`, because the co == 0.5 face and HC ≤
  `rich_ndir_hc_min` are still open there.
- The new ontology keys sit on the entry level beside `dna_gate`, as the GDI keys do.
- The helper is fail-open when either key is absent, as `_deposit_misfire_cleared` is.
- n = 12: a separate premise test for case g (approved).
- BASE is `dcaf90f8` (P5 names its parent `f629c782`; docs-only difference, accepted in correction 1).

## Pre-existing changes preserved
The tree was clean at First action. No other files were touched.

## Rollback
`git -C C:/4DApp/repo revert 90ca0d69` on `audit-T-AUD-fixes-20261211`, or reset the branch to `9793378e` there (never on `main`).

## Remaining risks or uncertainties
- Out of scope, as the task states: 6 EVAP_CANISTER_SATURATED grid readings move to EGR with a normalising high idle (T-AUD-993).
- The R2 gate does not use NOₓ at 2500 RPM. The wiki says only "low" and gives no number (lost alternative in R2).
- `baseline.sh` and `isolation.py` were NOT RUN. The change is gaslab-only, and the task's Verification names the gaslab and apps/wired suites, which both passed.
- Not pushed (the Deliverables do not ask for a push).

## git
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline dcaf90f8..HEAD
90ca0d69 fix(T-AUD-982): EGR_STUCK_OPEN co 0-2.5 behind a normalising 2500 RPM gate; RICH_MISFIRE keeps HC > rich_ndir_hc_min
9793378e audit: T-AUD-982 plan approved (correction 1; second-model PROCEED)
```
9514fa65 docs(T-AUD-982): progress note and RESULT  (added after the log above was taken)
`9793378e` is Cowork's approval commit. `90ca0d69` (code) and `9514fa65` (note + RESULT) are this task's commits.
