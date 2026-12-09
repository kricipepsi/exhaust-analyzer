# Review T-AUD-314 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Harmonization phase 3 ("route by class"), the part that changes a status: INTERNAL_PARAMETER -> DESIGN_PARAMETER
directly. `facts.py`: a fact with no verdict whose members are all INTERNAL_PARAMETER gets DESIGN_PARAMETER, note
"INTERNAL_PARAMETER only: a design value; calibrate on case data (phase 6)".

## Facts (branch audit-T-AUD-314 from audit-T-AUD-313)
- Before: the old files failed the new check (`FAIL FACTS.csv differs from a rebuild`), as expected.
- After `build`: `OK facts: 2108 facts, 3830 claims; domain code claims 947 each in one fact; status CONFIRMED 74,
  CONTRADICTED 98, DESIGN_PARAMETER 512, OPEN 1175, PARTLY 249`. Diff: 512 FACTS rows, all to DESIGN_PARAMETER.
- Not moved: the one INTERNAL_PARAMETER-only fact with a CONTRADICTED verdict (a verdict outranks the class), and
  73 mixed facts (INTERNAL_PARAMETER with a domain class: 50 with RULE_OF_THUMB): a domain member may have an outside
  truth, so they stay OPEN. ruff clean.

## Rulings and the tradeoff that lost
- The class is the written reason; a per-fact reason waits for the calibration (phase 6). Lost: 512 hand-written
  reasons now.
- The route column for the other classes (primary documents / papers / external) is not added: no reader yet; the
  paper sweep reads LEFTOVERS.csv. Lost: a route column with no consumer.

Score 1/5. Reviewer: Cowork.
