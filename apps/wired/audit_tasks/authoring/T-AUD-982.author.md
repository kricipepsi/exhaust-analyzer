# Sidecar: T-AUD-982 (Cowork, 2026-12-16)

### Verified context ###
- EGR_STUCK_OPEN entry `gas_lab_ontology.yaml:499-515`, co line 507 (`max: 0.5`, T-AUD-534).
- Wiki `06b_fault_atlas_valvetrain_egr_combustion.md:71-72` (963-Q18 applied by T-AUD-969): idle CO 0.0-2.5 %,
  under load "normalises / normal / normal / low".
- 988 helper `_deposit_misfire_cleared` (`resolution.py`, step "1b" of the shared filter); both classify and ranking.
- Grid, R1 alone (`recheck/scratch/fam982/grid.py`, EGR DNA, 630 valid): 326 into EGR_STUCK_OPEN (POA 236, UNCL 86,
  RICH_MISFIRE 4); non-EGR 0.
- Gate simulation (`sim_gate.py`, `sim_gate2.py`, `sim_gate3.py`; helper monkeypatched in memory, base f629c782):
  no high idle 0 moves; high idle equal to idle 0 moves; normalising HN 394 moves (UNCL 312, INCOMPLETE_OXIDATION 72,
  EVAP 6, RICH_MISFIRE 4). Ranking agrees on 390; the 4 RICH_MISFIRE readings disagree (classify EGR, rank
  RICH_MISFIRE) -> R4. Base classify/rank splits on the same grid: 96 (no high), 24 (HN), 52 (same): rows 983/987.
- Every R6 reading classified on base f629c782 (`pins.py`): base column of the R6 table. No-gate mutant: b ->
  EGR_STUCK_OPEN (b catches it).
- Base suites f629c782: gaslab `583 passed, 1 skipped, 4 deselected`; apps/wired `322 passed`.

### Rulings and the tradeoff that lost ###
- R1/R2 widen to 2.5 behind a normalising-2500 gate. Lost: widen ungated (326 idle-only captures).
- R2 no NOx ceiling at 2500. Lost: a NOx gate (wiki gives "low" only; stuck-closed's > 2500 ppm is a different fault).
- R4 RICH_MISFIRE keeps HC > 1000 readings. Lost: EGR wins (classify/rank split on 4 readings).
- EVAP overlap (6 readings) accepted for now, EGR wins with the DNA evidence; trim separation registered as T-AUD-993.
- Plan REQUIRED: R4's mechanism and the R5 pair list are open construction.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | `pins.py` under the in-memory gate: a, k -> EGR_STUCK_OPEN, c-i as base; j fails without an R4 mechanism (expected); base: file absent |
| step 2 | RAN (base) | `583 passed, 1 skipped, 4 deselected` (f629c782) |
| step 3 | RAN (base) | `322 passed` (f629c782) |
| step 4 | RAN (base) | `0` and `0` |
| step 5 | DEFERRED | after the run |

### Exclusivity ###
gas_lab_ontology.yaml (EGR entry), resolution.py (shared filter), test_ontology.py, test_validators.py. No parallel
row on these files.

### Progress hook ###
T-AUD-982: EGR_STUCK_OPEN CO 0-2.5 (963-Q18); band above 0.5 only with a normalising VALID 2500 RPM reading.

### Cold read ###
skipped, plan-gated: run only on a trigger (contradiction grep hit or patched task).

### Correction history ###

- 2026-12-16 plan approved (correction 1): R4 option B; second model PROCEED.
