# T-AUD-714 progress note

BASE = `ef616265` on `audit-T-AUD-fixes-20261211`. First action: `git status --porcelain` printed nothing; preconditions printed `checked`, no `MISSING`.

## Baseline (Verification steps 1-2 on BASE)

Step 1 (`F-D2-13.py`):
```
labs/comlab/docs/COMLab_PRD.md:64: | §4.2 `ERR-ABORT-001` fires on `sample_validity != "VALID"` | `validity not in ("VALID", "BORDERLINE")` ...
labs/comlab/docs/COMLab_PRD.md:252: | Sample validity (final guard) | `gas_lab_output.sample_validity != "VALID"` ...
labs/comlab/docs/COMLab_HLD.md:80: | §4 step 3: `sample_validity == "VALID"` else `ERR-ABORT-001` | `validity not in ("VALID", "BORDERLINE")` ...
labs/comlab/docs/COMLab_HLD.md:253: - `gas_lab_output.sample_validity == "VALID"` else `ERR-ABORT-001`.
labs/comlab/docs/COMLab_LLD.md:1300: | `ERR-ABORT-001` | A.3 | `gas_lab_output.sample_validity not in {"VALID", "BORDERLINE"}` ...
labs/comlab/comlab/core/lab_pipeline_aggregator.py:347: if validity not in ("VALID", "BORDERLINE", "EXTERNAL_O2_SUSPECT"):  # O2-suspect: warn but continue (F-C1-14)
```
Step 2 (`F-D2-15.py`): 7 lines:
```
DIFF    SEMANTIC_CONTRACT.md:462 RpmStateBucket only_code=['OFF_TEST_POINT']
NO-CODE SEMANTIC_CONTRACT.md:521 ProcessingConfidenceRating (3 values)
DIFF    OBD_VOCABULARY.md:122 O2SensorType only_doc=['WIDEBAND_NB_SIM']
DIFF    OBD_VOCABULARY.md:320 DegradationMode only_code=['SINGLE_POINT']
DIFF    DTC_VOCABULARY.md:452 EuroEmissionCategory only_doc=['UNKNOWN']
DIFF    DTC_VOCABULARY.md:462 AirMeteringStrategy doc MAF/MAP_SPEED_DENSITY/HYBRID vs code DUAL_MAF_MAP_CROSSCHECK/MAP_ONLY_SPEED_DENSITY/MAF_ONLY
DIFF    COMLab_LLD.md:223 LabRoutingDirectiveReason only_code=['GAS_SAMPLE_INVALID','GAS_SAMPLE_O2_SUSPECT','UNKNOWN_ENGINE_STATE']
```

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `ef616265`; all precondition paths exist.
- (b) Probes fail for the intended reason: step 1 lines state VALID only (PRD, HLD) or VALID+BORDERLINE (LLD); step 2 prints 7 DIFF/NO-CODE lines, none is `FaultFamilyLit`.
- (c) Independent expected value: `lab_pipeline_aggregator.py:347` passes exactly {VALID, BORDERLINE, EXTERNAL_O2_SUSPECT}; `:186` emits `GAS_SAMPLE_O2_SUSPECT` (the warning). Each enum's code members read directly from the code file the probe names; after edits, step 2 must print 0 lines.
- (d) No contradiction blocks work; two SOFT findings (stale LLD line, NO-CODE rule) are recorded below and in `T-AUD-714.blocker.json` (validator `OK`, `stopped: false`).
- (e) Teach-back: edit the PRD, HLD and LLD so each `sample_validity` gate line names the three passing values and says `EXTERNAL_O2_SUSPECT` warns and continues, and edit each doc enum list the probe flags to the code's members. The decisive checks are probe F-D2-13 (every printed doc line names three values) and probe F-D2-15 (no DIFF/NO-CODE line).

## Assumptions worked past
- SOFT (a): task cites LLD `:1298`; the ERR-ABORT-001 row is at `COMLab_LLD.md:1300` (settled by the F-D2-13 baseline output). Edited the row at 1300.
- SOFT: `ProcessingConfidenceRating` (NO-CODE) has no enum in code; the same three values live in `ConfidenceLit` (`comlab/schemas/response.py:27`), the type of `ExecutionMeta.processing_confidence_rating`. Values already match, so R3's "edit the list to the code's members" changes nothing; I rewrite the doc block as the `ConfidenceLit` alias the code uses (keeping the v2 comments), and leave the prose mention at `SEMANTIC_CONTRACT.md:713` as the field-tier concept name. Reviewer can revert from the diff.
- `EuroEmissionCategory.UNKNOWN` is removed from `DTC_VOCABULARY.md` per R3; per R1 it is reported in the RESULT, not added to code.
- PRD:64 and HLD:80 are "doc says | code does" drift rows; they are matched by probe step 1, so both columns are rewritten to the three values.
- Criteria 2-3 name `git diff $BASE --stat`. On this shared branch that command also lists the files of the parallel row T-AUD-759 (commit `4ecc8c68`, dtclab files, interleaved after mine). It also lists this row's note and result after commit 2, and criterion 2 ("only `.md` under `labs/comlab/docs/`") cannot cover those. I judge criteria 2-3 on this row's own commits (`git show --stat 06075cf0` and the commit 2 hash).
- In step 1 two comments I first wrote in the LLD `LabRoutingDirectiveReason` block (`sample_validity == INVALID`, `== EXTERNAL_O2_SUSPECT`) matched the probe regex and did not name the three values. I reworded them to `gas sample INVALID` / `gas sample EXTERNAL_O2_SUSPECT` before commit 1, and kept the meaning.

## VERIFICATION GATE
- Step 1 (`F-D2-13.py`): prints PRD:64, PRD:252, HLD:80, HLD:253, LLD:1303. Each states `("VALID", "BORDERLINE", "EXTERNAL_O2_SUSPECT")` (or the `{...}` set). Before the edits, PRD/HLD printed VALID only and the LLD printed VALID+BORDERLINE. The RESULT line is the probe's fixed string. PASS.
- Step 2 (`F-D2-15.py`): `RESULT: PARTLY: 0 DIFF/NO-CODE lines`. There are no DIFF/NO-CODE lines (the baseline had 7). `FaultFamilyLit` is not flagged. The direct run of `d2_enum_diff.py comlab` prints `TOTAL DIFF/NO-CODE lines: 0`. PASS.
- Step 3 (`git status --porcelain`): after commit 2, no line for this row's files. The remaining lines belong to parallel rows (`T-AUD-749.*`, `T-AUD-759.md`). PASS.
- No code changed, so no pytest, ruff or pyright run applies (R4: docs only).

## CODE REVIEW
- Diff reviewed with `git diff -U0 -- labs/comlab/docs`. Each new enum member is copied from the code file the probe names. The validity wording matches `lab_pipeline_aggregator.py:347`, and the O2-suspect warning matches `:186` (`GAS_SAMPLE_O2_SUSPECT`). No code, probe or register changed. `COMLab_LLD.md:419` (`FaultFamilyLit`) is untouched.
- Left as found (adjacent, outside the probe lists): the prose at `OBD_VOCABULARY.md:128-129` still describes `WIDEBAND_NB_SIM`. `SEMANTIC_CONTRACT.md:348`/`:459` (`UpstreamO2Type`) also keep `WIDEBAND_NB_SIM`. These are reported in the RESULT.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + edits + verification | 2026-12-14T00:22:08Z | 2026-12-14T00:25:01Z | 2.9 | ABSENT |
| note, result, commit 2 | 2026-12-14T00:25:01Z | 2026-12-14T00:25:57Z | 0.9 | ABSENT |
| total | 2026-12-14T00:22:08Z | 2026-12-14T00:25:57Z | 3.8 | ABSENT |
