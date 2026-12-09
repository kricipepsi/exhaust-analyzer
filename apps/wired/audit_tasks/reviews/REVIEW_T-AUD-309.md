# Review T-AUD-309 (Cowork; tier 2 data row, Hydrogen medium on the lane) — ACCEPT 2026-12-09

## Facts (before the self-report)
- Lane exit 0, run 17:53-17:55. Diff vs 4f902f76: A progress note, A RESULT, M source_map.csv; no D or R line.
  Promoted into `audit-T-AUD-309` (bff7a6c4).
- Re-run in the clone: `ruling.py mapcheck 1 36` -> `OK source_map rows 1-36: ACADEMIC=21 SECONDARY=6 TRADE=9`.
- Rows 19-36 are all journal papers, theses or reports: ACADEMIC is right for each (titles and publishers listed in
  the review command output: Shaw 2002 Berkeley PhD, Norris 1995 MIT, Chan 1997 Chalmers, Meng 1976 NASA, ...).
- Three pairs are one work in two copies (PDF + its .md conversion): L0526/L0715 (Chan 1997), L0579/L0717
  (Farinango-Herrera 2024), L0536/L0697 (Apartsin 2026); L0582/L0720 (Kowalski 2025) likewise. Each copy gets its own
  S id at the merge. Not a defect of this row: the copies are separate register entries. The de-duplication belongs
  to harmonization phase 1 ("one source register", `external_research/HARMONIZATION_PLAN_20261209.md`).

## Lane note
The first `discard` ran while a Cowork shell sat in the worktree: git unregistered the worktree but could not remove
the folder. Finished by hand (folder removed, `agy/T-AUD-309` deleted, records moved to `.agy/done/`).

Score 2/5. Data row: no second review.
