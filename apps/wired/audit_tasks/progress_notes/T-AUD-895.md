# T-AUD-895 progress note

Row T-AUD-895 (defect T-AUD-676 D4): the wired `number_of_banks` override reaches the bank-2 gate and OBDLab.
Branch `audit-T-AUD-fixes-20261211`, `BASE` = `2ae84331`.

## Baseline (on BASE)

```
$ git status --porcelain   (First action)
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-889.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-889.md
$ git branch --show-current  ->  audit-T-AUD-fixes-20261211
$ git rev-parse --short HEAD ->  2ae84331
Preconditions: checked (no MISSING line)
Verification 1: REPRO D4 override number_of_banks 1 vs 2 changes only ['.user_input_echo_audit.groups[0].fields.override_number_of_banks'] vs a change at its named consumer (composition.py:212 'GASLab DNA view number_of_banks', CHARTER B2)
Verification 2: 316 passed in 75.87s (0:01:15)
Verification 3: the three T-AUD-889 lines above, plus
?? labs/comlab/registry/tests/test_t_aud_672_d13.py
?? labs/dtclab/tests/test_t_aud_675_d3.py
```

All `git status` lines belong to parallel rows (T-AUD-889 and others); none is this row's.

## Readiness

- (a) Starting state matches: branch and BASE as expected, preconditions `checked`, only parallel-row files in
  `git status`. The suite count is 316, not the 313 at authoring (parallel rows committed tests since); I use 316 as
  the base count.
- (b) Red: the decisive NEW test (override 2, OBD input 1, bank-2 trims None) expects `OBD_INPUT_INCOMPLETE` naming
  `shrtft2, longft2`; on BASE the override never reaches `obd_inputs`, so the gate at `composition.py:484` sees 1 and
  the run does not abort. Failure line recorded below after the run.
- (c) Independent expected value: `_obd_required_keys` adds `_OBD_BANK2_KEYS = ("shrtft2", "longft2")` when
  `obd_inputs["number_of_banks"] == 2` (`:101`, `:484`); `_missing` treats `None` as absent (`:330`); so the abort
  message lists `shrtft2, longft2`. The test asserts exactly this.
- (d) One defect, soft (see `## Blocked` and `T-AUD-895.blocker.json`): the probe sends no `obd` key, so no correct
  fix can make Verification step 1 print `NOREPRO D4`. Nothing else prevents the implementation.
- (e) Teach-back: when the technician overrides `number_of_banks` and an OBD dict is sent, the OBD dict carries the
  override, so the bank-2 required-key gate and OBDLab see 2 banks; the `vin_dna` write stays. The decisive check is
  the NEW test: override 2 with OBD input 1 gives `OBD_INPUT_INCOMPLETE` naming `shrtft2` and `longft2`, and it fails
  on BASE.

## Blocked

Soft only; work continues (`stopped: false` in the record).

1. UNSATISFIABLE: Verification step 1 expects `NOREPRO D4` after the fix, but the probe
   (`audit/logic_20261213/probes/T-AUD-676/D4.py`) sends no `obd` key. With `obd_inputs is None`, every OBD reader is
   skipped (`composition.py:238`, `:426`, `:513`), so writing the override into `obd_inputs` changes no output.
   Settled by `grep -n '"obd"' audit/logic_20261213/probes/T-AUD-676/D4.py` (no match, rc=1). The only edit that would
   flip the probe is to build an OBD dict from the override; that turns every gas-only session that carries the
   override (the UI Basic mode sends it whenever a PID $13 box is ticked, `apps/ui/ui_payload.py:1115-1116`) into an
   `OBD_INPUT_INCOMPLETE` abort. I did not do that. Chosen interpretation: implement R1 as written, OBD-present path
   only; the probe stays `REPRO D4`; Cowork can add an OBD dict to the probe.

## Assumptions worked past

- The cited lines moved: the override block is at `composition.py:211-214` (task: near `:217-220`), the gate at `:484`
  (task: near `:490`). The task says "near"; same code.
- The fix copies the OBD dict (`{**obd, "number_of_banks": n}`) and does not mutate the caller's `raw_inputs["obd"]`.
- `# consumer:` comment: GASLab has no reader of `number_of_banks` beyond the `GasLabDnaView` field
  (`grep -rn number_of_banks labs/gaslab/gaslab` gives `dna_view.py:30` only). The comment on the kept `vin_dna`
  write says so; the new comment names the real readers: `_obd_required_keys` and OBDLab `PIDIngestionValidator`
  (`pid_ingestion_validator.py:96`, `:306`).
- Verification step 2 has `timeout 600`, above the 5-minute command limit; the suite runs in about 76 s, so I keep the
  task's command.

## Red gate (on BASE code, NEW test file only)

```
$ (cd apps/wired && pytest -q tests/test_t_aud_676_d4.py)
E       AssertionError: assert 'MW-006' == 'OBD_INPUT_INCOMPLETE'
1 failed, 2 passed in 2.05s
```

The decisive case fails for the R1 reason: on BASE the override does not reach `obd_inputs`, so the gate sees 1 bank
and the run goes on to a normal verdict (`MW-006`). The two guards pass on BASE, as allowed. The R2 mutant (revert
R1) is the BASE code, so this run is the mutant run.

## VERIFICATION GATE

| # | command | result |
|---|---|---|
| V1 | probe `T-AUD-676/D4.py` | `REPRO D4 ...` (unchanged; soft UNSATISFIABLE finding, see `## Blocked`) |
| V2 | `apps/wired` pytest | `319 passed in 70.92s` = 316 base + 3 NEW; no failed, no error |
| V3 | `git status --porcelain` | after commit 1: no line for `composition.py` or the NEW test; other lines are parallel rows (T-AUD-893, T-AUD-900) |
| extra | probe input plus the `OBD` fixture, override 1 vs 2 | 1: `Enter: pid_wideband_equivalence_ratio`; 2: `Enter: pid_wideband_equivalence_ratio, shrtft2, longft2` (the override now reaches the gate) |
| G1 | `py_compile`, `ruff check` on both files | compiled; `All checks passed!` |
| G1 | `ruff check --select S` | `composition.py`: `All checks passed!`; NEW test: 6 x S101 `assert` (pytest idiom; `test_t_aud_260_bank_override.py` gives 9 of the same) |
| G2 | pyright on both files | 7 errors, all in `composition.py`, the same 7 as BASE (`git show 2ae84331:...` copy under `C:/4DApp/recheck/T-AUD-895/`), lines shifted +4; 0 in the NEW test |
| G3 | deployed-layout import | `import ok` |
| G7 | `audit/tools/isolation.py` | `violations: 0` |
| G5 | `audit/tools/baseline.sh` | NOT RUN: the task's Verification does not name it; the change is inside `apps/wired`, whose whole suite ran (V2) |

Verdict: CLEAN-WITH-FINDINGS (V1 stays red for the recorded spec defect, not for a code fault).

## CODE REVIEW

- Scope: one hunk in `composition.py:211-218` and one NEW test file. No re-pin was needed (R3 not used).
- Contracts: the new `obd_inputs` write carries a `# consumer:` comment that names its readers
  (`_obd_required_keys` `:488`, OBDLab `PIDIngestionValidator` `pid_ingestion_validator.py:96`, `:306`). The kept
  `vin_dna` write's comment no longer claims a GASLab consumer (only `dna_view.py:30` names the field).
- Provenance: no new number. `(1, 2)` is the existing guard.
- Boundaries: no new import. The caller's `raw_inputs["obd"]` is not mutated (guard test 3).
- Behaviour on the UI path: the UI sets `obd["number_of_banks"]` and `overrides["number_of_banks"]` from one widget
  (`ui_payload.py:1116`, `:1173`), so the override writes the same value; no UI verdict changes.
- Echo: `_build_echo_audit(raw_inputs)` runs before the override, so the echo is unchanged.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T23:14:35Z | 2026-12-15T23:20:58Z | 6.4 | ABSENT |
