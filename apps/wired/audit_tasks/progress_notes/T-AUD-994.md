# T-AUD-994 progress note

## Baseline

- Clock start (UTC): `2026-12-19T10:33:50Z`
- `git status --porcelain`: empty (clean tree)
- `git branch --show-current`: `agy/T-AUD-994` (worktree lane branch; expected per lane rules)
- `git rev-parse --short HEAD`: `0c84a5be` (`BASE`)
- `T-AUD-994` count in `labs/gaslab/gaslab/resolution.py`: `0`
- `T-AUD-996` count in `labs/gaslab/gaslab/resolution.py`: `1` (line 590)
- Preconditions: `checked`, no `MISSING` line
- Import check with `PYTHONPATH="C:\4DApp\.agy\T-AUD-994\labs\gaslab;C:\4DApp\.agy\T-AUD-994\apps\wired"`:
  - `gaslab.__file__` -> `C:\4DApp\.agy\T-AUD-994\labs\gaslab\gaslab\__init__.py`
  - `wired.__file__` -> `C:\4DApp\.agy\T-AUD-994\apps\wired\wired\__init__.py`
- Verification step 3 on `BASE`: `668 passed, 1 skipped, 4 deselected in 33.51s`
- Verification step 4 on `BASE`: `Accuracy Cases: 120/274 passed (43.80%)`

## Readiness

(a) Starting state matches the task: clean tree, worktree branch `agy/T-AUD-994`, `BASE` `0c84a5be`, counts `0` (`T-AUD-994`) and `1` (`T-AUD-996`), preconditions `checked`, gaslab suite `668 passed, 1 skipped, 4 deselected`, v7 `Accuracy Cases: 120/274 passed (43.80%)`.
(b) On `BASE`, all three R3(a) idle-only readings classify `WORN_VALVE_SEALS` first (`['WORN_VALVE_SEALS', 'WORN_ENGINE']`), so R3(a) fails for the intended reason before R1 is applied, while R3(b) passes.
(c) Independently computed Brettschneider lambda and validity on `BASE`:
    - `GasReading(hc=180, co=0.3, co2=14.0, o2=0.1, nox=50)` -> `lambda=0.9884`, `VALID`, `classify=WORN_VALVE_SEALS`, `ranked=['WORN_VALVE_SEALS', 'WORN_ENGINE']`;
    - `GasReading(hc=240, co=0.35, co2=14.2, o2=0.2, nox=60)` -> `lambda=0.9895`, `VALID`, `classify=WORN_VALVE_SEALS`, `ranked=['WORN_VALVE_SEALS', 'WORN_ENGINE']`;
    - `GasReading(hc=120, co=0.2, co2=13.5, o2=0.3, nox=20)` -> `lambda=1.0038`, `VALID`, `classify=WORN_VALVE_SEALS`, `ranked=['WORN_VALVE_SEALS', 'WORN_ENGINE']`.
    With `reading_high is None` (or `INVALID`) and `"WORN_ENGINE" in survivors`, R1 drops `"WORN_VALVE_SEALS"`, leaving `WORN_ENGINE` first in both `classify` and `rank_candidates`.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: insert the R1 idle-only guard in `labs/gaslab/gaslab/resolution.py::apply_differentiators` directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` (after the T-AUD-996 block) so an idle-only or `INVALID` high-idle reading where `WORN_ENGINE` survives drops `WORN_VALVE_SEALS`, and re-pin `test_box_edit_does_not_flip_worn_pair` in `test_t_aud_987_frozen_ranking_scale.py` to check `_candidate_rank` directly. Decisive check: `test_t_aud_994_worn_pair_idle_only.py` fails on `BASE` for (a) and passes for (b), all 4 new tests pass after R1 alongside `test_t_aud_987_frozen_ranking_scale.py` and the full gaslab suite (`672 passed, 1 skipped, 4 deselected`), and `apps/wired/v7/run_suite.py` stays at `Accuracy Cases: 120/274 passed (43.80%)`.

## Assumptions worked past

- In `test_t_aud_987_frozen_ranking_scale.py`, removing only the imports left unused by replacing the body of `test_box_edit_does_not_flip_worn_pair` (`ChemicalSignature`, `GasReading`, `classify`) leaves `_IDLE` and `_DNA` intact and satisfies `ruff check` (no F401).
- In R3(b), `test_worn_valve_seals_trim_in_stable_band` passes `fuel_trim_high=2.0`, while R3(b) specifies `reading` and `reading_high` without `fuel_trim_high` (defaults to `None`, which also satisfies `fuel_trim_high is None or -8.0 <= fuel_trim_high <= 8.0`). Calling `classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading_high)` follows R3(b) literally.
- Lane rules override git commit/branch instructions: work stays uncommitted on worktree branch `agy/T-AUD-994` for Cowork promotion.

## Red gate and mutant

- On `BASE` (equivalent to deleting the R1 lines): `test_t_aud_994_worn_pair_idle_only.py` ran `3 failed, 1 passed in 0.74s`:
  - `test_a_idle_only_overlap_keeps_worn_engine[hc_180_co_0.3]` FAILED (`WORN_VALVE_SEALS != WORN_ENGINE`)
  - `test_a_idle_only_overlap_keeps_worn_engine[hc_240_co_0.35]` FAILED (`WORN_VALVE_SEALS != WORN_ENGINE`)
  - `test_a_idle_only_overlap_keeps_worn_engine[hc_120_co_0.2]` FAILED (`WORN_VALVE_SEALS != WORN_ENGINE`)
  - `test_b_worn_valve_seals_with_2500_rpm_reading_still_holds` PASSED

## VERIFICATION GATE

| step | expected after | observed |
|---|---|---|
| 1 | `1` (base `0`) | `1` |
| 2 | all passed, no `failed` | `131 passed in 1.23s` |
| 3 | base (`668`) + NEW (`4`) = `672 passed, 1 skipped, 4 deselected`, no `failed`/`error` | `672 passed, 1 skipped, 4 deselected in 32.17s` |
| 4 | equal to base (`Accuracy Cases: 120/274 passed (43.80%)`) | `Accuracy Cases: 120/274 passed (43.80%)` |
| 5 | only this task's write scope (uncommitted in agy worktree per lane rules) | verified by final `git status --porcelain` |

Static checks:
- `py_compile` on `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py`, and `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py`: exit 0.
- `py -m ruff check` on all 3 files: `All checks passed!`.
- `py -m ruff check --select S labs/gaslab/gaslab/resolution.py`: `All checks passed!`.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on all 3 files: `0 errors, 0 warnings, 0 informations`.

Verdict: **CLEAN**.

## CODE REVIEW

- Scope: `labs/gaslab/gaslab/resolution.py` has only the 3-line R1 insertion (plus blank line) directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` after the T-AUD-996 block. `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py` has only the R2 body replacement and removal of the 3 unused imports (`ChemicalSignature`, `GasReading`, `classify`). No other existing file was touched.
- Contracts: no new payload field or schema change.
- Provenance: no new numeric literals added in production code.
- Boundaries: `sample_validity` and `SampleValidity` were already imported in `resolution.py`; no cross-lab imports.
- Tests: `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py` uses inline `GasReading` and `_dna()` defaults, no network, covers R3(a) (all 3 readings, checking `classify`, `rank_candidates[0]`, and absence of `WORN_VALVE_SEALS`) and R3(b) (2500 RPM valve-seal vector).
- Craft: minimal, idiomatic list comprehension matching the adjacent T-AUD-996 guard in `apply_differentiators`.

Verdict: **CLEAN**.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-19T10:33:50Z | 2026-12-19T10:37:28Z | 3.6 | ABSENT |
