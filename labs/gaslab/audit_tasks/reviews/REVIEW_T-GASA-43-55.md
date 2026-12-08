# Review T-GASA-43..55 (13 research-prompt rows, docs) — ACCEPT 2026-12-09

Rows: one research prompt per DIAGNOSTIC_THRESHOLD slice of T-GASA-29 (`wikiaudit/research_prompts/RESEARCH_<ID>.md`).
Implementer: Hydrogen lane, gemini-4-hydrogen-medium, 2026-12-09 T00:2 to T00:4 CET (run clock), about 1 min agy time
each; every run exit 0, lane check PASS.

## Facts (Cowork)
- Name-status of every run: exactly the three Files to touch (`RESEARCH_<ID>.md`, `progress_notes/<ID>.md`,
  `results/RESULT_<ID>.md`).
- `build_prompt.py check <ID>` (step 1) in each worktree prints `OK <ID>: <n> claims, <q> questions`:
  43-44 22/6; 45 22/5; 46 21/6; 47-48 25/7; 49 24/7; 50 17/7; 51 16/8; 52 16/7; 53 15/6; 54 18/7; 55 17/6. Header and table equal the build output (R1).
- R3: every question line was scanned for a number before a unit and for comparison words before a number; no hit except conditions
  (2500 rpm, CO2, O2, 1990-2010, % vol); no question states an expected value or an estimate.
- R5: petrol only; no diesel, alcohol-fuel or gas-fuel question seen.

## Second review
Docs rows: no second model (CLAUDE.md step 6).

Branches: stacked `audit-T-GASA-43` (authoring commit on `audit-T-GASA-42`) -> `audit-T-GASA-44` -> ... -> `audit-T-GASA-55`, so the
13 adjacent ledger edits merge without conflict; merge the tip `audit-T-GASA-55` (it holds 29, 30-42 and 43-55).
The operator runs the prompts (Perplexity or Gemini); answers go to `external_research/answers/`.
