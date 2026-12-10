# Result

## Status
completed

## Summary
NORMAL_OPERATION in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` now has CO `0.0-0.3` and λ `0.97-1.03` (R1).
The NEW `test_t_aud_369_normal_band` was red on the base and is green after the edit. The R3 pin has its own rich
gas vector. In the v7 corpus, 5 cases changed family and no case changed outcome. TIMING_RETARDED dropped from 65 to
12 cases. The gaslab `wiki` register is re-keyed (2 CHANGED, 0 GONE), and W1477 and W1481 carry the new values.
The claims and facts checks print OK. One soft finding: the step-5 command as written crashes on null verdicts
(`progress_notes/T-AUD-369.blocker.json`).

Branch: `audit-T-AUD-369` (`git -C repo branch --show-current`).
`git -C repo log --oneline b42e7ae1..HEAD` before commit 3:
```
5a029496 chore(T-AUD-369): re-key gaslab wiki register for W1477 and W1481
adc426f5 fix(T-AUD-369): NORMAL_OPERATION admits healthy warm-idle gas (CO 0.0-0.3, lambda 0.97-1.03)
```
Commit 3 adds this RESULT, the progress note and the blocker record.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: the two R1 lines, with `; T-AUD-369` appended to each comment (commit 1).
- `labs/gaslab/tests/unit/test_ontology.py`: NEW `test_t_aud_369_normal_band` (commit 1).
- `apps/wired/tests/test_t_coma_5_no_fault_winner.py`: `test_fault_winner_still_reports_a_fault` uses the R3 rich
  vector (commit 1).
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`: C1255 and C1259 re-keyed by `resync_register.py --apply` (commit 2).
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv`: the `value` of W1477 is `0.0 – 0.3` and of W1481 is `0.97 – 1.03` (commit 2).
- `FACTS.csv`, `FACT_MEMBERS.csv`: rebuilt, byte-identical, so they are not in any commit.
- `apps/wired/audit_tasks/progress_notes/T-AUD-369.md`, `.blocker.json`, and this RESULT (commit 3).

## Commands executed
- First action and Preconditions, as written: clean tree, branch `audit-T-AUD-369`, `BASE` `b42e7ae1`, the P0 lines, `checked`.
- Base runs of Verification steps 1, 2, 3, 6 and 7, and the v7 suite (`BASE_RUN: 20261210_022811`).
- T-AUD-367 Q3: `cd apps/wired && PYTHONDONTWRITEBYTECODE=1 $PY /tmp/scan367.py`, before and after the edit.
- Red gate: `pytest -q tests/unit/test_ontology.py -k t_aud_369` from `labs/gaslab`.
- After the edit: Verification steps 1-7. Step 5 ran in the None-safe form (see Decisions).
- `resync_register.py --register wiki --base b42e7ae1`, as a dry run and then with `--apply`. A Python `csv`
  edit of claims.csv. `facts/facts.py build`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S` and `py -m pyright` on the two touched .py files.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 gaslab | `280 passed, 2 skipped, 4 deselected` | `281 passed, 2 skipped, 4 deselected` |
| 2 comlab registry tests | `1001 passed, 5 skipped` | `1001 passed, 5 skipped` |
| 3 apps/wired | `200 passed` | `200 passed` |
| 4 fault_family | 96 | 94 |
| 4 fault_code | 175 | 175 |
| 4 state | 10 | 10 |
| 4 confidence | 132 | 131 |
| 4 perception_gap | 75 | 75 |
| 4 demotion_note_contains | 5 | 5 |
| TIMING_RETARDED (Q3) | 65 | 12 |
| 6 claims | 4 × `CLAIMS OK` | 4 × `CLAIMS OK` |
| 7 facts | `OK facts: 2087 facts, 3803 claims` | same |

Step 5 (runs `20261210_022811` → `20261210_023058`) printed every case it found:
```
CASE-043 ecu_fault -> no_fault FAIL -> FAIL
CSV-025 rich_mixture -> sensor_fault FAIL -> FAIL
CSV-121 exhaust_leak -> vacuum_leak FAIL -> FAIL
TC-046 rich_mixture -> sensor_fault FAIL -> FAIL
case_004 ecu_fault -> catalyst_failure FAIL -> FAIL
compared 314 after 314
```
TIMING_RETARDED after: era2_017 era3_002 CASE-012 CASE-013 CASE-025 CASE-034 EXT-207 EXT-213 YAML-PDF_4G_05 case_027
case_028 case_046.

The fact status counts did not change: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266, before and after.

The step-1 count rose by exactly 1, the NEW test. Before the edit, the red gate failed on
`assert {'min': 0.1, 'max': 0.3} == {'min': 0.0, 'max': 0.3}`. The previous failure is gone: the pin
`test_fault_winner_still_reports_a_fault` passes in step 3.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Red gate `1 failed` on the co assert; after the edit, step 1 gives `281 passed`; steps 1-3 print no `failed` |
| 2 | MET | `git diff b42e7ae1 -- labs/gaslab/gaslab` shows only the co and lambda lines |
| 3 | MET | Validation evidence above: all 5 step-5 cases, the per-dimension counts before and after, TIMING_RETARDED 12 |
| 4 | MET | Step 6 printed four `CLAIMS OK` lines; step 7 printed `OK facts: …` |
| 5 | MET | `git -C repo status --porcelain` printed nothing after commit 3 (checked when the commit was made) |

## Decisions the task did not specify
- Step 5 crashes with `AttributeError` because `results.json` has `verdict: null` for case_011, case_020 and case_021
  in both runs. I changed only the verdict read, to `(r.get('verdict') or {})`, so the comparison still covers all
  314 cases. This is a soft finding, recorded in `progress_notes/T-AUD-369.blocker.json` (validator `OK`).
- For the Q3 command I re-ran `/tmp/scan367.py` as found. Its text equals the survey § Q3 block plus the Probe A imports.
- The NEW test reads the ontology through `load_ontology(ONTOLOGY_PATH)`, as `test_yaml_parses` does.
- The R3 vector is a local `rich_gas` in the test, with a `# T-AUD-369` comment.
- The blocker record is committed in commit 3, so that step 8 prints nothing. The header authorises the file.

## Pre-existing changes preserved
none. The tree was clean at the First action. `case_library.html` was restored after each comlab run. v7 run folders
are untracked or ignored, and `git status` does not list them.

## Rollback
`git -C repo revert` the three T-AUD-369 commits, or reset the task branch `audit-T-AUD-369` to `b42e7ae1`.

## Remaining risks or uncertainties
- 12 cases still get TIMING_RETARDED. Their likely cause is the step-5 narrowest-box fallback, which is row T-AUD-370.
- CASE-043 now gives `no_fault`, but the case expects `ecu_fault`. Its outcome was already FAIL. This is an honest
  delta and was not refit (R4).
- The NORMAL_OPERATION λ box now equals the TIMING_RETARDED λ box (W1553, 0.97-1.03). Classification order and
  the other keys decide between the two.
