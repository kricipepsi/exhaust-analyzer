# T-AUD-999 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-999 (F-D2-17), split strictly: 999 IDs, T-AUD-1028 the 21 BDD gaps. Tier 1, lane
gemini-4-neon-medium. Docs row: no second review. Survey: `recheck/scratch/preauth_20261219/survey_ui_docs.md` §2.

### Verified context ###
1. Probe on HEAD 841ee862: `PRD requirement IDs found in labs/comlab/docs/COMLab_PRD.md: 0 []`,
   `RESULT: units=103 keyed=75 no_design_home=3 no_bdd=21 unkeyed=28` (ledger said 101/73: the PRD grew since).
2. `ID_RE` (d2_prd_trace.py:34) matches `PRD-\d+`; `toks()` keys only on backticked spans, ERR codes and numbers with
   units, so a plain `PRD-001` adds an ID and no key. A number like `001` has no unit, so no key.
3. `units()` (d2_prd_trace.py:39-51): table rows and list items in sections whose heading starts with a digit,
   outside SKIP_SECTIONS; header rows `| Gate |`, `| Code |`, `| Persona` skipped.

### Rulings and the tradeoff that lost ###
- Plain `PRD-NNN` in document order. Lost: an ID column in every table (rewrites every table header; more diff).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base lines (fact 1); after-count DEFERRED (>= 103) |
| step 2 | DEFERRED | `0` duplicates |
| step 3 | DEFERRED | empty after the commits |

### Exclusivity ###
COMLab_PRD.md only. Before T-AUD-1028.

### Progress hook ###
T-AUD-999: COMLab PRD units carry PRD-NNN IDs; trace counts unchanged.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
