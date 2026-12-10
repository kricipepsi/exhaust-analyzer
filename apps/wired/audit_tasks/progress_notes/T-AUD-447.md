# T-AUD-447 progress note (D03 wiki-only slice, local ruling)

## Readiness
(a) Starting state matches: branch `audit-T-AUD-446`, HEAD `240d85958cdaae1232db2ee44dbde8fa89360dab`; `git status --porcelain` showed only the parallel row T-AUD-449's RULING/QUESTIONS files; First action printed P0 `wrote RULING_T-AUD-447.csv (25 facts) and QUESTIONS_T-AUD-447.csv (header only)`; preconditions printed `checked` with no MISSING line.
(b) Step 1 fails for the intended reason before the fill: `FAIL QUESTIONS_T-AUD-447.csv: no question rows` and `FAIL NW0048: verdict '' not one of [...]` (exit 1).
(c) Expected decisive value: P1 = `OK T-AUD-447: 25 facts, CONFIRMED=.. PARTLY=.. CONTRADICTED=.. DESIGN_PARAMETER=.. OPEN=.., questions=N`; the 25 facts are DNALab research-index numbers (warranty NTF rates, LLM diagnostic accuracy, ECU-remap market, EPA tampering surveys, VIN structure); none is a tool gate, so I expect no DESIGN_PARAMETER and mostly OPEN unless the corpus holds these papers; N <= 9.
(d) No contradiction prevents work: R1-R7 decide every choice; dslice.py check (lines 101-182) enforces exactly R3/R4/R6.
(e) Teach-back: I fill verdict/evidence columns of RULING_T-AUD-447.csv for 25 facts from searches of the main and delta corpora, and group the OPEN facts into <= 9 self-contained research questions in QUESTIONS_T-AUD-447.csv. The decisive check is `dslice.py check T-AUD-447 ...` printing P1 with exit 0, and `git status --porcelain` showing only my four files plus the parallel rows' files.

## Assumptions worked past
- The `?` in values shown by the console (e.g. `30?70`) is an en dash rendered by the code page; the CSV columns are not edited, so this does not matter.
- The CSVs were edited with Python's `csv` module through inline stdin scripts (`python - <<'PYEOF'`). `impl_guard` refused a script file under `C:/4DApp/recheck/T-AUD-447/` because that path is not in `### Files to touch ###`, so no helper file exists. The first inline attempt failed with a SyntaxError before any write (the heredoc was cut off), so nothing was written then.
- A theme search such as `remap|chip.?tuning|ECU tuning` counts once for each fact that cites it in `searches`. No fact used more than 6 `find` calls (3 regexes x 2 corpora at most).
- NW0169 is PARTLY on L0649 (tier `?`, untiered; step 1 allows PARTLY on it). The source says that NOx rises more than threefold when the Euro 6 cycle runs at -7 °C. That is the same direction under a different condition (lab cycle against remote sensing of older cars). The other choice was OPEN with L0649 as a near-miss. The reviewer can flip it from this evidence.

## Rulings
24 OPEN (Q01-Q09), 1 PARTLY (NW0169, L0649 line 116 of text/5b2d6e59.txt). No CONFIRMED, CONTRADICTED or DESIGN_PARAMETER: none of these DNALab research-index numbers is a tool choice, and no local document states any of them.

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-447 C:/4DApp/external_research/backlog_20261210/D03_wiki_only.csv` printed `OK T-AUD-447: 25 facts, CONFIRMED=0 PARTLY=1 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=24, questions=9` and exited 0 (P1). The previous decisive failure (`FAIL QUESTIONS_T-AUD-447.csv: no question rows` and empty verdicts, exit 1) is gone.
- Step 2: `git status --porcelain` listed only the four T-AUD-447 files and the RULING/QUESTIONS/progress-note files of the parallel rows T-AUD-446, 448 and 449.

## CODE REVIEW
No code changed. Data review: the frame columns and row order are unchanged (step 1 checks this). Every OPEN row has a question id, and every question has at least one OPEN row. The PARTLY quote was copied from L0649 `show` line 116, and step 1 confirmed it verbatim. Its fix_value names a value and a unit. Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:01:15Z | 2026-12-10T23:07:07Z | 5.9 | ABSENT |
