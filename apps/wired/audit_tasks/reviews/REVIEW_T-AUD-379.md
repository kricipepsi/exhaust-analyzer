# REVIEW T-AUD-379 — Windows Cowork, 2026-12-10 (inline, loop tool + register)

**Verdict: ACCEPT (score 2).** Operator question: were the databases in
`D:/4DLab/library/extracted-diagnostics/skipped-files/` scanned? No: `build_register.py` read only .md/.txt/.pdf/.html.
Change (loop repo commit 8afede9, `external_research/local_lit/build_register.py`):
- Reads `.db` (SQLite opened `mode=ro`, every text cell, one row per line) and `.maff` (zip of a saved web page; HTML
  text) into the text cache `recheck/scratch/locallit/text/<sha8>.txt`.
- Stable ids (design defect found while measuring): a plain rebuild renumbered 380 of 848 rows (ids are walk-order) while
  the sweep outputs cite ids, and it would also have dropped Cowork's reclass rulings. Now a document already in
  `LOCAL_SOURCES.csv` (same sha8) keeps its id, path, class and origin; new documents get the next free id; a missing one
  keeps its row with copies 0.
Facts: rebuild on the pre-379 CSV: 848 old ids, 0 changed (sha8, class, path, origin compared); 64 new (59 PDFs added
since T-AUD-286, 4 .db, 1 .maff). Rulings: L0849 `D:/4DLab/library/automotive.db` (same file as the skipped-files copy;
index of 55 agent-memory notes plus unsourced DTC/PID/emissions tables) -> own; L0853 `ARCHIVE/legacy_v2/06_reference/
vref.db` (6923 project-derived vehicle reference rows) -> own; L0852 engine-codes.com P0101 page (.maff) -> outside;
baza.db, baza2.db empty. Of the 59 new PDFs only `faults/a1716fa240894cbe.pdf` is a scan (already in the OCR queue).
ruff: one pre-existing E401 (line 10 multi-import), not from this change.
