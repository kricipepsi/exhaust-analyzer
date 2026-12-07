# Result

## Status
completed

## Summary
The DTCLab wiki now states that a DTC is confirmed (Mode `$03`, MIL lit) on the 2nd consecutive driving cycle, not the 3rd. The heal count (3 clean cycles) and the erase count (≥ 40 warm-up cycles) are unchanged. Edits E1–E5 and R2 were applied verbatim in one commit on `fix/T-AUD-156`.

## Files changed
- `repo/labs/dtclab/wiki/01_dtc_state_lifecycle.md` (E1, E2, E3, R2)
- `repo/labs/dtclab/wiki/00_INDEX.md` (E4)
- `repo/labs/dtclab/wiki/11_proposals_register.md` (E5)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-156.md` (created, not committed)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-156.md` (created, not committed)

## Commands executed
- First action and Preconditions, as given in the task.
- Baseline: `rg -o -F -e "2nd consecutive driving cycle" -e "2-cycle confirm" -e "2 confirm / 3 heal" -e "2/3/40" labs/dtclab/wiki | wc -l` → `0`.
- `sed -i` with the exact OLD→NEW pairs on the three files. `git diff --stat` → 3 files, 6+/6−.
- `git add <3 paths>`, then `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "docs(T-AUD-156): ..."`.
- Verification steps 1–3.

## Validation evidence
- Step 1: no output (rg exit 1). This replaces the previous failure of 5 matching lines (P1).
- Step 2: `5` (was `0` before the edit).
- Step 3: `labs/dtclab/wiki/00_INDEX.md`, `labs/dtclab/wiki/01_dtc_state_lifecycle.md`, `labs/dtclab/wiki/11_proposals_register.md`.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-156
$ git -C repo log --oneline 094fb2c..HEAD
2b83c9ee docs(T-AUD-156): DTCLab wiki confirms DTC on 2nd consecutive driving cycle
```
Base: `094fb2c9cb971e4087ce562f5ade861df4ca4a49` (HEAD at the first action).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints nothing |
| 2 | MET | Step 2 prints `5` |
| 3 | MET | Step 3 lists exactly the three wiki files |

## Decisions the task did not specify
- E3's NEW text starts with lowercase "the". I applied it verbatim (R1). The preceding line ends with `;`, so the sentence still reads correctly.
- Base for `git log` = HEAD at the first action (`094fb2c`), because the task names no base ref.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start. At the end it shows only the untracked note and result.

## Rollback
`git -C repo reset --hard 094fb2c` on `fix/T-AUD-156` only, or `git -C repo revert 2b83c9ee`.

## Remaining risks or uncertainties
- The claim register `labaudit/dtclab_wiki_claims.csv` (TW0020/TW0065/TW0072) still records the 3-cycle text. It is out of scope (Cowork's).
- Not pushed, as the task requires.
