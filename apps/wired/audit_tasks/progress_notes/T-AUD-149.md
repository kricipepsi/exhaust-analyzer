# T-AUD-149 — Progress Note

## Readiness Challenge

- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-149` (worktree lane rule; expected instead of `fix/T-AUD-149`), `git status --porcelain` is empty, `fault_atlas_router.py` is 691 lines, step 1 baseline prints `LEFT 68` (P1), and step 2 baseline prints `466 passed` / `193 passed` / `79 passed` (P2 before).
- (b) Test fails for intended reason: `reg_check.py` currently reports `LEFT 68` because the 7 v1 registry model classes, `_load_registry`, `registry_path`, `self.registry`, `self._remediation_map`, `TriageVerdict`, the aggregator's `_DEFAULT_REGISTRY_PATH` / `registry_path`, and the unit test references are still present.
- (c) Independently derived decisive expected value compared with test: `reg_check.py` counts all R1–R3 symbols (`LEFT 68` before edits) and must drop to `LEFT 0` after R1–R3; 6 COMLab tests (3 `_load_registry` tests, 1 `test_stripped_fault_ids_absent_from_live_router_registry`, and 2 tests in `test_t_aud_136_bonus_cap.py`) are deleted by R3 (`466 - 6 = 460`).
- (d) No contradiction or missing decision prevents implementation: R1–R4 specify every edit, and the worktree lane rules clarify branch/commit/editable-install behavior.
- (e) Teach-back: Remove the v1 registry loader, its 7 Pydantic/TypedDict models, and its `registry_path` / `verdict` wiring from `FaultAtlasRouter`, `LabPipelineAggregator`, and the COMLab unit tests (deleting `tests/test_t_aud_136_bonus_cap.py`). The decisive checks in this worktree are step 1 (`LEFT 0`), step 3 (`All checks passed!`), and step 5 (`test_t_aud_136_bonus_cap.py` absent and clean status for edited files), while steps 2 and 4 run against the main checkout until promote.

## Assumptions worked past

- Worktree lane rules (`T-AUD-149.go.txt`): branch is `agy/T-AUD-149` (not `fix/T-AUD-149`); no `git commit`, `git push`, `git switch`, or `git checkout` is run; `tests/test_t_aud_136_bonus_cap.py` is deleted with `rm` (PowerShell `Remove-Item`); editable installs resolve to `C:\4DApp\repo`, so steps 2 and 4 reflect unchanged code in this worktree.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T08:43:31Z | 2026-12-07T08:46:34Z | 3.1 | ABSENT |

## VERIFICATION GATE

- Step 1 (`reg_check.py`): `LEFT 68` before edits → `LEFT 0` after edits (exit 0).
- Step 2 (`pytest` suites):
  - Before edits: comlab `466 passed in 12.45s`, wired `193 passed in 12.05s`, ui `79 passed in 7.66s`.
  - After edits: comlab `460 passed in 11.06s`, wired `193 passed in 10.87s`, ui `79 passed in 7.22s`. (Note: per worktree lane rules, editable Python package imports resolve to `C:\4DApp\repo`; Cowork re-runs steps 2 and 4 after promote.)
- Step 3 (`ruff.exe check --no-cache` on all 11 edited `.py` files): `All checks passed!` (exit 0).
- Step 4 (`verdicts.py` + `corpus_delta.py` against `C:/4DApp/recheck/T-AUD-149/after.json`): `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` (exit 0).
- Step 5 (`labs/comlab/tests/test_t_aud_136_bonus_cap.py` absence + `git status --porcelain`): file absent (no output), `git status --porcelain` shows only the 11 modified files, 1 deleted file, and the note/result.

## CODE REVIEW

- Scope (PASS): Every changed line traces directly to R1–R4 in the task spec. Out-of-scope files (`global_fault_registry.json`, `conftest.py::registry_path`, file-text tests, `FaultAtlasKG`, `integration_shim.py`) untouched.
- Contracts (PASS): `FaultAtlasRouter.__init__` now takes `(kg, analytics, ...)`; `LabPipelineAggregator.__init__` drops `registry_path`; `apply_catalyst_damage_override` drops unused `verdict`.
- Provenance (PASS): No new numeric literals added.
- Boundaries (PASS): No cross-lab imports introduced.
- Tests (PASS): 6 obsolete v1-registry tests removed per R3; all remaining tests pass; no assertions weakened.
- Structural craft (PASS): Unused imports removed per R4 (`json`, `TypedDict`, `BaseModel`, `Field`, `Any`).
