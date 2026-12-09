# Review T-AUD-306 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: the merge stage of the local rulings T-AUD-297..305 (handoff 20261209_1740 table row 1), split strictly:
this row is the tool and the source-map frame; T-AUD-308/309 fill the map (lane), T-AUD-310 runs the merge,
T-AUD-311 writes the leftovers list.

## Facts (app clone, branch audit-T-AUD-306 stacked on audit-T-AUD-305, commit 272a27f7)
- `ruling.py sourcemap`: `wrote source_map.csv: 36 documents, S054-S089` (the documents the 158 non-OPEN verdicts
  rest on; title, publisher, kind left empty).
- `ruling.py merge YYYY-MM-DD`: re-runs `check` on all nine slices, refuses an incomplete map, a claim already in
  verdicts.csv or an S id already in sources.csv; appends verdicts (note prefixed `[local L#### tier T(+NON-PETROL)]`
  so the harmonization weighs D and NON-PETROL low), sources (`local:L####`), and `sources/S###.md` excerpts of the
  quoted lines with their line numbers.
- Simulation with placeholder map values: `merged 158 verdicts (CONFIRMED=9 PARTLY=149), 36 sources`; check_verdicts
  on the 158-claim scope: 0 new errors (19 pre-existing orphan errors, fixed by T-AUD-307). Second merge run:
  `FAIL S087: already in sources.csv` ... (repeat refused). Simulation reverted; `git status` clean. ruff clean.
- No overlap: none of the 203 ruled claims had a verdict in verdicts.csv (measured). No ruled CONFIRMED is a
  LEGAL_LIMIT claim (9 CONFIRMED: 3 DIAGNOSTIC_THRESHOLD, 2 PHYSICAL_CONSTANT, 4 ANALYSER_SPEC).

## Rulings and the tradeoff that lost
- OPEN verdicts are not merged (verdicts.csv has no OPEN); they go to the leftovers list (T-AUD-311).
- Weak support is flagged in the note, not dropped: the tier tag keeps the evidence visible. Lost: a weight column
  (schema change with no reader yet).
- Title, publisher and kind need reading each document: a lane row. Lost: Cowork reading 36 document heads inline.

Score 1/5. Reviewer: Cowork (tool row; checked by the simulation above).
