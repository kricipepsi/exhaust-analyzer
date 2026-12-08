# T-AUD-214 — Progress Note

## Readiness Challenge
- (a) Starting state matches task: branch `agy/T-AUD-214` (worktree for `fix/T-AUD-214`), clean `git status --porcelain`, `grep -c "simple rule (numeric-first codes)"` = `1`, preconditions `checked`, baseline VINLab suite `407 passed, 8 skipped in 10.42s` (P1).
- (b) Test fails for intended reason: current numeric-first branch in `_infer_bmw` uses displacement bands (`<=2.0` -> I4, `>=4.0` -> V8, else I6), so `234EA` (2.3L) returns I6 instead of I4, `206S4` (2.0L) returns I4 instead of I6, and TecDoc extract has 16/54 mismatches (verified in Red gate: `3 failed, 48 passed in 0.60s`).
- (c) Independently derived decisive expected value compared with test: BMW numeric type code `^\d\d\d` encodes cylinder count in the 3rd digit (`4` -> I4, `6` -> I6, `8` -> V8) or digits 3-4 (`12` -> V12, checked first so `5012A` is V12 not I6/fallback), matching R1 and R3 (`234EA` -> I4, `206S4` -> I6, 54/54 TecDoc rows).
- (d) No contradiction or missing decision prevents implementation: R1-R3 specify the exact rule, comment, docstring sentence, and three tests; existing tests `184S1` and `256S1` agree with the 3rd-digit rule.
- (e) Teach-back: Update `_infer_bmw` in `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` so numeric-first BMW codes read cylinder count from `code[2:4] == "12"` (V12) then `code[2]` (`4`/`6`/`8`), falling back to `_make_disp_hint_with_induction`, and add the three R3 tests in `labs/vinlab/tests/unit/test_cylinder_heuristic.py`. Decisive checks are step 1 (`51 passed`, P2), step 2 (`410 passed, 8 skipped`, P3), step 3 (`All checks passed!`), and the mutant check failing the R3 extract test when `code[2:4] == "12"` is removed.

## Assumptions worked past
- Lane rule (`T-AUD-214.go.txt`): `git branch --show-current` prints `agy/T-AUD-214` instead of `fix/T-AUD-214`, and no `git commit` is run in this worktree (Cowork commits on `fix/T-AUD-214` when promoting).
- Preserved the existing `len(code) >= 3 and code[1].isdigit() and code[2].isdigit()` guard for the numeric-first branch in `_infer_bmw`, and used `code[2:4] == "12"` before checking `code[2]`.

## Mutant check
- Removed `if code[2:4] == "12": return CylinderHint(12, "V12", _induction(code, "BMW", "V12"), "brand_rule")` locally, ran `pytest -p no:cacheprovider -q tests/unit/test_cylinder_heuristic.py -k test_bmw_numeric_codes_match_tecdoc_extract`, then restored the check.
- Output line: `E       AssertionError: Mismatched BMW numeric codes: 5012A (expected 12, got 8)` (`1 failed, 50 deselected in 0.41s`).

## VERIFICATION GATE
- **Status:** `CLEAN`
- Step 1 (`tests/unit/test_cylinder_heuristic.py`): `51 passed in 0.39s` (P2: `51 passed`).
- Step 2 (`labs/vinlab` `tests`): `410 passed, 8 skipped in 10.48s` (P3: `410 passed, 8 skipped`; P1 baseline was `407 passed, 8 skipped in 10.42s`).
- Step 3 (`ruff.exe check --no-cache`): `All checks passed!`.
- `git status --porcelain`: only `labs/vinlab/vinlab/overlay/cylinder_heuristic.py`, `labs/vinlab/tests/unit/test_cylinder_heuristic.py`, and `apps/wired/audit_tasks/progress_notes/T-AUD-214.md` (before writing `RESULT_T-AUD-214.md`).

## CODE REVIEW
- **Scope (PASS):** Only `cylinder_heuristic.py::_infer_bmw` numeric-first branch/docstring (R1-R2) and `test_cylinder_heuristic.py` (R3, 3 new tests) were modified. `[NBMS]XX` branch and other brands untouched.
- **Contracts (PASS):** `_infer_bmw` continues returning `CylinderHint(..., _induction(code, "BMW", <config>), "brand_rule")` and falls back to `_make_disp_hint_with_induction(disp, code, "BMW")`.
- **Provenance (PASS):** Comment cites `(TecDoc 1Q2019 extract: 54 of 54; T-AUD-214)` per R2.
- **Boundaries (PASS):** No cross-lab imports; no network access in tests (`tecdoc_1q2019_engine_extract.csv` read locally via `Path(__file__).resolve().parents[2]`).
- **Tests (PASS):** Red gate confirmed 3 failures (`234EA`, `206S4`, 16/54 TecDoc mismatches) before production edit; Green gate confirmed 51/51 unit tests and 410 passed, 8 skipped in VINLab; mutant check confirmed `5012A (expected 12, got 8)` fails when `code[2:4] == "12"` is removed.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T09:30:39Z | 2026-12-08T09:32:01Z | 1.4 | ABSENT |
