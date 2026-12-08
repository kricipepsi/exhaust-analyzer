# Result

## Status
completed

## Summary
Re-checked all 15 MISMATCH rows (`CK0009`, `CK0179`, `CK0208`, `CK0397`, `CK0440`, `CK0460`, `CK0537`, `CK0538`, `CK0544`, `CK0546`, `CK0547`, `RK0087`, `RK0088`, `RK0204`, `RK0096`) against current code and wiki lines and registers. Re-valued `CW0437` in `comlab_wiki_claims.csv` per R1, updated all 15 rows across `crosscheck_comlab.csv`, `crosscheck_obdlab.csv`, and `crosscheck_dtclab.csv` per R2 (5 `MATCH`, 10 `MISMATCH`, 0 `no ruling found`), and recorded a soft `SCOPE` finding in `T-AUD-235.blocker.json` for `claims_comlab.csv` (`CK0397`, `CK0440`) not being in `### Files to touch ###`.

### R3 Table (0 `no ruling found` rows)
| id | verdict | sides now | ruling or "no ruling found" |
|---|---|---|---|
| CK0009 | MATCH | code `|trim| ≤ 5.0` / wiki `|trim| ≤ 5` | MATCH after `G14 T-AUD-95` (`T-AUD-95.md:5`) |
| CK0440 | MATCH | code `≥ 1.05` (line `> 1.05`) / wiki `> 1.05` | MATCH after `G14 T-AUD-95` (`T-AUD-95.md:15`; `claims_comlab.csv` outside write scope) |
| RK0087 | MATCH | code `0.0 - 200.0` / wiki `0–200` | MATCH after `G10 T-AUD-89` (`T-AUD-89.md:4-6`) |
| RK0088 | MATCH | code `-40 - 140` / wiki `−40–140` | MATCH after `G10 T-AUD-89` (`T-AUD-89.md:7-9`) |
| RK0096 | MATCH | code `> 30` / wiki `> 30` | MATCH after `G13 T-AUD-93` (`T-AUD-92.md:14-17`) |
| CK0179 | MISMATCH | code `-200.0 – 198.44` / wiki `−200…+198.4` | `G14 T-AUD-95 note:4` (wiki rounded to `−200…+198.4` vs code `-200.0–198.44`) |
| CK0208 | MISMATCH | code `-200.0 – 198.44` / wiki `−200…+198.4` | `G14 T-AUD-95 note:4` (wiki rounded to `−200…+198.4` vs code `-200.0–198.44`) |
| CK0397 | MISMATCH | code `14 – 16` (line `[14,18]` + `(16,18]` leak) / wiki `[14, 18]` | `G10 T-AUD-89 note:12-15` (lines now agree, `claims_comlab.csv` outside write scope) |
| CK0460 | MISMATCH | code `≥ 200.0` / wiki `300–500` | `G8 T-AUD-84 note:10-13` |
| CK0537 | MISMATCH | code `0.5` / wiki `0–0.35` | `G14 T-AUD-95 note:13-14` |
| CK0538 | MISMATCH | code `≤ 50.0` / wiki `< 100` | `G3 T-AUD-67 note:3-4,8-9` |
| CK0544 | MISMATCH | code `≤ 0.05` / wiki `0.1 – 0.3` | `G3 T-AUD-67 note:3-7` |
| CK0546 | MISMATCH | code `≤ 0.5` / wiki `0–0.35` | `G14 T-AUD-95 note:13-14` |
| CK0547 | MISMATCH | code `50.0` / wiki `< 100` | `G3 T-AUD-67 note:3-4,8-9` |
| RK0204 | MISMATCH | code `140.0` / wiki `−40–140` | `G10 T-AUD-89 note:7-9` (max `140.0` matches upper bound, compared to range `−40–140`) |

## Files changed
- `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` (MODIFY: `CW0437` value/suspect)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: 11 rows)
- `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` (MODIFY: 3 rows)
- `apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv` (MODIFY: 1 row)
- `apps/wired/audit_tasks/progress_notes/T-AUD-235.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-235.blocker.json` (CREATE, soft `SCOPE` record)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-235.md` (CREATE)

## Commands executed
- `First action` + `Preconditions` + baseline `Verification` steps 1 & 2 (`RECHECK FAIL 15 of 15`, `GATES OK 19`)
- `validate_blocker_record.py` on `T-AUD-235.blocker.json` (`OK   apps\wired\audit_tasks\progress_notes\T-AUD-235.blocker.json`)
- Python `csv.DictWriter` updates to `comlab_wiki_claims.csv`, `crosscheck_comlab.csv`, `crosscheck_obdlab.csv`, `crosscheck_dtclab.csv`
- Final `Verification` steps 1 & 2 (`RECHECK OK 15`, `GATES OK 19`) and `git status --porcelain`

## Validation evidence
- Step 1 before: `RECHECK FAIL 15 of 15`
- Step 2 before: `GATES OK 19`
- Step 1 after: `RECHECK OK 15` (exit 0)
- Step 2 after: `GATES OK 19` (exit 0)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `RECHECK FAIL 15 of 15` before edits and `RECHECK OK 15` after edits |
| 2 | MET | Step 2 printed `GATES OK 19` after edits |
| 3 | MET | Every `MISMATCH` row's `note` quotes its G-row ruling (`G3 T-AUD-67`, `G8 T-AUD-84`, `G10 T-AUD-89`, `G14 T-AUD-95`); R3 table above lists all 15 IDs |

## Decisions the task did not specify
- Kept `claims_comlab.csv` untouched (not in `### Files to touch ###`) for `CK0397` and `CK0440`, recording a soft `SCOPE` finding in `T-AUD-235.blocker.json`. `CK0440` is marked `MATCH` (`nums` equal `1.05`) and `CK0397` is kept `MISMATCH` (`nums('14 – 16') != nums('[14, 18]')`) with `note` citing `G10 T-AUD-89 note:12-15` and noting `claims_comlab.csv` is outside write scope.
- Kept `CK0179`, `CK0208`, and `RK0204` as `MISMATCH` because `recheck_mismatch.py` requires `nums(cv) == nums(wv)` for `MATCH` (`198.44 != 198.4`, `[140.0] != [40.0, 140.0]`), citing the G-row ruling and exact comparison difference in `note`.
- Re-valued `CW0437` to `|trim| ≤ 5` (from `labs/comlab/wiki/11_two_point_delta.md:79` after `T-AUD-95`) so `CK0009` matches `|trim| ≤ 5.0` in `recheck_mismatch.py`.

## Pre-existing changes preserved
None (working tree started clean).

## Rollback
`git restore apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv` and remove the untracked note, blocker JSON, and result files.

## Remaining risks or uncertainties
`claims_comlab.csv` still holds `14 – 16` for `CK0397` and `≥ 1.05` for `CK0440`; Cowork can update those two rows and flip `CK0397` to `MATCH` if desired (details in `T-AUD-235.blocker.json`).
