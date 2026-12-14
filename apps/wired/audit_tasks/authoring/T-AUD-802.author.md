# T-AUD-802 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-802 (triage S1 of `repo/audit/logic_20261213/triage/S1.md`). Runs on the agy lane, Neon medium.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. integration_shim.py `_sensor_dynamics_state` reads only `maf_actual_calc_delta_pct_idle/_2500` for MAF_UNDERREAD; the raw
   `maf_gps_*`/`calc_airflow_gps_*` only count toward `has_c6_data`.
2. Probe on b93d9e61: `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`.
3. ingestion.py: the six C6 fields are optional floats, raw ones `ge=0.0`; no delta formula is written there, so R1 states it
   (actual minus calculated over calculated, percent; negative = under-read, matching the `<= -15.0` branch).
4. Baseline on b93d9e61 (801 merged): comlab `1146 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- Derive only when the percentage is absent; a given percentage wins. Lost: always derive (would overrule a tech's entry).
- calc <= 0 gives no delta. Lost: treat as -100 % (a zero calculated airflow is an input error, not an under-read).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe on base b93d9e61 prints REPRO (the after-state is the criterion) |
| step 2 | RAN | comlab suite on base b93d9e61: 1146 passed, 5 skipped |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits integration_shim.py `_sensor_dynamics_state` and test_integration_shim.py. No other live row touches them.

### Progress hook ###
T-AUD-802: C6 derives the MAF delta from raw airflow; D11 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
