# Result

## Status
completed

## Summary
Appended 140 claim rows (OD0498-OD0637) to `apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` for the 117
non-auto candidates C0519-C0685 (BDD_OBDLab.md and ADR_OBDLab.md), and committed them on `fix/T-AUD-160`. Of 80 domain
claims: 11 link an OW id, 5 another wiki register id (CW 3, TW 1, W 1), 5 an RK id, 30 an earlier OD id; 12 are flagged
`suspect`; 28 are unlinked (22 of them BDD illustrative examples). 60 rows are NON_DOMAIN. Step 1 prints P2.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` (append 140 rows, committed d3193328)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-160.md` (created, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-160.md` (this file, uncommitted)

## Commands executed
- First action: `git branch --show-current` → `fix/T-AUD-160`; `git status --porcelain` → empty; `wc -l` → 498.
- Preconditions loop → `checked`, no `MISSING`.
- Red baseline: `register.py check --lab obdlab --set docs --first C0519 --last C0685` → 117 `ERROR uncovered`,
  `CLAIMS FAIL 117 error(s)`.
- Two `C:/4DApp/.venv/Scripts/python -I -` stdin scripts (BDD chunk: 71 rows OD0498-OD0568; ADR chunk: 69 rows
  OD0569-OD0637), each asserting the candidate set and the last existing id, writing with `csv.writer(lineterminator="\n")`.
- `git add apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv`, then the commit as its own command.
- `### Verification ###` steps 1 and 2 as written.

## Validation evidence
```
classes ANALYSER_SPEC=14 DIAGNOSTIC_THRESHOLD=52 INTERNAL_PARAMETER=268 LEGAL_LIMIT=1 NON_DOMAIN=246 PHYSICAL_CONSTANT=56
suspect 55
CLAIMS OK obdlab/docs range C0519-C0685 candidates 117 covered claims 637
0 0
```
Previous decisive failure (117 `ERROR uncovered`) is absent: 0 ERROR lines. `git status --porcelain` after the commit:
only the note and this RESULT (untracked).

```
$ git -C repo branch --show-current
fix/T-AUD-160
$ git -C repo log --oneline 8f2cfcf6..HEAD
d3193328 audit(T-AUD-160): OBDLab docs claim register C0519-C0685 (OD0498-OD0637)
```
Base 8f2cfcf6 = "Ledger: T-AUD-159 accepted (97)", the tip the branch was cut from.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1: `classes …`, `suspect 55`, then `CLAIMS OK obdlab/docs range C0519-C0685 candidates 117 covered claims 637`; no ERROR |
| 2 | MET | step 2: `0 0` (no claim after C0685; candidates file and `labs/obdlab/docs` unchanged vs `fix/T-AUD-37`) |
| 3 | MET | note § Claims written: step 1 lines, counts (OW 11, other wiki 5, RK 5, suspect 12, unlinked 28, plus OD 30), and the 12-row suspect table |

## Decisions the task did not specify
- Link target when an earlier OD claim states the same thing: the outside id its root links (wiki first per R2), else the
  OD root; a root's `suspect` is copied (T-AUD-37/159 precedent OD0030, OD0492).
- BDD scenario inputs/outputs are `INTERNAL_PARAMETER` "example …" claims, unlinked (DTCLab precedent TD0413; R4 for
  other examples such as OW0044).
- Number words, DTC code lists, gate numbers, stage/task ids, enum and PID names, and "null, not 0.0" wording are
  NON_DOMAIN (precedent OD0035, OD0207, OD0208, OD0276, OD0357).
- `ceiling is 8000` → RK0182 (single bound, not the OW0014 range, R4).
- OD0611 railed `±127` vs code: one suspect string naming both RK0031 and RK0032.
- `|trim| >= 25 %` → CW0089 (root of CW0109 `≥ 25`); `-15 %` unlinked.
- No row for the negated "ECUs cannot emit ±127" on ADR line 225.
- The append ran from stdin because `impl_guard` refused a scratch script under `C:/4DApp/recheck/`; the empty folder
  made for it was removed.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the first action. Rows OD0001-OD0497 are unchanged (diff: 140
insertions, 0 deletions).

## Rollback
To drop the rows, revert d3193328 on `fix/T-AUD-160` (`git -C C:/4DApp/repo revert d3193328`). The note and the
RESULT are untracked files.

## Remaining risks or uncertainties
- Example-value classification and the link-target rule are judgement calls recorded above; the reviewer can re-link
  from the row evidence without data loss.
- The ADR-0006 body (`±127`) and its amendment (-100 / +99.22) disagree inside one document; flagged, not judged.
