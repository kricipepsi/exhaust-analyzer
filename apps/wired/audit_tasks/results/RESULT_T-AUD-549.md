# Result

## Status
blocked

## Summary
Hand-back 2 (hard, R8 and stop (c)). On redispatch I applied the saved patch and plan correction 2. The gaslab suite
is green: `289 passed, 3 skipped, 4 deselected`. The euro_2 test from hand-back 1 now passes. But Verification step 3
now fails 1 test: `apps/wired/tests/test_oil_cases.py::test_oil_cases_route_to_expected_faults` (`MF-001` != `MW-009`).
The cause: fixture `apps/wired/tests/fixtures/oil_cases/MW-009.json` has Table A #9's old gas values (O2 1.8 / 0.4).
The survey moves those values only in the gaslab unit test. The fix is outside `### Files to touch ###`, and the
survey does not list it. In memory (no file write), O2 0.65 / 0.15 restores MW-009.
Record: `apps/wired/audit_tasks/progress_notes/T-AUD-549.blocker.02.json` (validator OK; prior record
`T-AUD-549.blocker.json`). The work is saved as a patch and the tree is back at base. No commit was made.

## Files changed
- `apps/wired/audit_tasks/progress_notes/T-AUD-549.md` (updated, untracked)
- `apps/wired/audit_tasks/progress_notes/T-AUD-549.blocker.02.json` (CREATE, header-authorised, untracked)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-549.md` (rewritten, untracked)
- No code or test file is changed in the tree. Full 10-file diff, correction 2 included:
  `C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch` (sha256 prefix 3fb4930fdf66b31b; `git apply --check` clean on
  cc1ae07d).

## Commands executed
- First action: branch `audit-T-AUD-fixes-20261211`, HEAD `cc1ae07d`, P1 line 22, P0 line 24.
  `git diff --stat d23a4242 cc1ae07d` lists only task docs.
- gaslab base rerun; `git apply wip_r1_r5.patch` (digest f53801ca3bb85f6b); correction 2 edit (Python, LF kept).
- Verification steps 1, 2, 3, 4 and 5; `resync_register.py --register gaslab-code --base cc1ae07d` (dry run only).
- py_compile, `py -m ruff check`, `py -m ruff check --select S` on the 10 files.
- Revert-the-code-only check of `tests/test_oil_cases.py`; in-memory MW-009 check with o2 0.65 / o2_high 0.15.
- `git diff > wip_r1_r5_c2.patch`, `git restore` on the 10 files, `git apply --check`.
- `validate_blocker_record.py` → `OK`.

## Validation evidence
- Base: gaslab `286 passed, 3 skipped, 4 deselected` (= P2). Hand-back 1 recorded the other base values: comlab
  `1057 passed, 5 skipped`, wired `212 passed`, four CLAIMS OK, OK facts.
- With the patch:
  - step 1: `289 passed, 3 skipped, 4 deselected`;
  - step 2: `1057 passed, 5 skipped`;
  - step 3: `1 failed, 211 passed` (`assert 'MF-001' == 'MW-009'`). With only the code reverted: `4 passed`.
- R1 λ: MW-009 idle (720, 0.07, 13.5, 1.8, 50) 1.0575 and high (130, 0.07, 14.5, 0.4, 50) 1.0119. With O2 0.65 / 0.15:
  0.9998 / 0.9999. The euro_2 test: high 0.8614 and idle 0.8709.
- Per-dimension counts (step 4), base `20261211_222012` → after `20261211_223208`:

| dimension | before | after |
|---|---|---|
| fault_family | 85 | 86 |
| fault_code | 149 | 149 |
| state | 7 | 7 |
| confidence | 112 | 111 |
| perception_gap | 75 | 67 |
| demotion_note_contains | 5 | 5 |

- Step 5: `compared 314`. 45 cases moved: era1_011, era1_015, era2_002, era2_008, era3_003, CASE-033, CASE-045,
  CASE-048, CSV-041, CSV-117, CSV-118, ECU-001, EXP-N002, EXP-N005, EXP-N007, EXP-N014, EXP-N015, EXP-N017, EXP-N021,
  EXP-N023, EXP-N026, EXP-N028, EXP-N030, EXT-209, EXT-210, EXT-211, EXT-221, EXT-223, EXT-227, EXT-240, MECH-005,
  PDF-4G-04, PDF-HI-001, TC-021, YAML-CSV41, YAML-PDF_4G_04, YAML-PDF_HI_001, YAML-PDF_HI_002, YAML-PDF_HI_006,
  YAML-TC21, case_001, case_008, case_016, case_023, case_044. The full lines (family and outcome) are in
  `C:/4DApp/recheck/T-AUD-549/step5_after_c2.txt`. era3_003 and EXP-N026 moved, as expected.
- Register dry run: `moved 68 changed 3 gone 0`. CHANGED K0005, K0010 and K0012 are all in `brettschneider.py` /
  `contracts.py`. K0005 re-keys onto the comment line `# Water term: ...`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | R5 tests: red on base (hand-back 1), green with the patch. Steps 1 and 2 pass, but step 3 has 1 failure (MW-009). |
| 2 | NOT MET | All 19 + R3 pass with the patch (289 passed). Not in the tree: the patch is reverted. |
| 3 | NOT RUN | No commit. The patch touches only contracts.py, brettschneider.py, rule_engine.py and `__init__.py` under `labs/gaslab/gaslab`. |
| 4 | MET (provisional) | The counts and the 45 moved cases are above, from the patched tree. Rerun owed after the MW-009 ruling. |
| 5 | NOT RUN | Register not applied; the dry run is clean under R8. |
| 6 | MET | `git diff cc1ae07d --stat -- apps/wired/v7/data` prints nothing. |

## Decisions the task did not specify
- BASE for this round is `cc1ae07d`. Its code is the same as d23a4242, so BASE_RUN `20261211_222012` is kept.
- In the kept Euro 2 sentence, I changed "HC 517" to "HC 1150" to match the corrected reading.
- I ran steps 4-5 and the register dry run after the stop, with no tracked write, so that this one hand-back lists
  every defect. No further defect was found.
- I restored the tree to base again, so parallel rows on the shared branch do not run against uncommitted R1 code.

## Pre-existing changes preserved
Untracked note, record and RESULT of this row only. Nothing else was touched.

## Rollback
Nothing to roll back in git. To resume: `git apply C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch` on cc1ae07d. Then
edit MW-009.json `o2` 1.8 → 0.65 and `o2_high` 0.4 → 0.15 (if Cowork rules so). Then continue at commit 1.

## Remaining risks or uncertainties
- pyright on the 4 code files is NOT RUN (output not captured). It is owed at resume.
- K0005 re-keys from the old λ line to a comment line. Check the claim's text at `--apply`.
- Other `apps/wired/tests/fixtures/oil_cases/*.json` (MW-001/002/003/008) still pass under R1. I did not check
  whether they pass for their intended reason.

Branch: `audit-T-AUD-fixes-20261211` (no commit; HEAD `cc1ae07d`).
