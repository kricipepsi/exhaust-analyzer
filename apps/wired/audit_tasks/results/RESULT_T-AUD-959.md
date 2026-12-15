# Result

## Status
completed

## Summary
S03 re-audited under SPEC (g): **0 VIABLE, 4 FIX, 24 DROP** (first audit T-AUD-940: 0 / 0 / 28). R-STATE removes the
first audit's common reason U (no state or band in the document). The four FIX rows are the YAML twins of the S01 FIX
rows (T-AUD-957), with the same gases and the same source table rows:
- YAML-CSV1 and YAML-CSV5: gas-only healthy rows (R-OBD-PARTIAL, T-AUD-845). OBD columns are blanked and
  `expected_state` changes from insufficient_evidence to `no_fault` (R-STATE). The second source is CP:554.
- YAML-CSV81 and YAML-CSV83: `expected_top_fault` becomes SAMPLE_INVALID (T-AUD-797) and `lab_decidability` becomes
  GASLab|OBD|DTC. On CSV81, λ 0.9998 becomes blank (T-AUD-932). The second sources are Vol7.md:9 and CP:2151/2489.

The other 24 stay DROP for these reasons:
- The deciding evidence is OBD or DTC data that the gases cannot carry (**P**).
- A sum above 18.0 is impossible, and no source corrects it.
- The document contradicts the case, or the primary card contradicts it (TC37 against the misfire card CP:815-829).
- No document exists (RULE_*, PDF_HI_*).

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S03.md` (rewritten whole)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S03.csv` (header + 4 rows, 75 columns)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-959.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-959.md` (new)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`),
  `git rev-parse --short HEAD` (`48e1469c` = BASE).
- Preconditions loop → `checked`, no `MISSING`.
- `check_case.py` on v6 and on `S03.csv`; `check_slice.py 03`; `gen_case_table.py slices/S03.csv` (rulings of the FIX
  rows). A Python field diff of YAML-CSVn against CSV-0nn in v6, and of `S03.csv` against v6.
- `grep -rl --exclude='*.csv*'` for the RULE/PDF_HI ids under the three R3.1 roots (5 hits, none a case document).

## Validation evidence
- Step 1: 28 check lines, then `28`. In the after-run I sent the `tee` copy to `/dev/null` instead of `/dev/stderr`.
  The count is from the exact pipeline, and the v6 file is read-only and unchanged. The full lines were printed at base.
- Step 2: `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`.
- Step 3: `4`, then `exit 0`.
- Step 4: after commit 1, only ` M apps/wired/audit_tasks/testcsv_v7/slices/S02.csv` and
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-958.md` (parallel row T-AUD-958, left alone) remained, plus this
  row's note and RESULT, which go in commit 2.
- The previous decisive failure is absent: no S03 line rests on reason U (`grep -c '| U\.' S03.md` → 0).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 above print their after-states. |
| 2 | MET | `git show --stat a4abb415`: only `slices/S03.md` and `slices/S03.csv`; commit 2 adds only the note and this RESULT. The other commits in `48e1469c..HEAD` are not this row's: `bbef9067` (Cowork, T-AUD-957 accepted, PROGRESS.md) and `5e4ac021` (parallel T-AUD-958, S02). |

## Decisions the task did not specify
1. The YAML-CSV twins take the S01 (T-AUD-957) verdicts and FIX edits, because their gases are identical.
2. The source path stays `casesextra.md:488-504` (the first audit's path). It holds the same rows as `diagnoseecu.md`,
   which S01 used.
3. YAML-TC37 stays DROP, because the primary misfire card contradicts it (see the note, decision 1).
4. TC22/36/46/47 have no OBD column. I still use the R-OBD-PARTIAL test, "the gases cannot decide the fault", as the
   DROP reason (note, decision 2).

## Findings
- No `wiki-dispute` line.
- The v6 YAML-CSV16 and YAML-CSV100 rows carry family `no_fault` and state `invalid_input` for named faults. Their
  CSV-016/100 twins carry `lean_condition`/`named_fault`, so the YAML conversion relabelled them. This is a data
  finding only; it is not fixed.

## Pre-existing changes preserved
`slices/S02.csv` (modified) and `progress_notes/T-AUD-958.md` (untracked) belong to parallel row T-AUD-958. I did
not stage or edit them.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two commits of this row, on the task branch only.

## Remaining risks or uncertainties
- The two own-wiki-derived healthy rows rely on CP:554, a card the S11 audit judged primary-cited. That card's
  citations are unverified (SPEC (f)).
- Time: 4 minutes from first action to commit 1, measured with `date -u`. Context use: ABSENT.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 48e1469c..HEAD
5e4ac021 audit(T-AUD-958): S02 re-audit under SPEC (g): 0 VIABLE, 1 FIX (YAML-TC1 gas-only healthy), 27 DROP
a4abb415 audit(T-AUD-959): S03 re-audit under SPEC (g): 0 VIABLE, 4 FIX (YAML-CSV1/5 gas-only healthy, YAML-CSV81/83 SAMPLE_INVALID), 24 DROP
bbef9067 T-AUD-957 accepted: S01 re-audit 0/4/24
```
This row's commits: a4abb415 (slice files) and the commit that adds this RESULT and the note (docs(T-AUD-959)); a commit cannot name its own hash.
