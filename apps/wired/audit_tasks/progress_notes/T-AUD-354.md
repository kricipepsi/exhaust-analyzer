# T-AUD-354 progress note

BASE_RUN: 20261210_010739

## Baseline (First action, 2026-12-10T00:07:02Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-354`. BASE = `8b0113d6`.
- P0: `EL-001 longft1 ge 8.0`, `EL-003 hc ge 200.0` (matches).
- Preconditions: `checked`, no MISSING.
- step 1 (comlab registry tests): `997 passed, 5 skipped in 9.64s` (P1 was 986; earlier rows of the night added tests).
- step 2 (apps/wired): `200 passed in 8.52s` (= P2).
- step 5: `CLAIMS OK group=comlab candidates 754 covered claims 808`, `group=gaslab 188/191`, `group=rest 406/447`, `group=vinlab 122/122`.
- step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 117, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 268`.
- v7 base run `20261210_010739`: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-354`, BASE `8b0113d6`, both P0 lines printed as expected.
- (b) Red: see `## Work` (the NEW test run against the base rule file before the rule edit).
- (c) Independent value: `RULINGS.csv` CK0401 says `>= +10 % LTFT (S030 problem onset)`, FIX; R1 says `ge 10.0`. CK0406 says
  `no HC rise for an exhaust air leak: dilution lowers HC (S032)`, DISPUTE; R1 says delete the hc row. They agree.
- (d) No contradiction. R2: no DTC rows change. R3: the EL-003 description claims HC rises from dilution; it changes.
  `test_pre_cat_ltft_evidence` asserts `longft1 >= 8.0`; 10.0 still satisfies it, so it needs no edit.
- (e) Teach-back: set EL-001 `longft1 ge 10.0`, delete EL-003's `hc` row and fix its description in `exhaust_leak.json`,
  repin `test_probe_tip_hc_o2_evidence`, add `test_t_aud_354_fix_values`, then re-key the register (CK0401 CONFIRMED,
  CK0406 retired) and rebuild the facts. The decisive check: the NEW test goes red to green, steps 1/2 have no failures,
  step 5 prints four CLAIMS OK, and step 6 prints OK facts.

## Assumptions worked past
- The `json.dumps(indent=2, ensure_ascii=True)` round trip reproduces the base file byte for byte (checked: `True`).
- R3: the EL-003 description also says "Differentiated from EL-001 by HC elevation". That clause rests on the deleted
  hc row, so it is dropped too (the differentiator left is the absence of mandatory LTFT or DTC evidence).
- CK0406 is the only member of fact F0182 (`FACT_MEMBERS.csv` line 474). Its retirement removes that fact; no re-anchor
  is needed because no ruling stays to keep.

## Work
- R4 red on the base rule file (the new test file, the rule file not yet edited):
  `registry/tests/test_exhaust_leak_rules.py` -> `2 failed, 20 passed`:
  `AssertionError: EL-001 longft1: {'pid': 'longft1', 'operator': 'ge', 'value': 8.0, ...}` (`('ge', 8.0) == ('ge', 10.0)`)
  and the repinned `test_probe_tip_hc_o2_evidence`: `AssertionError: EL-003: hc row present` (`'hc' not in ['hc', 'o2']`).
  The intended reason: the old edge and the old row.
- R1-R3: EL-001 `longft1 ge 8.0` -> `ge 10.0`; EL-003 `hc ge 200.0` row deleted; EL-003 description now says ambient air
  dilutes the sample, so HC, CO and CO2 fall and O2 rises (S032). json round trip; `git diff` shows only these three hunks.
  R2: no DTC row changed.
- After: comlab `998 passed, 5 skipped` (997 + the NEW test). Commit 1 `ef16f1dd`.
- R6 dry run `resync_register.py --register comlab-code --base 8b0113d6`: `moved 8 changed 2 gone 1 claims re-keyed 4`.
  - `CHANGED K2786 exhaust_leak.json:20->20 "value": 10.0` — base line 20 is `"value": 8.0,`: the line I edited.
  - `CHANGED K2814 exhaust_leak.json:97->97 "description": ...` — base line 97 is the EL-003 description: the line I edited
    (K2814 is a NON_DOMAIN candidate with no claim).
  - `GONE K2816 exhaust_leak.json:109` — base line 109 is `"value": 200.0,` of the hc row: a line I deleted.
  Applied with `--apply --drop-gone`: `DROPPED candidates K2816 claims CK0406`.
- CK0401: claims `≥ 10.0`; crosscheck code_value `≥ 10.0`, note appended; RULINGS CONFIRMED, row T-AUD-354, stale-verdict note.
- CK0406: crosscheck and RULINGS rows removed; `retired.csv` line appended.
- The four CSV files are LF (byte count: 0 CRLF), and are kept LF. `claims_comlab.csv`, `crosscheck_comlab.csv` and
  `RULINGS.csv` were rewritten with the `csv` module (round trip checked byte for byte first). `retired.csv` does not round
  trip (its existing lines quote the third field by hand; `csv` would strip those quotes on 6 lines), so the task's literal
  line was appended in append mode and the other lines were not touched.
- The crosscheck `line` column for the moved CK0407-CK0409 still holds the base lines (117/123/125). R6 does not ask for it,
  and 230 crosscheck rows already differ from the claims lines, so it is historic. Not changed.
- `facts.py build`: 2088 -> 2087 facts, 3804 -> 3803 claims, CONFIRMED 117 -> 118 (F0177), CONTRADICTED 2 -> 1 (F0182, the
  CK0406 fact, gone), PARTLY 268 -> 267 (F0177). DESIGN_PARAMETER 508 and OPEN 1193 unchanged. Fact ids after F0182 shift
  down by one (facts.py renumbers; FACT_MEMBERS.csv diff 3331+/3332-, the same shape as T-AUD-340 `0038c187`).
- Commit 2 `5a27f135`.

## VERIFICATION GATE
- step 1: `998 passed, 5 skipped` (base 997 + the NEW test), no failed. case_library.html restored.
- step 2: `200 passed`, no failed.
- step 3: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 (same as base).
- step 4: 21 cases printed, then `compared 314` (base `20261210_010739` vs `20261210_011150`). For each, fault family and
  outcome are the same; the only changed field is `verdict.differential_siblings` (checked by a field diff over all 314):
  EL-001 (0.901) leaves the sibling list in era1_020, era2_003, era2_020, CASE-024, CASE-030, EXT-207; EL-003 (0.70-0.80)
  leaves it in era1_001, CASE-035, CASE-037, EXP-N017, EXP-N023, EXP-N026, EXT-222, EXT-223, MECH-002, MECH-004,
  PDF-4G-02, PDF-HI-002, YAML-PDF_4G_02, case_002, case_017. The next sibling moves up where one exists. Honest delta.
- step 5: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 118, CONTRADICTED 1, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.
- step 7: only this note and the RESULT before the docs commit; empty after it.
- report-only: apps/ui `138 passed` (= baseline).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff against BASE touches exhaust_leak.json (3 hunks: R1 x2, R3), the test file (the named pin repinned and
  the NEW test), and the R6 register files. CLEAN.
- `py_compile` OK; `ruff check` clean; `ruff --select S`: only S101 `assert` (30; 27 on the base file, the same pytest
  pattern); pyright `0 errors, 0 warnings, 0 informations`.
- The NEW test follows the sibling pattern (`test_t_aud_353_fix_values`) and adds a deleted-row check. The repinned test
  still checks the EL-003 o2 row. No mocked or weakened assertion. Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T00:07:02Z | 2026-12-10T00:12:41Z | 5.7 | ABSENT |
