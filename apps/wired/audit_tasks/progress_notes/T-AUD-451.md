# T-AUD-451 progress note (D07 slice, local ruling)

## Readiness

- (a) Starting state matches: `git branch --show-current` = `audit-T-AUD-446`; `git status --porcelain` showed only
  T-AUD-446/450 note, RULING and QUESTIONS files (parallel rows); frame printed P0
  `wrote RULING_T-AUD-451.csv (25 facts) and QUESTIONS_T-AUD-451.csv (header only)`. Preconditions printed `checked`,
  no MISSING. HEAD at start 8b74162b, then 1ef37d3c (parallel row T-AUD-448 committed on the shared branch).
- (b) Step 1 fails for the intended reason before filling: `FAIL QUESTIONS_T-AUD-451.csv: no question rows` and
  `FAIL OW0247: verdict '' not one of [...]`, exit 1.
- (c) Decisive expected value: 25 facts (frame P0) whose verdicts sum to 25 in the step-1 line; F0940 and F0941 are
  PHYSICAL_CONSTANT so cannot be DESIGN_PARAMETER (dslice.py:40 NO_DESIGN); CONFIRMED needs tier A-C petrol.
- (d) No contradiction or missing decision: R1-R7 cover every column; no hand-back stop found.
- (e) Teach-back: fill verdict, evidence and searches for the 25 OPEN facts of D07 (OBDLab wiki fault profiles 4-12)
  from both local corpora, and group the OPEN ones into at most 9 questions. Decisive check: step 1 prints
  `OK T-AUD-451: 25 facts, ...` and exits 0.

## Assumptions worked past

- OW0285 / OW0286 (50 deg and 30 deg): ruled DESIGN_PARAMETER because the wiki line writes them as an example
  (`Much higher than spec (e.g., 50° vs 30°)`), not as a value true of engines. If the reviewer reads them as a claim
  about engines, they become OPEN (no local source gives an over-advanced reading); L0737 gives MBT 31° BTDC at one
  test point, a different quantity.
- OW0274 (ECT 85 °C, framed "ECT warm example"): ruled PARTLY on L0889 (tier B, 89 °C on one warm gasoline engine),
  not DESIGN_PARAMETER, because the wiki line `Warm (85 °C)` does not mark the value as an example.
- OW0287 (knock retard 0°, TIMING_OVER_ADVANCED) has the same quantity as OW0265; it reuses the same six knock
  searches instead of running six more.
- `searches` also names the survey regex `[0-9]{3} ?(mV|millivolt)` where its hits (L0960) decided the verdict
  (OW0260, OW0279).
- Single long `python - <<EOF` commands failed in the shell (`unexpected EOF while looking for matching '`, cut near
  line 34); the guard refuses a helper script outside `### Files to touch ###`. I split the CSV edits into six short
  `csv`-module calls, each a read-update-write of the task's own file.

## Work

Searches: `corpus_grep.py find` on the main corpus and on `--corpus $DELTA`, at most 6 per fact (counted per fact
in the `searches` cell). Tiers from `source_tiers/TIERS_T-AUD-*.csv`.

| anchor | verdict | local_id (tier) | basis |
|---|---|---|---|
| OW0247 | OPEN Q01 | - | no lambda value for misfire spikes |
| OW0250 | OPEN Q02 | - | no lean-misfire voltage |
| OW0255 | OPEN Q02 | - | no rich-misfire voltage |
| OW0256 | OPEN Q01 | - | L0134 gives rich misfire at 3-4 % CO (other quantity) |
| OW0257 | OPEN Q03 | - | only L0921 (X) |
| OW0259 | PARTLY | L0023 (D) | ideal trims within ±5 % (general, not exhaust leak) |
| OW0260 | PARTLY | L0960 (D) | normal switching 0.2-0.8 V at 2000 rpm |
| OW0262 | OPEN Q04 | - | no downstream voltage for air leak |
| OW0264 | PARTLY | L0960 (D) | lambda 1.0 ± 0.04 healthy |
| OW0265 | OPEN Q05 | - | no knock retard degrees |
| OW0266 | OPEN Q05 | - | no knock retard degrees |
| OW0267 | PARTLY | L0023 (D) | commanded EGR 0 % = off, 100 % = open |
| OW0268 | OPEN Q06 | - | no petrol NOx ppm; L0635 diesel |
| OW0271 | OPEN Q04 | - | L0921 (X) only; L0922 healthy 0.5-0.7 V |
| OW0272 | PARTLY | L0911 (untiered) | light-off 2 min after cold start |
| OW0273 | OPEN Q07 | - | only L0010 (X) |
| OW0274 | PARTLY | L0889 (B) | 89 °C one warm gasoline engine |
| OW0278 | OPEN Q08 | - | L0206 dilution effect only |
| OW0279 | PARTLY | L0960 (D) | 0 V constant at fuel cut-off |
| OW0280 | OPEN Q08 | - | L0555 0.04 % is analyser uncertainty |
| OW0281 | CONFIRMED | L0131 (C) | ambient O2 about 20.9 % |
| OW0284 | PARTLY | L0878 (B) | 5.5 deg BTDC at idle, one engine |
| OW0285 | DESIGN_PARAMETER | WIKI | "e.g." example |
| OW0286 | DESIGN_PARAMETER | WIKI | "e.g." example |
| OW0287 | OPEN Q05 | - | no knock retard degrees |

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-451 C:/4DApp/external_research/backlog_20261210/D07_wiki_only.csv
OK T-AUD-451: 25 facts, CONFIRMED=1 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=2 OPEN=14, questions=8
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-451.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-454.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-455.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-451.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-456.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-451.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-456.csv
```
- Step 1: P1, exit 0 (the earlier failure `FAIL QUESTIONS_T-AUD-451.csv: no question rows` is gone).
- Step 2: only T-AUD-451 paths plus the parallel rows T-AUD-454/455/456 files (not touched, not staged).

## CODE REVIEW

- No code changed; two data files only, edited with the `csv` module; frame columns and row order unchanged (step 1
  compares them with the slice).
- R4: no row rests on L0128 or on 4D rule text; CONFIRMED rests on tier C petrol (L0131); no PARTLY rests on tier X
  (L0921, L0010, L0139, L0156 used only as near-miss notes).
- R3: no CONTRADICTED; condition differences are named in each PARTLY note.
- PHYSICAL_CONSTANT facts (OW0280, OW0281) are not DESIGN_PARAMETER.
- Result: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish line | 2026-12-10T23:10:21Z | 2026-12-10T23:23:21Z | 13 | ABSENT |
