# Review T-AUD-304 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 17:25:06-17:27:35 (gemini-4-hydrogen-medium), exit 0, `check` PASS. Promoted into `audit-T-AUD-304`
  (stacked on `audit-T-AUD-303`): 4 adds, the paths of Files to touch; no D or R line. (First promote refused: the
  accept tool had left the T-AUD-303 ledger row uncommitted; fixed, then promoted.)
- `ruling.py check T-AUD-304`: `OK T-AUD-304: 23 claims, CONFIRMED=0 PARTLY=19 CONTRADICTED=0 OPEN=4`, exit 0.
- All 23 read (pattern bands W0585-W0957, catalyst and lean families). No CONTRADICTED. OPEN: W0728, W0898 (a legal
  limit, not a dead-catalyst band), W0902, W0956: each note names the mismatch (R2 held).
- Weigh low at the merge: six rows on NON-PETROL L0582 (W0874, W0876, W0947-W0949), tier D L0158 (W0887, W0951);
  L0579 is the 2800 m altitude study (W0888, W0889, W0892).

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
