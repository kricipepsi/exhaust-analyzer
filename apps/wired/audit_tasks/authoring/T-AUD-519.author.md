# T-AUD-519 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: the ledger row T-AUD-519 and RULINGS W0476/W0479 (PARTLY, T-AUD-503). Tier 2, Opus 5.5 medium headless
(the operator's 2026-12-09 ruling, Opus for tier 2 while agy is out).

### Verified context ###
1. Silicon lines (`grep -rn -i silic` over the gaslab, dtclab, comlab and obdlab wikis and `vocabulary.py`):
   gaslab 04:171, 05:107, 07:93/98/133-135, 09:45; dtclab 09:112; comlab `vocabulary.py:267`; obdlab wiki 679 and 685.
2. Claims: C0402 holds W0476-W0482. C0329 holds W0333-W0335. 07:93 and 07:134 (W0905, W0920) and dtclab 09:112
   (TW0461) are NON_DOMAIN.
3. `ecu_fault.md` and `vocabulary.py:267` are in no register: their candidate count is 0.
4. dtclab wiki register: drift from T-AUD-410 repaired by Cowork (b6892e76). After that it prints `CLAIMS OK dtclab/wiki
   candidates 581 covered claims 683`.
5. Baselines: dtclab `592 passed`; gaslab `286 passed, 3 skipped, 4 deselected`; comlab `1057 passed, 5 skipped`.
   `facts.py build` OK: CONFIRMED 305, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 558, PARTLY 508.

### Rulings and the tradeoff that lost ###
- R1 per T-AUD-503. Lost: one polarity (either direction), which the OEM paper refutes.
- The unsourced numbers are removed, not re-sourced. Lost: a research prompt for poisoned-sensor tailpipe values
  (low value: the direction carries the diagnosis).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | CLAIMS OK scope=wiki 680/1170 (T-AUD-520) |
| step 2 | RAN | CLAIMS OK dtclab/wiki 581/683 (after b6892e76) |
| step 3 | RAN | 286 passed, 3 skipped |
| step 4 | RAN | 592 passed |
| step 5 | RAN | 1057 passed, 5 skipped |
| step 6 | DEFERRED | `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
No other row runs. Writes the gaslab wiki and dtclab wiki registers and the facts files.

### Progress hook ###
T-AUD-519: silicon poisoning two-pathway text on 7 lines; W0476-0482 and W0333-0335 retired; registers re-keyed.

### Cold read ###
cold read 2026-12-11: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

### Correction history ###
- 2026-12-11 correction 1 (R5), after hard hand-back B35. Author defect: R2 retired claims without sweeping their references (same_as cells in claims.csv and OW0298; GK0143/GK0144 crosscheck), and it dropped W0477 although it is ruled. Ruled: keep the 04:171 numbers (the code calibration partner), keep W0477 at its fix value, retire only W0476 and W0478-W0482, and clear their references. Lost alternative: retiring the code calibration too; that is a code row with no source in hand.
