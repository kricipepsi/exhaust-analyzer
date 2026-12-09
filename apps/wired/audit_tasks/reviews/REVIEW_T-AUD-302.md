# Review T-AUD-302 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 17:18:04-17:20:06 (gemini-4-hydrogen-medium), exit 0, `check` PASS. Promoted into `audit-T-AUD-302`
  (stacked on `audit-T-AUD-301`): 4 adds, the paths of Files to touch; no D or R line.
- `ruling.py check T-AUD-302`: `OK T-AUD-302: 23 claims, CONFIRMED=0 PARTLY=20 CONTRADICTED=0 OPEN=3`, exit 0.
- All 23 read (diagnostic gas thresholds W0137-W0232). No CONTRADICTED. OPEN: W0137, W0138 (sources give a two-gas
  CO+CO2 15 % dilution gate, not the three-gas triangle gate: different quantity, R2 held), W0213 (normal idle at
  altitude, not a lean fault).
- PARTLY follows the spec (line 63: NON-PETROL may give only PARTLY). Weigh low at the merge: W0224 (diesel source
  L0808 for a petrol NOx bound), W0178 (NON-PETROL L0519), and the tier D L0158 rows (W0198-W0203). The L0148 misfire
  "~2000 ppm per cylinder" estimate supports five claims (W0180, W0181, W0230 and others); it is one trade figure.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
