# T-AUD-752 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-752 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D2-19 on ffdc5aa1: DLD:145 Python 3.10, DLD:166 and :364 ~120 rows, HLD:695 and ADR-0002:17 repo-root registry/, LLD:377 6 derived flags; code: 84 rules, 7 ff_ flags.
2. Probe F-D2-20: 10 lines (HLD 341, 418, 439, 563, 768, 770; LLD 719, 1198; ...).

### Rulings and the tradeoff that lost ###
- Rewrite to current or delete. Lost: mark superseded in place; the probe and a reader still find a live-looking statement.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab DLD, HLD, LLD and ADR-0002. After T-AUD-714 (HLD, LLD); T-AUD-719 (DLD) runs after it.

### Progress hook ###
T-AUD-752: COMLab doc figures current; 0 superseded statements.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
