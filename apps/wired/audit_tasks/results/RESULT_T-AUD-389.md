# Result

## Status
completed

## Summary
I gave all 26 claims of delta slice T-AUD-389 a verdict in
`labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-389.csv`: CONFIRMED=4, PARTLY=19, CONTRADICTED=0 and
OPEN=3. Each verdict rests on one cited local document, with a verbatim quote, the value the source states and a note
that names the condition difference. `ruling.py --profile delta check T-AUD-389` prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-389.csv` (created by the build, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-389.md` (created by the build, not edited)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-389.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-389.md`

## Commands executed
- Preconditions loop: printed `checked`, with no `MISSING` line.
- First action: `git status --porcelain` listed the three T-AUD-388 parallel files. The build printed
  `wrote RULING_T-AUD-389.csv and EVIDENCE_T-AUD-389.md: 26 claims` (P0).
- Check on the empty frame: 26 `FAIL ... verdict ''` lines, exit 1.
- Read the cited lines and their context in L0929/L0945, L0206, L0935, L0941, L0860, L0862, L0933 and L0951. I also
  read the L0960 line and `claims.csv` for 8 claims.
- Three `python -I -B -` stdin scripts filled the CSV with the `csv` module. Each one checked its quotes first.
- Verification steps 1 and 2 (see below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I ruling.py --profile delta check T-AUD-389
OK T-AUD-389: 26 claims, CONFIRMED=4 PARTLY=19 CONTRADICTED=0 OPEN=3
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-389.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-389.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-390.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-389.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-390.csv
```
(The run was before this RESULT existed, which adds `?? apps/wired/audit_tasks/results/RESULT_T-AUD-389.md`.)
The previous decisive failure, 26 empty-verdict FAIL lines with exit 1, is gone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-389: 26 claims, CONFIRMED=4 PARTLY=19 CONTRADICTED=0 OPEN=3`, exit 0 |
| 2 | MET (pending reviewer sample) | every note names the source condition; the four CONFIRMED rows use L0929 line 25, which is the claimed condition (converter not lighting off); see note § Rulings |
| 3 | MET | step 2 lists only my Files-to-touch paths plus the T-AUD-390 parallel-row files |

## Decisions the task did not specify
- PARTLY versus OPEN. A value inside or near the claimed range, or the same direction, under a different condition is
  PARTLY (the precedent is W1548/W1549 in RULING_T-AUD-334). A different quantity with no direction (W0227, W0567,
  W0568) is OPEN.
- W0581 rests on L0929 (tier C), not L0885 (tier B). L0885 gives a relative CO2 increase under EGR, a different
  quantity, so no verdict can rest on it.
- Tier ties between tier-C documents went to the document whose line is closest to the claim's context (note § Rulings).
- W0606 quotes L0929 at the line `| lambda | Should always be 1 or extremely close |` (sweep line 36). I copied a
  substring of that table row.
- No commit. The task names no commit and no deliverable for one, and Cowork committed the T-AUD-388 data and note
  itself (d3a0a474, 8646f556). HEAD `8646f556` on `audit-T-AUD-358` is unchanged by me.

## Pre-existing changes preserved
The T-AUD-388 files were present at the start, and Cowork committed them during the session. The T-AUD-390 untracked
files were not touched. `local_ruling/__pycache__/ruling.cpython-314.pyc` was already there: it is ignored, and I ran
my imports with `-B`.

## Rollback
`rm` the four untracked files listed under Files changed (none is tracked or committed).

## Remaining risks or uncertainties
- L0206's sweep line numbers do not match its 122-line text extract. The quotes are verified by content, not by
  line number.
- The PARTLY rulings for W0346 (typical idle NOx near 0 ppm against a >~1000 ppm suspicion threshold) and W0342/W0436
  (a 5 % leak example) rest on the direction only. A reviewer could rule them OPEN.
- The measured session time is 4.8 min (from `date -u`). It looks short, but I report it as measured.

Branch: `git -C repo branch --show-current` → `audit-T-AUD-358`. No commits made by this task, so there is no
`<base>..HEAD` log.
