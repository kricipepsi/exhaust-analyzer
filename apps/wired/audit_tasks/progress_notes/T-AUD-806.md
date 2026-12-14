# T-AUD-806 — Logic fix: zero-carbon lambda (`T-AUD-673 D4`)

## Baseline

- Clock start (UTC): `2026-12-14T13:23:10Z`
- Branch: `agy/T-AUD-806` (worktree lane; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `95fb180a`
- `git status --porcelain`: empty
- Preconditions: `checked` (all 9 required files present)
- Verification step 1 (base): `REPRO D4 lambda_chem(pure_air)=1.0 cranking_validity=VALID o2_bias=O2_SENSOR_BIASED_LOW vs lean ceiling 2.5 (o2_bias=None)`
- Verification step 2 (base): `330 passed, 1 skipped, 4 deselected in 13.95s`

## Readiness challenge

- (a) Starting state matches task: `BASE` `95fb180a` is clean on worktree branch `agy/T-AUD-806` (expected per lane rules), all 9 precondition files exist, probe D4 prints `REPRO D4 lambda_chem(pure_air)=1.0 ...`, and the GASLab suite prints `330 passed, 1 skipped, 4 deselected`.
- (b) Test fails for intended reason: `lambda_chem()` in `labs/gaslab/gaslab/brettschneider.py` returns `1.0` for every `carbon_sum == 0` sample regardless of `o2`, so pure air (`o2=20.9`) gets `1.0` instead of `math.inf` and `process()` does not clamp to `2.5`.
- (c) Independently derived decisive expected value compared with test: per `GAS_VOCABULARY.md` §6.1, when `carbon_sum == 0` and `o2 > 0`, numerator `o2 > 0` over denominator `0` yields `+∞` (`math.inf`), which `process()` clamps via `min(max(math.inf, 0.5), 2.5) == 2.5`; when `o2 == 0` as well (all gases 0), `0/0` keeps the `1.0` sentinel. This matches R1, R4, and probe D4 (`NOREPRO D4`).
- (d) No contradiction or missing decision prevents implementation: all 13 unclamped `lambda_chem(` call sites in `resolution.py` (6 calls) and `rule_engine.py` (7 calls) perform only bound/order comparisons (`safe`); `process.py` already clamps with `min(max(lambda_val, 0.5), 2.5)` which handles `math.inf` cleanly.
- (e) Teach-back: Update `brettschneider.lambda_chem()` so zero-carbon samples return `math.inf` when `o2 > 0` and keep `1.0` when `o2 == 0`, update the matching zero-carbon lines in `LLD_GASLab.md` and `DLD_GASLab.md`, and add four unit tests covering pure air, cranking `process()` clamping to `2.5`, a normal finite reading, and all-zero `1.0`. The decisive check is probe D4 flipping from `REPRO D4` to `NOREPRO D4` and the GASLab suite rising from 330 to 334 passed with `apps/wired` unchanged at 282 passed.

### Assumptions worked past

- `resolution.py` has 6 `lambda_chem(` call expressions (lines 166, 329, 343, 344, 502, 503) and `rule_engine.py` has 7 (lines 118, 354, 362, 377, 421, 424, 428) vs the task's summary counts of 5 and 6; all 13 are pure comparisons (`safe`) and all 13 are listed in the RESULT.

## Design note

- Signature: `lambda_chem(reading: GasReading, hcv: float | None = None) -> float` (unchanged; raises no new exceptions).
- Boundary cases:
  - `carbon_sum == 0` and `o2 > 0` (pure air, e.g. `o2=20.9`): returns `math.inf`; `process()` clamps to `2.5`.
  - `carbon_sum == 0` and `o2 == 0` (all-zero sample): returns `1.0` sentinel.
  - `carbon_sum > 0` (normal exhaust reading): unchanged Brettschneider 5-gas formula, finite float.
- Approach chosen: `if o2 > 0: return math.inf` then `return 1.0` inside `if carbon_sum == 0:`.
- Approach rejected: clamping inside `lambda_chem()` (violates R1 and `GAS_VOCABULARY.md` §6.1 where `lambda_chem` is pure chemistry and `process()` owns payload clamping).

## VERIFICATION GATE

- Verdict: `CLEAN`
- Red gate: `tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py` ran before editing `brettschneider.py` → `2 failed, 2 passed` (`test_pure_air_zero_carbon_returns_positive_infinity` and `test_process_clamps_pure_air_lambda_to_lean_ceiling_at_cranking` failed with `1.0 != inf` and `1.0 != 2.5`; normal and all-zero passed).
- Static checks on touched `.py` files (`labs/gaslab/gaslab/brettschneider.py`, `labs/gaslab/tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py`):
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S`: 0 issues in `brettschneider.py` (5× S101 `assert` in pytest unit test file only)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)
- Verification step 1 (probe D4): `NOREPRO D4` (flipped from base `REPRO D4 lambda_chem(pure_air)=1.0 cranking_validity=VALID o2_bias=O2_SENSOR_BIASED_LOW vs lean ceiling 2.5 (o2_bias=None)`)
- Verification step 2 (GASLab suite): `334 passed, 1 skipped, 4 deselected in 13.92s` (up from base `330 passed, 1 skipped, 4 deselected`; +4 new tests; PIN `test_t_aud_723_bdd_orphans.py::test_all_zero_sample_lambda_sentinel_and_invalid` passed unedited: `1 passed, 8 deselected in 0.40s`)
- Verification step 3 (`apps/wired` suite): `282 passed in 34.20s` (unchanged from base)
- Verification step 4 (`git status --porcelain`): only files listed in `### Files to touch ###` (no edits to `process.py`, probes, or ledger).

## CODE REVIEW

- **Axis 1 — Scope (BLOCKING): PASS.** Every changed line traces directly to R1 (`brettschneider.py` zero-carbon branch + `import math`), R1b (`LLD_GASLab.md` and `DLD_GASLab.md` zero-carbon lines only), and R4 (new 4-test unit file). `process.py` was not touched (R2). Out-of-scope items untouched.
- **Axis 2 — Contracts (BLOCKING): PASS.** No new payload fields or schema changes; `GasLabPayload.lambda_chem` remains clamped to `[0.5, 2.5]` by `process.py`.
- **Axis 3 — Provenance (BLOCKING): PASS.** Both zero-carbon branches in `brettschneider.py` cite `GAS_VOCABULARY §6.1` ("O₂ near 20.9 %, others ≈ 0" and "All gases ≈ 0").
- **Axis 4 — Boundaries (BLOCKING): PASS.** No cross-lab imports added; `brettschneider.py` imports only `math` from stdlib and `gaslab.contracts`.
- **Axis 5 — Tests: PASS.** Four fast, deterministic unit tests, no network, covering (a) pure air `+inf`, (b) `process()` cranking clamp `2.5`, (c) normal finite reading in `[0.9, 1.1]`, (d) all-zero `1.0` sentinel.
- **Axis 6 — Structural craft (WARNING): PASS.** Minimal, idiomatic guard (`if o2 > 0: return math.inf; return 1.0`). All 13 unclamped `lambda_chem(` call sites in `resolution.py` (6) and `rule_engine.py` (7) audited and confirmed `safe` (comparison/range checks only).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| full-task | 2026-12-14T13:23:10Z | 2026-12-14T13:26:34Z | 3.40 | ABSENT |
