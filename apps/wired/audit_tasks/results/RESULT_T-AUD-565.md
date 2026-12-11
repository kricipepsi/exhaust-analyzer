# RESULT T-AUD-565 — word-for-word quote check of the CONTRADICTED rulings (Cowork inline, tier 1)

Verdict: PASS. Every quote behind a CONTRADICTED ruling of answers 01, 03 and 11 is present in its answer file.

- Script: `C:/4DApp/recheck/scratch/T-AUD-565/qcheck.py` (normalises quotes, dashes, Markdown emphasis and white space;
  exact substring match). Output: `recheck/scratch/T-AUD-565/qcheck.out`.
- Rulings checked: 36 anchor rows (answer 01: 15, T-AUD-539; answer 03: 6, T-AUD-544; answer 11: 15, T-AUD-531).
  The handoff's "19" counts rulings; the CSVs hold 36 anchor rows. All 36 rows: FOUND. Shortest quote 26 characters.
- Scope: the quote is in the answer as written. This does not re-check the answer against its primary source.
- Effect: no ruling reopens; fix rows 533, 534, 541, 543, 545, 554, 557-560 keep their order.
