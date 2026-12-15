# T-AUD-899 progress note

Row T-AUD-899 (T-AUD-774 D6). Branch `audit-T-AUD-fixes-20261211`. BASE `23293e05`.

## Baseline (BASE, before any edit)

First action: `git status --porcelain` showed only parallel-row files (`apps/wired/wired/composition.py`,
`progress_notes/T-AUD-887.md`, `progress_notes/T-AUD-894.md`, `apps/wired/tests/test_t_aud_676_d3.py`). Branch
`audit-T-AUD-fixes-20261211`, short sha `23293e05`.

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D6 _GAS_FAMILY maps EGR_STUCK_CLOSED but _match_gas_profile returns ['NONE', 'RICH_ATTENUATING', 'WORN_VALVE_SEALS'] and never reads d_nox vs no dead mapping (T-AUD-513 retired the no-load EGR branch)`
2. `1280 passed, 5 skipped in 34.02s`
3. Only parallel-row lines (task files of rows 887, 889, 892-895, 899, 900, 906, 916 modified by Cowork;
   `composition.py`; `T-AUD-889.blocker.json`; `T-AUD-894.md`; `test_t_aud_676_d3.py`).

NEW test on BASE (`pytest tests/test_t_aud_774_d6.py`): `2 failed`. Decisive failure lines:
- `AssertionError: EGR_STUCK_CLOSED` / `assert 'EGR_STUCK_CLOSED' in {'NONE', 'RICH_ATTENUATING', 'WORN_VALVE_SEALS'}`
- `assert 'EGR_STUCK_CLOSED' not in {'WORN_VALVE_SEALS': 'mechanical_wear', 'EGR_STUCK_CLOSED': 'lean_condition'}`

## Readiness

(a) Starting state matches the task: branch, clean own scope, probe REPRO, `EGR_STUCK_CLOSED` at `delta_engine.py:65`
    and `:556`, `d_nox` parameter at `:506`, call at `:492`, result field at `:93`.
(b) The NEW test fails for the intended reason: `_GAS_FAMILY` maps `EGR_STUCK_CLOSED`, which `_match_gas_profile`
    cannot return.
(c) Derived independently: after R1, `_GAS_FAMILY` = {`WORN_VALVE_SEALS`}, returns = {`WORN_VALVE_SEALS`,
    `RICH_ATTENUATING`, `NONE`}, so the subset holds; the probe then prints `NOREPRO D6 mapped=False ...`. Test agrees.
(d) No contradiction prevents implementation. Callers checked: `_match_gas_profile` has one call site (`:492`);
    `tests/unit/test_delta_engine.py:502` reads the `d_nox` result field, which stays.
(e) Teach-back: remove `EGR_STUCK_CLOSED` from `GasProfileLit` and `_GAS_FAMILY`, and drop the unread `d_nox`
    parameter of `_match_gas_profile`, keeping the `d_nox` result field. The decisive check is that every
    `_GAS_FAMILY` key is a profile `_match_gas_profile` returns, and the D6 probe prints `NOREPRO`.

## Assumptions worked past

- The triage row places the regression test in `tests/unit/test_delta_engine.py`; the task R2 names a NEW file
  `tests/test_t_aud_774_d6.py`. The task binds; I used the NEW file.
- Base suite count is `1280 passed, 5 skipped`, not the `1273` of authoring time. Parallel rows on this branch add
  tests; I use 1280 as the base count.
- `vocabulary.py:284` (`ChemicalSignature.EGR_STUCK_CLOSED`) and `tests/unit/test_t_coma_27_unrouted_states.py:23`
  are the COMLab chemical-state vocabulary, not the delta-engine gas profile. Out of R1 scope; unchanged.
- Verification step 2 has `timeout 600`; the 5-minute limit applies, so I ran it with `timeout 280` (the suite takes
  about 35 s).

## Signatures (before / after)

- `DeltaEngine._match_gas_profile(d_hc: int | None, d_nox: int | None, d_lambda: float | None, idle_lambda: float | None) -> GasProfileLit`
  becomes `_match_gas_profile(d_hc: int | None, d_lambda: float | None, idle_lambda: float | None) -> GasProfileLit`.
  It raises no exception. It has one caller (`delta_engine.py:491`).
- `GasProfileLit` loses `"EGR_STUCK_CLOSED"`. `_GAS_FAMILY` keeps `WORN_VALVE_SEALS` only.
- `DeltaGasResult.d_nox` and its assignment stay (read by `tests/unit/test_delta_engine.py:502`).
- Approach chosen: delete the four lines. Rejected: keep `d_nox` and add a NOx branch (that adds a domain rule, which
  R1 forbids, and T-AUD-513 retired it).

## VERIFICATION GATE

Run from `C:/4DApp/repo`, `PY=C:/4DApp/.venv/Scripts/python.exe`, after commit 1 (`5027ab42`).

| # | gate | result |
|---|---|---|
| V1 | D6 probe | `NOREPRO D6 mapped=False returned=['NONE', 'RICH_ATTENUATING', 'WORN_VALVE_SEALS'] reads_d_nox=False` (base: `REPRO D6 ...`) |
| V2 | comlab suite (`timeout 280`) | `1282 passed, 5 skipped in 21.61s` = base 1280 + 2 NEW; no `failed`, no `error` |
| V3 | `git status --porcelain` | no line for this row's code or test files; the note and RESULT go in commit 2. Other lines belong to parallel rows 889, 892, 911 |
| G1 | py_compile, `ruff check` | compile-ok; `All checks passed!` |
| G1s | `ruff check --select S` | `delta_engine.py` clean; test file: 4 × S101 (pytest `assert`). The same rule fires on the neighbour `tests/test_t_aud_774_d4.py` (`Found 5 errors.`), so this is the suite convention |
| G2 | pyright 1.1.410 | `0 errors, 0 warnings, 0 informations` |
| G3 | deployed-layout import | `import ok` |
| G7 | `audit/tools/isolation.py` | `violations: 0` |
| R2 mutant | R1 reverted (`git stash push -- delta_engine.py`), NEW test run, then `stash pop` | `2 failed`; diff restored (`5 +----`) |
| red gate | NEW test on BASE | `2 failed` (failure lines under Baseline) |

Not run: `audit/tools/baseline.sh` (gate 5). The task Verification does not name it, and the comlab suite covers the
one touched module.

## CODE REVIEW

- Scope: `delta_engine.py` diff is 1 insertion, 4 deletions: the two `EGR_STUCK_CLOSED` lines, the `d_nox` parameter,
  and its argument at the call. No other line. PASS.
- Contracts: no new field. `d_nox` result field kept. Anti-orphan: `grep -rn _match_gas_profile labs apps` shows one
  caller, which now has the new signature. PASS.
- Provenance: no new number. PASS.
- Boundaries: no new import across labs. PASS.
- Tests: no network. The test reads the `return` literals with `inspect` + `ast`, as R2 says. PASS.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (first action to finish line) | 2026-12-15T23:09:33Z | 2026-12-15T23:13:37Z | 4.1 | ABSENT (no context meter is visible in the session) |

Expected 15 min; stop rule 60 min. Not reached.
