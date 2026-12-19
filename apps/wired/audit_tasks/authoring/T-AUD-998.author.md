# T-AUD-998 — authoring sidecar (Windows Cowork, 2026-12-19, day)

Input: ledger row T-AUD-998 and its 2026-12-19 ruling from answer 30 (998-Q01; claims
`recheck/scratch/ans_20261219/30.claims.md`). Tier 2, agy lane gemini-4-neon-medium. Plan NONE.

### Verified context ###
1. Branch tip at authoring `5164558f`. Registry suite `829 passed, 5 skipped` (Verification step 1 run by Cowork).
2. `shim._score_rule` on the base, trims 25/20: MAP 60/85/95 LEAN → VL-001 0.85, VL-003 0.9; MAP 60/85/95 RICH →
   VL-001 None, VL-003 0.9.
3. Simulation of R1 (pydantic `model_copy`, map 80.0, chemistry tier GATING), trims 25/20: LEAN MAP 60 and 79 → VL-003
   None, VL-001 0.85; LEAN MAP 81/85/95 → VL-003 0.9, VL-001 0.85; RICH and no chemistry at every MAP → VL-003 None.
   The C5 boost pin of `test_t_aud_588_lean_boost_rich_side.py::test_c5_boost_kept_at_stoichiometric` stays 0.95
   (old 0.95, new 0.95).
4. Tests that pin the changed values (grep `VL-003` in `labs/comlab/registry/tests/`): `test_vacuum_leak_rules.py`
   (asserts "missing map_kpa gt 50.0 GATING OBD", "missing LEAN_MIXTURE DEFINITIVE chemistry"),
   `test_t_aud_872_vl003_ceiling.py` (decisive reading MAP 60), `test_t_aud_588_lean_boost_rich_side.py` (unaffected, item 3),
   `test_t_aud_364_ceiling.py` (docstring only).
5. `passes_cases` is a curated list (`schema_v2.py` `Field(min_length=1)`); no wiki or vocab text states the 50 kPa
   "near atmospheric" value (grep `near.atmospher` outside audit and task folders: only v7 run outputs).
6. `vacuum_leak.json` is in no resync register (grep: only `audit/SOURCE_STRENGTH_20261219.csv`).

### Rulings and the tradeoff that lost ###
- 80 kPa: the low edge of the sources' near-atmospheric / severe-leak values (Kia 81, MOTOR near-stall 84.4). Lost:
  85-90 kPa (the answer's own "≥ 85-90 % of BARO" cites the unidentified fn 1).
- GATING chemistry: VL-001 already gates LEAN this way. Lost: a RICH exclusion row (a new evidence shape).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `829 passed, 5 skipped` |
| step 2 | DEFERRED | base prints REPRO (VL-003 0.9 on RICH, item 2); after NOREPRO |
| step 3 | RAN | restores the HTML; no output |
| step 4 | RAN | empty at authoring |

### Exclusivity ###
labs/comlab/registry/rules/vacuum_leak.json; the three test files in Files to touch.

### Progress hook ###
T-AUD-998: VL-003 gates on LEAN_MIXTURE and MAP > 80 kPa (near atmospheric), answer 30.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
