# Result

## Status
completed

## Summary
I ruled the 186 RULE rows `CK0899`–`CK1106` of `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers (CW, W, TW/OW and the others) and `C:/4DApp/external_research/wiki_claims_closing.csv`. Only `wiki_claim`, `wiki_value`, `verdict` and `note` changed, and the sheet was written with Python `csv`. Verdicts: `INTERNAL` 77, `CODE_ONLY` 59, `MATCH` 27, `MISMATCH` 23 (total 186). The full table, the precedents followed and the judgement calls are in `progress_notes/T-AUD-50.md`.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: 186 rows changed in 4 fields (186 insertions, 186 deletions).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-50.md`: created.
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-50.md`: created (this file).

## Commands executed
- First action: `git branch --show-current` → `fix/T-AUD-50`; `git status --porcelain` → empty; slice count → `186`.
- Preconditions loop → `checked`, no `MISSING`.
- Baseline step 1 → `559`, `0`.
- Register searches: a read-only Python grep over the 7 registers plus the closing file, by quantity, condition and value (patterns are in each CODE_ONLY note).
- Rulings: five `C:/4DApp/.venv/Scripts/python.exe -I -` stdin runs. Each one read the sheet, asserted a byte-identical `csv` round-trip, asserted that each target row is a slice RULE row and that each cited `wiki_claim` is a root claim, filled `wiki_value` (the closing value for `FIX_` claims) and wrote the sheet with `\n` line ends. The last run set the 77 registry rows to INTERNAL and asserted that no slice RULE row is left.
- Verification steps 1 and 2, verbatim.
- Field compare against `git show 2cddf3a:…/crosscheck_comlab.csv`.

## Validation evidence
```
# step 1
373
0
# step 2
0
186
CK0899
CK1106
```
- Expected: step 1 prints P4 = 373, then 0. Step 2 prints 0, P2 = 186, `CK0899`, `CK1106`. All lines match.
- Previous decisive failure absent: the baseline printed 559 RULE errors, and now 373 remain (all outside the slice). No other `ERROR` line.
- Field compare: `changed 186 other fields changed: [] {'INTERNAL': 77, 'CODE_ONLY': 59, 'MISMATCH': 23, 'MATCH': 27}`, and the sheet has 0 `\r` bytes.

## Criteria
| # | Verdict | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints `373` then `0`. |
| 2 | MET | Step 2 prints `0`, `186`, `CK0899`, `CK1106`. |
| 3 | MET | `progress_notes/T-AUD-50.md` § Rulings has a 186-row table (claim, code value, wiki claim, wiki value, verdict) and the verdict counts. |

## Decisions the task did not specify
- CK0939: applied the R3 fault-name rule to gas state LEAN_MIXTURE → MISMATCH vs W0416 (> 1.05), although W0416 names no cranking condition.
- CK0950: MATCH TW0434 (POA oil-burn lambda ≈ 1.00, condition `POA_HISTORY`).
- CK1070: W0871 (GASLab, earlier in the R2 order) instead of TW0440, which slice 3 used for CK0700.
- CK1006 → root CW0106 (the coolant row CW0107 is its `same_as`). CK1072 → root CW0184 (TW0118 chains to it).
- CK1014: compared the post-repair pass target to W0174 (≤ 50), not to the W1081 fault boundary (> 100) → MISMATCH.
- CK1097–CK1099: the 2500 rpm post-repair targets were compared to the healthy-cat "pristine tailpipe" claims W0874–W0876 (idle and 2500 rpm), not to the idle-only claims.
- CK1095/CK1096: typical pre-cat point values that lie inside the wiki range but are not its ends → MISMATCH (R3 allows a MATCH only on an end or element).
- CK1060/CK1067: TW0248 (the P0016 detection threshold) treated as another quantity → CODE_ONLY.
- Rulings were applied in five stdin batches, because `impl_guard` refused a helper script file outside `### Files to touch ###` and a single large heredoc failed in bash before Python ran.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). No other file was touched in the clone.

## Rollback
To undo, run `git revert fa75f06` on `fix/T-AUD-50`, or `git restore --source 5acfcf4 -- apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`.

## Remaining risks or uncertainties
- The judgement calls above are the rows most likely to be re-ruled. Each row's `note` names the wiki claim and the condition used.
- CK0950 and slice 3 disagree on POA lambda: CK0504/CK0506 are CODE_ONLY and were missed by a `POA_SIGNATURE`-only grep, while TW0434 states POA lambda ≈ 1.00. I did not change them (out of slice).
- Outside the clone, before the guard refused the helper file, Bash wrote a throwaway read-only search helper `C:/4DApp/recheck/aud50/s.py` and a listing `rows.txt` (the contract's place for throwaway files). They are not task deliverables.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-50
$ git -C C:/4DApp/repo log --oneline 2cddf3a..HEAD
fa75f06 docs(T-AUD-50): rule COMLab code-wiki slice 5 (CK0899-CK1106, 186 rows)
5acfcf4 T-AUD-50: author slice 5 of 7 (186 RULE rows)
```
(Captured before this RESULT was committed. One more commit, `docs(T-AUD-50): RESULT`, follows on the same branch. `5acfcf4` is Cowork's authoring commit.)
