# Result

## Status
completed

## Summary
Slice S06 (27 v6 cases, EXP-N018 .. EXT-215) audited for viability. **Verdict counts: 0 VIABLE, 0 FIX, 27 DROP.**
`S06.csv` holds only the header. Each DROP rests on one or more of: an impossible gas check that the document repeats
(G_VALIDITY, G_LAMBDA or G_LAMBDA_2500), R-OBD-PARTIAL (no R-IDLE source or no document ECT, and trims or OBD values
decide the fault), a contradiction between v6 and its document, a cold-start diagnosis, or a family that no document
decides. The reasons are per line in `S06.md`. No engine was run.

The only near-FIX is EXT-201 (PCV-hose vacuum leak). It was committed as a FIX in commit 1 and revised to DROP in
commit 3, to match the accepted S07 reading of the same source file: a v6 `ect` that is not in the document makes the
row gas-only (decision 1).

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S06.md` (created commit 1, revised commit 3)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S06.csv` (created commit 1 with the EXT-201 row; header only after commit 3)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (created commit 2, revised commit 3)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-943.md` (created commit 2, revised commit 3)

Scratch outside the clone: `C:/4DApp/recheck/T-AUD-943/` (check output, `mk_csv.py`).

## Commands executed
See the progress note, `## Commands`. The decisive ones: the four Verification steps (below), `gen_case_table.py`, and
`grep -n EXT-220 slices/S07.md` (the precedent).

## Validation evidence
From `C:/4DApp/repo`, `PY=C:/4DApp/.venv/Scripts/python.exe`, on the final files:
- Step 1: the 27 slice check lines, then `27` (byte-identical to the base run, `cmp`).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, exit 0. Base printed `S06.md missing` (exit 1);
  that failure is gone.
- Step 3: `0`, `exit 0` (S06.csv is the header only; `cmp` with S05.csv prints nothing).
- Step 4 after commit 3: see `## Pre-existing changes preserved`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-state each names (Validation evidence above). |
| 2 | MET | `git show --stat` of each T-AUD-943 commit lists only the 4 paths of `### Files to touch ###` (commits by pathspec). |

Branch and log: see `## Branch and log` at the end.

## Decisions the task did not specify
1. v6 `ect=80` is in no EXT document (`additionalcases.cvs` has only `FF_ECT`). I first kept it and applied R-IDLE to
   EXT-201 (FIX, commit 1). Then I followed the accepted S07 reading (`S07.md` EXT-220: "v6 `ect`=80 is not in
   cvs:21" → gas-only) and made EXT-201 DROP (commit 3). If Cowork rules that a v6 `ect` stands with R-IDLE, EXT-201 is
   a FIX: `rpm`=705, band 0.40-0.99, primary second source
   `D:/4DLab/library/cases/fuel-trim/Fuel trim can be a valuable diagnostic tool - Eastern Manufacturing.md:141-142,170-173`;
   that row is in commit `4767c492`.
2. An idle-only lean vector cannot be told from air dilution without trims (`04_inter_gas_grammar_validity_gates.md:48,63-70`),
   so a gas-only vacuum-leak case (EXT-201, EXT-202) is DROP, not a gas-only FIX.
3. `rulings` on every line are the SPEC (d) triggers on the v6 row.
4. A gas symbol lost in `Vol1.md` with unit % is read as CO (EXP-N018, EXP-N021), as in S05.

## Findings
- **EXT-209 / EXT-210 DTCs swapped:** "retarded cam" carries P0011 (over-advanced) and "advanced cam" carries P0012
  (over-retarded) (`additionalcases.cvs:10-11` against `labs/dtclab/wiki/05_fuel_air_metering.md:83-84`).
- **EXT-211 / EXT-212 short source rows:** 26 of 32 fields, no 2500 gas columns; part of the v6 2500 values come from
  the notes text, and part come from no source.
- **EXT-214 v6 2500 gases do not come from its source** (v6 HC 45, CO2 13.5, O2 0.6, λ 1.03; source HC 120, CO2 10.8,
  O2 5.0, λ 1.28). They equal EXT-215's.
- **v6 perception gap True without a document basis** on EXT-204, 206, 207, 208, 213 (each sets a DTC, so the ECU
  perceives the fault).
- **v6 `ect=80` is a fill on every S06 row**; no S06 document states a live ECT.
- **EXP-N018..N030 are 2004-2020 vehicles,** beyond the SPEC 1990-2010 scope; R3.4 has no era DROP reason, so no
  verdict rests on it.
- No `wiki-dispute` in this slice.

## Pre-existing changes preserved
At base the tree was clean. During the row the parallel rows T-AUD-944 and T-AUD-945 committed onto the same branch
(their commits are in the log below), and the T-AUD-945 note and RESULT showed as modified for a time. I did not
stage, commit or edit any of their files.

## Rollback
`git -C C:/4DApp/repo revert` the three T-AUD-943 commits on `audit-T-AUD-fixes-20261211` (four new files only).
To restore the EXT-201 FIX instead: `git -C C:/4DApp/repo show 4767c492:apps/wired/audit_tasks/testcsv_v7/slices/S06.csv`.

## Remaining risks or uncertainties
- EXT-201 depends on decision 1. Its first-pass FIX also rested on invented gas values from an own-wiki-derived row:
  the primary source supports the mechanism (a PCV vacuum leak is lean at idle and clears at 2500), not the numbers.
- EXT-215 drops on G_LAMBDA diff 0.051 against tol 0.05, and it is also gas-only (no document ECT).
- The primary-cited `Vol1.md` citations were not opened (no live web); the trust class comes from SPEC (f).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b3f11dfa..HEAD
7296e3d7 audit(T-AUD-943): EXT-201 FIX to DROP per S07 precedent (no document ECT); S06 now 27 DROP
98f17421 audit(T-AUD-943): progress note and RESULT for S06 viability
682364ed T-AUD-945 accepted
4767c492 audit(T-AUD-943): S06 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and S06.csv
505bdfe7 docs(T-AUD-945): RESULT branch log and finish time
97a01053 docs(T-AUD-945): progress note and RESULT for S08 viability
7d4f6ab6 audit(T-AUD-945): S08 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 rows
9e5334da T-AUD-944 accepted
1cf91142 docs(T-AUD-944): RESULT branch log and finish time
92e0bd6b docs(T-AUD-944): progress note and RESULT for S07 viability
1ef34c16 audit(T-AUD-944): S07 viability: 1 FIX (EXT-220 gas-only row), 26 DROP
```

T-AUD-943 commits: `4767c492`, `98f17421`, `7296e3d7`, and the commit that adds this log (not listed: a commit cannot hold its own hash). The other lines are T-AUD-944 / T-AUD-945 and Cowork acceptances on the shared branch.
