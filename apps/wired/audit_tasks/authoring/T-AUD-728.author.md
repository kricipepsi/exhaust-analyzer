# T-AUD-728 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-728 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. F-D3-2 on ffdc5aa1: gaslab PROGRESS.md:93 FU-1 and :97 FU-4 `open`.
2. F-D3-5: DECISIONS.md:59 no T-GR-10/11 exception; T-GR-10 `| Nemo | pending |`.
3. F-D3-16: FU-1..4 in both gaslab and symptomlab_graph ledgers.
4. F-D3-7: gaslab PROGRESS 2 hits for 4DLab/CLAUDE.md.

### Rulings and the tradeoff that lost ###
- T-GR-10 `blocked` with the reason. Lost: `void`; the operator has not cancelled it.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits the GASLab ledger, DECISIONS.md and two planning ledgers. Disjoint from T-AUD-725, 727, 753. T-AUD-754 (GASLab ledger) runs after it.

### Progress hook ###
T-AUD-728: ledgers: FU closed, lanes exception, SLG-FU IDs.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
