# Result

## Status
completed

## Summary
Updated the KR1 boundary-grid inside oracle in `labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` per R1–R4:
- `_containing_boxes` now takes `(reading, dna, boxes, ontology)` and checks grammar-gated exclusions (`SAMPLE_INVALID`, `COOLANT_LEAK_INTERNAL`, `EXHAUST_AIR_LEAK_UPSTREAM`), `requires_dtc`, 5-gas ranges, ontology `signature.lambda` (inclusive via `gaslab.brettschneider.lambda_chem`), and `dna_gate` against `ctx.dna`, without calling `gaslab.rule_engine` or `gaslab.resolution`.
- Inside points with an empty containing list leave `n` (16 points); outside points retain `actual != box` and stay in `n`.
- Re-pinned `_EXPECTED_VALID_POINTS = 412` and `_RATCHET_FLOOR = 399` (`96.8%`, up from `399/428 = 93.2%`), with comments citing `T-AUD-1053` and base sha `7c55e853`, and verified 13 remaining inside misses.
- Confirmed the R4 mutant (`actual == box` on inside points) fails (`297/412 = 72.1% < 399`), then restored `_d_ok`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-19T15:42:46Z` | `2026-12-19T15:50:07Z` | `7.3` | `ABSENT` |

## Files changed
- `labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` (modified)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1053.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1053.md` (created)

## Commands executed
1. First action, preconditions, and `PYTHONPATH` resolution check (`gaslab` and `harness` resolved inside `C:\4DApp\.agy\T-AUD-1053`).
2. Baseline test: `pytest -p no:cacheprovider -q tests/generative/test_t_aud_1049_kr1_rate.py -m slow` → `1 passed in 78.76s (0:01:18)`.
3. Read-only measurement of R1–R2 and mutant on `7c55e853` → `n=412, correct=399 (96.8%), left_n=16, mutant=297/412 (72.1%)`, `13` inside misses, `0` outside misses.
4. `py_compile` + `ruff check` on `labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` → exit 0 / `All checks passed!`.
5. R4 mutant run: `pytest -p no:cacheprovider -q tests/generative/test_t_aud_1049_kr1_rate.py -m slow` → `1 failed in 80.37s (0:01:20)` (`AssertionError: KR1 297/412 = 72.1%; target 95 % (PRD_GASLab KR1); ratchet floor 399`).
6. Verification steps 1–3 (`pytest -m slow`, constant grep, `ruff check`) and step 4 (`git status --porcelain`).

## Validation evidence
- Verification step 1: `1 passed in 81.60s (0:01:21)`
- Verification step 2:
  - `29:_EXPECTED_VALID_POINTS = 412  # T-AUD-1053 on 7c55e853; PRD_GASLab KR1 boundary-grid valid subset`
  - `30:_RATCHET_FLOOR = 399  # T-AUD-1053 on 7c55e853 (96.8%); PRD_GASLab KR1 target >= 95%`
- Verification step 3: `All checks passed!`
- Verification step 4: `git status --porcelain` shows only the 3 authorized files in `### Files to touch ###` (no commits per agy worktree lane rules).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 (`1 passed in 81.60s`), step 2 (`412` and `399`), step 3 (`All checks passed!`), step 4 (only authorized write scope). |
| 2 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-1053.md` § Measurement (R3) records before (`399/428`), after (`399/412`), `16` points leaving `n`, and all `13` remaining inside misses with generating box and classifier result. |
| 3 | MET | R4 mutant failed (`AssertionError: KR1 297/412 = 72.1%; target 95 % (PRD_GASLab KR1); ratchet floor 399`, `1 failed in 80.37s`), recorded in `T-AUD-1053.md` § Mutant run (R4), and restored. |

## Decisions the task did not specify
- Parameter order of `_containing_boxes`: used `(reading: GasReading, dna: GasLabDnaView, boxes: dict[str, FaultBox], ontology: dict[str, Any]) -> list[str]` because `_containing_boxes` is private to `test_t_aud_1049_kr1_rate.py` (grep-confirmed zero external callers) and this puts the point inputs (`reading`, `dna`) before the static lookup tables (`boxes`, `ontology`).

## Pre-existing changes preserved
- None (`git status --porcelain` was clean at First action).

## Rollback
- `git restore labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` and remove the untracked note and result files.

## Remaining risks or uncertainties
- None. Measured values (`n=412`, `correct=399`, `left_n=16`, `inside_misses=13`, `mutant=297/412`) matched the Cowork simulation in Context exactly.
