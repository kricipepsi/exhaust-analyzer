# Review T-AUD-305 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 17:29:38-17:31:15 (gemini-4-hydrogen-medium), exit 0, `check` PASS. Promoted into `audit-T-AUD-305`
  (stacked on `audit-T-AUD-304`): 4 adds, the paths of Files to touch; no D or R line.
- `ruling.py check T-AUD-305`: `OK T-AUD-305: 19 claims, CONFIRMED=1 PARTLY=15 CONTRADICTED=0 OPEN=3`, exit 0.
- All 19 read. CONFIRMED W1239 (STOICHIOMETRIC lambda band 0.97-1.03): L0715 tier B states the same range with a
  converter; holds. OPEN W1003, W1092, W1093: notes name the mismatch (R2 held).
- Weigh low at the merge: the L0148 "~2000 ppm per cylinder" trade estimate again (W0958, W1001, W1009), tier D L0158
  (W0961), NON-PETROL L0582 (W1086); W1081/W1084 rest on a legal idle limit, not a fault threshold.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
