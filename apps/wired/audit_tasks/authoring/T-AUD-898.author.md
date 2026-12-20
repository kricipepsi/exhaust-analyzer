# T-AUD-898 — authoring sidecar (Windows Cowork, 2026-12-19, day)

Input: ledger row T-AUD-898 and its 2026-12-19 ruling from answer 30 (898-Q01; claims
`recheck/scratch/ans_20261219/30.claims.md`). Tier 2 after the survey (one constant, text, re-pins; the handoff
estimated tier 3 before it), agy lane gemini-4-neon-medium. Plan NONE.

### Verified context ###
1. Branch tip at authoring `03b3dc5d` (T-AUD-1036 promoted on top as `a224f704`, disjoint files). `delta_engine.py:158` `_TRIM_BAND = EngineStateBucket.STRESS_IDLE`,
   `:159` `_GAS_BAND = EngineStateBucket.REGULATORY_HIGH_IDLE`; the trim step abstains on `frame.rpm_state_bucket != _TRIM_BAND`.
2. OBDLab `state_bucketing.py::compute_bucket`: REGULATORY_HIGH_IDLE = idle_rpm_high ±10 % (default 2500-3000);
   STRESS_IDLE = stress_idle_rpm_target ±10 % (comlab schema `ge=2800, le=5000`). Wired builds no SecondOperatingPointFrame.
3. Base D5 probe: `REPRO D5 buckets with both ΔTrim and Δgas evaluated=0 of 5`. Copy with R1
   (`recheck/scratch/sim898/D5_sim.py`): `NOREPRO D5 both evaluated on ['REGULATORY_HIGH_IDLE']`.
4. Comlab suite on a scratch copy (`recheck/scratch/sim898/comlab`, PYTHONPATH copy + harness): unpatched 8 failed
   (copy artifacts: files outside the copy), 1358 passed; R1 only: 17 failed = the 8 + 9 pins
   (test_delta_engine 7, test_delta_router_wiring 1, test_t_aud_756 1); R1 + R3: the same 8, 1358 passed.
   Full repo comlab base `1366 passed, 5 skipped`; wired `342 passed` at `18ba3e57`.
5. Check 32: no function renamed or re-signed; the changed name is the class constant `_TRIM_BAND` (grep: the engine
   and `tests/unit/test_delta_engine.py:57`, its own copy). delta_engine.py has 23 code claims (CK0002 at line 162);
   R1/R2 replace lines in place, so Cowork runs the comlab-code resync after promote. Wiki `11_two_point_delta.md:69`
   ("ΔTrim @ STRESS_IDLE (3500–4500 RPM)"): Cowork inline after promote.

### Rulings and the tradeoff that lost ###
- Move ΔTrim to REGULATORY_HIGH_IDLE (the gas fast-idle bucket). Lost: change STRESS_IDLE's rpm target to 2500 (it
  would also move OBDLab's VE and MAF-contamination rules, which have their own sources).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | base: file absent; after `2 passed` (item 3) |
| step 2 | SIMULATED | copy with R1+R3: base failures only (item 4); after = base 1366 + 2 |
| step 3 | RAN | `342 passed` at `18ba3e57` |
| step 4 | RAN | base REPRO; simulated NOREPRO (item 3) |
| step 5 | RAN | empty at authoring |

### Exclusivity ###
The five comlab files in Files to touch; no overlap with T-AUD-1036 (gaslab ontology + one gaslab test).

### Progress hook ###
T-AUD-898: ΔTrim band STRESS_IDLE -> REGULATORY_HIGH_IDLE (answer 30); D5 NOREPRO; 9 re-pins.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
