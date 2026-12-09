# Review T-AUD-303 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT with correction 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 17:21:09-17:23:03 (gemini-4-hydrogen-medium), exit 0, `check` PASS. Promoted into `audit-T-AUD-303`
  (stacked on `audit-T-AUD-302`): 4 adds, the paths of Files to touch; no D or R line.
- `ruling.py check T-AUD-303` as delivered: `CONFIRMED=1 PARTLY=15 CONTRADICTED=2 OPEN=5`, exit 0.
- All 23 read (fault-pattern gas signatures W0235-W0584). CONFIRMED W0244 (lambda < 1 when rich, L0131 tier C petrol)
  holds.

## Correction (Cowork, in this branch): 2 CONTRADICTED re-ruled under R2
- W0430 (RICH_MISFIRE CO > 1.0 %): L0134 gives the CO at which rich misfire *begins* (3-4 %). That is an onset point
  against a detection threshold, which R2 names as a different quantity. Same direction -> PARTLY.
- W0439 (HIGH_COMBUSTION_TEMP lambda ~ 1.0): L0130 names a lean mixture as a *cause* of high combustion temperature.
  It does not state the lambda observed under the pattern, and it points the other way -> OPEN. Kept as a lead for the
  external check (L0130: lambda > 1.0).
- After correction: `OK T-AUD-303: 23 claims, CONFIRMED=1 PARTLY=16 CONTRADICTED=0 OPEN=6`.
- This is the third over-call of CONTRADICTED on a different quantity (after RK0013 and RK0360), even with R2's line.
  Read every CONTRADICTED in 304 and 305.

Weigh low at the merge: W0490 (NON-PETROL L0720), W0426/W0237 (tier D L0158), W0417/W0419 (L0147/L0148 trade
estimates per cylinder).

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
