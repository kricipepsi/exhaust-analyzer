# T-AUD-828 progress note

Task: `apps/wired/audit_tasks/T-AUD-828_logic_fix_suppress_gaslab_dict_or_object_828(1).md` (plan: NONE).

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`):

```
?? apps/wired/audit_tasks/progress_notes/T-AUD-919.md
audit-T-AUD-fixes-20261211
c2e873c6
```

`BASE = c2e873c6`. The untracked `T-AUD-919.md` is a parallel row's note; left alone.
T-AUD-827 is accepted (`a4d9a6a1 ledger: T-AUD-827 accepted`). Preconditions: `checked`, no `MISSING`.

Verification on BASE:

```
# 1.
REPRO D15 fault_code=LC-001(lean_condition) vs NS-NO-RULE(non_starter) when routing_directive is a dict
# 2.
744 passed, 5 skipped in 3.12s
# 3. (no output)
# 4.
?? apps/wired/audit_tasks/progress_notes/T-AUD-919.md
```

## Readiness

- (a) Starting state matches, except one count: branch and probe REPRO line are as stated; the registry suite gives
  `744 passed, 5 skipped`, not the task's `728 passed, 5 skipped`. SOFT `STATE-MISMATCH` (see blocker JSON); 744 is
  used as the base count.
- (b) The NEW test fails on BASE because `_non_starter_gate` reads `suppress_gaslab` with `getattr` only, so a dict
  directive gives `False` (the R2 mutant is the BASE code itself).
- (c) Independently derived: `getattr({"suppress_gaslab": True}, "suppress_gaslab", False)` is `False`; the object
  form is `True`. After the fix, both are `True`; the probe then routes to `NS-NO-RULE` and prints `NOREPRO D15`.
- (d) No contradiction or missing decision. R1 pins the pattern (`_perception_guarded`, `integration_shim.py:429`).
- (e) Teach-back: `_non_starter_gate` must read `suppress_gaslab` from a dict directive with `.get` and from an
  object with `getattr`, as `_perception_guarded` does. The decisive checks are the probe printing `NOREPRO D15` and
  the new test passing for both shapes (it fails on BASE for the dict case).

## Assumptions worked past

- Base registry count is 744, not 728 (the task text predates rows that landed since). Recorded as a soft finding in
  `T-AUD-828.blocker.json`; the after count is 744 plus the new tests.
- Callers: `_non_starter_gate` has one caller, `route_case` (`integration_shim.py:1659`); no caller outside the file
  (`grep -rn _non_starter_gate labs apps --include=*.py | grep -v integration_shim.py` prints nothing).
- Signature unchanged: `_non_starter_gate(payload: dict[str, Any]) -> bool`, raises nothing new. Boundary cases: absent
  directive (`None`) gives `False` (getattr branch, as before); dict without the key gives `False`.

## Red gate (criterion 2)

New test on BASE code (`pytest -q tests/test_t_aud_672_d15_suppress_gaslab.py` from `labs/comlab/registry`):

```
E       assert False is True
1 failed, 1 passed in 0.39s
```

`test_dict_and_object_directive_agree` fails because the dict directive gives `False` under the getattr-only read
(the R2 mutant is the BASE code). `test_absent_directive_is_no_gate` passes on BASE by design: it pins the unchanged
absent-directive behaviour.

## Change

`labs/comlab/registry/integration_shim.py::_non_starter_gate`: bind the directive, read `suppress_gaslab` with
`.get` when it is a dict, else with `getattr` (the `_perception_guarded` pattern, R1). Object case unchanged.
Commit `d05795c0`.

## VERIFICATION GATE

```
# 1.
NOREPRO D15
# 2.
746 passed, 5 skipped in 3.26s        (base 744 + 2 NEW; no failed, no error)
# 3. (no output)
# 4.
?? apps/wired/audit_tasks/progress_notes/T-AUD-919.md    (parallel row; left alone)
```

The previous decisive failure (`REPRO D15 fault_code=LC-001(lean_condition) vs NS-NO-RULE(non_starter)`) is gone.
`git diff c2e873c6 --stat`: `integration_shim.py` and the NEW test only (before commit 2).

Task-end gate items:
- py_compile, `ruff check`, `ruff check --select S`: pass on both files.
- pyright: `1 error` at `integration_shim.py:1150:38` (`Operator "+" not supported for types "float | None"`).
  Pre-existing: the same error at the same line on the BASE copy
  (`git show c2e873c6:labs/comlab/registry/integration_shim.py` to `C:/4DApp/recheck/T-AUD-828/`). Not in this
  row's scope.
- Import sanity: `from wired import diagnose` prints `import ok`.
- Anti-orphan: no new name; the edit adds a local only.

Verdict: CLEAN-WITH-FINDINGS (the pyright error at line 1150 is pre-existing, cited above).

## CODE REVIEW

- Scope: the diff touches `_non_starter_gate` only (body and docstring) plus the NEW test. No other shim defect
  touched (T-AUD-889 out of scope). Probe not edited.
- Contracts: no new field. Signature `_non_starter_gate(payload: dict[str, Any]) -> bool` unchanged.
- Provenance: no numeric literal added.
- Boundaries: no new import in the shim; the COMLab import firewall stays (dict and getattr reads only).
- Tests: no network; pure function calls.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-14T23:48:01Z | 2026-12-14T23:49:40Z | 1.65 (99 s, `date -d` difference) | ABSENT |
