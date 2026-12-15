# T-AUD-807 correction 01 (Windows Cowork, 2026-12-14)

Hand-back B63 (UNSATISFIABLE, hard, upheld, owner COWORK). R4(a) asked for a result equal to
`process(idle, reading_high=None)` AND not `WORN_VALVE_SEALS`. The idle reading alone resolves to `WORN_VALVE_SEALS`
(implementer's settling command: `WORN_VALVE_SEALS VALID` on 4f13338e), so no correct implementation passes.
The author's rehearsal did not run the no-high-reading case.

Change: R4(a) keeps the equality and the `high_idle_*` = None checks and drops "not WORN_VALVE_SEALS". New case (c):
high reading `GasReading(hc=10, co=0.02, co2=5.0, o2=0.1, nox=10)` is INVALID and gives `VVT_FAILURE` without R1
(Cowork measured on 7c001745), so the chemical-state equality fails without R1. Step 1 after-state: `3 passed`;
step 2: `337 passed, 1 skipped, 4 deselected`. R1-R3 unchanged.
