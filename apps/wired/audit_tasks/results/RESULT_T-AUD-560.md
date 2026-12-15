# Result

## Status
completed

## Summary
GDI_INTAKE_VALVE_CARBON now holds the R1 rich box: o2 0.0–0.5 %, λ 0.85–1.0 (ontology lines 328/330, R1 text
verbatim). NEW `test_t_aud_560_gdi_carbon_rich` pins o2; it failed on BASE `58c4f52b` and passes now. The v7 corpus
did not move (0 cases changed of 314; per-dimension counts identical). The gaslab wiki register re-keyed C1407/C1409
and W1585/W1587 values; claims and facts checks print OK. No fact status count changed.

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml` — R1 o2 and lambda lines (commit 1).
- `repo/labs/gaslab/tests/unit/test_ontology.py` — NEW test (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/candidates.csv` — C1407/C1409 hash and text, by `resync_register.py --apply` (commit 2).
- `repo/labs/gaslab/audit_tasks/wikiaudit/claims.csv` — W1585 `value` `0.0 – 0.5`, W1587 `value` `0.85 – 1.0` (commit 2).
- `FACTS.csv`, `FACT_MEMBERS.csv` — rebuilt by `facts.py build`, byte-identical, so not in any commit.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-560.md`, this RESULT (commit 3).

## Commands executed
- First action, Preconditions, Verification steps 1-3, 6, 7 and the base v7 run (`BASE_RUN: 20261212_003912`).
- `pytest -q tests/unit/test_ontology.py -k t_aud_560` on base → `1 failed`.
- Byte replace of P0/P1 (Python, LF kept).
- `resync_register.py --register wiki --base 58c4f52b` (dry run), then with `--apply`.
- Python `csv` edit of claims.csv with a round-trip and field-by-field check.
- `facts/facts.py build`; Verification steps 1-8 after the edit; `py -m ruff check` on the test file.

## Validation evidence
- NEW test red on base: `E       AssertionError: assert {'min': 2.0, 'max': 22.0} == {'min': 0.0, 'max': 0.5}`.
- Step 1: `294 passed, 3 skipped, 4 deselected` (base `293 passed, 3 skipped, 4 deselected`). Step 2: `1057 passed, 5 skipped`
  (base same). Step 3: `212 passed` (base same).
- Step 4 before → after: fault_family 86 → 86, fault_code 149 → 149, state 7 → 7, confidence 111 → 111,
  perception_gap 67 → 67, demotion_note_contains 5 → 5.
- Step 5 (`20261212_003912` vs `20261212_004248`): no case line printed; `compared 314`.
- Dry run: `CHANGED C1407 gaslab/data/gas_lab_ontology.yaml:328->328 ...`, `CHANGED C1409 ...:330->330 ...`,
  `RESYNC wiki base=58c4f52b moved 0 changed 2 gone 0 claims re-keyed 2 crosscheck rows 0 (dry run)`.
- claims.csv field diff: `W1585 value 2.0 – 22.0 -> 0.0 – 0.5`, `W1587 value 1.0 – 2.5 -> 0.85 – 1.0`, nothing else.
- Step 6: `CLAIMS OK group=comlab candidates 745 covered claims 795`, `group=gaslab 188/191`, `group=rest 406/447`,
  `group=vinlab 135/135`.
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 445, CONTRADICTED 7, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698` — identical to base; no status count changed.
- Step 8: only this row's note (and later this RESULT) untracked before commit 3; nothing else.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | NEW test `1 failed` on base (line above), passes after; steps 1-3 `passed`, no `failed` |
| 2 | MET | `git diff 58c4f52b -- labs/gaslab/gaslab/data` shows only lines 328 and 330 |
| 3 | MET | step 5 printed no case (0 moved, `compared 314`); counts before/after listed above |
| 4 | MET | four `CLAIMS OK` lines; `OK facts: ...` |

## Decisions the task did not specify
- FACTS.csv and FACT_MEMBERS.csv came out byte-identical after `facts.py build`, so commit 2 holds only candidates.csv
  and claims.csv. Fact statuses come from `RULINGS.csv` (F2005 note `ruled T-AUD-544 (RULINGS.csv W1585)`), so F2005
  stays CONTRADICTED until Cowork re-rules it.
- The W1585 `note` field still says "this 2.0 % floor excludes it". R5 lets only `value` change, so I left it.
- Test comment cites `W1585: MOTOR 2018; SAE 1999-01-1498 (T-AUD-544)` in the form of the T-AUD-506 pin.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
On the task branch: `git -C repo revert <commit 3> 17ce1919 62df6847` (or `git restore --source 58c4f52b <paths>`). No push was made.

## Remaining risks or uncertainties
- W1585 stays CONTRADICTED in FACTS and its `note` text is stale until Cowork records the post-fix ruling in RULINGS.csv.
- λ boxes of GDI (0.85–1.0) and VACUUM_REGULATOR_DIAPHRAGM_RUPTURE (0.5–0.85) share the point 0.85, as R1 states.
- v7 runs folders `20261212_003912`, `20261212_004057`, `20261212_004248` are untracked run output (ignored by git).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 58c4f52b..HEAD   (before commit 3)
17ce1919 audit(T-AUD-560): re-key gaslab wiki register C1407/C1409; W1585 0.0 – 0.5, W1587 0.85 – 1.0 (facts rebuilt, unchanged)
62df6847 fix(T-AUD-560): GDI_INTAKE_VALVE_CARBON O2 0.0-0.5 and lambda 0.85-1.0 (rich, W1585); pin test
```
Commit 3 adds this RESULT and the progress note on the same branch.
