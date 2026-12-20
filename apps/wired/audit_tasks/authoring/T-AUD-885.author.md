# T-AUD-885 — authoring sidecar (Windows Cowork, 2026-12-18, overnight)

Input: ledger row T-AUD-885 (T-AUD-671 D2). Tier 2 (was 3/5 with a plan; the survey below settles the plan's only
open item), agy lane gemini-4-neon-medium. Plan NONE. Survey: scratch worktree `recheck/w885b` at `acbe7d83`, both
defaults flipped, PYTHONPATH forced to the worktree copies of comlab and wired.

### Verified context ###
1. Probe `probes/T-AUD-671/D2.py` prints `REPRO D2 defaults=...` on `acbe7d83` (repo, MEASURED 2026-12-18 22:3x).
2. Baselines on `acbe7d83`: comlab `1326 passed, 5 skipped`; wired `322 passed`; ui `171 passed`.
3. With both defaults True: comlab `2 failed, 1324 passed` (`test_fatal_gates_inert_when_off`,
   `test_invalid_sample_is_scored_at_low_certainty_with_reason`); wired `2 failed, 320 passed` (both
   `test_tunable_reweight` tests, case CSV-095 -> invalid_input); ui `171 passed`. Output:
   `recheck/scratch/s885_comlab.txt`, `s885_wired.txt`, `s885_ui.txt`.
4. v7 corpus with gates on vs off (`recheck/scratch/s885_v7_gates.txt`): viable 265 same, 29 changed to
   FATAL_INCOMPLETE (28 ERR-ABORT-001, 1 ERR-ABORT-002 era2_012); invalid 9 changed to fatal, 8 same, 3 exceptions.
   Of the 28: 16 have CO+CO2+O2 between 10.9 and 13.99 %, 12 above 18 %.
5. Dry mass balance (`recheck/scratch/tools_20261215/gas_balance.py` burn()): λ 0.95 CO 1.81 CO2 14.13; λ 0.99 CO 0.36
   CO2 15.10; λ 1.05 CO2 14.56 O2 1.06. Undiluted sum 15.4-15.9 % at λ 0.95-1.05, so the low-sum cases (λ 0.95-1.05,
   CO2 12.0-13.0) are chemically short of CO2 or diluted, and the high-sum ones (CSV-095 CO2 15.0 with O2 6.0) are
   impossible without dilution. The gate is consistent with the wiki and the balance; the cases are the defect.
6. `apps/ui/app.py` calls `diagnose(raw_inputs)` with no flag; `app.py` handles `FATAL_INCOMPLETE` (near `:974`).

### Rulings and the tradeoff that lost ###
- Gates on by default (wiki 07 STAGE_A has no flag). Lost: keep off until the corpus is clean; the operator still owns
  the merge into `main`, and the handoff names the 29-case impact before that merge.
- CSV-095 is not a gate defect (fact 5): the two reweight tests pass `enable_fatal_gates=False` like the yardstick
  harness for non-invalid cases. The 29 corpus cases go to new row T-AUD-1018. Lost: hand back for a domain change.
- Tier 3 -> 2, plan NONE: two defaults, two comments, four re-pins, one new test. Lost: plan gate (nothing left open).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `REPRO D2 `; SIMULATED after: flipped worktree defaults make the probe's all-False test false -> NOREPRO branch |
| step 2 | RAN | base `:1` and `:1` |
| step 3 | RAN | base `1326 passed, 5 skipped`; flipped `2 failed, 1324 passed` (fact 3) |
| step 4 | RAN | base `322 passed`; flipped `2 failed, 320 passed` (fact 3) |
| step 5 | RAN | base `171 passed`; flipped `171 passed` |
| step 6 | DEFERRED | empty after the commits |

### Exclusivity ###
apps/wired/wired/composition.py, labs/comlab/comlab/core/lab_pipeline_aggregator.py, the four R3 test files,
apps/wired/tests/test_t_aud_885_default_fatal_gates.py. Do not run with T-AUD-1004 only if it touches composition.py (it
does not: overheating.json).

### Progress hook ###
T-AUD-885: diagnose() and LabPipelineAggregator() run Stage A fatal gates by default; probe D2 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
