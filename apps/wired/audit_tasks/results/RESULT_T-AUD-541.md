# Result

## Status
completed

## Summary
`toa_clean_idle` in `labs/gaslab/gaslab/resolution.py` now takes the healthy idle bands of the ontology's own
TIMING_OVER_ADVANCED signature: CO2 13.0-16.0, O2 0.0-0.5 and λ 0.97-1.03 (R1). The HC, CO and NOx conditions and
`toa_nox_spike` are unchanged. Two tests moved their idle readings into the new window, with every assertion kept (R2).
The NEW test `test_t_aud_541_over_advanced_idle_is_healthy` failed on BASE and passes after (R3). The gaslab-code
register is re-keyed (3 CHANGED, 0 GONE) and the three claim values are set (R5). The v7 corpus did not move: 0 of 314
cases changed (R4).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-11T23:01:45Z | 2026-12-11T23:07:18Z | 5.5 | ABSENT |

Branch: `git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline a64858f6..HEAD` (before commit 3):
```
8eb737f3 chore(T-AUD-541): re-key gaslab-code register for the over-advance idle gate
40083af5 fix(T-AUD-541): gaslab over-advance clean-idle gate takes healthy CO2/O2/lambda bands
11807e53 audit: T-AUD-564 accept
9f283080 audit: T-AUD-564 done (38 documents added to the library)
7742a396 audit: T-AUD-548 accept
f30725f1 audit: T-AUD-548 done (register, resolve, fetch: 8 + 39 trade PDFs)
```
The four `audit:` commits are Cowork's (T-AUD-548/564). They landed on the branch during this session and touch only
`apps/wired/audit_tasks/PROGRESS.md`. Commit 3 (this note and this RESULT) follows on the same branch.

## Files changed
- `labs/gaslab/gaslab/resolution.py`: lines 424, 425, 427 (R1), commit 1.
- `labs/gaslab/tests/unit/test_rule_engine.py`: R2 reading, docstring and inline comment λ 1.03→1.00; R3 NEW test. Commit 1.
- `labs/gaslab/tests/unit/test_t_gasa_18_co_normal_max.py`: R2 idle reading. Commit 1.
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv`: K0092, K0093, K0095 re-keyed by `resync_register.py --apply`. Commit 2.
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv`: `value` of GK0083, GK0084, GK0086. Commit 2.
- `apps/wired/audit_tasks/progress_notes/T-AUD-541.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-541.md`: commit 3.
- Not changed: `crosscheck_gaslab.csv` (`--apply` did not write it: `crosscheck rows 0`), `FACTS.csv` and
  `FACT_MEMBERS.csv` (`facts.py build` rewrote them byte-identical).

## Commands executed
- First action, Preconditions, Verification steps 1-3, 6 and 7 as the baseline, and the base corpus run (`BASE_RUN: 20261212_000254`).
- Red gate: `pytest -p no:cacheprovider -q tests/unit/test_rule_engine.py -k t_aud_541` on BASE code → `1 failed`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 .py files.
- `resync_register.py --register gaslab-code --base a64858f6` (dry run, then `--apply`); a Python `csv` edit of `claims_gaslab.csv`; `facts/facts.py build`.
- Verification steps 1-8, plus a full-`verdict` comparison of the two corpus runs.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 gaslab | `289 passed, 3 skipped, 4 deselected` | `290 passed, 3 skipped, 4 deselected` |
| 2 comlab | `1057 passed, 5 skipped` | `1057 passed, 5 skipped` |
| 3 wired | `212 passed` | `212 passed` |
| 4 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 86 / 149 / 7 / 111 / 67 / 5 | 86 / 149 / 7 / 111 / 67 / 5 |
| 5 | — | no case line; `compared 314` |
| 6 | 4 × `CLAIMS OK` | 4 × `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 7 | `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698` | identical |
| 8 | empty | this row's note only, before commit 3 |

Previous decisive failure is absent: the NEW test failed on BASE with
`AssertionError: ['TIMING_OVER_ADVANCED']` at `assert "TIMING_OVER_ADVANCED" not in result, result`, and passes after.
Register dry run: `RESYNC gaslab-code base=a64858f6 moved 0 changed 3 gone 0 claims re-keyed 3 crosscheck rows 0 (dry run)`.
The CHANGED lines are K0092 :424, K0093 :425 and K0095 :427, which are the three R1 lines.
Static checks: ruff passed; pyright `0 errors, 0 warnings, 0 informations`. `ruff --select S`: 162 S101 against 161 on BASE.
The +1 is the NEW test's `assert`. `resolution.py` alone is clean.

## Criteria
1. MET. The NEW test is red on BASE (red gate run) and green after. Steps 1-3 show no failure, and step 1 = P3 + 1 = 290 passed.
2. MET. `git diff a64858f6 HEAD --stat -- labs/gaslab/gaslab` → `labs/gaslab/gaslab/resolution.py | 6 +++---` (3 lines).
3. MET. Step 5 printed no case line (0 cases moved), then `compared 314`. Per-dimension counts before and after are in the table above.
   Caveat: step 5's `confidence` column is vacuous. All 314 results have no `verdict.confidence` key (the field is
   `confidence_score`). A full `verdict` dict comparison of the two runs also gives 0 of 314 differing.
4. MET. Step 6 shows four `CLAIMS OK` lines, and step 7 shows `OK facts: ...`.

## Decisions the task did not specify
- The test's inline comment `# lambda around 1.03 — clean idle` became `1.00`, the same as the ruled docstring change, so it matches the new reading.
- The NEW test sits right after `test_ignition_over_advanced_clean_idle_not_cam`. It asserts only what R3 states: `TIMING_OVER_ADVANCED` not in the result.
- λ figures follow the task (1.0007 and 1.0010; my own Brettschneider calculation agrees). Code `lambda_chem` gives 1.0009 and 1.0012. Both are inside 0.97-1.03.
- `facts.py build` changed no status count. The task says to name each count that changed: there are none.

## Pre-existing changes preserved
The tree was clean at BASE. Cowork's commits for T-AUD-548 and T-AUD-564 on the branch were not touched.
Ignored corpus run folders `v7/runs/20261212_000254` and `20261212_000627` are left in place.

## Rollback
`git -C repo revert <commit 3> 8eb737f3 40083af5` on `audit-T-AUD-fixes-20261211`, or `git restore --source a64858f6 <path>` for each file above.

## Remaining risks or uncertainties
- The v7 corpus has no TIMING_OVER_ADVANCED case (0 results mention it), so the corpus does not exercise this gate. Only the unit tests do.
- Step 5's command compares `verdict.confidence`, which does not exist. Cowork may want `confidence_score` in later rows.
- The GK0083/84/86 `citation` fields still read `wiki: GASWIKI-05 ...`, because R5 allowed only the `value` fields to change.
