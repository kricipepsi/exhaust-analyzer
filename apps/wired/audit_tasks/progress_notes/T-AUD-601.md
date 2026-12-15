# T-AUD-601 progress note

BASE_RUN: 20261212_162647
BASE: 0ea0f0ec

## Baseline (First action, Preconditions, Verification 1-3, 6-8 on BASE)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `0ea0f0ec`.
- P0 `freeze_frame_extractor.py:166`; P3 `freeze_frame_extractor.py:160`; P1 `labs/dtclab/docs/DTC_VOCABULARY.md:370` and `labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md:353`; P2 `10_nonstart_diagnostics.md:57`.
- P4 rows: RK0097 `<= 180` (line 166), TW0483 `150–180` (line 57), TD0638 `<= 180` (line 370), CD0809 `<= 180` (line 353).
- Preconditions: `checked`, no `MISSING`.
- Step 1 dtclab: `592 passed`. Step 2 comlab: `1089 passed, 5 skipped` (case_library.html restored). Step 3 wired: `212 passed`.
- Step 6: `CLAIMS OK` for comlab, gaslab, rest, vinlab. Step 7: `CLAIMS OK` for dtclab/wiki, dtclab/docs, comlab/docs.
- Step 8: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 2, DESIGN_PARAMETER 759, OPEN 108, PARTLY 744`.
- Base corpus: `20261212_162647` (output to /dev/null per First action). A second base run `20261212_162727` printed the counts: fault_family 55, fault_code 83, state 2, confidence 87, perception_gap 66, demotion_note_contains 5.

## Readiness
- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `0ea0f0ec`, P0-P3 at the lines above, P4 rows hold the old values.
- (b) NEW `test_t_aud_601_rpm_280_triggers` builds OL_FAULT, speed 0, rpm 280; on BASE `280 <= 180` is False, so `assert ff.ff_fuel_spark_cut_at_crank is True` must fail on the assert (run below).
- (c) Independent value: R1 source gives normal cranking 200-250 rpm (Denso) and 200-300 rpm (other manuals); the top of the band is 300, so the ceiling is `rpm <= 300`: 280 and 300 trigger, 301 does not. These are the test values.
- (d) No contradiction prevents implementation.
- (e) Teach-back: raise the `ff_fuel_spark_cut_at_crank` RPM ceiling from 180 to 300 in the code, its docstring, both DTC vocabularies and the non-start wiki row, pin it with the 280/300/301 tests, then re-key the four registers and set the four claim values. The decisive checks are the new test red-then-green, the three suites green, four plus three `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- The First action sends the base corpus output to /dev/null, so I ran the base corpus a second time to get the base counts (as in T-AUD-557). `BASE_RUN` stays the first folder.
- The P3 docstring line (`freeze_frame_extractor.py:160`) has no register candidate, so the `rest-code` resync prints only K0108 (line 166). This is expected: R1 changes the line, and no claim cites it.
- `dtclab-docs` and `comlab-docs` print `claims re-keyed 2`. The second claim on each candidate is the vehicle speed `0` claim (TD0637 on C0721, CD0808 on C1317). Its value does not change, and R4 does not name it, so I left its `value` alone.
- The resync `--apply` changed only the four `*_candidates.csv` files. The claim rows key on `cand_id` and line, and neither moved, so the resync left the claims files byte-identical. Only my `value` edits changed them.

## Red gate
- On BASE code, with the R2 tests in place: `pytest tests/unit/test_freeze_frame_extractor.py -k TestFlagFuelSparkCutAtCrank` gave `2 failed, 5 passed`. NEW `test_t_aud_601_rpm_280_triggers` failed at `test_freeze_frame_extractor.py:303`, `assert ff.ff_fuel_spark_cut_at_crank is True` / `assert False is True` (engine_rpm=280), which is the intended reason. PIN `test_ol_fault_stationary_rpm_300_triggers` also failed at `:293` for the same reason. PIN `test_rpm_301_suppresses` passed on BASE, as expected (301 > 180).

## Steps
1. R2 test edits (rename and change two tests, add the NEW test). Red on BASE.
2. R1 edits: P0, P3, both P1 lines and P2, with the exact R1 texts. All five files are LF and stay LF.
3. py_compile OK; `ruff check` and `ruff check --select S`: `All checks passed!`; pyright: `0 errors, 0 warnings, 0 informations`.
4. Steps 1-3 green: dtclab `593 passed` (base 592 + the NEW test), comlab `1089 passed, 5 skipped`, wired `212 passed`. No other test failed (R2/R6 hold).
5. Corpus after the edit (`20261212_162921`): the counts are the same as the base, and step 5 against BASE_RUN prints no moved case, then `compared 314`.
6. Commit 1 `96c00e59`.
7. Resync dry runs (BASE `0ea0f0ec`): each prints one CHANGED line, on the R1 line only (K0108 `freeze_frame_extractor.py:166`, C0536 `10_nonstart_diagnostics.md:57`, C0721 `docs/DTC_VOCABULARY.md:370`, C1317 `docs/Vocabulary/DTC_VOCABULARY.md:353`), with `moved 0 changed 1 gone 0`. `--apply` printed the same lines.
8. Claim values set with Python `csv` (script `C:/4DApp/recheck/t601_claims.py`): each file round-trips byte-identical first, LF kept, and the field-by-field diff shows one field per file: claims_rest.csv RK0097 `value` `<= 180` -> `<= 300`; dtclab_wiki_claims.csv TW0483 `150–180` -> `150–300`; dtclab_docs_claims.csv TD0638 `<= 180` -> `<= 300`; comlab_docs_claims.csv CD0809 `<= 180` -> `<= 300`.
9. `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`. Both files are byte-identical to HEAD (they do not show in `git status`). Status counts are unchanged: CONFIRMED 466, CONTRADICTED 2, DESIGN_PARAMETER 759, OPEN 108, PARTLY 744. Commit 2 `5c1294f8`.
- One Cowork commit landed on the branch between BASE and commit 1: `d0fde139` (`audit_tasks/authoring/T-AUD-602.author.md` only). It touches none of this row's files.

## VERIFICATION GATE
- 1 dtclab: `593 passed`, no `failed`.
- 2 comlab: `1089 passed, 5 skipped`, no `failed`; case_library.html restored.
- 3 wired: `212 passed`, no `failed`.
- 4 counts after (`20261212_163126`): fault_family 55, fault_code 83, state 2, confidence 87, perception_gap 66, demotion_note_contains 5. These are the same as the base.
- 5 no moved case lines; `compared 314`.
- 6 `CLAIMS OK` x4 (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- 7 `CLAIMS OK` x3 (dtclab/wiki 581/683, dtclab/docs 654/731, comlab/docs 1180/1297).
- 8 `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 466, CONTRADICTED 2, DESIGN_PARAMETER 759, OPEN 108, PARTLY 744`.
- 9 `git status --porcelain`: only this note (before commit 3).
- Criterion 2: `git diff 0ea0f0ec --stat -- labs/dtclab/dtclab labs/dtclab/docs labs/dtclab/wiki labs/comlab/docs`: 4 files, 5 insertions, 5 deletions, which are exactly the five R1 lines.
- Verdict: CLEAN.

## CODE REVIEW
- Scope: every changed line traces to R1, R2 or R4. The CKP/CMP `RPM 0` text and the speed condition did not change. No drive-by edit.
- Provenance: the new literal 300 carries the R1 citation comment.
- Contracts/boundaries: no new field, import or function. Anti-orphan: not applicable.
- Tests: the edge is pinned on both sides (300 triggers, 301 suppresses), with 280 inside the band. No assertion was weakened.
- Finding: the docstring still cites `10_nonstart_diagnostics.md §10.3`. It now reads 150-300, which matches the wiki row. No action.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification done | 2026-12-12T15:25:45Z | 2026-12-12T15:31:58Z | 6 | ABSENT |
| note, RESULT, commit 3 | 2026-12-12T15:31:58Z | 2026-12-12T15:32:54Z | 0 | ABSENT |
| total | 2026-12-12T15:25:45Z | 2026-12-12T15:32:54Z | 7 | ABSENT |
