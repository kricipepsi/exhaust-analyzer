# T-AUD-923 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-923 (successor of T-AUD-816 B76; NS half split to T-AUD-927). Tier 3 construct, Opus 5.5 medium headless (operator 2026-12-15). Plan NONE: the construct is pinned (R1-R3).

### Verified context ###
1. Survey `C:/4DApp/recheck/scratch/survey_T-AUD-923.md`: `_check_obd_evidence` :707 returns False on None; any_satisfied counted at :1235 and :1297; DTC exclusions filtered at :1191, :1246, :1299.
2. Probe T-AUD-776/D3 REPRO (NF-001 0.93 at ECT 120). Baselines registry 746 (752 after 866/868), comlab 1190 (1196), wired 296.

### Rulings and the tradeoff that lost ###
- `absent_ok` on OBDEvidence, GATING only, never evidence. Lost: a new strategy enum on OBD rows (bigger schema change); a plan gate (the construct is small and pinned).
- NS rpm half split to T-AUD-927 (rpm not mapped from live OBD; REAL-003 rpm 800 conflict). Lost: one row with a data ruling inside.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | survey §4 REPRO |
| step 2 | RAN | survey §7 count plus 6 from 866/868 |
| step 3 | RAN | survey §7 wired 296 |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
schema_v2.py, integration_shim.py, no_fault.json, SCHEMA_V2_SPEC.md. After T-AUD-922 (integration_shim.py).

### Progress hook ###
T-AUD-923: OBD absent_ok exclusion row; NF-001 ect_c < 120.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
