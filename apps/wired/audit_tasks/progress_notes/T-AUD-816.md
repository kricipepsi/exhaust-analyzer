# T-AUD-816 progress note

NF-001 gets a GATING row `ect_c lt 120.0` (OBD_VOCABULARY §23.1 CRITICAL_OVERHEAT).

## Baseline (BASE `28f4b1e9`)

First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`

```
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.md
audit-T-AUD-fixes-20261211
28f4b1e9
```

The two `T-AUD-824` lines are files of a parallel row. Left alone.

Preconditions: `checked`, no `MISSING` line.

P1: `grep -n CRITICAL_OVERHEAT labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md` →
`763:| \`CRITICAL_OVERHEAT\` | ≥ 120°C | ...` (table of §23.1). P1 = 120 °C confirmed.

Verification on BASE:
1. `REPRO D3 ECT 120 degC, MIL only -> NF-001 0.93 vs a cooling-system fault (OBD_VOCABULARY 23.1 CRITICAL_OVERHEAT >= 120 degC)`
2. `739 passed, 5 skipped in 5.08s`
3. (no output)
4. only the two `T-AUD-824` lines.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean except parallel row T-AUD-824, BASE `28f4b1e9`, `git -C C:/4DApp/repo rev-parse --short HEAD`. T-AUD-815 is `done` in the ledger (line 80).
- (b) Test fails for intended reason: to be confirmed in `## Red gate` below before the JSON edit: (a) asserts NF-001 does not score at ECT 120; on BASE NF-001 has no ECT row, so it scores.
- (c) Independent expected value: §23.1 says CRITICAL_OVERHEAT is `≥ 120°C`, so the allowed region is `ect_c < 120`; operator `lt` with value 120.0. At 120 the row fails (120 < 120 is false); with mutant `le` it passes, so test (a) catches the mutant. At 90 the row passes.
- (d) No contradiction prevents implementation. The suite count in Expected (728) differs from the measured base (739); see Assumptions.
- (e) Teach-back: append one GATING OBD row `ect_c lt 120.0 degC` to NF-001 in `no_fault.json`, plus a new test file with case (a) ECT 120 → no NF-001 and case (b) ECT 90 clean gas → NF-001. Decisive checks: probe D3 prints `NOREPRO D3`, and the registry suite is 739 + 2 new passed with no failure.

## Assumptions worked past

- Base suite count is `739 passed, 5 skipped`, not the `728` the task states. Earlier rows on this branch (T-AUD-815, T-AUD-817, T-AUD-819) added tests after authoring. SOFT: the after-state target is 739 + this row's new tests.
- An absent `ect_c` makes a GATING row unsatisfied (`_gating_passes`, `integration_shim.py:750`), so NF-001 will not fire without a coolant temperature. The ruling pins the GATING tier; I followed it. This turned into the HARD stop under `## Blocked`.

## Red gate

New test `labs/comlab/registry/tests/test_t_aud_776_d3_nf001_ect.py` on BASE (`pytest -q tests/test_t_aud_776_d3_nf001_ect.py`):
`FAILED ...::test_a_nf001_blocked_at_critical_overheat` with `AssertionError: assert 0.93 is None`; `1 failed, 1 passed`.
(a) fails for the intended reason: NF-001 has no ECT row on BASE and scores 0.93 at ECT 120.

## After R1 (applied, then rolled back)

1. Probe D3: `NOREPRO D3`.
2. Registry suite: `3 failed, 738 passed, 5 skipped in 4.56s`.
   - `test_no_fault_rules.py::test_clean_no_dtc_payload_routes_to_no_fault`: `assert 'catalyst_failure' == 'no_fault'`
   - `test_t_aud_587_nf001_trim_cf002_c2.py::test_nf001_kept_without_trim_or_with_small_trim`: `assert None is not None`, obd_pids has no `ect_c`
   - `test_t_aud_776_d1_nf_only_codes.py::test_b_nf001_fires_without_dtc_on_clean_gas`: same.

Bounded-debugging record:
- Frame: `integration_shim.py:711` `_check_obd_evidence`, `if val is None` → False; `_gating_passes` (`:750`) then returns False.
- Invariant: "Missing PID (``None``) is never satisfied — hard absence" (`:708`); every GATING row must be satisfied (`:752`).
- Hypothesis: the three tests fail only because their observations carry no `ect_c`. Confirmed: their `obd_pids` printed in the traceback hold no `ect_c`, and the new test (b) with `ect_c` 90 passes.
- Patch plan: none in scope. Every fix needs a write outside `### Files to touch ###` or a domain ruling.

## Blocked

HARD, CONTRADICTION. R1 (line 40) pins `ect_c lt 120` as GATING. A missing PID never satisfies an OBD row, so NF-001 can no
longer fire when no coolant temperature is supplied (for example a gas-only session). Verification step 2 (line 105)
requires no `failed`, but three existing tests that score NF-001 without ECT now fail. Making them pass needs either edits
to those tests (not in `### Files to touch ###`) or a change to absence semantics or tier. Both decide whether a clean
gas-only session still gets a no-fault verdict. That is a domain decision, so I stopped.

Options for Cowork (no recommendation is binding):
1. Keep GATING and authorise adding `ect_c` (for example 90.0) to the three tests' observations; accept that NF-001 needs an ECT reading.
2. Make the ECT exclusion absence-tolerant (fire NF-001 when ECT is absent, block it when ECT >= 120). This needs a schema or shim change, or an exclusion mechanism that tolerates absence.

Soft: base suite count is 739, not 728 (see Assumptions).

Record: `apps/wired/audit_tasks/progress_notes/T-AUD-816.blocker.json` (validator `OK`).

State left: `no_fault.json` restored to BASE with `git restore`. The R1 diff and the new test are archived in
`C:/4DApp/recheck/T-AUD-816/` (`no_fault.json.diff`, `test_t_aud_776_d3_nf001_ect.py`), so the shared branch stays green
for parallel rows. To reproduce: `git apply C:/4DApp/recheck/T-AUD-816/no_fault.json.diff` and copy the test back.

## VERIFICATION GATE

BLOCKED. Step 1 after R1: `NOREPRO D3` (met). Step 2 after R1: `3 failed, 738 passed, 5 skipped` (not met). Step 3: restore done. Step 4 on the final tree: only this row's note, record and result, and the two T-AUD-824 files.
ruff/pyright on the test file: NOT RUN (stopped at the hard finding; file archived out of the clone).

## CODE REVIEW

No code is committed. The archived R1 diff is the single 8-line row the ruling pins; the archived test matches its siblings' style (`_score_rule` on an `_Observation`).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to hand-back | 2026-12-14T23:31:14Z | 2026-12-14T23:33:17Z | 2 | ABSENT |
