# Result

## Status
completed

## Summary
The COMLab narrowband O2 gates now follow the OBDLab wiki zones (R1): SF-001 `o2_voltage gt 0.6`, SF-002 `lt 0.4`, and
the SF-003 stuck-rich gate `gt 0.85`. The SF-003 description, the two `global_fault_registry.json` texts and the KG
remediation text now say `0.85 V`. The pin in T-COMA-15 now holds `gt`/`lt`. The new test
`test_t_aud_61_o2_voltage_thresholds.py` went from 4 failed to 4 passed. The pinned suites equal P2, and the corpus
is unchanged (`changed 0 of 314`).

## Files changed
- `repo/labs/comlab/registry/rules/sensor_fault.json` (SF-001, SF-002, SF-003 rows; SF-003 description)
- `repo/labs/comlab/comlab/config/global_fault_registry.json` (2 texts)
- `repo/labs/comlab/comlab/config/kg/sensor_fault.json` (1 text)
- `repo/apps/wired/tests/test_t_coma_15_o2_bias_direction.py` (parameters, docstring)
- `repo/apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py` (new, copied unchanged)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-61.md`, this RESULT
- `C:/4DApp/recheck/T-AUD-61/after.json` (runtime output of step 3, outside the clone)

## Commands executed
- First action and Preconditions (as in the task): `fix/T-AUD-61`, empty porcelain, `rehearsal`, `checked`, no `MISSING`.
- Base derivation: python one-liner over `RegistryV2Router().rules` from `labs/comlab`; `grep -c '0.85 V'` and
  `grep -o '> 0.7 V\|> 0.80 V'` over the three JSON files.
- `cp C:/4DApp/recheck/T-AUD-61/test_t_aud_61_o2_voltage_thresholds.py apps/wired/tests/`, then pytest on it (red).
- `git apply --check` then `git apply C:/4DApp/recheck/T-AUD-61/rehearsal.patch`.
- `py -m ruff check` on the two test files.
- Verification steps 1-4, exactly as written in the task.
- `git add <5 paths>`; `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "fix(T-AUD-61): …"`.

## Validation evidence
- Base: new test `4 failed in 0.45s`.
- Step 1: `510 passed, 5 skipped in 2.32s`; `614 passed in 11.63s`; `case_library.html` restored.
- Step 2: `193 passed in 8.26s`; `4 passed in 0.34s`.
- Step 3: `changed 0 of 314`; `family accuracy 224 of 314 (before 224)`; `gained 0 lost 0`.
- Step 4: no output. The full diff against `rehearsal.patch` exits 0. `cmp` shows the test copy is identical.
- ruff: `All checks passed!`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 output above equals P2 |
| 2 | MET | Step 4 printed nothing (grep exit 1); full `diff` exit 0 |
| 3 | MET | `34f5515` on `fix/T-AUD-61` holds the 5 R2 files; the note and RESULT are in a following commit; `git status --porcelain` is empty after it |

## Decisions the task did not specify
- Criterion 3 says "six files of R2", but R2 lists five. I committed the five R2 files as one commit. The progress note
  and this RESULT went in a second commit, so that the porcelain is empty, as T-AUD-60 did (`f98a145`). I read this as
  a count slip, not a stop, and wrote no blocker JSON.
- I applied the edits with `git apply rehearsal.patch` and did not hand-edit them. This keeps R3 (in place, no
  re-serialisation, LF kept) by construction.

## Pre-existing changes preserved
None existed: the starting porcelain was empty.

## Rollback
`git -C C:/4DApp/repo revert 34f5515` (or reset `fix/T-AUD-61` to `2d67360` on the task branch only).

## Remaining risks or uncertainties
- No corpus case reaches these gates at the new values (P2), so the corpus does not exercise the behaviour change. Only
  the unit tests do.
- OBDLab's own zone boundary (P106) is out of scope and unchanged.
- Not pushed: Cowork pushes.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-61
$ git -C repo log --oneline fix/T-AUD-60..HEAD
<this note/RESULT commit> docs(T-AUD-61): progress note and RESULT
34f5515 fix(T-AUD-61): COMLab O2 voltage gates follow the OBDLab wiki zones (SF-001 >0.6, SF-002 <0.4, SF-003 >0.85; stuck-rich texts 0.85 V)
2d67360 T-AUD-61: dispatch header; check fixes
c102c2b T-AUD-61: G1a COMLab O2 gates spec (rehearsed); T-AUD-104 registered (P106)
```
The first line is the commit that contains this file, so its hash cannot appear here. `c102c2b` and `2d67360` are
Cowork's spec commits, which were already on the branch at the start.
