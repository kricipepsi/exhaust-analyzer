# Review T-AUD-300 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:45:59-15:47:56 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-300`: 4 adds, the paths
  of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW and ## Time.
- `ruling.py check T-AUD-300`: `OK T-AUD-300: 23 claims, CONFIRMED=0 PARTLY=7 CONTRADICTED=0 OPEN=16`, exit 0.
- All 23 read (wiki gas bands W1482-W1567). No CONTRADICTED: the R2 different-quantity line (commit 61043dc1)
  held. OPEN notes name the mismatch: a statutory inspection limit (W1548, W1549, L0526), an idle reading at 2800 m
  (W1519, W1521, W1564), a general "optimum" range (W1520, W1550, W1557, W1565). These are cautious but follow R2;
  they stay with the leftovers for the paper sweep and the external prompts. No correction.

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
