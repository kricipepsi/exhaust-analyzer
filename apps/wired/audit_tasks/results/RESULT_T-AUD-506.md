# Result

## Status
completed

## Summary
- The CO box of EGR_DILUTION_MISFIRE is now `{ min: 0.0, max: 0.5 }` (W1671), and wiki 06b line 92 reads `CO low–normal`.
- R2 option (a): `rule_engine._matching_fault_candidates` skips a fault with `requires_dtc: true`, so the new low-CO
  box takes no ignition-misfire or POA reading.
- The three P3 tests pass. The NEW pin test was red on the base and is green now.
- The v7 corpus did not move: 0 cases, the same per-dimension counts.
- I re-keyed the wiki and gaslab-code registers and set the W1671 value. Steps 6 and 7 are OK.
- Four soft findings (S1-S4) are in `progress_notes/T-AUD-506.blocker.json`. S1 and S2 need a ruling.

## Files changed
- Commit 1 `995d3844`:
  - `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (line 536)
  - `labs/gaslab/gaslab/rule_engine.py` (+2 lines)
  - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md` (line 92)
  - `labs/gaslab/tests/unit/test_ontology.py` (NEW test)
  - `labs/gaslab/tests/unit/test_audits_filtering_edges.py`
  - `labs/gaslab/tests/unit/test_validators.py` (collision audit; plus the emit test, S1)
  - `labs/gaslab/tests/unit/test_rule_engine_reachability.py`
- Commit 2 `8e5ca045`:
  - `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`
  - `labs/gaslab/audit_tasks/wikiaudit/claims.csv`
  - `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv`
  - `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv`
  - `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (S2, not in Files to touch)
  - `FACTS.csv` and `FACT_MEMBERS.csv` were rebuilt byte-identical, so they are not in the commit.
- Commit 3:
  - `apps/wired/audit_tasks/progress_notes/T-AUD-506.md`
  - `apps/wired/audit_tasks/progress_notes/T-AUD-506.blocker.json`
  - this RESULT

## Commands executed
- The First action and the Preconditions.
- Verification steps 1, 2, 3, 6 and 7 on the base, and the base v7 run (`BASE_RUN: 20261211_122406`).
- The red run:
  `cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_ontology.py -k t_aud_506`.
- After the edits: py_compile, ruff, ruff S and pyright on the 5 `.py` files.
- `resync_register.py --register wiki|gaslab-code --base 3cabf3dc`, first as a dry run, then with `--apply`.
- The W1671 edit with Python `csv`, with a field-by-field compare (C4).
- `facts/facts.py build`.
- Verification steps 1-8. I ran steps 6-8 again at HEAD `6ef21c8d`.
- Gates: import sanity, `audit/tools/isolation.py`.

## Validation evidence
1. `286 passed, 3 skipped, 4 deselected` (base: `286 passed, 2 skipped`). There is one more test (the NEW test), and
   `test_t_p8_6_target_reachable[EGR_DILUTION_MISFIRE]` now skips. No test failed.
2. `1057 passed, 5 skipped`.
3. `212 passed`.
4. Base and after are identical: fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75,
   demotion_note_contains 5.
5. No case line, then `compared 314`. Run pairs: base `20261211_122406` vs `20261211_122740`, and vs `20261211_123039`.
   - 311 of the 314 cases carry a verdict family, so the compare ran on a real population.
   - Neither run's results.json contains `EGR_DILUTION`.
6. At HEAD `6ef21c8d`: comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135, each `CLAIMS OK`.
   - Between `4ae9d1cb` and `6ef21c8d`, comlab printed `CLAIMS FAIL 14`. All 14 errors were `delta_engine.py` drift from
     the parallel T-AUD-513 commit.
   - At my commit `8e5ca045` (an export under `C:/4DApp/recheck/T-AUD-506_at_8e5ca045`), all four groups print `CLAIMS OK`.
7. `OK facts: 2087 facts, 3811 claims; domain code claims 923 each in one fact; status CONFIRMED 303, CONTRADICTED 3,
   DESIGN_PARAMETER 714, OPEN 558, PARTLY 509`.
8. Only untracked progress-note files remain: this row's note and blocker (both go in commit 3), and T-AUD-513's note
   and blocker (left alone).

The previous failures are gone:
- the NEW test's `assert {'min': 1.5, 'max': 15.0} == {'min': 0.0, 'max': 0.5}`;
- the three P3 tests (pass, by the targeted run: `24 passed, 1 skipped`).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Red: `1 failed` with the line above. Green: step 1. Steps 1-3 show no failure |
| 2 | MET | The three P3 tests pass by option (a). No test was deleted. The only new skip is the reachability parametrisation, through its own `DEFERRED_UNREACHABLE` mechanism (approved edit 5). The extra test change is S1 |
| 3 | MET | `git diff 3cabf3dc -- labs/gaslab/gaslab/data` changes only line 536 (EGR_DILUTION_MISFIRE `co`) |
| 4 | MET | Step 5 prints no case (0 moved). The per-dimension counts before and after are in step 4 above |
| 5 | MET | Four `CLAIMS OK` at HEAD `6ef21c8d` and at `8e5ca045`. `OK facts` |
| 6 | MET | Step 8: only this row's note and blocker (committed in commit 3) |

## Decisions the task did not specify
- S1: `test_chemical_signature_30_values_emit` now asserts that the values never emitted are exactly the faults with
  `requires_dtc: true`. Before, it required all 35 values. Option (a) makes the fault unreachable, and P3 measured R1
  alone, so it did not show this test. The rule is keyed on the field, as C2 orders. The new assertion is stricter:
  the gated fault must not be emitted.
- S2: I committed `crosscheck_gaslab.csv`, which the mandated gaslab-code `--apply` writes. The change is the `line`
  field only, in 44 rows of `rule_engine.py`. Precedent: `39d72a5e` and `51cfcf2b`.
- S3: the wiki dry run has no CHANGED line for 06b line 92, because that line is not a register candidate. This is not
  an R6 stop.
- S4: W1671 was in fact F2065 at my commit and is F2063 at HEAD, not F2072. No status count changed in my build. The
  fact stays `CONTRADICTED` until Cowork re-rules W1671 in RULINGS.csv (out of scope).
- C1: I imported `find_overlaps` from `gaslab.resolution`. `gaslab.audits` has no such function.

## Pre-existing changes preserved
- I did not stage or edit the parallel row T-AUD-513 files: its note and blocker, and its commits `4ae9d1cb` and
  `6ef21c8d`.
- Cowork commit `9e7eda33` landed between my commits 1 and 2.

## Rollback
`git revert` commit 3, then `8e5ca045`, then `995d3844`, on `audit-T-AUD-fixes-20261211`. Each commit holds only this
row's paths.

## Remaining risks or uncertainties
- EGR_DILUTION_MISFIRE is unreachable in gaslab v1 until a DTC input exists. This is the accepted cost of option (a).
  A future `requires_dtc` fault would also be skipped and exempted from the collision audit.
- Cowork must rule on S1 and S2, and re-rule W1671.
- `baseline.sh` was NOT RUN. The task's Verification does not ask for it, and steps 1-3 cover the touched suites.

## git
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 3cabf3dc..HEAD   (before commit 3; the commits by other rows are marked)
6ef21c8d fix(T-AUD-513): comlab registers re-keyed, ...            [T-AUD-513]
4ae9d1cb fix(T-AUD-513): drop no-load dNOx EGR stuck-closed ...     [T-AUD-513]
8e5ca045 chore(T-AUD-506): resync wiki and gaslab-code registers; W1671 value 0.0 - 0.5; facts rebuilt (no change)
9e7eda33 T-AUD-513: plan approved with corrections C1-C3             [Cowork]
995d3844 fix(T-AUD-506): EGR_DILUTION_MISFIRE CO 0.0-0.5, requires_dtc skipped in bound matching, pin test
40729230 T-AUD-513: task file ...                                     [Cowork]
9687451d T-AUD-506: plan correction 1 linked; header APPROVED        [Cowork]
8f55d4bf T-AUD-506: plan approved with corrections C1-C5             [Cowork]
643adb3c, 46a3993b, 149316f6                                          [Cowork, earlier rows]
```
Commit 3 (note, blocker, RESULT) follows on the same branch.
