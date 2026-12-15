# T-AUD-431 progress note

## Readiness
- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-431`; `git status --porcelain` empty; `grep -c "ADV_O2_MARGIN_MIN = 0.0" apps/ui/ui_payload.py` = `1`. Preconditions print `checked`, no MISSING. P1 grep shows the 5 lines (ui_payload.py:91, composition.py:112, ingestion.py:376, test_t_aud_4s_raw_obd_ranges.py:22, integration_shim.py:317). P3 grep hits row 19 of V3_C6_SYNTH_BANDS. HEAD 9508bbb1; `audit-T-GASA-59` is an ancestor.
- (b) Expected red: with min 0.0, `_raw_obd_value` raises ValueError for -5.0, so `_out_of_range_input` returns the abort tuple (NEW 1 fails on `is None`) and `_run_obdlab` raises (NEW 2 fails). -100.5 aborts before and after (PIN passes). Actual R5 output below.
- (c) Independent expected values: after R1-R3, -5.0 is inside [-100.0, 100.0] in all three guards, so `_out_of_range_input` returns None and the OBDLab output carries -5.0; -100.5 < -100.0 still aborts with `OBD_INPUT_OUT_OF_RANGE`. Wired count 209 + 3 = 212; other suites unchanged (61/138/403). `test_run_obdlab_accepts_every_range_edge` feeds -100.0 through the schema, so R3 `ge=-100.0` must land with R2.
- (d) No contradiction: R1-R4 are pinned literals; all writes are in Files to touch.
- (e) Teach-back: widen the Mode $06 O2 response margin low bound from 0.0 to -100.0 in the UI constant, the composition raw-range guard and the COMLab schema, so a failed monitor reaches C6 instead of aborting. The decisive check is the new 3-test file (2 NEW red before, all green after) and wired `212 passed` with v7/UI/COMLab unchanged.

## Assumptions worked past
- R3 adds `le=100.0` where the field had no upper bound before; taken as ruled (R3 literal).
- No commit: Verification expects `git status --porcelain` to list the three modules, the test file, the note and the RESULT, which only holds uncommitted. Cowork commits after acceptance. Branch stays at HEAD 9508bbb1.

## R5 red gate (after R4, before R1-R3)
`$PY -m pytest -p no:cacheprovider -q apps/wired/tests/test_t_aud_431_o2_margin_negative.py`
```
FAILED apps\wired\tests\test_t_aud_431_o2_margin_negative.py::test_negative_margin_is_not_out_of_range
FAILED apps\wired\tests\test_t_aud_431_o2_margin_negative.py::test_negative_margin_reaches_obdlab_output
2 failed, 1 passed in 0.67s
```
Cause (intended): `ValueError: mode06_o2_response_margin_pct=-5.0 is outside 0.0..100.0` (composition.py:343). PIN passed.

## VERIFICATION GATE
Run from `C:/4DApp/repo` with `PYTHONDONTWRITEBYTECODE=1`, the exact `### Verification ###` block:
- step 1 (wired): `212 passed in 9.92s` (expected 212 = P2 209 + 3). Previous failure absent: new file `3 passed in 0.53s`.
- step 2 (v7): `61 passed in 32.07s` (P2 61).
- step 3 (UI): `138 passed in 13.85s` (P2 138), includes `test_ranges_equal_the_ui_form`.
- step 4 (COMLab): `403 passed in 10.11s` (P2 403).
- step 5 (ruff, .venv-loop): `All checks passed!`
- `git status --porcelain`: ` M` the three modules, `??` the test file and the note (RESULT added after).
Skill extras: `py -m ruff check --select S`: 4 x S101 (`assert` in the new pytest file; the template `test_t_aud_4s_raw_obd_checked.py` gives 5 of the same), 0 in the three modules. Pyright 1.1.410: 6 errors in `composition.py` lines 271, 655-665, the same 6 on the base (`git stash` check); 0 in the other files. Import sanity `from wired import diagnose` in deployed layout: `import ok`.
Verdict: CLEAN.

## CODE REVIEW
- Scope: 3 one-line edits exactly as R1-R3, one new test file per R4. No other line changed. Out-of-scope C6 `<= 10.0` threshold and help text untouched.
- Contracts: the three guards hold the same range [-100.0, 100.0] (UI test and edge test green). No new field.
- Provenance: -100.0 is the R1-R3 ruling (RK0240); the UI line carries the T-AUD-431 comment per R1.
- Tests: 3 tests, NEW/PIN tags in docstrings, no network, same imports and `_run` pattern as the template.
- Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T20:39:18Z | 2026-12-10T20:42:24Z | 3.1 | ABSENT |
