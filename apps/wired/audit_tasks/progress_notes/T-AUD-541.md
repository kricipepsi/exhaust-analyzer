# T-AUD-541 progress note — gaslab TIMING_OVER_ADVANCED clean-idle gate

BASE_RUN: 20261212_000254
BASE: a64858f6

## Baseline (First action, 2026-12-11T23:01:45Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `git rev-parse --short HEAD` → `a64858f6`.
- `HC_FACTOR: float = 0.0006` at `contracts.py:25` (P4, T-AUD-553 landed).
- P0 at `resolution.py:424`, P1 at `:425`, P2 at `:427`.
- Preconditions: `checked`, no `MISSING`.
- Step 1 gaslab: `289 passed, 3 skipped, 4 deselected`. Step 2 comlab: `1057 passed, 5 skipped`. Step 3 wired: `212 passed`.
- Step 6: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`.
- v7 base counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5.

## Readiness
(a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a64858f6`, P0-P2 at 424/425/427, P4 = 0.0006.
(b) The NEW test fails for the intended reason: on the base, `apply_differentiators(["CAM_TIMING_ADVANCED"], idle(150,0.25,13.0,0.9,40), ..., reading_high=(50,0.3,13.5,0.5,1500))` returns `['TIMING_OVER_ADVANCED']` (python one-liner against BASE), because the old gate admits the false-lean idle (λ 1.0326).
(c) Independent Brettschneider (Hcv 1.7261, Ocv 0.0175, K1 0.0006, by hand formula): R2 idle readings give λ 1.0007 and 1.0010 (task figures); code `lambda_chem` gives 1.0009 and 1.0012. Both inside 0.97-1.03; old idle 1.0326 and 1.0397 are outside it, and CO2 13.0/12.5 with O2 0.9/1.0 fall outside O2 0.0-0.5. 2500 reading λ 1.019 stays inside `toa_nox_spike`'s 1.0-1.06.
(d) No contradiction. P3 (289 passed) already holds on the base, because R1 + R2 move the two tests together; after R3 expect 290 passed.
(e) Teach-back: replace the CO2, O2 and λ bands of `toa_clean_idle` with the ontology's healthy-idle bands (13-16, 0-0.5, 0.97-1.03), move two test readings into them, add one test proving the old false-lean idle no longer routes to TIMING_OVER_ADVANCED, then re-key the gaslab-code register. Decisive check: the NEW test is red on BASE and green after, gaslab shows 290 passed with no failures, and the register dry run shows only the three R1 lines as CHANGED.

## Assumptions worked past
- The inline comment `# lambda around 1.03 — clean idle` on the R2 test reading is updated to `1.00` along with the docstring, so the comment does not contradict the new reading.
- λ values in docstrings and comments follow the task's figures (1.00). Code `lambda_chem` differs by 0.0002 (see readiness (c)). Neither value is decisive.

## Red gate (R3)
On BASE code, `pytest tests/unit/test_rule_engine.py -k t_aud_541` → `1 failed`; failing line:
`assert "TIMING_OVER_ADVANCED" not in result, result` → `AssertionError: ['TIMING_OVER_ADVANCED']`. After R1: passes.

## Register (R5)
- Dry run: `CHANGED K0092 :424`, `CHANGED K0093 :425`, `CHANGED K0095 :427`; `RESYNC gaslab-code base=a64858f6 moved 0 changed 3 gone 0 claims re-keyed 3 crosscheck rows 0 (dry run)`. All three are R1 lines; no GONE line.
- `--apply`: same line without `(dry run)`. Wrote `candidates_gaslab.csv` only; `claims_gaslab.csv` and `crosscheck_gaslab.csv` not written (line numbers unchanged).
- `claims_gaslab.csv` value fields via Python `csv` (LF kept, round trip byte-identical asserted first): GK0083 `13.0 – 16.0`, GK0084 `0.0 – 0.5`, GK0086 `0.97 – 1.03`.
- `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`; both byte-identical to HEAD (no git diff). No status count changed (CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698 before and after).

## VERIFICATION GATE
1. gaslab: `290 passed, 3 skipped, 4 deselected` (P3 289 + NEW test). No `failed`.
2. comlab: `1057 passed, 5 skipped`. case_library.html restored.
3. wired: `212 passed`.
4. v7 counts after (run `20261212_000627`): fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5. Identical to BASE_RUN.
5. No case line; `compared 314`. Note: `verdict.confidence` is absent in all 314 results (the key is `confidence_score`), so step 5's confidence column compares None to None. Cross-check: full `verdict` dict compared across the two runs → 0 of 314 differ.
6. Four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
7. `OK facts: 2081 facts, 3803 claims; ...` (counts as baseline).
8. `git status --porcelain`: only this note before commit 3.
Python gates: py_compile OK; `ruff check` all passed; `ruff --select S`: 162 S101 (base 161; +1 is the NEW test's assert, same pattern as every test; `resolution.py` alone: all passed); pyright `0 errors, 0 warnings`.
Verdict: CLEAN.

## CODE REVIEW
- Scope: `git diff a64858f6 HEAD --stat -- labs/gaslab/gaslab` → `resolution.py | 6 +++---` (3 lines). Test diffs: R2 readings + docstring/comment λ, R3 test. Register: 3 candidate lines, 3 claim values. Nothing else.
- Contracts: no new field. Provenance: each new literal carries the R1 citation word for word. Boundaries: no import change.
- HC, CO, NOx conditions of `toa_clean_idle` and all of `toa_nox_spike` unchanged (diff shows only lines 424, 425, 427).
- Branch note: Cowork commits f30725f1, 7742a396, 9f283080, 11807e53 (T-AUD-548/564, `PROGRESS.md` only) landed on the branch between BASE and commit 1; not this row's.
Findings: none blocking.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-11T23:01:45Z | 2026-12-11T23:07:18Z | 5.5 | ABSENT |
