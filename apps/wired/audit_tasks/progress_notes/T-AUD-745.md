# T-AUD-745 — COMLab citations to missing wiki files (F-D1-11)

## Baseline

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `a69107c6`.
- Preconditions: `checked`, no `MISSING`.
- Verification step 1 on BASE:

```
29 UNRESOLVED_FILE rows over 7 files: {'COMLab_Lab_Input_Reference.md': 3, 'DTC_WIKI.md': 2, 'ERR-RM-003_Leaking_Fuel_Injector.md': 1, 'ERR-SF-002_O2_Sensor_Fixed_Voltage.md': 1, 'O2_MODEL_STRATEGY.md': 13, 'OilburnCases.md': 4, 'Sensor_Fault_Family.md': 5}
report files no longer cited: ['COMLab_Horizon_Eras.md']
REPRODUCES: 29 rows
```

The row list came from the probe's own `rows` variable (`runpy` of the unchanged probe, stdout to devnull;
helper `C:/4DApp/recheck/t745_list.py`).

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a69107c6`, probe REPRODUCES 29 rows.
- (b) The test is probe F-D1-11. It fails on BASE for the intended reason: 29 `UNRESOLVED_FILE` rows (cited `.md` files not found under `labs/`).
- (c) Independent expected value: 24 of the 29 rows are in `labs/comlab/` (20 `comlab/`, 4 `registry/`); 5 are in `labs/dtclab` (2) and `labs/vinlab` (3), outside the write scope. After the fix the probe must print `5 UNRESOLVED_FILE rows over 2 files: {'DTC_WIKI.md': 2, 'O2_MODEL_STRATEGY.md': 3}`, not `NOT REPRODUCED`.
- (d) No hard contradiction. One soft finding (blocker JSON): Verification step 1 expects 0 rows, but 5 rows are outside `### Files to touch ###`. I fix the 24 COMLab rows and leave the 5.
- (e) Teach-back: each of the 24 COMLab `wiki: <missing>.md §` comments is repointed to a repo file that states the value, or replaced by `# no wiki source (cited <old> does not exist; T-AUD-745)` with its rationale kept; only comments change. The decisive check is probe F-D1-11 dropping from 29 to the 5 out-of-scope rows, with the comlab suite still `1093 passed, 5 skipped`.

## Assumptions worked past

- A1 (soft, recorded in `T-AUD-745.blocker.json`): the 5 DTCLab/VinLab rows are out of scope (write scope is `labs/comlab/comlab/` and `labs/comlab/registry/`; Out of scope names DTCLab citations). They stay in the table as `unchanged (out of scope)`, so the table has 29 rows.
- A2: `planning/OilburnCases.md` is outside `labs/`, so the probe's `find_doc` (it indexes `labs/**/*.md` only) can never resolve it. It also has no `§PCV/turbo` heading. The 4 `integration_shim.py` rows cite GasLabPayload field paths; `labs/gaslab/docs/DLD_GASLab.md §GasLabPayload` states each field, its type and range. I cite that file. No blocker: R1 allows `labs/*/docs`.
- A3: R1 says "cite that file and section". Where the section is a named heading (no number), I cite it by its heading name, as the existing citations do (`§Lambda Truth filter`).
- A4: R3 does not fire. The change is comments only, so no new test can fail on BASE for the finding's reason; the probe is the acceptance test. No existing test pins a comment.
- A5: Only the 29 probe rows are edited. Other comments that cite `ERR-RM-003_Leaking_Fuel_Injector.md` without a `§` (lines 52-54, 267, 269, 288 of `perception_contradiction.py`) are not in the probe population and are left alone (no drive-by edit).

## Decisions (R1 table)

| # | file:line | old | new |
|---|---|---|---|
| 1 | labs/comlab/comlab/analytics/power_loss_analytics.py:223 | `wiki: O2_MODEL_STRATEGY.md §9.1` | no wiki source (de-cat rationale stated nowhere; HLD §4.4 gates on `downstream_o2_present` only) |
| 2 | labs/comlab/comlab/core/lab_pipeline_aggregator.py:402 | `wiki: Sensor_Fault_Family.md §Lambda Truth filter` | `wiki: COMLab_HLD.md §4.1` (step 7: Lambda Truth filter 0.90 ≤ lambda_chem ≤ 1.10; OBD λ perception, GASLab λ fallback) |
| 3 | labs/comlab/comlab/core/perception_contradiction.py:37 | `wiki: O2_MODEL_STRATEGY.md §4.3` | `wiki: COMLab_LLD.md §6.6` (SECONDARY_FUEL_TRIM qualifies agreement as weak evidence) |
| 4 | labs/comlab/comlab/core/perception_contradiction.py:39 | `wiki: O2_MODEL_STRATEGY.md §9.1` | no wiki source (de-cat + secondary trim incoherence stated nowhere) |
| 5 | labs/comlab/comlab/core/perception_contradiction.py:49 | `wiki: COMLab_Lab_Input_Reference.md §Perception vs Truth axis` | no wiki source (rounding precision 6 stated nowhere) |
| 6 | labs/comlab/comlab/core/perception_contradiction.py:50 | `wiki: Sensor_Fault_Family.md §Lambda Truth filter` | `wiki: COMLab_HLD.md §4.1` (0.90) |
| 7 | labs/comlab/comlab/core/perception_contradiction.py:51 | `wiki: Sensor_Fault_Family.md §Lambda Truth filter` | `wiki: COMLab_HLD.md §4.1` (1.10) |
| 8 | labs/comlab/comlab/core/perception_contradiction.py:91 | `wiki: Sensor_Fault_Family.md §Lambda Truth filter` | `wiki: COMLab_HLD.md §4.1` |
| 9 | labs/comlab/comlab/core/perception_contradiction.py:94 | `wiki: O2_MODEL_STRATEGY.md §4.3` | `wiki: COMLab_LLD.md §6.6` |
| 10 | labs/comlab/comlab/core/perception_contradiction.py:123 | `wiki: COMLab_Lab_Input_Reference.md §Perception vs Truth axis` | `wiki: COMLab_HLD.md §4.1` (step 7: no-OBD sessions fall back to GASLab measured λ, T-FX-7) |
| 11 | labs/comlab/comlab/core/perception_contradiction.py:154 | `wiki: O2_MODEL_STRATEGY.md §9.1` | no wiki source |
| 12 | labs/comlab/comlab/core/perception_contradiction.py:166 | `wiki: O2_MODEL_STRATEGY.md §9.1` | no wiki source |
| 13 | labs/comlab/comlab/core/perception_contradiction.py:184 | `wiki: Sensor_Fault_Family.md §Lambda Truth filter` | `wiki: COMLab_HLD.md §4.1` |
| 14 | labs/comlab/comlab/core/perception_contradiction.py:185 | `wiki: ERR-SF-002_O2_Sensor_Fixed_Voltage.md §Diagnostic Fingerprint` | no wiki source (`05_fault_taxonomy.md` ERR-SF-002 row is a retired v1 table and states no suppression rule) |
| 15 | labs/comlab/comlab/core/perception_contradiction.py:215 | `wiki: COMLab_Lab_Input_Reference.md §Perception vs Truth axis (0.05-0.08 band)` | `wiki: 03_vehicle_dna_pruning.md §Polymorphic O₂ normalisation` (divergence beyond era lambda_tolerance); band 0.05-0.08 at `gaslab/wiki/04_inter_gas_grammar_validity_gates.md §4.11` |
| 16 | labs/comlab/comlab/core/perception_contradiction.py:239 | `wiki: O2_MODEL_STRATEGY.md §4.3` | `wiki: COMLab_LLD.md §6.6` |
| 17 | labs/comlab/comlab/core/perception_contradiction.py:283 | `wiki: ERR-RM-003_Leaking_Fuel_Injector.md §Diagnostic Fingerprint` | no wiki source (stoich window [0.95, 1.05] for compensated-rich stated nowhere) |
| 18 | labs/comlab/comlab/schemas/vocabulary.py:196 | `wiki: O2_MODEL_STRATEGY.md §3` | `wiki: vinlab/docs/VIN_VOCABULARY.md §DownstreamTrimRole` |
| 19 | labs/comlab/comlab/schemas/vocabulary.py:197 | `wiki: O2_MODEL_STRATEGY.md §3` | `wiki: vinlab/docs/VIN_VOCABULARY.md §DownstreamTrimRole` |
| 20 | labs/comlab/comlab/schemas/vocabulary.py:198 | `wiki: O2_MODEL_STRATEGY.md §3` | `wiki: vinlab/docs/VIN_VOCABULARY.md §DownstreamTrimRole` |
| 21 | labs/comlab/registry/integration_shim.py:296 | `wiki: OilburnCases.md §PCV/turbo` | `wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload` |
| 22 | labs/comlab/registry/integration_shim.py:297 | `wiki: OilburnCases.md §PCV/turbo` | `wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload` |
| 23 | labs/comlab/registry/integration_shim.py:298 | `wiki: OilburnCases.md §PCV/turbo` | `wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload` |
| 24 | labs/comlab/registry/integration_shim.py:299 | `wiki: OilburnCases.md §PCV/turbo` | `wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload` |
| 25 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:98 | `wiki: DTC_WIKI.md §…` | unchanged (out of scope, A1) |
| 26 | labs/dtclab/dtclab/core/freeze_frame_extractor.py:105 | `wiki: DTC_WIKI.md §…` | unchanged (out of scope, A1) |
| 27 | labs/vinlab/vinlab/models.py:121 | `wiki: O2_MODEL_STRATEGY.md §…` | unchanged (out of scope, A1) |
| 28 | labs/vinlab/vinlab/models.py:169 | `wiki: O2_MODEL_STRATEGY.md §…` | unchanged (out of scope, A1) |
| 29 | labs/vinlab/vinlab/models.py:171 | `wiki: O2_MODEL_STRATEGY.md §…` | unchanged (out of scope, A1) |

Search set for every row: `labs/*/wiki`, `labs/*/docs`, `planning/OilburnCases.md` (R1), with `grep -rniE` on the value and topic.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `a79d0dae`.

| # | gate | result |
|---|---|---|
| V1 | probe F-D1-11 (step 1) | `5 UNRESOLVED_FILE rows over 2 files: {'DTC_WIKI.md': 2, 'O2_MODEL_STRATEGY.md': 3}` / `REPRODUCES: 5 rows`. Matches readiness (c) exactly. All 5 are the out-of-scope DTCLab/VinLab rows (A1). Previous failure gone: no `labs/comlab/` row remains. |
| V1b | class of the 17 repointed citations (helper `C:/4DApp/recheck/t745_cls.py`, probe's own `T`) | `COMLab_HLD.md` 6, `DLD_GASLab.md` 4, `COMLab_LLD.md` 3, `VIN_VOCABULARY.md` 3, `03_vehicle_dna_pruning.md` 1, all `FILE_OK` |
| V2 | comlab suite (step 2) | `1100 passed, 5 skipped in 9.39s`; no `failed`, no `error`. Task says base `1093 passed`: no comlab `.py` changed between BASE `a69107c6` and HEAD except this row's comment edits (`git diff a69107c6 HEAD --stat -- labs/comlab` before my commit: 2 `.md` files only), so 1093 is a stale figure in the task. A BASE run from a `git archive` copy under `C:/4DApp/recheck/t745_base` gave `3 errors` (collection, the copy is outside the clone's editable layout): not a valid comparison, discarded. `case_library.html` restored. |
| V3 | `git status --porcelain` (step 3) | after commit 1: ` M apps/wired/audit_tasks/PROGRESS.md` (not mine: a parallel/Cowork edit, left alone) plus this note and its blocker JSON (committed in commit 2). |
| G1 | `py_compile`, `ruff check`, `ruff check --select S` on the 5 files | compile-ok; `All checks passed!` twice |
| G2 | pyright on the 5 files | `8 errors` (reportOptionalMemberAccess at e.g. `power_loss_analytics.py:226`, `lab_pipeline_aggregator.py:346`), all on code lines this row did not change; the diff is comment-only (`git diff -w` filter shows no non-comment line), so pre-existing. |
| G3 | import sanity `from wired import diagnose` | `import ok` |
| R2 | `git diff -w` comment-only | `git diff -w -- labs/ \| grep '^[-+]' \| grep -vE '#\|depends'` printed nothing (the `depends` line is a docstring line whose trailing `# …` comment changed) |

Verdict: CLEAN-WITH-FINDINGS (step-1 expectation of 0 rows not reachable in scope: soft finding A1; pyright 8 pre-existing errors).

## CODE REVIEW

- Scope: 5 files, all listed by probe F-D1-11 under `labs/comlab/comlab/` or `labs/comlab/registry/`. 24 changed lines plus 1 added comment line (row 15 split over two lines). No value, no code token changed.
- Provenance: each new citation names a file the probe resolves (`FILE_OK`) and a section that states the value (table above). Each "no wiki source" line names the missing file and keeps the rationale.
- Out of scope held: no probe, register, dtclab or vinlab file edited.
- Parallel work: HEAD moved during the session (`7ea9a514`..`fdf2b676`, T-AUD-727/728/753). Not touched.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + research + edit + verify | 2026-12-14T00:01:01Z | 2026-12-14T00:06:57Z | 6 | ABSENT |
