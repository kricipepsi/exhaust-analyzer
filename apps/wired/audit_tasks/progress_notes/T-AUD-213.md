# T-AUD-213 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is clean, branch is `agy/T-AUD-213` (expected worktree branch per lane rules), and `XU/ES/EW prefix` appears 1 time in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:320`.
- (b) Test fails for intended reason: `test_psa_es_family` currently asserts the old defective `4 / I4` output on `"ES9J4S"` because both `^([EX][USW])` and `^([EP])([FWS])` in `_infer_psa` match `"ES"`; once updated per R2 (alongside `test_psa_esx_v6`), both will fail with `4 != 6` on the unmodified code.
- (c) Independently derived decisive expected value compared with test: `labs/vinlab/decypher.md:61,68` and `labs/vinlab/tools/tecdoc_cyl_from_codes.py:124` establish that PSA `ES` (ES9 / ESX, 2.9–3.0 L) is a 6-cylinder `V6`, matching the R1/R2 assertions `(6, "V6")`.
- (d) No contradiction or missing decision prevents implementation: R1–R3 specify the exact early return, comment, docstring, and four test functions.
- (e) Teach-back: We will add an early `code.startswith("ES")` return for `CylinderHint(6, "V6", "NATURALLY_ASPIRATED", "brand_rule")` in `_infer_psa` and update/add the four PSA unit tests in `test_cylinder_heuristic.py`. The decisive check is that the new/updated `ES` V6 tests fail on unmodified code (R3) and then pass with `407 passed, 8 skipped` in VINLab alongside unchanged DNALab (`27 passed`), wired (`195 passed`), and clean `ruff check` (steps 1–3).

## Assumptions worked past
- Lane rules in `T-AUD-213.go.txt` specify working in the `agy/T-AUD-213` worktree branch instead of `fix/T-AUD-213`, running commands in PowerShell from `C:\4DApp\.agy\T-AUD-213`, and omitting `git commit` / `git branch` / `git log` steps in the RESULT.

## R3 Red-gate output (after R2 edit, before R1 edit)
Command: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_cylinder_heuristic.py` (from `labs/vinlab` with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH="$PWD\labs\vinlab;$PWD\labs\dnalab"`):
```
FAILED tests/unit/test_cylinder_heuristic.py::test_psa_es_family - AssertionError: assert 4 == 6
FAILED tests/unit/test_cylinder_heuristic.py::test_psa_esx_v6 - AssertionError: assert 4 == 6
2 failed, 46 passed in 0.52s
```

## Verification output (after R1 + R2)
- Step 1 (VINLab): `407 passed, 8 skipped in 9.56s`
- Step 2a (DNALab): `27 passed in 0.47s`
- Step 2b (wired): `195 passed in 10.34s`
- Step 3 (ruff): `All checks passed!`

## VERIFICATION GATE
- Status: `CLEAN`
- Step 1 (`labs/vinlab` pytest): `407 passed, 8 skipped in 9.56s` (0 failed; P2 + 3 new tests).
- Step 2 (`labs/dnalab` pytest, `apps/wired/tests` pytest): `27 passed in 0.47s` and `195 passed in 10.34s` (unchanged from P2).
- Step 3 (`ruff check --no-cache` on both touched Python files): `All checks passed!`.

## CODE REVIEW
- Scope (BLOCKING): PASS — only `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` and `labs/vinlab/tests/unit/test_cylinder_heuristic.py` modified, plus this progress note and `RESULT_T-AUD-213.md`.
- Contracts (BLOCKING): PASS — `_infer_psa` returns existing `CylinderHint(6, "V6", "NATURALLY_ASPIRATED", "brand_rule")` contract; no new fields.
- Provenance (BLOCKING): PASS — early return carries `# ES9 / ESX: PSA 3.0 L V6 (decypher.md:61,68; T-AUD-213). Checked first: both I4 patterns below match "ES".`.
- Boundaries (BLOCKING): PASS — no cross-lab imports added.
- Tests: PASS — unit tests only, no network, red-gate verified before R1 edit.

## Time
- Implementation & verification | start: 2026-12-07T19:00:20Z | end: 2026-12-07T19:01:11Z | minutes: 1 | context at end: ABSENT
