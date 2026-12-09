# Review T-AUD-287 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: pilot of the local literature pass (operator 2026-12-09: local literature first; only leftovers go to external
prompts) on the five uncovered wiki roots W0064, W0066, W0085, W0090, W0334.

## Facts (measured 2026-12-09 on `audit-T-AUD-287`)
- Evidence: evidence-verifier on Haiku (medium), corpus = the 460 `outside` documents of LOCAL_SOURCES.csv.
  58 197 tokens, 17 tool calls, 1.7 min for 5 claims. File: `C:/4DApp/recheck/scratch/locallit/pilot_T-AUD-285.md`.
  Cowork re-read every quote used below in the extracted text.
- Rulings: W0064 CONFIRMED (S052, AVL 444N table: "NOX 0 to 5000 ppm"); W0090 CONFIRMED (S053, Bell 2006 citing
  Heywood "1.87 typical, 1.8 - 2.0 range"; Bosch 1.95; Bell takes 1.9). W0066, W0085, W0334: nothing local; they stay
  in RESEARCH_T-AUD-285.md, rebuilt with only these 3 claims (`build_prompt.py check`: OK, 3 claims, 3 questions).
- `check_verdicts.py`: a source url may be `local:L####` (a document of the local register with no URL; Bell has
  none). Before the change: `ERROR source S053: url 'local:L0567'` (20 errors); after: 19 errors (the known base
  set); negative control `local:x0567` is still an error. ruff: clean. No test covers check_verdicts.py.
- Sources S052 (DOI 10.1080/01430750.2019.1694987) and S053 (local:L0567) with excerpts of the quoted lines only.

## Sizing for the sweep
About 12k Haiku tokens per claim; the Haiku cap is 100k per session, so a slice holds at most 6 claims.

Score 1/5. Reviewer: Cowork (no second model: data row; the check_verdicts change is one condition with a
negative control).
