# T-AUD-549 progress note

BASE: d23a4242
BASE_RUN: 20261211_222012

## Baseline (First action, 2026-12-11T21:19:15Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `d23a4242` (8d4f8fca is its parent; the
  only diff is task/authoring files, no code).
- contracts.py: line 22 P1 (`Hcv: float = 1.85 ...`), line 24 P0 (`HC_FACTOR: float = 0.0025 ...`). Match.
- Preconditions: `checked`, no MISSING.
- Step 1 gaslab: `286 passed, 3 skipped, 4 deselected in 10.50s` (= P2).
- Step 2 comlab: `1057 passed, 5 skipped in 9.16s`.
- Step 3 apps/wired: `212 passed in 7.95s`.
- Step 6: four CLAIMS OK lines (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 433,
  CONTRADICTED 19, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`.
- v7 base run `20261211_222012`: fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75,
  demotion_note_contains 5.
- Plan correction 1 carries no `### Plan-time digest ###` table: no digest to recompute.

## Readiness
- (a) Starting state matches: clean tree, branch and P0/P1 as stated; gaslab baseline = P2.
- (b) The R5 tests fail on the base for the intended reason: base `lambda_chem` gives 0.6171 for the dead-cylinder
  reading (not 1.0000) and 1.0083 / 1.0920 for the two analyser readings (not 1.1325 / 1.1060), because the base uses
  HC weight 0.0025 and no water term. (Confirmed by running them; see Red gate.)
- (c) Independent R1 implementation (directive form `3.5/(3.5 + co/co2)`, Hcv 1.7261, Ocv 0.0175, K1 6e-4):
  (6395, 0, 11.51, 5.46, 0) 1.00004; (1257, 0.49, 10, 3.5, 0) 1.13248; (450, 0.05, 13.5, 2.5, 0) 1.10602;
  high_wb (50, 0.05, 13, 2.86, 50) 1.14987; maf (1200, 0.6, 10, 3.49, 80) 1.12996; witness (15000, 12, 4, 0.1, 10)
  0.38457. These agree with the task pins and the survey.
- (d) No contradiction found. R1-R8, the survey Table A and plan correction 1 agree.
- (e) Teach-back: replace `lambda_chem`'s 4-gas term by the full Brettschneider equation (Hcv 1.7261, OCV 0.0175,
  K1 0.0006), move the 19 broken fixtures per Table A, widen the wideband O2-bias o2 max to 3.5, and re-key the
  gaslab-code register. The decisive check: the two R5 tests go red→green and gaslab prints 286+N passed with no
  failure, with claims and facts checks OK.

## Assumptions worked past
- R5 test values are given with NOx 0, so the expected λ does not include a NOx term.
- `test_custom_hcv`: compare `hcv=4.0` against the default call (`hcv=None`), as R3 says.
- `_CAM_ADV` idle literal (survey R4 block: "`_CAM_ADV` idle O2 → 1.80"): no constant has this name. The literal
  (450, 0.7, 11.5, 2.3, 25) appears at three sites. I moved it only in Table A #16
  (`test_cam_advanced_atlas_vector_confirmed_at_2500`). Moving it at all three sites made
  `test_cam_rule_below_1000_needs_the_2500_reading` fail (classify returned CAM_TIMING_ADVANCED with no 2500 reading).
  So the strict per-row reading was kept. The lean-retained literal (600, 0.3, 10.0, 3.5, 10) was likewise moved only
  at #12, not at `test_cam_maf_normalising_rejected`.

## Red gate
`pytest tests/unit/test_brettschneider.py -k t_aud_549` on the base (R5 tests added, no code change):
- `test_t_aud_549_dead_cylinder_reads_stoich`: `assert 0.6171470133648512 == 1.0 ± 0.005` (fails at the approx line).
- `test_t_aud_549_analyser_recorded_lambda`: `assert 1.0082523381624793 == 1.1325 ± 5.0e-04` (first assert).
- `test_t_aud_549_zero_co2_is_defined` passes on the base too (R1 asks only that it exists; base returns 15.5).

## Implementation (reverted, saved as a patch)
- R1, R2, R4 code edits gave `20 failed, 269 passed, 3 skipped, 4 deselected`. The 20 are exactly Table A's 19 plus
  `test_contracts.py::test_hcv_constant` (R3).
- Table A rows 1-19 and R3 applied: `1 failed, 288 passed, 3 skipped, 4 deselected`. Remaining failure:
  `test_rule_engine.py::test_cam_map_fallback_rejects_falling_lambda_on_euro_2`.
- The full diff (10 files) is saved at `C:/4DApp/recheck/T-AUD-549/wip_r1_r5.patch` (sha256 prefix f53801ca3bb85f6b).
  `git apply --check` is clean on d23a4242. The tree was restored with `git restore`. No commit was made.

## Blocked
Hard stop R8 (record: `T-AUD-549.blocker.json`, validator OK).
1. `test_rule_engine.py::test_cam_map_fallback_rejects_falling_lambda_on_euro_2` (base line 1536) needs a change that
   the survey does not list. Survey line 217 moves the shared constant `_CAM_MAP_IDLE` to (400, 3.5, 10.5, 0.0, 5),
   so the new idle λ is 0.8709. Under R1 the test's 2500 reading (517, 2.62, 12.37, 0.2, 300) has λ 0.9128, so λ rises
   and CO falls. The partial-normalisation rule then emits CAM_TIMING_RETARDED_MAP correctly, and the test's premise
   ("λ drops 0.8549 -> 0.8534") no longer holds. With the old idle the test passes under R1, but only because the idle
   λ 0.8993 is outside the MAP window [0.75, 0.88], so it is not testing the falling-λ rule. #17's True case needs the new
   idle. Settling: apply the patch, then run the gaslab suite (command in the record).
   Options for Cowork (not implemented): (i) give the euro_2 test a 2500 reading whose R1 λ is below 0.8709 and whose
   CO falls; (ii) keep the old idle for the euro_2 test only. Each is a test change that the survey does not list.

## Redispatch 1 (plan correction 2, 2026-12-11T21:29:13Z)
- First action: tree has only this row's untracked note, record and RESULT. Branch `audit-T-AUD-fixes-20261211`.
  HEAD `cc1ae07d`. P1 line 22, P0 line 24. `git diff --stat d23a4242 cc1ae07d` lists only the task file, its author
  sidecar and plan correction 2, so the code base is unchanged and BASE_RUN `20261211_222012` stays valid. BASE for
  this round: `cc1ae07d`.
- gaslab base rerun: `286 passed, 3 skipped, 4 deselected in 10.44s` (= P2).
- `wip_r1_r5.patch` digest `f53801ca3bb85f6b` (matches), `git apply --check` clean, applied.
- Correction 2 applied: `reading_high=_reading(hc=1150, co=3.0, co2=11.0, o2=0.0, nox=300)`, docstring
  `CO falls 3.5 -> 3.0 but λ drops 0.8709 -> 0.8614 (R1): ...`. R1 λ recomputed: 0.8614 and idle 0.8709.
- Assumption worked past: the kept Euro 2 sentence said "lets HC 517 through". I changed 517 to 1150 so the sentence
  matches the new reading. The rest of the sentence is unchanged.
- Step 1 gaslab: `289 passed, 3 skipped, 4 deselected` (P2 + 3 new tests). No failure.
- Step 2 comlab: `1057 passed, 5 skipped`. case_library.html restored.
- Step 3 apps/wired: `1 failed, 211 passed`. FAILED `tests/test_oil_cases.py::test_oil_cases_route_to_expected_faults`:
  `assert 'MF-001' == 'MW-009'`. With the 4 code files reverted (tests kept): `4 passed`. So R1 causes it.
- py_compile, ruff, ruff `--select S` on the 10 files: clean. pyright output was not captured: NOT RUN.
- Register dry run (`--base cc1ae07d`; the script reads the working files): `moved 68 changed 3 gone 0`. CHANGED
  K0005 brettschneider.py:47->48, K0010 contracts.py:22, K0012 contracts.py:24->25. All are inside the three code
  files, so R8 does not fire here. Note for review: K0005 re-keys onto the comment line `# Water term: ...`.
- v7 after-run `20261211_223208`: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67,
  demotion_note_contains 5 (base 85/149/7/112/75/5). Step 5: 45 moved cases, `compared 314`. No key differs on every
  case. The list is in `C:/4DApp/recheck/T-AUD-549/step5_after_c2.txt` and in the RESULT.
- Diff saved: `C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch` (sha256 prefix `3fb4930fdf66b31b`, the 10 files with
  correction 2). Tree restored with `git restore`. `git apply --check` clean. No commit.

## Blocked (hand-back 2)
Hard stop R8 and stop (c) (record: `T-AUD-549.blocker.02.json`, validator OK).
1. `apps/wired/tests/test_oil_cases.py::test_oil_cases_route_to_expected_faults` (Verification step 3) needs a change
   that the survey does not list. Fixture `apps/wired/tests/fixtures/oil_cases/MW-009.json` has the same gas values
   as Table A #9 (idle 720/0.07/13.5/1.8/50, high 130/0.07/14.5/0.4/50). Under R1 they give λ 1.0575 / 1.0119, which
   is outside the forced turbo-seal window 0.995-1.005, so MW-009 routes MF-001. The survey moves these values only in
   the gaslab unit test (#9: O2 -> 0.65 / 0.15). In memory, with no file write, MW-009 with o2 0.65 / o2_high 0.15
   routes MW-009. `### Files to touch ###` does not list `MW-009.json`. Cowork must rule and add the write scope.

## Observations for Cowork (not blockers)
- With R1, idle (450, 0.7, 11.5, 1.80, 25) (λ 1.055) and no 2500 reading classifies CAM_TIMING_ADVANCED. With R1 and
  the unchanged literal (O2 2.3, λ 1.0833, outside the ADV window 1.03-1.08),
  `test_cam_rule_below_1000_needs_the_2500_reading` passes. Under R1 that test may pass because of the λ window, not
  because of the HC > 1000 gate it names. I did not find the cause; it is not investigated further.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → hand-back | 2026-12-11T21:19:15Z | 2026-12-11T21:26:35Z | 7.3 | ABSENT |
| redispatch (correction 2) → hand-back 2 | 2026-12-11T21:29:13Z | 2026-12-11T21:33:20Z | 4.1 | ABSENT |
