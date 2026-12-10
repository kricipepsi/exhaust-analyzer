# Result

## Status
completed

## Summary
`RULING_T-AUD-390.csv` gives each of the 25 claims of delta slice T-AUD-390 a verdict against the documents the sweep
cited. The counts are CONFIRMED=3, PARTLY=17, CONTRADICTED=0 and OPEN=5. The 3 CONFIRMED (W0859-W0861) rest on the
Walker five-gas chart row for "properly functioning engine, but a converter that is not lighting off" (L0929, tier C).
Each verdict and its basis is in the progress note's `## Verdicts` table.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-390.csv` (created by build, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-390.md` (created by build, not edited)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-390.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-390.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, with no `MISSING` line.
- First action: `ruling.py --profile delta build T-AUD-390` printed P0 `wrote RULING_T-AUD-390.csv and EVIDENCE_T-AUD-390.md: 25 claims`, exit 0.
- `ruling.py --profile delta check T-AUD-390` on the empty frame (red): `FAIL W0713: verdict '' ...`, exit 1.
- Cited documents read with `sed -n` around each evidence line, and `grep -n` where lines had shifted.
- Two `C:/4DApp/.venv/Scripts/python.exe -I -` stdin runs filled the CSV with the `csv` module. Each quote was copied by
  the program from the document line.
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I ruling.py --profile delta check T-AUD-390` printed
  `OK T-AUD-390: 25 claims, CONFIRMED=3 PARTLY=17 CONTRADICTED=0 OPEN=5`, exit 0. The previous failure (empty verdicts,
  exit 1) is gone.
- Step 2: `git status --porcelain` lists my three files (`progress_notes/T-AUD-390.md`, `EVIDENCE_T-AUD-390.md`,
  `RULING_T-AUD-390.csv`) plus `progress_notes/T-AUD-364.md`. That last file belongs to parallel row T-AUD-364, which
  § Verification allows, and I did not touch it. This RESULT file is added after that run.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1, exit 0 |
| 2 | MET (pending reviewer sample) | verdicts follow R2/R3. Each note names the condition the source states (progress note table). The reviewer's re-read is still to come. |
| 3 | MET | step 2 lists only Files-to-touch paths plus the T-AUD-364 parallel-row note that § Verification allows |

## Decisions the task did not specify
- R3 "lowest tier letter" means the best-tier document among those the verdict rests on. A better-tier document that
  does not support the verdict is not named. Example: W0716 names L0206 (C), not the tier B L0878 catalyst-inlet value.
- I read the Walker chart's "converter not lighting off, due to contamination or physical damage" as the wiki's "failed
  cat", and its readings as tailpipe readings. This gives W0859-W0861 CONFIRMED. If the reviewer disagrees, those three
  rows become PARTLY.
- For W0714 and W0715 I used PARTLY ("value under a different condition") for numbers that sit inside the claim range
  but come from studies with no cam-timing fault. The alternative reading is OPEN.
- W0950 is OPEN. The claim is that lambda moves to 1.0 at 2500 rpm in a lean engine, and no cited line describes that
  movement.

## Pre-existing changes preserved
Before the build, `git status --porcelain` showed the untracked files of T-AUD-389. By the end they had left the
working tree, and the T-AUD-364 note had appeared. I made neither change, because both are parallel rows. I did not
touch either.

## Rollback
Delete the four untracked files listed under Files changed (none is tracked, and nothing was committed).

## Remaining risks or uncertainties
- The extracted texts of five `.pdf` sources have line numbers that differ from the sweep's `path:line` (re-extracted
  2026-12-10). One example: `b25d8bf0.txt` has 122 lines, but the evidence cites :170 and :190. The quotes are verbatim
  in the current text, and `check` passes. Other rows that rely on the sweep line numbers could still point to the
  wrong lines.
- The W0714 quote is a whole OCR line from a two-column PDF, so it carries text from the next column as well.

## Git
Data row on `audit-T-AUD-358`. The task names no commit and no `fix/` branch, so I made no commit.
- `git -C C:/4DApp/repo branch --show-current` -> `audit-T-AUD-358`
- `git -C C:/4DApp/repo rev-parse HEAD` -> `a0143ee2ea142d90ef518c26a4057f87bee26132` (unchanged; no commit of mine)
