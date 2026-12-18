# T-AUD-870 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-870 (T-AUD-776 D6). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) T-AUD-776/D6 print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): registry `774 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 870: 0.88 as a design weight; lost: stop OV-001 firing on P0117 (changes OV-001's reach) and a research prompt (no literature value for a cap).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `774 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/rules/overheating.json; labs/comlab/registry/tests/test_t_aud_870_ov003_leads.py.

### Progress hook ###
T-AUD-870: OV-003 (head gasket) leads the overheating group when ECT > 115, P0117 and COOLANT_LEAK_INTERNAL all hold.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
