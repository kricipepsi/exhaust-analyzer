# T-AUD-855 progress note

Task: `apps/wired/audit_tasks/T-AUD-855_logic_fix_ui_c9_counters_int_855(1).md` (plan: NONE). Defect T-AUD-677 D2.

## Baseline (First action, 2026-12-15T00:31:50Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `57c18af9`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE:
  1. `REPRO D2 {'stored_dtc_count': 'float', 'pending_dtc_count': 'float', 'permanent_dtc_count': 'float', 'warmup_cycles_since_clear': 'float', 'miles_since_clear': 'float'} (miles_since_clear=737.0) vs every counter int (CHARTER B1)`
  2. `148 passed in 24.07s` (apps/ui)
  3. `284 passed in 59.33s` (apps/wired)
  4. `git status --porcelain`: empty.

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `57c18af9`, ui 148 passed, wired 284 passed, probe REPRO.
- (b) The probe prints REPRO because `ui_payload.py:1252` writes `float(val)` for the four counters and `:1256` writes `float(round(...))` for `miles_since_clear`. The NEW test will fail on the `type(...) is int` assertion (737.0 == 737 is True, so the decisive check is the type, not the value).
- (c) Independent value: 1186 / 1.609344 = 736.94, `round()` gives int 737. The probe's comment and R2 both say 737. Match.
- (d) No contradiction blocks the fix. One open decision (non-whole 2.5), resolved under Assumptions below by R1's "raise the same way" rule.
- (e) Teach-back: `build_diagnose_payload` must emit `stored_dtc_count`, `pending_dtc_count`, `permanent_dtc_count`, `warmup_cycles_since_clear` and `miles_since_clear` as `int`, not `float`. The decisive check is the probe printing `NOREPRO D2` and the NEW test asserting `type(obd["miles_since_clear"]) is int` and `== 737` for 1186 km.

## Assumptions worked past

- Non-whole direct-call value (2.5) for a counter: the triage row says the fix row must state it; the task does not, but R1 says "where the module rejects bad input by raising, raise the same way". The module rejects bad widget input by letting `float()`/`int()` raise `ValueError` (for example `float("abc")` at the same loop). Chosen: a non-whole value (2.5, NaN, inf) raises `ValueError`; it is not truncated (`int(2.5) == 2` would fabricate a count) and not passed on as float (the defect). The UI form cannot send it (`st.number_input(..., step=1)`, `app.py:773-777`). Reviewer can change this one branch without rework.
- The triage cites `:1251`/`:1255`; the lines are `:1252`/`:1256` at BASE (`grep -n "obd\[field\] = float(val)\|float(round(float(km)" apps/ui/ui_payload.py`). Off by one, in the triage, not the task: no stop.

## Design

- Signature unchanged: `build_diagnose_payload(widgets: dict[str, Any]) -> dict` .
- Approach: remove the four counters from the float loop, add a second loop over them that takes `float(val)`, raises `ValueError` when it is not whole, else writes `int(num)`. `miles_since_clear` drops the outer `float()` (`round()` of a float already returns `int`).
- Rejected: `int(val)` like the gas `hc`/`nox` precedent, because `int(2.5)` truncates silently.
- Boundary cases: absent key / None / "" -> no key (unchanged); "3" -> 3; 3.0 -> 3; 2.5 -> ValueError; 0 -> 0.

## Red gate (NEW test on BASE, before the fix)

`cd apps/ui && pytest -q tests/test_t_aud_677_d2.py`: 5 failed, 2 passed (the two empty-value guards).
Decisive failure line: `AssertionError: assert <class 'float'> is int` / `where <class 'float'> = type(737.0)`
(`test_km_1186_gives_int_737_miles`). This is the R1 reason: `miles_since_clear` was `float(round(...))`.

## Mutant

`git restore --source=57c18af9 apps/ui/ui_payload.py`, then the NEW test: `5 failed, 2 passed in 0.36s` (the decisive
case fails). `git restore apps/ui/ui_payload.py`, then the NEW test: `7 passed in 0.26s`.

## VERIFICATION GATE

| step | command | after-state | expected | verdict |
|---|---|---|---|---|
| 1 | probe `T-AUD-677/D2.py` | `NOREPRO D2 {'stored_dtc_count': 'int', 'pending_dtc_count': 'int', 'permanent_dtc_count': 'int', 'warmup_cycles_since_clear': 'int', 'miles_since_clear': 'int'}` | `NOREPRO D2` | PASS |
| 2 | apps/ui pytest | `155 passed in 22.32s` | 148 + 7 NEW, no failed | PASS |
| 3 | apps/wired pytest | `2 failed, 294 passed in 56.15s` | 284 passed, changed only by R3 re-pins | FINDING (not this row) |
| 4 | `git status --porcelain` | no line for this row's files after commit 2; lines of parallel rows remain | nothing for this row | PASS |

Step 3: the 2 failures are `tests/test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002` and
`::test_case_007_no_fuel_names_ns001` (`'NS-NO-RULE' != 'NS-002'` / `'NS-001'`). Cause cited: the uncommitted change of a
parallel row to `labs/comlab/registry/rules/non_starter.json` (`git diff --stat` shows 2 lines changed there; this row
did not touch it). The test file has no reference to `ui_payload`, `build_diagnose_payload`, the counters or miles
(`grep -n "ui_payload\|build_diagnose_payload\|_count\|miles" apps/wired/tests/test_t_coma_3b_cranking_gas.py`: no
output). The extra 12 tests (296 vs 284) come from the parallel row's untracked `apps/wired/tests/test_t_aud_676_d2.py`
and commits `6e947f55` (T-AUD-853) and `e5061b21` (T-AUD-880), all on the same branch. No R3 re-pin was needed:
`test_ui.py:299-304` and `test_t_aud_266_counters_unsupported.py:34` compare with `== 2.0` / `== 0.0`, which an int
satisfies.

Other gates: `py_compile` on both files OK; `py -m ruff check` on both: `All checks passed!`; `ruff --select S`
`ui_payload.py`: `All checks passed!`; pyright 1.1.410 on both: `0 errors, 0 warnings, 0 informations`; deployed-layout
import `from wired import diagnose`: `import ok`. `baseline.sh` and `isolation.py`: NOT RUN (the task's Verification
does not name them; the diff touches one UI function and adds no import).

## CODE REVIEW

- Scope: the diff is `apps/ui/ui_payload.py` (4 counters out of the float loop into an int loop; `float()` dropped
  around `round()`) and the NEW test file. No other line. CLEAN.
- Contracts: no new key, field or function; the five keys and their readers are unchanged. Anti-orphan: n/a. CLEAN.
- Provenance: no new numeric literal. CLEAN.
- Boundaries: no new import. CLEAN.
- Tests: no network; 7 cases, the decisive case fails on the mutant. CLEAN.
- Behaviour change to note: a non-whole counter (2.5, NaN) now raises `ValueError` (it was passed on as float). The
  form cannot send it (`step=1` number_input). Recorded under Assumptions worked past.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T00:31:50Z | 2026-12-15T00:37:41Z | 5 | ABSENT |
