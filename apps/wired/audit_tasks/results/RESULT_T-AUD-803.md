# Result

## Status
completed

## Summary
`VVT_FAILURE` now has `requires_dtc: true` in the GASLab ontology. The existing skip at `rule_engine.py:234` therefore never matches it in GASLab v1. Both probe readings now classify `UNCLASSIFIED`, and probe D1 prints `NOREPRO D1`. Two tests were re-pinned (R2), two wiki lines were updated (R3), and a NEW 3-test file was added (R4). There is one SOFT finding (`progress_notes/T-AUD-803.blocker.json`): the count assertion on the line after the R2 assertion also had to be re-pinned, from `>= 4` to `>= 3`.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: +1 line (R1)
- `labs/gaslab/tests/unit/test_rank_candidates.py`: R2 `not in` + comment; `len(candidates) >= 3` re-pin (SOFT finding)
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py`: `"VVT_FAILURE"` added to `DEFERRED_UNREACHABLE` + comment
- `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md`: line 193 `SPECIFIC.` → `CATCH_ALL, DTC-gated (T-AUD-803).`
- `labs/gaslab/wiki/10_limited_scope_confidence.md`: line 85 CATCH_ALL row example list → `` (`POA_SIGNATURE`) ``
- `labs/gaslab/tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py`: NEW
- `apps/wired/audit_tasks/progress_notes/T-AUD-803.md`, `.../T-AUD-803.blocker.json`, this RESULT

## Commands executed
First action, Preconditions and the four Verification steps, run on BASE and again after the change (commands as in the task). Also: the NEW test on BASE (red), the mutant run, py_compile, `py -m ruff check` (+ `--select S`), pyright, the deployed-layout import check and the blocker validator. Outputs are in the progress note.

## Validation evidence
- Step 1: base `REPRO D1 near_normal=VVT_FAILURE era3_014=VVT_FAILURE diagnose=CT-002/cam_timing(0.80,abstained=False) ...` → after `NOREPRO D1`.
- Step 2: base `345 passed, 1 skipped, 4 deselected` → after `348 passed, 1 skipped, 4 deselected`; no failed or error.
- Step 3: `282 passed` on base and after.
- Step 4: after commit 1, only this row's note and blocker record were untracked (both go into commit 2).
- NEW test on BASE: `3 failed`. r4a/r4b: `assert VVT_FAILURE == UNCLASSIFIED`. r4c: `assert None is True` on `requires_dtc`.
- Mutant (R1 line deleted): `3 failed`.
- The previous decisive failure (the `REPRO D1` line and the confident CT-002 verdict) is absent after the change.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 at HEAD `aecc216a`, as above |
| 2 | MET | NEW test red on BASE for the R4 reasons (failure lines in note § Readiness (b)) |
| 3 | MET | `git show --stat aecc216a` lists only the 6 code/test/wiki paths in Files to touch. `git diff a112cbca --stat` also lists the paths of parallel rows T-AUD-818/820, which committed on the same branch during the session |

## Decisions the task did not specify
- Re-pinned `assert len(candidates) >= 4` to `>= 3` in the same test as R2. Reason: without it, Verification step 2 fails (`assert 3 >= 4`). Recorded as a SOFT SCOPE finding in the blocker JSON (validator `OK`).
- Left wiki 10 line 77 (Principle paragraph, which also lists `VVT_FAILURE` as a catch-all) unchanged: R3 says "No other wiki line", and VVT_FAILURE is still a catch-all in the ontology.
- The NEW test uses the probe's DNA verbatim. R4(c) reads `ontology["faults"][name].get("requires_dtc") is True`.

## Pre-existing changes preserved
The tree was clean at BASE. Parallel rows were not touched: T-AUD-818 and T-AUD-820 commits (`84e35814`..`b7b7bfe0`), and T-AUD-814's uncommitted task, author and correction files.

## Rollback
`git -C C:/4DApp/repo revert aecc216a` (and the docs commit) on `audit-T-AUD-fixes-20261211`. The soft re-pin alone: restore `>= 4` in `test_rank_candidates.py:67`.

## Remaining risks or uncertainties
- The pinned traces `era3_014` and `era1_005` under `audit/logic_20261213/traces/` will change. They are out of scope: Cowork rebuilds them.
- `audit/tools/baseline.sh` and `isolation.py`: NOT RUN. The task's Verification does not name them.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a112cbca..HEAD   (before the docs commit)
aecc216a fix(T-AUD-803): DTC-gate VVT_FAILURE so unmatched idle readings classify UNCLASSIFIED
b7b7bfe0 docs(T-AUD-818): final log and time
4495d17b docs(T-AUD-818): progress note and result
7851d4c8 fix(T-AUD-818): Primary Symptom inputs and triage without DNA / VIN (T-AUD-780 D5, T-AUD-677 D1)
3a402a5b docs(T-AUD-820): final log and time
ded13965 docs(T-AUD-820): progress note and result
84e35814 fix(T-AUD-820): margin abstention and sibling order use the reported score (T-AUD-671 D7)
```
The T-AUD-818/820 commits belong to parallel rows. This row's commits are `aecc216a` and the docs commit that follows it.
