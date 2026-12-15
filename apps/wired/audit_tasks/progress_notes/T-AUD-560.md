# T-AUD-560 progress note — GASLab GDI_INTAKE_VALVE_CARBON runs rich (O2, λ)

Task: `repo/apps/wired/audit_tasks/T-AUD-560_gaslab_gdi_carbon_rich_560(2).md` · plan: NONE.

BASE_RUN: 20261212_003912

## Baseline (First action and Preconditions)

- `git status --porcelain`: no line. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `58c4f52b`.
- `HC_FACTOR` line 25: `HC_FACTOR: float = 0.0006` (PT; T-AUD-553 landed).
- P0 on ontology line 328, P1 on line 330 (`grep -nF`, exact).
- T-AUD-559 landed: `git log --oneline -40` shows `a48b7565 audit: T-AUD-559 accept`.
- Preconditions loop: `checked`, no `MISSING` line.
- Step 1 gaslab: `293 passed, 3 skipped, 4 deselected`. Step 2 comlab: `1057 passed, 5 skipped` (case_library.html
  restored). Step 3 wired: `212 passed`.
- Step 6: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 445, CONTRADICTED 7, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`.
- Base v7 run `20261212_003912`: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67,
  demotion_note_contains 5.

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, HEAD `58c4f52b`, PT 0.0006, P0
  line 328, P1 line 330 (First action command).
- (b) The NEW test asserts `signature["o2"] == {"min": 0.0, "max": 0.5}`; on the base `load_ontology()` gives
  `{'min': 2.0, 'max': 22.0}` (one-liner `load_ontology(...)['faults']['GDI_INTAKE_VALVE_CARBON']['signature']['o2']`),
  so it must fail on that assert. The observed failing line is recorded below after the red run.
- (c) Independent derivation: R1 gives o2 0.0-0.5 and λ 0.85-1.0. The VACUUM_REGULATOR_DIAPHRAGM_RUPTURE λ box is
  0.5-0.85 (ontology line 345), so the new GDI λ floor meets it only at 0.85. Expected test value `{"min": 0.0, "max": 0.5}`
  equals R1 P0 text. Cowork rehearsal of R1 alone: `289 passed, 3 skipped, 4 deselected` on the T-AUD-553 patch (base is
  now 293 with later pin tests; expect 294 passed after the NEW test).
- (d) No contradiction blocks the work.
- (e) Teach-back: the GDI_INTAKE_VALVE_CARBON box changes only its o2 and λ lines to the R1 rich values, pinned by a NEW
  test, and the gaslab wiki register re-keys W1585/W1587 to the new values. The decisive checks are the NEW test (red on
  base, green after), steps 1-3 green, the dry-run resync printing CHANGED only for lines 328/330, and steps 6-7 OK.

### Assumptions worked past

- A1. `facts.py build` rewrote FACTS.csv and FACT_MEMBERS.csv byte-identical (no `git status` line): fact statuses come from `RULINGS.csv` (F2005 `ruled T-AUD-544 (RULINGS.csv W1585)`), which is Cowork's. So no status count changed, and commit 2 holds only candidates.csv and claims.csv.
- A2. The W1585 `note` field still reads "this 2.0 % floor excludes it". R5 allows only the `value` fields to change, so it stays; Cowork re-rules W1585 and may refresh the note.

## Work log

- NEW test red on base: `E       AssertionError: assert {'min': 2.0, 'max': 22.0} == {'min': 0.0, 'max': 0.5}`
  (`pytest -q tests/unit/test_ontology.py -k t_aud_560` → `1 failed, 18 deselected`).
- R1 edit (byte replace of P0/P1, LF file). Commit 1 `62df6847`.
- Dry-run resync: `CHANGED C1407 ...:328->328`, `CHANGED C1409 ...:330->330`,
  `RESYNC wiki base=58c4f52b moved 0 changed 2 gone 0 claims re-keyed 2 crosscheck rows 0 (dry run)`. No GONE, no line
  outside R1. `--apply` printed the same with no `(dry run)`; it changed candidates.csv only (C1407/C1409 hash + text).
- claims.csv via Python `csv` (LF kept, round-trip byte-identical asserted): field diff = `W1585 value 2.0 – 22.0 -> 0.0 – 0.5`,
  `W1587 value 1.0 – 2.5 -> 0.85 – 1.0`, nothing else.
- `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`; files unchanged. Commit 2 `17ce1919`.

## VERIFICATION GATE

| step | output | expected | verdict |
|---|---|---|---|
| 1 gaslab | `294 passed, 3 skipped, 4 deselected` (base 293) | passed, no failed | PASS |
| 2 comlab | `1057 passed, 5 skipped`; case_library.html restored | passed, no failed | PASS |
| 3 wired | `212 passed` | passed, no failed | PASS |
| 4 v7 | fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5 (identical to base) | counts block | PASS |
| 5 delta | no case line; `compared 314` (`20261212_003912` vs `20261212_004248`) | moved cases, then `compared 314` | PASS |
| 6 claims | four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) | four CLAIMS OK | PASS |
| 7 facts | `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 445, CONTRADICTED 7, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698` | OK facts | PASS |
| 8 status | only `?? apps/wired/audit_tasks/progress_notes/T-AUD-560.md` before commit 3 | this row's files only | PASS |

Previous decisive failure absent: the NEW test failed on base with `{'min': 2.0, 'max': 22.0}` and passes now (step 1
went 293 → 294 passed, 0 failed). `git diff 58c4f52b -- labs/gaslab/gaslab/data` shows only the two R1 lines.

## CODE REVIEW

- Scope: 4 files changed vs BASE (ontology 2 lines, test +6, candidates.csv 2 rows, claims.csv 2 values) plus this
  note and the RESULT. All in `### Files to touch ###`. hc/co/co2/nox, `clears_at_2500_rpm` and the edge untouched.
- Contracts: no new field; the test reads an existing key.
- Provenance: both new box lines carry a T-AUD-560 citation (W1585; MOTOR 2018) as R1 dictates verbatim.
- Tests: `py -m ruff check labs/gaslab/tests/unit/test_ontology.py` → `All checks passed!`. No network. No other test edited.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → verification done | 2026-12-11T23:38:15Z | 2026-12-11T23:43:18Z | 5.05 (303 s, `date -d` arithmetic) | ABSENT |

Note: the host clock (`date -u`) reads 2026-12-11 UTC while the v7 run folders are stamped 20261212_00xx local time.
