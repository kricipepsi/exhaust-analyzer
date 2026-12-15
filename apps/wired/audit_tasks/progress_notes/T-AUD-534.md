# T-AUD-534 progress note

BASE_RUN: 20261212_001044

BASE: 37e40ed9 (branch audit-T-AUD-fixes-20261211, `git status --porcelain` empty at First action)

## Baseline (First action, 2026-12-11T23:09:48Z)
- HC_FACTOR line 25: `0.0006` (PT, T-AUD-553 landed). P0 at ontology line 492, P1 at wiki line 68.
- Preconditions: `checked`, no MISSING.
- Step 1 gaslab: `290 passed, 3 skipped, 4 deselected`
- Step 2 comlab: `1057 passed, 5 skipped`
- Step 3 wired: `212 passed`
- Step 6: CLAIMS OK comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`
- v7 base counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5

## Readiness
- (a) Starting state matches: clean tree, branch audit-T-AUD-fixes-20261211, BASE 37e40ed9, PT/P0/P1 found by the First action greps.
- (b) The NEW test `test_t_aud_534_egr_stuck_open_co` must fail on the base because the co box is `{min: 0.5, max: 15.0}` (checked below after writing it).
- (c) Independent expected value: R1 sets co to `{min: 0.0, max: 0.5}`; the reading of `test_raw_score_monotone_in_corroboration` has CO 2.0 > 0.5, so EGR_STUCK_OPEN no longer matches it and that test fails (KeyError), as R2 says.
- (d) No contradiction: Files to touch cover every mandated write; R2 names the one expected test failure.
- (e) Teach-back: change the EGR_STUCK_OPEN co box to 0.0–0.5 and the wiki idle CO cell to `low–normal`, pin it with a new test, and repoint the corroboration test to a new SPECIFIC pair. Decisive checks: new test red on base and green after, three suites pass, CLAIMS OK ×4 and OK facts after the re-key.

## Red gate (R3)
- Base run, `tests/unit/test_ontology.py -k t_aud_534`: `1 failed, 15 deselected`. Failing line:
  `E       AssertionError: assert {'min': 0.5, 'max': 15.0} == {'min': 0.0, 'max': 0.5}`. Intended reason.
- After R1 alone, gaslab: `1 failed, 290 passed, 3 skipped, 4 deselected`;
  `FAILED tests/unit/test_rank_candidates.py::test_raw_score_monotone_in_corroboration` (`KeyError: EGR_STUCK_OPEN`). Only the test R2 names.

## R2 search (reading, egr_equipped=True unless noted, STABILIZED_IDLE; candidates as signature/match/channels/raw_score)
- (250, 2.0, 13.0, 0.4, 80): RICH_MIXTURE SPECIFIC 6 1.002; EVAP_CANISTER_SATURATED CATCH_ALL 5; INCOMPLETE_OXIDATION CATCH_ALL 3; VVT_FAILURE CATCH_ALL 1. One SPECIFIC only.
- (250, 0.3, 13.0, 0.4, 80): SAMPLE_INVALID DEFINITIVE 0.
- (250, 0.3, 13.0, 2.0, 50), (250, 0.3, 13.0, 1.0, 50): EGR_STUCK_OPEN SPECIFIC 4 0.667; VVT_FAILURE CATCH_ALL 1.
- (600, 0.3, 12.0, 3.0, 50): EGR_STUCK_OPEN SPECIFIC 4; POA_SIGNATURE CATCH_ALL 2; VVT_FAILURE CATCH_ALL 1.
- Grid of 5000 readings (hc 15/80/250/600/1500 x co 0.1/0.3/0.8/2.0/4.0 x co2 9/12/13/14.5/15 x o2 0.2/0.4/1/2/4 x nox 50/80/300/1500, egr True and False): 10 distinct SPECIFIC pairs with different channels, among them
  EXHAUST_AIR_LEAK 6 / LEAN_MIXTURE 5; LEAN_MIXTURE 5 / EGR_STUCK_OPEN 4; WORN_VALVE_SEALS 6 / EGR_STUCK_OPEN 4; WORN_ENGINE 6 / INCOMPLETE_COMBUSTION 5; LEAN_MISFIRE 5 / EGR_STUCK_OPEN 4; RICH_MISFIRE 6 / INCOMPLETE_COMBUSTION 5.
- Chosen: (250, 0.1, 13.0, 4.0, 50), egr_equipped=True: LEAN_MIXTURE SPECIFIC 5 0.834; EGR_STUCK_OPEN SPECIFIC 4 0.667; VVT_FAILURE CATCH_ALL 1 0.167.
  It keeps EGR_STUCK_OPEN and the DNA of the original test; only RICH_MIXTURE becomes LEAN_MIXTURE. No fault box changed.

## Assumptions worked past
- R2 lets me choose the pair. I kept EGR_STUCK_OPEN as the lower candidate, so the test still covers the fault it covered before.
- Operator slip (no effect on the tree): a stray empty `python -` heredoc started a system-Python REPL in the background. I stopped it with TaskStop (by task ID). It wrote nothing to the repo. Its 64 MB output log is in the harness temp and tool-results folders, outside the clone, and I left it there.
- `py_compile` (task-end gate 1) refreshed two gitignored `.pyc` files in the existing `labs/gaslab/tests/unit/__pycache__/`. I did not delete them.

## Register (R5)
- Dry run: `CHANGED C1506 gaslab/data/gas_lab_ontology.yaml:492->492 ...`; `moved 0 changed 1 gone 0 claims re-keyed 1`. Only the R1 ontology line; no GONE line.
- `--apply`: same line; only candidates.csv changed.
- claims.csv: W1653 `value` `0.5 – 15.0` -> `0.0 – 0.5` with Python csv (LF, no BOM). The csv round-trip of the unchanged file was byte-identical. Field compare: 1689 rows before and after, 1 diff (row 1646, column `value`).
- `facts.py build`: FACTS.csv and FACT_MEMBERS.csv rewritten byte-identical (no git diff). No status count changed.

## VERIFICATION GATE
- Step 1 gaslab: `291 passed, 3 skipped, 4 deselected`
- Step 2 comlab: `1057 passed, 5 skipped` (case_library.html restored)
- Step 3 wired: `212 passed`
- Step 4: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5 (identical to base)
- Step 5 (20261212_001044 -> 20261212_001513): no moved case; `compared 314`
- Step 6: CLAIMS OK comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135
- Step 7: `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`
- Step 8: only this row's note/result (before commit 3), plus parallel row files `apps/wired/audit_tasks/progress_notes/T-AUD-561.md`, `apps/wired/audit_tasks/surveys/T-AUD-561_open_routes.md` (left alone).

## CODE REVIEW
- py_compile OK; `ruff check` All checks passed; `ruff --select S`: 51 S101 (base 50; +1 is the new test assert, same form as T-AUD-506); pyright `0 errors, 0 warnings, 0 informations`.
- Scope: `git diff 37e40ed9 -- labs/gaslab/gaslab/data` = 1 line (P0). Wiki diff = P1 only. Out-of-scope keys (o2, co2, lambda, EGR_DILUTION_MISFIRE, descriptor.py) untouched.
- Provenance: the new co line cites T-AUD-534 / W1653. Anti-orphan: N/A (no new field or function in production code).
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (First action to finish) | 2026-12-11T23:09:48Z | 2026-12-11T23:17:03Z | 7 | ABSENT |
