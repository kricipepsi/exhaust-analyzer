# Result

## Status
completed

## Summary
T-AUD-946 audits slice S09 (27 v6 cases, CASE-040 .. case_023) for viability. **Verdict counts: 0 VIABLE, 2 FIX,
25 DROP.** The FIX rows are CASE-046 (CO2 over-range sentinel) and CASE-047 (probe in open air). Each gets
`expected_top_fault` = `SAMPLE_INVALID` (T-AUD-797; `05_fault_atlas_part_a.md:87-89`) and `lab_decidability` =
`GASLab|OBD|DTC` (`reconcile_master.py:92-101`). The primary second sources are `Vol7.md:9-10` (ref 5) and, for
CASE-047, `cases_petrol.html:2151,2489`. Both case documents (`additionalcases1.md`, `additionalnewcases.md`) are
`own-wiki-derived`, so every case needed a primary-cited second source. The 25 DROPs fail on one or more of these:
no document rpm with the fault decided from OBD (R-IDLE / R-OBD-PARTIAL), impossible values that the document itself
gives, gases in a band separate from the wiki or primary fault box, a document that gives two answers, cold start or
cranking, or a decisive value that no column carries. No engine was run.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S09.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S09.csv` (created, commit 1; header + 2 rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-946.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-946.md` (this file, commit 2)

Outside the clone (scratch, not deliverables): `C:/4DApp/recheck/T-AUD-946/` (`checks.txt`, `step1_after.txt`,
`v6rows.txt`, `make_csv.py`).

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  → `?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (parallel row), `audit-T-AUD-fixes-20261211`, `682364ed` (BASE).
- Preconditions loop → `checked` only.
- Verification steps 1-4 (below), base and after.
- Source search: `grep -rlE` for the 27 ids over `D:/4DLab/TestSuite`, `D:/4DLab/library`, `casesextra`
  (`--exclude='*.csv*'`); keyword scans of the primary-cited sources (exact commands in the note).
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-946/make_csv.py apps/wired/audit_tasks/testcsv_v7/slices/S09.csv '\n'`
- `$PY -I apps/wired/audit_tasks/testcsv_v7/gen_case_table.py apps/wired/audit_tasks/testcsv_v7/slices/S09.csv`
- `git add <2 paths>`, then `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "audit(T-AUD-946): …" -- <2 paths>`

## Validation evidence
- Step 1, base: 27 check lines, then `27`. After: 27 lines, then `27`; `cmp` with the base output prints nothing
  (identical).
- Step 2, base: `S09.md missing` (exit 1). After: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` (exit 0).
  The previous decisive failure is gone.
- Step 3, after: the check lines of CASE-046 and CASE-047 (both `G_VALIDITY=FAIL (INVALID …)`, `C_NOFAULT=FAIL`, as
  intended for an invalid-sample case; note assumption 4), then `2`, then `exit 0`.
- Step 4: see Pre-existing changes preserved.
- `gen_case_table.py` on S09.csv: CASE-046 `841, 932, 789, 797, 811`, CASE-047 `841, 932, 789, 797, 804, 806, 811`,
  equal to the `rulings` column.

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | Step 1 `27`; step 2 `verdicts 27/27 missing 0 dup 0 extra 0` / `csv bad 0`; step 3 `2` / `exit 0`; step 4 below |
| 2 | This row's commits touch only paths in Files to touch | MET | `git show --stat 3fc7aeb5` lists S09.md, S09.csv; commit 2 lists the note and this RESULT |

## Decisions the task did not specify
1. `expected_top_fault` = `SAMPLE_INVALID` on the two FIX rows, from T-AUD-797, with `lab_decidability` recomputed by
   the reconcile_master rule. No v6 row uses that label (note, assumption 5).
2. `C_NOFAULT=FAIL` on an `invalid_input` row is not read as a contradiction: the `no_fault` family is mandated for
   invalid samples (`reconcile_master.py:82-83`) (note, assumption 4).
3. The competing T-AUD-841/811/831 path gives the same SAMPLE_INVALID per `GAS_VOCABULARY.md:305-308` (note,
   assumption 6).
4. Strict source bounds exclude a boundary value (O2 0.5 against `< 0.5`) (note, assumption 7).
5. The case_0xx ids map to `## Case N` of `additionalnewcases.md`, not to the example block `:667-671` (note,
   assumption 2).
6. `Vol7.md` ref 9 is our own CSV, so I rely only on ref 5's claims (note, assumption 3).

## Findings
- **SPEC (c) T-AUD-831 wording vs the vocabulary.** SPEC says "a cold open-loop sample ranks as UNCLASSIFIED".
  `labs/gaslab/docs/GAS_VOCABULARY.md:305-308`, `gaslab/rule_engine.py:519-521` and `gaslab/ranking.py:240-241` emit
  SAMPLE_INVALID for `COLD_OPEN_LOOP_INVALID`. Only the cranking bucket goes to UNCLASSIFIED.
- **Validity thresholds differ between sources.** `cases_petrol.html:2148,2489` blocks only at CO2+O2 > 22 %.
  `04_inter_gas_grammar_validity_gates.md:48-51` and `Vol7.md:9` reject a sum > 18 %. CASE-046 (19.6 %) lies between.
- **Dilution reading differs.** `cases_petrol.html:2252-2257` says CO+CO2 < 13 % (petrol) means dilution.
  `04:48,57-59` calls a 14-17.5 % triangle VALID and says dilution cannot be told without trims (CASE-041: CO+CO2 7.53,
  sum 16.03).
- **`Vol7.md:660`** (ref 9, cited for the 14-18 % vsum bound and the dilution rule) is `gaslab_suite_with_dna.csv`,
  our own file: the citation is circular.
- **`additionalnewcases.md:667-671`** labels Case 20 as `case_004` and Case 17 as `case_005`. v6 follows `## Case 4/5`.
- **`additionalnewcases.md:43`** says a steady downstream O2 at 0.45 V "mimics bad cat". The primary
  `obdii-data-interpretation.md:125-126` and `oxygen-sensor-codes-guide.md:64` say a steady rear signal shows a working
  catalyst.
- No `wiki-dispute` (R-WIKI) case: no S09 case document is primary-cited.

## Pre-existing changes preserved
At start: `?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (parallel row). It was committed later by that row
(T-AUD-943 accepted); I did not touch it. During this session other rows committed on the same branch after BASE
(`98f17421`, `7296e3d7`, `e3126be7`, `d6550cb5`, `74ddd1bc`, `515bc198`, `04bff083`: T-AUD-943 and T-AUD-947). Those
commits are not mine. Final `git status --porcelain`: pasted in the branch and log section below.

## Rollback
`git revert` of this row's two commits on `audit-T-AUD-fixes-20261211` (both only add new files), or
`git rm` of the four created paths on the task branch.

## Remaining risks or uncertainties
- The two FIX rows rest on a label (`SAMPLE_INVALID`) that no v6 row uses, and on reading `C_NOFAULT=FAIL` as
  expected for invalid samples. If Cowork rejects either reading, both rows become DROP and S09.csv holds only the
  header.
- The primary citations (Vol7 ref 5 Crypton, cases_petrol rails) were not fetched (no live web).
- Context use was not measurable (`ABSENT`).

## Branch and log
Taken at 2026-12-15T14:28:33Z, after commit 2. This file then gets one more commit of this row,
`docs(T-AUD-946): RESULT branch log`, which changes only this section.

```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 682364ed..HEAD
58f2c73e docs(T-AUD-946): progress note and RESULT for S09 viability
3fc7aeb5 audit(T-AUD-946): S09 viability verdicts, 0 VIABLE 2 FIX 25 DROP
04bff083 T-AUD-947 accepted
515bc198 docs(T-AUD-947): progress note and RESULT for S10 viability
74ddd1bc audit(T-AUD-947): S10 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 rows
d6550cb5 T-AUD-943 accepted
e3126be7 docs(T-AUD-943): RESULT branch log
7296e3d7 audit(T-AUD-943): EXT-201 FIX to DROP per S07 precedent (no document ECT); S06 now 27 DROP
98f17421 audit(T-AUD-943): progress note and RESULT for S06 viability
$ git -C C:/4DApp/repo status --porcelain
(no output)
```

This row's commits are `3fc7aeb5` (S09.md, S09.csv) and `58f2c73e` (note, RESULT), plus the branch-log commit. All are on
`audit-T-AUD-fixes-20261211`. The other seven commits belong to T-AUD-943 and T-AUD-947 (Pre-existing changes
preserved).

Finish line: 2026-12-15T14:28:33Z. Total 11.9 min from First action (14:16:41Z), by `date -u -d … +%s` difference
(712 s).
