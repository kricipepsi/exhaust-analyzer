# Result

## Status
completed

## Summary
All 25 still-OPEN facts of slice D27 now have a ruling. They are idle fault-signature ranges in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:243-342` (GAS_WIKI §7.12-§7.19: timing advanced/retarded, O2 sensor biased low/high, worn engine, flat camshaft, GDI intake-valve carbon, vacuum regulator diaphragm rupture). The rulings come from searches of the main and delta corpora.
- PARTLY = 16. All rest on L0158 (tier D, "Understanding 5 Gas Diagnosis", Smog Tech). Its Quick Reference Chart (l.218-400) and its NOx-cause text give the same direction of change as the wiki word, but no number.
- OPEN = 9, in 3 questions. Q01: lambda at about 1.0 for timing, worn-engine and flat-cam faults (L0158 has no lambda column). Q02: GDI intake-valve carbon CO, CO2 and O2. Q03: regulator-diaphragm HC and CO2 (only L0152, tier X, speaks to it).
- CONFIRMED, CONTRADICTED and DESIGN_PARAMETER = 0. No local document states a number for these fault conditions. The values are fault signatures, so R3 forbids DESIGN_PARAMETER.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-471.csv` (created by the First action; I filled 8 columns)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-471.csv` (created by the First action; 3 question rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-471.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-471.md`

## Commands executed
- Preconditions loop: `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`; porcelain showed only T-AUD-468..470 files; `wrote RULING_T-AUD-471.csv (25 facts) and QUESTIONS_T-AUD-471.csv (header only)` (P0).
- `$PY -I $CG find "<regex>" --max 15|20` and `$PY -I $CG --corpus $DELTA find ...` for 13 regexes, each on both corpora (the list is in the note § Searches and in each `searches` cell).
- `$PY -I $CG show L0158 {134,170,215,255,335} --n ≤80`, `show L0567 2335`, `show L0514 176`, `show L0152 1`.
- Tier lookups: `grep -h "^L####," repo/labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv` for L0158 (D), L0152 (X), L0010 (X), L0774 (B). L0567, L0514, L0634, L0714 and L0805 are in no tier file (untiered).
- Fill: Python `csv` via stdin scripts (3 calls for rulings, 1 for questions, 1 for the W1558 quote fix).
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-471 C:/4DApp/external_research/backlog_20261210/D27_wiki_only.csv; echo exit=$?
OK T-AUD-471: 25 facts, CONFIRMED=0 PARTLY=16 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=9, questions=3
exit=0
```
The previous decisive failure is gone. Before the fill, the same command printed `FAIL QUESTIONS_T-AUD-471.csv: no question rows` and 25 `verdict ''` FAILs, exit 1.

Step 2 before commit: `git status --porcelain` listed only the 3 T-AUD-471 files plus the T-AUD-472/473 notes, RULING and QUESTIONS files of the parallel rows (full list in the note § VERIFICATION GATE).

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 151d0627..HEAD
3708e3bf audit(T-AUD-471): rule D27 slice (25 facts: PARTLY=16 OPEN=9, 3 questions)
```
(A second commit adds this RESULT; base `151d0627` is the branch HEAD before my first commit.)

## Criteria
| # | result | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 `OK T-AUD-471: 25 facts, CONFIRMED=0 PARTLY=16 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=9, questions=3`, exit 0 |
| 2 | MET (pending reviewer sample) | every PARTLY rests on L0158 (tier D, allowed for PARTLY); no tier X, L0128 or 4D-rule text is used as evidence; each `searches` cell holds the regexes run on both corpora (`main: ...; delta: ...`), at most 6 finds per fact; each quote was located in L0158 with `ruling.locate` (W1558 spans 6 lines, see Decisions) |
| 3 | MET | `git status --porcelain` listed only this task's files and the T-AUD-472/473 files |

## Decisions the task did not specify
- **Multi-line quotes.** R5 asks for one line of at least 15 characters, but the L0158 chart cells are 4-11-character lines. For 11 rows the quote is a whitespace-collapsed span of 2-6 lines that ends on the cell. The check compares on collapsed text, so it passes. W1558 needs 6 lines (367-372): every 5-line span that ends on its cell also occurs at l.325-329. So `ruling.locate` (at most 5 lines) returns no line for W1558; its `source_value` names the lines. W1550 and W1551 share l.277 (`No change No change Large`: the CO2, O2 and NOx cells of the slightly-retarded row).
- **Direction-only agreement is PARTLY.** Where the tier-D chart's direction matches the wiki word, I ruled PARTLY with `fix_value` "<direction>, no value stated". I did not leave these OPEN.
- **No lambda inference.** I left lambda facts OPEN and did not derive lambda from the CO and O2 directions.
- **W1587.** GDI lambda > 1 is PARTLY on L0158's general "carbon on intake valves ... lean condition" (not GDI-specific; the note says so).
- **Single source for the retarded-timing NOx fact (W1552).** I used L0158 (the matching fault chart). The note also names L0567 (untiered, l.2346-2347), which says the same.

## Pre-existing changes preserved
The untracked T-AUD-468..470 files (present at the start) and the T-AUD-472/473 files (present at the end) belong to parallel rows. I did not stage, edit or read them as input.

## Rollback
`git -C repo revert 3708e3bf <result-commit>` on `audit-T-AUD-446`, or drop both commits on the branch before Cowork applies the slice. `main` is not touched.

## Remaining risks or uncertainties
- All 16 PARTLY verdicts rest on one tier-D training text. They confirm the direction only, not the numeric bands. The numbers stay unsourced, and Cowork may prefer to send them to research as well.
- The multi-line quote reading of R5 (above) is mine. If the reviewer requires single lines, those 11 rows would need OPEN or another source.
- Time: 2026-12-11T00:03:49Z to 00:12:43Z = 8.9 min at the RESULT write, by command. Context: ABSENT.
