# Result

## Status
completed

## Summary
Removed/rewrote all OBD G1 deleted-unit references in `labs/obdlab/docs/OBD_VOCABULARY.md` with plain-text `OBD G1 (2026-12-27)` removal lines citing their deleting rows (`T-AUD-1308`, `T-AUD-1355`, `T-AUD-1357`, `T-AUD-1359`), resolved all 13 `labs/obdlab/map/MAP.md` § 12 doc-drift rows (`drift 0` across OBDLab), regenerated `labs/obdlab/map/{MAP.md,map.json}`, and resynced the `obdlab-docs` claim register preserving every existing `claim_id`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-27T20:11:43Z` | `2026-12-27T20:14:24Z` | `2.7` | `ABSENT` |

## Files changed
- `labs/obdlab/docs/OBD_VOCABULARY.md` (MODIFY)
- `labs/obdlab/map/MAP.md` (MODIFY)
- `labs/obdlab/map/map.json` (MODIFY)
- `apps/wired/audit_tasks/labaudit/obdlab_docs_candidates.csv` (MODIFY)
- `apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` (MODIFY)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1376.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1376.md` (CREATE)

## Commands executed
- First action & preconditions check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks).
- Baseline Verification steps 1–4 with `PYTHONPATH` set to the worktree's lab folders and `PYTHONDONTWRITEBYTECODE=1`.
- `git log --oneline -1 -S <name> -- labs/obdlab/obdlab` and symbol presence checks in `labs/obdlab/obdlab` (and cross-lab checks for § 12 names).
- `audit/tools/lab_map.py obdlab` to regenerate `labs/obdlab/map/{MAP.md,map.json}`.
- `resync_register.py --register obdlab-docs --base d5984b9c` (dry run) and `--apply` (no `--drop-gone`).
- Register remapping and coverage addition (`C0994`/`OD0933`) plus `register.py check` and `register.py coverage` for `obdlab/docs`.
- Final Verification steps 1–5 via Git Bash with worktree `PYTHONPATH`.

## Validation evidence
- Step 1: *(no output)* (baseline: 4 `##` sections, 14 lines in `labs/obdlab/docs/OBD_VOCABULARY.md`).
- Step 2: `0` (baseline: `13`).
- Step 3: `492 passed in 1.11s` (baseline: `492 passed in 1.14s`).
- Step 4: `49 passed in 9.41s` (baseline: `49 passed in 9.54s`).
- Step 5: `git status --porcelain` shows only paths in `### Files to touch ###` (`obdlab_docs_candidates.csv`, `obdlab_docs_claims.csv`, `OBD_VOCABULARY.md`, `MAP.md`, `map.json`, `progress_notes/T-AUD-1376.md`; `results/RESULT_T-AUD-1376.md` created right after).
- Intermediate register checks: `CLAIMS OK obdlab/docs candidates 788 covered claims 927` and `COVERAGE OK obdlab/docs missing 0`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 printed no output (base: P1, 14 lines, 4 `##` sections); all removal/superseded lines carry `OBD G1 (2026-12-27)`. |
| 2 | MET | Verification step 2 printed `0` (base: P2, `13`). |
| 3 | MET | Verification step 3: `492 passed in 1.11s` (equal to base); Verification step 4: `49 passed in 9.41s` (all passed). |
| 4 | MET | No commits created per agy lane rules; `git status --porcelain` lists only paths in `### Files to touch ###`. |

## Decisions the task did not specify
- **§ 4.2 and § 12.4 headings:** Retained section headings with `(removed in OBD G1)` for section-number continuity; narrowband thresholds remain in § 12.1.
- **§ 12 doc-drift rows not deleted in OBD G1:** Corrected `upstream_o2_sensor_type` to OBDLab's live spelling `upstream_o2_type` (`labs/obdlab/obdlab/schemas/dna_view.py:49`). Removed backticks from retired v6 names (`stft_idle`, `ltft_idle`, `map_idle`), already-absent `fuel_trim_invalid`, COMLab token `perception_contradiction` (marked `(COMLab token)`), and unimplemented reference PIDs in § 16.1/§ 16.3 so reference tables and numeric claims (`OD0767`, `OD0832`, `OD0833`) stay intact without falsely attributing them to OBD G1.
- **Register remapping:** Re-pointed `C0737` (L110), `C0738` (L112), `C0746` (L146), `C0768`/`C0769` (L203), and `C0829`–`C0833` (L397); kept `auto=NON_DOMAIN` on claimless `C0830`; marked removed value claims `OD0691`, `OD0704`, `OD0764`, and `OD0765` as `NON_DOMAIN` with empty `value`/`same_as` and `RESOLVED OBD G1 (2026-12-27): ... removed (T-AUD-...)` matching `OD0067`; appended `C0994`/`OD0933` (`NON_DOMAIN`) for the new § 5.2 removal line (L186).
- **Register resync base and git lane:** Ran `resync_register.py` with `--base d5984b9c` without committing (per agy lane rules).

## Pre-existing changes preserved
None (`git status --porcelain` was clean at `ccf4f8cc`).

## Rollback
No commits were created on `agy/T-AUD-1376`. Cowork can revert any file with `git restore <path>` (and remove untracked note/result files).

## Remaining risks or uncertainties
- None for OBDLab. Note that `upstream_o2_sensor_type` remains the VINLab spelling (`labs/vinlab/vinlab/schemas/vocabulary.py:126`), and `perception_contradiction` remains a live COMLab token (`labs/comlab/comlab/core/lab_pipeline_aggregator.py:30`).
- No git branch/log paste included per agy lane rules.
