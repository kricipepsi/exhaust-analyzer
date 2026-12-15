# T-AUD-923 progress note: `absent_ok` OBD exclusion rows, NF-001 ECT bound

Task: `repo/apps/wired/audit_tasks/T-AUD-923_logic_fix_nf001_ect_absent_ok_923(3).md` (plan: NONE).

## Baseline (First action, 2026-12-15T09:24Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
b414d642
```
`git status --porcelain` printed no line. BASE = `b414d642` (ledger: T-AUD-922 accepted).

Preconditions: no `MISSING` line, `grep -c absent_ok schema_v2.py` = `0`, then `checked`.

Verification on BASE:
- Step 1: `REPRO D3 ECT 120 degC, MIL only -> NF-001 0.93 vs a cooling-system fault (OBD_VOCABULARY 23.1 CRITICAL_OVERHEAT >= 120 degC)`
- Step 2: `1198 passed, 5 skipped in 15.14s` (the task text says 1196 + T-AUD-922's tests; T-AUD-922 added 2).
- Step 3: `296 passed in 55.21s`
- Step 4: no line.

## Readiness

(a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, clean tree, BASE `b414d642`; every cited
anchor is at the cited line (`grep -n`: schema_v2.py:155 `class OBDEvidence`, :176 validator; integration_shim.py:707
`_check_obd_evidence`, :1235 OBD `any_satisfied = True`, :1297 `any(_check_obd_evidence ...)`); D3 probe REPROs.
(b) NEW test (a) fails on BASE for the intended reason: NF-001 has no `ect_c` row, so ECT 120 degC still scores 0.93
(failure line recorded under `## Red gate` below).
(c) Decisive value derived by hand: row `ect_c lt 120.0` with observed 120.0 -> `120.0 < 120.0` is False -> GATING
fails -> `_score_rule` returns `None`; at 90.0 the row holds; with `ect_c` absent `absent_ok` returns True; the other
six NF-001 GATING rows (hc, co, co2, o2, nox, obd_lambda) on `_CLEAN` keep `any_satisfied` True, so NF-001 still
scores 0.93 in (b). The test asserts the same.
(d) No contradiction or missing decision: R1-R7 pin the schema field, the check, the two count sites, the rule row,
the doc paragraph and the tests.
(e) Teach-back: add `absent_ok` to `OBDEvidence` (GATING only), make a missing PID satisfy such a row, keep it out of
the "any satisfied" count, and add `ect_c lt 120 GATING absent_ok` to NF-001. The decisive check is the D3 probe
printing `NOREPRO` and the NEW test (a) going from red to green while the three R7 pins stay green.

Assumptions worked past: none at readiness.

R3 confirmation (no change needed, line numbers on BASE):
- `_gating_passes` integration_shim.py:751-764 calls `_check_obd_evidence` on GATING rows only; an `absent_ok` row
  passes there when the PID is absent (intended) and is tested as today when present.
- `_has_own_strong_evidence` :1027-1041 counts only `DEFINITIVE` OBD rows (:1035); an `absent_ok` row is GATING by R1.
- `_strict_support` :1173-1195 drops GATING rows from `support` at :1188; an `absent_ok` row is never support.

Signatures (unchanged): `_check_obd_evidence(ev: OBDEvidence, obs: _Observation) -> bool`;
`OBDEvidence._check_operator_values(self) -> Self` raises `ValueError` (pydantic `ValidationError`, a `ValueError`
subclass) for `absent_ok=True` with a tier other than GATING.

## Red gate (NEW tests on BASE code, test file only)

```
$ cd labs/comlab && pytest -p no:cacheprovider -q registry/tests/test_t_aud_923_absent_ok.py
E       AssertionError: assert 0.93 is None        (test_a: NF-001 scores 0.93 at ect_c 120.0)
E       absent_ok  Extra inputs are not permitted  (test_c, test_d: field does not exist)
FAILED registry/tests/test_t_aud_923_absent_ok.py::test_a_nf001_blocked_at_critical_overheat
FAILED registry/tests/test_t_aud_923_absent_ok.py::test_c_absent_ok_is_gating_only
FAILED registry/tests/test_t_aud_923_absent_ok.py::test_d_absent_ok_rows_are_not_evidence
3 failed, 2 passed in 0.57s
```
The two passes on BASE are (b) `ect_absent` and (b) `ect_90`: NF-001 fires on BASE, as (b) requires.

## Mutants (script `C:/4DApp/recheck/t923_mutant.py`; it edits in place and restores the bytes after each run)

| mutant | result |
|---|---|
| M1 revert R2 (`return False`) | (a) passes; `test_b[ect_absent]` FAILED, `test_d` FAILED (2 failed, 3 passed) |
| M2 remove the R4 row | `test_a` FAILED (1 failed, 4 passed) |
| M3 revert R3 score site (`any_satisfied = True`) | `test_d` FAILED |
| M4 revert R3 prune site | `test_d` FAILED |

`git diff --stat` after the script: unchanged (4 files, 27 insertions, 4 deletions).

## VERIFICATION GATE

Run from `C:/4DApp/repo`, after the edits, sequentially:
- Step 1: `NOREPRO D3` (BASE: `REPRO D3 ... NF-001 0.93 ...`).
- Step 2: `1253 passed, 5 skipped in 11.03s`. No `failed`, no `error`. Population: `b414d642` 1198 + 50 from
  Cowork's inline commits that landed on the branch during this session (`d52f2afa`..`a4934254`:
  `test_t_aud_777_d1_d3.py` + `test_t_aud_778_d5_d6.py`, `50 tests collected`) = 1248 (stash run on `a4934254`:
  `1248 passed, 5 skipped in 11.02s`), + 5 NEW cases = 1253.
- Step 3: `296 passed in 46.05s` (BASE `296 passed in 55.21s`).
- Step 4: after commit 1, `git status --porcelain` shows only this note (and later the RESULT), both in scope.
- R7 pins: `test_no_fault_rules.py`, `test_t_aud_587_nf001_trim_cf002_c2.py`, `test_t_aud_776_d1_nf_only_codes.py`
  with the NEW file: `28 passed in 0.73s`, unchanged files.
- Collected-ID diff BASE vs after (`pytest --collect-only`, sorted, diffed): the only new IDs are the 5 NEW cases.
- Registry sub-suite: `757 passed, 5 skipped`.
- py_compile: OK on the 3 touched .py files. `ruff check`: `All checks passed!`. `ruff --select S`: 5 x S101
  (`assert`) in the NEW test file only; the neighbour test `test_t_aud_776_d1_nf_only_codes.py` has 8 of the same.
  Source files: S clean (BASE also clean).
- pyright: 1 error, `integration_shim.py:1151` `Operator "+" not supported for "float | None"`; pre-existing, the same
  error is at :1150 on BASE (stash run); not a touched line.
- Deployed-layout import: `import ok`. `audit/tools/isolation.py`: `violations: 0`.
- Anti-orphan: `absent_ok` is read in `integration_shim.py:714,1236,1298` and in `rules/no_fault.json`.
- `audit/tools/baseline.sh`: NOT RUN (not in this task's Verification; the three suites above cover the touched code).

Verdict: CLEAN.

## CODE REVIEW

Diff `b414d642..d307951b`, re-read line by line:
- Scope: schema_v2.py adds R1 only (field, class docstring line, validator check). integration_shim.py changes R2
  (docstring, `return ev.absent_ok`) and the two R3 sites only. no_fault.json adds the R4 row only, values as pinned.
  SCHEMA_V2_SPEC.md §3.4 adds one paragraph. No drive-by change.
- Contracts: the field has its consumers (`_check_obd_evidence`, `_score_rule_raw`, `_prune_attribution`).
  `extra=forbid` still holds; a rule row with an unknown key still fails to load.
- Provenance: 120.0 cites `OBD_VOCABULARY §23.1` in the row (`OBD_VOCABULARY.md:763` `CRITICAL_OVERHEAT | ≥ 120°C`).
- Behaviour: `lt 120.0` means 120.0 itself blocks NF-001 (CRITICAL_OVERHEAT is `≥ 120`). A present value is
  tested as before. A GATING `absent_ok` row adds no score bonus, as for every GATING row.
- Tests: no network; build `_Observation` directly; (d) also asserts the prune attribution, so the R3 complement holds.
Findings: none blocking.

## Assumptions worked past

- Suite counts: Cowork committed 5 inline commits on this branch during the session (`d52f2afa`..`a4934254`, from
  10:26+01:00), adding 50 comlab tests. My first after-run (1249) fell between those commits. The stash BASE re-run
  and the collected-ID diff were on `a4934254` plus my working tree; the diff shows only the 5 NEW cases. My commit 1
  (`d307951b`) has parent `a4934254` and touches only my 5 paths. The verification of the `b414d642` baseline
  (Step 1 REPRO, Step 3 296) stands.
- R1 "a docstring line": I added it to the class docstring and to the `Field` description.
- Test (d) uses a second `absent_ok` row (`rpm lt 400`) to cover "only satisfied rows are absent_ok" with both PIDs
  absent, one present, and both present.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
implement and verify (one session, plan NONE) | 2026-12-15T09:24:08Z | 2026-12-15T09:31:23Z | 7 | ABSENT (not shown to the agent)
