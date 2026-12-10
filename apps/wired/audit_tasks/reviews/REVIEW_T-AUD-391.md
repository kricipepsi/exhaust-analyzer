# Review T-AUD-391 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-10

Row: merge the delta ruling (T-AUD-388/389/390) into the wiki register (handoff 20261210_1323 item 1). Done inline:
the tool fix is one line and the source fill is 19 rows, so a dispatch costs more than the work (CLAUDE.md, tier 1).

## Facts (app clone, branch audit-T-AUD-358)
- Pre-check: `use_delta()` switched SWEEP, UNIT_GLOB and SLICES only, so `--profile delta sourcemap` would target the
  merged local `source_map.csv` and refuse (`exists; not overwritten`). Fix: `use_delta()` sets
  `MAP = source_map_delta.csv` (the `papers` profile has its own map for the same reason, T-AUD-349).
- Measured before the merge: the non-OPEN delta verdicts rest on 19 documents, 0 of them already in sources.csv;
  0 of the 61 claims already in verdicts.csv.
- `ruling.py --profile delta sourcemap`: `wrote source_map_delta.csv: 19 documents, S100-S118` (sources.csv ended
  at S099).
- Source fill (Cowork, from each document's first lines): ACADEMIC 12, TRADE 6, SECONDARY 1.
  `mapcheck 1 19`: OK.
- `ruling.py --profile delta merge 2026-12-10`: three slices re-checked OK; `merged 61 verdicts (CONFIRMED=9
  PARTLY=52), 19 sources`.
- `check_verdicts.py --scope scope/T-AUD-391.txt`: `VERDICTS OK ... claims 61` (sources 115, primary 12).
- `facts.py build`: OK, 2087 facts. Status moves against the copy taken before the build: OPEN -> PARTLY 51,
  OPEN -> CONFIRMED 9, no new facts. Totals CONFIRMED 120 -> 129, PARTLY 267 -> 318, OPEN 1192 -> 1132.

## Rulings and the tradeoff that lost
- L0929 is a local copy of the Walker Exhaust page that is already S023. It gets S113 with the title
  "(local copy of the page that is also S023)". `merge` cannot reuse an S id. Lost alternative: teach `merge` to reuse
  an existing source, which is new code for one duplicate.
- L0206 (`lambda.pdf`) names its maker in its last lines ("Crypton Diagnostic Equipment"); kind TRADE.
- L0960 (Magneti Marelli 1AP workshop manual extract) names no publisher. Its publisher is "publisher not stated
  (workshop manual)", kind TRADE, tier D as ruled in T-AUD-386/387.
- The 16 OPEN rulings, the 46 X-only FOUND claims and the 530 NOT_FOUND claims stay OPEN as input to research prompts.
- No second-model review: this row is a merge of rulings that were already reviewed, plus one line of code.
