# Review T-GASA-30..42 (13 research-prompt rows, docs) — ACCEPT 2026-12-09

Rows: one research prompt per DIAGNOSTIC_THRESHOLD slice of T-GASA-29 (`wikiaudit/research_prompts/RESEARCH_<ID>.md`).
Implementer: Hydrogen lane, gemini-4-hydrogen-medium, 2026-12-08 23:51 to 2026-12-09 00:16 CET, about 1 min agy time
each; every run exit 0, lane check PASS.

## Facts (Cowork)
- Name-status of every run: exactly the three Files to touch (`RESEARCH_<ID>.md`, `progress_notes/<ID>.md`,
  `results/RESULT_<ID>.md`).
- `build_prompt.py check <ID>` (step 1) in each worktree prints `OK <ID>: <n> claims, <q> questions`:
  30-33 24/6; 34 20/6; 35-37 17/6; 38 22/6; 39 21/7; 40-42 24/7. Header and table equal the build output (R1).
- R3: every question line was scanned for digits other than claim ids. The only numbers are conditions and units
  (2500 rpm, CO2, O2, 1990-2010, % vol); no question states an expected value or an estimate.
- R5: petrol only; no diesel, alcohol-fuel or gas-fuel question seen.

## Second review
Docs rows: no second model (CLAUDE.md step 6).

Branches: stacked `audit-T-GASA-30` (from `audit-T-GASA-29`) -> `audit-T-GASA-31` -> ... -> `audit-T-GASA-42`, so the
13 adjacent ledger edits merge without conflict; merge the tip `audit-T-GASA-42`.
The operator runs the prompts (Perplexity or Gemini); answers go to `external_research/answers/`.
