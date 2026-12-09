# T-AUD-329 progress note

## Readiness

- (a) Starting state matches. `git branch --show-current` = `audit-T-AUD-329`; `git status --porcelain` empty;
  `grep -c "pressure < 280.0" labs/comlab/registry/integration_shim.py` = `1`. HEAD 78f44f81 on base 08d3bbf7.
  Preconditions: `checked`, no `MISSING`. P1 measured on the base: comlab `980 passed, 5 skipped`, wired `249 passed`,
  UI `136 passed`.
- (b) The R5 tests fail on the base for the intended reason: the old absolute edge does not fire at 299 kPa (299 >= 280),
  fires at 270/300 and at 100 with no desired value, and the new `_OBD_RAW_RANGES` key and R3 help strings do not exist.
  (Confirmed by run below, § Red gate.)
- (c) Independent expected values: 0.75 * 400 = 300, so 299 fires, 300 and 310 do not; 0.75 * 300 = 225, so 270 does not.
  R4: 250 < 0.75 * 400 = 300 fires; 11000 < 0.75 * 15000 = 11250 fires; C4 obs 250 < 300 fires. Matches R4/R5.
- (d) No contradiction prevents implementation. R1-R5 fix every value and edit.
- (e) Teach-back: the C5 FUEL_DELIVERY_SHORTFALL branch fires on WOT lambda > 1.05 and actual rail pressure strictly below
  75 % of a new desired-pressure input carried UI → composition → schema → shim, and never fires without the desired
  value. The decisive check is the new R5 test file (299/400 fires, 300/400 does not, 270/300 does not, no desired does
  not) plus step 5 printing `0` for the old literals.

## Assumptions worked past

- R5 says the new tests "all fail on the base". Three negative cases (300/400, 310/400, lambda 1.05) do not fire on the
  base either, so alone they would pass there. Each is written as a boundary pair with the 299/400 positive control in
  the same test, so every test fails on the base and each still kills its named mutant.
- R5 allows `apps/ui/tests/test_t_aud_329_field_help.py` if `import ui_payload` does not resolve from
  `apps/wired/v7/tests`. It does not: `C:/4DApp/.venv/Scripts/python.exe -c "import ui_payload"` from the repo root
  raises `ModuleNotFoundError`, and `apps/wired/pyproject.toml` `pythonpath` does not name `apps/ui`. The two FIELD_HELP
  checks go in the sibling UI file.

## Red gate (base code, new tests written first)

- `$PY -m pytest -p no:cacheprovider -q apps/wired/v7/tests/test_t_aud_329_fuel_rail_relative.py` → `7 failed`
  (every test, including the composition range key).
- `(cd apps/ui && $PY -m pytest -p no:cacheprovider -q tests/test_t_aud_329_field_help.py)` → `2 failed`.

## Blocked (soft, worked past)

One soft finding, recorded in `T-AUD-329.blocker.json` (`stopped: false`, validator `OK`):
- SCOPE: R2 adds a 32nd `_OBD_RAW_RANGES` entry. `apps/wired/tests/test_t_aud_4s_raw_obd_checked.py:45` pins
  `assert len(wc._OBD_RAW_RANGES) == 31`. That file is not in `### Files to touch ###`, so P2 step 2 "all passed"
  cannot be reached in scope. Settling command: `$PY -m pytest -p no:cacheprovider -q apps/wired` →
  `1 failed, 255 passed`, `AssertionError: assert 32 == 31`. I did not edit the test. The edge loop in the same test
  passes at 32 channels (ad hoc run, no edit: `edge 0 ok 0.0`, `edge 1 ok 250000.0`). Fix: `== 31` → `== 32` at
  line 45, and "31" → "32" in the docstrings on lines 3 and 44.

## VERIFICATION GATE

| step | command | expected | actual | verdict |
|---|---|---|---|---|
| 1 | comlab `registry tests` | `980 passed, 5 skipped` | `980 passed, 5 skipped in 9.29s` (case_library.html restored) | PASS |
| 2 | `pytest apps/wired` | 249 + 7 = 256 passed | `1 failed, 255 passed in 30.55s` (failure: count pin 31, above) | FAIL (soft finding) |
| 3 | `apps/ui` | 136 + 2 = 138 passed | `138 passed in 10.74s` | PASS |
| 4 | new R5 file | `7 passed`, no failed/error | `7 passed in 0.52s` | PASS |
| 5 | literals in `_lean_root_cause_state` | `0` | `0` | PASS |

Previous decisive failure gone: the 9 new tests went from 9 failed (base) to 9 passed.
Other gates: `py_compile` ok on all 10 touched .py files; `ruff check` and `ruff check --select S` findings on the 8
edited files are identical to the base (diffed with positions stripped); the new files: `ruff check` clean, `--select S`
only S101 (asserts in tests, like the neighbours); pyright: 7 errors on base and after, same set (pre-existing int/float
args in composition.py); import sanity `from wired import diagnose` ok; `audit/tools/isolation.py` `violations: 4`.
Anti-orphan: `fuel_rail_pressure_desired_load_kpa` is read in `integration_shim.py::_lean_root_cause_state` (the named
consumer) and appears in app.py, ui_payload.py, composition.py, ingestion.py.
Verdict: BLOCKED on one in-scope gate (step 2) for a cause outside the write scope; all other gates CLEAN.

## CODE REVIEW

- Scope: every changed line traces to R1-R5. `load_corpus.py`, `test_ui.py` (existing fuel_rail sites) are untouched (out of scope / no rule names them).
- Contracts: new schema field and composition pass-through carry `# consumer: registry integration_shim LeanRootCauseState branch — T-AUD-329`.
- Provenance: the 0.75 literal carries the R1 comment `(S037 P008A: actual below 75 % of desired; T-AUD-329)`, verbatim per R1.
- Boundaries: no cross-lab import; the schema field is pydantic `Field(default=None, ge=0.0)`.
- Behaviour: an absent desired value disables the branch (no fault on unknown); `<` strict, so 300/400 does not fire.
- Line endings: all edited files are LF and kept LF.
No findings beyond the soft SCOPE finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify (plan: NONE, one session) | 2026-12-09T19:22:54Z | 2026-12-09T19:29:20Z | 6.4 | ABSENT (no context meter exposed) |
