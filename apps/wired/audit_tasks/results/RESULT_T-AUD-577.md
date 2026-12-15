# Result

## Status
completed

Verdict CLEAN-WITH-FINDINGS: all in-scope gates passed. Criterion 4 is NOT MET at step 6 because of the parallel Cowork commit `ac1bf3d4` (T-AUD-566), not because of this row (see Remaining risks).

## Summary
`_Observation` now has `pending_dtcs`, filled from `dtc_lab_output.pending_dtcs`. Only `_has_own_strong_evidence` (the C3/C6 guard) merges pending codes into `dtcs` for its positive DTC rows. `_check_dtc_evidence`, GATING and the raw score still read `obs.dtcs` only. MF-001 on a lazy O2 sensor (decisive C6) with only a pending P0300 now scores 0.951 in place of `None`. The v7 corpus is unchanged (P4 held). The comlab-code register is re-keyed (moved 55, changed 0, gone 0).

## Files changed
- `labs/comlab/registry/integration_shim.py` (R1, +9 -1, commit 1)
- `labs/comlab/registry/tests/test_t_aud_577_pending_dtc_own_evidence.py` (R2, new, 5 tests, commit 1)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (R4 `--apply`, commit 2)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`, `FACT_MEMBERS.csv`: rebuilt, byte-identical, so not committed.
- `apps/wired/audit_tasks/progress_notes/T-AUD-577.md`, this RESULT (commit 3)

## Commands executed
First action, Preconditions, Verification steps 1-7 (base and after), `git apply C:/4DApp/recheck/T-AUD-577/variant.patch`, the probe `C:/4DApp/recheck/T-AUD-577/probe.py` at base, mutants M1-M4 (one pytest run each, then `git restore`), `resync_register.py --register comlab-code --base a84d7c28` (dry run, then `--apply`), `facts.py build`, py_compile, ruff, ruff S, pyright, the deployed-layout import, `audit/tools/isolation.py`. The v7 suite ran under `timeout -k 10 290` in place of 600 (5-minute command limit). Details are in the progress note.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab | `1084 passed, 5 skipped` | `1089 passed, 5 skipped` |
| 2 wired | `212 passed` | `212 passed` |
| 3 v7 counts | run `20261212_140945`: fault_family 57, fault_code 85, state 2, confidence 87, perception_gap 66, demotion_note_contains 5 (314 run, 0 crashes) | run `20261212_141444`: the same six counts (314 run, 0 crashes) |
| 4 compare | - | `compared 314`, no case line. P4 held. |
| 5 claims | 4 x `CLAIMS OK` | 4 x `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 6 facts | `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699` | `FAIL RULINGS.csv W1594: F0710 already ruled by GK0139` (9 FAIL lines; parallel cause) |
| 7 status | empty | only untracked files of parallel rows (listed below) |

Red gate on the base: `3 failed, 2 passed`, with (a), (d), (e) failing. Mutants: M1 fails (a); M2 fails (b); M3 fails (c), and (a) too; M4 fails (d).
Previous decisive failure gone: the probe printed `C6 pend P0300 None` on the base, and test (a) now asserts 0.951 and passes.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red gate 3 failed (a,d,e) on base; 5 passed after; M1-M4 table in note; steps 1-2 no failure |
| 2 | MET | `git diff a84d7c28 --stat -- labs/comlab apps/wired/wired`: `integration_shim.py` and `test_t_aud_577_pending_dtc_own_evidence.py` only |
| 3 | MET | counts table above; P4 held (`compared 314`, 0 moved) |
| 4 | NOT MET | step 5 prints four `CLAIMS OK`; step 6 prints `FAIL ... already ruled` (9 lines) where it printed `OK facts` at baseline. Cause: the 9 rulings added in parallel commit `ac1bf3d4` (`git diff a84d7c28 ac1bf3d4 -- labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` adds GK0075, W0457, W0485, W0566, W0580, W0651, W0802, W1568, W1594, the same 9 IDs as the FAIL lines). With the register stashed back to its pre-resync state the build output is identical. |

## Decisions the task did not specify
- v7 suite timeout 290 s, not 600 s, to obey the 5-minute command limit. Each run took about 1 min.
- "Only MOVED lines in integration_shim.py": the tool prints totals only, so I settled it from the diff stat (only `integration_shim.py` changed under `labs/comlab`), with `changed 0 gone 0`.
- R4 "name each status count that changed": none changed. FACTS.csv and FACT_MEMBERS.csv came out byte-identical, so commit 2 holds the three register CSVs only.
- The step 6 failure is a runtime fact from a parallel commit, not a spec defect and not an R5 trigger, so I wrote no blocker JSON and did not stop.

## Pre-existing changes preserved
- Parallel Cowork commits on the branch, not touched: `ac1bf3d4`, `76b5d059` (T-AUD-566, before commit 1) and `9e5e4e9e` (T-AUD-321, between commits 1 and 2).
- Untracked files of parallel rows, left alone: `apps/wired/audit_tasks/T-AUD-594_wikiaudit_open_slice1_594(2).md`, `apps/wired/audit_tasks/authoring/T-AUD-594.author.md`, `labs/gaslab/audit_tasks/wikiaudit/local_ruling/check_slice_566.py`.
- `apps/wired/audit_tasks/PROGRESS.md` showed `M` for a short time (parallel row). It was committed in `9e5e4e9e`, not by me.

## Rollback
`git -C C:/4DApp/repo revert <commit 3> 6e8594c3 b243bc68` on the task branch (the parallel commits stay).

## Remaining risks or uncertainties
- Step 6 stays red until Cowork resolves the 9 duplicate rulings from T-AUD-566 in `RULINGS.csv` (out of scope here).
- No v7 case has a pending code, so the corpus does not exercise the new path. Only the unit tests cover it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a84d7c28..HEAD
6e8594c3 audit(T-AUD-577): re-key comlab-code register after integration_shim edit (moved 55, changed 0, gone 0)
9e5e4e9e T-AUD-321: closed as superseded by T-AUD-322..337 and 355
b243bc68 fix(T-AUD-577): pending DTC counts as own evidence in the C3/C6 guard only
76b5d059 T-AUD-566: ledger accept line
ac1bf3d4 audit(T-AUD-566): 9 sibling rulings, W0088 retired row, 140 OPEN anchors in six slices (T-AUD-594..599)
<commit 3: docs(T-AUD-577) note and RESULT, this file's own commit>
```
