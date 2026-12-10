# T-AUD-369 progress note: GASLab NORMAL_OPERATION band

BASE_RUN: 20261210_022811

## Baseline (First action, 2026-12-10)

- `git status --porcelain`: empty. Branch `audit-T-AUD-369`. `BASE` = `b42e7ae1`.
- P0 lines (`sed -n '93,102p' labs/gaslab/gaslab/data/gas_lab_ontology.yaml | grep -E '^ +(co|lambda):'`):
  `co:  { min: 0.1, max: 0.3 }` and `lambda: { min: 0.995, max: 1.005 }`.
- Preconditions loop: `checked`, no `MISSING` line.
- Step 1 (labs/gaslab): `280 passed, 2 skipped, 4 deselected` (= P1).
- Step 2 (comlab registry tests): `1001 passed, 5 skipped` (= P2); `case_library.html` restored.
- Step 3 (apps/wired): `200 passed` (= P3).
- Step 6: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 7: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 120,
  DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- v7 base run `20261210_022811` (rc 0). PER-DIMENSION FAILURE COUNTS: fault_family 96, fault_code 175, state 10,
  confidence 132, perception_gap 75, demotion_note_contains 5.
- T-AUD-367 Q3 (`/tmp/scan367.py`, from `apps/wired`, text identical to the survey § Q3): `cases 314 reached
  _build_observation 302 raised 3`; TIMING_RETARDED 65 (= P4).

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-369`, P0 lines and P1-P4 all reproduced (above).
- (b) The NEW test asserts the R1 boxes; on the base it must fail on the `co` assert (`min` 0.1, expected 0.0). Run
  recorded below before the ontology edit.
- (c) Independent expected values: R1 gives co `{min: 0.0, max: 0.3}` and lambda `{min: 0.97, max: 1.03}`; the source
  for λ is S009 line 232 ("between 0.97 and 1.03"). The test compares the raw YAML dicts to exactly these.
- (d) No contradiction. R1-R6 decide every choice. The one pin R3 names
  (`test_fault_winner_still_reports_a_fault`) gets its own rich gas vector.
- (e) Teach-back: widen two NORMAL_OPERATION bounds (CO min 0.1 → 0.0, λ 0.995-1.005 → 0.97-1.03), pin them with a
  NEW ontology test, and measure the v7 corpus delta case by case. The decisive checks are the NEW test red→green,
  steps 1-3 green, and the re-keyed register giving four `CLAIMS OK` and `OK facts`.

## Assumptions worked past

- The T-AUD-367 Q3 command is the throwaway `/tmp/scan367.py` (outside the clone). Its text equals the survey § Q3
  block plus the survey's Probe A imports, so I re-ran that file as is.
- Step 5 as written raises `AttributeError` on rows with `verdict: null` (case_011, case_020, case_021). I ran it with
  `(r.get('verdict') or {})` in place of `r['verdict']` and nothing else changed. Soft finding, recorded in
  `T-AUD-369.blocker.json` (validator `OK`).

## Red gate

Before the ontology edit, `pytest -q tests/unit/test_ontology.py -k t_aud_369` (from `labs/gaslab`) gave `1 failed`. The failing line was
`assert signature["co"] == {"min": 0.0, "max": 0.3}`, and pytest printed `AssertionError: assert {'min': 0.1, 'max': 0.3} == {'min': 0.0, 'max': 0.3}`.
This is the intended reason.

## VERIFICATION GATE

- Step 1: `281 passed, 2 skipped, 4 deselected` (P1 + 1 NEW). No `failed`.
- Step 2: `1001 passed, 5 skipped` (= P2); `case_library.html` restored.
- Step 3: `200 passed` (= P3). The R3 pin passes with its own rich gas vector.
- Step 4 (run `20261210_023058`): fault_family 96 → 94, fault_code 175 → 175, state 10 → 10, confidence 132 → 131,
  perception_gap 75 → 75, demotion_note_contains 5 → 5.
- Step 5 (None-safe form): 5 cases moved family, and no outcome changed:
  `CASE-043 ecu_fault -> no_fault FAIL -> FAIL`, `CSV-025 rich_mixture -> sensor_fault FAIL -> FAIL`,
  `CSV-121 exhaust_leak -> vacuum_leak FAIL -> FAIL`, `TC-046 rich_mixture -> sensor_fault FAIL -> FAIL`,
  `case_004 ecu_fault -> catalyst_failure FAIL -> FAIL`, `compared 314 after 314`.
- TIMING_RETARDED after (`/tmp/scan367.py`): 12 (was 65 = P4). Cases: era2_017 era3_002 CASE-012 CASE-013 CASE-025
  CASE-034 EXT-207 EXT-213 YAML-PDF_4G_05 case_027 case_028 case_046.
- R5 dry run: `CHANGED C1255 …:98->98`, `CHANGED C1259 …:102->102`, `moved 0 changed 2 gone 0 claims re-keyed 2`.
  No GONE line, so R6 does not apply. `--apply` printed the same lines.
- facts build: `OK facts: 2087 facts, 3803 claims; … CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
  No status count changed. `FACTS.csv` and `FACT_MEMBERS.csv` are byte-identical after the rebuild.
- Step 6: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 7: `OK facts: 2087 facts, 3803 claims; …` (as above).
- Step 8: run after commit 3 (see the RESULT).
- Lint on the touched .py files: `py_compile` OK; `ruff check`: `All checks passed!`; `ruff --select S`: 35 findings.
  On the base it was 33, and the +2 are S101 on the two NEW asserts, the same pattern as every test in the file.
  pyright: `0 errors, 0 warnings, 0 informations`.

## CODE REVIEW

- Scope: `git diff b42e7ae1 -- labs/gaslab/gaslab` shows only the two R1 lines. The other NORMAL_OPERATION keys,
  every other box and `rule_engine.py` are untouched (R2).
- The pin test keeps its three asserts. Only its input changed, to the R3 vector. The module `GAS` and
  `test_no_fault_winner_is_reported_healthy` are unchanged.
- Provenance: the NEW asserts cite CK0535 and S009 line 232. The ontology comments carry `; T-AUD-369`.
- Register: claims.csv changes only the `value` field of W1477 and W1481. LF line ending kept. A csv round-trip was
  byte-identical before the write.
- Verdict: CLEAN, with one soft finding against the step-5 command (Cowork-owned).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline, edit, verify, register | 2026-12-10T01:27:23Z | 2026-12-10T01:32:54Z | 5.5 | ABSENT |
