# Review T-AUD-268..278 (11 code research-prompt rows, docs) — ACCEPT 2026-12-09

Rows: one research prompt per code slice of T-AUD-267 (`labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_<ID>.md`).
Implementer: Hydrogen lane, gemini-4-hydrogen-medium, 2026-12-09 01:00 to 01:19 CET (run clock); every run exit 0, check PASS.

## Facts (Cowork)
- Name-status of every run: exactly the three Files to touch (prompt, `apps/wired/audit_tasks/progress_notes/<ID>.md`,
  `apps/wired/audit_tasks/results/RESULT_<ID>.md`).
- `build_prompt.py check <ID>` in each worktree prints OK: 268 15/6; 269 18/8; 270 17/8; 271 21/6; 272 21/6; 273 21/5;
  274 18/5; 275 16/4; 276 15/3; 277 10/8; 278 19/5 (claims/questions).
- R3: questions scanned for a number before a unit and comparison words before a number: 9 hits in 268, 269, 271, all
  conditions (2500 rpm, idle, the lambda <= 1.000 / > 1.000 split of the claims); no expected value stated.

## Not accepted here
T-AUD-279..284: agy stopped before any edit with `PERMISSION_DENIED (code 403): Verify your account to continue`
(a Google sign-in). Closed without acceptance; they stay pending and ready. Operator act: sign agy in again.

## Second review
Docs rows: no second model (CLAUDE.md step 6). Branches stacked `audit-T-AUD-268` (from `audit-T-AUD-267`) -> ... ->
`audit-T-AUD-278`; merge the tip.
