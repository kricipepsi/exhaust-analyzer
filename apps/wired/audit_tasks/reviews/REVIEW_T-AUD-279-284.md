# Review T-AUD-279..284 (6 code research-prompt rows, docs)

Rows: one research prompt per code slice of T-AUD-267 (`labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_<ID>.md`).
Implementer: Hydrogen lane, gemini-4-hydrogen-medium, 2026-12-09 (after the operator signed agy in again).
Checks per row: name-status = the three Files to touch; `build_prompt.py check <ID>` OK; the Topic questions scanned
for a stated expected value. Docs rows: no second model (CLAUDE.md step 6). Branches stacked `audit-T-AUD-279`
(from `audit-T-AUD-278`) -> ... ; merge the tip.

## T-AUD-279 — ACCEPT 2026-12-09, score 2
- Run 07:25:28-07:26:31 CET, exit 0. Name-status: 3 A lines, no D or R. Promoted 10465007b586..56969cc49db3.
- `build_prompt.py check T-AUD-279`: OK, 13 claims, 5 questions. The questions ask for the constants and name every
  claim ID; none states a value.

## T-AUD-280 — ACCEPT 2026-12-09, score 2
- Run 07:28:34-07:29:34 CET, exit 0. Name-status: 3 A lines, no D or R.
- `build_prompt.py check T-AUD-280`: OK, 25 claims, 8 questions. The questions ask for the bounds and name every
  claim ID; none states a value.

## T-AUD-281 — ACCEPT 2026-12-09, score 2
- Run 07:31:37-07:32:38 CET, exit 0. Name-status: 3 A lines, no D or R.
- `build_prompt.py check T-AUD-281`: OK, 16 claims, 6 questions. Only conditions stated (key-on with zero engine
  speed, model years 1990-2010); no expected value.

## T-AUD-282 — ACCEPT 2026-12-09, score 2
- Run 07:33:41-07:34:44 CET, exit 0. Name-status: 3 A lines, no D or R.
- `build_prompt.py check T-AUD-282`: OK, 22 claims, 8 questions. Only conditions stated (idle, 2500 rpm, KOEO); no
  expected value.

## T-AUD-283 — ACCEPT 2026-12-09, score 2
- Run 07:35:47-07:36:45 CET, exit 0. Name-status: 3 A lines, no D or R.
- `build_prompt.py check T-AUD-283`: OK, 21 claims, 7 questions. No expected value stated. Petrol scope kept: the
  propane question is the diagnostic enrichment test, not a fuel; GDI is petrol.

## T-AUD-284 — ACCEPT 2026-12-09, score 2
- Run 07:37:48-07:39:00 CET, exit 0. Name-status: 3 A lines, no D or R.
- `build_prompt.py check T-AUD-284`: OK, 25 claims, 6 questions. The questions ask for analyser, sensor and J1979
  ranges; none states a value.
