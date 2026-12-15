# Result

## Status
blocked

## Summary
The R1/R2 normalised `_specificity` fixes D3: probe `NOREPRO D3`, and the 3 new R4 tests pass. It also breaks 3 existing
gaslab tests, and R3 allows a re-pin for none of them:
1. `test_poa_stays_on_severe_persistent_hc_lambda_mismatch`: the new winner INCOMPLETE_OXIDATION is wider than
   POA_SIGNATURE on hc (200..20000 vs 500..20000).
2. `test_all_chemical_signature_values_reachable` and `test_chemical_signature_30_values_emit`: TIMING_RETARDED becomes
   unreachable. FLAT_CAMSHAFT (0.2474) beats it (0.3283) inside its box, and FLAT_CAMSHAFT is wider on nox (0..100 vs 0..50).

Hand-back stop (b), two hard findings in `progress_notes/T-AUD-805.blocker.json` (validator `OK`). The patch and the new
test are kept at `C:/4DApp/recheck/T-AUD-805/`. The branch has no source or test change.

## Files changed
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-805.md` (CREATE)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-805.blocker.json` (CREATE, header-authorised)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-805.md` (CREATE)
- Outside the clone: `C:/4DApp/recheck/T-AUD-805/rule_engine_specificity.patch`, `C:/4DApp/recheck/T-AUD-805/test_t_aud_673_d3_specificity_normalised.py`

## Commands executed
- First action, Preconditions, Verification steps 1-4 on base (outputs in the note `## Baseline`).
- `pytest -q tests/unit/test_t_aud_673_d3_specificity_normalised.py` on base (red gate).
- Verification steps 1-2 with the patch; a targeted rerun of the 3 failing tests; ontology box and specificity dumps with `C:/4DApp/.venv/Scripts/python.exe -I -B -c ...`.
- `git diff -- labs/gaslab/gaslab/rule_engine.py > C:/4DApp/recheck/T-AUD-805/rule_engine_specificity.patch`, then `git restore -- labs/gaslab/gaslab/rule_engine.py`; moved the new test to the same folder.
- `validate_blocker_record.py` → `OK`.

## Validation evidence
- Base: step 1 `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True ...`; step 2 `348 passed, 1 skipped, 4 deselected`; step 3 `282 passed`.
- Patch: step 1 `NOREPRO D3` (the previous decisive REPRO line is gone); step 2 `3 failed, 348 passed, 1 skipped, 4 deselected`.
- Independent value: LEAN_MISFIRE 3.0720 < LEAN_MIXTURE 3.2239 (envelopes over all 34 ontology entries).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | step 1 NOREPRO with patch; step 2 `3 failed` with patch; step 3 NOT RUN with patch |
| 2 | MET (for the archived tests) | (a) `LEAN_MIXTURE == LEAN_MISFIRE` assertion, (c) `6047.4 == 6`; (b) passes on base as R4's mutant line implies |
| 3 | NOT MET | no code commit; the branch diff for this row holds only the note, blocker and result |

## Decisions the task did not specify
- Gaslab base is 348, not 345. I took it as tests that earlier rows added.
- I archived the patch and test outside the clone and restored the tree, because parallel rows share the branch and a red gaslab tree would mislead their gates.
- I read criterion 2 as applying to tests (a) and (c) only (R4: the mutant fails (a) and (c)).

## Pre-existing changes preserved
Parallel-row files (T-AUD-810, T-AUD-822, T-AUD-671 D9, `DISPATCH.md`, `fault_atlas_router.py` and others in `git status`) were not touched or staged.

## Rollback
`git revert` of this row's two docs commits; delete `C:/4DApp/recheck/T-AUD-805/` if not wanted.

## Remaining risks or uncertainties
- A ruling is owed: accept INCOMPLETE_OXIDATION for the POA reading, or keep POA by another rule (for example in `ranking.py` or the ontology, both out of scope here). Also rule on TIMING_RETARDED vs FLAT_CAMSHAFT: their boxes nest crosswise (TR is narrower on nox, FC on co2).
- `ranking.py` also calls `_specificity`; the wired suite was not run with the patch.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 6f390eab..HEAD
18caa210 docs(T-AUD-805): hand-back - normalised specificity breaks POA pin and TIMING_RETARDED reachability
5ad6d7bb audit: T-AUD-810 Codex plan review evidence
8f1fd7f7 fix(T-AUD-822): _P030X_RE matches P0300-P0312 so P0310-P0312 get the cat override (T-AUD-671 D9)
51eedac1 audit: DISPATCH regenerated (810 approved)
9be2bdb3 audit: T-AUD-810 plan correction 01 file; header plan APPROVED
4f4a0152 audit: T-AUD-810 plan approved (Codex REDESIGN overruled, rulings in task file)
a7d46e01 ledger: T-AUD-814 accepted (score 4; B64 correction, B67 soft upheld)
2327b7f4 ledger: T-AUD-825 accepted (score 4: one correction round B65; Codex APPROVE)
18bfe9a1 docs(T-AUD-814): branch and log in result
516b3f70 docs(T-AUD-814): progress note, blocker record and result
44ec3198 docs(T-AUD-825): progress note and RESULT
e99e51d4 fix(T-AUD-814): EF-004 P0606 row GATING so EF-004 needs P0606 (T-AUD-775 D2)
f67fe314 fix(T-AUD-825): injector returns a deep copy of the aggregator's horizon mask (T-AUD-671 D12)
d7f02e3b ledger: T-AUD-821 accepted (score 5, tier 1 Cowork review; probe NOREPRO, comlab 1159 passed)
```
This row's commits: 18caa210 (note, blocker, result) and the commit that adds this section. The others are parallel rows on the shared branch.
