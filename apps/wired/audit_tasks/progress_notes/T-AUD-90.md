# T-AUD-90 — G11 sourcing, P005 only (Windows Cowork inline, firecrawl, 2026-12-06)

P005: ERR-EF-003 text "charging system output (13.5–14.5 V at 2000 RPM)" (`labs/comlab/comlab/config/kg/ecu_fault.json:67`)
vs wiki CW0096 healthy running battery voltage ~13.5–14.7 V (`labs/comlab/wiki/02_lab_input_contract.md:145`).
- https://js-alternators.com/blogs/blog/how-to-test-alternator (JS Alternators, rebuilder), fetched 2026-12-06:
  "with the engine running, a healthy alternator holds **13.5 to 14.8 volts** at the battery. Below 13.0 volts it
  isn't charging properly; above 15.0 volts the voltage regulat[or ...]".
- https://rebuildmasters.com/blogs/news/alternator-output-voltage (Rebuild Masters), fetched 2026-12-06: "expect
  roughly 13.5 to 14.5 V at the battery. - Some vehicles legitimately sit outside that band, because the computer or
  the regulator changes the target voltage."
- AutoZone DIY page gives 14.0-14.5 and "never exceed 16.5 volts" (same scrape).
- Scrape: `recheck/.firecrawl/search-p005-charging.json`.
- Settled: the healthy band reaches 14.8 V (computer-controlled and temperature-compensated regulators), so a 14.6 V
  reading is healthy. Wrong side: CODE (its 14.5 top tells the technician to suspect a healthy alternator). Fix
  (T-AUD-91): "13.5-14.8 V at 2000 RPM; above 15.0 V suspect the regulator". The wiki "~13.5–14.7" stays (inside the
  sourced band, marked approximate). Lost: keep 14.5 (flags healthy 14.5-14.8); 15.5 (one forum quote, no source).
