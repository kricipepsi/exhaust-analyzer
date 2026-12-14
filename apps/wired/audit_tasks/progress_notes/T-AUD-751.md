# T-AUD-751 — VINLab literal citations (F-D1-18, VINLab part)

## Baseline

First action (2026-12-14T00:11:38Z): `git status --porcelain` printed nothing; branch `audit-T-AUD-fixes-20261211`;
`git rev-parse --short HEAD` = `80cd2b40` (BASE). Preconditions: `checked`, no `MISSING` line.

Verification step 1 on BASE:
```
rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1, 'labs/gaslab/gaslab/contracts.py': 11, 'labs/gaslab/gaslab/process.py': 4, 'labs/gaslab/gaslab/rule_engine.py': 1, 'labs/vinlab/vinlab/decoder.py': 3, 'labs/vinlab/vinlab/overlay/cylinder_heuristic.py': 8, 'labs/vinlab/vinlab/overlay/stress_rpm.py': 5}
```
Verification step 2 on BASE: `comment-check-done` only.

The 16 rows (from `uncited_literals()` of `audit/scratch/D1/wiki_citations.py`), and the section each will cite:

| file:line | value(s) | citation |
|---|---|---|
| decoder.py:171 | 0.50 `_WEAK_SHARE_FLOOR` | `11_engine_resolution.md §11.7` (R2, no wiki section states 0.50) |
| decoder.py:845, 862 | 0.70 | `11_engine_resolution.md §11.7` (R2 + R4) |
| cylinder_heuristic.py:53, 55, 57 | 0.8, 2.5, 3.5 | `11_engine_resolution.md §11.5` (band table) |
| cylinder_heuristic.py:204 | 3, 8 | `12_brand_cylinder_rules.md §12.6` ("valid `3–8`") |
| cylinder_heuristic.py:254 | 1.15, 1.2 | `12_brand_cylinder_rules.md §12.8` |
| cylinder_heuristic.py:302 | 1.8 | `12_brand_cylinder_rules.md §12.11` |
| stress_rpm.py:11, 12, 14, 30, 32 | 2800, 5000, 3750, 5000, 7500 | `11_engine_resolution.md §11.7` (R2, no VINLab wiki section states them) |

Check: `grep -nE '2800|5000|3750|7500|0\.50|0\.70' labs/vinlab/wiki/*.md` printed nothing.

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `80cd2b40`; probe shows 3/8/5 VINLab rows as the Goal says. Exception: the decoder 0.70 lines are 845/862, not 847/864 (soft, see blocker JSON).
- (b) The probe fails for the intended reason: the 16 rows carry no `wiki` text on the line or in the comment block above (`cited()` in `wiki_citations.py`).
- (c) Independently derived: 3 + 8 + 5 = 16 rows, all fixed by an inline `# wiki:` comment, so step 1 must print no `labs/vinlab/` key; the other labs' counts stay unchanged (comlab 1/41/1, gaslab 11/4/1).
- (d) No contradiction prevents implementation; the line-number drift is soft.
- (e) Teach-back: add a named `# wiki: <File>.md §N` comment to each of the 16 VINLab threshold lines, pointing at a wiki section that states the value, and create `§11.7 Design parameters (no primary source)` in `11_engine_resolution.md` for the values no section states. Decisive check: the F-D1-18 probe prints no `labs/vinlab/` key and the comment-strip diff prints only `comment-check-done`.

## Assumptions worked past

- Soft STALE-ANCHOR: decoder 0.70 checks at lines 845/862 (task says 847/864). Edited the real lines. Record: `T-AUD-751.blocker.json`.
- The R2 section needs a number for the `§N` grammar; it is `## 11.7 Design parameters (no primary source)`, after §11.6 and before `Graph relations`.
- The stress_rpm values have code-comment sources (comlab ingestion `Field(ge=2800, le=5000)`, UNECE R51, `IDLE_RPM_SOLUTION.md`) that the VINLab wiki does not hold. R2 says not to name a source the wiki does not hold, so the rows carry the fixed R2 text only; the existing `# source:` code comments are kept unchanged.
- R4 derivation goes in the fourth column of the 0.70 row, after the fixed R2 text.
- Inline comments (on the literal's own line) are used everywhere: the probe's comment-above rule covers only the next line, so one comment above a group would leave the other lines uncited.
- The blocker JSON is committed with the note in commit 2, so step 4 shows nothing for this row.

## Implementation

Commit 1 `2b373f73` on `audit-T-AUD-fixes-20261211`: 16 inline `# wiki: <File>.md §N` comments (decoder.py 171/845/862,
cylinder_heuristic.py 53/55/57/204/254/302, stress_rpm.py 11/12/14/30/32) and the new
`11_engine_resolution.md §11.7 Design parameters (no primary source)` table (7 rows, 16 literals covered with §11.5,
§12.6, §12.8, §12.11). No code token changed; the two existing ENG-1 comments keep their text after the citation.

Per-citation value check (`run_population(..., True)` then `resolve()` + `num_present()` from
`audit/scratch/D1/wiki_citations.py`): all 16 lines `FILE_OK` / `RESOLVED`, every literal `exact` in the cited section.

## VERIFICATION GATE

Run from `C:/4DApp/repo`, `$PY` = `C:/4DApp/.venv/Scripts/python.exe`.
- Step 1 (after commit 1): `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}` — no `labs/vinlab/` key (base had decoder 3, cylinder_heuristic 8, stress_rpm 5). The gaslab keys also vanished; that is the parallel row's uncommitted work in the tree (T-AUD-750 / T-AUD-708), not this row.
- Step 2: run as `git diff 80cd2b40 HEAD` (= `HEAD~2` once commit 2, which holds no `.py`, lands): printed only `comment-check-done`. Re-run in its exact `HEAD~2` form after commit 2 and reported in the chat hand-off.
- Step 3: `446 passed, 8 skipped in 8.90s` — no `failed`, no `error`. Base figure in the task is `441 passed, 8 skipped`; this row adds no test and changes no code token, so the +5 is not from this row; the suite was not run on BASE here (NOT RUN), so the cause of the +5 is not established.
- Step 4: lines left belong to parallel rows only: ` M labs/gaslab/gaslab/{contracts,process,rule_engine}.py`, ` M labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md`, `?? progress_notes/T-AUD-708.md`, `?? progress_notes/T-AUD-750.md`. Left alone.
- `git diff 80cd2b40 HEAD --stat`: only the 4 commit-1 paths (all in Files to touch).
- `py -m ruff check` and `--select S` on the 3 .py files: `All checks passed!`

## CODE REVIEW

- Diff is comment text only (step 2 clean); every comment uses the named form and resolves to a VINLab wiki file (R1).
- §11.7 rows state each value next to its name and file:line, with the fixed R2 text; the 0.70 row records the ENG-1 derivation (R4).
- No section was cited that does not state the value (checked by `num_present`, all `exact`).
- No test added (R5). No adjacent code touched. Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 + verification | 2026-12-14T00:11:38Z | 2026-12-14T00:14:36Z | 2.97 (178 s, computed with `date -ud ... +%s` subtraction) | ABSENT |
