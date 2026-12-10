# REVIEW T-AUD-460 (wiki-only slice D16, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-460 D16_wiki_only.csv`: `OK T-AUD-460: 25 facts, CONFIRMED=3 PARTLY=6 CONTRADICTED=0
  DESIGN_PARAMETER=0 OPEN=16, questions=6`, exit 0 (Cowork re-run). Commits 4da6b485, 9ed5a880: own files only.
- W0222 CONFIRMED (NOx ~0 ppm at idle): L0206 lines 168-170 (`text/b25d8bf0.txt`) "At idle NOx is / typically
  close to 0 ppm"; L0206 is an OCR'd scanned reference sheet with no 4D rule text (Cowork read the lines; the
  L0128 circularity warning does not apply).
- W0229 (HC 0-35 ppm) and W0243 (lambda 0.995-1.005) CONFIRMED on the L0929 table, same condition. Accepted.
- PARTLY rows name a direction-only or other-condition match (L0543 propanol-blend dyno, L0526 lambda 1.10 lean
  mix, L0517 thermal NO "above 1800 K").

## Applied
- `recheck/scratch/accept_dslice.sh 460 D16`: RULINGS.csv, prompt RESEARCH_T-AUD-460 (6 questions, 16 facts),
  facts build + check, answer row T-AUD-490.
