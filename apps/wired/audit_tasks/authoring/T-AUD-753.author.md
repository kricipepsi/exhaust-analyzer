# T-AUD-753 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-753 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. machine_paths.py on ffdc5aa1: the 14 files hold 91 of the 157 occurrences (WIRED_START_HERE 14, WIRED_V7 11, WIRED_TEST 10, REGISTRY 10, LINUX_RESIDUE 10, VAULT_LIVE 9, GPF_REMOVAL 6, COM_VAULT 5, UI_VAULT 3, GRAPH_TRUST 3, DELTA_PICKUP 3, v3/CLAUDE 3, V3_START_HERE 2, SYMPTOMLAB_GRAPH 2).

### Rulings and the tradeoff that lost ###
- One row for 14 files of mechanical edits (91 occurrences of one pattern). Lost: split by pack; every file takes the same replacement rule.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits 14 START_HERE-type files. Disjoint from T-AUD-725, 727, 728.

### Progress hook ###
T-AUD-753: 14 START_HERE files: 0 absolute paths.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
