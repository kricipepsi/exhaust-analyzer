# Result

## Status
completed

## Summary
In the C3 `CONTROL_REFERENCE_FAULT` block of `_score_rule`, MF-001 and CF-001 now return `None` unless `_has_own_strong_evidence` holds (R1). Three new tests cover the change (R2). The v7 corpus moved `fault_family` FAIL -> PASS on exactly the six P1 cases, with no PASS -> FAIL (P1 held). The comlab-code register was re-keyed: 27 moved, 0 changed, 0 gone. The facts rebuild changed no status count and no file.

## Files changed
- `labs/comlab/registry/integration_shim.py`: +3 lines (comment and guard) before P0, in the C3 block (commit 1 `0afafd6e`).
- `labs/comlab/registry/tests/test_t_aud_583_c3_prunes_weak_mf_cf.py`: new, 3 tests (commit 1).
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`: written by `resync_register.py --apply` (commit 2 `2dfdc104`).
- `apps/wired/audit_tasks/progress_notes/T-AUD-583.md` and this file (commit 3).
- `FACTS.csv` and `FACT_MEMBERS.csv`: rebuilt by `facts.py build` with no byte change, so there was nothing to commit.

## Commands executed
- First action, Preconditions, Verification steps 1-7 (base and after), exactly as written in the task.
- P2 probe: a `_score_rule` one-liner from `labs/comlab`.
- Red gate, after run and mutants M1-M3: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_583_c3_prunes_weak_mf_cf.py`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 2 .py files; import sanity `from wired import diagnose`.
- `resync_register.py --register comlab-code --base 079cc24d` (dry run, then `--apply`); `facts/facts.py build`.
- Per-dimension diff of the two `results.json` files, and a comparison of the emitted `fault_code` for the moved cases.

## Validation evidence
- Step 1: base `1063 passed, 5 skipped`; after `1066 passed, 5 skipped`. Step 2: `212 passed` (base and after). No `failed`.
- Step 3 per-dimension failure counts, before -> after: fault_family 80 -> 74, fault_code 146 -> 139, state 7 -> 7, confidence 108 -> 108, perception_gap 67 -> 67, demotion_note_contains 5 -> 5.
- Step 4 (BASE_RUN `20261212_102842` -> `20261212_103117`):
  ```
  CSV-045 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
  CSV-125 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
  CSV-126 misfire -> rich_mixture 0.9510000000000001 -> 0.9500000000000001 FAIL -> FAIL
  ECU-002 ecu_fault -> ecu_fault 0.8 -> 0.8 FAIL -> PASS
  EXP-N019 catalyst_failure -> ecu_fault 0.9510000000000001 -> 0.9 FAIL -> FAIL
  YAML-CSV45 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
  YAML-RULE_NOx_1 catalyst_failure -> ecu_fault 0.9510000000000001 -> 0.9 FAIL -> FAIL
  YAML-TC47 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
  compared 314
  ```
  - This row's effect: `fault_family` FAIL -> PASS on CSV-045, CSV-125, EXP-N019, YAML-CSV45, YAML-RULE_NOx_1 and YAML-TC47 (= P1). CSV-126: MF-001 -> RM-001, and every dimension kept its status.
  - Parallel effect (T-AUD-578/579 relabel of `cases_petrol_v7.csv`): `fault_code` FAIL -> PASS on CSV-043, ECU-002, EXT-213, PDF-HI-006, YAML-CSV43, YAML-PDF_HI_006 and YAML-TC22. Each emits the same code in both runs (EF-003 or CF-001), and each is in the relabel diff.
  - No outcome or dimension went PASS -> FAIL.
- Step 5: `CLAIMS OK` x4 (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699` (identical to the base; no status count changed).
- Step 7: before commit 3, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-583.md` (and this result).
- Red gate on the base: test (a) `AssertionError: assert 0.9510000000000001 is None`, `1 failed, 2 passed`. After: `3 passed`.
- Mutants: M1 fails (a), M2 fails (b), M3 fails (c). Each was reverted, and the diff was checked afterwards.
- ruff clean; pyright `0 errors`; `ruff --select S` reports only S101 on pytest asserts; `import ok`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | (a) red on the base, 3 passed after, M1->(a) M2->(b) M3->(c) failed; steps 1-2 `1066 passed, 5 skipped` / `212 passed` |
| 2 | MET | `git diff 079cc24d --stat -- labs/comlab apps/wired/wired`: only integration_shim.py (+3) and the new test (+44) |
| 3 | MET | every step-4 case, the counts before and after, and the P1 verdict (held) are listed above |
| 4 | MET | step 5: four `CLAIMS OK`; step 6: `OK facts` |

## Decisions the task did not specify
- The dry run prints only a summary line. I read "only MOVED lines in `integration_shim.py`" as: changed 0, gone 0, and every changed row of the three register CSVs names `integration_shim.py`. Checked: 0 non-shim lines of 54/22/6.
- `facts.py build` produced no diff, so commit 2 holds only the three register CSVs.
- I ran mutant M1 by replacing the guard condition with `if False:`, which removes the guard in effect. Each mutant was restored from a copy under `C:/4DApp/recheck/`, then the `git diff` was checked.

## Pre-existing changes preserved
- Cowork's parallel commits on this branch were not touched: `60ae126e` and `a1d5de1d` (T-AUD-578), `461acd57` and `53212e0f` (T-AUD-579), `54b3f0e3` and `ab89212f` (T-AUD-580).
- Uncommitted parallel edits at finish, left alone and not staged: ` M apps/wired/fl_tasks/score_v3_yardstick.py` and ` M apps/wired/v7/data/cases_petrol_v7.csv`. They cover `cases_petrol_v7.csv`, `score_v3_yardstick.py` and `PROGRESS.md`.

## Rollback
`git -C C:/4DApp/repo revert <commit 3> 2dfdc104 0afafd6e` on the task branch. The Cowork commits are independent of these.

## Remaining risks or uncertainties
- The guard also applies to CF-001 under C3. No corpus case shows a CF-001 PASS lost (no PASS -> FAIL), but no unit test pins CF-001 specifically. The task asked for MF-001 tests only.
- CSV-126 now ends on RM-001 (rich_mixture) instead of MF-001. It is still a fault_family FAIL against its ecu_fault oracle. The next C3 work may want to look at it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 079cc24d..HEAD   (before commit 3)
ab89212f audit: T-AUD-580 accept
54b3f0e3 T-AUD-580: relabel slice 3/5 (8 ERR-* oracles); yardstick AUD580; T-AUD-584 widened, T-AUD-585 registered (Cowork inline)
2dfdc104 chore(T-AUD-583): resync comlab-code register after C3 guard (27 moved, 0 changed, 0 gone)
53212e0f audit: T-AUD-579 accept
461acd57 T-AUD-579: relabel slice 2/5 (25 ERR-* oracles -> registry ids); yardstick AUD579; register T-AUD-584 (Cowork inline)
0afafd6e fix(T-AUD-583): C3 reference fault prunes MF-001/CF-001 without own strong evidence
a1d5de1d audit: T-AUD-578 accept
60ae126e T-AUD-578: relabel slice 1/5 (26 ERR-* oracles -> registry ids); yardstick AUD578 (Cowork inline)
```
This row's commits are 0afafd6e, 2dfdc104 and commit 3 (note + result). The rest are Cowork's.
