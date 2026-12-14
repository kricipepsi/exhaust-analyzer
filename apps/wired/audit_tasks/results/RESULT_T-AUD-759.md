# Result

## Status
completed

## Summary
The 26 bare-§ `# wiki:` citations (freeze_frame.py 25, dtc_ingestion_gate.py 1) now name a DTCLab wiki file and a
section that states the line's name or value. Lines with no stating section cite the new
`02_freeze_frame_validity.md §2.5 Design parameters (no primary source)`. The F-D1-19 probe drops 71 → 45 shadowed rows.
The full per-line map is in `progress_notes/T-AUD-759.md` § Citation map.

## Files changed
- `labs/dtclab/dtclab/schemas/freeze_frame.py`: 25 comment lines (comments only).
- `labs/dtclab/dtclab/core/dtc_ingestion_gate.py`: 1 comment (line 13 → `01_dtc_state_lifecycle.md §1.1`).
- `labs/dtclab/wiki/02_freeze_frame_validity.md`: new `## 2.5 Design parameters (no primary source)`, 10 rows.
- `apps/wired/audit_tasks/progress_notes/T-AUD-759.md`, this RESULT (commit 2).

## Commands executed
- First action and Preconditions (clean tree, branch `audit-T-AUD-fixes-20261211`, `ef616265`, `checked`).
- Verification steps 1-4 (see below); `py_compile`, `py -m ruff check`, `py -m ruff check --select S` on both .py.
- Base suite on `git archive ef616265 labs/dtclab` under `C:/4DApp/recheck/T-AUD-759/`.

## Validation evidence
- Step 1 base: `rows with wiki_shadow: 71 (dtclab 67)` / `labs/dtclab/dtclab/schemas/freeze_frame.py:30 labs\dtclab\wiki\12_ranking_discriminator.md§12.1`.
- Step 1 after: `rows with wiki_shadow: 45 (dtclab 41)` / line 2 is now the `vocabulary.py:3` line; `freeze_frame.py:30` is not named.
  The decisive failure (the shadow to `12_ranking_discriminator.md`) is absent for all 26 rows.
- Named population: 27 rows in the two files, all `FILE_OK`; all 27 cited § headings exist.
- Step 2: `comment-check-done` only.
- Step 3: `599 passed in 5.04s`; base copy `599 passed in 4.95s` (the task's `594` is stale).
- Step 4: no line for this row's files after its commits.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1: 71 → 45 (−26), no `freeze_frame.py:30`; step 2: `comment-check-done` only |
| 2 | MET | Step 3: `599 passed`, no failed/error |
| 3 | MET | `git diff 06075cf0 HEAD --stat` (before commit 2): only the 3 dtclab paths; commit 2 adds the note and this RESULT |

## Decisions the task did not specify
- Section per line was not pinned; chosen per R1 and tabled in the note (§2.1 for Denton-listed mandatory PIDs by quantity
  name, §2.2/§2.3/§2.4.1 for flags, 06 §6.2, 10 §10.4, 03 §3.5, 01 §1.1).
- The R2 section is numbered `2.5` so the `§SECNUM` grammar can address it.
- `ff_open_loop_at_fault` cites §2.4.1 (states the flag, `{OL, OL_FAULT}`); the `OL_DRIVE` member gets a §2.5 row,
  named in the comment's free text.
- `BASE` = `06075cf0` (parent of this row's commits), because parallel row T-AUD-714 committed after the First-action sha.

## Pre-existing changes preserved
Parallel rows on the branch, left untouched: T-AUD-714 commit `06075cf0` (labs/comlab/docs/*); untracked
`progress_notes/T-AUD-714.md`, `T-AUD-714.blocker.json`, `T-AUD-749.md`, `T-AUD-749.blocker.json`.

## Rollback
`git -C C:/4DApp/repo revert 4ecc8c68 93cafcee <commit-3>` on the task branch.

## Remaining risks or uncertainties
- §2.1 states mandatory PIDs by quantity name ("engine speed"), not the field name; a stricter reading would move
  those 6 to §2.5. The reviewer can re-map from the note's table.
- PID hex codes other than `$04` are stated nowhere in the DTCLab wiki.
- Wish for its own row: freeze_frame.py's banner comments and class docstring still carry bare `§12.x` (not `# wiki:` lines).

## Branch and log
Parallel row T-AUD-714 committed `158a2548` between this row's two commits, so the literal `HEAD~2` of step 2 spans
only commit 2 plus T-AUD-714's uncommitted comlab .py edits. Step 2 was therefore run per own commit
(`git diff <c>~1 <c>`): `comment-check-done` only, for 4ecc8c68 and 93cafcee. Step 4 after commit 2: only T-AUD-714's
modified comlab files and T-AUD-749's untracked notes; nothing of this row.

Incident: to add this section I ran `git commit --amend` meaning to amend 93cafcee, but T-AUD-749 had committed
`b820b11b` in between, so the amend folded this RESULT diff into their commit (`3ec8bbde`). Repaired at once with
`git update-ref HEAD b820b11b 3ec8bbde` (compare-and-swap: fails if anyone had committed since); `b820b11b` is
T-AUD-749's commit byte-for-byte, and `3ec8bbde` is orphaned (in reflog). This section is therefore a third commit of
this row. Lesson: never amend on a shared branch.

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 06075cf0..HEAD   (before commit 3; this row = 4ecc8c68, 93cafcee, + commit 3)
b820b11b docs(T-AUD-749): cite the COMLab wiki on ingestion.py 342-408, response.py:127 and _MARGIN_EPSILON (F-D1-18 slice B)
2aa77272 docs(T-AUD-714): result names the parallel-row files in final status
93cafcee docs(T-AUD-759): progress note and RESULT
158a2548 docs(T-AUD-714): progress note, soft blocker record and result
4ecc8c68 docs(T-AUD-759): name the DTCLab wiki file in freeze_frame and ingestion-gate citations
```
