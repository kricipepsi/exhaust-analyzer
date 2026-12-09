# Review T-AUD-286 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: operator 2026-12-09: "only what will be still left disputed, unknown, ambiguous goes into external research
prompts"; the local literature on D:/4DLab comes first. This row is the register of that literature.

## Facts (measured 2026-12-09)
- Deliverable (loop repo C:/4DApp, commit 529fd04): `external_research/local_lit/LOCAL_SOURCES.csv` (local_id, path,
  sha8, class, origin, chars, copies), built by `build_register.py` (read-only on D:/4DLab and
  `external_research/papers/pdf`; PDF text via pdftotext into the git-ignored `recheck/scratch/locallit/text/`).
  Two runs gave byte-identical output.
- 848 unique documents (SHA-1): outside 460 (32.5 M chars; 339 are the cited papers of the paper chain), own 369
  (4.5 M; circular, never evidence), ai_report 14 (pointers only), empty 5.
- The class is a first guess (path, front matter `source:`, markers); 18 path overrides. Cowork rules the class of
  each document a verdict cites.
- Bell 2006 (D.Eng, Stellenbosch) is local: `external_research/papers/pdf/manual/academia_similar/
  Impact_of_Re__The_effect_of_fuel_formulation_on_the_ex.pdf`. It lists H:C ratios from the literature (Heywood 1.87
  typical, 1.8-2.0; Ferguson 1.6-2.1; Bosch 1.95). W0090 no longer waits on a URL; it goes into the local pass.

Score 1/5. Reviewer: Cowork (docs/data row; no second model).
