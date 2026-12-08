# Review T-GASA-26 + T-GASA-27 (inline, Cowork + Haiku evidence) — ACCEPT 2026-12-09

## T-GASA-26: S01-S03 evidence re-run
- 81 claims of pilot slices S01-S03, minus 6 roots that already hold T-GASA-25 verdicts: 75 claims in 9 slices
  (`recheck/scratch/paperwiki/claims_R01..R09.csv`), one Haiku evidence-verifier each (48-84k tokens, all under
  the 100k cap), against `papers.txt` (56 papers; the record at PAPER_WIKI_CHECK line 153 names 56, not 38).
- Haiku: SUPPORTED 9, PARTLY 18, CONTRADICTED 1, NOT_IN_PAPERS 47. `check_quotes.py`: 28/28 OK.
- Cowork re-derived every non-empty row; copies inherit their root's verdict. Final, per root
  (`recheck/scratch/paperwiki/final_S01_S03.tsv`): CONFIRMED 6 (W0075, W0079, W0080, W0195, W0850, W0851);
  PARTLY 4 (W0078, W0083, W0162: paper 14.7 vs wiki 14.71; W0194: ideal 13-15 % is not a ceiling);
  HOLD 4; no verdict 2.
- HOLD: W0076/W0077 (register still ~2500 °F / ~1370 °C, wiki now ~1800 K after T-GASA-22; the paper's
  "typically above 1800 K" supports the current wiki; after T-GASA-56); W0090 (Bell 2006 thesis has no URL on
  record); W0204 (only source a syngas-generator paper: outside the petrol-only check set, removed from papers.txt).
- No verdict: W0172 (3.4 µm is about 2940 cm-1, not "above 3000 cm-1"); W1128 (Haiku CONTRADICTED void: the
  quantity is now the optimum temperature, T-GASA-25).
- The one CONTRADICTED (W1128) is ruled void, so no CONTRADICTED remains.

## T-GASA-27: register write
- Writer `C:/4DApp/recheck/scratch/paperwiki/write_t_gasa_27.py` (appends raw lines; no earlier row rewritten).
  +10 verdicts; sources S050 (Hallgren 2005, MIT thesis) and S051 (Louarn 2023, Catalysts) new, excerpts only;
  S044, S048, S049 gain lines.
- `python -I -X utf8 check_verdicts.py --scope scope/T-GASA-27.txt`: only the 19 known base errors.

Score 1/5 (tier 1). Reviewer: Cowork (docs/register rows: no second model).
