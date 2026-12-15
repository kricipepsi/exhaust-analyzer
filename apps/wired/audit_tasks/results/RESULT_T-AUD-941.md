# Result

T-AUD-941 — viability S04 (28 v6 cases, YAML-PDF_HI_005 .. CSV-118). BASE `91c52be6`.

## Status
completed

## Summary

Verdict counts: **0 VIABLE, 0 FIX, 28 DROP**. `S04.csv` holds only the v7 header (75 columns).

No case of S04 has a case document. The ids occur only in era tables (`CE/Vol6.md`,
`TestSuite/DTC/DtcDoc2_prepped.md`), with no values and no expected answer. A search by id, v6 top fault,
description phrase and gas pair under the three R3 roots found no file that states a case's values and expected
answer. So no document decides the top fault, the family or the perception gap (R3.4, common reason N). The near
matches are other cases (`CE/ADDcasesforcvs.md` `era*` rows, `CE/additionalcases.cvs` `EXT-*` rows) with other
values, or primary-cited `cases_petrol.html` cards whose bands contradict the case (HI_006, 4G_03, CSV-111, CSV-112).
Additional faults: G_VALIDITY=FAIL on YAML-PDF_HI_008 and YAML-PDF_4G_04, G_LAMBDA=FAIL on YAML-PDF_HI_007 and _008,
and O_REQUIRED=FAIL (missing rpm) on all 18 CSV-1xx cases. SPEC (g) R-IDLE needs a document, so no R-IDLE FIX applies.

During the session, Cowork added R-STATE, R-OBD-PARTIAL and R-WIKI to SPEC (g) in the working tree. I applied them.
No verdict rests on a missing state or band (R-STATE). R-OBD-PARTIAL and R-WIKI need a case document, so they do
not apply here.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S04.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S04.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-941.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-941.md` (created, commit 2)

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  → no status line, `audit-T-AUD-fixes-20261211`, `91c52be6`.
- Preconditions (task block) → `checked` only.
- P1: `grep '^- \*\*S04\*\*' SPEC.md`, compared with R1 by `cmp` → identical, 28 ids.
- Source search: `grep -rlF --exclude='*.csv*'` over the three roots (list in the note, "Search commands"); a Python
  scan of `HC:`/`CO:` pairs in `CE/Vol7.md`, `HighIdle.md`, `HighIdle1.md`, `High Idle Gas Readings for Faults.md`;
  card extraction from `library/cases/cases_petrol.html`.
- Verification steps 1-4 (task block), at base and after.

## Validation evidence
- Step 1: 28 check lines, then `28` (base and after).
- Step 2: base `S04.md missing` (exit 1). After: `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` (exit 0).
- Step 3: `0`, `exit 0` (header-only CSV; `test -s` is true for a header-only file, so the count line prints).
- Step 4: after both commits, no line for this row's files (pasted under Pre-existing changes preserved).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-state above. Step 4 prints no line for this row's files; the remaining lines are parallel rows and Cowork's working-tree edits, as step 4 allows. |
| 2 | MET | `git -C C:/4DApp/repo log --name-only 91c52be6..HEAD`: this row's commits `c602b189` and `d2db586b` (and the log-section commit) touch only the four paths of `### Files to touch ###`. A first commit 2 that took parallel S05 files was undone before anyone built on it (Branch and log). |

## Decisions the task did not specify
1. "No case document found" is DROP under R3.4, with reason N. This matches the S02/S03 verdicts for the sibling ids.
2. R-IDLE is not applied without a case document. Its text requires "the case document describes an idle reading".
3. A `cases_petrol.html` card that SPEC (f) lists as a separate candidate with an S04 `overlap` is not the case's
   source. I still compared the cards; each contradicts its case with a separate band.
4. The SPEC (g) rulings R-STATE, R-OBD-PARTIAL and R-WIKI appeared in the working tree during the session (not in
   BASE). I treated them as binding and removed reason U (state/band not decided) from the verdicts.

## Pre-existing changes preserved
I did not touch the working-tree changes of others: `PROGRESS.md`, `testcsv_v7/SPEC.md`, the task files
T-AUD-943..955 and T-AUD-957..960 with their `authoring/` files, `progress_notes/T-AUD-942.md`, and
`slices/S05.md`/`S05.csv`. None is staged in this row's commits.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> c602b189` on the task branch, or drop the two commits before merge. No other
file changed.

## Findings
1. **4G_02 gas label dispute (not a `wiki-dispute` verdict: no case document).** `CE/Vol7.md:166-177` and
   `TestSuite/OBD/TestTableOBD.cvs:8` label HC 425 / CO 5.63 / CO2 10.0 / O2 2.30 `EXHAUST_AIR_LEAK`. Wiki
   `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:129` flags the leak only with CO + CO2 below about 15 %, and
   `:225` gives RICH_MISFIRE near 15 %. Here CO + CO2 = 15.63 %. The S14 row (GAS-EAL-001) meets this conflict.
2. v6 YAML-PDF_HI_005 and _010 expect state `insufficient_evidence` for a healthy engine; R-STATE gives `no_fault`.
3. v6 descriptions contradict their own values: CSV-112 "idle stoich ok" with idle λ 1.14; CSV-117 "idle=normal" with
   idle HC 950; CSV-111/112 "lean at 2500" with no `*_2500` value.

## Remaining risks or uncertainties
- The search is by text. A source that states these values in a format that the search did not cover (a PDF only,
  numbers split across lines) can be missed. The only PDF in the roots, `High Idle Gas Readings for Faults.pdf`, has
  `.md` and `.txt` copies, which were scanned.
- SPEC (g) changed while I worked. If Cowork changes it again, the reasons may need another check; the verdicts rest
  only on N and on the failed checks.

## Time
See `progress_notes/T-AUD-941.md` `## Time`.

## Branch and log
`git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 91c52be6..HEAD` (after commit 2):
```
d2db586b docs(T-AUD-941): progress note and RESULT for S04 viability
c602b189 audit(T-AUD-941): S04 viability verdicts (28 DROP) and header-only S04.csv
ce228a9d T-AUD-948 accepted; SPEC (g) R-STATE, R-OBD-PARTIAL, R-WIKI; re-audit rows 957-960; pending slice tasks regenerated
ddad0756 audit(T-AUD-948): note and RESULT record Cowork commit 91c52be6 and R-IDLE (no S11 verdict change)
d1587095 audit(T-AUD-948): progress note and RESULT for S11 viability
563bdf89 audit(T-AUD-948): S11 viability verdicts (27 DROP) and header-only S11.csv
```
This row's commits are `c602b189` (S04.md, S04.csv) and `d2db586b` (note, RESULT), plus a third commit that adds only
this section. The other four commits come from T-AUD-948 and Cowork. They landed after my BASE read, and they touch no
file of this row (`git log --name-only 91c52be6..HEAD`). `ce228a9d` is Cowork's commit of the SPEC (g) rulings that I
applied (Decision 4).

**Index incident (repaired).** The first commit 2 (`ca9ea70c`) also took `slices/S05.csv` and `slices/S05.md`. A
parallel row (T-AUD-942) staged them in the shared index between my `git add` and my commit. Before anyone built on
it, I checked that HEAD was `ca9ea70c` on this branch and ran `git reset --soft HEAD~1`, which leaves both S05 files
staged as their owner had them. Then I recommitted only my two paths with
`git commit --only -- <note> <RESULT>` (→ `d2db586b`). `ca9ea70c` is on no branch now. Nothing was pushed.

Step 4 after commit 2: `A  slices/S05.csv`, `A  slices/S05.md` (staged by T-AUD-942, left staged),
`?? progress_notes/T-AUD-942.md`. All of these belong to the parallel row and I left them alone. There is no line for a
T-AUD-941 file.
