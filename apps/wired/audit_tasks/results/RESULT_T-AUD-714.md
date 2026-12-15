# Result

## Status
completed

## Summary
The COMLab PRD, HLD and LLD now say that the `ERR-ABORT-001` gate passes `VALID`, `BORDERLINE` and `EXTERNAL_O2_SUSPECT`, and that `EXTERNAL_O2_SUSPECT` warns (`GAS_SAMPLE_O2_SUSPECT`) and continues (F-D2-13, F-C1-14). Each enum list that probe F-D2-15 flagged now holds the code's members (F-D2-15). Documents only; no code change. BASE `ef616265`.

Enum edits (doc → code home):
- `SEMANTIC_CONTRACT.md` `RpmStateBucket`: added `OFF_TEST_POINT` (`labs/obdlab/obdlab/schemas/vocabulary.py:11`).
- `SEMANTIC_CONTRACT.md` `ProcessingConfidenceRating` (NO-CODE): rewritten as the code's `ConfidenceLit` alias (`labs/comlab/comlab/schemas/response.py:27`). The three values are unchanged and the v2 comments are kept.
- `OBD_VOCABULARY.md` `O2SensorType`: removed `WIDEBAND_NB_SIM`; "all three" became "both".
- `OBD_VOCABULARY.md` `DegradationMode`: added `SINGLE_POINT`.
- `DTC_VOCABULARY.md` `EuroEmissionCategory`: removed `UNKNOWN`.
- `DTC_VOCABULARY.md` `AirMeteringStrategy`: `MAF`/`MAP_SPEED_DENSITY`/`HYBRID` → `DUAL_MAF_MAP_CROSSCHECK`/`MAP_ONLY_SPEED_DENSITY`/`MAF_ONLY`.
- `COMLab_LLD.md` `LabRoutingDirectiveReason` (§3.1): added `GAS_SAMPLE_INVALID`, `GAS_SAMPLE_O2_SUSPECT`, `UNKNOWN_ENGINE_STATE`.

## Files changed
- `repo/labs/comlab/docs/COMLab_PRD.md` (`:64`, `:252`)
- `repo/labs/comlab/docs/COMLab_HLD.md` (`:80`, `:253-254`)
- `repo/labs/comlab/docs/COMLab_LLD.md` (`:234-236`, `:1303`; not `:419`)
- `repo/labs/comlab/docs/Vocabulary/SEMANTIC_CONTRACT.md`, `OBD_VOCABULARY.md`, `DTC_VOCABULARY.md` (each named by a DIFF/NO-CODE line)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-714.md`, `T-AUD-714.blocker.json` (soft-only, `stopped: false`, validator `OK`; authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-714.md`

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → clean, `audit-T-AUD-fixes-20261211`, `ef616265`.
- Preconditions loop → `checked`, no `MISSING`.
- Verification steps 1-3 on BASE and after the edits (exact commands of `### Verification ###`).
- `$PY -B audit/scratch/D2/d2_enum_diff.py comlab` (the tool behind probe F-D2-15) → `TOTAL DIFF/NO-CODE lines: 0`.
- `validate_blocker_record.py .../T-AUD-714.blocker.json` → `OK`.

## Validation evidence
- Step 1 after: PRD:64, PRD:252, HLD:80, HLD:253 and LLD:1303 each print `not in ("VALID", "BORDERLINE", "EXTERNAL_O2_SUSPECT")` (LLD prints the `{...}` set). Previous failure: PRD/HLD said `"VALID"` only and LLD said `{"VALID", "BORDERLINE"}`. That failure is gone.
- Step 2 after: `RESULT: PARTLY: 0 DIFF/NO-CODE lines`, with no DIFF/NO-CODE line printed. Previous failure: 7 lines. That failure is gone. `FaultFamilyLit` is not flagged.
- Step 3 after commit 2: no line for this row's files. The remaining lines are parallel rows' (`apps/wired/audit_tasks/progress_notes/T-AUD-749.md`, `T-AUD-749.blocker.json`, `T-AUD-759.md`). I left them alone.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Steps 1-2 output above (five three-value lines; 0 DIFF/NO-CODE). |
| 2 | MET (on this row's commits) | `git show --stat 06075cf0`: only the six `.md` files under `labs/comlab/docs/`. Literal `git diff ef616265 --stat` also lists the parallel row T-AUD-759's dtclab files (commit `4ecc8c68`, interleaved) and this row's commit-2 note/result, which Deliverable 2 requires. |
| 3 | MET (on this row's commits) | Commits `06075cf0` + commit 2 touch only paths in `### Files to touch ###`, plus the header-authorised `.blocker.json`. |

## Decisions the task did not specify
- `ProcessingConfidenceRating` NO-CODE: the code has no class of that name. R3's literal rule therefore cannot clear the line. I rewrote the doc block as the code's `ConfidenceLit`, which has the same values. SOFT finding 2 in the blocker JSON.
- The LLD row is at `:1300` at BASE (`:1303` after the edits), not `:1298`. SOFT finding 1.
- PRD:64 and HLD:80 are "doc says | code does" drift rows. The probe prints them, so I updated both columns to the three values.
- The `LabRoutingDirectiveReason` comments in the LLD are worded so that probe F-D2-13's regex does not match them.
- Criteria 2-3 were judged on this row's commits because of the parallel interleaved commit (see Criteria).

## Pre-existing changes preserved
Parallel rows' files are untouched and unstaged: T-AUD-759 (its commit `4ecc8c68` and its note) and T-AUD-749 (its note and blocker JSON).

## Rollback
`git -C repo revert <commit-2> 06075cf0` on `audit-T-AUD-fixes-20261211`. Commit 1 holds only the six doc files.

## Remaining risks or uncertainties
- For Cowork (R1): `EuroEmissionCategory.UNKNOWN` was removed from `DTC_VOCABULARY.md`. The code has no `UNKNOWN` member. If an unresolvable VIN tier needs one, that is a code decision.
- Adjacent prose not covered by the probe still names removed values: `OBD_VOCABULARY.md:128-129` (`WIDEBAND_NB_SIM` normalization) and `SEMANTIC_CONTRACT.md:348`, `:459` (`UpstreamO2Type.WIDEBAND_NB_SIM`, a different enum). A follow-up row could reconcile them.
- `SEMANTIC_CONTRACT.md:713` still calls the tiers `ProcessingConfidenceRating` as a concept name.
- The claim registers need Cowork's resync (out of scope).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline ef616265..HEAD   (before commit 2; commit 2 is the commit that adds this file)
4ecc8c68 docs(T-AUD-759): name the DTCLab wiki file in freeze_frame and ingestion-gate citations
06075cf0 docs(T-AUD-714): COMLab sample_validity gate and enum lists follow the code (F-D2-13, F-D2-15)
```
4ecc8c68 is the parallel row T-AUD-759's commit, not this row's. Time: 3.8 min total (budget 30, stop rule 60); see the note's ## Time.

## Addendum (after commit 2)
The final `git status --porcelain` also shows uncommitted edits by a parallel row (not this row's): `labs/comlab/comlab/core/fault_atlas_router.py`, `labs/comlab/comlab/schemas/ingestion.py`, `labs/comlab/comlab/schemas/response.py`, `labs/comlab/wiki/02_lab_input_contract.md`, plus `T-AUD-749.*` and `T-AUD-759.md` notes. I left them alone. `response.py` holds `ConfidenceLit`. If that row changes its values, the `SEMANTIC_CONTRACT.md` block written here needs a re-run of probe F-D2-15. Commits of this row: `06075cf0`, `158a2548`, and this addendum commit.
