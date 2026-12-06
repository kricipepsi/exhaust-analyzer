# T-AUD-133 — docs (Windows Cowork inline, tier 1, 2026-12-06; triage T-AUD-103)

- G16 doc enum counts: `docs/COMLab_HLD.md:308` upstream_o2_type "4-value" -> "5-value ... and NONE" (code: NARROWBAND, WIDEBAND_AFR, WIDEBAND_LAMBDA, WIDEBAND_NB_SIM, NONE); `docs/COMLab_LLD.md:412` DTCRoutingTag 19-value -> 17-value (CD0148 CD0224 CD0281). LLD:106 is the drift table that already states code 17; kept.
- Suites after T-AUD-133..136: comlab 641, registry 559/5, dtclab 592, obdlab 557/2, wired 193. Branch `fix/T-AUD-103` line (`fix/T-AUD-133`).
