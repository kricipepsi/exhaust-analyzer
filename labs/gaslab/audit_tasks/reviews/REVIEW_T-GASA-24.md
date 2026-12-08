# REVIEW T-GASA-24 — paper-check verdicts into the wikiaudit register (inline, Cowork, tier 1)

**Verdict: ACCEPT 2026-12-08.** Operator 2026-12-08: "proceed as you propose" (write the paper-check statuses,
cite papers by DOI or title, no full text in the repo). Branch `audit-T-GASA-24` stacks on `fix/T-GASA-23`.

## Change
- `wikiaudit/verdicts.csv`: + 34 rows (10 CONFIRMED, 24 PARTLY, 0 CONTRADICTED). Scope `scope/T-GASA-24.txt`.
- `wikiaudit/sources.csv`: + S044 Chan 1997 (OSTI ETDEWEB 646198, catalytic converter test system), S045 Prikhodko
  (OSTI 1248774, lean gasoline TWC/SCR), S046 Damyanov 2026 (Energies 19, 1137), S047 Stephens 1996 (JAWMA 46:148).
- `wikiaudit/sources/S044-S047.md`: excerpts holding only the quoted lines (pdftotext line numbers) plus the link.
  Lost alternative: full text as for S001-S043 (web pages); these are copyrighted papers in a public repo.

## Evidence and rulings
Haiku evidence slices S06-S19 (`C:/4DApp/recheck/scratch/paperwiki/evidence_S*.tsv`), every quote checked verbatim
by `check_quotes.py`. Cowork re-derived every row before writing; full record in
`C:/4DApp/external_research/papers/PAPER_WIKI_CHECK_20261208.md`.
- Haiku CONTRADICTED W1103-W1105 → PARTLY: S044 Table A-2 holds "typical values ... guidelines"; one typical point
  does not exclude another.
- Upgraded to CONFIRMED: W1097, W1098, W1100-W1102 (Table A-2 before catalyst equals wiki 11:66), W0187, W0199
  (Table A-4 end values match).
- W0209 corrected: Haiku quoted the CO cell (0.5-1.5 %) as O2; O2 is 0-2.0 %.
- Not written (stay open): illustrative payload examples (W0045-W0051, W1365-W1370), and rows whose paper condition
  is another situation (W0142, W0143, W1088, W0243, W0293, W0081, W0183, W0867, W0868); all 16 rows from Kowalski &
  Mlynarczyk 2025 (petrol, diesel and LPG cars mixed in split tables; petrol-only scope).
- Ethanol, natural-gas and LPG papers are outside the evidence set (operator 2026-12-08).

## Checks
- `check_verdicts.py --scope scope/T-GASA-24.txt`: 19 errors, all "verdict CK/RK…: not a claim in any register"
  (code-register claims whose registers are not on this branch). The same 19 appear on the base with these rows
  stashed. No error names a T-GASA-24 claim or S044-S047. Owed: none in this row.
- No test reads `verdicts.csv` or `sources.csv` (grep).
