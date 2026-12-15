# Result

## Status
completed

## Summary
Slice S12 (27 candidate cases, LIB-POISON_P .. VOL4-E14) audited for viability from the case documents and the SPEC
(c)/(g) rulings; no engine run. **Verdicts: 0 VIABLE, 1 FIX, 26 DROP.** `S12.csv` holds one row, CASE-050 (analyser
sample pump failure, all gases 0 → SAMPLE_INVALID / `no_fault` / `invalid_input`, as the accepted CASE-046/047 FIX rows).
DROP groups: 6 `cases_petrol.html` cards with no values (V); 13 Vol4 crank-no-start cases with DTC/FF/Mode $06 only
(T-AUD-831, R-OBD-PARTIAL, no gas); case_011/020/021 (no top fault in the document, competing OBD rulings, `G_LAMBDA`
FAIL on own values); EXT-239 (own values INVALID, sum 20.25); CASE-042/044 (no gas values); CASE-049 (LPG).

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S12.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S12.csv` (created, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-949.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-949.md` (created, commit 2)

## Commands executed
- First action and Preconditions as written (BASE `7f028482`, `checked`).
- R3 step 1 source search: `grep -rlE --exclude='*.csv*' <key> TestSuite library ARCHIVE/2026-06-06_v2restructure/casesextra`
  from `D:/4DLab` (keys in the note, assumption 1).
- `$PY -I C:/4DApp/recheck/T-AUD-949/mkdraft.py draft.csv`, then `check_case.py` and `gen_case_table.py` on the draft.
- `$PY -I C:/4DApp/recheck/T-AUD-949/mkcsv.py $D/slices/S12.csv`, then `check_case.py` and `gen_case_table.py` on it.
- Verification steps 1-4.

## Validation evidence
- Step 1: `candidate slice: check_case runs on S12.csv in step 3`.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0 (base: `S12.md missing`, exit 1: the earlier
  failure is gone).
- Step 3: `1`, `exit 0`. The line: `G_VALIDITY=FAIL (INVALID; co+co2+o2=0+0+0=0)`, `C_NOFAULT=FAIL (no_fault; FAIL in
  G_VALIDITY)` (the expected invalid sample, note assumption 4); every other check ABSENT except `G_RANGE=PASS`.
- Step 4 (final, after commit 2): see `## Pre-existing changes preserved`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states above. |
| 2 | MET | `git show --stat b4bc1e61 8a7c18cb`: S12.md, S12.csv; T-AUD-949.md, RESULT_T-AUD-949.md only. The other commits in the range are the parallel row T-AUD-950 and its acceptance (log below). |

## Decisions the task did not specify
- CASE-050 fields the document does not name (`degraded`, family `no_fault`, `lab_decidability`, `fuel_type=petrol`)
  follow the S09 CASE-046/047 rows of the same document (note, assumption 3).
- EXT-239 is DROP, not a FIX relabelled to SAMPLE_INVALID: the document intends a named SAI fault, and the relabel
  would replace the document's answer with a ruling's.
- Vol4 lines list `T-AUD-831` in `rulings` (the ruling the reason cites); other lines without a draft row list `none`.
- `check_case.py` ran on a scratch draft (`C:/4DApp/recheck/T-AUD-949/draft.csv`) for the five cases with numbers,
  since candidates have no v6 row.

## Findings
- No `wiki-dispute` line in this slice.
- `CE/additionalnewcases.md` case_011 and case_020 give λ 1.01 / 1.00 for gases whose Brettschneider λ is 1.070
  (`G_LAMBDA=FAIL`, diff 0.060 / 0.070): the document's normal-gas template is not self-consistent.
- `library/cases/NonStartCases.md:409-421` copies the Vol4 era cases word for word; S15/S16 (NS-*) may meet the same
  cases twice.

## Pre-existing changes preserved
Final `git status --porcelain` from `C:/4DApp/repo`:

```
?? apps/wired/audit_tasks/progress_notes/T-AUD-951.md
```

That file belongs to a parallel slice row (T-AUD-951); I did not touch it.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> <commit 1>` on the task branch (or drop the two commits before merge).
Nothing outside the four files changed.

## Remaining risks or uncertainties
- CASE-050's primary second sources (CP:2151/2489, Vol7.md:9) were read on disk; the URLs they cite were not fetched
  (no live web).
- The FIX row mirrors the CASE-046/047 convention; if Cowork later changes that convention, CASE-050 moves with it.

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 7f028482..HEAD
8a7c18cb docs(T-AUD-949): progress note and RESULT for S12 viability
759eaf0d T-AUD-950 accepted: S13 0/0/27
b4bc1e61 audit(T-AUD-949): S12 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 row
60cfe774 audit(T-AUD-950): S13 progress note and RESULT
6ac4afed audit(T-AUD-950): S13 viability verdicts (0 VIABLE, 0 FIX, 27 DROP) and header-only CSV
```

This row's commits: `b4bc1e61` and `8a7c18cb`, plus the commit that adds this section. `759eaf0d`, `60cfe774` and
`6ac4afed` belong to the parallel row T-AUD-950 (S13) on the same branch.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action, reading, case audit | 2026-12-15T14:34:40Z | 2026-12-15T14:38:13Z | 3.6 | ABSENT |
| Verdict file, CSV, verification, commit 1 | 2026-12-15T14:38:13Z | 2026-12-15T14:40:32Z | 2.3 | ABSENT |
| Note and RESULT, commit 2 | 2026-12-15T14:40:32Z | 2026-12-15T14:41:17Z | 0.8 | ABSENT |
| Total | 2026-12-15T14:34:40Z | 2026-12-15T14:41:17Z | 6.6 | ABSENT (no context meter) |
