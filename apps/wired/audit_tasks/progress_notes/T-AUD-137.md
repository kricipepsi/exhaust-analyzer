# T-AUD-137 — docs G21 sourcing (Windows Cowork inline, firecrawl, 2026-12-06; DISPUTE TW0020, W1128)

- TW0020 (`labs/dtclab/wiki`, "DTC confirmation 3 drive cycles") vs doc 2 (`DTC_VOCABULARY.md:163`, CD0744).
  - https://www.rlescalambre.net/obd-ii-terminology-1-1 (fetched 2026-12-06): "P0135 is a Type B DTC. The monitor
    test must be on two consecutive trips to illuminate the MIL." and "the ECM/PCM will deactivate the MIL after
    three consecutive trips where the same fault is not detected."
  - https://pro.repairsolutions.com/article/diagnostic-trouble-codes (fetched 2026-12-06): "If the conditions that
    caused the MIL to light are no longer present for the next three consecutive trips, the computer automatically
    commands the MIL "Off"".
  - https://ww2.arb.ca.gov/sites/default/files/barcu/regact/2012/hdobd12/hdobd19711.pdf (CARB, primary, fetched
    2026-12-06): "...confirmed that a malfunction no longer exists (e.g., after the third consecutive driving cycle in
    which the corresponding monitor runs and the malfunction is not detected), extinguishes the MIL".
  - NOT settled. US OBD-II: 2 consecutive trips confirm (trade sources), 3 passing cycles extinguish (CARB, primary).
    The app's scope is Euro 1-5 petrol (ADR-0004) and the DTCLab wiki pins a deliberate 3/3/40 lifecycle
    (`labs/dtclab/wiki/01_dtc_state_lifecycle.md:81`). The EU EOBD rule (UNECE R83 Annex 11) was not found in this
    row. Split: T-AUD-140 sources the EU rule; no edit to TW0020/TW0065/TW0072 or the doc before it.
- W1128 (wiki "light-off ~400 °C") vs doc "~250-300 °C" (`OBD_VOCABULARY.md:442`, CD1038).
  - https://www.bitauto.hk/en/wiki/Three-Way%20Catalytic%20Converter/ (fetched 2026-12-06): "the catalyst's
    light-off temperature is roughly 250°C (480°F), with the optimum working temperature generally exceeding 750°F
    (approx. 400°C)."
  - https://grizzle.robotics.umich.edu/files/twc_conf.pdf (fetched 2026-12-06): "The catalyst is commonly said to
    light off when HC conversion efficiency reaches 50%." (definition; no number).
  - Settled: light-off (50 % conversion) about 250-300 °C; ~400 °C is the optimum operating temperature. Wrong side:
    WIKI (W1128 names the operating temperature as light-off). The doc stays.
- Scrapes: `recheck/.firecrawl/search-tw0020-trips.json`, `search-w1128-lightoff.json`, `search-tw0020-carb.json`.
- Fix: T-AUD-139 (registered) edits the W1128 wiki line. TW0020 waits on T-AUD-140.
