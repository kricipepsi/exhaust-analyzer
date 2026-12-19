# T-AUD-996 progress note

## Baseline

- Clock start (UTC): `2026-12-19T10:22:04Z`
- `git status --porcelain`: empty (clean tree)
- `git branch --show-current`: `agy/T-AUD-996` (worktree lane branch; expected per lane rules)
- `git rev-parse --short HEAD`: `87cd2018` (`BASE`)
- `T-AUD-996` count in `labs/gaslab/gaslab/resolution.py`: `0`
- `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` count in `labs/gaslab/gaslab/resolution.py`: `1` (line 590)
- Preconditions: `checked`, no `MISSING` line
- Import check with `PYTHONPATH="$PWD\labs\gaslab;$PWD\apps\wired"`: `gaslab.__file__` -> `C:\4DApp\.agy\T-AUD-996\labs\gaslab\gaslab\__init__.py`
- `grep -n "CAM_TIMING_RETARDED_MAP" labs/gaslab/tests/unit/test_rule_engine.py`:
  - `test_cam_timing_retarded_map_partially_normalises` (lines 999–1017, Euro 2)
  - `test_cam_map_fallback_needs_partial_normalisation` (lines 1574–1594, default `_dna()`, `_CAM_MAP_IDLE` + `high`)
- Verification step 3 on `BASE`: `665 passed, 1 skipped, 4 deselected in 32.25s`
- Verification step 4 on `BASE`: `Accuracy Cases: 120/274 passed (43.80%)`

## Readiness

(a) Starting state matches the task: clean tree, worktree branch `agy/T-AUD-996`, `BASE` `87cd2018`, counts `0` and `1`, preconditions `checked`, gaslab suite `665 passed, 1 skipped, 4 deselected`, v7 `Accuracy Cases: 120/274 passed (43.80%)`.
(b) On `BASE`, both R2(a) idle-only readings (`hc=450, co=4.5, co2=11.5, o2=0.3, nox=5` and `hc=420, co=5.5, co2=11.0, o2=0.2, nox=5`) classify `CAM_TIMING_RETARDED_MAP` first and `RICH_MIXTURE` second, so R2(a) fails for the intended reason before R1 is applied, while R2(b) passes.
(c) Independently computed Brettschneider lambda and validity: reading 1 has `lambda=0.8692` (`VALID`), reading 2 has `lambda=0.8406` (`VALID`); both overlap `CAM_TIMING_RETARDED_MAP` and `RICH_MIXTURE` at `STABILIZED_IDLE`. With `reading_high=None` (or `INVALID`) and `"RICH_MIXTURE" in survivors`, R1 removes `CAM_TIMING_RETARDED_MAP`, leaving `RICH_MIXTURE` first in both `classify` and `rank_candidates`.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: insert the R1 idle-only guard in `labs/gaslab/gaslab/resolution.py::apply_differentiators` directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` so an idle-only (or `INVALID` high-idle) reading in the `CAM_TIMING_RETARDED_MAP` / `RICH_MIXTURE` overlap keeps `RICH_MIXTURE` and drops `CAM_TIMING_RETARDED_MAP`, while preserving the 2500 RPM cam-MAP route. Decisive check: the new test `test_t_aud_996_cam_map_idle_only.py` fails on `BASE` for (a) and passes after R1, the full gaslab suite passes with the new tests added, and `apps/wired/v7/run_suite.py` remains `Accuracy Cases: 120/274 passed (43.80%)`.

## Assumptions worked past

- `test_rule_engine.py` has two tests asserting `CAM_TIMING_RETARDED_MAP` with `reading_high`: `test_cam_timing_retarded_map_partially_normalises` (lines 999–1017, Euro 2) and `test_cam_map_fallback_needs_partial_normalisation` (lines 1574–1594, default `_dna()`). R2(b) reuses `test_cam_map_fallback_needs_partial_normalisation` because it uses the exact `_dna()` defaults named in R2.
- Lane rules override git commit/branch instructions: work stays uncommitted on worktree branch `agy/T-AUD-996` for Cowork promotion.

## Red gate and mutant

- On `BASE` (equivalent to deleting the R1 lines): `test_t_aud_996_cam_map_idle_only.py` ran with `test_a_idle_only_overlap_keeps_rich_mixture[co_4.5_hc_450]` FAILED (`CAM_TIMING_RETARDED_MAP != RICH_MIXTURE`), `test_a_idle_only_overlap_keeps_rich_mixture[co_5.5_hc_420]` FAILED (`CAM_TIMING_RETARDED_MAP != RICH_MIXTURE`), and `test_b_cam_map_with_2500_rpm_reading_still_holds` PASSED.

## VERIFICATION GATE

| step | expected after | observed |
|---|---|---|
| 1 | `1` (base `0`) | `1` |
| 2 | all passed, no `failed` | `126 passed in 1.05s` |
| 3 | base (`665`) + NEW (`3`) = `668 passed, 1 skipped, 4 deselected`, no `failed`/`error` | `668 passed, 1 skipped, 4 deselected in 32.08s` |
| 4 | equal to base (`Accuracy Cases: 120/274 passed (43.80%)`) | `Accuracy Cases: 120/274 passed (43.80%)` |
| 5 | only this task's write scope (uncommitted in agy worktree per lane rules) | verified by final `git status --porcelain` |

Static checks:
- `py_compile` on `labs/gaslab/gaslab/resolution.py` and `labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py`: exit 0.
- `py -m ruff check` on both files: `All checks passed!`.
- `py -m ruff check --select S labs/gaslab/gaslab/resolution.py`: `All checks passed!`.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both files: `0 errors, 0 warnings, 0 informations`.

Verdict: **CLEAN**.

## CODE REVIEW

- Scope: `labs/gaslab/gaslab/resolution.py` has only the 3-line R1 insertion (plus blank line) directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)`. No other production file or line was touched.
- Contracts: no new payload field or schema change.
- Provenance: no new numeric literals added in production code.
- Boundaries: `sample_validity` and `SampleValidity` were already imported in `resolution.py`; no cross-lab imports.
- Tests: `labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py` uses inline `GasReading` and `_dna()` defaults, no network, covers R2(a) (`classify` and `rank_candidates`) and R2(b) (`test_cam_map_fallback_needs_partial_normalisation` reading pair).
- Craft: minimal, idiomatic list comprehension matching surrounding survivor filters in `apply_differentiators`.

Verdict: **CLEAN**.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-19T10:22:04Z | 2026-12-19T10:25:52Z | 4 | ABSENT |
