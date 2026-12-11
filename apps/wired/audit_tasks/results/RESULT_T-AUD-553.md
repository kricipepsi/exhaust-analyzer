# Result

## Status
completed

All six criteria are MET. One SOFT finding was recorded and worked past: `resync_register.py` mis-keyed K0005 /
GK0002 (see Remaining risks, and `progress_notes/T-AUD-553.blocker.json`).

## Summary
Applied the T-AUD-549 patch (sha `3fb4930fdf66b31b`, the full Brettschneider λ) and the R1 fixture edit (MW-009 O2
0.65 / O2_high 0.15) as commit 1. Ran the v7 corpus before and after: 45 of 314 cases moved, 3 outcomes changed
(era1_015 and YAML-PDF_4G_04 to PASS, era3_003 to FAIL). Re-keyed the gaslab-code register, set GK0008 to 0.0006 and
GK0006 to 1.7261, and rebuilt facts (no status count changed) as commit 2. The note, blocker record and this RESULT
are commit 3.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline bec21e14..HEAD
543790b8 audit(T-AUD-553): re-key gaslab-code register after Brettschneider patch; GK0008 0.0006, GK0006 1.7261 (R3)
2ed7d188 audit: T-AUD-562 done (prompt 12); register T-AUD-567
baf9c957 fix(T-AUD-553): full Brettschneider lambda_chem (T-AUD-549 patch R1-R5, C2) and MW-009 O2 to new scale (R1)
5f983a87 audit: T-AUD-563 accept
9629e486 audit: T-AUD-563 close 31 superseded ruling rows; register T-AUD-566 (155 unruled anchors)
e4c1ffb9 audit: T-AUD-565 result
6277d251 audit: T-AUD-565 accept (36/36 CONTRADICTED quotes verbatim)
```
`baf9c957` (commit 1) and `543790b8` (commit 2) are this row's. The other five are Cowork's on the same branch
(PROGRESS.md and T-AUD-563/565 results only; none touches this row's files). Commit 3 (note, blocker record and this
RESULT) comes after this log was taken. Every commit is on `audit-T-AUD-fixes-20261211`, none on `main`, none pushed.

## Files changed
- Commit 1: `labs/gaslab/gaslab/{__init__,brettschneider,contracts,rule_engine}.py`;
  `labs/gaslab/tests/unit/test_{brettschneider,contracts,rank_candidates,rule_engine,rule_engine_reachability,validators}.py`
  (all from the patch, unchanged); `apps/wired/tests/fixtures/oil_cases/MW-009.json` (R1, 2 lines).
- Commit 2: `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv`.
- Commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-553.md`, `progress_notes/T-AUD-553.blocker.json`, this file.
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` and `FACT_MEMBERS.csv`: `facts.py build` rewrote them byte-identical,
  so they are not in any commit.

## Commands executed
- First action, Preconditions, Verification 1-3, 6, 7 as baseline; base corpus `v7/run_suite.py` -> `20261211_234902`.
- `git apply C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch`; `sed` on the two MW-009 lines.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the touched
  `.py`; deployed-layout import of `wired.diagnose`.
- `resync_register.py --register gaslab-code --base bec21e14` (dry, then `--apply`); Python `csv` edit of GK0008 and
  GK0006; `facts/facts.py build`.
- Verification 1-8 in full on the committed tree (corpus run `20261211_235457`).

## Validation evidence
| step | base (bec21e14) | after |
|---|---|---|
| 1 gaslab | `286 passed, 3 skipped, 4 deselected` (P1) | `289 passed, 3 skipped, 4 deselected` (P2) |
| 2 comlab | `1057 passed, 5 skipped` | `1057 passed, 5 skipped` |
| 3 wired | `212 passed` (P3) | `212 passed` (P3) |
| 6 claims | four CLAIMS OK | four CLAIMS OK (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 7 facts | `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 433, CONTRADICTED 19, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698` | identical |
| 8 status | clean | clean after commit 3 |

Code gates: `py_compile` OK; ruff and ruff `S` "All checks passed!"; pyright `0 errors, 0 warnings, 0 informations`;
`from wired import diagnose` OK. Previous decisive failure: none on the base (green). The MW-009 old-scale gas is
gone: my own Brettschneider gives λ 0.9996 / 0.9998 for the new O2 (survey Table A #9: 0.9998 / 0.9999), inside the
forced-branch window 0.995-1.005.

### Corpus per-dimension failure counts (Accuracy cases)
| dimension | before (`20261211_234902`) | after (`20261211_235121`, `20261211_235457`) | delta |
|---|---|---|---|
| fault_family | 85 | 86 | +1 |
| fault_code | 149 | 149 | 0 |
| state | 7 | 7 | 0 |
| confidence | 112 | 111 | -1 |
| perception_gap | 75 | 67 | -8 |
| demotion_note_contains | 5 | 5 | 0 |

The two after-runs are identical on all 314 records. The deltas match the moved cases below: fault_family
+3 (CASE-045, CASE-048, case_008) -2 (YAML-PDF_HI_006, case_001); confidence +1 (era3_003) -2 (CASE-045, CASE-048);
perception_gap +1 (era3_003) -9.

### Moved cases (step 5: 45 lines, then `compared 314`)
No key differs on every case, so no key was excluded beyond timing. "siblings only" = only
`verdict.differential_siblings` changed. era3_003 and EXP-N026 moved as the survey predicts (Table B/C): both abstain
on margin, with confidence 1.0 -> 0.91. `v7/data` is untouched.

| case | family | code | outcome | dimensions moved | confidence_score | abstained | siblings only |
|---|---|---|---|---|---|---|---|
| era1_011 | misfire | MF-001 | FAIL -> FAIL | - | 1.0 | True | yes |
| era1_015 | misfire | MF-001 | FAIL -> PASS | perception_gap FAIL->PASS | 1.0 | False | no |
| era2_002 | rich_mixture | RM-001 | PASS -> PASS | - | 1.0 | False | yes |
| era2_008 | cam_timing | CT-007 | FAIL -> FAIL | - | 0.9500000000000001 | True -> False | no |
| era3_003 | ignition_fault | IF-002 | PASS -> FAIL | confidence PASS->FAIL; perception_gap PASS->FAIL | 1.0 -> 0.91 | False -> True | no |
| CASE-033 | misfire | MF-001 | PASS -> PASS | - | 1.0 | False | yes |
| CASE-045 | sensor_fault -> misfire | SF-002 -> MF-001 | FAIL -> FAIL | confidence FAIL->PASS; fault_family PASS->FAIL | 1.0 -> 0.9510000000000001 | False -> True | no |
| CASE-048 | sensor_fault -> misfire | SF-001 -> MF-001 | FAIL -> FAIL | confidence FAIL->PASS; fault_family PASS->FAIL | 1.0 -> 0.9510000000000001 | False -> True | no |
| CSV-041 | rich_mixture | RM-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 1.0 | False | no |
| CSV-117 | sensor_fault -> catalyst_failure | SF-002 -> CF-001 | FAIL -> FAIL | - | 0.95 -> 0.901 | False -> True | no |
| CSV-118 | misfire | MF-001 | PASS -> PASS | - | 0.9510000000000001 | False | yes |
| ECU-001 | rich_mixture | RM-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 1.0 | False | no |
| EXP-N002 | misfire | MF-002 | FAIL -> FAIL | - | 0.9500000000000002 | False | yes |
| EXP-N005 | catalyst_failure -> sensor_fault | CF-001 -> SF-001 | FAIL -> FAIL | - | 0.9510000000000001 -> 1.0 | True -> False | no |
| EXP-N007 | cam_timing | CT-007 | FAIL -> FAIL | - | 1.0 | False | yes |
| EXP-N014 | catalyst_failure -> sensor_fault | CF-001 -> SF-002 | FAIL -> FAIL | - | 0.901 -> 0.95 | True -> False | no |
| EXP-N015 | catalyst_failure | CF-001 | FAIL -> FAIL | - | 0.9510000000000001 | False -> True | no |
| EXP-N017 | misfire | MF-001 | FAIL -> FAIL | - | 0.901 | False | yes |
| EXP-N021 | lean_condition | LC-001 | FAIL -> FAIL | - | 1.0 | True | yes |
| EXP-N023 | sensor_fault -> catalyst_failure | SF-002 -> CF-001 | FAIL -> FAIL | - | 0.95 -> 0.901 | False -> True | no |
| EXP-N026 | ignition_fault | IF-002 | FAIL -> FAIL | - | 1.0 -> 0.91 | False -> True | no |
| EXP-N028 | sensor_fault | SF-001 | FAIL -> FAIL | - | 1.0 | False | yes |
| EXP-N030 | lean_condition | LC-001 | FAIL -> FAIL | - | 1.0 | False | yes |
| EXT-209 | cam_timing | CT-007 | PASS -> PASS | - | 1.0 | False | yes |
| EXT-210 | cam_timing | CT-007 | PASS -> PASS | - | 1.0 | False | yes |
| EXT-211 | lean_condition | LC-002 | FAIL -> FAIL | - | 1.0 | False | yes |
| EXT-221 | rich_mixture | RM-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 1.0 | False | no |
| EXT-223 | misfire | MF-001 | PASS -> PASS | - | 0.9510000000000001 | False | yes |
| EXT-227 | rich_mixture | RM-001 | PASS -> PASS | - | 1.0 | False | yes |
| EXT-240 | rich_mixture | RM-001 | PASS -> PASS | - | 1.0 | False | yes |
| MECH-005 | sensor_fault -> catalyst_failure | SF-002 -> CF-001 | FAIL -> FAIL | - | 0.95 -> 0.901 | False -> True | no |
| PDF-4G-04 | misfire | MF-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 0.9510000000000001 | True -> False | no |
| PDF-HI-001 | rich_mixture | RM-001 | FAIL -> FAIL | - | 1.0 | False | yes |
| TC-021 | rich_mixture | RM-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 1.0 | False | no |
| YAML-CSV41 | rich_mixture | RM-001 | FAIL -> FAIL | perception_gap FAIL->PASS | 1.0 | False | no |
| YAML-PDF_4G_04 | misfire | MF-001 | FAIL -> PASS | perception_gap FAIL->PASS | 0.9510000000000001 | True -> False | no |
| YAML-PDF_HI_001 | rich_mixture | RM-001 | FAIL -> FAIL | - | 1.0 | False | yes |
| YAML-PDF_HI_002 | misfire | MF-001 | PASS -> PASS | - | 1.0 | False | yes |
| YAML-PDF_HI_006 | sensor_fault -> catalyst_failure | SF-001 -> CF-001 | FAIL -> FAIL | fault_family FAIL->PASS | 0.95 -> 0.901 | False | no |
| YAML-TC21 | rich_mixture | RM-001 | FAIL -> FAIL | - | 1.0 | True | yes |
| case_001 | misfire -> ecu_fault | MF-002 -> EF-001 | FAIL -> FAIL | fault_family FAIL->PASS; perception_gap FAIL->PASS | 1.0 -> 0.9 | False -> True | no |
| case_008 | lean_condition -> sensor_fault | LC-001 -> SF-001 | FAIL -> FAIL | fault_family PASS->FAIL | 1.0 | False -> True | no |
| case_016 | lean_condition | LC-002 | FAIL -> FAIL | - | 1.0 | False | yes |
| case_023 | rich_mixture | RM-001 | FAIL -> FAIL | - | 1.0 | True | yes |
| case_044 | catalyst_failure -> sensor_fault | CF-001 -> SF-002 | FAIL -> FAIL | - | 0.901 -> 0.95 | True -> False | no |

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 `289 passed, 3 skipped, 4 deselected` (P2); step 3 `212 passed` (P3); step 2 `1057 passed, 5 skipped`, no failed |
| 2 | MET | `git diff bec21e14 --stat -- labs/gaslab/gaslab`: `__init__.py`, `brettschneider.py`, `contracts.py`, `rule_engine.py` only |
| 3 | MET | `git diff bec21e14 --stat -- apps/wired/tests`: `fixtures/oil_cases/MW-009.json`, 2 insertions(+), 2 deletions(-) |
| 4 | MET | the 45-row table and the count table above |
| 5 | MET | step 6 four `CLAIMS OK`; step 7 `OK facts: 2081 facts, ...` |
| 6 | MET | `git diff bec21e14 --stat -- apps/wired/v7/data` prints nothing |

## Decisions the task did not specify
- GK0002 / K0005: R3's "give its new value from the line" would set the CO/2 weighting to `3.5` (the only literal on
  the comment line that resync picked). I kept the tool's output and recorded a SOFT CONTRADICTION in
  `progress_notes/T-AUD-553.blocker.json`. The correct re-key is `brettschneider.py:57`.
- How "value no longer in its line" was tested: a substring scan of every claim value against its source line,
  base against now (`C:/4DApp/recheck/T-AUD-553/miss.py`). Base has 128 misses and now has 129. The 128 are
  range-notation values, the same set on both. GK0002 is the only new miss. No other claim value was changed.
- R3 says "name each status count that changed". None changed. FACTS.csv and FACT_MEMBERS.csv were rebuilt
  byte-identical (membership has no value column), so commit 2 holds only the three codeaudit CSVs.
- Commit 3 includes the `.blocker.json` beside the note, so that `git status` is clean at the end.
- P1 names `1b3d0de1`; BASE is `bec21e14`. `git log 1b3d0de1..bec21e14 --stat` shows only task, ledger and authoring
  files, so the code is the same.

## Pre-existing changes preserved
The tree was clean at the start. The five parallel Cowork commits on the branch were not touched.
`case_library.html` was restored after each comlab run.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert` the three T-AUD-553 commits (newest first). Do not reset, because
Cowork commits are interleaved. The `v7/runs/*` folders are untracked run outputs.

## Remaining risks or uncertainties
- K0005 / GK0002 stays keyed to `brettschneider.py:48` (a comment) until Cowork re-keys it to line 57.
- The new formula lines (`water_shift` 3.5 on line 52, `OCV` on lines 53 and 58) have no gaslab-code candidate, but
  `check_code_claims.py` still prints CLAIMS OK. This may be a register coverage gap; Cowork to rule.
- MW-009 λ: my derivation differs from survey Table A #9 by 2e-4 (0.9996 / 0.9998 against 0.9998 / 0.9999). Both are
  well inside the window that the test asserts on.
- The wiki and docs still state the old K1 / Hcv (owned by T-AUD-550). The rebuilt facts did not change
  (FACT_MEMBERS has no value column), so this gap does not show in the facts counts.

## Time
Total 8 min (2026-12-11T22:47:57Z to 22:56:55Z, from the clock), against an expected 30 min. Phases are in the note.
