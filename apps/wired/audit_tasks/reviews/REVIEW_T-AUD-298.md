# Review T-AUD-298 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:37:32-15:39:15 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-298`: 4 adds, the paths
  of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW and ## Time.
- `ruling.py check T-AUD-298`: `OK T-AUD-298: 23 claims, CONFIRMED=1 PARTLY=20 CONTRADICTED=1 OPEN=1`, exit 0.
- All 23 read. CONFIRMED: RK0050 (R = 8.314 J/(mol K), L0804). 16 more COMLab deltas (CK1535-CK1551) match
  L0665 Table 1 (LPG taxis): PARTLY by R3. RK0049 28.97 vs L0688 28.96 lb/lb-mole: PARTLY kept (rounding edge).

## Correction (Cowork ruling, commit 4f8b36f2)
- RK0013 (`labs/obdlab/obdlab/core/o2_normalizer.py` `_ZONE_LEAN_BOUNDARY = 0.40`) CONTRADICTED -> PARTLY. The code
  bounds the lean zone of a 3-zone model (lean < 0.40 V, 0.40-0.60 V stoich band, rich > 0.60 V); L0028 states the
  2-zone switch point ("A lean mixture will be less than 0.45 volts"). Not the same quantity; both put lean below
  about 0.45 V. The 0.40 V band edge is a design parameter. After: `CONFIRMED=1 PARTLY=21 CONTRADICTED=0 OPEN=1`.
  Lost alternative: CONTRADICTED, which would open a fix row against a deliberate dead band.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
