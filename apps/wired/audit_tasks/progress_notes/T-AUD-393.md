# T-AUD-393 progress note — maf_per_litre signal (slice 1 of 2)

BASE: 7c1b8c80 (branch audit-T-AUD-393; parent 84538e05 = the P1 pin, plus one task-authoring commit)
BASE_RUN: 20261210_135701

## Baseline (First action)
- `git status --porcelain`: empty. Branch `audit-T-AUD-393`. HEAD `7c1b8c80`.
- P4: `753: "engine_displacement_liters": 2.0,` and `764: "confidence": "NONE",` in composition.py.
- Preconditions: `checked`, no MISSING.
- Step 1 base: `1015 passed, 5 skipped in 12.29s` (= P1).
- Step 2 base: `200 passed in 8.19s` (= P2).
- v7 base run `20261210_135701` PER-DIMENSION FAILURE COUNTS: fault_family 91, fault_code 156, state 8,
  confidence 111, perception_gap 75, demotion_note_contains 5.
- `grep -c "or 2.0" labs/comlab/registry/integration_shim.py` on BASE: `0`.

## Readiness challenge
- (a) Starting state matches: clean tree, branch audit-T-AUD-393, P4 lines at 753/764, P1/P2 reproduced exactly. BASE is 7c1b8c80, one commit (task authoring, `git log --oneline 84538e05..HEAD` = 1) above the pinned 84538e05; the pins still hold.
- (b) Red runs on BASE, before any production edit (one failing line per file):
  - registry/tests/test_t_aud_393_maf_per_litre.py: `ImportError: cannot import name '_maf_per_litre' from 'registry.integration_shim'`
  - apps/wired/tests/test_t_aud_393_displacement_metadata.py: `AttributeError: 'SessionMetadata' object has no attribute 'engine_displacement_liters'` (3 failed)
  - tests/unit/test_t_aud_393_payload_displacement.py: `AttributeError: 'SessionMetadata' object has no attribute 'engine_displacement_liters'`; `KeyError: 'engine_displacement_liters'` (2 failed)
- (c) Decisive values derived by hand: 3.0 g/s / 2.0 L = 1.5 g/s/L; no displacement -> None; 0.0 L -> None; fallback DNA (confidence NONE) -> None; decoded PARTIAL 2.0 L -> 2.0.
- (d) No contradiction: R1-R5 name every edit; all files are in Files to touch.
- (e) Teach-back: a real VIN decode's displacement travels SessionMetadata -> sanitized payload metadata -> the registry's derived pid `maf_per_litre` (MAF/litres, None when unknown). The decisive checks are the three new red-then-green test files and an unchanged v7 corpus (`compared 314`, no moved case).

## Assumptions worked past
- BASE is 7c1b8c80, not 84538e05: the extra commit only authors this task; P1/P2 reproduce, so no stop.
- R5 aggregator test: `_build_sanitized_payload` only stores `directive`; the test passes `LabRoutingDirective()` and `Horizon.ADAPTIVE`.
- Test fix after the first green run: the sanitized-payload test reused `_gas()` (model_construct with a plain
  string) and `model_dump` raised a pydantic serializer UserWarning (`1 warning` in step 1). The test now drops
  `gas_lab_output` (not under test), and step 1 ran again with no warning.
- R2 reads `confidence` with `!= "NONE"`: `VinConfidence` is a StrEnum, so a str or an enum member compares the same.

## Signatures
- `_maf_per_litre(maf_gps: float | None, displacement_l: float | None) -> float | None`: raises nothing.
- `_resolve_derived(payload: dict[str, Any], field: str) -> float | None`: `float()` on a non-numeric
  `engine_displacement_liters` raises ValueError. SessionMetadata (`gt=0, le=10.0`) blocks such a value upstream.
- Approach chosen: add a `"derived"` source to the existing dispatch chain (R4). Rejected: computing the ratio in
  `_build_observation`. R4 rules it out, and every pid already resolves through `_PID_DISPATCH`.

## VERIFICATION GATE
- Step 1: `1023 passed, 5 skipped in 9.24s` (P1 1015 + 8 new; no failed; no warning). case_library.html restored.
- Step 2: `203 passed in 8.06s` (P2 200 + 3 new; no failed).
- Step 3: fault_family 91, fault_code 156, state 8, confidence 111, perception_gap 75, demotion_note_contains 5. These equal BASE_RUN.
- Step 4: `compared 314`, no line before it (20261210_135701 vs 20261210_140016).
- Step 5: empty after the final commit (see RESULT).
- Repo-wide apps/ui: `138 passed in 10.44s` (= P3).
- Criterion 3: `grep -c "or 2.0" labs/comlab/registry/integration_shim.py` = 0 on BASE and 0 after.
- py_compile OK; `py -m ruff check` all passed; `ruff --select S`: 13 x S101 (`assert` in the 3 new pytest files only).
- pyright: 7 errors, all on lines outside the diff hunks (composition.py 271, 647-657; aggregator 346). They are pre-existing.
- Import sanity: `from wired import diagnose` in the deployed layout: `import ok`.
Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff has 8 hunks, all in R1-R4. `_build_fallback_vin_dna`, the GASLab/OBDLab views and the rule files are not changed.
- Contracts: the new field carries `consumer: registry/integration_shim.py::_resolve_derived` (schema and composition).
  `maf_per_litre` has no rule reader yet. This is by design: T-AUD-394 adds the reader, and the task says so.
- Provenance: the edit adds no numeric literal apart from the `0.0`/`> 0` guards. No default litre.
- Boundaries: no cross-lab import. Pydantic `Field(gt=0, le=10.0)` at the boundary.
- Mutants (R5) checked by hand against the asserts: ratio inverted (3/2 vs 2/3), `or 2.0` (the no-metadata case gives
  1.5, not None), `> 0` dropped (ZeroDivisionError), None->0.0 (gives 0.0, not None). The tests kill all four.
Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T12:56:21Z | 2026-12-10T13:01:23Z | 5 | ABSENT |
