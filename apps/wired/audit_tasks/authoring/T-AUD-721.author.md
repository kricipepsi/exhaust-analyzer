# T-AUD-721 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-721 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-D2-22 on 5e307a5b: GDI car HIGH/PARTIAL/NONE -> GDI_HPFP_INTERNAL_SEAL_LEAK; wiki 10:57 marks the gate x at PARTIAL and NONE.
2. Probe F-D2-27: ontology:10 and DLD:267 1990-2020; mirror at 32; PRD:88 coolant 87.

### Rulings and the tradeoff that lost ###
- Docs follow the ADRs and code (triage T-AUD-686). Lost: change the code to the wiki; the ADRs are Accepted decisions.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `314 passed, 1 skipped, 4 deselected` on 5e307a5b (2026-12-13) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
GASLab docs and wiki only. T-AUD-723 runs after it.

### Progress hook ###
T-AUD-721: GAS_VOCABULARY + wiki 10 follow ADR-0005/0011; figures = code; probes F-D2-22/27.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
