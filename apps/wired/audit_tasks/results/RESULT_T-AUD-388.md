# Result

## Status
completed

## Summary
I ruled the 26 claims of delta slice T-AUD-388 against the local documents that the sweep cited:
CONFIRMED=2, PARTLY=16, CONTRADICTED=0, OPEN=8. Step 1 prints P1 with exit 0. The ruling CSV and the generated
evidence log are committed on `audit-T-AUD-358` (d3a0a474). The note and this RESULT stay uncommitted for Cowork.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-388.csv` (CREATE: frame by `ruling.py build`,
  filled with the `csv` module; committed d3a0a474)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-388.md` (CREATE: First action only, not edited; committed d3a0a474)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-388.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-388.md` (CREATE, uncommitted)

## Commands executed
- Preconditions loop: printed `checked`, with no `MISSING` line.
- First action: `git status --porcelain` printed nothing, then `ruling.py --profile delta build T-AUD-388` printed
  `wrote RULING_T-AUD-388.csv and EVIDENCE_T-AUD-388.md: 26 claims` (P0).
- I read the cited lines plus about 30 lines around each, with `sed -n` for the `.md` files and a `splitlines()`
  reader for the PDF text files.
- I filled the CSV in two passes, each a Python `csv` script piped on stdin. Each quote is the full cited line,
  stripped.
- Verification steps 1 and 2, before and after the commit. Then `git add` of the two data paths, and
  `git commit` as its own command.

## Validation evidence
- Step 1: `OK T-AUD-388: 26 claims, CONFIRMED=2 PARTLY=16 CONTRADICTED=0 OPEN=8`, exit 0, before and after the commit.
  Before the fill it failed for the intended reason (`FAIL GK0105: verdict '' not one of [...]`, exit 1). That
  failure is gone.
- Step 2 after the commit:
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-388.md
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-389.md
  ?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-389.md
  ?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-389.csv
  ```
  The three `T-AUD-389` paths belong to the parallel row. Cowork commit 37ded3b0 notes that row. Those files appeared
  after my clean baseline, and I did not touch them.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-388: 26 claims, CONFIRMED=2 PARTLY=16 CONTRADICTED=0 OPEN=8`, exit 0 |
| 2 | MET (pending reviewer sample) | each verdict follows R2/R3. Both CONFIRMED rows rest on tier B/C petrol sources (L0901, L0929). Each note names the condition that the source states. See the note, `## Rulings (summary)` |
| 3 | MET for this row's scope | step 2 lists only this row's paths (the note; this RESULT once written; the data is committed), plus three `T-AUD-389` paths of the concurrent parallel row, which this row did not create |

## Decisions the task did not specify
- PDF text line numbers: the sweep counts lines with Python `splitlines()`, which also breaks on form feeds. In
  d9a5aeba, the cited lines 7973 and 526 are `sed` lines 7756 and 506. I quoted by `splitlines()` index, the same
  text that `doc_text()` checks against.
- "idle baseline" on the fault-card claims (W1xxx) is read as the healthy idle reading. The fault name is not a
  condition that any source could match.
- A different value under a different condition is OPEN, not PARTLY. Examples: L0933 gives 150-200 ppm HC for
  pre-catalyst idle settings, and L0878 gives 0.63 % CO at the catalyst inlet.
- Where cited documents tie on tier, `local_id` names the one whose line carries the value (W0145: L0873 over L0860).
- Commit scope: the RULING and EVIDENCE files only, as earlier ruling rows did (both are tracked for T-AUD-297..305).
  The note and the RESULT are left for Cowork, as in T-AUD-387.

## Pre-existing changes preserved
The baseline was clean on `audit-T-AUD-358` (HEAD 18d0868d). I left the concurrent row's `T-AUD-389` files
untouched.

## Rollback
Run `git -C repo revert d3a0a474` on `audit-T-AUD-358`, or reset that local commit before Cowork accepts it. Then
delete the two uncommitted files.

## Remaining risks or uncertainties
- These are judgement calls a reviewer may rule otherwise:
  - CK1538 is PARTLY: 0.1 V is read as lean in a worked example, not as a sensor-bias value.
  - W0121 is PARTLY: 2500 rpm is the Nevada I/M high-idle leg.
  - W1648 is CONFIRMED: the healthy-idle tailpipe table, with no fault named.
  - W0191 is PARTLY: the cited line is a drive-cycle peak statistic.
- My hand count in readiness line (c) was off by one (PARTLY 15 / OPEN 9). The file matches my per-claim rulings.
  The note records the correction.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-358
$ git -C repo log --oneline 18d0868d..HEAD
d3a0a474 data(T-AUD-388): delta ruling of slice T-AUD-388 (26 claims)
37ded3b0 T-AUD-364: task file (Plan REQUIRED), survey, sidecar with L1 rehearsal; 389/390 parallel-row note
```
37ded3b0 is Cowork's commit, which landed during this session. d3a0a474 is the only commit from this row.
