# Review T-AUD-288 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: registered in handoff 20261209_1048 as "rule the class of the D:/4DLab outside documents". Split strictly
(operator 2026-12-05): this row is the frame tool and the slice table; the rulings are T-AUD-289..292 (27/27/27/26
documents, ordered by local-sweep citations, most cited first).

## Facts (measured 2026-12-09, app clone, branch audit-T-AUD-288, commit 1bb873d7)
- `labs/gaslab/audit_tasks/wikiaudit/source_tiers/slices.csv`: 107 documents (LOCAL_SOURCES.csv class `outside`,
  path under D:/4DLab/), `tiers.py slices` printed `wrote slices.csv: 107 documents, 4 slices of at most 27`.
  First rows: L0156 (163 citations), L0150 (132), L0125 (119).
- `tiers.py build|check T-AUD-<n>`: bare frame -> FAIL lines, exit 1; frame filled with a real first line of each
  document -> `OK T-AUD-289: 27 documents, ...`, exit 0, and the same for 290, 291, 292 (all 107 documents read; every
  sha8 matches); one wrong quote -> `FAIL L0158: evidence not found verbatim in the document`, exit 1. Sample files
  removed after. ruff clean.
- Tiers per `C:/4DApp/external_research/HARMONIZATION_PLAN_20261209.md` "Source tiers": A regulation/standard/OEM,
  B peer-reviewed/textbook, C named trade or analyser-maker source, D no publisher and no URL, X own/AI-style.

## Rulings and the tradeoff that lost
- Rulings live in the app clone next to wikiaudit `sources.csv`, keyed by local_id + sha8. Lost: a `tier` column in
  `C:/4DApp/external_research/local_lit/LOCAL_SOURCES.csv` (a lane run writes in one repo only; phase 1 merges the
  registers anyway).
- Citation counts count evidence lines `- L#### |` in the sweep unit files. Lost: unweighted order.

Score 1/5. Reviewer: Cowork (tool + data row; checked by the simulation above).
