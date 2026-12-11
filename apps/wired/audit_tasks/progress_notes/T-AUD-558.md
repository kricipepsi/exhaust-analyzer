# T-AUD-558 progress note

BASE_RUN: 20261212_002841
BASE: 94976780

## Baseline (First action, preconditions, Verification 1-3, 6, 7)
- `git status --porcelain`: empty at First action. Branch `audit-T-AUD-fixes-20261211`. HEAD `94976780`.
- `HC_FACTOR` line 25: `0.0006` (PT; T-AUD-553 landed).
- P0 at `gas_lab_ontology.yaml:395`, inside `WORN_PISTON_RINGS.signature` (idle, STABILIZED_IDLE).
- Preconditions: `checked`, no MISSING.
- Step 1 gaslab: `292 passed, 3 skipped, 4 deselected`. Step 2 comlab: `1057 passed, 5 skipped`. Step 3 wired: `212 passed`.
- Step 6: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 438, CONTRADICTED 14, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`.
- Base corpus counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5.
- After the corpus run, `git status` showed a parallel Cowork row: ` M apps/wired/audit_tasks/PROGRESS.md`,
  `?? apps/wired/audit_tasks/T-AUD-568_comlab_c6_prunes_weak_mf_cf_568(3).md`, `?? apps/wired/audit_tasks/authoring/T-AUD-568.author.md`. Left alone.
- W1611 in claims.csv line 1605: `value` = `0 – 100`, line 395.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE 94976780, PT 0.0006, P0 at line 395 (First action output).
- (b) NEW test fails for the intended reason: `AssertionError: assert {'min': 0, 'max': 100} == {'min': 100, 'max': 300}` (line `assert signature["hc"] == {"min": 100, "max": 300}`).
- (c) Decisive value derived independently: R2 default reading HC 15 is below the new min 100, so WORN_PISTON_RINGS drops out of the idle survivors; 4 remain (NORMAL_OPERATION, TIMING_RETARDED, FLAT_CAMSHAFT, VVT_FAILURE). Test asserts not-in and `>= 4`.
- (d) No contradiction. R1 line, R2 test change, R3 test, R5 register steps are all inside Files to touch.
- (e) Teach-back: change the WORN_PISTON_RINGS idle HC box from 0-100 to 100-300 and pin it with `test_t_aud_558_rings_idle_hc`, update the one survivor test, then re-key the wiki register and set W1611 to `100 – 300`. Decisive checks: the new test red→green, all three suites green, four CLAIMS OK and OK facts.

## Assumptions worked past
- The NEW test edit (`test_ontology.py`) was written a moment before this note existed (red gate test only; no production edit had been made). Recorded for review; no rework needed.
- The parallel-row files above are Cowork's; not staged, not edited.

## Work
- R3 NEW test `test_t_aud_558_rings_idle_hc` (test_ontology.py) red on base: `AssertionError: assert {'min': 0, 'max': 100} == {'min': 100, 'max': 300}`; green after R1.
- R1 applied byte-exact at `gas_lab_ontology.yaml:395`. `git diff 94976780 -- labs/gaslab/gaslab/data`: 1 line out, 1 line in (the R1 line only).
- R2 `test_returns_all_matching_candidates`: `WORN_PISTON_RINGS not in signatures` with a T-AUD-558 comment, `len(candidates) >= 4`.
- Commit 1 `87d5fc13`.
- R5 dry run: `CHANGED C1447 gaslab/data/gas_lab_ontology.yaml:395->395 ...`; `moved 0 changed 1 gone 0 claims re-keyed 1`. Only the R1 line, no GONE. Applied.
- claims.csv W1611 `value` `0 – 100` -> `100 – 300` with Python `csv` (LF kept). Field compare: one diff, `(row 1604, col value)`.
- `facts.py build`: wrote FACTS.csv and FACT_MEMBERS.csv byte-identical to HEAD (no git diff). No status count changed.
- Commit 2 `68eb6bf2`. Cowork commit `999a327b` (T-AUD-568 authoring) landed on the branch between commit 1 and commit 2; not mine, untouched.

## VERIFICATION GATE
- 1 gaslab: `293 passed, 3 skipped, 4 deselected` (base 292 + the NEW test). No failed.
- 2 comlab: `1057 passed, 5 skipped`. case_library.html restored.
- 3 wired: `212 passed`.
- 4 corpus (run 20261212_003220): fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5. Identical to base.
- 5 delta vs BASE_RUN 20261212_002841: no moved case; `compared 314`. Not vacuous: 311/314 results carry a `verdict.fault_family`, outcomes FAIL 183 / PASS 130 / RAN 1; no result mentions WORN_PISTON_RINGS.
- 6 four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- 7 `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 438, CONTRADICTED 14, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698` (unchanged from base).
- 8 `git status --porcelain`: only this note (before commit 3).
Verdict: CLEAN.

## CODE REVIEW
- Scope: changed lines are the R1 line, the R2 test lines, the R3 test, the C1447 candidates row, the W1611 claims value. No other fault box changed (criterion 2 diff).
- Provenance: the new box carries the R1 citation verbatim.
- py_compile and `ruff check` on both test files: `All checks passed!`. `ruff --select S`: 53 findings, all S101 (`assert` in pytest tests), the existing idiom.
- pyright on both test files: `0 errors, 0 warnings, 0 informations`.
- Anti-orphan: no new key, field or function outside tests.
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish gate | 2026-12-11T23:27:47Z | 2026-12-11T23:32:50Z | 5.05 (303 s) | ABSENT |
