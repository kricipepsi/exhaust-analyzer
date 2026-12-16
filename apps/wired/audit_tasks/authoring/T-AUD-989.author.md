# Sidecar: T-AUD-989 (Cowork, 2026-12-16)

### Verified context ###
- Ring arm `resolution.py:489-497`, WORN_ENGINE arm `:498-504`; lone route edge `gas_lab_ontology.yaml:419-427`.
- Wiki `06a_fault_atlas_oil_mechanical.md:76-77` (963-Q12 applied by T-AUD-968); discriminator row `:121` still old.
- Every R4 reading classified on base `6cad332a` (`recheck/scratch/fam989/pins.py`): base column of the R4 table.
- Lone-route widening grid (`recheck/scratch/fam989/route_grid.py`, 2304 valid high-idle readings): hc min 60 ->
  891 UNCLASSIFIED -> WORN_PISTON_RINGS (379 with HC <= 100); hc min 101 -> 512.

### Rulings and the tradeoff that lost ###
- R1 lone route unchanged. Lost: widen the edge to Q12 (healthy high-idle readings become ring faults).
- R2 Q12 band only through the idle->2500 rise, OR'd with the old arm. Lost: replace the old arm (case e stops routing).
- R2 idle HC < 150 without a trim. Lost: rings arm takes idle 150 (base WORN_ENGINE pair f moves with no trim evidence).
- Plan NONE: the rulings fix the trigger and every reading; tier 3 keeps the second-model result review.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | R2 applied to a copy of gaslab (`recheck/scratch/fam989/sim`); `pins_sim.py`: all 12 R4 cases give the expected result; base: file absent |
| step 2 | SIMULATED | base `561 passed, 1 skipped, 4 deselected` (6cad332a); R2 copy: `559 passed` + 2 wiki-file tests that need the uncopied wiki (FileNotFound), no behaviour failure |
| step 3 | SIMULATED | base `322 passed` (6cad332a); with the R2 copy first on PYTHONPATH `322 passed` |
| step 4 | DEFERRED | no `T-AUD-989` marker on base |
| step 5 | DEFERRED | after the run |

### Exclusivity ###
resolution.py (ring arm), new gaslab test file. No parallel row.

### Progress hook ###
T-AUD-989: WORN_PISTON_RINGS claims the 963-Q12 2500 RPM band only from an idle->2500 HC and CO rise.

### Cold read ###
skipped, plan-gated: run only on a trigger (contradiction grep hit or patched task).

### Correction history ###
