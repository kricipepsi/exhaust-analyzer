# Result

## Status
completed

## Summary
I gave each of the 18 documents of slice T-AUD-387 a source tier, a one-sentence reason and a verbatim evidence line in
`labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-387.csv`. Counts: A=0, B=10 (one OSU PhD dissertation and
nine journal or conference papers), C=1 (L0200, Crypton analyser-maker sheet), D=1 (L0956, Chapter3 saved book text) and
X=6 (agent-memory compilations L0916, L0918, L0919, L0920, L0923, L0924). `tiers.py check` prints P1 with exit 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-387.csv` (CREATE: frame by `tiers.py build`, filled with the `csv` module; committed d12a09fa)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-387.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-387.md` (CREATE, uncommitted)

## Commands executed
- Preconditions command -> `checked`, no `MISSING` line.
- First action -> `git status --porcelain` empty, then `wrote TIERS_T-AUD-387.csv: 18 documents` (P0).
- `tiers.py check T-AUD-387` on the empty frame -> `FAIL ...` lines, exit 1 (red).
- `$PY -I C:/4DApp/recheck/T-AUD-387/fill.py TIERS_T-AUD-387.csv` -> `filled 18`.
- Verification steps 1 and 2 (below); `git add` of the CSV, then `git commit` on `audit-T-AUD-358`.

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I tiers.py check T-AUD-387` ->
  `OK T-AUD-387: 18 documents, A=0 B=10 C=1 D=1 X=6`, exit 0. I ran it before and after the commit. This equals the
  value I derived from the reading before the fill.
- The previous decisive failure (`FAIL ...: tier '' not one of A B C D X`, reason and evidence too short) is absent: there is no FAIL line.
- Step 2: `git status --porcelain` before the commit: `?? apps/wired/audit_tasks/progress_notes/T-AUD-387.md`,
  `?? labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-387.csv`. After the commit: the note (and this RESULT) only.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-358
$ git -C repo log --oneline bffffcbd..HEAD
d12a09fa data(T-AUD-387): source tiers for slice T-AUD-387 (18 documents)
```

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-387: 18 documents, A=0 B=10 C=1 D=1 X=6`, exit 0 |
| 2 | MET (reviewer sample pending) | per-row reasoning in the progress note; each evidence line is the masthead, footer or compilation line that the reason names |
| 3 | MET | step 2 lists only the CSV and the note (and the RESULT once written); nothing outside Files to touch |

## Decisions the task did not specify
- L0861: a PhD dissertation is not named in R2. I ruled it B (named author, university graduate school, committee approval). C and D do not fit.
- L0200: the LOCAL_SOURCES `origin` lead says "publisher not named". But the text ends `Crypton Diagnostic Equipment Home` (an analyser maker's site footer). I ruled it C. The alternative is D, if the reviewer judges that the footer is not a masthead.
- L0956: the path is under `memory\` but the file is one human-written chapter, not a `0NN_automotive-<topic>` compilation. It has no AI sign and no author, publisher or URL, so I ruled it D. Its evidence `db_title: Chapter3.pdf` shows a bare saved file with no publisher.
- For the X notes, the evidence is the `*Compiled from N source documents*` line, because the files have no markdown heading.
- Commit scope: I committed only the CSV, as the sibling row T-AUD-386 did (commit 48399d1a). The note and the RESULT stay uncommitted for Cowork.
- The six X reasons contain the literal text `memory\ db_path` (Python kept the backslash). This is cosmetic.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). Nothing else was touched.

## Rollback
`git -C repo revert d12a09fa` on `audit-T-AUD-358` (or `git reset` of that local commit before Cowork accepts it). Delete the two uncommitted files.

## Remaining risks or uncertainties
- L0200 (C or D) and L0861 (B for a thesis) are judgement rows. The reviewer can flip them from the recorded evidence.
- Session time: 3 minutes by the clock (11:51:53Z to 11:54:01Z). Context: ABSENT (no meter in this session).
