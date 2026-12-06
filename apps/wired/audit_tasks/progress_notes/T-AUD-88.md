# T-AUD-88 — G10 sourcing, P051 only (Windows Cowork inline, firecrawl, 2026-12-06)

P051: wiki W0194 "~15.5 % ceiling" for petrol complete-combustion CO2 (`labs/gaslab/wiki/03_five_gases_reference.md:70`)
vs II-001 GATING `co2 > 16.0` rejects the input (`labs/comlab/registry/rules/invalid_input.json:14`).
- Physical ceiling: https://www.motor.com/magazine-summary/5-gas-analysis-may-1998/ (MOTOR, "5-Gas Analysis", May
  1998), fetched 2026-12-06: "the maximum percentage for CO2 (green line) is about 14.7%. You may encounter higher
  percentages on your analyzer. That's because most analyzers don't measure CO2 or O2 nearly as accurately as they
  do CO, HC and NOX."
- Analyser readings: https://www.walkerexhaust.com/support/tech-tips/five-gas-diagnostic-chart.html (Walker), fetched
  2026-12-06: "Readings that would indicate a properly functioning engine and converter (at idle) | CO2 14.5 - 16%".
- Scrapes: `recheck/.firecrawl/search-p051-b.json`, `search-p051-c.json`.
- Settled: a healthy engine reads up to 16 % on an analyser, so the II-001 reject gate `> 16.0` is the safe side
  and stays (a gate at 15.5 would reject healthy readings). Wrong side: WIKI. W0194's "~15.5 %" is neither the
  theoretical value (about 14.7 %) nor the analyser limit (16 %). Fix (T-AUD-89): the wiki line states both: theory
  about 14.7 %, analysers read up to about 16 % at a healthy idle. Lost: gate 15.5 (rejects healthy idle 15.5-16.0);
  leave the wiki (a number with no source).
