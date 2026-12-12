# Result

## Status
completed

## Summary
GASLab no longer treats undiluted lean exhaust (CO + CO2 + O2 up to about 17.2 %) as an air leak or an invalid
sample. Plan option A with correction C2:
- The VALID ceiling moved from 16.0 to 17.5 in the ontology, in `GAS_VOCABULARY` §10.6 and in `triangle_gate`.
- The leak helper now also needs CO + CO2 < 15 (Bridge TSN 17, W1438).
- The fuel-trim leak/sampling split runs only above 17.5.
- When the leak chemistry matches inside the VALID band and a trim is given, the sample warns as `EXTERNAL_O2_SUSPECT`.

Two NEW tests were added. The decisive one was red on BASE. The v7 corpus delta is 0 of 314 cases. The registers are
re-keyed.

Branch and log (commit 3, which holds this file, is on top; `git log` shows its sha):
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2b674c46..HEAD   (before commit 3)
51803436 audit(T-AUD-555): re-key wiki and gaslab-code registers; W1438/W1326/W1327/GK0135/GK0194 values; facts rebuilt
2e51bfa5 fix(T-AUD-555): gaslab triangle VALID ceiling 17.5; leak helper keys on CO+CO2 < 15, trim split above 17.5, warn inside VALID
```
BASE = 2b674c46. This is the short sha the First action printed at redispatch. The plan used 59f463f5; the commits
between the two touch no gaslab code or test file.

## Files changed
Commit 1 (2e51bfa5):
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`
- `labs/gaslab/docs/GAS_VOCABULARY.md`
- `labs/gaslab/gaslab/validity_gates.py`
- `labs/gaslab/gaslab/rule_engine.py` (`_is_external_o2_suspect_leak`, the split in `_definitive_match`, `classify`)
- tests: `test_ontology.py`, `test_rule_engine.py`, `test_validity_gates.py` (NEW tests),
  `test_t_gasa_2_collision_validity.py`, `test_t_p8_7_hc_discriminator.py`

Commit 2 (51803436):
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` and `claims.csv`
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` and `claims_gaslab.csv`
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv`: written by the mandated resync. It is outside Files to
  touch; see Decisions.
- `FACTS.csv` and `FACT_MEMBERS.csv`: `facts.py build` ran and produced no diff.

Commit 3:
- the progress note
- this RESULT
- `T-AUD-555.blocker.json` (plan stage) and `T-AUD-555.blocker.02.json` (soft-only, `stopped: false`)

## Commands executed
- The First action and the Preconditions.
- Verification steps 1-3, 6 and 7 as the baseline, and `v7/run_suite.py` to get BASE_RUN 20261212_005805.
- The red gate: `pytest tests/unit/test_validity_gates.py -k "undiluted or light_air"`.
- The inner loop: `py_compile`, `py -m ruff check`, `ruff --select S`, and pyright on the touched `.py` files.
- `resync_register.py --register wiki|gaslab-code --base 2b674c46`: dry run, then `--apply`.
- The claim value edits with Python `csv` (LF kept), then `facts/facts.py build`.
- Verification steps 1-8 at the final code HEAD.
- The deployed-layout import check and `audit/tools/isolation.py`.

## Validation evidence
- Step 1, gaslab: `298 passed, 3 skipped, 4 deselected`. The base was `294 passed, 3 skipped, 4 deselected`.
- Step 2, comlab: `1057 passed, 5 skipped`. Base: the same.
- Step 3, wired: `212 passed`. Base: the same.
- Step 4, per-dimension counts. Before (BASE_RUN 20261212_005805) and after (20261212_010400) are identical:
  fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5.
- Step 5: step 5 printed no case line, so no case moved. It printed `compared 314`. A full-verdict JSON comparison
  also found 0 differences in 314 cases. 311 cases carry a fault_family, so the comparison ran on real data.
- Step 6: four `CLAIMS OK` lines (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 7: `OK facts: 2079 facts, 3797 claims; ...`.
- Step 8: before commit 3, only this row's own note files were untracked.
- Task-end gates:
  - ruff and ruff S: `All checks passed!`
  - pyright: `0 errors, 0 warnings, 0 informations`
  - deployed-layout import: OK
  - isolation: `violations: 4` (the known R0-2 lines)
- The previous decisive failure is gone. On BASE, the Sun MGA lean reading (HC 80, CO 0.15, CO2 13.4, O2 3.6; sum
  17.15) classified as SAMPLE_INVALID at trim 0.0 and as EXHAUST_AIR_LEAK at trim 12.0. Now it is neither: validity is
  `EXTERNAL_O2_SUSPECT` with a trim and `VALID` without one.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | The NEW test `test_undiluted_lean_sum_17_is_not_leak_or_invalid` failed on BASE (3 failed: all three parametrised cases) and passes after. Steps 1-3 pass with no failure (298/1057/212). |
| 2 | MET | `git diff 2b674c46 --stat -- labs/gaslab` lists the 9 code and test files that the plan and C1 name, plus the two wikiaudit register files that R4 names. |
| 3 | MET | Step 5 printed no case line (0 moved cases, `compared 314`). The before and after counts are listed above. |
| 4 | MET | Four `CLAIMS OK` lines and `OK facts`. |

## Decisions the task did not specify
- **Trim split location.** C2 says the split is "in `classify`", but the split is in `_definitive_match`, which
  `classify` calls. I added the `sum > sum_valid_max` condition there. The warning flag is in `classify`, as C2 states.
  This is SOFT finding 1.
- **`crosscheck_gaslab.csv`.** The mandated `--register gaslab-code --apply` wrote this file: 61 rows got a new `line`
  value. Restoring the file would fail step 6, which checks the crosscheck line keys. I committed the file as the tool
  wrote it. I did not edit its `code_value` or `verdict` columns. Two rows are now stale:
  - GK0135: now `> 16.0`.
  - GK0194: now `17.5 – 18.0`, against W0282 `16.0 – 18.0`, still marked MATCH.

  Updating these rows is for Cowork. This is SOFT finding 2.
- **The ontology citation is on the same line as `sum_valid_max`.** My first version added a separate comment line
  above it. The first wiki dry run then mapped C1214 onto that comment line (`moved 354`), so I ran no `--apply`. I
  moved the citation onto the `sum_valid_max` line and amended local commit 1 (not pushed). The second dry run printed
  only the approved lines.
- **Other claim values that changed** (R4 "any other claim whose line changed"):
  - W1326: `15.0 – 17.5`
  - W1327: `17.5 – 18.0`
  - GK0135: `> 16.0`, because 18.0 is no longer on the line and `check_code_claims` requires every value number to be
    on the line
  - GK0194: `17.5 – 18.0`
  - The citation fields of GK0135 and GK0194 were also updated to match their lines.
  - The `same_as` links were not changed: W1327 and GK0194 still point to W0282, the wiki 16–18 band.
- **Wideband CO2 window 11.0 -> 12.5.** This bound is derived (`sum_valid_max - 5.0 - 0.0`) and C3 accepts it. It is
  not a widened fault box.
- **Second NEW test** (`test_light_air_dilution_keeps_external_o2_warning`). It passes on BASE by design: it guards
  that the warning survives the change. Without the C2 flag, option A would make this reading VALID.
- **`_calibrate_o2_bias_low_bounds`** keeps its `sum_valid_max` fallback of 16.0. The plan does not name that function,
  and the ontology key is always present.
- **Blocker records.** I committed both blocker records with the note. I wrote `.blocker.02.json` rather than
  overwrite the plan-stage record, as the blocker skill requires.

## Pre-existing changes preserved
At redispatch the only untracked files were this row's own plan-stage note and `T-AUD-555.blocker.json`. No
parallel-row files were present.

## Rollback
On `audit-T-AUD-fixes-20261211`, revert commit 3, then 51803436, then 2e51bfa5. Nothing was pushed.

## Remaining risks or uncertainties
- **Tradeoff (C2).** A light air dilution with a sum in (16, 17.5] and a positive trim now gets an
  `EXTERNAL_O2_SUSPECT` warning instead of a confirmed `EXHAUST_AIR_LEAK`.
- **Wiki and docs.** GAS_WIKI §6.1/§4.4, W0282 and the DLD/LLD band numbers still say 16–18. That is the docs
  follow-up and is out of scope.
- **Stale `crosscheck_gaslab.csv` values** for GK0135 and GK0194 (see Decisions).
- **The corpus delta is 0.** No v7 case exercises the (16, 17.5] band with trim, so the change is covered by unit tests
  only.
