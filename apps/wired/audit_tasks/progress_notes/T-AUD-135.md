# T-AUD-135 — docs (Windows Cowork inline, tier 1, 2026-12-06; triage T-AUD-103)

- G18 trim envelope: `docs/COMLab_LLD.md:405` "[-254, 254]" -> "[-200, 198.44]"; both SEMANTIC_CONTRACT.md copies (comlab :201, semantic :228) "−254..+254 %" -> "−200..+198.44 % (J1979)" (code `ingestion.py:351` ge=-200.0, le=198.44). CD0279 CD1224.
- Suites after T-AUD-133..136: comlab 641, registry 559/5, dtclab 592, obdlab 557/2, wired 193. Branch `fix/T-AUD-103` line (`fix/T-AUD-133`).
