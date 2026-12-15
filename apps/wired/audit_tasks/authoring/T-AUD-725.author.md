# T-AUD-725 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-725 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. R0-5 on ffdc5aa1: CLAUDE.md:43 Linux Mint heading, :45 /agent_workspace, :48 .venv-wired.
2. F-D3-7: comlab PROGRESS.md:49, :78 `.sandbox-py`; 4 Vault START_HEREs and 1 root .md name `4DLab/CLAUDE.md`; gaslab PROGRESS 2 hits.
3. F-D3-10: 4DLab_CLAUDE.md:178 `-e apps/wiredV2`; apps/wiredV2 does not exist.

### Rulings and the tradeoff that lost ###
- Host-neutral CLAUDE.md, Linux facts stay in 4DLab_CLAUDE.md. Lost: rewrite for Windows only; Linux Cowork also reads this repo.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits root CLAUDE.md, 4DLab_CLAUDE.md:178, the COMLab ledger lines 49/78, four Vault START_HEREs and VAULT_LIVE_PROGRESS.md:63. Disjoint from T-AUD-727, 728, 753.

### Progress hook ###
T-AUD-725: one host-neutral recipe; R0-5, F-D3-7, F-D3-10 checks NOT FOUND.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
