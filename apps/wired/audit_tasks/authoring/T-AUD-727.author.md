# T-AUD-727 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-727 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. machine_paths.py on ffdc5aa1: 157 occurrences in 34 files; agy, claude, codex, glm, nemo AGENTS.md 5 each, deepseek 3, lane-guard.md 1, 7 launchers 1 each (`WS=/agent_workspace`).

### Rulings and the tradeoff that lost ###
- Launchers derive `WS` from their location. Lost: an environment variable; it adds a setting nobody sets.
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
Edits the 7 run-*.sh launchers and the .agent identity files. Disjoint from T-AUD-725, 728, 753.

### Progress hook ###
T-AUD-727: launchers and identities: 0 absolute paths.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
