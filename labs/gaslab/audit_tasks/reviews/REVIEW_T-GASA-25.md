# Review T-GASA-25 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-08

Row: write the S04/S05 paper-check statuses ruled in `C:/4DApp/external_research/papers/PAPER_WIKI_CHECK_20261208.md`
("Row 3 done") into the wikiaudit register, and fix W1128's quantity.

## What changed from the registered spec
- The 11 ruled ids (W1240, W1241, W1247, W1248, W1257, W1259, W1260, W1261, W1266, W1332, W1333) are copies
  (`same_as`). `check_verdicts.py` refuses a verdict on a copy, so the verdicts go to the 6 roots, and the copies
  inherit them: W0084 CONFIRMED, W0086 PARTLY, W0087 CONFIRMED, W0089 CONFIRMED, W0108 PARTLY, W0110 PARTLY.
- Eq. 4.50 of Jakobsson 2007 is one token per pdftotext line, so `sources/S049.md` holds the equation as one
  joined line (with its line range). The quotes are runs of that line.

## Facts
- Writer: `C:/4DApp/recheck/scratch/paperwiki/write_t_gasa_25.py`. Sources: S044 + line 473; S048 (Kritsanaviparkporn
  2021, doi 10.3390/chemistry3020044); S049 (Jakobsson 2007, DiVA). Excerpts only (no full text).
- `python -I -X utf8 check_verdicts.py --scope scope/T-GASA-25.txt`: `VERDICTS FAIL 19 error(s)`, all 19
  "not a claim in any register" (known base errors). No other error.
- `check_claims.py --scope all`: `CLAIMS FAIL 3 error(s)`: drift C0116, C0237, C0394. They come from the T-GASA-22/23
  wiki edits (wiki files and candidates.csv unchanged by this row). Registered as T-GASA-56.
- W1128: quantity `catalyst light-off temperature` -> `catalyst optimum operating temperature`; the wiki line gives
  light-off as 250-300 °C and ~400 °C as the optimum.
- Re-derivation: each root's wiki text (`wiki/02_combustion_foundations.md:67-77, 111-114`) read against the
  quoted paper lines. W0108: φ (fuel/air) 0.995-1.008 is λ about 0.992-1.005, > 80 % (not > 99 %): PARTLY.
  W0110: the paper's 0.99-1.01 is the closed-loop window, not a light-off window: PARTLY, not CONTRADICTED.

Score 1/5 (tier 1). Reviewer: Cowork (same session as the writer; a docs/register row gets no second model).
