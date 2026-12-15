# Result

## Status
completed

## Summary
I audited the 27 candidate cases of slice S16 (NS-C04 .. NS-D20, all from `D:/4DLab/library/cases/NonStartCases.md`).
**Verdict counts: 0 VIABLE, 0 FIX, 27 DROP.** `S16.csv` holds the v6 + SPEC (a) header only.

Every card is a crank-no-start case with DTCs, a freeze frame and Mode $06 only. No card gives a gas value or a live
OBD frame. A scratch draft of the card values prints all nine `check_case.py` checks `ABSENT` on 27/27 rows. The
verdicts rest on four common reasons:
- **N:** there is no input sample. R-IDLE does not apply to a cranking freeze frame, and R-OBD-PARTIAL leaves no gases
  to keep.
- **K:** T-AUD-831 ranks a cranking sample UNCLASSIFIED. The GASLab cranking rule
  (`labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:184-193`) classifies from the gases only, so the document
  does not decide `expected_top_fault`.
- **W:** the source is `own-wiki-derived`, and no primary-cited second source was found.
- **B:** 17 of the ids have scope `basic`.

NS-D20 is also out of scope because it diagnoses a cold-start crank. S13 (T-AUD-950) dropped the same kind of card on
the same N and K grounds.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S16.md` (created; commit 1 `72faaf69`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S16.csv` (created, header only; commit 1 `72faaf69`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-953.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-953.md` (this file; commit 2)

Scratch, outside the clone: `C:/4DApp/recheck/T-AUD-953/{draft.csv,checks.txt,rulings.txt}`.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD`. It showed the
  parallel S14 / T-AUD-951 files only, branch `audit-T-AUD-fixes-20261211`, and BASE `b538bd19`.
- Preconditions loop: it printed `checked`, with no `MISSING` and no `EXISTS` line.
- `$PY -I check_case.py C:/4DApp/recheck/T-AUD-953/draft.csv`: exit 0, 27 rows, 27 × 9 `ABSENT`, 0 PASS, 0 FAIL.
- `$PY -I gen_case_table.py C:/4DApp/recheck/T-AUD-953/draft.csv`: exit 0. All 27 rows give `831, 841, 932, 788, 811`.
- `grep -rli` over the six primary-cited article folders for each DTC, for "no start" and "crank", and for the
  component names (progress note A3).
- Verification steps 1-4 (below).

## Validation evidence
```
candidate slice: check_case runs on S16.csv in step 3
verdicts 27/27 missing 0 dup 0 extra 0
csv bad 0
0
exit 0
```
- Step 2 at base printed `S16.md missing` (exit 1). That failure no longer prints.
- In step 3, `grep -c` prints `0` for a header-only CSV, not "no output". `0` is the data-row count.
- Step 4 after commit 1 printed no S16 line. The remaining lines belong to the parallel row T-AUD-952
  (`progress_notes/T-AUD-952.md`, `slices/S15.csv`, `slices/S15.md`) and to this row's note and RESULT before commit 2.
  I left the parallel files alone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states shown above. Step 3 prints `0` / `exit 0` for the header-only CSV. |
| 2 | MET | `git show --stat 72faaf69` lists `slices/S16.csv` and `slices/S16.md` only. Commit 2 lists the note and this RESULT only. |

## Decisions the task did not specify
- The draft maps freeze-frame values to the `ff_*` columns, not to the live columns, following the S13 precedent
  (note A1). The freeze-frame MAF and IAT have no `ff_*` column, so I left them out.
- NS-D04 ("cold start injector") is not counted as a cold-start diagnosis, and NS-D20 is (note A2). Both are DROP
  either way.
- The `rulings` column of each verdict line is the `gen_case_table.py` trigger set on the draft (S13 precedent).

## Findings
- No `wiki-dispute`: no card gives a gas value, so no card can contradict the GASLab wiki.
- NS-D04 contradicts itself: it gives a 180 RPM crank (`NonStartCases.md:263`) and then "zero RPM generation" (`:265`).
- NS-D08 blames the absent cranking vacuum (MAP 100 kPa) on a blocked catalyst. A primary-cited article gives a broken
  timing belt or chain as the cause (`library/cases/vacuum-systems/vacuum.md:54`).
- NS-D19's causal chain (a jammed wastegate stops a cranking engine from firing) has no source.
- NS-D15 names three different causes, so it decides no single fault.

## Pre-existing changes preserved
The untracked parallel-row files were not staged or edited: the S14 / T-AUD-951 files at the start (later committed by
their row), and the S15 / T-AUD-952 files.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 72faaf69` on `audit-T-AUD-fixes-20261211`. Both commits only create files.

## Remaining risks or uncertainties
- The second-source search was a keyword grep over the six article folders. A source that uses other wording could
  have been missed. It would not change a verdict, because every case also drops on N and K.

## Time
Start 2026-12-15T14:42:35Z. End: see the progress note `## Time`. The stop rule was 60 min, and the row stayed well
under it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b538bd19..HEAD   (before commit 2)
72faaf69 audit(T-AUD-953): S16 viability verdicts (0 VIABLE, 0 FIX, 27 DROP)
3a1a2265 audit(T-AUD-952): S15 viability verdicts, 27 DROP
040396be T-AUD-951 accepted: S14 7/0/20
6c54dc9e docs(T-AUD-951): RESULT branch log
09b21ca1 docs(T-AUD-951): S14 progress note and RESULT
cc2ede4c audit(T-AUD-951): S14 viability verdicts and v7 rows (7 VIABLE, 0 FIX, 20 DROP)
```
The branch is shared with the parallel slice rows. This row's commits are `72faaf69` and commit 2, which adds this
file. The other commits belong to T-AUD-951 and T-AUD-952.
