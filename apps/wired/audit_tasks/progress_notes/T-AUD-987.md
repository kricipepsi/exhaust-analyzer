# T-AUD-987 progress note: freeze the ranking scale

## Baseline (First action, 2026-12-16T21:05:53Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
34855fc0
```
BASE = `34855fc0`. `git diff --stat 02fff193 HEAD -- labs/gaslab apps/wired` shows only 4 audit doc files
(DISPATCH.md, PROGRESS.md, this task file, its authoring sidecar). The code is the same as at `02fff193`.

Preconditions: no `MISSING` line, `1`, no `EXISTS` line.

P1: `{'hc': 412.5, 'co': 0.55, 'co2': 5.0, 'o2': 1.45, 'nox': 100.0, 'lambda': 0.16499999999999992}`.
P2: `59: Medians for the shipped ontology (30 of 34 faults): hc 375, co 0.5, co2 5, o2 0.75, nox 100,` and `63: m = _typical_widths(faults)`.
P3 (`freeze2.py`): `valid 5859 frozen changes classify/rank 0`; probe medians hc 375.0, o2 0.75; live unrelated
moves 27 (WORN_VALVE_SEALS -> WORN_ENGINE); frozen 0.
P4 (`freeze3.py`): `WORN_ENGINE base 4.5293 probe-live 4.7867`, `WORN_VALVE_SEALS base 4.4479 probe-live 4.8727`.

Verification on base:
1. `no tests ran in 0.22s`
2. `595 passed, 1 skipped, 4 deselected in 33.30s`
3. `322 passed in 31.82s`
4. `1`
5. (no lines)

## Readiness

- (a) Starting state matches: clean tree, named branch, preconditions and P1-P5 as pinned (HEAD is a docs-only child of `02fff193`).
- (b) The new test fails for the intended reason on BASE: (a) and (b) assert on values, which the live median moves under the P3 probe; (c) fails because the constant is absent (read as a module attribute, so (a) and (b) still collect).
- (c) Decisive values derived independently by `freeze3.py`: base 4.5293 / 4.4479 against probe-live 4.7867 / 4.8727; with the frozen scale the probe value must equal the base value.
- (d) No contradiction. `_typical_widths` and `statistics` have no other user in `labs/gaslab`, `apps` or `audit` (`grep -rn`), so R2 removes both.
- (e) Teach-back: `_ranking_specificity` divides by a fixed constant `_RANKING_SCALE_WIDTHS` (P1) in place of medians recomputed from the ontology, so a box edit on one fault no longer reorders other faults. The decisive check is that WORN_ENGINE and WORN_VALVE_SEALS keep their base specificity, and the WORN reading keeps WORN_VALVE_SEALS, under the P3 probe edit.

## Assumptions worked past

- BASE is `34855fc0`, not `02fff193`; the gaslab and apps/wired code is the same at both (diff above).

## Interfaces

- `_RANKING_SCALE_WIDTHS: dict[str, float]` (module constant, new).
- `_ranking_specificity(name: str, faults: dict) -> float` and `_candidate_rank(name: str, faults: dict) -> tuple[bool, float]`: unchanged signatures. `faults` is still used for the fault's own signature and the catch-all test.
- Removed: `_typical_widths(faults: dict) -> dict[str, float]` (raised `ValueError` on a 0 median; the constant has no 0).
- Approach chosen: R1/R2 as ruled. Rejected: per-pair widths (R1, lost alternative).

## Red gate (new test on BASE, before the rule_engine edit)

`pytest -q tests/unit/test_t_aud_987_frozen_ranking_scale.py` → `4 failed in 0.50s`:
- (a) WORN_ENGINE: `assert 4.786666666666667 == 4.5293 ± 1.0e-04`; WORN_VALVE_SEALS: `assert 4.872727272727273 == 4.4479 ± 1.0e-04` (the shipped-ontology assert on the line above passed).
- (b) `- WORN_VALVE_SEALS + WORN_ENGINE` on the probe ontology (the shipped-ontology assert passed).
- (c) `AttributeError: module 'gaslab.rule_engine' has no attribute '_RANKING_SCALE_WIDTHS'`.

Test count n = 4 (a is parametrised over the two WORN faults).

## Mutant (in memory, `C:/4DApp/recheck/scratch/t987/mutant.py`)

Patches `gaslab.rule_engine._ranking_specificity` back to `m = _typical_widths(faults)` (live medians), then runs the
R3 file: `3 failed, 1 passed`. (a) x2 and (b) fail; (c) passes, as expected (it reads the constant only).

## VERIFICATION GATE

| step | expected | after | result |
|---|---|---|---|
| 1 | `4 passed` | `4 passed in 0.39s` | PASS |
| 2 | `599 passed, 1 skipped, 4 deselected` | `599 passed, 1 skipped, 4 deselected in 19.85s` | PASS |
| 3 | `322 passed` | `322 passed in 31.62s` | PASS |
| 4 | `0` | `0` | PASS |
| 5 | the four paths only | before commit: ` M labs/gaslab/gaslab/rule_engine.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-987.md`, `?? labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py` (RESULT not yet written) | PASS |

Task-end gate (skill): py_compile OK; `ruff check` all passed; `ruff check --select S`: 5 x S101 `assert` in the
test file only (the suite convention: the sibling `test_t_aud_673_d3_specificity.py` gives 3 S101); pyright `0 errors`;
deployed-layout import `IMPORT_OK`; `audit/tools/isolation.py` `violations: 1` (≤ 4); anti-orphan: `_RANKING_SCALE_WIDTHS`
is read by `_ranking_specificity` and the R3 test. `bash audit/tools/baseline.sh`: NOT RUN (the C5 probes alone take
about 140 s, over the share of the 5 min command limit; the two suites that cover `rule_engine.py` ran in full, steps 2-3).

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff touches only `_GAS_KEYS`'s neighbour (new constant), the `statistics` import, `_typical_widths`
  (removed) and `_ranking_specificity` (docstring + one line). No edit to `ranking.py`, the ontology or any signature. PASS.
- Contracts: no payload field added. PASS.
- Provenance: the constant carries the R1 comment word for word (two lines). PASS.
- Boundaries: no new import; `statistics` removed. PASS.
- Tests: no network; the probe ontology is a deep copy, so the module-scoped shipped ontology is not mutated. PASS.
- Finding (not in scope, not changed): the docstring still cites the T-AUD-921 numbers "LEAN_MISFIRE 86.05 beats
  LEAN_MIXTURE 88.39". The scale is the same before and after this change, and today it gives 74.33 and 76.59
  (`_ranking_specificity` on `load_ontology()`). The order still holds, so the numbers are stale but the claim is
  true. Left as is (R2 names only the P2 sentence).
- Finding: `C:/4DApp/recheck/scratch/fam987/freeze2.py` and `freeze3.py` read `re_._typical_widths`, so they now
  raise `AttributeError`. They are Cowork's scratch probes, outside the repo; R2 mandates the removal.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + readiness + red + implement + verify | 2026-12-16T21:05:53Z | 2026-12-16T21:10:20Z | 4.5 | ABSENT |
