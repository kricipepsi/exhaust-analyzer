# T-AUD-431 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-417 class review, CONTRADICTED anchor RK0240 (`wikiaudit/RULINGS.csv` row T-AUD-417). Tier 2 code row:
no survey, `Plan: NONE`; review re-runs the Verification and a second model reviews the result. Runs on Opus 5.5
medium (operator 2026-12-10: tier 2 on Opus for this session only).

### Verified context ###
1. P1 grep (2026-12-10, `fix/T-AUD-431`): 5 lines; 3 guards (ui_payload.py:91, composition.py:112, ingestion.py:376),
   plus the ranges test (reads the constants) and the shim field map (no value).
2. Baselines (2026-12-10, `fix/T-AUD-431` at 1ef3df27): wired `209 passed`, v7 `61 passed`, UI `138 passed`, COMLab
   `403 passed`; ruff on the three modules `All checks passed!`; `git status --porcelain` empty after the runs.
3. Simulation of R4 on the unmodified tree (`$PY -c` from apps/wired/tests): `_out_of_range_input(-5.0)` returns
   `('OBD_INPUT_OUT_OF_RANGE', ...)`; `_run_obdlab(... -5.0)` raises `ValueError ... outside 0.0–100.0`;
   `_out_of_range_input(-100.5)[0] == 'OBD_INPUT_OUT_OF_RANGE'`. So 2 NEW fail, 1 PIN passes (R5).
4. `test_run_obdlab_accepts_every_range_edge` feeds every low edge through `_run_obdlab`, so R2 without R3 fails it.
5. Design: `V3_C6_SYNTH_BANDS_2026-07-05.md` "low margin or exceeded limit emits O2_LAZY_OR_BIASED" (grep count 1).

### Rulings and the tradeoff that lost ###
- **-100.0** as the low edge (same as `mode06_min_margin_pct`). Lost: -1000 like the catalyst margin (no measured
  need; -100 % already means the result is twice the limit away).
- **No shim test**: `_sensor_dynamics_state` reads the raw dict without a range check, so a negative margin already
  maps to O2_LAZY_OR_BIASED there (`<= 10.0`); the defect is only the input guards.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | before: `209 passed` (after: +3 → 212) |
| step 1 (R4 +3) | SIMULATED | Verified context 3: the three R4 assertions on the unmodified tree give 2 fail, 1 pass |
| step 2 | RAN | `61 passed` |
| step 3 | RAN | `138 passed` |
| step 4 | RAN | `403 passed` |
| step 5 | RAN | ruff `All checks passed!` on the three modules before the edit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-431: a failed Mode 06 O2 monitor (negative margin) no longer aborts the diagnosis.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
