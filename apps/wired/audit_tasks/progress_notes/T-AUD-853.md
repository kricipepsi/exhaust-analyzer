# T-AUD-853 progress note

Defect T-AUD-676 D2 (`audit/logic_20261213/triage/S3.md:30`). Branch `audit-T-AUD-fixes-20261211`. BASE `57c18af9`.

## Baseline (BASE 57c18af9)

First action: `git status --porcelain` printed nothing; branch `audit-T-AUD-fixes-20261211`; `git rev-parse --short HEAD` = `57c18af9`.
Preconditions: `checked`, no `MISSING` line.

```
# 1. probe
REPRO D2 diagnose raised ValidationError vs OBD_INPUT_OUT_OF_RANGE / FATAL_INCOMPLETE abort from the S3 gate (CHARTER B3)
# 2. apps/wired suite
284 passed in 61.42s (0:01:01)
# 3. git status --porcelain
(empty)
```

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `57c18af9`; the three flags are at
  `composition.py:668`, `:690`, `:704` and `_out_of_range_input` at `:368` (triage says `:369`; one-line drift, the
  `def` is at 368, its docstring at 369).
- (b) The NEW test fails for the intended reason: `3 failed, 9 passed`; each decisive case ends
  `pydantic_core._pydantic_core.ValidationError: 1 validation error for OBDLiveDataPayload` (diagnose raises instead of
  the S3 abort). The 9 guard cases (True/False/None) pass on BASE, as criterion 2 allows.
- (c) Independent expected value: `_out_of_range_input` runs before any lab (`composition.py:225`) and returns
  `OBD_INPUT_OUT_OF_RANGE` through `abort_incomplete`, which gives `degradation_mode == "FATAL_INCOMPLETE"`
  (same path as `test_t_aud_692_wideband_abort.py`). So "maybe" must give fault_code `OBD_INPUT_OUT_OF_RANGE`, the flag
  name in the remediation, and the probe must print `NOREPRO D2 degradation_mode=FATAL_INCOMPLETE`. The test asserts these.
- (d) No contradiction prevents implementation.
- (e) Teach-back: add the three boolean C3/C9 flags to the S3 gate `_out_of_range_input`, accepting only `bool` or
  `None`, so a non-bool value aborts with `OBD_INPUT_OUT_OF_RANGE` instead of raising from the pydantic payload. The
  decisive check is `test_non_bool_flag_aborts` ("maybe" for each flag) plus the probe printing `NOREPRO D2`.

## Assumptions worked past

- Base suite count is `284 passed`, not the `282` at authoring. The task says to use "the count at First action", so 284
  is the base. Soft.
- Verification step 2 has `timeout -k 10 600` (10 min), above the 5-minute command limit. The suite takes about 61 s, so
  I ran it with `timeout -k 10 290`. Soft.
- Accepted type is strictly `bool` or `None` (triage: "bool-or-None"). A blank string, `"true"` or `1` is now an
  abort; before, pydantic lax mode coerced `"true"`/`1` and raised on others. The UI producer
  (`apps/ui/ui_payload.py:1259-1270`) sends only Python `True`/`False` or omits the key, so no UI path changes.
- Signature: `_out_of_range_input(obd_inputs: Any) -> tuple[str, str] | None` is unchanged; it raises nothing. No new
  number, so no `# wiki:` citation is needed. Rejected approach: coerce the flag in `_run_obdlab` (would hide bad input,
  against fail-closed).

## Work

- Red gate: NEW `apps/wired/tests/test_t_aud_676_d2.py` on BASE gave `3 failed, 9 passed`. Decisive failure line:
  `pydantic_core._pydantic_core.ValidationError: 1 validation error for OBDLiveDataPayload`.
- R1: `_out_of_range_input` (`composition.py:368`) now adds a problem `"<key>=<value!r> is not true or false"` for each
  of the three flags when the value is not `None` and not a `bool`. No new number.
- R3: no re-pin was needed. No existing test asserted the defect.
- Commit 1: `6e947f55`.

## Bounded debugging (shared tree, after commit 1)

- Frame: `apps/wired/tests/test_t_coma_3b_cranking_gas.py` `test_real_003_flooded_names_ns002`,
  `test_case_007_no_fuel_names_ns001`, `AssertionError` (`NS-NO-RULE` vs `NS-002`/`NS-001`).
- Invariant: the non-starter cases name their NS rule.
- Hypothesis: the cause is the parallel row's uncommitted edit of `labs/comlab/registry/rules/non_starter.json`
  (`git diff`: two `"tier": "SUGGESTIVE"` -> `"GATING"`), not this row. Neither test sends a `_bool` flag
  (`grep -n "_bool" tests/test_t_coma_3b_cranking_gas.py`: no hit).
- Check: a detached worktree at `6e947f55` under `C:/4DApp/recheck/t853`, with `PYTHONPATH` set to its labs and
  `apps/wired` (confirmed: `wired.__file__` and `registry.integration_shim.__file__` resolve inside it):
  `296 passed in 44.42s`; probe `NOREPRO D2 degradation_mode=FATAL_INCOMPLETE`. Hypothesis confirmed.
  Later the parallel edit left the tree, and the shared-tree suite gave `296 passed in 46.88s`.
- Mutant (same worktree, `composition.py` restored to BASE): `3 failed, 9 passed`. Restored to `6e947f55` after.

## VERIFICATION GATE

Run from `C:/4DApp/repo` at HEAD `0624a311` (this row's `6e947f55` plus parallel commits `e5061b21` T-AUD-880 and
`0624a311` T-AUD-855).

| step | command | expected | actual | verdict |
|---|---|---|---|---|
| 1 | probe `T-AUD-676/D2.py` | `NOREPRO D2` | `NOREPRO D2 degradation_mode=FATAL_INCOMPLETE` (base: `REPRO D2 diagnose raised ValidationError ...`) | PASS |
| 2 | apps/wired pytest | 284 + 12 NEW, no failed/error | `296 passed in 46.88s` (base `284 passed`) | PASS |
| 3 | `git status --porcelain` | none of this row's files after commits | before commit 2: only this note (and the RESULT); others are T-AUD-873's files | PASS after commit 2 |
| g1 | `py_compile`, `ruff check`, `ruff check --select S` | clean | compile ok; ruff `All checks passed!`; S: 5 x S101 `assert` in the NEW test only (pytest idiom; the same rule flags the sibling `test_t_aud_692_wideband_abort.py`) | PASS (finding noted) |
| g2 | pyright on `composition.py`, NEW test | 0 new errors | `6 errors`, all pre-existing: BASE `composition.py` alone gives `6 errors` (lines 278, 692-702 at BASE; none in the changed lines) | CLEAN-WITH-FINDINGS |
| g3 | deployed-layout import | ok | `import ok` | PASS |
| g8 | anti-orphan | no new name | none added | PASS |

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright errors at BASE).

## CODE REVIEW

- Scope: the diff is 9 lines in `_out_of_range_input` and the NEW test. No other line changed. PASS.
- Contracts: no new payload field; the three flags keep their `# consumer:` lines. PASS.
- Provenance: no numeric literal added. PASS.
- Boundaries: no new import. PASS.
- Tests: no network; decisive case fails on mutant. PASS.
- Craft: the flag tuple is inline in its one reader, so there is no orphan constant. No finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T00:31:49Z | 2026-12-15T00:39:43Z | 7 | ABSENT (no context meter in this session) |
