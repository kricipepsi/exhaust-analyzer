# T-AUD-204 — UI drops the readerless decel_co_pct input

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-204` (expected per `T-AUD-204.go.txt`), `git status --porcelain` is empty, `decel_co` counts are `4` in `apps/ui/app.py` and `6` in `apps/ui/ui_payload.py`, and all three UI files exist.
- (b) Test fails for intended reason: pending R4 run (will edit only `apps/ui/tests/test_ui.py` line 264 to `assert "decel_co_pct" not in payload["gas"]` and run the UI suite before R1 to confirm `AssertionError` because `ui_payload.py` still copies `decel_co_pct`).
- (c) Independently derived decisive expected value compared with test: removing `decel_co_pct` from `advanced_gas_keys` reduces gas keys from 3 to 2 and total advanced signals from 36 (3 gas + 33 obd) to 35 (2 gas + 33 obd), matching P2; `grep -ci decel_co` on `apps/ui/app.py` and `apps/ui/ui_payload.py` becomes `0` each, matching P3.
- (d) No contradiction or missing decision prevents implementation: R1-R4 specify exact deletions and test updates; `apps/ui/app.py:835` comment `# 36 columns / Advanced expander` is left untouched per R2 ("Change no other widget or layout" and R2's exact list of 4 deletions).
- (e) Teach-back: The deliverable removes the `decel_co_pct` widget, constants, `FIELD_HELP` entry, and `build_diagnose_payload` mapping from `apps/ui/` and updates `apps/ui/tests/test_ui.py` to assert a stale `decel_co_pct` widget value is dropped and 35 advanced signals are mapped. The decisive checks are UI `80 passed` and wired `195 passed` (P1), `ruff check` passing with `All checks passed!`, and `grep -ci decel_co` returning `0` on both `apps/ui/app.py` and `apps/ui/ui_payload.py` (P3).

## Assumptions worked past
- Branch is `agy/T-AUD-204` instead of `fix/T-AUD-204` per lane rule in `T-AUD-204.go.txt`.
- `apps/ui/app.py:835` comment `# 36 columns / Advanced expander` is not listed in R2 and is left untouched to stay strictly within R2's exact list.

## R4 failure output (red gate before R1)
Command: `$env:PYTHONDONTWRITEBYTECODE="1"; Push-Location apps/ui; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q; Pop-Location`
```
........................................................................ [ 90%]
....F...                                                                 [100%]
================================== FAILURES ===================================
________________________ test_advanced_fields_mapping _________________________
...
        # Verify Gas delta fields
        assert payload["gas"]["pre_post_cat_hc_delta_ppm"] == 90.0
        assert payload["gas"]["pre_post_cat_co_delta_pct"] == 0.8
>       assert "decel_co_pct" not in payload["gas"]
E       AssertionError: assert 'decel_co_pct' not in {'decel_co_pct': 0.05, 'pre_post_cat_hc_delta_ppm': 90.0, 'pre_post_cat_co_delta_pct': 0.8}

tests\test_ui.py:264: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_ui.py::test_advanced_fields_mapping - AssertionError: asser...
1 failed, 79 passed in 8.00s
```

## Verification steps 1-2 output
- Step 1 UI: `80 passed in 7.32s`
- Step 1 wired: `195 passed in 10.21s`
- Step 2 ruff: `All checks passed!`
- Step 2 `decel_co` count (`apps/ui/app.py`): `0`
- Step 2 `decel_co` count (`apps/ui/ui_payload.py`): `0`
- Step 2 `git status --porcelain`:
```
 M apps/ui/app.py
 M apps/ui/tests/test_ui.py
 M apps/ui/ui_payload.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-204.md
```

## VERIFICATION GATE
- Verdict: `CLEAN`
- P1: UI `80 passed in 7.32s`, wired `195 passed in 10.21s` (`0` failed, `0` skipped).
- P2: `advanced_gas_keys` reduced from 3 to 2; total advanced signals in `test_advanced_fields_mapping` reduced from 36 (3 gas + 33 obd) to 35 (2 gas + 33 obd).
- P3: `decel_co` case-insensitive match count is `0` in `apps/ui/app.py` and `0` in `apps/ui/ui_payload.py`.
- Lint: `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache apps/ui/app.py apps/ui/ui_payload.py apps/ui/tests/test_ui.py` -> `All checks passed!`.

## CODE REVIEW
1. Scope (BLOCKING): PASS. Only `apps/ui/ui_payload.py`, `apps/ui/app.py`, `apps/ui/tests/test_ui.py`, this note, and `RESULT_T-AUD-204.md` were touched; every edit traces to R1-R3.
2. Contracts (BLOCKING): PASS. `build_diagnose_payload` drops any stale `decel_co_pct` widget value and no longer emits it into `payload["gas"]`.
3. Provenance (BLOCKING): PASS. No new numeric literals introduced; `ADV_DECEL_CO_MIN`/`ADV_DECEL_CO_MAX` removed cleanly.
4. Boundaries (BLOCKING): PASS. No cross-lab imports or out-of-scope edits (`labs/comlab`, `apps/wired/wired/composition.py`, `apps/wired/v7/load_corpus.py` untouched).
5. Tests: PASS. R4 red gate confirmed failure before R1; post-edit UI (`80 passed`) and wired (`195 passed`) suites pass with no network.
6. Structural craft: PASS. Clean deletion of dead constants, widget, help entry, and loop key.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:35:04Z | 2026-12-07T17:36:09Z | 1.1 | ABSENT |

