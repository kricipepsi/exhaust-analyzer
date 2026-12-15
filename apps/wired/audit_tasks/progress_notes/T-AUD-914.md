# T-AUD-914 progress note

Remove the orphan `ObdEmissionsView` from OBDLab (T-AUD-779 D5).

## Baseline (First action, Preconditions, Verification on BASE)

```text
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
145aecdf
$ (Preconditions loop)
checked
$ (Verification 1) cd labs/obdlab && pytest -p no:cacheprovider -q | tail -1
665 passed in 2.38s
$ (Verification 2) git status --porcelain
(empty)
$ grep -rn ObdEmissionsView labs apps --include=*.py
labs/obdlab/obdlab/schemas/dna_view.py:75:class ObdEmissionsView(BaseModel):
labs/obdlab/obdlab/schemas/__init__.py:8:    ObdEmissionsView,
labs/obdlab/obdlab/schemas/__init__.py:34:    "ObdEmissionsView",
```

BASE = `145aecdf`.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean tree, BASE `145aecdf`, `665 passed`; the grep
  shows only the class (`dna_view.py:75-77`) and its re-export (`__init__.py:8`, `:34`). No other reference (R1 stop (b) does not apply).
- (b) The NEW test fails on BASE because `obdlab.schemas` still exports `ObdEmissionsView` (observed line below, under Red gate).
- (c) Expected value derived independently: after the removal, `hasattr(obdlab.schemas, "ObdEmissionsView")` is `False`
  and `hasattr(obdlab.schemas.dna_view, "ObdEmissionsView")` is `False`; the suite count is 665 + 2 new = `667 passed`.
- (d) No contradiction or missing decision. The triage row (S6.md:31) and R1 name the same two files and lines.
- (e) Teach-back: delete the `ObdEmissionsView` class from `dna_view.py` and its import and `__all__` entry from
  `obdlab/schemas/__init__.py`, and add a test that both modules lack the name. The decisive check is the new test: red
  on BASE, green after, with the OBDLab suite at `667 passed` and no failure.

## Assumptions worked past

- The R1 grep covers `labs apps` only. The probe `audit/logic_20261213/probes/T-AUD-779/D5.py` also imports the class;
  R1 names it as an allowed reference and as out of scope.
- Signatures: no function changes. The test module has two test functions with no arguments that return `None`.

## Red gate (criterion 2)

```text
$ cd labs/obdlab && pytest -p no:cacheprovider -q tests/unit/test_t_aud_779_d5.py   # on BASE
E       AssertionError: assert not True
E        +  where True = hasattr(<module 'obdlab.schemas' ...>, 'ObdEmissionsView')
E        +  where True = hasattr(<module 'obdlab.schemas.dna_view' ...>, 'ObdEmissionsView')
2 failed in 0.98s
```

Mutant (R2): after the fix, `git restore` of the two schema files makes the test `2 failed in 0.61s`. After
`git apply` of the saved patch (`C:/4DApp/recheck/T-AUD-914_r1.patch`) it is `2 passed in 0.44s`.

## VERIFICATION GATE

```text
$ (Verification 1) cd labs/obdlab && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q | tail -1
667 passed in 5.04s            # 665 base + 2 new; no failed, no error
$ (Verification 2) git status --porcelain     # after commit 1
?? apps/wired/audit_tasks/progress_notes/T-AUD-914.md   # this note: commit 2
$ py_compile (3 files)                         compile-ok
$ py -m ruff check (3 files)                   All checks passed!
$ py -m ruff check --select S (3 files)        S101 x3 in the test file only (pytest assert; the neighbour
                                               test_t_aud_836_absent_pids_none.py gives 6 S101 the same way)
$ py -m pyright --pythonpath ... (3 files)     0 errors, 0 warnings, 0 informations
$ import sanity: from wired import diagnose    import ok
$ grep -rn ObdEmissionsView labs apps --include=*.py   only the new test file
```

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff deletes `dna_view.py:75-77` (the class) and `__init__.py:8`, `:34` (the import and the `__all__`
  entry), and adds one test file. No other line changed. `Field` and `BaseModel` are still used by `ObdLabDnaView`.
- Contracts: no field is added. `egr_equipped` in DTCLab (`DtcEmissionsView`) is not touched.
- Provenance: no numeric literal is added.
- Boundaries: the test imports only `obdlab`. There is no cross-lab import.
- Anti-orphan: no new name. The removed name has no reader in `labs` or `apps`.
- R3: no re-pin was needed. No existing test asserted the defect.
- Out of scope: the probe `audit/logic_20261213/probes/T-AUD-779/D5.py` now raises `ImportError` (R1: Cowork re-cuts it).

Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, red, fix, gates, commit 1 | 2026-12-15T23:29:43Z | 2026-12-15T23:31:43Z | 2 | ABSENT |
| note, RESULT, commit 2 | 2026-12-15T23:31:43Z | 2026-12-15T23:32:05Z | 0 (22 s) | ABSENT |

Total: 2 min (command: date arithmetic on the clock reads). Context use: ABSENT (no meter in this session).
