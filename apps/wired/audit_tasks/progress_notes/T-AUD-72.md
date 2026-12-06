# T-AUD-72 — G4c ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: trip thresholds are ruled)

Bounds from pages already fetched (`recheck/.firecrawl/aud68/q2.json`, aa1car converter page).
- P041 backpressure at 2500 RPM: aa1car "should not exceed 1.25 psi at 2,500 rpm" (some vehicles). Choice: <= 1.5 psi
  (the code value). Fix side: wiki `labs/dtclab/wiki/07_catalyst_egr_evap.md:56` (< 3.0 psi). Lost: 3.0 psi (passes
  a restriction aa1car calls excessive).
- P042 IR outlet minus inlet at 2500 RPM: aa1car modern MPI converters "may only be 30 degrees F or so" (~17 C); a
  difference "of 200 degrees F or more means trouble" (~110 C, overheating). Choice: >= about 20 C (the wiki value).
  Fix side: code `kg/catalyst_failure.json:215` (healthy 30-100 C would call a healthy modern converter dead). Lost:
  15 C (converts an approximate "or so" too exactly).
- P040 Type A misfire rate: no fetched source states it; the code value (> 1 %) is a mechanism text, not a gate.
  Choice: the text names the OBD Type A catalyst-damaging rate (load and RPM dependent) with no number. Lost: the
  wiki's ~5 % at 80 % load in code without a fetched source (firecrawl rule).
