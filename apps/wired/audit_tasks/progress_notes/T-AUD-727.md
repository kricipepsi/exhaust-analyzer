# T-AUD-727 progress note — launcher and identity-file machine paths (F-D3-12)

## Baseline (First action, 2026-12-14T00:01:03Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `a69107c6`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (before): 14 per-file lines — 6 `.agent/coders/*/AGENTS.md` (3-5 hits each, `/agent_workspace`,
  `/agent_workspace/AGENTS.md`, `/agent_workspace/.venv-wired`), `.agent/rules/lane-guard.md` (1, `/home/m/.omp-codex`),
  `run-glm.sh` and `run-nemo.sh` (2: `~/.bashrc`, `/agent_workspace`), the other 5 `run-*.sh` (1: `/agent_workspace`).
- Step 2 (before): `syntax-done` only.
- Step 3 (before): all 7 launchers `WS=/agent_workspace` (agy:6, agy2:6, claude:12, codex:6, deepseek:13, glm:11, nemo:11).

## Readiness
- (a) Starting state matches: clean tree, named branch, BASE a69107c6, all precondition files present.
- (b) The check fails for the intended reason: step 1 lists all 7 launchers and 7 identity files; step 3 shows the hard-coded `WS`.
- (c) Independent expected value: the probe regex matches `/agent_workspace…`, `/home/m…`, `~/…`, `X:\…`, `/mnt/…`;
  after the edits `grep -nE '/agent_workspace|/home/m|~/|/mnt/'` over the 14 files must print nothing, so step 1 prints only `paths-done`.
- (d) No contradiction. R1 allows `$HOME`, and the probe does not match `$HOME`, so `~/.bashrc` in the glm/nemo comments becomes `$HOME/.bashrc`.
- (e) Teach-back: each `run-*.sh` sets `WS` from its own directory and each coder identity file names repo-relative paths or descriptions instead of machine paths.
  The decisive check is probe step 1 printing only `paths-done`, with `bash -n` clean and `grep WS=` showing the `BASH_SOURCE` form.

## Assumptions worked past
- R2 venv text: the sentence "use the shared venv `/agent_workspace/.venv-wired` … `source …/bin/activate`, or call `…/bin/python` & `…/bin/pip`"
  becomes "use the project venv (see CLAUDE.md) (Python 3.14): activate it, or call its `python` & `pip` directly"; the venv path names no other text.
- R2 home path in lane-guard.md: `/home/m/.omp-codex | .omp-agy` becomes "the per-coder omp profile directories in the user's home (codex, agy)".
- `$VENV="$WS/.venv-wired"` in the launchers stays: it is built from `$WS` (R1).

## VERIFICATION GATE
- Step 1: output `paths-done` only (before: 14 per-file lines).
- Step 2: output `syntax-done` only.
- Step 3: all 7 launchers print `WS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"` (agy:6, agy2:6, claude:12, codex:6, deepseek:13, glm:11, nemo:11).
- Step 4: after commit 1, `git status --porcelain` shows only this note (`??`); after commit 2, nothing for this row.
- `git diff a69107c6 --stat` (commit 1): the 14 scoped files, 28 insertions, 28 deletions.
- No launcher was run (R3). No pytest added (R4).

## CODE REVIEW
- Launchers: only `WS=` changed, plus the `~/.bashrc` comment in run-glm.sh / run-nemo.sh → `$HOME/.bashrc`. Every other path
  (`$WS/.venv-wired`, `$WS/_skills/…`, `$WS/.agent/coders/<x>/AGENTS.md`) was already built from `$WS`. `BASH_SOURCE[0]`
  resolves to the script directory, which is the repo root, so on a host with the repo at `/agent_workspace` `WS` is unchanged.
- Line endings: LF before and after (diff is line-level, no whole-file churn).
- Identity files: `/agent_workspace/AGENTS.md` → `AGENTS.md` (exists at repo root); `/agent_workspace` → the repo root; venv paths →
  the project venv (see CLAUDE.md); `/home/m/.omp-codex | .omp-agy` → a description, no path.
- Residual note: `cd "$(dirname ...)"` follows `$0` through a symlinked launcher to the link's directory, not the target. No tracked
  launcher is a symlink; not changed (out of R1's pattern).

## Time
phase | start | end | minutes | context at end
implement + verify | 2026-12-14T00:01:03Z | 2026-12-14T00:02:12Z | 1 | ABSENT
