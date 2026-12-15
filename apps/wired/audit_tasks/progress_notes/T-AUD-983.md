# T-AUD-983 progress note — ranking trim parity

## Baseline (First action, 2026-12-15T21:36:16Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE = 9129bfbb`.
- Preconditions: no `MISSING` line; `1`; `0`.
- Verification step 2 on BASE: `414 passed, 1 skipped, 4 deselected in 39.81s`.
- Base probe (rank_candidates without trim; classify with the trim shown; classify_top3):
  - WIDEBAND lean, None: `['O2_SENSOR_BIASED_HIGH', 'LEAN_MIXTURE']`, classify `LEAN_MIXTURE`, top3 `[sensor_fault, lean_condition]`
  - WIDEBAND lean, -15: classify `O2_SENSOR_BIASED_HIGH`
  - NARROWBAND lean: same as WIDEBAND
  - NARROWBAND leak, None: `['EXHAUST_AIR_LEAK', 'O2_SENSOR_BIASED_HIGH']`, classify `EXHAUST_AIR_LEAK`

## Readiness
(a) Starting state matches: porcelain is empty, the branch is right, the preconditions print `1`/`0`, and the suite count equals P2. BASE is `9129bfbb`, not `f76ea9e9`. The one commit between them (`git show --stat 9129bfbb`) touches only the DISPATCH/task/authoring docs, so this is SOFT and recorded below.
(b) The new tests fail on BASE for the intended reason: (a) and (c) because O2_SENSOR_BIASED_HIGH stays in the ranked list (the probe above shows it), and (b) with a TypeError on `fuel_trim`.
(c) Expected value I derived myself: `_separate_o2_bias_high_by_trim` with trim None and LEAN_MIXTURE/EXHAUST_AIR_LEAK present drops the bias fault, which gives `[LEAN_MIXTURE]` and `[EXHAUST_AIR_LEAK]`. With -15 < -5 it drops LEAN_MIXTURE, which gives `[O2_SENSOR_BIASED_HIGH]`. This equals classify() in the probe.
(d) No contradiction. classify() also passes `validity=` to `_definitive_match`. R2 asks for `fuel_trim` only ("no other change"), so I do not add validity.
(e) Teach-back: rank_candidates/classify_top3 take `fuel_trim` and run the rule_engine trim separator after resolution, so the ranked head equals classify(). The decisive check is the 5 new cases (red on BASE, green after) plus the suite at 419 passed.

## Assumptions worked past
- BASE `9129bfbb` ≠ P2 base `f76ea9e9`: the extra commit is docs only, and the suite count is the same (SOFT; no blocker file written).

## Signatures (as built)
- `rank_candidates(reading, dna, engine_state, ontology, block_test_passed=False, reading_high=None, fuel_trim: float | None = None) -> list[CandidateScore]`
- `classify_top3(..., reading_high=None, fuel_trim: float | None = None) -> list[tuple[str, float]]`
- These raise no new exception. With `fuel_trim=None`, the separator drops O2_SENSOR_BIASED_HIGH when LEAN_MIXTURE or EXHAUST_AIR_LEAK is a candidate. This is the intended parity change for existing callers.
- Approach: reuse `rule_engine._separate_o2_bias_high_by_trim` (R2). Rejected: a local copy of the rule (R2 forbids it).

## Red gate (new file on BASE ranking.py)
`5 failed in 0.70s`. Failure lines:
- (a) WIDEBAND/NARROWBAND: `AssertionError: assert O2_SENSOR_BIASED_HIGH == LEAN_MIXTURE`
- (b) WIDEBAND/NARROWBAND: `TypeError: rank_candidates() got an unexpected keyword argument 'fuel_trim'`
- (c) `test_leak_no_trim_drops_sensor_bias` FAILED (`assert _HIGH not in ranked`)

## Mutant (R2 separator call deleted)
`3 failed, 2 passed`: both (a) cases and (c) fail, and (b) passes, as R3 predicts. The fixed file was restored from `C:/4DApp/recheck/T-AUD-983/ranking.py.fixed`, and `git diff --stat` again showed 9+/2-.

## VERIFICATION GATE
| step | expected | output |
|---|---|---|
| 1 | `5 passed` | `5 passed in 0.62s` |
| 2 | `419 passed, 1 skipped, 4 deselected` | `419 passed, 1 skipped, 4 deselected in 36.78s` (base `414 passed, 1 skipped, 4 deselected in 39.81s`) |
| 3 | ≥ 6 (base 0) | `6` |
| 4 | nothing for row files after commits | before the commits: ` M ranking.py`, `?? test`, `?? note`. After the last commit: see RESULT |
Task-end gates: py_compile OK. `ruff check`: All checks passed. `ruff --select S`: ranking.py clean; the test file has 10 × S101 (pytest `assert`), the same class as the reference `test_t_aud_673_d11_rank_step0.py` (4 × S101). pyright `0 errors, 0 warnings, 0 informations`. Import sanity `import ok`. isolation `violations: 0`. `audit/scratch/C3/test_c3_probes.py`: `6 failed, 13 passed` on BASE ranking.py and after it, so no colour change (its ranking callers are dtclab). baseline.sh NOT RUN (the task's Verification is the in-scope gate, and the gaslab suite covers the touched file). Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff is 9+/2- in `ranking.py`: the import, 2 params, the pass-through, `fuel_trim=` on `_definitive_match`/`_resolve_candidates`, and the separator call before the `if not candidates` fallback. No other change. `rule_engine.py` is untouched.
- Contracts/provenance: no new literal or threshold. The separator carries its own wiki citation in rule_engine.
- Boundaries: there is no cross-lab import. `_separate_o2_bias_high_by_trim` is a gaslab-internal import, as are the other `_`-names.
- Anti-orphan: `fuel_trim` is read in both functions. The new test is the consumer of the keyword.
- Note: classify() also passes `validity=` to `_definitive_match`. Ranking does not, because R2 limits the change to `fuel_trim`. A residual divergence may exist for paths that read `validity` (not checked; out of scope).
- Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-15T21:36:16Z | 2026-12-15T21:39:45Z | 3.5 | ABSENT |
