# Progress Note — T-AUD-725 (repo dev docs env)

- **Task file:** `apps/wired/audit_tasks/T-AUD-725_repo_dev_docs_env_725(1).md`
- **Branch:** `agy/T-AUD-725` (worktree; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- **Base commit (`BASE`):** `bafff02c`
- **Start (UTC):** `2026-12-13T23:34:54Z`

## Readiness challenge

- **(a) Starting state matches task:** `git status --porcelain` is clean, branch is `agy/T-AUD-725` (expected per lane rules), `BASE` is `bafff02c`, and all 7 precondition files exist (`checked`, zero `MISSING`).
- **(b) Test fails for intended reason:** Baseline probes `R0-5.py`, `F-D3-7.py`, and `F-D3-10.py` report exact expected hits: 3 hits in `CLAUDE.md` (`Linux Mint host`, `/agent_workspace`, `.venv-wired`), 1 hit in `4DLab_CLAUDE.md:3` (`root docs`), 4 hits in `Vault/tasks/{DNA,DTC,GAS,VIN}_VAULT_TASKS_START_HERE.md`, 2 hits in `labs/comlab/tasks/PROGRESS.md` (lines 49, 78), 1 hit in `4DLab_CLAUDE.md:178` (`-e apps/wiredV2`), and 1 hit in `apps/vault/VAULT_LIVE_PROGRESS.md:63` (`apps/wiredV2`).
- **(c) Independently derived decisive expected value compared with test:** After applying R1–R3, `R0-5.py` must print `NOT FOUND` for all 3 checks; `F-D3-7.py` must print `NOT FOUND` for `root docs`, `Vault packs`, and `comlab ledger` (leaving `gaslab ledger` at 2 hits for T-AUD-728 and `4DLab: no sandbox` at 1 hit); `F-D3-10.py` must print `NOT FOUND` for `recipe` and `vault-live` (and `bootstrap row` stays `NOT FOUND`).
- **(d) No contradiction or missing decision prevents implementation:** R2's "`4DLab_CLAUDE.md` line 178 only" governs the F-D3-10 recipe edit, while R3 and `### Files to touch ###` (`repo/<root>.md` named by the F-D3-7 `root docs` check) independently authorize the single pointer update on `4DLab_CLAUDE.md:3` so Step 2 passes; no hard contradiction blocks implementation.
- **(e) Teach-back:** Replace the Linux-only `## Environment` section in `CLAUDE.md` with a host-neutral Python 3.14 venv recipe, update `-e apps/wiredV2` to `-e apps/wired` in `4DLab_CLAUDE.md:178` and `apps/vault/VAULT_LIVE_PROGRESS.md:63`, remove `.sandbox-py` from `labs/comlab/tasks/PROGRESS.md:49,78`, and update `4DLab/CLAUDE.md` pointers to `4DLab_CLAUDE.md` in the four `Vault/tasks/*_START_HERE.md` files and `4DLab_CLAUDE.md:3`. The decisive check is running `R0-5.py`, `F-D3-7.py`, and `F-D3-10.py` and confirming every in-scope check prints `NOT FOUND` with only the authorized `.md` files modified.

## Assumptions worked past

1. **R2 vs R3 on `4DLab_CLAUDE.md:3`:** `F-D3-7.py` `[root docs: legacy pointer]` matches `4DLab_CLAUDE.md:3` (`` `4DLab/CLAUDE.md` ``). R2 says "`4DLab_CLAUDE.md` stays the Linux host profile: change nothing else in it" (and `### Files to touch ###` lists `repo/4DLab_CLAUDE.md (MODIFY: line 178 only)`), while R3 says "and the root `.md` file the probe names say `4DLab_CLAUDE.md` for `4DLab/CLAUDE.md`" (and `### Files to touch ###` lists `repo/<root>.md` named by the F-D3-7 `root docs` check). Interpreted R2 as forbidding a host-neutral rewrite of `4DLab_CLAUDE.md`, and applied R3's single pointer edit on line 3 in addition to R2's line 178 edit so Verification Step 2 (`root docs` → `NOT FOUND`) is satisfied.
2. **`apps/vault/VAULT_LIVE_PROGRESS.md:63` wording:** Replaced ``the **deleted** `apps/wiredV2/` `` with `` `apps/wired/` `` so line 63 names `apps/wired` without falsely describing the live `apps/wired/` directory as deleted.

## Baseline (Verification steps 1-3 on `bafff02c`)

```text
=== R0-5 ===
[linux host heading] /Linux Mint host/ in CLAUDE.md: 1 hit(s)
    CLAUDE.md:43: ## Environment (Linux Mint host — supersedes the old Windows "Environment Rules")
[workspace root] /Workspace root is .*agent_workspace/ in CLAUDE.md: 1 hit(s)
    CLAUDE.md:45: will not load. Workspace root is **`/agent_workspace`** (the former `C:\Workspace`).
[venv-wired] /\.venv-wired/ in CLAUDE.md: 1 hit(s)
    CLAUDE.md:48: **`4DLab_CLAUDE.md`** (the Linux-adapted parent profile). The shared `.venv-wired` is **already built**

=== F-D3-7 ===
[root docs: legacy pointer] /`4DLab/CLAUDE\.md`/ in *.md: 1 hit(s)
    4DLab_CLAUDE.md:3: > **What this file is.** The former *parent* `4DLab/CLAUDE.md` (the "4DApp profile"),
[HARNESS: legacy pointer] /4DLab/CLAUDE\.md/ in harness/HARNESS_START_HERE.md: NOT FOUND
[gaslab ledger: legacy pointer] /4DLab/CLAUDE\.md/ in labs/gaslab/tasks/PROGRESS.md: 2 hit(s)
[Vault packs: legacy pointer] /4DLab/CLAUDE\.md/ in Vault/tasks/*_START_HERE.md: 4 hit(s)
    Vault/tasks/DNA_VAULT_TASKS_START_HERE.md:176
    Vault/tasks/DTC_VAULT_TASKS_START_HERE.md:119
    Vault/tasks/GAS_VAULT_TASKS_START_HERE.md:97
    Vault/tasks/VIN_VAULT_TASKS_START_HERE.md:137
[comlab ledger: sandbox-py] /\.sandbox-py/bin/python3\.14/ in labs/comlab/tasks/PROGRESS.md: 2 hit(s)
    labs/comlab/tasks/PROGRESS.md:49
    labs/comlab/tasks/PROGRESS.md:78
[4DLab: no sandbox] /There is no `\.sandbox-py`/ in 4DLab_CLAUDE.md: 1 hit(s)
[AGENTS: bare python3] /`python3 (scripts|_skills)// in AGENTS.md: NOT FOUND

=== F-D3-10 ===
[recipe] /-e apps/wiredV2/ in 4DLab_CLAUDE.md: 1 hit(s)
    4DLab_CLAUDE.md:178: -e apps/wiredV2 -e labs/comlab -e labs/dnalab -e labs/dtclab \
[bootstrap row] /apps/wiredV2/WIREDV2_START_HERE/ in 4DLab_CLAUDE.md: NOT FOUND
[vault-live] /apps/wiredV2/ in apps/vault/VAULT_LIVE_PROGRESS.md: 1 hit(s)
    apps/vault/VAULT_LIVE_PROGRESS.md:63
apps/wiredV2 exists: False
apps/wired/pyproject.toml exists: True
```

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Scope:** docs-only row (R4: no `.py` files touched, no new tests added).
- **Step 1 (`R0-5.py`):** all 3 checks (`linux host heading`, `workspace root`, `venv-wired`) print `NOT FOUND` (previously 1 hit each).
- **Step 2 (`F-D3-7.py`):** `root docs`, `Vault packs`, and `comlab ledger` print `NOT FOUND` (previously 1, 4, and 2 hits respectively). `gaslab ledger` remains 2 hits (out of scope, T-AUD-728); `4DLab: no sandbox` remains 1 hit (intended invariant).
- **Step 3 (`F-D3-10.py`):** `recipe` and `vault-live` print `NOT FOUND` (previously 1 hit each); `bootstrap row` remains `NOT FOUND`.
- **Step 4 (`git diff HEAD --stat` + `git status --porcelain`):** lists only the 8 authorized `.md` files plus the progress note and RESULT file; no parallel-row files, no untracked caches, no edits to `PROGRESS.md` (audit ledger stays `pending`).

## CODE REVIEW

- **1. Scope (BLOCKING):** PASS — Every modified line traces directly to R1 (`CLAUDE.md` `## Environment`), R2 (`4DLab_CLAUDE.md:178`, `apps/vault/VAULT_LIVE_PROGRESS.md:63`), and R3 (`4DLab_CLAUDE.md:3`, `labs/comlab/tasks/PROGRESS.md:49,78`, `Vault/tasks/{DNA,DTC,GAS,VIN}_VAULT_TASKS_START_HERE.md`). Out-of-scope files (`labs/gaslab/tasks/PROGRESS.md`, probes, ledgers, claim registers) untouched.
- **2. Contracts (BLOCKING):** N/A — docs-only row; no schema or payload fields added.
- **3. Provenance (BLOCKING):** N/A — docs-only row; no numeric boundary literals added.
- **4. Boundaries (BLOCKING):** PASS — no Python imports or cross-lab code changes.
- **5. Tests:** PASS — R4 specifies docs-only (no tests added); all 3 acceptance probes pass.
- **6. Structural craft (WARNING):** CLEAN — minimal, targeted markdown edits preserving existing structure and formatting.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T23:34:54Z | 2026-12-13T23:36:31Z | 1.6 | ABSENT |
