# T-AUD-471 progress note

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-446` (HEAD `151d0627` at commit time); `git status --porcelain` showed only T-AUD-468..470 files; frame printed P0 `wrote RULING_T-AUD-471.csv (25 facts) and QUESTIONS_T-AUD-471.csv (header only)`. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 fails for the intended reason before filling: `FAIL QUESTIONS_T-AUD-471.csv: no question rows` and 25 `FAIL W####: verdict '' not one of [...]`, exit 1.
- (c) Independent expected value: the frame has 25 rows (W1546..W1591, all DIAGNOSTIC_THRESHOLD, all from `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:243-342`), so P1 must start `OK T-AUD-471: 25 facts, `; the verdict counts follow from the searches.
- (d) No contradiction: all 25 values are fault-signature ranges that the ontology attributes to GAS_WIKI §7.12-§7.19 ("slight increase", "very high"), so R3 excludes DESIGN_PARAMETER; each needs R2 searches.
- (e) Teach-back: fill verdict/evidence columns of `RULING_T-AUD-471.csv` for 25 fault-signature ranges from two local corpora, and group the OPEN ones into at most 9 questions in `QUESTIONS_T-AUD-471.csv`. The decisive check is `dslice.py check T-AUD-471 ...` printing P1 with exit 0.

## Assumptions worked past
- **Multi-line quotes (R5 "one line").** The decisive evidence is the L0158 "Quick Reference Chart" (lines 218-400), whose cells are split over lines of 4-11 characters (`Some` / `Increase`). For 11 PARTLY rows (W1552, W1555-W1558, W1563-W1566, W1569, W1573) the quote is the whitespace-collapsed span of 2-6 consecutive lines that ends on the cell. `dslice.py check` compares against the whitespace-collapsed document, and `ruling.locate` finds spans of up to 5 lines. W1558 needs 6 lines (367-372) because every 5-line span that ends on its cell also occurs at lines 325-329 (catalyst row), so `locate` returns no line for it. Each `source_value` names the cell's lines and the row label's line. A reviewer can re-read them with `corpus_grep.py show L0158 <line>`.
- **Direction-only evidence is PARTLY.** L0158 gives only directions ("Some increase", "Large decrease") with no numbers. Where the direction matches the wiki's word ("slight increase", "very low"), I ruled PARTLY ("same direction", R3). L0158 is tier D, so CONFIRMED is not possible anyway.
- **Lambda facts are OPEN.** L0158 has no lambda column. I did not infer lambda from the CO and O2 directions (R3: not my own knowledge).
- W1587 (GDI lambda > 1): PARTLY on L0158 l.174-176 ("Carbon on intake valves ... creating a lean condition"). The note records the condition difference: intake-valve carbon in general, not GDI and not idle.
- Regulator diaphragm (W1589, W1591): the only text is L0152, tier X (`grep -h "^L0152," source_tiers/TIERS_T-AUD-*.csv`), so it is OPEN. L0152 is named as near-miss evidence in Q03.
- Mechanics: the command wrapper changes backslashes and refuses long heredocs (`unexpected EOF while looking for matching '` at ~70 lines), and `impl_guard` refuses a scratch script outside the write scope. So I filled the CSVs with Python `csv` from short stdin scripts in 3 calls (plus 1 for the questions and 1 for the W1558 quote fix). I built the regex backslashes with `chr(92)`, so the `searches` cells hold the exact regexes I ran (`1\.0`, `0\.97`, `CO\b`).

## Searches (both corpora each; `$PY -I $CG find ... --max 20` / `--max 15`)
| family | regexes | finds per fact | decisive hit |
|---|---|---|---|
| advanced timing | ADV | 2 (+4 lambda for W1547) | L0158 l.139-143, l.288-294 |
| retarded timing | RET1, RET2 | 4 (W1553: RET1 + lambda = 6) | L0158 l.270-287; L0567 l.2347 (untiered) |
| lambda | LAM1, LAM2 | — | none (LAM2 no hits; LAM1 one irrelevant L0774 hit) |
| O2 sensor bias | BIAS | 2 | L0158 l.363-386, l.188-191 |
| worn engine / flat cam | WORN, BLOW, FLAT | 2-4 (+4 lambda for W1574, W1580) | L0158 l.353-362; flat cam: vacuum-test lists only |
| GDI carbon | IVD, GDI | 4 | L0158 l.174-176 (general, tier D); GDI regex no hits |
| regulator diaphragm | REG1, REG2 | 4 | L0152 l.5 only (tier X) |
The delta corpus returned no hits for every regex except FLAT (automotive_db repair-manual lines, no gas values).

## Outcome
`OK T-AUD-471: 25 facts, CONFIRMED=0 PARTLY=16 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=9, questions=3`
- Q01: lambda about 1.0 for over-advanced timing, retarded timing, worn engine, flat cam (W1547, W1553, W1574, W1580).
- Q02: GDI intake-valve carbon CO, CO2, O2 (W1583, W1584, W1585).
- Q03: ruptured fuel pressure regulator diaphragm HC, CO2 (W1589, W1591).

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-471 C:/4DApp/external_research/backlog_20261210/D27_wiki_only.csv; echo exit=$?
OK T-AUD-471: 25 facts, CONFIRMED=0 PARTLY=16 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=9, questions=3
exit=0
$ git status --porcelain   (before commit)
?? apps/wired/audit_tasks/progress_notes/T-AUD-471.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-472.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-473.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-471.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-472.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-473.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-471.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-472.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-473.csv
```
Step 1: P1, exit 0; the previous decisive failure (25 empty verdicts, no question rows) is gone. Step 2: only T-AUD-471 files plus the parallel rows T-AUD-472/473 files.

## CODE REVIEW
- No code changed. The data files were edited only through Python `csv`. Only the 8 fill columns were written: rows were read with `DictReader` and written back in the same order with the same field list and the frame's LF line ending.
- Each quote was located in L0158 with `ruling.locate`, and its count in the collapsed text was checked. W1550/W1551 share line 277 (slightly retarded row: CO2, O2 and NOx cells), so it is not unique to one cell; the `source_value` names the cell.
- No fact rests on L0128, on 4D rule text or on a tier X document. OPEN rows have empty `local_id`, `quote`, `source_value` and `fix_value`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-11T00:03:49Z | 2026-12-11T00:11:59Z | 8 | ABSENT |
| note, commit, result | 2026-12-11T00:11:59Z | see RESULT | see RESULT | ABSENT |
