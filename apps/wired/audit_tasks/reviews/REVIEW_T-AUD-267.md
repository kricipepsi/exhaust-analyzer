# Review T-AUD-267 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: the T-AUD-22 remainder. Code-literal claims whose root is code-only (no wiki counterpart) had no research path.

## Facts (measured 2026-12-09 on `audit-T-AUD-267`, cut from `audit-T-GASA-56`)
- Domain code claims (classes other than NON_DOMAIN and INTERNAL_PARAMETER) by root: gaslab 26 verified, 116 in a
  T-GASA prompt, 7 wiki root not sliced, 15 code-only; comlab 240 verified, 7 in a prompt, 2 wiki root, 164 code-only;
  rest 52 verified, 1 wiki root, 208 code-only (claims; 134 distinct roots). VINLab not counted (VIN work low priority).
  313 code-only roots in all.
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/build_prompt.py`: reads `claims.csv` and the code registers
  `apps/wired/audit_tasks/codeaudit/claims_{gaslab,comlab,rest}.csv`; a code claim's empty suspect reads "not checked
  yet: code literal with no primary source (T-AUD-22)" plus what the code cites; row ids `T-GASA-N` or `T-AUD-N`.
- Regression: `check T-GASA-30` .. `T-GASA-55`: 26 x `OK` (byte-identical table for wiki claims). ruff: clean.
  `check T-FOO-1` prints the usage text.
- `slices.csv` +313 rows, 17 slices T-AUD-268..284 (10-25 claims, grouped by register, class and file); each root once
  (asserted when written).
- Rehearsal: bare T-AUD-268 frame exit 1; a filled sample `OK T-AUD-268: 15 claims, 3 questions`, exit 0.

Not covered: the 10 claims whose root is a wiki claim outside every slice (gaslab 7, comlab 2, rest 1) and VINLab.

Score 1/5. Reviewer: Cowork (helper written by Cowork; no second model on a docs-tool row).
