# T-AUD-341 progress note (ecu_fault.json FIX: EF-003 frozen-trim band)

BASE_RUN: 20261209_234831

## Baseline (First action, 2026-12-09T22:47:53Z)
- `git status --porcelain`: no line. Branch `audit-T-AUD-341`. BASE = `3a2623b1` (3a2623b1d8d6ae837a08c383f2d2a459dbd2389d).
- P0 holds: `EF-003 longft1 in_range (-5.0, 5.0)`, `EF-003 shrtft1 in_range (-5.0, 5.0)`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (comlab `registry tests`): `987 passed, 5 skipped` (P1 was 986; an earlier row added a test). This run is the baseline.
- Step 2 (`apps/wired`): `200 passed` (= P2).
- Step 5: `CLAIMS OK` for comlab (754/808), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 94, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 291`.
- v7 base run `20261209_234831`: fault_family 91, fault_code 172, state 7, confidence 134, perception_gap 75, demotion_note_contains 5.
- The rule file round-trips byte for byte through `json.dumps(d, indent=2, ensure_ascii=True)` (checked: `True`).

## Readiness
(a) Starting state matches: clean tree, branch `audit-T-AUD-341`, HEAD 3a2623b1, the P0 lines print as pinned.
(b) The NEW test `test_t_aud_341_fix_values` asserts EF-003 longft1/shrtft1 are `in_range -1.0..1.0`; on the base it must fail on the longft1 assert, because the base holds -5.0..5.0 (failing line recorded below after the run).
(c) Independently derived: a frozen trim sits at the ECU default 0 %; healthy STFT is -5..+5 % (S037) and healthy LTFT goes to 5-8 % (S030), so a ±1 % band holds the frozen state and excludes most healthy movement. Expected after edit: `[("in_range", -1.0, 1.0)]` for each pid; the test asserts exactly this.
(d) No contradiction. R2: no DTC row changes. R3: EF-003's description says "frozen at or near zero" and states no ±5 % band, so R3 makes no edit. R1 deletes no row, so the "deleted row is gone" part of R4 has no population.
(e) Teach-back: change EF-003's longft1 and shrtft1 bands from ±5.0 to ±1.0 in `ecu_fault.json` and pin them with a NEW test that fails on the base. Then re-key the register so that CK0389-CK0392 carry the new value and are CONFIRMED, and steps 5 and 6 print OK.

## Assumptions worked past
- P1 says 986 passed; my base run is 987 passed. Per the task, my own base run is the baseline.

## Red gate (R4)
On the base rule file, `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q registry/tests/test_ecu_fault_rules.py`:
`1 failed, 30 passed`; the failing line is `E  assert [('in_range', -5.0, 5.0)] == [('in_range', -1.0, 1.0)]` (`AssertionError: longft1`). The intended reason. After the R1 edit: `31 passed`.

## Work
- R1: EF-003 longft1 and shrtft1 `range_low/range_high` -5.0/5.0 -> -1.0/1.0, written with `json.dumps(d, indent=2, ensure_ascii=True)`, no trailing newline. `git diff` shows only the four value lines (145, 146, 154, 155).
- R2: no DTC row changed. R3: no edit; the description states no ±5 % band ("frozen at or near zero").
- Commit 1 `3ce8bbcd` (rule + NEW test).
- R6 dry run from BASE 3a2623b1: `moved 0 changed 4 gone 0 claims re-keyed 4`. CHANGED K2718/K2719/K2722/K2723 at 145/146/154/155; `git show 3a2623b1:<file> | sed -n '<n>p'` gives `"range_low": -5.0,` / `"range_high": 5.0,` on each: every CHANGED line is a line I edited; no GONE line. Then `--apply --drop-gone`: same counts.
- claims_comlab.csv value, crosscheck_comlab.csv code_value + note suffix, RULINGS.csv CONFIRMED rows for CK0389-CK0392, with the `csv` module (each file round-trips byte for byte before the edit; LF kept). Sources: S030 for CK0389/CK0390, S037 for CK0391/CK0392.
- `facts.py build`: CONFIRMED 94 -> 98, PARTLY 291 -> 287; other counts unchanged. FACTS.csv F0166-F0169 now CONFIRMED, ruled T-AUD-341. FACT_MEMBERS.csv and retired.csv unchanged (no claim retired).
- Commit 2 `8e36605c` (register).

## Corpus delta (R5)
Per-dimension counts unchanged, base `20261209_234831` -> after `20261209_235216`: fault_family 91, fault_code 172, state 7, confidence 134, perception_gap 75, demotion_note_contains 5.
Step 4 prints 17 cases; in each, only `verdict.differential_siblings` changed: EF-003 left the sibling list (the band no longer admits the case's trims). No winner, fault_code, outcome or dimension moved. Cases: era2_006, CSV-113, CSV-114, CSV-117, CSV-118, EXP-N006, EXP-N023, EXP-N026, EXT-211, EXT-212, EXT-223, MECH-001, MECH-004, MECH-005, case_004, case_027 (winner EF-004 unchanged), case_044.

## VERIFICATION GATE
1. `988 passed, 5 skipped` (base 987 + the NEW test; no failure).
2. `200 passed` (= base; no failure).
3. Counts block as above, identical to the base.
4. 17 lines (listed above), then `compared 314`.
5. Four `CLAIMS OK` lines: comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
6. `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 98, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 287`.
7. Before the docs commit: only this note untracked; after it, nothing (pasted in the RESULT).
Report-only: `apps/ui` `138 passed` (= baseline 138).
Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff touches only the R1 lines, the NEW test (appended), and the R6 register files; no other test pin changed.
- `py -m ruff check` on the test file: `All checks passed!`. `ruff --select S`: 37 S101 (pytest `assert`), one per assert in the file, the existing pattern of every registry test; not a defect.
- `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations`.
- Provenance: the new literals carry their sources in the test docstring and the register notes (S030, S037); the rule row keeps its `wiki_ref` `OBD_VOCABULARY §10.3`.
- Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| single session (First action to finish line) | 2026-12-09T22:47:53Z | 2026-12-09T22:53:17Z | 5 | ABSENT (no context meter in this session) |

Expected 30 min; stop rule 50 min; not reached.
