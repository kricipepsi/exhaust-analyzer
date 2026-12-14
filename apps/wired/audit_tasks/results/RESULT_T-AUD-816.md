# Result

## Status
blocked

## Summary
HARD hand-back, class CONTRADICTION. R1 adds `ect_c lt 120` to NF-001 as a GATING row. A missing PID never satisfies an
OBD row (`integration_shim.py:708`), so NF-001 can no longer fire without a coolant temperature. With R1 applied, probe D3
prints `NOREPRO D3`, but the registry suite gives `3 failed, 738 passed, 5 skipped`. Three existing tests score NF-001 with
no ECT. Verification step 2 requires no `failed`, and the fix is outside `### Files to touch ###` and needs a domain
ruling: should a clean gas-only session still get no-fault? The R1 diff and the new test are archived; the clone is at BASE
for code. Details: `progress_notes/T-AUD-816.md` § Blocked, record `progress_notes/T-AUD-816.blocker.json` (validator `OK`).

## Files changed
- `apps/wired/audit_tasks/progress_notes/T-AUD-816.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-816.blocker.json` (CREATE, authorised by the header)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-816.md` (CREATE)
- `labs/comlab/registry/rules/no_fault.json`: edited, then restored with `git restore` (no net change)
- Archived outside the clone: `C:/4DApp/recheck/T-AUD-816/no_fault.json.diff`, `C:/4DApp/recheck/T-AUD-816/test_t_aud_776_d3_nf001_ect.py`

## Commands executed
- First action, Preconditions, Verification steps 1-4 on BASE `28f4b1e9`.
- `grep -n CRITICAL_OVERHEAT labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md` → line 763, `≥ 120°C`.
- `pytest -q tests/test_t_aud_776_d3_nf001_ect.py` on BASE (red gate).
- Verification steps 1-4 with R1 applied.
- `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-816.blocker.json` → `OK`.

## Validation evidence
- BASE step 1: `REPRO D3 ECT 120 degC, MIL only -> NF-001 0.93 vs a cooling-system fault (...)`.
- BASE step 2: `739 passed, 5 skipped in 5.08s` (task says 728; see Decisions).
- Red gate on BASE: test (a) `AssertionError: assert 0.93 is None`; `1 failed, 1 passed`.
- After R1 step 1: `NOREPRO D3`.
- After R1 step 2: `3 failed, 738 passed, 5 skipped in 4.56s`: `test_no_fault_rules.py::test_clean_no_dtc_payload_routes_to_no_fault`,
  `test_t_aud_587_nf001_trim_cf002_c2.py::test_nf001_kept_without_trim_or_with_small_trim`,
  `test_t_aud_776_d1_nf_only_codes.py::test_b_nf001_fires_without_dtc_on_clean_gas`. All three have no `ect_c` in their input.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Step 1 met after R1 (`NOREPRO D3`); step 2 not met (`3 failed`). Code rolled back. |
| 2 | MET | New test (a) fails on BASE with `assert 0.93 is None` (test archived, not committed). |
| 3 | MET | My one commit `a7847808` touches only this row's note, record and result (`git show --stat a7847808`). `git diff 28f4b1e9 --stat` also lists `PROGRESS.md` and a T-AUD-808 task file: these come from Cowork's commits `5f0769af`, `26b3102b`, `90a8d556`, landed during this session. |

Mutant check (operator `le`): NOT RUN, stopped at the hard finding.
ruff/pyright on the test file: NOT RUN, same reason.

## Decisions the task did not specify
- Base suite count taken as 739, not 728 (rows T-AUD-815/817/819 added tests). Soft finding in the record.
- After the hard stop, I rolled back `no_fault.json` and moved the new test to `C:/4DApp/recheck/T-AUD-816/`, so the
  shared branch stays green for parallel rows. Restore with `git apply` and a copy.
- Committed only the note, the record and this result (Deliverable 2). No code commit.

## Pre-existing changes preserved
`?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json` and `?? apps/wired/audit_tasks/progress_notes/T-AUD-824.md`
(parallel row): untouched.

## Rollback
`git revert` the docs commit on `audit-T-AUD-fixes-20261211`. No code change to undo.

## Remaining risks or uncertainties
- Option 1 (keep GATING, add ECT to the three tests) makes NF-001 need an ECT reading: gas-only sessions lose no-fault.
- Option 2 (absence-tolerant exclusion) keeps them but needs a shim or schema change.
- The ledger row stays `pending`.

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 28f4b1e9..HEAD
a7847808 docs(T-AUD-816): progress note, hard blocker record and result
90a8d556 ledger: T-AUD-819 accepted (score 4; B72 correction; Codex APPROVE)
26b3102b audit: T-AUD-808 precheck: probe base text after 803
5f0769af ledger: T-AUD-809 accepted (score 5, Codex APPROVE)
$ git diff 28f4b1e9 --stat
 apps/wired/audit_tasks/PROGRESS.md                 |  4 +-
 ..._logic_fix_persistent_lean_cosurvival_808(2).md |  2 +-
 .../progress_notes/T-AUD-816.blocker.json          | 55 +++++++++++++
 apps/wired/audit_tasks/progress_notes/T-AUD-816.md | 95 ++++++++++++++++++++++
 apps/wired/audit_tasks/results/RESULT_T-AUD-816.md | 63 ++++++++++++++
 5 files changed, 216 insertions(+), 3 deletions(-)
```
