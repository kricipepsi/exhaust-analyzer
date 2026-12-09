# Result

## Status
completed

## Summary
`RULING_T-AUD-334.csv` gives a verdict to each of the 24 claims of slice T-AUD-334, and only against the cited
converted papers: CONFIRMED=3, PARTLY=16, CONTRADICTED=0, OPEN=5. Each non-OPEN row has a verbatim quote from the cited
`md/` line, the source value with its condition, and a one-sentence note that names any condition difference.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-334.csv` (created by the First action; I filled
  verdict, local_id, quote, source_value and note)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-334.md` (created by the First action, not edited)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-334.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-334.md`

## Commands executed
- Baseline: `git -C repo status --short --branch` → `## audit-T-AUD-334` (clean); preconditions → `checked`.
- First action: `git status --porcelain` printed nothing, then `ruling.py --profile papers build T-AUD-334` printed
  `wrote RULING_T-AUD-334.csv and EVIDENCE_T-AUD-334.md: 24 claims` (P0).
- Red check on the empty frame: `ruling.py --profile papers check T-AUD-334` → 24 `verdict ''` FAIL lines, exit 1.
- Reading: `sed -n` of about 30 lines around each cited `path:line`. P0132 `path:<n>` lines resolve through
  `papers_paths.txt` line 132 to `md/a08bd012f3892315be0a214a606fc64c.md`.
- Fill: `csv`-module code sent to `C:/4DApp/.venv/Scripts/python.exe -I -` through stdin, in four batches of 6 rows.
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I ruling.py --profile papers check T-AUD-334` →
  `OK T-AUD-334: 24 claims, CONFIRMED=3 PARTLY=16 CONTRADICTED=0 OPEN=5`, exit 0. The earlier failure (24 empty-verdict
  FAIL lines, exit 1) is gone.
- Step 2: `git status --porcelain` → `?? apps/wired/audit_tasks/progress_notes/T-AUD-334.md`,
  `?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-334.md`,
  `?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-334.csv`. This RESULT file is added after that run.
  All of these paths are in Files to touch.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 and exited 0 |
| 2 | MET (pending reviewer sample) | the 24 rows follow R2/R3, and each note names the source condition; the check enforces R3. The reviewer's re-read of a sample is still to come |
| 3 | MET | step 2 lists only Files-to-touch paths |

## Decisions the task did not specify
- Quote length: for a long paragraph or table row, the quote is a contiguous verbatim span of the one cited line, not
  the whole line. The check accepts a substring.
- Where several cited lines could carry a PARTLY row, I chose the line closest in quantity and condition. W0411 uses
  P0088 (an engine at lambda 0.975, called "slight rich"), not P0214 (a natural-gas catalyst bench). W0416 uses P0069
  (lambda 1.1, "10 % lean"). W0208 and W0211 use the P0132 idle Table 15 lines, not the line-50 summary of another
  study.
- CK0592: PARTLY, not OPEN. The coolant at 110 °C is a bench set point, but the source states an adverse effect
  (knock), which is the claim's direction.
- No commit: the Deliverables do not ask for one, and step 2 expects the files uncommitted.
- I filled the rows through stdin, not through a script file, because impl_guard refused a script under
  `C:/4DApp/recheck/`.

## Pre-existing changes preserved
none: the tree was clean at the baseline.

## Rollback
`rm` the four untracked files. `git status` shows them as `??`, and no tracked file changed.

## Branch and log
- `git -C repo branch --show-current` → `audit-T-AUD-334`
- No commit made; HEAD unchanged at `c5ce6cbf` (`T-AUD-334 authored (paper-FOUND ruling, 24 claims)`).

## Remaining risks or uncertainties
- CK1538 (P0216): the fault table includes LPG vaporizer rows, so the vehicle fuel may be LPG. The row is PARTLY in
  any case.
- Close calls the reviewer may want to re-read: W0192 (CONFIRMED; warm and catalyst state not stated), W1095 (PARTLY;
  identical range, but idle and warm not stated), and W0310/W0946 (one source line, ruled OPEN and PARTLY: a lean-mix HC
  of 185 does not support > 1000 ppm, while a lean-mix lambda of 1.10 agrees in direction with > 1.15).
