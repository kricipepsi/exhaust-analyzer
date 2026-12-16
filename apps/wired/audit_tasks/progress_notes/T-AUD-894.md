# T-AUD-894 progress note

Row T-AUD-894, defect T-AUD-676 D3 (`audit/logic_20261213/triage/S5.md:29`). Branch `audit-T-AUD-fixes-20261211`.
BASE = `4b135685`.

## Baseline (on BASE)

- First action: branch `audit-T-AUD-fixes-20261211`, HEAD `4b135685`. `git status --porcelain` lines are all parallel
  rows: `?? apps/ui/tests/test_t_aud_671_d14.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-887.md`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-905.md`, `?? apps/wired/audit_tasks/results/RESULT_T-AUD-905.md`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1: `REPRO D3 _derive_horizon calls=0 over 3 VIN paths vs a reachable branch (composition.py:192 guards a key every vin_dna producer sets)`
- Step 2: `313 passed in 70.39s (0:01:10)`
- Step 3: parallel-row lines only (` M apps/ui/tests/test_t_aud_10d_result_panels.py`, ` M apps/ui/ui_payload.py`,
  ` M labs/comlab/comlab/analytics/delta_engine.py`, ` M labs/comlab/comlab/schemas/vocabulary.py`, and untracked
  files of rows 671/887/897/774). None is this row's file.

## Producers of `vin_dna` in `_diagnose` (R1 guard decision)

1. `decode_vin(vin).to_json_payload()` (`composition.py:189`): `VinDNA.to_json_payload` is `asdict(self)`
   (`labs/vinlab/vinlab/models.py:245-252`); `resolved_horizon` is a dataclass field with a default
   (`models.py:214`), so `asdict` always emits it.
2. `build_vehicle_dna(vin, triage).to_json_payload()["vin_dna"]` (`composition.py:192-194`):
   `VehicleDNA.to_json_payload` emits `self.vin_dna.to_json_payload()` (`labs/dnalab/dnalab/models.py:74`), same as 1.
3. `_build_fallback_vin_dna(vin)` (`composition.py:869`): sets the key itself.

No producer can omit the key, so the guard at `composition.py:200-204` goes (R1). The twin guard in
`apps/wired/fl_tasks/capture_upstream_evidence.py:120` is outside `### Files to touch ###`; left alone.

## Readiness

- (a) Starting state matches: branch and clean scope as above, BASE `4b135685`, probe REPRO, 313 passed.
- (b) New test fails for the intended reason on BASE: `AssertionError: assert [] == ['EURO_6']` (decisive: no
  `_derive_horizon` call) and `assert 'HORIZON_MODERN' == 'SENTINEL_HORIZON'` (literal used, not the derived value);
  PIN case passes (`2 failed, 1 passed`).
- (c) Independent expected value: fallback euro is `"EURO_6"`; `_derive_horizon("EURO_6")` falls to the final
  `return "HORIZON_MODERN"` (`composition.py:900`), so the diagnose horizon stays `HORIZON_MODERN` and
  `test_t_aud_1a_inputs.py::test_r2_undecodable_vin_keeps_fallback` stays green.
- (d) No contradiction: R1 names the edit and the guard condition; the condition holds (all producers set the key).
- (e) Teach-back: the fallback VIN DNA sets `resolved_horizon` by calling `_derive_horizon` on its own `"EURO_6"`, and
  the dead guard goes. The decisive check is the bad-VIN test that patches `_derive_horizon` and sees one call with
  `EURO_6`, plus the probe printing `NOREPRO D3`.

## Assumptions worked past

- The fallback euro value is held in a local `euro = "EURO_6"` so the dict's two keys share one source; no new
  domain number.

## Red gate (new test on BASE)

`cd apps/wired && pytest -q tests/test_t_aud_676_d3.py` before the R1 edit: `2 failed, 1 passed`.
Decisive failure line: `AssertionError: assert [] == ['EURO_6']` (`test_bad_vin_horizon_comes_from_derive_horizon`).

## Mutant

After commit `3b27e493`: `git show 4b135685:apps/wired/wired/composition.py > apps/wired/wired/composition.py`, then ran
the new file: `FAILED ...::test_bad_vin_horizon_comes_from_derive_horizon`,
`FAILED ...::test_fallback_dict_takes_horizon_from_derive_horizon`, `2 failed, 1 passed`. Then
`git restore apps/wired/wired/composition.py`; `git diff --stat` on it is empty.

## VERIFICATION GATE

| step | command | after-state |
|---|---|---|
| 1 | probe `T-AUD-676/D3.py` | `NOREPRO D3 _derive_horizon called 1 times` (base: `REPRO D3 ... calls=0`) |
| 2 | `cd apps/wired && pytest -p no:cacheprovider -q` | `316 passed in 76.10s` (base 313 + 3 NEW; no failed, no error; no R3 re-pin) |
| 3 | `git status --porcelain` | no line for this row's code or test file after commit 1. Other lines are parallel rows (T-AUD-889 note, blocker and RESULT; `labs/comlab/tests/test_t_aud_774_d6.py`) and this note and RESULT before commit 2 |
| task-end 1 | `py_compile`, `ruff check` on both files | compile ok; `All checks passed!` |
| task-end 1 | `ruff check --select S` | `composition.py`: `All checks passed!`. Test file: 5 × S101 (`assert` in pytest). Existing tests trip the same rule (`test_t_aud_1a_inputs.py`: `Found 21 errors`). Repo convention, not a defect. |
| task-end 2 | `pyright --pythonpath ...` | 7 errors, all in `composition.py`, the same as on BASE (BASE copy `C:/4DApp/recheck/T-AUD-894/wired/composition.py`: same 7 messages, line numbers +6). 0 in the test file. None on a changed line. |
| task-end 3 | deployed-layout import | `import-ok` |
| task-end 5, 7 | `baseline.sh`, `isolation.py` | NOT RUN: not in this task's `### Verification ###`; the edit changes no lab code or import. |
| task-end 8 | anti-orphan | no new name. `_derive_horizon` is now read by `_build_fallback_vin_dna`. |

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright errors and the S101 test convention, both cited above).

## CODE REVIEW

- Scope: commit `3b27e493` touches `apps/wired/wired/composition.py` (guard removed at old `:200-204`; fallback gets
  `euro = "EURO_6"` and `_derive_horizon(euro)`) and the NEW test file. No drive-by change.
- Contracts: no new field. The fallback dict keys are unchanged. The value is unchanged (`HORIZON_MODERN`).
- Provenance: no new number. `"EURO_6"` was already the literal in the dict.
- Boundaries: no new import.
- Tests: no network. `monkeypatch` restores `_derive_horizon`.
- Finding (out of scope, not acted on): `apps/wired/fl_tasks/capture_upstream_evidence.py:120-124` has a twin of the
  removed guard. That file is not in `### Files to touch ###`.
- Note: the mutant step set the tracked `composition.py` to BASE content for one pytest run (about 3 s), then
  `git restore`. A parallel row that read the file in that window saw BASE content.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-15T23:05:29Z | 2026-12-15T23:11:06Z | 5 | ABSENT |
