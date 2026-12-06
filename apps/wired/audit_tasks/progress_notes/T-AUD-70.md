# T-AUD-70 — G4b sourcing (Windows Cowork inline, tier 1, 2026-12-06)

- Pairs sourced: P047 (pre-cat HC, wiki <= 300 ppm vs code ~100 ppm) and P049 (pre-cat CO, wiki up to 1.5 % vs code
  ~0.6 %), both `labs/comlab/comlab/config/kg/catalyst_failure.json:90`. P079-P081 are trip thresholds: ruled in T-AUD-71.
- Two firecrawl searches (`recheck/.firecrawl/aud70/q1.json`, `q2.json`). Grep for pre-cat / engine-out / inlet with a
  ppm or % value finds only engine-out NOx. Both pairs `UNSOURCED`; nothing filled from memory.
- Inline, not the lane: Cowork had already read both files to the same result. Lost: a lane run (~2 min) for it.
- Gate: `SOURCING OK sourcing/G4b.csv rows 2`, {'UNSOURCED': 2}.
