# Result

T-AUD-942 — viability audit of slice S05 (27 v6 cases, CSV-119 .. EXP-N017).

## Status
completed

## Summary
S05.md gives one verdict per R1 id: **VIABLE 0, FIX 0, DROP 27**. S05.csv holds only the header (69 v6 columns + 6
SPEC (a) columns). All verdicts come from the case documents and the SPEC (c)/(g) rulings; no engine was run.
Reasons: 13 lead with P (SPEC (g) R-OBD-PARTIAL: no rpm source, and the document decides the fault from trims or OBD
values, so a gas-only FIX cannot carry it; EXP-N004 and EXP-N009 cite P second), 3 cold-start diagnoses (CSV-127,
CSV-128, EXP-N014), 1 `wiki-dispute` (EXP-N007), and 10 other (no document: CSV-119, CSV-120; own-wiki-only source:
CSV-125, CSV-126; invalid sample: EXP-N012; v6 values contradicting the document: EXP-N004, EXP-N009, EXP-N010,
EXP-N016, EXP-N017). SPEC (g) gained R-STATE, R-OBD-PARTIAL and R-WIKI during the row (Cowork commit `ce228a9d`); I
applied them, so no line drops for a missing confidence band.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S05.md` (created, commit `4d5189d6`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S05.csv` (created, header only, commit `4d5189d6`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-942.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-942.md` (this file, commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → clean,
  `audit-T-AUD-fixes-20261211`, `91c52be6` (BASE).
- Preconditions loop → `checked` only.
- Source search: `grep -rlE --exclude='*.csv*' <pattern> D:/4DLab/TestSuite D:/4DLab/library D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra`
  (patterns in the progress note).
- Verification steps 1-4 (below); `check_case.py` output on v6 saved to `C:/4DApp/recheck/T-AUD-942/v6check.txt`.

## Validation evidence
- Step 1 (base and after): the 27 S05 check lines, then `27`.
- Step 2: base `S05.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` (exit 0).
  The previous failure (`S05.md missing`) is gone.
- Step 3: `0` then `exit 0` (header-only CSV).
- Step 4: `git status --porcelain` after commit 2 shows no line for this row's four files. The remaining lines belong
  to other rows and Cowork: ` M apps/wired/audit_tasks/T-AUD-943..955_viability_*(2).md` (12 task files),
  ` M apps/wired/audit_tasks/authoring/T-AUD-943..955.author.md` (12), and untracked `T-AUD-957..960` task and author
  files. I left them alone.

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | steps 1-4 above |
| 2 | This row's commits touch only paths in Files to touch | MET | `git show --stat 4d5189d6` (S05.md, S05.csv) and the follow-up commit (RESULT, note); see the second shared-index incident below |

## Decisions the task did not specify
1. Applied SPEC (g) R-STATE, R-OBD-PARTIAL and R-WIKI, which appeared during the row (committed by Cowork as
   `ce228a9d`). Under the base SPEC the verdicts are the same 27 DROP (note, assumption 1).
2. Sources outside the SPEC (f) table (`DtcDoc2_prepped.md`, `master_ecu_guide.md`) are classed `own-wiki-derived`:
   they describe v6 ids or our own fault names.
3. `vin_idle_rpm_low` = `700-900` (EXP-N011) is a range, so R-IDLE does not apply.
4. A card that states no idle condition (cases_petrol.html ECU_002 for CSV-124) does not satisfy R-IDLE's "document
   describes an idle reading".
5. Where Vol1.md lost a gas symbol ("Truth: is at 8.0%"), I read CO from the rich context and say so on the line.
6. `source_trust` for "none found" is `-`, as in S02.md.

## Pre-existing changes preserved
Cowork's and the parallel rows' modified and untracked task files (listed under Validation, step 4) were not touched.
**Shared-index incident:** I staged S05.md/S05.csv; the parallel T-AUD-941 session committed the shared index
(`ca9ea70c`, with my files), then amended to `d2db586b` without them. I committed my two files by explicit path as
`4d5189d6`. I rewrote no commit.

## Rollback
`git revert 4d5189d6` and the follow-up commit; the note and RESULT first landed in Cowork's `3f38601f`, so remove them with `git rm` rather than reverting that commit on `audit-T-AUD-fixes-20261211` (no other file depends on these four).

## Remaining risks or uncertainties
- Vol1.md is `primary-cited`, but I could not check its citations (no live web). No verdict depends on them, because
  every case is DROP.
- If a later ruling lets a gas-only case stand when the document names OBD evidence, the 13 P cases should be
  re-read. The lines that would then need only an R-IDLE rpm fix: none (every P case also lacks an idle statement or a
  single `vin_idle_rpm_low`).

## Findings
- **wiki-dispute (R-WIKI): EXP-N007**, `Vol1.md:145-148,178-185` (VVT phaser sludge lag at idle: HC 400, CO 0.80,
  CO2 13.5, O2 0.45, λ 0.99, P0011) against `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:41,47,53`
  (no cam-timing box holds CO 0.80 / O2 0.45 / λ 0.99) and `06b:73-74` (VVT_FAILURE is CATCH_ALL, qualitative "HC up"
  only). Cowork to open a research row.
- `06b:73-80` FAULT_VVT_FAILURE has no numeric gas vector, unlike the three cam-timing boxes. Not fixed (out of scope).
- v6 row EXP-N012 holds an INVALID idle sample (sum 10.9): the Vol1 CO2 9.0 % is a 2500 RPM loaded value placed in an
  idle column.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 91c52be6..HEAD
d55631ae docs(T-AUD-941): RESULT branch and log section
4d5189d6 audit(T-AUD-942): S05 viability verdicts (27 DROP) and header-only S05.csv
d2db586b docs(T-AUD-941): progress note and RESULT for S04 viability
c602b189 audit(T-AUD-941): S04 viability verdicts (28 DROP) and header-only S04.csv
ce228a9d T-AUD-948 accepted; SPEC (g) R-STATE, R-OBD-PARTIAL, R-WIKI; re-audit rows 957-960; pending slice tasks regenerated
ddad0756 audit(T-AUD-948): note and RESULT record Cowork commit 91c52be6 and R-IDLE (no S11 verdict change)
d1587095 audit(T-AUD-948): progress note and RESULT for S11 viability
563bdf89 audit(T-AUD-948): S11 viability verdicts (27 DROP) and header-only S11.csv

```
The branch is shared by the slice rows and Cowork; the T-AUD-942 commits are `4d5189d6` and the follow-up
`docs(T-AUD-942): RESULT records ...` commit on top of `3f38601f`.

**Second shared-index incident.** I staged the note and this RESULT for commit 2; Cowork's commit `3f38601f` ("T-AUD-941
accepted; re-audit row T-AUD-961") took them from the shared index before my commit ran (`git show --stat 3f38601f`
lists both files). Their content there is this row's, unchanged. I rewrote no commit; this follow-up commit only
corrects these commit references.
