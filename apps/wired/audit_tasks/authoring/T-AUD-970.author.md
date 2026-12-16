# T-AUD-970 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-970 (RULING_963 finding 4, claims 963-Q01..Q05; wiki T-AUD-967). Tier 2. Plan NONE.

### Verified context ###
1. `gas_lab_ontology.yaml:436-470` holds the three cam signatures with the old values of the R1 table (read at
   authoring).
2. Mass balance (`recheck/scratch/tools_20261215/gas_balance.py`): lambda 0.82-0.91 -> CO2 10.6-12.9 %, CO 3.3-6.8 %;
   lambda 1.05-1.18 -> CO2 12.9-14.6 %, O2 1.1-3.4 % (to 5.5 % with 10-17 % misfire, CO2 11.9-13.0 %);
   lambda 1.03-1.08 -> CO2 14.1-14.9 %, O2 0.65-1.65 %.
3. Baseline at authoring: gaslab `376 passed, 1 skipped, 4 deselected` (an earlier run the same day printed 390; 376 re-measured twice).

### Rulings and the tradeoff that lost ###
- TIMING_OVER_ADVANCED (nox 1000-5000 at idle) is kept: with a lit TWC the plain fault is gas-invisible at no load
  (ruling Q02: 0-80 ppm); a tailpipe NOx that high needs a failed TWC or lean fault, so the signature stands for the
  compounded form. Lost: deleting a signature that seldom fires (would drop the compounded case).
- TIMING_RETARDED (hc 0-100, co2 11-16) already agrees with the ruling (HC falls with retard). No change.
- The wiki's mild cam vector is not added as a signature: it overlaps normal (lambda 0.98-1.03). Lost: a
  gas-only mild-cam call that the sources say cannot be made.
- cam_timing_rule `o2_threshold 1.2` is left: the ADVANCED O2 floor moves to 0.6 but the rule's gate is a separate
  decision (a lower gate widens rule firing). Lost: one-row consistency.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `376 passed, 1 skipped, 4 deselected`; R1 values applied to a copy (`recheck/scratch/sim_970/o.yaml`) and swapped in: `2 failed, 374 passed` — test_cam_timing_advanced_nox_rises, test_cam_timing_retarded_map_partially_normalises (old-bound samples, R3 re-pins); file restored |
| step 3 | SIMULATED | the copy prints the R1 new values on the changed lines |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/gaslab/gaslab/data/gas_lab_ontology.yaml; labs/gaslab/tests/unit/test_t_aud_970_cam_bands.py.

### Progress hook ###
T-AUD-970: GASLab cam-timing signatures carry mass-balance-consistent idle bands (RULING_963).

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
- 2026-12-15 B90 (precheck hand-back, upheld): R2 samples recomputed with lambda_chem (old MAF 1.2147, ADV 1.0194 fell outside); MAF o2 max 6.0 -> 5.0, ADV o2 min 0.6 -> 1.0 (box corners inside lambda; lost: the published O2 6.0 case corner, kept in the wiki); helper anchor named; step 2 timeout 300; DISPATCH.md committed so First action is clean.
