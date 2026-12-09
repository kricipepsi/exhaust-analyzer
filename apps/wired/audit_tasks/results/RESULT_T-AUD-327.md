# Result

## Status
completed

## Summary
`_c4_signal_state` now splits PERSIST_BIAS / PERSIST_LEAN on the measured propane response alone (`> -15.0` bias, `<= -15.0` lean). When no propane value is present, it returns ABSTAIN. The downstream O2 voltage gates (`> 0.7`, `<= 0.4`) and the `ds_o2` / `propane` 0.0 defaults are gone (R1). SF-006 lost its `o2_downstream ge 0.6` evidence entry (R2). Three tests that pinned the old gates are updated (R3), and a new 5-case test file (R4) is red on base (4 failed, 1 passed) and green now. The v7 corpus counts are unchanged (86 / 169).

## Files changed
- `labs/comlab/registry/integration_shim.py` (R1)
- `labs/comlab/registry/rules/sensor_fault.json` (R2, 8 lines removed, LF and `\u00a7` escapes kept)
- `apps/wired/v7/tests/test_c4_signal_commit.py` (R3: case 6 drops `propane_trim_shift_pct=-10.0`)
- `labs/comlab/registry/tests/test_sensor_fault_rules.py` (R3: `test_o2_downstream_evidence` → `test_sf006_no_downstream_voltage_gate`)
- `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py` (R3: two comments only)
- `apps/wired/v7/tests/test_t_aud_327_c4_propane.py` (NEW, R4)
- `apps/wired/audit_tasks/progress_notes/T-AUD-327.md`, this RESULT

## Commands executed
First action, Preconditions, Verification steps 1-7 (as written in the task) on base and after; red-gate run of the new test on base code; `py_compile`, `py -m ruff check` (per file, now vs `git show HEAD:<f>`), `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <5 files>`, deployed-layout import sanity, `audit/tools/isolation.py`. Details in the progress note.

## Validation evidence
- Base (P1/P3): comlab `980 passed, 5 skipped`; wired `256 passed`; ui `138 passed`; corpus `86` / `169`.
- After: step 1 `980 passed, 5 skipped in 9.33s`; step 2 `261 passed in 29.97s` (256 + 5 new); step 3 `138 passed in 10.68s`; step 4 `5 passed in 0.34s`; step 5 `fault_family : 86 failures`, `fault_code : 169 failures`; step 6 `0`; step 7 `0`.
- Previous decisive failure is gone: `grep -c "ds_o2 > 0.7"` was `1`, now step 6 prints `0`. The new tests went from `4 failed, 1 passed` (base) to `5 passed`.
- `git status --porcelain` after the commits: empty (case_library.html restored after step 1).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | steps 1-3: 980/5 (new tests are under apps/wired, so comlab stays 980), 261, 138; step 4 `5 passed` |
| 2 | MET | step 5: 86 / 169 |
| 3 | MET | step 6 `0`, step 7 `0` |
| 4 | MET | `test_c4_signal_commit.py` `4 passed` (cases 4, 5 unchanged); `test_t_aud_110_override_dtc_gating.py` + `test_sensor_fault_rules.py` `48 passed`; T-AUD-111 passes inside step 1 |
| 5 | MET | `git log --oneline audit-T-AUD-329..HEAD` below; only Files-to-touch paths; `git status --porcelain` empty |

## Decisions the task did not specify
- New test file uses one parametrized test with a `_obs` helper that drops `None` values, so "absent" means the key is not in `obd_pids` (as in the real `_Observation`).
- `# noqa: E402` on the two post-`sys.path` imports of the new file, matching nine neighbours in `apps/wired/v7/tests`.
- The replacement test asserts SF-006 appears exactly once, then checks that no SF-006 `obd_evidence` pid is `o2_downstream`.
- The SF-006 `source_wiki_refs` entry `OBD_VOCABULARY §12.1` is kept (R2: "Nothing else in SF-006 changes"). No evidence entry cites it now. Cowork can decide whether to drop it.

## Pre-existing changes preserved
None existed (clean tree at First action). The 10 ruff findings and 1 pyright error in `test_c4_signal_commit.py` were there before this task and are left as they were (base count 10 = now 10; the pyright error is at line 30, the same line as ruff F821 on base).

## Rollback
`git -C C:/4DApp/repo revert <commits>` on `audit-T-AUD-327`, or reset the branch to `audit-T-AUD-329` (f5ae4147). Nothing is pushed.

## Remaining risks or uncertainties
- Behaviour change outside the corpus: any input with a downstream O2 value but no propane value now gives ABSTAIN where it used to give PERSIST_BIAS (from the 0.0 default). This is R1's intent. The 11 C4 corpus cases all carry propane, so P3 does not exercise it.

## Branch and log
`git -C repo branch --show-current` → `audit-T-AUD-327`

`git -C repo log --oneline audit-T-AUD-329..HEAD` (at 2026-12-09T21:08:04Z, before the commit that adds this paste):
```
f4798457 docs(T-AUD-327): progress note and result
cf79ff68 fix(T-AUD-327): C4 bias/lean on propane response only; drop SF-006 o2_downstream gate
```
A third commit, `docs(T-AUD-327): RESULT branch/log paste`, adds only this section to this file.
