# T-AUD-809 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-809 (triage S1, T-AUD-673 D7). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-673/D7 on cc2c8a13: `REPRO D7 dead_cat_chem=VVT_FAILURE cat_not_lit_co2_min=13.5 diagnose=CF-001(0.901)`.
2. `resolution.py`: `has_dead_both = idle_is_dead and high_is_dead`; the append happens only inside `if c == "CATALYST_NOT_LIGHTING_OFF"`.
3. Baselines on cc2c8a13: gaslab `345 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Append on `has_dead_both` alone. Lost: a new dead-catalyst ontology box (new bounds, no source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `345 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
resolution.py. After T-AUD-810, before T-AUD-808. Precheck the anchors on dispatch (810 edits the block).

### Progress hook ###
T-AUD-809: dead at both speeds -> CATALYST_OVERWHELMED; D7 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
