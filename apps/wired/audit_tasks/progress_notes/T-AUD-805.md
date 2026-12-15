# T-AUD-805 progress note

## Baseline

First action (2026-12-14T23:06:18Z): `git status --porcelain` showed only files of parallel rows (T-AUD-814, T-AUD-775,
T-AUD-825, T-AUD-671 D12); branch `audit-T-AUD-fixes-20261211`; `BASE=6f390eab`.
Parallel rows committed on the same branch during this session (HEAD 6f390eab -> e99e51d4 -> 44ec3198).

Preconditions: `checked`, no `MISSING` line.

Verification on base:
1. `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True vs LEAN_MISFIRE (abstained=False)`
2. `348 passed, 1 skipped, 4 deselected in 34.79s` (task says 345: see Assumptions)
3. first run `1 failed, 281 passed`; rerun `282 passed in 42.13s` (see Assumptions)
4. parallel-row lines only.

## Readiness

- (a) Starting state matches: branch and clean scope as stated; probe REPRO with the exact base line. Gaslab count is 348, not 345 (soft, below).
- (b) The new test (a) and (c) fail on BASE: classify gives LEAN_MIXTURE; raw sum of an envelope-equal entry is far above 6 (failure lines below).
- (c) Independent value: envelopes from all 34 ontology entries are hc 0..20000, co 0..15, co2 0..22, o2 0..22, nox 0..5000, lambda 0.5..2.5. Normalised LEAN_MISFIRE = 3.0720 < LEAN_MIXTURE = 3.2239, so LEAN_MISFIRE ranks first.
- (d) No contradiction prevents implementation. `ranking.py` also calls `_specificity` (out of scope, it takes the new value as is).
- (e) Teach-back: `_specificity` divides each gas width by that gas's envelope width over the passed-in faults, skipping zero envelopes. The decisive check is probe D3 printing `NOREPRO D3` and the new test file passing, with gaslab and wired suites free of failures.

Signature unchanged: `_specificity(name: str, faults: dict) -> float`; raises `KeyError` as before when `name` or a gas key
is absent from the named entry. Approach chosen: compute the envelope inside `_specificity` on each call (34 x 6 values, cheap,
no memo over a mutable dict). Rejected: a module-level helper or cache (write scope is `_specificity` only; a memo keyed
on the dict would go stale).

## Assumptions worked past

- Gaslab base count 348 passed, not 345: earlier accepted rows on this branch (for example T-AUD-803) added tests. I take the after-state as 348 + this row's 3 new tests = 351.
- The first wired run (1 failed) ran while a parallel row edited `apps/wired/tests/test_t_coma_*` files and then committed; the rerun on a settled tree gave `282 passed`, matching the task. Not caused by this row.
- `BASE` moved under parallel commits, so criterion 3 is checked with `git diff BASE --stat -- <this row's paths>` and with the stat of this row's own commits.
- Test (b) passes on BASE. R4 says the raw-width mutant fails only (a) and (c), so (b) is a guard, not a red test. I read criterion 2 as applying to (a) and (c).

## Red gate (new tests on BASE)

- (a) `AssertionError: assert <ChemicalSign...LEAN_MIXTURE'> == <ChemicalSign...LEAN_MISFIRE'>`
- (c) `assert 6047.4 == 6 ± 6.0e-06`
- (b) passed (see Assumptions).

## After the R1/R2 patch

- Probe step 1: `NOREPRO D3`.
- Gaslab step 2: `3 failed, 348 passed, 1 skipped, 4 deselected in 47.07s` (the 3 new tests passed; 345 old + 3 new = 348 passed plus 3 failing old tests):
  - `test_rule_engine.py::test_poa_stays_on_severe_persistent_hc_lambda_mismatch`: now INCOMPLETE_OXIDATION, expected POA_SIGNATURE.
  - `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable`: TIMING_RETARDED unreachable.
  - `test_validators.py::test_chemical_signature_30_values_emit`: TIMING_RETARDED missing.
- Step 3 (wired) not run with the patch: the row stopped at step 2.

## Blocked

R3 check, boxes as (min, max) per gas hc, co, co2, o2, nox, lambda:
1. POA pin. Old POA_SIGNATURE (500,20000) (0,15) (0,14.5) (0,22) (0,5000) (0.5,2.5), 5.6341. New INCOMPLETE_OXIDATION (200,20000) (0.5,15) (0,13) (0,22) (0,5000) (0.5,2.5), 5.5476. The new winner is wider on hc, so R3 forbids the re-pin. Hand-back stop (b).
2. TIMING_RETARDED reachability. In its box (reading hc 50, co 0.2, co2 14, o2 0.2, nox 20), FLAT_CAMSHAFT (0,100) (0,0.5) (13,16) (0,0.5) (0,100) (0.97,1.03) = 0.2474 now beats TIMING_RETARDED (0,100) (0,0.5) (11,16) (0,0.5) (0,50) (0.97,1.03) = 0.3283. Under the raw sum TR = 156.06 < FC = 204.06, because nox ppm dominated. These tests pin reachability, not a winner, so R3 allows no re-pin. Hand-back stop (b).

Record: `apps/wired/audit_tasks/progress_notes/T-AUD-805.blocker.json` (validator `OK`). Both findings are hard: a re-pin or a reachability exemption is a domain ruling for Cowork.
Work is kept at `C:/4DApp/recheck/T-AUD-805/` (`rule_engine_specificity.patch`, `test_t_aud_673_d3_specificity_normalised.py`). I restored the branch tree with `git restore -- labs/gaslab/gaslab/rule_engine.py` and moved the new test there, so parallel rows on the shared branch do not run red gaslab tests. To re-apply: `git apply` the patch and copy the test back to `labs/gaslab/tests/unit/`.

## VERIFICATION GATE

BLOCKED: step 1 `NOREPRO D3` (with patch); step 2 `3 failed` (with patch); step 3 NOT RUN (with patch), `282 passed` on base; step 4 shows only this row's note, blocker and result, plus parallel-row files.

## CODE REVIEW

No code committed. Patch scope: `_specificity` body and docstring only; `_candidate_rank` tuple unchanged; no new number or fault name; a zero envelope is skipped. ruff and pyright NOT RUN: the patch was not kept on the branch.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + red gate + patch + hand-back | 2026-12-14T23:06:18Z | 2026-12-14T23:13:51Z | 7 | ABSENT |
