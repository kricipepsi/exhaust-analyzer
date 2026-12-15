# T-AUD-801 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-801 (triage S1 of `repo/audit/logic_20261213/triage/S1.md`). Runs on the agy lane, Neon medium.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. integration_shim.py `_PID_DISPATCH` reads `"ect_c": (("ff", "coolant_temp_c"),)` and `"maf": (("ff", "maf_gps"),)`; `"ltft_b1"` is live-first.
2. Probe on 7bcfb9cd: `REPRO D10 ect_c=None maf=None verdict=SF-001(sensor_fault) vs ect_c=120.0 maf=10.0 / overheating`.
3. `_resolve_derived` reads `maf`/`rpm`/`ect_c` through `_resolve_pid_from_payload`, so R1 alone would move `maf_per_litre` to live values: hence R2.
4. Baselines on 7bcfb9cd: comlab `1145 passed, 5 skipped`; 393+394 tests `15 passed`.
5. Rehearsal (scratch worktree, R1 only): comlab 1145 passed, probe `NOREPRO D10`.

### Rulings and the tradeoff that lost ###
- Live first, as ltft_b1. Lost: freeze-frame first (the snapshot is older than the live value).
- maf_per_litre stays freeze-frame (triage S1 check). Lost: live MAF for the ratio; a ratio change needs its own row.
- Lane, not inline (operator 2026-12-14 "agy is back use as usual"). Lost: inline, cheaper for a 2-line fix but spends Cowork context.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the mandated edit applied in a scratch worktree of 7bcfb9cd (recheck/wt_batch1, removed), probe run with PYTHONPATH on that tree: NOREPRO; on base REPRO |
| step 2 | RAN | suite on base 7bcfb9cd (counts in Verified context); rehearsal count unchanged |
| step 3 | RAN | see Verified context |
| step 4 | DEFERRED | the after-state of the row's own edit |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits integration_shim.py. T-AUD-802 (same file) waits for this row. Parallel-safe with 806 (gaslab) and 811 (obdlab).

### Progress hook ###
T-AUD-801: ect_c/maf live-first; maf_per_litre unchanged; D10 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
