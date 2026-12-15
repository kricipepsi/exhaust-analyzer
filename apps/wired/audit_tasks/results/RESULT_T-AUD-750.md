# Result

## Status
completed

## Summary
The 16 uncited GASLab threshold literals of F-D1-18 now each carry a named `# wiki: <File>.md §N` citation of a
GASLab wiki section that states the value:
- OCV 0.0175 and HC_FACTOR 0.0006 (`contracts.py:23,25`) → `02_combustion_foundations.md §2.3` (states both values with
  Directive 98/69/EC and OIML R 99; R4 needed no wiki edit).
- high-idle HC/CO/CO₂/O₂/NOₓ upper bounds 20 000 / 15 / 22 / 22 / 5 000 (`contracts.py:189-201`) →
  `01_role_boundaries_dna_ingestion.md §1.5` (analyser measurement envelope).
- λ bounds 0.5–2.0 (`contracts.py:185`), 0.5–2.5 (`contracts.py:204`), the λ clamps 0.5/2.5 (`process.py:50,66`) and
  the wideband O₂ max 3.5 (`rule_engine.py:208`): no wiki section states them, so per R2 they are rows of a new
  `### 4.15 Design parameters (no primary source)` in `04_inter_gas_grammar_validity_gates.md`, cited as
  `04_inter_gas_grammar_validity_gates.md §4.15`.
Only comment text changed in the `.py` files; no value and no line number moved.

## Files changed
- `labs/gaslab/gaslab/contracts.py` (9 comment lines)
- `labs/gaslab/gaslab/process.py` (2 trailing comments)
- `labs/gaslab/gaslab/rule_engine.py` (trailing comment on line 208 only)
- `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md` (new §4.15, 5 rows)
- `apps/wired/audit_tasks/progress_notes/T-AUD-750.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-750.md` (CREATE)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → clean,
  `audit-T-AUD-fixes-20261211`, `80cd2b40`.
- Preconditions loop → `checked`.
- Verification steps 1-4 (as written), plus `py_compile`, `py -m ruff check`, `py -m ruff check --select S`,
  `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the three `.py` files.
- `sections()` of `audit/scratch/D1/wiki_citations.py` on each cited file/section (all `FOUND`).

## Validation evidence
- Step 1 before: `... 'labs/gaslab/gaslab/contracts.py': 11, 'labs/gaslab/gaslab/process.py': 4, 'labs/gaslab/gaslab/rule_engine.py': 1, ...`
- Step 1 after: `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}`: no `labs/gaslab/` key (the vinlab keys are gone through the parallel row T-AUD-751).
- Step 2 (vs `80cd2b40`, before commit 2): only `comment-check-done`. Run as written after commit 2: see `## Finish line`.
- Step 3: `319 passed, 1 skipped, 4 deselected in 12.27s`; no failed, no error. The task's base figure is 314 passed:
  `tests/unit/test_t_aud_740_mutants.py` (T-AUD-740, commit `7fc635dc`, already in `80cd2b40`) collects 5 tests, and
  314 + 5 = 319. This row changes no test file.
- ruff (default and `--select S`): All checks passed. pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1: no `labs/gaslab/` key; Step 2: only `comment-check-done` |
| 2 | MET | Step 3: `319 passed, 1 skipped, 4 deselected`, no failed or error |
| 3 | MET | Per own commit (the branch interleaves parallel rows, so no single `$BASE` holds only this row): `git diff 2b373f73 8f3b0bc8 --stat` → the 3 `.py` files and `04_inter_gas_grammar_validity_gates.md`; `git diff d597958b deca6bb3 --stat` → the note and this RESULT; commit 3 → the note and this RESULT. All in `### Files to touch ###` |

## Decisions the task did not specify
- R2 section numbering: `### 4.15 Design parameters (no primary source)`, placed after §4.14 and before
  `## Graph relations`. A section needs a number to be citable as `§N` (`HEAD_RE` in `wiki_citations.py`). I added no
  `{#ANCHOR}`, because an anchor would declare a new wiki entity.
- Citation placement: on the existing comment line of each statement (the closing `)` line of the multi-line `Field`
  calls) or as a trailing comment, so no line number moves and the §4.15 `file:line` values stay true. Where a
  comment already existed, the citation leads and the old text follows after `—` (the grammar's NOTE).
- `BASE` for criterion 3 and Step 2: parallel rows T-AUD-751 (`2b373f73`, `165f1606`) and T-AUD-708 (`d597958b`) committed
  between this row's commits, so `HEAD~2` and `80cd2b40` both span other rows' work. I ran Step 2 and the stat per own
  commit, against each commit's parent (see `## Finish line`).
- A third commit (this RESULT and the note, corrected for the interleaving) instead of `--amend`: a parallel row can
  commit on top at any time, and an amend would then rewrite its commit.

## Pre-existing changes preserved
Parallel rows on the same branch, not touched or staged: T-AUD-751 (commits `2b373f73`, `165f1606`) and T-AUD-708
(commit `d597958b`; untracked `apps/wired/audit_tasks/progress_notes/T-AUD-708.md` at the finish).

## Rollback
`git revert 8f3b0bc8 deca6bb3 <commit 3>` on `audit-T-AUD-fixes-20261211`. Both are comment and docs changes only.

## Remaining risks or uncertainties
- Wish (another row): `contracts.py:182` `lambda_chem` has the same 0.5–2.5 bounds and cites `GAS_VOCABULARY §6`; the probe
  counts it as cited (`§` on the line), but I did not check that §6 states 0.5–2.5.
- The §4.15 `file:line` column goes stale if a later edit moves those lines.
- Cowork resyncs the claim registers (`codeaudit/*.csv`, `wikiaudit/FACT*.csv`) after acceptance, as the task states.

## Finish line (after commit 2, 2026-12-14T00:16:14Z)

- `git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`
- `git -C repo log --oneline 80cd2b40..HEAD` (before commit 3):
  ```
  deca6bb3 docs(T-AUD-750): progress note and result
  d597958b docs(T-AUD-708): name DTCLab wiki sections in ranking.py/family_map.py citations; add 12.6 design-parameter table
  165f1606 docs(T-AUD-751): progress note, blocker record and result
  8f3b0bc8 docs(T-AUD-750): cite a GASLab wiki section on the 16 uncited GASLab threshold literals; five design values recorded in GASWIKI-04 §4.15 (F-D1-18)
  2b373f73 docs(T-AUD-751): cite VINLab wiki sections for 16 threshold literals (F-D1-18)
  ```
  This row's commits: `8f3b0bc8`, `deca6bb3`, plus commit 3 (note and RESULT only). All on this branch.
- Step 1: `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}`
- Step 2 as written (`HEAD~2` = `165f1606`, a T-AUD-751 commit): only `comment-check-done`. It spans T-AUD-708's diff
  and not this row's commit 1, so the decisive run is per own commit: `git diff 2b373f73 8f3b0bc8` → only
  `comment-check-done`; `git diff d597958b deca6bb3` (no `.py`) → only `comment-check-done`.
- Step 4: `?? apps/wired/audit_tasks/progress_notes/T-AUD-708.md` only (parallel row T-AUD-708); no line for this row.
