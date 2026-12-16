# T-AUD-978 — reviewer sidecar

### Verified context ###
1. Observed 2026-12-15: `resolution.py` holds the five R1 comparisons (Preconditions grep count 5). T-AUD-970 changed
   the ontology only (`recheck/reviews/T-AUD-970_review.md`).
2. Observed: ontology after T-AUD-970: MAF o2 2.0-5.0, lambda 1.05-1.18; MAP lambda 0.82-0.91. Wiki 06b:50 MAF 2500
   O2 0.6-2.0; 06b:57 ADVANCED 2500 O2 0.2-1.8 (T-AUD-967, RULING_963 mass balance).
3. Simulated: R1 applied in place, gaslab suite `379 passed, 1 skipped, 4 deselected` (no failure); file restored.
   Diff kept at `recheck/scratch/t978_sim.diff`.

### Rulings and the tradeoff that lost ###
- MAF idle O2 max follows the ontology 5.0, not the wiki 6.0: T-AUD-970 kept the box corner inside its lambda band
  (B90). Lost: the wiki's published-case corner.
- Lower 2500 O2 floors (MAF 0.6, ADVANCED 0.2) weaken the persistence test against a vacuum leak that normalises;
  the lambda windows (MAF 1.03-1.09, ADVANCED 1.01-1.05) still bound them. Lost: keeping the old floors, which sat
  above what their own lambda floors allow by mass balance.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `379 passed, 1 skipped, 4 deselected`; R1 applied: `379 passed` (no failure); restored |
| step 3 | DEFERRED | no `T-AUD-978` marker on base |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
Touches `resolution.py` and one new test only. T-AUD-971..975, 979 touch the ontology YAML: no overlap.

### Progress hook ###
T-AUD-978: resolution.py cam-timing discriminator bands equal the T-AUD-970 ontology and GASWIKI-06B bands.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
