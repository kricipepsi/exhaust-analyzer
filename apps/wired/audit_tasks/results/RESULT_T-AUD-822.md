# Result

## Status
completed

## Summary
`_P030X_RE` in `labs/comlab/comlab/core/fault_atlas_router.py:37` changed from `^P030[0-9]$` to `^P03(?:0[0-9]|1[0-2])$`.
A flashing MIL with P0310-P0312 now gets the catalyst-damage override (CRITICAL_IMMEDIATE_STOP). P0313 and higher do not
match. Probe D9 changes from REPRO to NOREPRO. A new unit test covers the R2 cases and fails on BASE and on the `P03\d\d` mutant.

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py` (line 37, `_P030X_RE` only) — commit 8f1fd7f7
- `labs/comlab/tests/unit/test_t_aud_671_d9_p031x_regex.py` (new, 6 parametrised cases) — commit 8f1fd7f7
- `apps/wired/audit_tasks/progress_notes/T-AUD-822.md` (new) — commit 2
- `apps/wired/audit_tasks/progress_notes/T-AUD-822.blocker.json` (new, soft-only record; authorised by the header) — commit 2
- `apps/wired/audit_tasks/results/RESULT_T-AUD-822.md` (this file) — commit 2

## Commands executed
- First action, Preconditions and Verification steps 1-3 on BASE 2327b7f4 (outputs in the note § Baseline).
- `pytest tests/unit/test_t_aud_671_d9_p031x_regex.py` on BASE (red), after the fix (green), and on the `^P03\d\d$` mutant (red).
- Verification steps 1-3 after the fix; `py_compile -W error`, `ruff check`, `ruff check --select S`, pyright, the deployed-layout import, and `audit/tools/isolation.py`.
- Blocker validator: `validate_blocker_record.py .../T-AUD-822.blocker.json` → `OK`.

## Validation evidence
- Step 1 base: `REPRO D9 P0310+mil_flashing severity='WARNING_DEGRADED_PERFORMANCE' vs 'CRITICAL_IMMEDIATE_STOP' (same as P0301)`; after: `NOREPRO D9 P0310='CRITICAL_IMMEDIATE_STOP' P0301='CRITICAL_IMMEDIATE_STOP'`.
- Step 2 base: `1161 passed, 5 skipped`; after: `1167 passed, 5 skipped in 12.95s` (+6 new; no failed, no error).
- New test on BASE: `FAILED ...::test_misfire_codes_match[P0310]`, `FAILED ...::test_misfire_codes_match[P0312]`, `2 failed, 4 passed`.
- Mutant `^P03\d\d$`: `FAILED ...::test_out_of_range_codes_do_not_match[P0313]`, `...[P0320]`, `2 failed, 4 passed`.
- Gates: ruff `All checks passed!`; pyright `0 errors, 0 warnings, 0 informations`; `import ok`; isolation `violations: 0`.
  `ruff --select S`: 2× S101 (pytest `assert`), the same as sibling tests. `baseline.sh`: NOT RUN (not in the task's Verification).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D9`; step 2 `1167 passed, 5 skipped` = measured base 1161 + 6 new; step 3 shows no file of this row after commit 2 (parallel-row files only) |
| 2 | MET | New test red on BASE on P0310/P0312 (R1 reason); red on the R2 mutant on P0320 (and P0313) |
| 3 | MET (with note) | `git show --stat 8f1fd7f7` and commit 2 list only the Files-to-touch paths plus the header-authorised blocker JSON. `git diff 2327b7f4 --stat` also lists Cowork commits a7d46e01..51eedac1 (PROGRESS.md, DISPATCH.md, T-AUD-810 files), which were made on the shared branch after BASE and are not this row's |

## Decisions the task did not specify
- Base suite count: used the measured 1161, not the spec's 1150 (soft STATE-MISMATCH, `T-AUD-822.blocker.json`).
- Regex form `^P03(?:0[0-9]|1[0-2])$`, non-capturing group; rejected `^P03[01][0-9]$` because it matches P0313-P0319.
- The blocker JSON is committed in commit 2 together with the note (precedent: T-AUD-814 commit 516b3f70).
- Test docstring is a raw string, so the cited mutant `P03\d\d` raises no SyntaxWarning.

## Pre-existing changes preserved
Parallel-row files, untouched: `apps/wired/audit_tasks/progress_notes/T-AUD-805.md`, `T-AUD-810.md`, `T-AUD-810.blocker.json`.
`labs/gaslab/gaslab/rule_engine.py` and `labs/gaslab/tests/unit/test_t_aud_673_d3_specificity_normalised.py` appeared and
then left the status during the session. I did not touch them.

## Rollback
`git -C repo revert <commit 2> 8f1fd7f7` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The override still has no `has_catalyst` gate (T-AUD-823, out of scope).
- The shared-branch criterion 3 diff includes Cowork commits; see Criteria row 3.

## Branch and log (taken before commit 2; commit 2 adds only the note, blocker JSON and this file)
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2327b7f4..HEAD
8f1fd7f7 fix(T-AUD-822): _P030X_RE matches P0300-P0312 so P0310-P0312 get the cat override (T-AUD-671 D9)
51eedac1 audit: DISPATCH regenerated (810 approved)
9be2bdb3 audit: T-AUD-810 plan correction 01 file; header plan APPROVED
4f4a0152 audit: T-AUD-810 plan approved (Codex REDESIGN overruled, rulings in task file)
a7d46e01 ledger: T-AUD-814 accepted (score 4; B64 correction, B67 soft upheld)
```
