# Result

## Status
completed

## Summary
Ruled the 187 RULE rows `CK1331`–`CK1615` of `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers (CW, W, TW, OW, NW, SW, VW) and `wiki_claims_closing.csv`. Only `wiki_claim`, `wiki_value`, `verdict` and `note` changed. Verdicts: CODE_ONLY 128, MATCH 29, MISMATCH 10, INTERNAL 20 (total 187). The COMLab sheet is now complete: `CROSSCHECK OK crosscheck_comlab.csv rows 1338`. Two soft spec findings are recorded in `progress_notes/T-AUD-52.blocker.json`: the First action literal 186 against the actual 187 (= P2), and `### Context ###` omitting `tag_discriminator.yaml` (1 row, CK1615).

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (187 rows ruled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-52.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-52.blocker.json` (created; soft-only record, authorised by the dispatch header; validator `OK`)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-52.md` (this file)

## Commands executed
- First action and Preconditions (verbatim): `fix/T-AUD-52`, empty status, slice count 187; `checked`, no `MISSING`.
- Baseline step 1: 187 `verdict 'RULE'` errors, 0 other ERROR lines (rc=1).
- Register searches: a read-only helper `/tmp/s.py` (regex over the quantity, condition and value columns of the seven registers, with closing values shown).
- `C:/4DApp/.venv/Scripts/python.exe -I /tmp/rule52.py grep` (dry run: re-ran both grep patterns of every CODE_ONLY and INTERNAL row on the root claims), then `… write table`.
- `validate_blocker_record.py progress_notes/T-AUD-52.blocker.json` → `OK`.
- `### Verification ###` steps 1 and 2 (verbatim).

## Validation evidence
```
# step 1
0
0
CROSSCHECK OK crosscheck_comlab.csv rows 1338
# step 2
0
187
CK1331
CK1615
```
Previous decisive failure absent: 187 RULE errors at baseline → 0. Field compare against `86f9256`: 187 changed rows, `other fields changed: []`. CSV has 0 `\r` bytes. The script asserted a byte-identical `csv` round-trip before writing.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-52
$ git -C repo log --oneline 86f9256..HEAD
1072dcb docs(T-AUD-52): rule COMLab code-vs-wiki slice 7 (CK1331-CK1615, 187 rows; sheet complete)
e454ab7 T-AUD-52: author slice 7 of 7 (187 RULE rows, sheet complete)
```
(`e454ab7` is Cowork's task-authoring commit. This RESULT is committed after these lines are captured, in a second commit on the same branch.)

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `0`, `0`, `CROSSCHECK OK crosscheck_comlab.csv rows 1338` (P4, no other ERROR, P6) |
| 2 | MET | step 2 prints `0`, `187`, `CK1331`, `CK1615` |
| 3 | MET | `progress_notes/T-AUD-52.md` § Rulings: a 187-row table (claim, code value, wiki claim, wiki value, verdict) and the count of each verdict |

## Decisions the task did not specify
- Slice count: P2 (187) over the First action literal (186). Ruled CK1615 (`tag_discriminator.yaml`), which Context omits (soft findings 1 and 2).
- Delta rows in `entries.yaml` (changes from the certified baseline) are CODE_ONLY when the wiki states only gas levels for the fault, as accepted CK0626. R3's fault-signature MISMATCH rule was applied to level rows only (CK1486, CK1493, CK1505, CK1522, CK1524, CK1538, CK1543).
- CK1336 → MATCH W0933 (closing ≥ 80 °C, warm engine before gas interpretation), while CK1368 → MISMATCH CW0184 (catalyst monitor gate, as CK1072).
- CK1371 → MATCH TW0238: the code line itself states the per-litre rate. CK1331 → CODE_ONLY (direction toward 0 %, not a band end).
- Era lambda-tolerance suspects (CK1386/CK1391/CK1396) are judged wrong as defects because they compare against the MOT legal band (another quantity). The rows are MATCH CW0153–CW0155.
- The full list, with reasons, is in the progress note under `Judgement calls`.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start. No file outside the write scope was touched; the throwaway scripts live in the user temp directory (`/tmp`), outside the clone.

## Rollback
`git -C repo revert 1072dcb` (and the RESULT commit), or `git -C repo checkout 86f9256 -- apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` on the task branch.

## Remaining risks or uncertainties
- Judgement rulings a reviewer may re-rule from the notes: CK1336 (W0933 against CW0184), CK1360 (CW0434 against OW0126), CK1364 (TW0511 against OW0095), CK1371 (per-litre scaling), CK1416 (CW0364 against CW0116), and CK1386/CK1391/CK1396 (suspect judged wrong).
- CODE_ONLY rests on regex search of the registers. A wiki claim phrased with words that no pattern hit would be missed; each co-hit found was read and named in its note.
