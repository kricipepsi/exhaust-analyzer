# Result

## Status
completed

## Summary
Slice S02 (28 v6 cases, ECU-001 .. YAML-TC21) audited for viability. Verdict counts: **0 VIABLE, 0 FIX, 28 DROP**.
`S02.csv` holds only the v7 header (75 columns). Grounds:
- 22 cases (TC-*, PDF-HI-*, PDF-4G-*, RULE-*, YAML-TC*) have no source document under the three R3 roots that states
  their values and expected answer. The only hits are `casesextra/Vol6.md` (era table) and suite reports derived from
  the CSV.
- ECU-002, -003, -008, -009: the matching `library/cases/cases_petrol.html` card contradicts the row (separate band
  or opposite direction), or the sample is impossible (ECU-008 `G_VALIDITY=FAIL`, 20.02).
- ECU-007: rpm missing, and the family would need a FIX (`misfire` → `ecu_fault`).
- ECU-001: its only defect is the blank `rpm`. Every gas, trim, λ and DTC value fits card `ECU_001`.
- All 24 OBD cases: `O_REQUIRED=FAIL (missing: rpm)`. Under T-AUD-845 the OBD frame is rejected. Neither the ruling
  nor any source states the moved expected values or an rpm, so that is not a FIX.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S02.md` (created; commit `18e1eee5`, count fix `f3f8525a`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S02.csv` (created, header only; commit `18e1eee5`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-939.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-939.md` (this file; commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → clean,
  `audit-T-AUD-fixes-20261211`, BASE `53eadc15`. Preconditions → `checked`.
- Verification steps 1-4 (task `### Verification ###`), before and after.
- Source search: `grep -rlF --exclude='*.csv*'` under `D:/4DLab/TestSuite`, `D:/4DLab/library`,
  `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra` for case ids, v6 top-fault names, description phrases and
  distinctive values. The search terms are listed in the progress note.
- `find D:/4DLab -maxdepth 6 -iname 'diag*.md' ...`: no `diag.md` (cited by the TC-011/021 descriptions).
- v6 rows read with a `csv.DictReader` one-liner. `cases_petrol.html` text was extracted to
  `C:/4DApp/recheck/cases_petrol.txt` (throwaway).

## Validation evidence
- Step 1: 28 check lines, then `28` (base and after).
- Step 2: base `S02.md missing` (exit 1); after `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` (exit 0).
- Step 3: `0` / `exit 0`. The header-only CSV has no data rows, so `grep -c` prints `0`. The task expected no output
  here; see Decisions.
- Step 4: after commit 2, see below. Before it, only untracked notes and results of T-AUD-938/939/940.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-states above. Step 4 is in the progress note and the final `git status --porcelain` below. |
| 2 | MET | `git show --stat 18e1eee5 f3f8525a`: only `slices/S02.md`, `slices/S02.csv`. Commit 2 adds only the note and this RESULT. |

## Decisions the task did not specify
- **Blank `rpm` is DROP, not FIX.** No source states an rpm. Filling it from `vin_idle_rpm_low` would invent a
  measurement. ECU-001 is marked in `S02.md` as "only defect: rpm" so that a later rpm policy can reopen it.
- **Source mapping by fault.** ECU-002 and ECU-003 map to cards `ECU_003` and `ECU_004` by fault (the SPEC (f)
  overlap column, `SPEC.md:509-510`), not by id. Card `ECU_002` is a different fault (False Rich).
- **Trust of the ECU cards.** I recorded `primary-cited` (the file's SPEC (f) class), but the ECU cards themselves
  carry no `source-cite`. The first cited card is `REAL_001`, `cases_petrol.html:1928`. If a case relied on such a
  card for VIABLE, it would need a second source.
- **DROP without a source.** For a DROP with no document, `source_path` is `none found` and `source_trust` is `-`.
- **Step 3 output.** A header-only CSV prints `0` and `exit 0`, not "no output". I took this as the intended pass.
- **Expected confidence bounds.** No source states them. I did not use this as a verdict ground, because every case
  already drops on a stronger ground.

## Pre-existing changes preserved
Untracked files of the parallel rows were left alone: `progress_notes/T-AUD-938.md`, `progress_notes/T-AUD-940.md`,
`results/RESULT_T-AUD-940.md`. The parallel commits `51301042` (T-AUD-938, S01) and `997fa3f2` (T-AUD-940, S03) are
on the same branch, interleaved with this row's commits. They are not mine.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for this row's two commits on the task branch. Each commit touches only this
row's files.

## Remaining risks or uncertainties
- If Cowork rules that a blank `rpm` can be filled (for example from the VIN idle speed), ECU-001 becomes VIABLE on
  card `ECU_001`, apart from the confidence bounds that no source states. The other 27 verdicts stand on separate
  grounds.
- The source search used text grep. A source held only as PDF or image (for example the "PDF-HI" origin) would not
  be found. `High Idle Gas Readings for Faults.pdf` has `.md`/`.txt` siblings, and they hold only `GAS-*` profiles.

## Findings
- `SPEC.md:400` names the S02 row "T-AUD-937 viability S02". The row is T-AUD-939 (the ids were assigned at
  registration). This is cosmetic.
- v6 descriptions claim corrections with no source: PDF-HI-007 (λ 1.052→1.221), PDF-HI-008 (λ 1.04→1.238), TC-011
  (λ 1.18→1.271). The PDF-4G-02/03/04 descriptions give a "calc λ" (0.920/0.945/1.133) that differs from their own
  `lambda_analyser` (0.9474/0.9116/1.106).
- The `obd_lambda=0.0` sentinel on 12 S02 PDF/RULE rows is out of range under T-AUD-931.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 53eadc15..HEAD
f3f8525a audit(T-AUD-939): S02.md header count of OBD cases is 24, not 22
98395a34 docs(T-AUD-938): correct RESULT criterion 2 evidence for the shared branch
ceede116 docs(T-AUD-940): paste branch and log into RESULT
e735e120 docs(T-AUD-938): progress note and RESULT
e4bfa143 docs(T-AUD-940): progress note and RESULT for S03 viability
18e1eee5 audit(T-AUD-939): S02 viability verdicts (28 DROP) and header-only v7 CSV
51301042 audit(T-AUD-938): S01 viability verdicts (28 DROP) and header-only S01.csv
997fa3f2 audit(T-AUD-940): S03 viability verdicts (28 DROP) and header-only S03.csv
```
This row: `18e1eee5`, `f3f8525a`, then commit 2 (note and RESULT); the rest are T-AUD-938/940. Its sha is in the final report.
