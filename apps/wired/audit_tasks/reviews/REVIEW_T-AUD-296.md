# Review T-AUD-296 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: the local sweep's ruling stage (`C:/4DApp/external_research/local_lit/SWEEP_PLAN.md` "Ruling stage"), split
strictly: this row is the frame/check tool and the slice table; the rulings are T-AUD-297..305.

## Facts (app clone, branch audit-T-AUD-296, commit 959b513e)
- 275 FOUND claims; best cited tier (T-AUD-289..292, 294, 295 and register classes): B 137, C 52, D 14, X 70,
  none 2. `ruling.py slices`: `wrote slices.csv: 203 claims, 9 slices of at most 23` (the A-D ones). The 72 on X
  or nothing are not ruled here: they stay with the leftovers (a FOUND on X is void).
- `build` writes RULING_<ID>.csv (claim frame + verdict, local_id, quote, source_value, note) and EVIDENCE_<ID>.md
  (the claim's A-D evidence lines from the sweep, with tier and NON-PETROL flag).
- `check`: bare frame FAIL (exit 1). Simulated fills from the sweep's own quotes pass on 7 of 9 slices; 301 and 303
  fail on 3 sweep quotes (one under 15 characters, two not verbatim in L0130 and L0720): the check catches Haiku's
  non-verbatim quotes. Negative control: CONFIRMED on a D source (RK0096, L0023) -> `FAIL ... needs a tier A-C petrol
  source`. Sample files removed. ruff clean.
- Rules in the check: CONFIRMED and CONTRADICTED need a tier A-C, non-NON-PETROL document among the claim's evidence;
  D or NON-PETROL allows only PARTLY or OPEN.

## Rulings and the tradeoff that lost
- Lane rows write only their RULING file; Cowork merges accepted files into verdicts.csv/sources.csv. Lost: each row
  appending to verdicts.csv (nine stacked writers to one file, quote checks tied to sources/S###.md copies).

Score 1/5. Reviewer: Cowork (tool row; checked by the simulation above).
