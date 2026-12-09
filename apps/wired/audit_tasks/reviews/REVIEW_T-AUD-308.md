# Review T-AUD-308 (Cowork; tier 2 data row, Hydrogen medium on the lane) — ACCEPT 2026-12-09

## Facts (before the self-report)
- Lane exit 0, check PASS, run 17:50-17:51 (1.5 min). Diff vs ba04da0f: A progress note, A RESULT, M source_map.csv;
  no D or R line. Promoted into `audit-T-AUD-308`.
- Re-run in the clone: `ruling.py mapcheck 1 18` -> `OK source_map rows 1-18: ACADEMIC=3 SECONDARY=6 TRADE=9`
  (frame columns unchanged, rows 1-18 filled).
- Sample against the documents: L0526 = Chan, A. K. "Evaluation and Development of Measurement Components for a
  Catalytic Converter Test System" (title page of the extracted text) -> ACADEMIC, right; L0519 = Kyando PhD thesis,
  Nelson Mandela African Institution of Science and Technology -> ACADEMIC, right; L0147 = MOTOR magazine article
  ("Garbage in, garbage out") -> TRADE, right (R4: trade magazine). Crypton pages (L0121-L0134) -> TRADE (analyser
  maker), right; web articles (L0023-L0053) -> SECONDARY, right.

## Ruling
Each kind follows R4. Note for the merge: L0526 and L0715 are not regulator documents, so their legal idle limits
used as bands stay PARTLY at most for a LEGAL_LIMIT claim (check_verdicts enforces it).

Score 2/5. Data row: no second review (CLAUDE.md step 6, code rows only).
