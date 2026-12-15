# REVIEW T-AUD-473 (wiki-only slice D29, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-473 D29_wiki_only.csv`: `OK T-AUD-473: 11 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=1
  DESIGN_PARAMETER=0 OPEN=5, questions=2`, exit 0 (Cowork re-run). Commits 339eece5, 23c2687b, bbd86e7f: own files.
- **W1671 CONTRADICTED, accepted; DISPUTE raised to the operator in chat.** The value is live in code data:
  `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:536` EGR_DILUTION_MISFIRE signature `co: { min: 1.5, max: 15.0 }`.
  L0157 (tier C) "High HC, low CO, and high O2 at same time indicates a misfire due to lean or EGR diluted mixture".
  The same signature sets `lambda: 0.97-1.03` (line 540); CO >= 1.5 % with lambda ~1 is chemically inconsistent
  (Cowork knowledge). No numeric source: fix row **T-AUD-506** (research the low-CO band, then fix ontology + wiki
  06b + tests). Precedent: direction-only CONTRADICTED on tier A-C accepted in T-AUD-463.
- W1694/W1695 (LEGAL_LIMIT) PARTLY on tier B L0526 (Sweden, other jurisdiction). Accepted.

## Applied
- `recheck/scratch/accept_dslice.sh 473 D29`: RULINGS.csv, prompt RESEARCH_T-AUD-473 (2 questions, 5 facts),
  facts build + check, answer row T-AUD-505.
