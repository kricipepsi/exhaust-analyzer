# T-AUD-437 Progress Note

## Readiness challenge

- (a) Starting state matches task: `git status --porcelain` is empty; `Select-String` finds 1 `"value": 0.1,` line in `labs/comlab/registry/rules/catalyst_failure.json` (CF-006 `obd_evidence`); all 5 precondition files exist.
- (b) Test fails for intended reason: `test_t_aud_437_cf006_perception_delta.py` (R4) was run before R1-R3 (R5), where the 3 NEW tests failed because CF-006 still had `obd_lambda le 0.1` instead of `lambda_perception_delta` `ge 0.08` / `le -0.08`, and the PIN test (`0.05`) passed.
- (c) Independently derived decisive expected value compared with test: `OBD_VOCABULARY.md` §12.5 (line 431) defines `|obd_lambda - gas_lab_lambda| >= 0.08`; `0.10 >= 0.08` (fires), `-0.10 <= -0.08` (fires), `0.05` satisfies neither (does not fire).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Replace CF-006's unreachable `obd_lambda le 0.1` row with two `lambda_perception_delta` rows (`ge 0.08` and `le -0.08`) citing `OBD_VOCABULARY §12.5`, update `test_catalyst_failure_rules.py::test_obd_lambda_perception` to `test_perception_delta_evidence`, and add 4 tests in `test_t_aud_437_cf006_perception_delta.py`. Decisive check: R5 shows 3 failed / 1 passed before R1-R3, and Verification shows `654 passed, 5 skipped` in registry tests, `403 passed` in COMLab tests, and `All checks passed!` from ruff.

## Assumptions worked past

None.

## R5 Red-gate output (before R1-R3)

Command: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_437_cf006_perception_delta.py` (from `labs/comlab`, `PYTHONDONTWRITEBYTECODE=1`)

```text
FFF.                                                                     [100%]
FAILED registry/tests/test_t_aud_437_cf006_perception_delta.py::test_cf006_has_no_obd_lambda_row
FAILED registry/tests/test_t_aud_437_cf006_perception_delta.py::test_cf006_fires_on_positive_delta
FAILED registry/tests/test_t_aud_437_cf006_perception_delta.py::test_cf006_fires_on_negative_delta
3 failed, 1 passed in 0.51s
```

## Verification output (after R1-R3)

- Step 1 (registry): `654 passed, 5 skipped in 2.70s`
- Step 2 (COMLab): `403 passed in 7.46s`
- Step 3 (ruff): `All checks passed!`

## VERIFICATION GATE

- Status: CLEAN
- Registry suite (`labs/comlab/registry/tests`): `654 passed, 5 skipped in 2.70s` (P2 + 4 new tests)
- COMLab suite (`labs/comlab/tests`): `403 passed in 7.46s` (unchanged from P2)
- Ruff (`labs/comlab/registry/tests/test_catalyst_failure_rules.py`, `labs/comlab/registry/tests/test_t_aud_437_cf006_perception_delta.py`): `All checks passed!`
- `case_library.html` restored via `git checkout -- labs/comlab/registry/docs/case_library.html`.

## CODE REVIEW

1. Scope (PASS): Only `labs/comlab/registry/rules/catalyst_failure.json` (CF-006 `obd_evidence` and `source_wiki_refs`), `labs/comlab/registry/tests/test_catalyst_failure_rules.py` (`test_perception_delta_evidence`), and the new `labs/comlab/registry/tests/test_t_aud_437_cf006_perception_delta.py` were modified/created, plus this note and `RESULT_T-AUD-437.md`.
2. Contracts (PASS): `lambda_perception_delta` maps to `("perception", "lambda_perception_delta")` in `labs/comlab/registry/integration_shim.py:310`.
3. Provenance (PASS): Threshold `0.08` / `-0.08` cites `OBD_VOCABULARY \u00a712.5` (`labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:431`).
4. Boundaries (PASS): No cross-lab imports introduced.
5. Tests (PASS): Unit tests only, no network, 3 NEW + 1 PIN verified red-then-green across R5 and Verification.
6. Structural craft (PASS): Minimal, matches existing rule key order and `\u00a7` escapes.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement+verify | 2026-12-10T21:36:23Z | 2026-12-10T21:37:11Z | 0.81 | ABSENT |
