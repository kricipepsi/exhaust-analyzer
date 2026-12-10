# T-AUD-448 progress note — D04 slice local ruling (25 facts)

## Readiness challenge
(a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` listed only RULING_/QUESTIONS_ files of T-AUD-447 and T-AUD-449 (parallel rows); `dslice.py frame` printed P0 `wrote RULING_T-AUD-448.csv (25 facts) and QUESTIONS_T-AUD-448.csv (header only)`. HEAD 240d85958cdaae1232db2ee44dbde8fa89360dab. Preconditions printed `checked`, no MISSING.
(b) The check fails for the intended reason before filling: every row has an empty verdict (`dslice.py check` refuses a verdict not in the five names).
(c) Independent expected value: 25 rows; P1 is `OK T-AUD-448: 25 facts, CONFIRMED=a PARTLY=b CONTRADICTED=c DESIGN_PARAMETER=d OPEN=e, questions=N` with a+b+c+d+e=25 and N<=9. From my searches I expect CONFIRMED=2 (F0849 0.45 V on L0715 tier B; F0852 18-22 inHg on L0055 tier C), PARTLY=2 (F0851 MAP kPa via L0055; F0827 VE via L0686 untiered), DESIGN_PARAMETER=1 (F0846), OPEN=20.
(d) No contradiction prevents implementation. LEGAL_LIMIT VIN facts need tier A: none found, so they go OPEN, which step 1 allows.
(e) Teach-back: I fill verdict, local_id, quote, source_value, fix_value, question, searches and note on the 25 framed rows from searches of both corpora, and group the OPEN rows into at most 9 research questions. The decisive check is `dslice.py check T-AUD-448 ...` printing P1 with exit 0, and `git status --porcelain` showing only my four files plus the parallel rows' files.

## Assumptions worked past
- The delta corpus (`--corpus $DELTA`) also returns the db_export compilations (L0913...); these are tier X and are never used as evidence.
- F0846 (`< 1 drive cycle` since codes cleared) is the tool's own gate: the wiki line is an enum comment defining the tool's CODES_RECENTLY_CLEARED state. Ruled DESIGN_PARAMETER; the other members' `>= 1 drive cycle` lines are the complement of the same gate, not a disagreement.
- F0827 (VE > 90 % gate): the wiki line states "NA engines cannot exceed 90% VE at idle" as a fact of engines, so it is not DESIGN_PARAMETER. L0686 (untiered, natural-gas HCCI model) assumes 85 % at 600 rpm, rising to 95 % at 4000 rpm "for typical production engines": a different condition (unthrottled model, not throttled idle), so PARTLY.
- F0851 (MAP 25-35 kPa): L0055 states vacuum 29.5" Hg reduced to 18-22" Hg at idle. The absolute pressure it implies (7.5-11.5 inHg ≈ 25-39 kPa) is a unit conversion of the source's stated numbers, not outside knowledge. Ruled PARTLY (nearby range, unit differs). The reviewer can reverse this to OPEN from the note if conversion is not accepted.
- One find call can serve several facts of the same family (VIN positions; EPA survey rows), so the `searches` cell repeats the shared regexes.
- The fill ran as Python on stdin (csv module) in three commands; `impl_guard` refuses a helper script outside Files to touch, and one long heredoc hit a shell length limit.

## Rulings (summary)
- CONFIRMED (2): F0849 0.45 V centre on L0715 (tier B) line 913; F0852 18-22 inHg idle vacuum on L0055 (tier C) line 175.
- PARTLY (2): F0851 MAP 25-35 kPa on L0055 (vacuum stated in inHg; converted ≈25-39 kPa); F0827 VE ceiling on L0686 (untiered natural-gas HCCI model, 85 % at 600 rpm).
- DESIGN_PARAMETER (1): F0846 CODES_RECENTLY_CLEARED gate (wiki line 258).
- OPEN (20) in 6 questions: Q01 VIN positions (4), Q02 EPA tampering rates (5), Q03 EPA tampering emission impacts (7), Q04 remap cutoff year (1), Q05 O2 stuck-lean and sluggish (2), Q06 O2 heater resistance (1).
- Find calls per fact: at most 6 (the VIN check-digit fact used 6; the other VIN facts 6; tampering facts 5; the rest 2-3).

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-448 C:/4DApp/external_research/backlog_20261210/D04_wiki_only.csv
OK T-AUD-448: 25 facts, CONFIRMED=2 PARTLY=2 CONTRADICTED=0 DESIGN_PARAMETER=1 OPEN=20, questions=6
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-446.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-448.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-450.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-446.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-448.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-450.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-446.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-448.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-450.csv
```
Expected success: P1 with exit 0 — present. Previous decisive failure (empty verdicts after the frame) — absent. Step 2 lists only this row's files and those of parallel rows T-AUD-446 and T-AUD-450.

## CODE REVIEW
No code changed. Data review: the checker verified every non-OPEN quote verbatim against its document (L0715, L0055, L0686) or the wiki (F0846), the tiers (L0715 B, L0055 C, L0686 untiered), and the question links. No CONFIRMED rests on tier X or NON-PETROL; no LEGAL_LIMIT or PHYSICAL_CONSTANT is DESIGN_PARAMETER. Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:01:15Z | 2026-12-10T23:10:09Z | 8 | ABSENT (no context meter in this session) |
