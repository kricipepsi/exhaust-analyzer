# T-AUD-65 — G2 fix, wiki part (Windows Cowork inline, tier 1, 2026-12-06)

- Split (strict split): G2's fix holds two deliverables. This row edits the wiki for P026/P027 (T-AUD-64: WIKI).
  P034-P036 (T-AUD-64: CODE) are live ERR-CF-004 / CF-004 gates and texts: new row T-AUD-116, tier 3. Lost: one row
  (a text edit and a rule-gate change with a corpus rehearsal under one pass line).
- Edit: `labs/obdlab/wiki/OBDLab_KG_Wiki.md:737` SI healthy downstream O2 `Flat (0.4–0.6 V)` -> `Flat, ~0.6–0.7 V`
  (GearMedic, `sourcing/G2.csv` P026). In place, no line shift. Code texts (0.6-0.7 V) stay.
- Finding carried to T-AUD-116: the wiki's CATALYST_OVERWHELMED row (`:752`) says downstream High 0.6-0.8 V; the code's
  ERR-CF-004 (CATALYST_OVERWHELMED) gates 0.4-0.5 V; the triage compared it with the dead-catalyst row (`:849`). Settle
  which state the gate describes before changing it. The healthy 0.6-0.7 V now touches the overwhelmed 0.6-0.8 V band.
- Verification: OBDLab suite 556 passed, 2 skipped; 1 file, 1 line.
