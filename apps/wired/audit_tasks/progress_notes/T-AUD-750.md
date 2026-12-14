# T-AUD-750 progress note — GASLab literal citations (F-D1-18, GASLab rows)

## Baseline (First action, 2026-12-14T00:11:36Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `80cd2b40`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (base): `rest by file: {... 'labs/gaslab/gaslab/contracts.py': 11, 'labs/gaslab/gaslab/process.py': 4, 'labs/gaslab/gaslab/rule_engine.py': 1, ...}` (16 GASLab rows).
- Step 2 (base, `HEAD~2` = two commits of earlier rows): only `comment-check-done`.

The 16 rows (from `uncited_literals()` of `audit/scratch/D1/wiki_citations.py`):

| file:line | literal(s) | wiki home |
|---|---|---|
| contracts.py:23 OCV | 0.0175 | `02_combustion_foundations.md §2.3` (`Ocv = 0.0175`, Directive 98/69/EC) |
| contracts.py:25 HC_FACTOR | 0.0006 | `02_combustion_foundations.md §2.3` (`K1 = HC_FACTOR = 0.0006`, OIML R 99) |
| contracts.py:189,192,195,198,201 high_idle_hc/co/co2/o2/nox | 20 000, 15, 22, 22, 5 000 | `01_role_boundaries_dna_ingestion.md §1.5` (analyser envelope HC 0–20 000 ppm, CO 0–15 %, CO₂ 0–22 %, O₂ 0–22 %, NOₓ 0–5 000 ppm) |
| contracts.py:185 lambda_measured | 0.5, 2.0 | none → R2 row |
| contracts.py:204 high_idle_lambda | 0.5, 2.5 | none → R2 row |
| process.py:50, :66 λ clamp | 0.5, 2.5 (×2) | none → R2 row |
| rule_engine.py:208 O₂ max | 3.5 | none (the §7.15 box says O₂ ≤ 2.0; 3.5 is a design value from T-AUD-549) → R2 row |

Settled by: `grep -nE "0\.0175|0\.0006|20[ ,_]?000|5[ ,_]?000|..." labs/gaslab/wiki/*.md` and
`grep -nE "(λ|lambda)[^|]{0,40}(0\.5|2\.0|2\.5)|0\.5 ?[–-] ?2\.[05]|clamp|3\.42|wideband" labs/gaslab/wiki/*.md`
(no λ-bound or O₂ 3.5 hit).

## Readiness challenge

(a) Starting state matches: clean tree, named branch, BASE `80cd2b40`, 16 GASLab rows in Step 1.
(b) The "test" is the F-D1-18 probe: it fails for the intended reason, the 16 literals have no `wiki` text on their statement or the comment block above it.
(c) Expected after-state derived from the probe's `cited()` rule: a `wiki` token on each statement span removes all 16 rows, so Step 1 shows no `labs/gaslab/` key; the rest (comlab 1/41/1, vinlab 3/8/5) stays.
(d) No contradiction: R1-R5 are consistent; the λ bounds and O₂ 3.5 take the R2 path.
(e) Teach-back: each of the 16 GASLab literals gets a `# wiki: <File>.md §N` comment that names a GASLab wiki section stating the value, with five design values recorded in a new numbered section of `04_inter_gas_grammar_validity_gates.md`. The decisive checks are Step 1 (no `labs/gaslab/` key) and Step 2 (no non-comment change).

## Assumptions worked past

- The R2 section must be numbered to be citable as `§N` (the grammar's `HEAD_RE` reads the first heading token as the section number). I create `### 4.15 Design parameters (no primary source)` after §4.14, before `## Graph relations`, with no `{#ANCHOR}` (adding one would declare a new entity).
- All citations are written as trailing comments on the existing comment-bearing line (or the literal's own line) so no line number moves; the `file:line` values in the R2 table stay true. On lines with an earlier comment, the citation leads and the old text follows as the grammar's `— NOTE`.
- rule_engine.py: the task allows "comment at line 208 only", so the citation is a trailing comment on line 208; line 207 is not touched.
- Parallel rows on the same branch: T-AUD-751 (vinlab) committed `2b373f73` between `BASE` `80cd2b40` and this row's
  commit 1 `8f3b0bc8`; T-AUD-708 has uncommitted dtclab edits in the tree. Step 2 defines `BASE` as "the parent of
  this row's two commits", which is now `2b373f73`, not `80cd2b40`. I use `2b373f73` for criterion 3 and Step 2;
  `git diff 80cd2b40 HEAD --stat -- labs/gaslab` and `git show --stat 8f3b0bc8` give the same four paths. I staged
  by explicit path only and did not touch the vinlab or dtclab files.
- Suite count is `319 passed, 1 skipped, 4 deselected`, not the base `314`: `tests/unit/test_t_aud_740_mutants.py`
  (commit `7fc635dc`, T-AUD-740, already in `BASE`) collects 5 tests; 314 + 5 = 319. This row changes no test file.

## Edits (commit 1, `8f3b0bc8`)

- `contracts.py:23` OCV, `:25` HC_FACTOR → `# wiki: 02_combustion_foundations.md §2.3 — <old comment>` (R4: §2.3 states `Ocv = 0.0175` and `K1 = HC_FACTOR = 0.0006` with Directive 98/69/EC and OIML R 99; no wiki edit needed).
- `contracts.py:190,193,196,199,202` (closing `)` lines of high_idle_hc/co/co2/o2/nox) → `# wiki: 01_role_boundaries_dna_ingestion.md §1.5 — <old comment>`.
- `contracts.py:186` (lambda_measured) and `:205` (high_idle_lambda) → `# wiki: 04_inter_gas_grammar_validity_gates.md §4.15 — <old comment>`.
- `process.py:50`, `:66`, `rule_engine.py:208` → trailing `# wiki: 04_inter_gas_grammar_validity_gates.md §4.15`.
- `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md`: new `### 4.15 Design parameters (no primary source)` with 5 rows (R2 columns).

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| Pre | preconditions loop | `checked`, no `MISSING` |
| 1 | F-D1-18 probe | `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}`: no `labs/gaslab/` key (base: gaslab 11/4/1) |
| 2 | comment-only check vs `80cd2b40` (tree) and vs `80cd2b40..HEAD` | only `comment-check-done` both times; re-run as written after commit 2 (in RESULT) |
| 3 | `cd labs/gaslab && pytest -p no:cacheprovider -q` | `319 passed, 1 skipped, 4 deselected in 12.27s`; no failed, no error |
| 4 | `git status --porcelain` | none of this row's code or wiki files; parallel-row lines only (dtclab, T-AUD-708/751 notes) |
| cited sections resolve | `sections()` of `wiki_citations.py` on 01 §1.5, 02 §2.3, 04 §4.15 | all three `FOUND` |
| gate 1-2 | `py_compile`, `ruff check`, `ruff check --select S`, pyright 1.1.410 on the 3 .py files | compile-ok; All checks passed (×2); `0 errors, 0 warnings, 0 informations` |

## CODE REVIEW

- Every changed `.py` line differs only after its `#` (Step 2). No value, no statement, no line number changed.
- Each citation names a file and section that states the value on that line: 02 §2.3 (0.0175, 0.0006), 01 §1.5
  (20 000, 15, 22, 22, 5 000 analyser envelope), 04 §4.15 (0.5 – 2.0, 0.5 – 2.5 ×3, 3.5). No bare `§N` was written.
- The R2 table's `file:line` values match the tree after the edits (no line moved).
- `10_limited_scope_confidence.md` not touched. No probe or `audit/scratch` file touched.
- Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (single session, plan NONE) | 2026-12-14T00:11:36Z | 2026-12-14T00:15:35Z | 3 | ABSENT (no context meter in this session) |
| finish (commits 2-3, post-commit verification) | 2026-12-14T00:15:35Z | 2026-12-14T00:16:14Z | 0 (under 1) | ABSENT |

T-AUD-708 (`d597958b`) and T-AUD-751 (`165f1606`) also committed between this row's commits; Step 2 and the
stat were run per own commit (RESULT `## Finish line`).
