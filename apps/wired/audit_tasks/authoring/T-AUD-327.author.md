# T-AUD-327 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: PROGRESS row T-AUD-327 (operator decision "O2 voltage gates", `wikiaudit/DISPUTE_DECISIONS.md`). Split by
Cowork: this row is the downstream part (CK0657 SF-006, CK0260 shim C4); the upstream SF-001/SF-002 part
(CK0627/CK0631) is T-AUD-335. Tier 3 (guard logic: C4 abstains on an absent propane value). Survey by Cowork
(below); `Plan: NONE` (R1-R4 set every edit). Second-model review after the build.

### Verified context ###
1. C4 today (`sed -n 759,798p labs/comlab/registry/integration_shim.py`, 2026-12-09): `ds_o2 = ds_o2_val if
   ds_o2_val is not None else 0.0`; `propane = propane_val if propane_val is not None else 0.0`; `is_bias = (ds_o2 >
   0.7) and (propane > -15.0)`; `is_lean = (ds_o2 <= 0.4) and (propane <= -15.0)`. LEAK is checked first.
2. SF-006 carries `o2_downstream ge 0.6 SUGGESTIVE` (sensor_fault.json; the only `o2_downstream` term in
   sensor_fault.json; exhaust_leak.json has its own). `test_sensor_fault_rules.py::test_o2_downstream_evidence`
   asserts some sensor_fault rule uses `o2_downstream`, so it must change.
3. No payload input carries an O2 time series: only single readings (`o2_voltage` FF b1s1, `o2_downstream`,
   `downstream_o2_v`) and the delta-frame pass-throughs `o2_switch_freq_hz` / `o2_voltage_bias_v` (no reader, no UI).
   Hence the upstream part needs new inputs and is its own row (T-AUD-335).
4. v7 corpus C4 cases (11, `csv.DictReader` over `cases_petrol_v7.csv`): CASE-022 ds 0.72 / propane -3.2 (bias);
   CASE-020, CSV-129, CSV-130, EXT-211, EXT-212, EXT-238, EXT-239, PDF-HI-007, TC-048, YAML-CSV95 ds 0.09-0.38 /
   propane -15.8 .. -26.9 (lean or LEAK first). Same state under both rules.
5. Baselines on `audit-T-AUD-329` (f691fad6 + ledger commits): comlab 980 passed, 5 skipped; apps/wired 256 passed;
   apps/ui 138 passed; corpus fault_family 86, fault_code 169 (`recheck/scratch/t326_after.txt`).
6. Source values: S037 (Ford OBD summary) secondary O2 slow 0.45-0.85 V; S024 healthy downstream about 0.7 V; S021
   upstream swings 0.1-0.9 V around a 0.45 V pivot (`wikiaudit/sources/S0xx.md`).

### Rulings and the tradeoff that lost ###
- **R1 propane response alone, abstain when absent.** Lost: keep `ds_o2` with a wider band (S037 0.45-0.85 V is a
  healthy range, not a bias edge; any fixed gate is what the operator ruled out); keep the `0.0` default (an absent
  propane test then reads as "no response" and calls bias).
- **R2 drop the SF-006 term, no replacement.** Lost: an upper edge > 0.85 V (S037 slow-filter max) — not asked for and
  unsourced as a fault edge.
- **Split:** downstream (this row) and upstream (T-AUD-335) have separate inputs, deliverables and pass lines.
- **Routing:** tier 3 on Opus 5.5 medium (headless launcher), per CLAUDE.md.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: 980 passed, 5 skipped (T-AUD-326 run, 2026-12-09) |
| step 2 | RAN | base: 256 passed |
| step 3 | RAN | base: 138 passed |
| step 4 | DEFERRED | the file does not exist on the base; asserts `<n> passed`, no failed |
| step 5 | SIMULATED | R1's two lines applied in the tree, run_suite: `fault_family : 86 failures`, `fault_code : 169 failures`; restored with `git checkout --` |
| step 6 | SIMULATED | base prints 2; after R1 the function holds no `ds_o2 >` / `ds_o2 <=`, so 0 |
| step 7 | SIMULATED | base prints 1; after R2, 0 |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-327: C4 bias/lean by propane response only (abstain if absent); SF-006 drops o2_downstream >= 0.6.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
