# Result

## Status
completed

## Summary
F-D3-12 (pack START_HERE files): the 14 R1 bootstrap files no longer hold an absolute machine path. The probe
`audit/scratch/D3/machine_paths.py` prints no line for any R1 file. Before the edit there were 14 per-file lines and
19 command lines. One soft spec finding (UNSATISFIABLE) is recorded in `progress_notes/T-AUD-753.blocker.json`: the step 1 grep also
matches `harness/HARNESS_START_HERE.md` (one `~/.claude/skills/` hit). That file is outside R1 and the write scope, so
step 1 prints that one residual line before `paths-done`.

## Files changed
Commit 1 `ec444cac` (88 insertions, 88 deletions):
`apps/wired/WIRED_START_HERE.md`, `apps/wired/v7_tasks/WIRED_V7_START_HERE.md`,
`apps/wired/test_tasks/WIRED_TEST_START_HERE.md`, `labs/comlab/registry/docs/REGISTRY_START_HERE.md`,
`planning/linux_residue_cleanup/LINUX_RESIDUE_CLEANUP_START_HERE.md`, `apps/vault/VAULT_LIVE_START_HERE.md`,
`planning/gpf_removal/GPF_REMOVAL_START_HERE.md`, `Vault/tasks/COM_VAULT_TASKS_START_HERE.md`,
`Vault/tasks/UI_VAULT_TASKS_START_HERE.md`, `apps/vault/audit/GRAPH_TRUST_START_HERE.md`,
`labs/comlab/tasks/DELTA_PICKUP_START_HERE.md`, `v3/CLAUDE.md`, `v3/V3_START_HERE.md`,
`planning/symptomlab_graph/SYMPTOMLAB_GRAPH_START_HERE.md`.
Commit 2: `apps/wired/audit_tasks/progress_notes/T-AUD-753.md`, `progress_notes/T-AUD-753.blocker.json`,
`results/RESULT_T-AUD-753.md`.

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD` (`a69107c6`).
- Preconditions loop: `checked`, no `MISSING`.
- Verification step 1 on BASE and after commit 1; `grep -cE '/agent_workspace|/home/m|~/|[A-Z]:[\]'` over the 14
  files (88 before, 0 after); `test -e` on every `/agent_workspace/<x>` target; the blocker validator (`OK`).
- Verification step 2 after commit 2.

## Validation evidence
```
$ timeout -k 5 120 $PY -X utf8 -I -B audit/scratch/D3/machine_paths.py 2>&1 | grep -E 'START_HERE|v3.CLAUDE' ; echo paths-done
  1  harness\HARNESS_START_HERE.md  e.g. ~/.claude/skills/
paths-done
```
- Success condition: no R1 file appears.
- Previous decisive failure is absent: before the edit, the same command printed 14 R1 per-file lines, e.g.
  `14  apps\wired\WIRED_START_HERE.md  e.g. /agent_workspace/, ...`, and `cd /agent_workspace` command lines.
- `git diff ec444cac~1 ec444cac --name-only` equals the 14 R1 paths (`SAME14`).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints the after-state: no R1 file, only the out-of-scope harness line (soft finding) and `paths-done`. |
| 2 | MET (on this row's commits) | `git diff ec444cac~1 ec444cac --stat`: 14 files, all R1. `git diff a69107c6 --stat` also lists T-AUD-727's commits `7ea9a514`, `72a076d8` (parallel row, same branch). |
| 3 | MET (on this row's commits) | `git diff ec444cac~1 HEAD --name-only`: the 14 R1 files plus the note, the blocker record and this RESULT. |

## Decisions the task did not specify
- The harness residual: I left it untouched (soft finding, blocker record). Cowork can widen the scope or narrow the grep.
- Criteria 2-3: judged on this row's commits, because a parallel row committed on the branch after BASE.
- The `~/.claude/CLAUDE.md` path (R2 does not name `~/`) became a description: "Your global user-level Claude memory file".
- A `C:\Users\...\4DLabV2\<sub>` path became a description, or the repo-relative `<sub>` where it exists (GPF ledger
  and tasks dir). A `cd C:\Users\...\4DLabV2` became `cd <repo root>`, like `cd /agent_workspace`.
- A venv command `/agent_workspace/.venv-wired/bin/python <args>` became `python <args>` from the project venv
  (see CLAUDE.md). `source .../activate` became "activate it".
- A backticked bare root became the plain words `the repo root`. Two Vault lines got a comma, and WIRED_TEST "the
  shared the project venv" became "the shared project venv", for grammar.
- `WINDOWS_RESIDUE_FOLLOWUPS.md` and `ARCHIVE/<date>_<reason>/` do not exist: marked `(not in this clone)`.
- The blocker record went into commit 2 with the note, so step 2 shows no file of this row.

## Pre-existing changes preserved
Lines in `git status --porcelain` that do not belong to this row: they appeared during the row, from parallel rows or
Cowork. I did not touch them: `DECISIONS.md`, `apps/wired/audit_tasks/PROGRESS.md`, `labs/gaslab/tasks/PROGRESS.md`,
`planning/graph_rollout/GRAPH_ROLLOUT_PROGRESS.md`, `planning/symptomlab_graph/SYMPTOMLAB_GRAPH_PROGRESS.md`,
`progress_notes/T-AUD-728.md`, `progress_notes/T-AUD-728.blocker.json`, `progress_notes/T-AUD-745.md`,
`results/RESULT_T-AUD-728.md`.

## Rollback
`git revert <commit 2> ec444cac` on `audit-T-AUD-fixes-20261211` (no push was made).

## Remaining risks or uncertainties
- `harness/HARNESS_START_HERE.md:54` still holds `~/.claude/skills/`. It needs its own row or a scope change.
- `cd <repo root>` inside the bash/powershell fences is a placeholder (R2's literal). Pasted verbatim into bash, `<`
  is a redirection. A reader must substitute the path.
- LINUX_RESIDUE line 17 still names relative `.venv-wired/bin/...` tools. They are not machine paths and are out of
  scope; that venv does not exist on this host.
- Wish: `labs/comlab/registry/docs/REGISTRY_START_HERE.md:3` now reads "Repo root is the repo root." It is literal R2
  output, and a wording row could drop it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a69107c6..HEAD   (before commit 2)
5306eb1f docs(T-AUD-728): lab ledger status fixes (...)            <- parallel row / Cowork
ec444cac docs(T-AUD-753): START_HERE bootstrap files use repo-relative paths, no machine paths (F-D3-12)
72a076d8 docs(T-AUD-727): progress note and result                 <- parallel row
7ea9a514 fix(T-AUD-727): launchers find WS from own dir; ...       <- parallel row
```
Commit 2 (`docs(T-AUD-753): progress note, blocker record and result`) holds this file. Its hash is not known at the
time of writing: `git log --oneline --grep T-AUD-753` gives both commits of this row.
