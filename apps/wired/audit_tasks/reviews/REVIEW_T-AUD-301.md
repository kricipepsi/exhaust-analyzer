# Review T-AUD-301 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 17:14:03-17:16:01 (gemini-4-hydrogen-medium), exit 0, `check` PASS. Promoted into `audit-T-AUD-301`
  (stacked on `audit-T-AUD-300`): 4 adds, the paths of Files to touch; no D or R line.
- `ruling.py check T-AUD-301`: `OK T-AUD-301: 23 claims, CONFIRMED=0 PARTLY=21 CONTRADICTED=0 OPEN=2`, exit 0 (quotes
  verbatim in the named local document, minimum length held).
- All 23 read (wiki idle gas bands W1570-W1689, W0011). No CONTRADICTED. PARTLY notes name the gap: a single
  reading inside a claimed band, a legal idle limit used as a band bound (W1575-W1577, W1677, W1683), a qualitative
  "NOx near 0 at idle" (W1579, W1615, W1674, W1686). OPEN: W1573 (qualitative only, tier D), W1682 (10-48 ppm HC
  does not decide the band). Both go to the leftovers.
- Caution for the merge: W1570's quote carries "220% HC" as printed in the source (unit error in the source); the
  ruling uses only its CO value. W1678 is PARTLY on a tier D source that agrees; weigh low.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
