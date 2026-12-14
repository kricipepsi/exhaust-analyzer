# T-AUD-806 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-806 (triage S1 of `repo/audit/logic_20261213/triage/S1.md`). Runs on the agy lane, Neon medium.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. brettschneider.py `if carbon_sum == 0:` returns `1.0`.
2. GAS_VOCABULARY.md §6.1: "All gases ≈ 0" -> 1.0 sentinel (line 267); "O₂ near 20.9 %, others ≈ 0" -> λ → ∞ (line 269).
3. Probe on 7bcfb9cd: `REPRO D4 lambda_chem(pure_air)=1.0 cranking_validity=VALID o2_bias=O2_SENSOR_BIASED_LOW`.
4. 15 `lambda_chem(` call sites; process.py clamps both to [0.5, 2.5].
5. Baselines on 7bcfb9cd: gaslab `330 passed, 1 skipped, 4 deselected`; wired `282 passed`.
6. Rehearsal (scratch worktree, `inf if o2 > 0 else 1.0`): gaslab 330 passed (723 all-zero PIN passes), probe `NOREPRO D4`. With `inf` for every zero-carbon sample the 723 PIN failed.

### Rulings and the tradeoff that lost ###
- inf only when O2 > 0 (the vocabulary table has both rows). Lost: inf for every zero-carbon sample; breaks the BDD all-zero sentinel with no source.
- math.inf, clamped by process.py. Lost: return 2.5 directly; it would copy the clamp constant into a second module.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the mandated edit applied in a scratch worktree of 7bcfb9cd (recheck/wt_batch1, removed), probe run with PYTHONPATH on that tree: NOREPRO; on base REPRO |
| step 2 | RAN | suite on base 7bcfb9cd (counts in Verified context); rehearsal count unchanged |
| step 3 | RAN | see Verified context |
| step 4 | DEFERRED | the after-state of the row's own edit |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits brettschneider.py and two GASLab docs. T-AUD-807 (process.py, resolution.py) after this row. Parallel-safe with 801 and 811.

### Progress hook ###
T-AUD-806: pure air λ=inf (clamped 2.5); all-zero keeps 1.0; D4 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
