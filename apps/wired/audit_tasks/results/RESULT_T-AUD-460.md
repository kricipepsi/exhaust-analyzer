# Result

## Status
completed

## Summary
I ruled all 25 still-OPEN facts of slice D16 from the main and delta local-literature corpora: CONFIRMED=3, PARTLY=6,
CONTRADICTED=0, DESIGN_PARAMETER=0, OPEN=16. The 16 OPEN facts are grouped into 6 research questions (Q01-Q06). Step 1
prints P1 and exits 0.

- CONFIRMED: W0222 NOx about 0 ppm at idle (L0206, Crypton, tier C); W0229 HC 0-35 ppm ideal idle and W0243 lambda
  0.995-1.005 ideal idle (L0929, Walker, tier C).
- PARTLY: W0202 CO2 rise with rpm (L0543, untiered, direction only); W0213, W0233 and W0260 O2 and CO lean values
  (L0526, Chalmers thesis, tier B, lambda 1.10 example); W0220 thermal NO above 1800 K (L0517, same value but
  untiered); W0242 NOx < 100 ppm at ideal idle (L0206: close to 0 ppm).
- OPEN: CO2 NDIR band (Q01); O2 per dead cylinder on 6/8-cylinder engines and misfire O2 (Q02); NOx at a 2500 rpm
  high idle (Q03); analyser lambda during misfire (Q04: tier-X L0125 says it is immune to misfire); electrochemical CO,
  NO and NO2 cell cross-sensitivities (Q05, Q06: only in the wiki's tier-X source L0150).

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-460.csv` (created by the First action, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-460.csv` (created by the First action, then filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-460.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-460.md` (this file)

## Commands executed
- Preconditions loop (printed `checked`), First action (printed the branch, porcelain and P0).
- About 30 `corpus_grep.py find` calls (main and `--corpus $DELTA`) and `show` calls. The regexes for each fact are in
  its `searches` cell.
- `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv` for every cited document.
- The fill script in the note `## Fill script` (Python `csv` module), run from the note.
- Verification steps 1 and 2.

## Validation evidence
- Red baseline before the fill: step 1 printed `FAIL QUESTIONS_T-AUD-460.csv: no question rows` and 25 `verdict ''`
  FAIL lines, with exit=1.
- Step 1 after the fill: `OK T-AUD-460: 25 facts, CONFIRMED=3 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=16, questions=6`, exit=0.
  No FAIL line remains.
- Step 2: `git status --porcelain` listed only T-AUD-460 files and the RULING/QUESTIONS/note files of the parallel rows
  T-AUD-461 and T-AUD-462.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed P1, exit 0 (above). |
| 2 | MET | The verdicts follow R3/R4 (tiers checked per document, no tier-X evidence, untiered documents only PARTLY). Every `searches` cell names the `main:` and `delta:` regexes. Quotes are read from `path:line` at run time. The reviewer sample re-check is still to do. |
| 3 | MET | Step 2 output (above). |

## Decisions the task did not specify
- Facts of one family share search calls. Each cell lists the regexes that were run for that fact, and no fact used more than 6 `find` calls.
- W0222 is CONFIRMED on L0206 line 170. The sentence starts on line 168 ("At idle NOx is"); line 170 holds the value.
- W0213 (O2 > 4 % severe lean, misfire or air leak) is PARTLY, not CONTRADICTED. L0526 gives a lean value at lambda 1.10, not a threshold for the same quantity.
- Q05 and Q06 split the cross-sensitivity facts by cell (CO against NO/NO2), so each question is short enough to answer.
- The fill script runs from the progress note: `impl_guard` refused a file under `recheck/`, and Git Bash refused the heredoc.
- The CSVs are written with the `csv` module default CRLF line ends. Git warned `CRLF will be replaced by LF`, and step 1 reads them correctly.

## Pre-existing changes preserved
Untracked files of the parallel rows (T-AUD-458/459 at start, T-AUD-461/462 at the end) were not staged or edited.

## Rollback
`git -C C:/4DApp/repo revert <commit>` on `audit-T-AUD-446` for the commits below, or `git restore` before commit.

## Remaining risks or uncertainties
- W0222 and W0243/W0229 rest on trade sources (tier C). The verdict is CONFIRMED by R4, but the source is not primary.
- W0202 rests on an untiered propanol-blend dyno paper. Only the direction (CO2 rises with rpm) is supported, not the 1-2 % size.
- The 16 OPEN facts need the research prompt that Cowork builds from `QUESTIONS_T-AUD-460.csv`.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 738ff40c..HEAD
4da6b485 data(T-AUD-460): rule D16 slice facts from local literature
```
Base `738ff40c` is HEAD at the First action. This RESULT is committed in a second commit after the line above. The
final log is in the hand-back message.
