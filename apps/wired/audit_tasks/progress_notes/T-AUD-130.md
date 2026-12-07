# T-AUD-130 — COMLab test-point bounds to `IDLE_RPM_SOLUTION.md` (inline, Cowork; tier 1, comments only)

Branch `fix/T-AUD-130` from `fix/T-AUD-129`.

## Survey (grep of 2200|2500|2600|2800|3000|3500|4000|4500|5000|650|900|1000|1200 with rpm|idle over `comlab/`)
COMLab holds no RPM band in logic: `EngineStateBucket` is labels; the bands are comments in `schemas/vocabulary.py`,
`analytics/delta_engine.py` and `schemas/ingestion.py`. The one value check is the inbound
`stress_idle_rpm_target: int = Field(ge=2800, le=5000)`.

## Rulings
- Keep the inbound bound 2800-5000: T-AUD-127 bounds VINLab's output to the same `STRESS_MIN`/`STRESS_MAX`, so the
  two sides agree; the comment now says so. Lost: widening to admit a raw U.2 below 2800 (`1NZ-FE` 2500), which
  VINLab no longer emits.
- `HISTORICAL_IDLE_FAULT` (`ff_engine_speed < 1000`) is a freeze-frame idle test, not a test-point band: unchanged.
- The "2500 RPM" texts in `config/proposals/entries.yaml` name the high-idle reading (inside 2500-3000): unchanged.

## Edits (comments only, no executable change)
- `vocabulary.py` EngineStateBucket: curb idle per vehicle ±10 % else 650-900; high idle per vehicle ±10 % else
  2500-3000, never < 2000; stress = VIN target ±10 %.
- `delta_engine.py` (2 comments) and `ingestion.py` (2 docstring/comment texts): ΔTrim at STRESS_IDLE = VIN target
  ±10 % in place of "3500-4500"; the bound comment names T-AUD-127.

## VERIFICATION GATE
- comlab `tests registry`: `920 passed, 5 skipped`; ruff on the 3 files: `All checks passed!`.
- `git diff` shows only `#` comment and docstring lines.

## Time
phase | minutes
---|---
survey + edit + verify | 5
