# Result

## Status
completed

## Summary
Slice S06 (27 v6 cases, EXP-N018 .. EXT-215) audited for viability. **Verdict counts: 0 VIABLE, 1 FIX, 26 DROP.**
The FIX is EXT-201 (PCV-hose vacuum leak, idle-only lean): SPEC (g) R-IDLE sets `rpm` = `vin_idle_rpm_low` 705; the
primary second source for this own-wiki-derived case is the Eastern Manufacturing fuel-trim article
(`D:/4DLab/library/cases/fuel-trim/...Eastern Manufacturing.md:141-142,170-173`); the confidence band moves to the
R-STATE default 0.40-0.99. Each DROP rests on one or more of: an impossible gas check that the document repeats
(G_VALIDITY, G_LAMBDA or G_LAMBDA_2500), R-OBD-PARTIAL (no R-IDLE source, and trims or OBD values decide the fault), a
contradiction between v6 and its document, a cold-start diagnosis, or a family that no document decides. Many lines
have more than one; the reasons are per line in `S06.md`. No engine was run.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S06.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S06.csv` (created, commit 1; header + EXT-201 row)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-943.md` (created, commit 2)

Scratch outside the clone: `C:/4DApp/recheck/T-AUD-943/` (check output, `mk_csv.py`).

## Commands executed
See the progress note, `## Commands`. The decisive ones: the four Verification steps (below), `gen_case_table.py` on
`slices/S06.csv` for the FIX row's `rulings`, and a `csv.DictReader` field diff of the S06.csv row against v6 EXT-201.

## Validation evidence
From `C:/4DApp/repo`, `PY=C:/4DApp/.venv/Scripts/python.exe`, after commit 1:
- Step 1: the 27 slice check lines, then `27` (byte-identical to the base run, `cmp`).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, exit 0. Base printed `S06.md missing` (exit 1);
  that failure is gone.
- Step 3: `1`, `exit 0`. EXT-201 on S06.csv: `O_REQUIRED=PASS (present: rpm, ect, stft_b1, ltft_b1)`, no FAIL check
  (on v6 it was `O_REQUIRED=FAIL (missing: rpm)`).
- Step 4 after commit 2: see `## Pre-existing changes preserved`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-state each names (Validation evidence above). |
| 2 | MET | `git log --stat b3f11dfa..HEAD` touches only the 4 paths of `### Files to touch ###` (commits by pathspec). |

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b3f11dfa..HEAD
(pasted below after commit 2)
```

## Decisions the task did not specify
1. v6 `ect=80` is in no S06 document (`additionalcases.cvs` has only `FF_ECT`); I kept it on the EXT-201 row and
   applied R-IDLE, as S05 did for EXP-N007. If Cowork rules a non-document `ect` out, EXT-201 becomes gas-only and then
   DROP (note, assumption 1).
2. An idle-only lean vector cannot be told from air dilution without trims (`04_inter_gas_grammar_validity_gates.md:48,63-70`),
   so a vacuum-leak case without an R-IDLE source (EXT-202) is DROP, not a gas-only FIX.
3. EXT-201 band: v6 0.73-0.93 replaced by the R-STATE default 0.40-0.99, because SPEC (d) lists T-AUD-840/845/846 as
   moving its confidence.
4. `rulings`: FIX line and row use `gen_case_table.py` on the S06.csv row (845 and 846 no longer trigger after the
   FIX); DROP lines use the SPEC (d) triggers on v6.
5. A gas symbol lost in `Vol1.md` with unit % is read as CO (EXP-N018, EXP-N021), as in S05.
6. EXT-201 keeps its v6 `description` and `reasoning` (only FIX-named fields change).

## Findings
- **EXT-209 / EXT-210 DTCs swapped:** "retarded cam" carries P0011 (over-advanced) and "advanced cam" carries P0012
  (over-retarded) (`additionalcases.cvs:10-11` against `labs/dtclab/wiki/05_fuel_air_metering.md:83-84`).
- **EXT-211 / EXT-212 short source rows:** 26 of 32 fields, no 2500 gas columns; v6 2500 values come partly from the
  notes text and partly from no source.
- **EXT-214 v6 2500 gases are not its source's** (v6 HC 45, CO2 13.5, O2 0.6, λ 1.03; source HC 120, CO2 10.8,
  O2 5.0, λ 1.28); they equal EXT-215's.
- **v6 perception gap True without a document basis** on EXT-204, 206, 207, 208, 213 (each sets a DTC, so the ECU
  perceives the fault).
- **EXP-N018..N030 are 2004-2020 vehicles,** beyond the SPEC 1990-2010 scope; R3.4 has no era DROP reason, so no
  verdict rests on it.
- No `wiki-dispute` in this slice.

## Pre-existing changes preserved
At base the tree was clean. During the row a parallel slice row modified
`apps/wired/audit_tasks/progress_notes/T-AUD-945.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-945.md`; I did
not stage, commit or edit them.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two T-AUD-943 commits on `audit-T-AUD-fixes-20261211` (four new files
only; nothing else changed).

## Remaining risks or uncertainties
- EXT-201 rests on assumption 1 (`ect=80` not in the document) and on an own-wiki-derived row whose gas values are
  invented; the primary source supports the mechanism (PCV vacuum leak lean at idle, cleared at 2500), not the numbers.
- EXT-201's v6 `reasoning` says "exhaust/sample air leak ... not true lean"; the OBD trims +20/+18 resolve it as a real
  lean (`04:63-70`), but the text stays in the row.
- EXT-215 drops on G_LAMBDA diff 0.051 against tol 0.05; with a wider tolerance it would be a FIX like EXT-201.
- Primary-cited Vol1.md citations were not opened (no live web); trust class is from SPEC (f).
