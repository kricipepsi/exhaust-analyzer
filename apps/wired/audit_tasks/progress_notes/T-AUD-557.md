# T-AUD-557 progress note

BASE_RUN: 20261212_002027
BASE: b08cca35

## Baseline (First action, Preconditions, Verification 1-3, 6, 7 on BASE)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `b08cca35`.
- `contracts.py:25` `HC_FACTOR: float = 0.0006` (PT; T-AUD-553 landed).
- `gas_lab_ontology.yaml:411` holds P0, inside `WORN_PISTON_RINGS.differentiator_edges` (the `rpm_differential` entry with `routes_to: WORN_PISTON_RINGS`).
- Preconditions: `checked`, no `MISSING`.
- Step 1 gaslab: `291 passed, 3 skipped, 4 deselected`. Step 2 comlab: `1057 passed, 5 skipped`. Step 3 wired: `212 passed`.
- Step 6: `CLAIMS OK` for comlab, gaslab, rest, vinlab. Step 7: `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 437, CONTRADICTED 15, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`.
- Base corpus: `20261212_002027` (output to /dev/null per First action). A second base run `20261212_002109` printed the counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5. Step 5 between the two base runs: no moved case, `compared 314` (the corpus is deterministic).

## Readiness
- (a) Starting state matches the task: clean tree, branch, PT, P0 at line 411 in the high-idle rings route.
- (b) The NEW test asserts `{"min": 0.8, "max": 1.5}`; on BASE the box is `{min: 0.8, max: 15.0}`, so it must fail on `max` 15.0 != 1.5 (run below).
- (c) Independent value: `GAS_VOCABULARY.md:372` `mild_rich: { min: 0.5, max: 1.5 }`, so `mild_rich.max` = 1.5; the min 0.8 stays from §7.23.1. Expected box `{0.8, 1.5}` = the test value.
- (d) No contradiction prevents implementation.
- (e) Teach-back: change only the `co` max of the WORN_PISTON_RINGS high-idle route from 15.0 to 1.5 with the R1 comment, pin it with `test_t_aud_557_rings_2500_co`, then re-key the wiki register and set W1620 `value` to `0.8 – 1.5`. The decisive checks are the new test red-then-green, the three suites green, four `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- Context says W0593 (CO 0.5–1.0 %) "lies inside the new box". It overlaps the new box 0.8–1.5 but is not contained (0.5–0.8 is outside). This is a context line, not a criterion; R1 binds. No action.
- The First action sends the base corpus output to /dev/null, so I ran the base corpus a second time to get the base counts. `BASE_RUN` stays the first folder; the two base runs are identical (step 5: 0 moved, `compared 314`).

## Red gate
- On BASE: `pytest tests/unit/test_ontology.py -k t_aud_557` gave `1 failed`: `AssertionError: assert {'min': 0.8, 'max': 15.0} == {'min': 0.8, 'max': 1.5}` / `{'max': 15.0} != {'max': 1.5}` (intended reason).

## Steps
1. Test added, red on BASE. 2. R1 edit at `gas_lab_ontology.yaml:411`. 3. Steps 1-3 green (R2 holds: no other test failed). 4-5. Corpus after edit: no case moved, counts unchanged. 6. Commit 1 `a9e3b0d6`.
7. Resync dry run: `CHANGED C1459 gaslab/data/gas_lab_ontology.yaml:411->411 ...` and `moved 0 changed 1 gone 0 claims re-keyed 1`. Only the R1 line; no GONE. `--apply`: the same; candidates.csv C1459 hash `8bdf86cdfb` -> `30cc185d67` and new text.
8. claims.csv W1620 `value` `0.8 – 15.0` -> `0.8 – 1.5` with Python `csv` (LF kept, round-trip byte-identical, field-by-field diff: one field, row 1613 column `value`). Script: `C:/4DApp/recheck/t557_claims.py`.
9. `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`; both files byte-identical to HEAD (not in `git status`). Status counts unchanged: CONFIRMED 437, CONTRADICTED 15, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698. Commit 2 `c7f13649`.
- Two Cowork commits landed on the branch between BASE and commit 1: `e72c7f7b` (PROGRESS.md, REVIEW_T-AUD-561.md) and `0c69426e` (PROGRESS.md, T-AUD-569 task and author files). These are docs only; none touches this row's files.

## VERIFICATION GATE
- 1 gaslab: `292 passed, 3 skipped, 4 deselected` (base 291 + the new test).
- 2 comlab: `1057 passed, 5 skipped`; case_library.html restored.
- 3 wired: `212 passed`.
- 4 counts after: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5 (same as base).
- 5 `20261212_002027` vs `20261212_002438`: no case line, `compared 314`.
- 6 four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- 7 `OK facts: 2081 facts, 3803 claims; ...`.
- 8 `git status --porcelain`: only this note (and the RESULT, before commit 3).
- Criterion 2: `git diff b08cca35 --stat -- labs/gaslab/gaslab/data`: 1 file, 1 insertion, 1 deletion (line 411).
Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff is line 411 of the ontology, the new test, C1459 in candidates.csv, and W1620 `value` in claims.csv. The idle box, hc and lambda keys, and descriptor.py are not touched.
- Provenance: the new literal 1.5 cites `GAS_VOCABULARY §10.2 mild_rich.max` (`GAS_VOCABULARY.md:372` `mild_rich: { min: 0.5, max: 1.5 }`) and W1620.
- Test: it is in the form of `test_t_aud_506_egr_dilution_co`. It selects the edge by `routes_to` and unpacks exactly one match, so a second or missing route fails it.
- py_compile OK; `ruff check` passed; `pyright` 0 errors. `ruff --select S`: 34 S101, of which 33 were already on BASE (`ruff --isolated` on the BASE copy: 33). The new hit is the pytest `assert` idiom used in this file.
- No new field, key or function outside the test, so there is no anti-orphan target.
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline, edits, register, verification | 2026-12-11T23:19:33Z | 2026-12-11T23:25:47Z | 6 | ABSENT (no context meter in this session) |
