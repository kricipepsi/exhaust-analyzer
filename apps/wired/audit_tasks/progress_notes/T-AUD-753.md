# T-AUD-753 progress note — START_HERE machine paths (F-D3-12)

## Baseline

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `a69107c6`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 1 on BASE: 15 per-file lines (the 14 R1 files plus `harness\HARNESS_START_HERE.md`, 1 hit
  `~/.claude/skills/`) and 19 command lines, then `paths-done`.

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a69107c6`.
- (b) The gate fails for the intended reason: step 1 prints `/agent_workspace`, `/home/m`, `~/` and `C:\Users\` hits
  in all 14 R1 files.
- (c) Independent expected value: `grep -cE '/agent_workspace|/home/m|~/|[A-Z]:[\]'` over the 14 files counts 88 lines
  before the edit and must list 0 after. Step 1 must then print only the harness line and `paths-done` (see finding 1).
- (d) No hard contradiction. One soft finding (below) is recorded in `T-AUD-753.blocker.json`.
- (e) Teach-back: replace every absolute machine path in the 14 R1 bootstrap files with a repo-relative path or a
  description, following R2. The decisive check is step 1 of `### Verification ###` (the probe grep) with no line
  for an R1 file, and a `git diff a69107c6 --stat` that lists only the 14 files plus this note and the RESULT.

## Assumptions worked past

1. **Soft finding (UNSATISFIABLE).** `harness/HARNESS_START_HERE.md:54` holds `~/.claude/skills/`. The step 1 grep
   matches `START_HERE`, so this file prints a line. It is not in R1 or `### Files to touch ###`. I do not edit it,
   and I expect step 1 to print that one residual line.
2. R2 does not name `~/` paths. The probe counts them, so I treat `~/.claude/CLAUDE.md` (REGISTRY) like a home path:
   I replace it with a description.
3. For a `C:\Users\...\4DLabV2\<sub>` path whose `<sub>` exists in the repo (GPF ledger, tasks dir), the description
   keeps the repo-relative `<sub>`. A repo-relative path is not a machine path.
4. A venv command (`/agent_workspace/.venv-wired/bin/python <args>`) becomes `python <args>` from the project venv
   (see CLAUDE.md). This keeps the command and follows R2 for the venv path.
5. A backticked bare root (`` `/agent_workspace/` ``) becomes the plain words `the repo root`, without backticks.
6. HEAD moved during the row: the parallel row T-AUD-727 committed `7ea9a514` and `72a076d8` on the same branch after
   BASE `a69107c6`. So `git diff $BASE --stat` also lists T-AUD-727's launcher and identity files. I judge criteria 2
   and 3 on this row's own commits (`git diff ec444cac~1 <last commit> --stat`).
7. The impl_guard refused a helper script under `C:/4DApp/recheck/`, so I made the edits with Edit and `sed` on the
   14 files only.
8. `cd <repo root>` stays inside the `bash`/`powershell` fences, as R2 says. It is a placeholder, not a runnable
   command.

## Work

- Commit 1 `ec444cac`: 14 files, 88 insertions, 88 deletions. That matches the 88 baseline hit lines one for one.
- Generic rules applied with `sed` in this order: a backticked venv path becomes `the project venv (see CLAUDE.md)`;
  `cd /agent_workspace` becomes `cd <repo root>`; a backticked bare root becomes `the repo root`; the
  `/agent_workspace/` prefix is removed (every remaining `<x>` exists; checked with `test -e`); any other bare
  `/agent_workspace` becomes `the repo root`.
- Context edits (Edit tool): the venv commands in VAULT_LIVE, COM_VAULT, UI_VAULT, V3, DELTA_PICKUP; the `/home/m`
  source in WIRED_V7; the `C:\Users`, `C:\…` and `~/` paths in REGISTRY, LINUX_RESIDUE, GPF and SYMPTOMLAB_GRAPH;
  `WINDOWS_RESIDUE_FOLLOWUPS.md` and `ARCHIVE/...` are marked `(not in this clone)`.
- Three grammar fixes after `sed`: "workspace root, the repo root" (two Vault files) and "the shared project venv"
  (WIRED_TEST).

## VERIFICATION GATE

```
$ timeout -k 5 120 $PY -X utf8 -I -B audit/scratch/D3/machine_paths.py 2>&1 | grep -E 'START_HERE|v3.CLAUDE' ; echo paths-done
  1  harness\HARNESS_START_HERE.md  e.g. ~/.claude/skills/
paths-done
```
- Step 1: no line for any R1 file (before: 14 R1 per-file lines and 19 command lines). The harness line is the
  residual recorded in the soft finding. It is out of write scope.
- Independent check: `cat <14 files> | grep -cE '/agent_workspace|/home/m|~/|[A-Z]:[\]'` gives `0` (before: `88`).
- Criterion 2: `git diff ec444cac~1 ec444cac --name-only` equals the 14 R1 paths (`diff` prints `SAME14`).
- Step 2: after commit 2, `git status --porcelain` shows no file of this row. The other lines belong to parallel rows
  or Cowork (see RESULT).

## CODE REVIEW

- Diff reviewed line by line (`git diff -U0`, added lines). Each replaced path follows R2. No command meaning
  changed except the planned venv rewrites. No path points at a file that does not exist without `(not in this clone)`.
- No edit outside the 14 files. The probe, the harness file and the ledgers are untouched.
- Clean: no open finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + edits + verification | 2026-12-14T00:01:02Z | 2026-12-14T00:04:57Z | 3 | ABSENT (no context meter in this session) |
