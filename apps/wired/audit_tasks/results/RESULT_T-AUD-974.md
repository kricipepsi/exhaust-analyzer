# Result

## Status
completed

## Summary
IGNITION_MISFIRE (co max 2.6, co2 max 14.0) and RICH_MISFIRE (co min 0.5, λ max 1.19) now use their T-AUD-968 wiki
bounds (RULING_963 Q09, Q10). The masking rule keeps IGNITION_MISFIRE only while co is at or below the IGNITION co
max (R3). The collision rich arm fires on co > 0.5 with λ < 1.0, or with λ < 1.19 and hc > 1000 (R2). Two new grammar
keys hold the values: `rich_lambda_ndir_max` and `rich_ndir_hc_min`. Correction 1 S2: bound matching drops a
RICH_MISFIRE candidate at λ ≥ 1.0 with hc ≤ 1000. The drop is in `_matching_fault_candidates`, so it applies to both
`classify()` and `rank_candidates()`. The R4 tests were edited as planned, with S1 applied
(EGR_STUCK_OPEN / RICH_MISFIRE goes in `gate_exposed_t_aud_934`). A new 14-case test file was added.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: the four R1 lines, `rich_co_min`, two new collision keys, and the collision and masking descriptions
- `labs/gaslab/gaslab/rule_engine.py`: the masking co cap, the HC-gated NDIR rich arm, and the S2 candidate gate
- `labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py` (NEW, 14 cases)
- `labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py`: c1f now uses co 0.5 and hc 2500 (renamed `…_0_5_…`) and keeps the same assertions
- `labs/gaslab/tests/unit/test_audits_filtering_edges.py`: the EGR_DILUTION / RICH pair now overlaps (on the co == 0.5 face)
- `labs/gaslab/tests/unit/test_validators.py`: two REASONING_RESOLVED entries and one `gate_exposed_t_aud_934` entry
- `apps/wired/audit_tasks/progress_notes/T-AUD-974.md`, this RESULT

## Commands executed
- First action, Preconditions, Verification 1-2 on BASE `ba7ed928` (plan pass); `git status`/branch check at redispatch (HEAD `68b768b8`)
- Red run: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_974_misfire_pair.py` → `8 failed, 6 passed`
- Full suite after the code, before R4 edits → `3 failed, 515 passed` (the three planned R4 tests)
- In-memory mutants (stdin driver, patched source exec'd into `sys.modules`): control, nocap, nohcgate, allgate, nofilter
- Verification 1-4; `py -m ruff check`, `ruff --select S`, `py -m pyright --pythonpath …`; deployed-layout import; `audit/tools/isolation.py`; `bash audit/tools/baseline.sh`

## Validation evidence
- Step 1: `14 passed in 0.41s`. On base: no tests ran (the file was absent).
- Step 2: `518 passed, 1 skipped, 4 deselected in 32.84s` (base 504 + 14), with no failures or errors.
- Step 3: `grep -n T-AUD-974` lists 9 lines: the four R1 lines (145, 146, 169, 173), the three R2 grammar keys (53-55)
  and the two description lines (44, 64).
- Step 4: after the last commit, `git status --porcelain` prints nothing.
- The decisive failure is gone: on base, (b) gave `IGNITION_MISFIRE` and (c) gave `INCOMPLETE_COMBUSTION`. Both now
  give `RICH_MISFIRE` on narrowband and wideband.
- Mutants: nocap turns b × 2 red, nohcgate turns c × 2 red, allgate turns d × 2 and f × 2 red, and nofilter turns
  f × 2 red. Without the filter, both (f) assertions fail: `classify` returns RICH_MISFIRE and `rank_candidates`
  includes it.
- ruff: clean. ruff S: clean on `rule_engine.py`; the tests have only S101. pyright: 0 errors. Import OK. Isolation:
  `violations: 1`. baseline.sh: all nine suites pass. Its exit 1 comes from `isolation.py`'s known violation.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 above print the after-states the task names |
| 2 | MET | red run on base: (b) × 2 and (c) × 2 FAILED (lines in the note § Red run) |
| 3 | MET | `git show --stat 176ab29e` lists only the 6 paths in § Files to touch; the last commit adds only the note and this RESULT |

## Decisions the task did not specify
- The R3 cap reads `faults.IGNITION_MISFIRE.signature.co.max` and adds no new masking key, so the box and the rule
  cannot drift apart.
- The HC floor is its own key (`rich_ndir_hc_min`) and is not shared with `masking_rule.hc_threshold`. Its source is
  §7.6, not §8.4.
- In c1f, hc goes from 2000 to 2500. At co 0.5 with hc 2000, λ is 1.005, which would break the unchanged
  `λ < 1.0` assertion.
- (f) uses the reading hc 300, co 6.0, co2 6.0, o2 4.5, nox 30. Of the plan's 15 grid readings, these are the
  values that `sample_validity` rates VALID. The o2 6.0 ones are EXTERNAL_O2_SUSPECT.
- The collision and masking `description:` text was updated so it does not contradict the new keys.
- The RESULT log base is `68b768b8`, the approval commit. The code base is `ba7ed928`.

## Pre-existing changes preserved
None: the tree was clean at both dispatches. The plan-pass note and blocker JSON were already committed by Cowork in
`68b768b8`. This run appended to the note and did not change the blocker JSON.

## Rollback
`git -C C:/4DApp/repo revert <docs commit> 176ab29e` on the task branch. Alternatively, restore the six paths from
`68b768b8`.

## Remaining risks or uncertainties
- In the overlap, readings on the face (hc = 1000, o2 = 3.0 or nox = 50) are decided by the cam rule, the HC-gated
  arm or `_candidate_rank` (T-AUD-987), not by R3.
- On a no-cat car the collision entry gate (`co > co_tier_max_no_cat 1.5`) still hides the rich arm for co 0.5–1.5.
  This rule did not change.
- The wiki text and the claim registers are still to be resynced (Cowork, out of scope).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 68b768b8..HEAD      # run before the docs commit
176ab29e fix(T-AUD-974): widen IGNITION/RICH misfire boxes (963-Q09/Q10); masking co cap, HC-gated NDIR rich arm, bound-matching rich gate
```
The docs commit `docs(T-AUD-974): note and RESULT` follows it on the same branch. It adds only this file and the note.
