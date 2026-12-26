# Result

## Status
completed

## Summary
A no-start complaint now reaches COMLab as `will_not_start` when Tier 1 or Tier 2 is blank, when DNA is unticked, and when the
engine state is `Cranking`. `No crank` or `Fast crank` with `Running` is a `triage_engine_state` field warning.

Two points for review:
1. **v7 prints `125/270` on the live branch, not the 128 measured at BASE. This row does not cause it.** BASE plus only this
   row's code gives `128/270`. The drop comes from the T-AUD-1331 decoder change (17 corpus cases move, all on VIN
   `WBA4W9C5ZLYYYYYYY`).
2. **Narrowing 1 needed one more condition** (soft finding, `progress_notes/T-AUD-1304.blocker.json`). The untouched radios map
   to `always` and `running`, so the literal condition would send a triage from an untouched form and fail an existing ui test.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement (First action to end of verification) | `2026-12-26T23:19:22Z` | `2026-12-26T23:38:06Z` | 18.7 | ABSENT |

## Files changed
- `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py` (R1)
- `apps/wired/tests/test_t_aud_1304_one_engine_state.py` (new, 14 cases)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv`, `claims_rest.csv`, `crosscheck_wired.csv` (R3)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1304.md` and `.blocker.json`, and this file

No existing test was changed.

## Commands executed
- `### First action ###`, `### Preconditions ###`, and Verification steps 1-6 on BASE and after.
- The new test on the BASE code (red), and with the `cranking` hunk removed in memory.
- `resync_register.py --register rest-code --base 5199677f --apply`: `moved 21 changed 0 gone 0`. `check_code_claims.py --group rest`.
- ruff, ruff `--select S`, pyright, the deployed-layout import, `audit/tools/isolation.py`.
- v7 with HEAD's `composition.py`, and on a BASE export plus this row's code. The v7 corpus with the BASE GASLab ontology and with the BASE vinlab decoder functions.

## Validation evidence
| step | BASE `5199677f` | after |
|---|---|---|
| 1 new test | `no tests ran` | `14 passed` |
| 2 ui | `214 passed` | `214 passed` |
| 3 wired | `391 passed` | `405 passed` |
| 4 v7 | `128/270` | live branch `125/270`; BASE plus this row's code `128/270` |
| 5 sweep | `49 passed` | `49 passed` |
| 6 status | T-AUD-1331's note and blocker record | this row's records (committed last); T-AUD-1317's note and blocker record |

New test on the BASE code: `11 failed, 3 passed`. The `ValidationError`, `OPTIMAL_HEALTH` and `ERR-ABORT-001` answers are gone
after the change.

Cranking hunk removed: `2 failed, 12 passed`:
```
FAILED tests/test_t_aud_1304_one_engine_state.py::test_cranking_with_no_spark_gas_is_a_no_start[basic]
FAILED tests/test_t_aud_1304_one_engine_state.py::test_cranking_with_no_spark_gas_is_a_no_start[full_decode]
E   AssertionError: assert 'ERR-ABORT-001' == 'NS-001'
```

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `14 passed`; without the cranking hunk only the "Cranking, no-spark gas" case fails (removed in memory, not in a scratch copy) |
| 2 | MET | ui 214 = 214; wired 405 = 391 + 14; no `failed`; no existing test changed |
| 3 | MET for this row's change; the live count differs | BASE export plus this row: `128/270`. Live: `125/270` with and without this change, 0 of 314 verdicts moved |
| 4 | MET | `49 passed`; `CLAIMS OK group=rest candidates 402 covered claims 444` |
| 5 | MET for this row's commits | `git show --stat` of `a36045e9` and `a1954643` lists only authorised paths. `git diff 5199677f --stat` also lists the parallel rows' files, because the branch is shared |

## Decisions the task did not specify
- No triage is sent when DNA is unticked and the mapped values are exactly the two default radios (`UNTOUCHED_TRIAGE`). This keeps `test_t_aud_780_d5_symptom_without_dna.py::test_c_no_symptom_without_dna_no_triage` unchanged. With DNA ticked, the defaults are still sent, as on BASE.
- The hunk was removed in memory because `impl_guard` refuses a Write outside `### Files to touch ###`.
- The verdict cases of R2 run in both modes of the report (no VIN, and the full decode `VF7SA5FR8AW511081`).
- The input echo shows the raw form value (`cranking`), not the normalised one.
- The `.blocker.json` is committed with the note, as the header authorises that write.

## Pre-existing changes preserved
Files of the parallel rows T-AUD-1331, T-AUD-1334, T-AUD-1323 and T-AUD-1317 appeared during the session. None was edited or
committed here; each commit names its paths.

Branch and log (`git branch --show-current`; this row's lines of `git log --oneline 5199677f..HEAD`, before the records commit):
```
audit-T-AUD-fixes-20261211
a1954643 chore(T-AUD-1304): rest-code register resync (21 moved)
a36045e9 fix(T-AUD-1304): one engine-state decision, a no-start complaint reaches COMLab as a no-start however the form was filled
```
The other lines in that range belong to the parallel rows and Cowork. The records commit holds this file, so its sha is not listed.

## Rollback
`git revert a1954643 a36045e9` on the task branch.

## Remaining risks or uncertainties
- A direct COMLab caller that sends `cranking` still gets no GASLab suppression (narrowing 3, T-AUD-1341).
- `audit/tools/baseline.sh` was NOT RUN; the task does not ask for it.
- Two throwaway exports remain: `C:/4DApp/recheck/t1304_impl` and `C:/4DApp/recheck/t1304_impl_base`.
