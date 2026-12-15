# Result

## Status
completed

## Summary
Slice S03 (28 v6 cases, YAML-TC22 .. YAML-PDF_HI_002) audited for viability. **Verdict counts: VIABLE 0, FIX 0,
DROP 28.** `S03.csv` therefore holds only the v7 header (69 v6 columns + the 6 of SPEC (a)).

Why every case drops (detail per case in `testcsv_v7/slices/S03.md`):
- The YAML-TC and YAML-CSV rows convert two tables in uncited assistant text: `casesextra/diagnosingecu fault.md:1335-1350`
  and `casesextra/casesextra.md:486-505` / `diagnoseecu.md:525-533`. Both are `own-wiki-derived`, and no
  `primary-cited` second source was found.
- The tables give a result name and one score. They do not give the state, the confidence band, the family or the
  perception gap, and no S03 ruling sets them.
- v6 changed the source values: the trims in all 15 OBD CSV rows, and λ in TC37, TC47 and TC48. v6 also contradicts the
  source result: TC36, TC48, CSV1, CSV5, CSV16 and CSV100.
- All 15 OBD rows fail `O_REQUIRED` (no `rpm`; T-AUD-845). No document gives `rpm`.
- Six rows have a triangle sum > 18.0 (INVALID).
- YAML-PDF_HI_001/002 and the three YAML-RULE cases have no source document under the R3 roots. The rule premises are
  also false on the v6 values.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S03.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S03.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-940.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-940.md` (this file, commit 2)

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  → no status line, `audit-T-AUD-fixes-20261211`, `53eadc15` (BASE).
- Preconditions loop → `checked` only.
- Source search: `grep -rlI --exclude='*.csv*' -F "<pattern>" TestSuite library ARCHIVE/2026-06-06_v2restructure/casesextra`
  from `D:/4DLab`, with the patterns listed in the progress note.
- Verification steps 1-4 (exact task text), at base and after.

## Validation evidence
- Step 1 (base and after): the 28 check lines, then `28`.
- Step 2: base `S03.md missing` (exit 1). After: `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` (exit 0).
- Step 3 (after): `0` / `exit 0`. The CSV has no data row. `test -s` is true for a header-only file, so the count `0`
  prints, where the task text expected no output.
- Step 4 (after commit 1): `?? apps/wired/audit_tasks/progress_notes/T-AUD-938.md`, `?? …/T-AUD-939.md` (the
  parallel slice rows, left alone) and this row's note. After commit 2, only the two parallel notes are expected
  (see below).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-states above. Step 4 shows only the parallel rows' files after commit 2. |
| 2 | MET | `git -C repo log --name-only 53eadc15..HEAD` lists only the four Files-to-touch paths. |

## Decisions the task did not specify
- The trust class of the sources on the SPEC (f) "Not mapped" list. I applied the (f) scan criteria and classed them
  `own-wiki-derived` (progress note, assumption 1).
- `source_path` / `source_trust` for cases with no document found: `none found` / `-`. These cases have no CSV row, so
  check_slice does not read the fields.
- Common reason U: a v6 confidence band that no document or ruling sets counts as "not decided" (R3.4 DROP).
- S03.csv is written with LF line ends and no BOM.

## Pre-existing changes preserved
Untracked `progress_notes/T-AUD-938.md` and `T-AUD-939.md` (parallel rows) are not staged or edited.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> <commit-1>` on `audit-T-AUD-fixes-20261211`, or drop both commits before
Cowork merges.

## Findings
- `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md` contradicts itself on GATE_TRIANGLE. Lines 48-49 say
  14.0-17.5 VALID and 17.5-18.0 EXTERNAL_O2_SUSPECT. Line 239 says 14.0-16.0 VALID and 16.0-18.0 EXTERNAL_O2_SUSPECT.
  No S03 verdict depends on the difference: every failing sum is > 18.0. Not fixed (out of scope).
- The pre-v6 rows of TC48, CSV16 and CSV100 already had the family `invalid_input`, and
  `D:/4DLab/TestSuite/MASTER_RECON_REPORT.md:29,30,33` mapped it to `no_fault`. Their source documents name real
  faults (Air Intrusion, Mechanical_Lean_Vacuum_Leak, Severe_Intake_Restriction). So an earlier conversion overwrote
  labels that the documents decide.
- The YAML-* copies differ in value from their source rows (trims and λ), so v6 "conversion" was not a copy. Slice
  S01 (the CSV-0xx originals) may show the same drift.

## Remaining risks or uncertainties
- The search covered only the three R3 roots. A PDF-HI or RULE source outside them (for example an unparsed `.pdf`)
  would not be found. The SPEC (f) "Not mapped" files were read only where the search hit them.
- If Cowork rules that a doc's single score (for example `90`) may set a band, some CSV cases still drop on the
  missing `rpm` and the changed trims.

## Branch and log
`git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 53eadc15..HEAD` (after commit 2):
```
e4bfa143 docs(T-AUD-940): progress note and RESULT for S03 viability
18e1eee5 audit(T-AUD-939): S02 viability verdicts (28 DROP) and header-only v7 CSV
51301042 audit(T-AUD-938): S01 viability verdicts (28 DROP) and header-only S01.csv
997fa3f2 audit(T-AUD-940): S03 viability verdicts (28 DROP) and header-only S03.csv
```
This row's commits are `997fa3f2` (S03.md, S03.csv) and `e4bfa143` (note, RESULT), plus a third commit that adds
only this log section to the RESULT. The parallel slice rows T-AUD-938/939 commit on the same branch, so their commits
`51301042` and `18e1eee5` are between this row's commits. They touch only S01.* and S02.* (`git log --name-only`).
Step 4 after commit 2: `?? progress_notes/T-AUD-938.md`, `?? progress_notes/T-AUD-939.md`,
`?? results/RESULT_T-AUD-938.md`. These are all parallel-row files, left alone. There is no line for a T-AUD-940 file.
