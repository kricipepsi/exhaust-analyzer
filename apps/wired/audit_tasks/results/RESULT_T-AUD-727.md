# Result

## Status
completed

## Summary
F-D3-12. The 7 coder launchers `run-*.sh` now set `WS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"` instead of
`WS=/agent_workspace`. The 6 `.agent/coders/*/AGENTS.md` and `.agent/rules/lane-guard.md` hold no absolute machine path:
they name `AGENTS.md`, "the repo root", "the project venv (see CLAUDE.md)" and a home-directory description instead.

## Files changed
- Commit 1: `run-agy.sh`, `run-agy2.sh`, `run-claude.sh`, `run-codex.sh`, `run-deepseek.sh`, `run-glm.sh`, `run-nemo.sh`,
  `.agent/coders/{agy,claude,codex,deepseek,glm,nemo}/AGENTS.md`, `.agent/rules/lane-guard.md` (14 files, +28/-28).
- Commit 2: `apps/wired/audit_tasks/progress_notes/T-AUD-727.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-727.md`.

## Commands executed
- First action, Preconditions, Verification steps 1-3 on BASE `a69107c6` (baseline in the note).
- `sed -i` edits on the 14 files (exact-literal substitutions).
- Verification steps 1-4 after edits; `git diff a69107c6 --stat`.

## Validation evidence
- Step 1: `paths-done` only. Before: 14 per-file lines (7 launchers, 7 identity files).
- Step 2: `syntax-done` only (`bash -n` clean on all 7).
- Step 3: 7 lines, each `WS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"`.
- Step 4: after commit 2, no line for this row's files. Parallel-row files present and left alone: `?? apps/wired/audit_tasks/progress_notes/T-AUD-728.blocker.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-728.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-753.md`.

## Criteria
1. MET — steps 1-3 print the after-states (outputs above).
2. MET — `git diff a69107c6 --stat` lists the 14 scoped files plus, after commit 2, the note and this RESULT; all in `### Files to touch ###`.

## Decisions the task did not specify
- `~/.bashrc` in comments of run-glm.sh / run-nemo.sh → `$HOME/.bashrc` (R1 allows `$HOME`; the probe counts `~/`).
- The venv sentence in the identity files was collapsed to "use the project venv (see CLAUDE.md) (Python 3.14): activate it,
  or call its `python` & `pip` directly", since every path in it was the venv path.
- lane-guard.md: `/home/m/.omp-codex | .omp-agy` → "the per-coder omp profile directories in the user's home, codex and agy".

## Pre-existing changes preserved
None existed: tree was clean at BASE.

## Rollback
`git -C C:/4DApp/repo revert <commit1>` (or `git restore --source a69107c6 <paths>` on the task branch).

## Remaining risks or uncertainties
- Launchers not run (R3); behaviour checked by `bash -n` and reading only.
- `cd "$(dirname "${BASH_SOURCE[0]}")"` gives the symlink's directory if a launcher is invoked through a symlink elsewhere; no
  tracked launcher is a symlink.
- The identity files still say "the system default is 3.12" and describe omp-era host facts; out of scope (other rows).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a69107c6..HEAD   (taken before commit 2; commit 2 adds this file and the note)
7ea9a514 fix(T-AUD-727): launchers find WS from own dir; identity files use repo-relative paths (F-D3-12)
```
