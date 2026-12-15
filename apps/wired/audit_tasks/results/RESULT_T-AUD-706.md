# Result

## Status
completed

## Summary
OBDLab wiki citations on the F-D1-7, F-D1-8, F-D1-15, F-D1-16 and F-D1-17 (OBDLab part) lines now name the section
that states each value, or say `design parameter, no wiki source (T-AUD-706)` and keep their rationale. The change is
comments only (R2). TFT 15 % now cites `OBDLab_KG_Wiki.md §10.3` (F-D1-16). The control-module-voltage bounds 0..18 V
cite `OBDLab_KG_Wiki.md §3.1`. The IAT offset cites `OBDLab_KG_Wiki.md §10.1`. These values are marked as design
parameters: WOT 90, RPM headroom 1.05, the VE 0.0 sentinel, the IAT 25.0 °C default, the ve_pct 0..200 bounds, the
14.0 V default, `O2_CHANNEL_FAULT` and `NO_FAULT`. Probes F-D1-7/8/15/16 print `NOT REPRODUCED`. F-D1-17 has no OBDLab
row left; its 12 DTCLab rows stay for T-AUD-708.

Branch: `audit-T-AUD-fixes-20261211` (from `git -C repo branch --show-current`). BASE `8f26aef1`.

`git -C repo log --oneline 8f26aef1..HEAD` (before commit 2):
```
ba0240a3 docs(T-AUD-706): OBDLab wiki citations name the stating section or mark design parameters (F-D1-7/8/15/16/17)
bf9d8684 docs(T-AUD-744): progress note and result
8af840f2 docs(T-AUD-737): progress note, soft blocker record and result
bcab8fef fix(T-AUD-744): EP-COM-15 consumer is none (proposed); delete bare-pass stub test_truth_perception (F-P2-4)
0dcca9e4 test(T-AUD-737): dtclab CSV cases run DTCLab on the 64 no-code/no-FF rows and assert FreezeFrameIncompleteError (F-P3-3)
```
This row owns `ba0240a3` and commit 2, which holds this RESULT and the note. The other four commits belong to parallel
rows T-AUD-737 and T-AUD-744.

## Files changed
- `labs/obdlab/obdlab/core/analytics_preconditions.py` :38, :39 (WOT 90: design parameter)
- `labs/obdlab/obdlab/core/pid_ingestion_validator.py` :27 (1.05: design parameter)
- `labs/obdlab/obdlab/core/sensor_signal_translator.py` :138, :146 (0.0 sentinel: design parameter)
- `labs/obdlab/obdlab/core/ve_engine.py` :49 (§10.3), :158, :196 (§10.1 + 25.0 design parameter)
- `labs/obdlab/obdlab/schemas/payload.py` :81 (0..200: design parameter), :82 (§10.1 + sentinel design parameter), :113 (§3.1 + 14.0 design parameter)
- `labs/obdlab/obdlab/schemas/vocabulary.py` :34, :119 (`O2_CHANNEL_FAULT`, `NO_FAULT`: design parameter)
- `apps/wired/audit_tasks/progress_notes/T-AUD-706.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-706.md` (new)

Tests updated or added: none. The edit is comment-only, so no test can observe it. The probes are the acceptance
tests.

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
- Preconditions loop (`checked`)
- Verification steps 1-7 exactly as written, on BASE (steps 1-5) and after the edit (steps 1-7)
- Criterion 2 pipeline; `git diff -w -U0 8f26aef1 -- labs/obdlab`
- `py -m ruff check` / `--select S`, pyright 1.1.410 with `--pythonpath`, AST parse, on the 6 files
- `git diff --stat 8f26aef1 HEAD -- labs/obdlab`, `git diff --stat 8f26aef1 -- labs/obdlab/tests` (both empty)

## Validation evidence
See the `VERIFICATION GATE` in the note. In short:
- Step 1: `NOT REPRODUCED`. Before, it printed `REPRODUCES: 90 absent from §9`.
- Step 2: `NOT REPRODUCED`. Before, it printed `REPRODUCES: 1.05 absent from §3`.
- Step 3: 0 rows in each OBDLab group and `NOT REPRODUCED`. Before, it printed `VALUE_ABSENT x7`.
- Step 4: `NOT REPRODUCED`. Before, it printed `15 absent from the cited §6.4`.
- Step 5: `vocabulary.py: 0`. Before, it found 2 rows. 12 DTCLab rows remain: 8 in family_map, 4 in ranking.
- Step 6: `586 passed in 1.44s`, with no failed or error lines.
- Step 7: after commit 1, the only line was this row's untracked note. That note goes into commit 2.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | steps 1-5 output above |
| 2 | MET | the criterion-2 pipeline printed nothing; the `-w` diff has 0 changed non-comment lines |
| 3 | MET | `586 passed in 1.44s` |
| 4 | MET (this row's commits) | `git show --stat ba0240a3` lists only the 6 OBDLab files. Commit 2 holds only the note and the RESULT. The literal `git diff 8f26aef1 --stat` also lists 10 paths that parallel rows T-AUD-737 and T-AUD-744 committed after BASE (see Decisions). |

## Decisions the task did not specify
- The named-citation form follows the existing precedent `# wiki: OBDLab_KG_Wiki.md §4.1` at `analytics_preconditions.py:35-36`.
- Some lines carry one wiki-stated value and one design value (payload.py:113, ve_engine.py:158/:196). Each cites the section for the stated part and adds the design-parameter phrase for the rest.
- The enum strings `O2_CHANNEL_FAULT` and `NO_FAULT` have no wiki or vocabulary `.md` source. They get the design-parameter phrase, because R1 gives no other form.
- Criterion 4 is scoped to this row's commits, because parallel rows committed on the same branch after BASE. None of their commits touches `labs/obdlab`.
- Step 6 base count: the task says 568, but the suite reports 586. The OBDLab tests did not change between BASE and HEAD and the edit is comment-only, so BASE also has 586. The task's figure is stale.
- `ve_engine.py:51-52` (`_VE_PCT_MIN/MAX`, cites §6.4) states the same 0..200 bounds as payload.py:81. No probe row or finding names these lines, so they are unchanged.

## Pre-existing changes preserved
Parallel-row files were left alone. These were the T-AUD-744 working-tree changes, later committed by that row: comlab
proposals yaml, `test_vocabulary_sae_iso_conformance.py` and `test_truth_perception.py`. Also left alone: the
T-AUD-737 and T-AUD-744 notes and results, and a transient `labs/comlab/registry/docs/case_library.html` CRLF warning.
`git status --porcelain` after commit 1 showed only this row's note.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> ba0240a3` on the task branch, or `git restore --source=8f26aef1 <the 6 files>`.

## Remaining risks or uncertainties
- The named form `# wiki: OBDLab_KG_Wiki.md §n` falls in the scanner's `citations_named` population, and the scanner
  checks only the file there, not the value. I checked §10.3 (TFT 15 %, wiki :451), §3.1 (0..18 V, wiki :117) and
  §10.1 (`IAT + 273.15`) by reading the wiki. The probes do not check them.
- The claim registers still hold the old citations. Cowork resyncs them after acceptance, which is outside this row's
  scope.
- The throwaway copy `C:/4DApp/recheck/T-AUD-706-base/` (BASE `labs/obdlab` via `git archive`) is left in place. It
  is outside the clone.
