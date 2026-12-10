# Result

## Status
completed

## Summary
Read-only survey of the MF-001 / MF-005 `o2 >= 1.5` SUGGESTIVE edge (CK0514, CK0528), written to
`apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md` with sections Q1-Q5. The finding is not CONFIRMED:
S034.md:573 calls 1-2 % O2 "good", and S040.md:69 shows a post-catalyst single-cylinder misfire at 0.44 % O2. The FIX
candidate is `o2 > 1.0`, which rests on S032.md:261-262 ("Good O2 reading at the tailpipe should be under 1%") and
S035.md:15 ("Look for 1% or less"). Three points are OPEN for Cowork: the S034 dispute, the sampling point
(pre-cat baseline 1.12 %, S040.md:71) and the CK0484 cylinder-count scaling. Corpus (v7, 314 cases): no_fault 20 cases,
O2 0.1-2.0, 1 at `>= 1.5` (case_014); misfire 64 cases, O2 0.0-6.0, 40 at `>= 1.5`.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-409.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-409.md` (created)
- Outside the clone: `C:/4DApp/recheck/t409_q4.py` (throwaway read-only script, the recheck location in AGENTS.md)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && sed -n '26,29p;296,299p' labs/comlab/registry/rules/misfire.json`.
  Output: no status lines, `audit-T-AUD-409`, the P0 lines twice.
- Preconditions loop: `checked`, no `MISSING`.
- `grep -n` on verdicts.csv, claims_comlab.csv, FACTS.csv; `git show 98ccc0f6:labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv | grep -n CK0484`.
- `grep -n -i` and `sed -n` on sources S023, S032, S034, S035, S040, S066.
- `/c/4DApp/.venv/Scripts/python -I /c/4DApp/recheck/t409_q4.py apps/wired/v7/data/cases_petrol_v7.csv` (output in survey Q4).
- Verification steps 1 and 2.

## Validation evidence
```
$ grep -n "^## Q[1-5]" apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md
11:## Q1 Verdicts
28:## Q2 Healthy O2
49:## Q3 Misfire O2
71:## Q4 Corpus
118:## Q5 Proposal
$ git status --porcelain   (before the RESULT was written)
?? apps/wired/audit_tasks/progress_notes/T-AUD-409.md
?? apps/wired/audit_tasks/surveys/T-AUD-409_mf_o2_floor.md
```
After this RESULT, step 2 also lists `?? apps/wired/audit_tasks/results/RESULT_T-AUD-409.md`. All three paths are in the
write scope. There was no previous failure: the survey did not exist before.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints five headings `## Q1`-`## Q5` (above) |
| 2 | MET | Q1: verdicts.csv:92/:98/:465 + RULINGS@98ccc0f6 row; Q2/Q3: `S0NN.md:line` quotes; Q4: command + output; Q5: S034.md:573, S040.md:69, S032.md:261-262, S035.md:15 |
| 3 | MET | Step 2 lists only the three `### Files to touch ###` paths, uncommitted |

## Decisions the task did not specify
- I did not commit. The Verification step 2 accepts uncommitted files, and this is a Tier 2 survey that Cowork rules on.
- The S066 "about 5% O2 (4-cylinder)" value appears only in verdicts.csv:465 `source_value`, not in the S066.md excerpt.
  I cite it as a verdicts.csv value.
- In Q5, I chose `> 1.0` as the FIX candidate, not `>= 1.0`. Both quotes put healthy at "under 1%" / "1% or less", so
  1.0 itself is healthy.
- Q5 has three `OPEN:` points, each with a settling command. I did not use a number of my own.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
Delete the three untracked files (they are new and uncommitted). `git status --porcelain` then shows them removed.

## Remaining risks or uncertainties
- The `o2` pid sampling point (pre- or post-catalyst) decides whether `> 1.0` or 1.5 fits better (S040.md:71 pre-cat
  healthy 1.12). This is OPEN.
- S034 (1-2 % good) conflicts with S032 and S035. Cowork must rule on its weight.
- The session clock showed 140 s between the first and last reads (15:31:40Z to 15:34:00Z). It is recorded as read.

Branch and log: no commit made.
```
$ git -C repo branch --show-current
audit-T-AUD-409
$ git -C repo rev-parse HEAD
4aadbff3f115647799c6aa105dcb6b163f50d452   (unchanged from the start)
```
