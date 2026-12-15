# Result

T-AUD-945 · viability audit of slice S08 (27 v6 cases, CASE-013 .. CASE-039).

## Status
completed

## Summary
Audited the 27 S08 cases against their case document, the SPEC (c) rulings and the SPEC (g) rulings, and against the
GASLab wiki and ontology. No engine was run. **Verdict counts: 0 VIABLE, 1 FIX, 26 DROP.**

- The only case document is `casesextra/additionalcases1.md` (SPEC (f) `own-wiki-derived`). It gives one or two
  values per case, so each case needed a `primary-cited` second source (R3.4).
- **FIX: CASE-019 (dirty MAF).** R-IDLE applies: the document's "Idle Gas (L1)" column is "Stoich", so `rpm` is set
  to `vin_idle_rpm_low` 718. The primary second source is `Vol1.md` N-009, which gives the same fault with the same
  high-idle O2 2.50, HC 45 and trims +16 %. T-AUD-840 still moves this OBD-dependent verdict, so the confidence band
  is the R-STATE default 0.40-0.99.
- **DROP: 26 cases.** The main reasons are cold-start diagnosis (4 cases), failed G_VALIDITY or G_LAMBDA checks that
  no source corrects (9), v6 gas outside the wiki fault band (5), a v6 direction or family that the document
  contradicts (7), and R-OBD-PARTIAL P (6). Each line in `S08.md` gives its evidence.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S08.md` (CREATE, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S08.csv` (CREATE, commit 1; header plus the CASE-019 row)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-945.md` (CREATE, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-945.md` (CREATE, commit 2)

Scratch files, outside the clone: `C:/4DApp/recheck/s08_checks.txt`, `C:/4DApp/recheck/T-AUD-945/{build.py,draft.csv,step3.txt}`.

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211` and `b3f11dfa` (BASE).
- Preconditions loop: printed `checked`.
- R3 step 1: `grep -rlE 'CASE-0(1[3-9]|2[0-9]|3[0-9])' D:/4DLab/TestSuite D:/4DLab/library D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra --exclude='*.csv*'`
  found 9 files. The progress note, assumption 1, lists them.
- `check_case.py` on v6 (Verification step 1), on the scratch draft and on `S08.csv` (step 3).
- `gen_case_table.py C:/4DApp/recheck/T-AUD-945/draft.csv`: this gave the `rulings` of the FIX row.
- `check_slice.py 08` (step 2), before and after the edit.
- `git add` and `git commit -m … -- <paths>` for each commit.

## Validation evidence
| step | expected | printed |
|---|---|---|
| 1 | the 27 check lines, then `27` | `27` (the lines are in `C:/4DApp/recheck/s08_checks.txt`) |
| 2 | base `S08.md missing`; after `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` | base `S08.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0` (exit 0) |
| 3 | the number of data rows, then `exit 0` | `1`, `exit 0`; CASE-019 `O_REQUIRED=PASS (present: rpm, ect, stft_b1, ltft_b1)` |
| 4 | no line for this row's files | after commit 2: `?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` and `?? apps/wired/audit_tasks/testcsv_v7/slices/S06.csv` only. Both belong to the parallel S06 row; I did not touch them. |

The previous decisive failure (`S08.md missing`) is gone.

A `csv.DictReader` diff of `S08.csv` against v6 shows that only these fields changed: `rpm` (blank → 718),
`expected_confidence_min` (0.7 → 0.40), `expected_confidence_max` (0.9 → 0.99), and the six v7 columns.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states in the table above. |
| 2 | MET | `git show --stat` shows that commit 1 touches only `S08.md` and `S08.csv`, and commit 2 touches only the note and this RESULT. Every path is in `### Files to touch ###`. |

## Decisions the task did not specify
- **Trust class of the unlisted sources.** `TestSuite/DTC/DtcDoc2_prepped.md` is treated as `own-wiki-derived`
  because it repeats v6 values (the same choice as T-AUD-942). `testsuitereasoning.md` is SPEC (f) `context`, so I
  did not use it as a primary source.
- **R-IDLE scope.** Only the Group 2 table (`additionalcases1.md:21-35`) has an "Idle Gas (L1)" column, so R-IDLE
  applies to CASE-013 .. CASE-020 only.
- **Confidence band of the FIX row.** I used the R-STATE default 0.40-0.99, not the v6 band 0.70-0.90, because
  T-AUD-840 moves this OBD (MAF/VE) verdict while `iat` is blank.
- **Effect of T-AUD-804 on CASE-019.** The collision rule needs O2 > 2.0 (`labs/gaslab/gaslab/rule_engine.py:443`),
  and the idle O2 is 0.5. So the leak arm does not move the expected top fault. I read this from the code; I did not
  run the engine.
- **`rulings` column.** For the FIX line, the column holds the `gen_case_table.py` triggers on the fixed row. For DROP
  lines it holds the v6 triggers from SPEC (d). This is the S11 pattern.

## Pre-existing changes preserved
At BASE the working tree was clean. During the row, other rows committed on the same branch (`1ef34c16`, `92e0bd6b`,
`1cf91142` from T-AUD-944, and `9e5334da` "T-AUD-944 accepted"). The parallel S06 files (`progress_notes/T-AUD-943.md`,
`slices/S06.csv`) appeared untracked. I did not touch any of these.

## Rollback
`git -C C:/4DApp/repo revert <log commit> 97a01053 7d4f6ab6`, run on the task branch.

## Remaining risks or uncertainties
- CASE-019 rests on a primary source (`Vol1.md` N-009) that describes the same fault on another vehicle, not the
  same case. Its high-idle CO2 is 12.0 where v6 has 13.0. Both values are inside the ontology LEAN_MIXTURE band
  (CO2 ≤ 13.0). The O2 value 2.5 sits exactly on the band edge (`ont:123-132`, `o2 min 2.5`).
- The decisive evidence named in the document is "MAF < 2x Liters". No v6 column carries engine displacement, and
  the IAT is absent (T-AUD-840). So the engine may not be able to reach the MAF verdict. That would be a logic
  finding, not a label change (SPEC (b)).
- `S08.csv` was written with CRLF line ends. Git warned that it will normalise them to LF.

## Findings
- `wiki-dispute`: none. All S08 sources are own-wiki-derived, so R-WIKI does not apply.
- `CE/Vol7.md:598-609` (GAS-GIV-001, intake-valve carbon) gives idle λ 1.238 (lean). The wiki
  `06a_fault_atlas_oil_mechanical.md:44` says λ is below 1.0 (rich) at idle. That card is S15's to judge; I record it
  here only.
- `additionalcases1.md:45` (CASE-022) pairs a rich gas truth (CO 3.5 %) with P0171, which is a lean code. The
  document contradicts itself.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline b3f11dfa..HEAD
97a01053 docs(T-AUD-945): progress note and RESULT for S08 viability
7d4f6ab6 audit(T-AUD-945): S08 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 rows
9e5334da T-AUD-944 accepted
1cf91142 docs(T-AUD-944): RESULT branch log and finish time
92e0bd6b docs(T-AUD-944): progress note and RESULT for S07 viability
1ef34c16 audit(T-AUD-944): S07 viability: 1 FIX (EXT-220 gas-only row), 26 DROP
```

This row's commits are 7d4f6ab6 and 97a01053, plus one docs commit that pastes this log. The four T-AUD-944 commits
came from the parallel S07 row. Step 4 at the finish also shows `?? .../slices/S06.md` from the S06 row.
