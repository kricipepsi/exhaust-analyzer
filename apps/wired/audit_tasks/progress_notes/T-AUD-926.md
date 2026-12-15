# T-AUD-926 progress note — COMLab docs/wiki register resync

## Baseline
- First action: `git status --porcelain` → ` M apps/wired/audit_tasks/PROGRESS.md` (Cowork's ledger, pre-existing, not this row's file; left alone); branch `audit-T-AUD-fixes-20261211`; `BASE=de5940ac`.
- Preconditions: `checked`, no `MISSING`.
- Verification step 1 (base): `4 failed, 45 deselected in 3.11s` (check+coverage for comlab-docs and comlab-wiki).
  comlab-docs coverage: `COVERAGE GAP comlab/docs missing 159`; comlab-wiki coverage: `MISSING wiki/07_pipeline_stages.md:131`, `:132`, `COVERAGE GAP comlab/wiki missing 2`.
- Dry runs: `resync_register.py --register comlab-docs --base 7dab60fa` → `moved 191 changed 0 gone 0 claims re-keyed 199`;
  `--register comlab-wiki --base 2c386ccd` → `moved 0 changed 1 gone 0 claims re-keyed 1` (CHANGED C0477 07_pipeline_stages.md:131). Both match `### Context ###`.

## Readiness
- (a) Starting state matches: branch, clean apart from the ledger PROGRESS.md (not a row file; recorded), dry-run counts equal the Context.
- (b) The sweep fails for the intended reason: candidates/claims drifted from moved lines (docs) and the T-AUD-822 rewrite of wiki 07 lines 131-132.
- (c) Expected after-value derived independently: register.py `coverage` needs every digit-bearing non-NON_DOMAIN line in the candidates file by (file,line,sha); wiki 07:132 is newly digit-bearing ("1-12", "P0300-P0312") so it needs a new candidate C-id and a claim. Target `4 passed, 45 deselected`, equal to the task's.
- (d) No contradiction prevents work. Task says "Runs beside T-AUD-919/924/925/926" (lists itself); harmless.
- (e) Teach-back: resync the comlab-docs and comlab-wiki candidate/claim CSVs to the current docs (resync --apply per register, then hand registration of new/changed lines keeping ids). Decisive check: the sweep test `-k "comlab-docs or comlab-wiki"` prints `4 passed, 45 deselected`.

## Assumptions worked past
- `apps/wired/audit_tasks/PROGRESS.md` modified before start: treated as Cowork's ledger edit, not touched, not staged.
- `CW0327` (wiki 07:131, regex line) keeps its id and its NON_DOMAIN class: the rewrite changed the regex `P030[0-9]` to `P03(?:0[0-9]|1[0-2])`, same kind of content the register already ruled NON_DOMAIN; resync moved its sha only.
- New wiki 07:132 (`cylinder 1-12 misfire, P0300-P0312; T-AUD-822`) registered as C0877 / CW0636, INTERNAL_PARAMETER, value `1-12`, unit `cylinder`, citation T-AUD-822 in `condition`. Pattern: CW0631/CW0633 (cylinder 2 – 12 design bounds, INTERNAL_PARAMETER).

## Work
1. `resync_register.py --register comlab-docs --base 7dab60fa --apply` → `moved 191 changed 0 gone 0 claims re-keyed 199`; check `CLAIMS OK comlab/docs candidates 1191 covered claims 1306`; coverage `COVERAGE OK comlab/docs missing 0`. Commit d94bb976.
2. `resync_register.py --register comlab-wiki --base 2c386ccd --apply` → `changed 1 ... claims re-keyed 1` (C0477 sha); check OK; coverage `MISSING wiki/07_pipeline_stages.md:132`, `missing 1`. Commit a8a15903.
3. R2: appended C0877 + CW0636 (python csv writer, LF, UTF-8). check `CLAIMS OK comlab/wiki candidates 549 covered claims 629`; coverage `COVERAGE OK comlab/wiki missing 0`. Commit e7e598bc.
- No `gone` claims in either register, so no removed-value marking was needed.

## Incident: e7e598bc carries T-AUD-925 files
`git add <my 2 csv>` then `git commit` (no pathspec) also committed `progress_notes/T-AUD-925.md` and `results/RESULT_T-AUD-925.md`, which T-AUD-925's agent had staged in the shared index between my add and my commit. Evidence: `git diff-tree --no-commit-id --name-only -r e7e598bc` lists 4 paths. T-AUD-925 has since committed d841d0ef on top, so I did not rewrite history (that would break the parallel row). No content was lost. Only the commit is misattributed. The last commit below uses `git commit -- <paths>`.

## Facts gate (outside this task's Verification)
`facts.py check` (sweep case `test_facts_check_no_open_or_contradicted`, not in `-k "comlab-docs or comlab-wiki"`): OK at base de5940ac and at a8a15903 (snapshots under `C:/4DApp/recheck/T-AUD-926-*`). FAIL `FACTS.csv differs from a rebuild` / `FACT_MEMBERS.csv differs from a rebuild` once CW0636 is added: a new domain claim needs a facts rebuild. `labs/gaslab/audit_tasks/wikiaudit/facts/` is outside `### Files to touch ###`, so I left it for Cowork (`facts.py build`), as in the earlier accept commits 2c386ccd/66d6a089.

## VERIFICATION GATE
- Step 1: `4 passed, 45 deselected in 2.22s` (base was `4 failed, 45 deselected`). The previous decisive failures (`COVERAGE GAP comlab/docs missing 159`, `COVERAGE GAP comlab/wiki missing 2`) are gone: `COVERAGE OK` for both.
- Step 2: `git status --porcelain` → `?? progress_notes/T-AUD-924.md` (parallel row T-AUD-924, left alone) and this note (committed last).
- Criterion 2: this row's commits touch `labaudit/comlab_docs_*.csv` and `labaudit/comlab_wiki_*.csv`, plus the note and result. e7e598bc also carries T-AUD-925's 2 files (incident above).

## CODE REVIEW
- No code, wiki or doc text changed (R3). Register diffs: docs 390/390 line moves by the tool; wiki 1 sha update by the tool + 1 appended candidate + 1 appended claim.
- CW0636 value `1-12` numbers {1,12} appear in the line text; header unchanged; ids C0877/CW0636 are the next free ids (max before: C0876, CW0635).
- No id renumbered, no row deleted, no re-extract.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
first action → finish | 2026-12-14T23:55:33Z | 2026-12-14T23:58:23Z | 2 | ABSENT
