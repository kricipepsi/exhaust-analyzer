# T-AUD-469 progress note (slice D25 of 29, wiki-only OPEN facts)

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the T-AUD-466..468 parallel files; the frame printed P0 `wrote RULING_T-AUD-469.csv (25 facts) and QUESTIONS_T-AUD-469.csv (header only)`. Preconditions printed `checked` with no `MISSING` line. Repo HEAD `dfff2acc6c9e609302354fb48b4a3f05124c5cd7`.
- (b) Step 1 fails for the intended reason before the fill: `FAIL QUESTIONS_T-AUD-469.csv: no question rows` and `FAIL W0964: verdict '' not one of [...]` for each row, exit 1.
- (c) Decisive expected value: 25 facts, one verdict each; the per-verdict counts must sum to 25, and `questions=N` must equal the number of distinct question ids on the OPEN rows (N ≤ 9). I compare my own tally with the P1 line.
- (d) No contradiction or missing decision blocks the work: R1-R7 decide every choice.
- (e) Teach-back: I give each of the 25 D25 facts one verdict from a search of the main and delta corpora (or DESIGN_PARAMETER from the wiki line), with one source, quote and values, and I group the OPEN facts into at most 9 questions. The decisive check is `dslice.py check T-AUD-469 ...` printing P1 and exit 0.

## Assumptions worked past

- The task lists `Skills: none`; I read `writing-4dapp-python-code` per `AGENTS.md`. No `.py` file is edited.
- The quotes, sources and searches were filled with `csv` through Python scripts fed on stdin (no script file: `impl_guard` refused a throwaway file under `C:/4DApp/recheck/T-AUD-469/`, so nothing was written there).
- W1237, W1238, W1242 (LambdaBand bands): ruled DESIGN_PARAMETER. The wiki presents them as thresholds of the tool's own discretiser (`LambdaBand`, GAS_VOCABULARY section 4.1 table and section 10.7 `lambda_chem`), not as values true of engines.
- W1051 (masking HC far above 1000 ppm): RULE_MASKING is a misfire fault signature (03_five_gases_reference.md:131), so not DESIGN_PARAMETER; ruled on L0148.
- W1003 (stuck-closed thermostat CO 3-5 %): the wiki row maps the fault to cold running (`RICH_MIXTURE (cold-running)`); L0124 speaks of a cold-running thermostat fault. Ruled PARTLY and the note names the condition gap.
- W1096 (lambda fault outside 0.97-1.03): L0206 gives 0.97-1.03 as the good-system guideline with a catalyst, not as a fault edge and not at idle. Ruled PARTLY, not CONFIRMED.
- The parallel-row files changed during the session: T-AUD-466..468 were committed by Cowork (HEAD moved from `dfff2acc` to `fa8bd243`), and T-AUD-470/471 files appeared. I did not touch them.

## Work

25 facts ruled from 44 `find` calls (counted from this session's command list) over the main and delta corpora (at most 6 per fact, shared calls counted for each fact they cover). Sources used: L0929 (C), L0130 (C), L0126 (C), L0122 (C), L0124 (C), L0148 (C), L0206 (C). Tier-X near-misses (L0152, L0125, L0127, L0921, L0150) are named only in notes and `why_suspect`.

| verdict | anchors |
|---|---|
| CONFIRMED | W1079, W1088 |
| PARTLY | W0964, W0967, W0999, W1003, W1006, W1051, W1091, W1096 |
| DESIGN_PARAMETER | W1237, W1238, W1242 |
| OPEN | W0966 (Q01); W0968, W0969, W0970 (Q02); W0986 (Q03); W1000 (Q04); W1004, W1005 (Q05); W1008 (Q06); W1052 (Q07); W1092, W1093 (Q08) |

## VERIFICATION GATE

- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-469 C:/4DApp/external_research/backlog_20261210/D25_wiki_only.csv` printed `OK T-AUD-469: 25 facts, CONFIRMED=2 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=3 OPEN=12, questions=8`, exit 0. This is P1. My tally (2+8+0+3+12 = 25; 8 distinct question ids) agrees. The earlier failure (`FAIL QUESTIONS_T-AUD-469.csv: no question rows`, `FAIL W0964: verdict ''`) is gone.
- Step 2: `git status --porcelain` lists my four paths plus the T-AUD-470/471 parallel-row files only (see RESULT).

## CODE REVIEW

- No code changed. Both CSVs were written with `csv.DictWriter`/`csv.writer`; only the R1 fill columns changed; row order and the frame columns are as framed (the script asserted 25 rows and the anchor set).
- Each quote was copied programmatically from the source line (`line()` returns the stripped source line), and step 1 checked each one verbatim.
- No CONFIRMED or CONTRADICTED rests on tier D, X, untiered or NON-PETROL; no PARTLY rests on tier X; no L0128 and no 4D rule text is cited.
- Result: clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, frame, search, fill, step 1 | 2026-12-10T23:55:57Z | 2026-12-11T00:06:10Z | 10 | ABSENT |
| note, RESULT, commit, step 1 re-run | 2026-12-11T00:06:10Z | 2026-12-11T00:07:07Z | 1 | ABSENT |
| total | 2026-12-10T23:55:57Z | 2026-12-11T00:07:07Z | 11 | ABSENT |
