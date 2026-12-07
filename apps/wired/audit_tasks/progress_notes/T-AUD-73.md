# T-AUD-73 — G4c fix (Windows Cowork inline, tier 1, 2026-12-06), per the T-AUD-72 ruling

- P040 `labs/comlab/comlab/config/kg/catalyst_failure.json:39` mechanical_failure_mode: "Sustained misfire (> 1 % of
  combustion events)" -> "Sustained Type A (catalyst-damaging) misfire". The schema caps this field at 280 characters
  (`comlab/schemas/kg.py:55`): two longer wordings failed 195 tests + 84 errors (string_too_long); this one is 280.
- P042 `:215` IR test: healthy outlet "30-100 C hotter" -> "at least about 20 C hotter ...; a rise of 110 C or more
  means overheating".
- P041 `labs/dtclab/wiki/07_catalyst_egr_evap.md:56` backpressure at 2500 RPM `< 3.0 psi` -> `<= 1.5 psi`.
- Verification: comlab 614 passed; registry 557 passed, 5 skipped; dtclab 590 passed; case_library.html restored.
