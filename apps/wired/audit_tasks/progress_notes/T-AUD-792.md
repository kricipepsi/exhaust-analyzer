# T-AUD-792 progress note: C9 blocks on DTC / MIL

## Baseline (First action, 2026-12-14T12:04:13Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
477a4501
```
No `git status` line. BASE = `477a4501`. Preconditions: `checked`, no `MISSING` line.

Verification step 1 on BASE:
```
REPRO D1 fault_code=NF-001 confidence=0.93 is_fault=False vs not NF-001 (confirmed P0507 + active_mil=True)
```

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `477a4501`, probe prints `REPRO D1`.
- (b) The NEW tests fail for the intended reason on BASE: `_health_confirmation_state` reads only the OBD counters, so
  the four trigger tests get `SYSTEM_HEALTH_CONFIRMED`; `_Observation` ignores unknown kwargs (no `extra="forbid"`),
  so `permanent_dtcs` / `active_mil` are dropped silently, not raised. (Red run below.)
- (c) Independent expected value: the healthy C9 pids (readiness 1, counts 0, margin 20, warm-ups 13, miles 1186,
  trims 0) meet every threshold in `integration_shim.py:870-940` and give `SYSTEM_HEALTH_CONFIRMED`; adding any one of
  `dtcs=["P0507"]`, `pending_dtcs=["P0507"]`, `permanent_dtcs=["P0507"]`, `active_mil=True` must give
  `SENSOR_HEALTH_UNPROVEN_ABSTAIN` per R1. The probe input carries `P0507` + MIL on, so it must print `NOREPRO D1`.
- (d) No contradiction or missing decision: R1 pins the return value and the `None` path, R2 pins the fields and source
  keys, R4 pins the five tests.
- (e) Teach-back: the shim's C9 state abstains whenever the C9 block is present and the car has a confirmed, pending or
  permanent DTC or the MIL on, reading two new `_Observation` fields filled from `dtc_lab_output`. The decisive checks
  are probe D1 printing `NOREPRO D1` and the five NEW tests passing in the COMLab suite.

## Assumptions worked past

- `active_mil` is coerced with `bool(...)` only when the key is present and not `None`; absent stays `None` (hard
  absence, per the skill). Only `True` blocks, per R1 ("`obs.active_mil` is `True`").
- The block check is placed after the `None` return and before the counter checks, so the `None` path is unchanged.

## Signatures

- `_Observation.permanent_dtcs: list[str] = Field(default_factory=list)`
- `_Observation.active_mil: bool | None = None`
- `_health_confirmation_state(obs: _Observation) -> HealthConfirmationState | None` (unchanged signature).

## Red run (BASE + NEW test, before the shim edit)

```
$ cd labs/comlab && pytest -q registry/tests/test_t_aud_792_c9_dtc_block.py
FAILED ...::test_confirmed_dtc_abstains / test_pending_dtc_abstains / test_permanent_dtc_abstains / test_active_mil_abstains
4 failed, 1 passed in 0.53s
```
The PIN passes on BASE, as a PIN should. The four triggers fail on the assertion (got `SYSTEM_HEALTH_CONFIRMED`).

## Mutation

I removed `or obs.permanent_dtcs` from the R1 guard, and then:
`FAILED registry/tests/test_t_aud_792_c9_dtc_block.py::test_permanent_dtc_abstains`, `1 failed, 4 passed`. Guard restored
(the `git diff` after that matches the committed diff).

## Blocked (soft; record `T-AUD-792.blocker.json`, validator `OK`)

- CONTRADICTION: R1 (task line 42) against Verification step 2 (line 111) and `### Files to touch ###`.
  `registry/tests/test_t_aud_110_override_dtc_gating.py:75` pins `(_C9_HEALTHY, "NF-002", ["P0171"], True)`. NF-002
  ("false lean DTC") fires only through the C9 boost, and R1 now blocks C9 when P0171 is a confirmed DTC.
  Settling: that module on BASE `477a4501` gives `15 passed`; on `ce5a7f0d` it gives `1 failed, 14 passed`
  (`[pids1-NF-002-dtcs1-True]`, `assert (None is not None) is True`).
  Chosen interpretation: implement R1 as written, do not edit `test_t_aud_110` (not authorised), and record criterion 2
  as NOT MET. Cowork must decide: flip that case to `False` (the result R1 intends), or narrow R1.

## VERIFICATION GATE

| step | expected | got | verdict |
|---|---|---|---|
| 1 probe D1 | `NOREPRO D1` | `NOREPRO D1` (BASE: `REPRO D1 fault_code=NF-001 confidence=0.93 ...`) | PASS |
| 2 COMLab suite | `passed`, no `failed`/`error` | `1 failed, 1107 passed, 5 skipped in 9.53s`; NEW module `5 passed in 0.37s` | FAIL (T-AUD-110 case, see Blocked) |
| 3 `git status --porcelain` | none of this row's files | empty after commit 2 (T-AUD-791 committed its files on the same branch) | PASS |
| py_compile, ruff | clean | `All checks passed!` | PASS |
| ruff `--select S` | clean | shim clean; test: 5 × S101 `assert` (the same pattern as the existing `test_t_aud_266_c9_counters_unsupported.py`, 7 × S101) | PASS (pytest idiom) |
| pyright | 0 errors | `0 errors, 0 warnings, 0 informations` | PASS |
| import sanity | import ok | `import ok` | PASS |
| isolation | `violations: 4` or fewer | `violations: 0` | PASS |
| anti-orphan | each new field read | `permanent_dtcs`, `active_mil` read at `integration_shim.py:902` | PASS |
| baseline.sh | — | NOT RUN: the task's Verification does not name it, and the COMLab suite above covers the touched files | NOT RUN |

Verdict: BLOCKED on one in-scope gate (step 2). R1 causes the failure, and fixing it needs a write that is not authorised.

## CODE REVIEW

- Scope: the diff touches only `_Observation`, the docstring and body of `_build_observation`, and
  `_health_confirmation_state`, plus the NEW test. No counters, trims, thresholds or other C-blocks changed (R3).
- Contracts: the two new fields are read by `_health_confirmation_state` and are filled from `dtc_lab_output` keys
  that `comlab/schemas/ingestion.py:302,306` defines (`active_mil: bool`, `permanent_dtcs`).
- Boundaries: no new import. The shim stays self-contained.
- Hard absence: a missing `active_mil` stays `None` and does not block. Only `True` blocks (R1).
- Finding: the T-AUD-110 conflict above. No other finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, red test, implement, verify, note | 2026-12-14T12:04:13Z | 2026-12-14T12:07:40Z | 3.5 (207 s, `date -d` difference) | ABSENT (not exposed to the session) |
