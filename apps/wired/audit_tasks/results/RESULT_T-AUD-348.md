# Result

## Status
completed

## Summary
SF-003 (upstream O2 stuck rich) now gates at `o2_voltage gt 0.9` (was 0.85), and its description says
`Gate: pegged > 0.90 V` (CK0635; S021 0.9 V; = wiki OW0079 > 0.90 V). A NEW test `test_t_aud_348_fix_values` pins
both. It failed on the base and passes now. Four existing pins were updated as Files to touch names them. The register
was re-keyed: 0 moved, 2 changed, 0 gone. CK0635 is CONFIRMED. Facts: CONFIRMED 119 -> 120, PARTLY 267 -> 266
(F0346). The v7 corpus did not move (no v7 case carries `o2_voltage`).

## Files changed
- `labs/comlab/registry/rules/sensor_fault.json` (SF-003 o2_voltage value, description)
- `labs/comlab/registry/tests/test_sensor_fault_rules.py` (NEW `test_t_aud_348_fix_values`)
- `labs/comlab/registry/tests/test_t_aud_105_o2_gate_runtime.py` (boundary `("SF-003", 0.91, 0.90)`)
- `labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py` (stuck-rich case 0.90 -> 0.95 V)
- `apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py` (row `("gt", 0.9, "GATING")`, `test_stuck_rich_texts_say_090`, docstring)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `FACTS.csv` (`retired.csv` and `FACT_MEMBERS.csv` unchanged: no GONE line, no member change)
- `apps/wired/audit_tasks/progress_notes/T-AUD-348.md`, `T-AUD-348.blocker.json` (soft), this RESULT

## Commands executed
First action, Verification steps 1-7 (as written, with `timeout 280`), the base v7 run, the NEW test alone on the
base, `resync_register.py --register comlab-code --base 65fb2480` (dry run, then `--apply --drop-gone`),
`facts/facts.py build`, py_compile / ruff / ruff S / pyright on the four test files, apps/ui pytest.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab `registry tests` | 999 passed, 5 skipped | 1000 passed, 5 skipped |
| 2 apps/wired | 200 passed | 200 passed |
| 3 v7 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 96 / 175 / 10 / 132 / 75 / 5 | 96 / 175 / 10 / 132 / 75 / 5 |
| 4 moved cases | - | none; `compared 314` |
| 5 claims | 4x CLAIMS OK | 4x CLAIMS OK (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 facts | CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267 | CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266 |
| 7 status | empty | empty |
| apps/ui (report-only) | - | 138 passed |

Red gate on the base: `AssertionError: assert [('gt', 0.85)] == [('gt', 0.9)]`. Previous decisive failure absent:
the same test passes in the step 1 run (1000 = 999 + 1, no failed).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on base (above), green in step 1; steps 1 and 2 have no failed |
| 2 | MET | `git diff 65fb2480 -- labs/comlab/registry/rules/sensor_fault.json`: 2 lines, the SF-003 description and `"value": 0.85` -> `0.9` |
| 3 | MET | step 4 printed no case; counts before and after in the table |
| 4 | MET | four `CLAIMS OK`; `OK facts`; CK0635 value, crosscheck and RULINGS updated (CK0638 value too, see Decisions) |
| 5 | MET | step 7 empty after commit 3 |

## Decisions the task did not specify
- CK0638 (soft blocker record): R6 lists CK0635 as the claim on the changed line, but CK0635 is on the description
  line (K3620) and CK0638 on the value line (K3627). CK0638's value `> 0.85` fails the step 5 number check, so its
  claims value and crosscheck code value/note were set to `> 0.90` as well. Its ruling is untouched: CK0638 (no
  duration or no-switching test on the NORMAL_OPERATION gate) stays open, PARTLY in F0346, per Out of scope.
- The JSON value is written `0.9` (what `json.dumps` produces for 0.90); claims use `> 0.90`, which `check_code_claims.norm` matches.
- T-AUD-105's module docstring still says `> 0.85 V` as T-AUD-105 history; not named in Files to touch, left alone.
- The note and RESULT go in a third `docs` commit, as T-AUD-357 did, so step 7 is empty.

## Pre-existing changes preserved
Tree was clean at start. Untracked ignored `v7/runs/` folders (3 new runs) are not tracked.

## Rollback
On `audit-T-AUD-348`: `git revert a6d40fb2 9cba5a1e` (register, then rules). The docs commit holds only the note, blocker and RESULT.

## Remaining risks or uncertainties
- `crosscheck_comlab.csv` still gives `wiki_value > 0.85` for OW0079 on CK0635/CK0638, while the task states the wiki
  is `> 0.90 V` (T-AUD-252). R6 names only the code value, so the wiki column was not changed. The verdict column
  stays `MATCH`.
- CK0638 open: the stuck-rich gate has no duration or no-switching test; no input carries switching.
- The v7 corpus has no `o2_voltage` input, so the delta of 0 says nothing about SF-003 behaviour; the pins in
  T-AUD-105/108/61 cover it.
- pyright: 1 pre-existing error at `test_t_aud_108_o2_dtc_ranking.py:30:9` (same on the base copy).

## git
```
$ git -C repo branch --show-current
audit-T-AUD-348
$ git -C repo log --oneline 65fb2480..HEAD   (before the docs commit, which adds this file)
a6d40fb2 audit(T-AUD-348): re-key register for SF-003 > 0.90 V; CK0635 CONFIRMED
9cba5a1e fix(T-AUD-348): SF-003 stuck-rich o2_voltage gate > 0.90 V (CK0635)
```
The third commit, `docs(T-AUD-348): progress note, soft blocker record, result`, is HEAD on the same branch.
