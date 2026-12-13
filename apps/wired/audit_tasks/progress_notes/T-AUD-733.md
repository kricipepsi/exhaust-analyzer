# T-AUD-733 — dtclab fuzz failclosed

## Readiness challenge
(a) starting state matches task: `git status --porcelain` is clean, branch is `agy/T-AUD-733` (expected per `.go.txt` lane rule), `BASE` is `e03bc7b6`, P0 (`# If no exception, the payload must be schema-valid`) is at `labs/dtclab/tests/generative/test_fuzz.py:213`, and all preconditions are `checked`.
(b) test fails for intended reason: on base `e03bc7b6`, `audit/scratch/P2/probes/probe_mode06_fuzz.py` prints `fail-open mutant: test_mode06_fuzz passed 6/6 cases` because line 213 has no assertion after the P0 comment and `except Exception: pass` swallows any error.
(c) independently derived decisive expected value compared with test: `DataFusionSanitizer.sanitize(...) -> DTCLabPayload` promises a `DTCLabPayload` instance whose `mode_06_monitors` keys match `MID_<HEX>_TID_<HEX>` and values validate as `Mode06MonitorResult`; when the fail-open mutant returns `None` (or returns input unchanged), `isinstance(result, DTCLabPayload)` fails with `AssertionError` and `probe_mode06_fuzz.py` aborts before printing `passed 6/6`.
(d) no contradiction or missing decision prevents implementation: R1-R3 and the lane rules in `.go.txt` fully specify the edit to `test_mode06_fuzz` in `labs/dtclab/tests/generative/test_fuzz.py`.
(e) teach-back: Update `test_mode06_fuzz` in `labs/dtclab/tests/generative/test_fuzz.py` so that when `sanitizer.sanitize(...)` does not raise `(ValueError, TypeError)`, it validates the returned object against `DTCLabPayload` and asserts the fuzzed `mid_key` is absent from `mode_06_monitors`, while naming the fail-open mutant in the docstring. Decisive checks are `probe_mode06_fuzz.py` failing on the fail-open mutant (not `passed 6/6`) and the `labs/dtclab` pytest suite passing (`594 passed`).

## Assumptions worked past
- Lane rule (`.go.txt`): working branch is `agy/T-AUD-733` instead of `audit-T-AUD-fixes-20261211`; no `git commit`, `git push`, `git switch`, or `git checkout` will be run, and `git diff HEAD` + `git status --porcelain` replaces commit-range diff checks.
- Probe execution (`.go.txt`): run `probe_mode06_fuzz.py` with `PYTHONPATH=C:/4DApp/.agy/T-AUD-733/labs/dtclab` and without `-I` so imports resolve against this worktree rather than `C:/4DApp/repo`.
- Exception handling in `test_mode06_fuzz`: removing the bare `except Exception: pass` and placing the post-call schema/absence assertions in the `else:` block of `try ... except (ValueError, TypeError):` ensures `AssertionError` and `pydantic.ValidationError` (a `ValueError` subclass) are never swallowed on the non-raising path while preserving `except (ValueError, TypeError)` for the raising path per R1.

## Baseline (First action)
- `START_UTC`: `2026-12-13T22:25:52Z`
- `git status --porcelain`: (empty)
- `git branch --show-current`: `agy/T-AUD-733`
- `git rev-parse --short HEAD`: `e03bc7b6`
- P0: `labs/dtclab/tests/generative/test_fuzz.py:213:        # If no exception, the payload must be schema-valid`
- Preconditions: `checked`
- Baseline Step 1 (`probe_mode06_fuzz.py` on `e03bc7b6`):
```text
bad_key_no_TID             RAISED    ValueError: Invalid MID key 'MID_A2'; expected form MID_<HEX>_TID_<HEX> (wiki §13.1)
bad_key_lowercase          RAISED    ValueError: Invalid MID key 'mid_a2_tid_0b'; expected form MID_<HEX>_TID_<HEX> (wiki §13.1)
bad_key_underscore_only    RAISED    ValueError: Invalid MID key 'MID_A2_TID'; expected form MID_<HEX>_TID_<HEX> (wiki §13.1)
bad_key_empty              RAISED    ValueError: Invalid MID key ''; expected form MID_<HEX>_TID_<HEX> (wiki §13.1)
non_numeric_margin         RAISED    TypeError: '<=' not supported between instances of 'str' and 'int'
none_margin                RAISED    TypeError: '<=' not supported between instances of 'NoneType' and 'int'
fail-open mutant: test_mode06_fuzz passed 6/6 cases
```

## Interface and approach
- Target signature: `DataFusionSanitizer.sanitize(self, raw_dtcs: dict[str, list[str]], raw_freeze_frame: dict[str, Any], raw_mode06: dict[str, float], *, codes_cleared: bool = False, active_mil: bool = False, mil_flashing: bool = False) -> DTCLabPayload`.
- Expected raised exceptions for `_MODE06_FUZZ`: `ValueError` (bad MID key format) and `TypeError` (non-numeric or `None` margin).
- Boundary cases on the non-raising path: mutant returns `None`; mutant returns raw input dict unchanged; mutant returns a `DTCLabPayload` constructed without validation containing a bad key or coerced bad margin.
- Chosen approach: keep `except (ValueError, TypeError): pass` for the raising path, drop bare `except Exception: pass`, and in the `else:` block (outside the `except` handler so `ValidationError` / `AssertionError` cannot be swallowed) assert `isinstance(result, DTCLabPayload)`, re-validate via `DTCLabPayload.model_validate(result.model_dump())`, and assert `mid_key not in validated.mode_06_monitors`.
- Rejected approach: placing `DTCLabPayload.model_validate(...)` inside the `try:` block (rejected because `pydantic.ValidationError` inherits from `ValueError` and would be silently caught by `except (ValueError, TypeError): pass`).

## VERIFICATION GATE
- Verdict: `CLEAN`
- Step 1 (`PYTHONUTF8=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-733/labs/dtclab C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/scratch/P2/probes/probe_mode06_fuzz.py 2>&1 | Select-Object -Last 12`): PASS (mutant caught: `AssertionError: bad_key_no_TID: expected DTCLabPayload, got NoneType` at `labs/dtclab/tests/generative/test_fuzz.py:221`, exit 1; previous baseline printed `fail-open mutant: test_mode06_fuzz passed 6/6 cases`).
- Step 2 (`cd labs/dtclab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`): PASS (`599 passed in 3.66s`, 0 failed, 0 errors).
- Step 3 (`git diff HEAD --stat` and `git status --porcelain`): PASS — only the three authorised paths in `### Files to touch ###` (`labs/dtclab/tests/generative/test_fuzz.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-733.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-733.md`).
- Lint / static checks on `labs/dtclab/tests/generative/test_fuzz.py`: `py_compile` exit 0; `py -m ruff check` exit 0 (`All checks passed!`); `py -m ruff check --select S` only standard test `S101` (`assert`) and pre-existing `S311` on line 254; `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` 0 errors in edited lines (3 pre-existing `tests.conftest` resolution errors on line 21).

## CODE REVIEW
- Scope (BLOCKING): PASS — only `test_mode06_fuzz` in `labs/dtclab/tests/generative/test_fuzz.py` modified; sanitizer and all out-of-scope files untouched.
- R1 Check: PASS — `else:` block after P0 comment (`# If no exception, the payload must be schema-valid`) checks `isinstance(result, DTCLabPayload)`, re-validates via `DTCLabPayload.model_validate(result.model_dump())`, and asserts `mid_key not in validated.mode_06_monitors`; `except (ValueError, TypeError)` preserved for the raising path.
- R2 Mutant: PASS — docstring of `test_mode06_fuzz` explicitly names the mutant: `Mutant killed: the sanitizer returns its input unchanged (fail-open).`
- R3 Tests: PASS — existing test `test_mode06_fuzz` updated in place; all other tests and assertions in `test_fuzz.py` preserved.
- Boundaries / Provenance / Craft: PASS — no cross-lab imports, no new magic numbers, minimal clean diff.

## Time
phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-13T22:25:52Z | 2026-12-13T22:27:24Z | 1.53 | ABSENT
