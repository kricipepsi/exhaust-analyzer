# T-AUD-232 — OBDLab docs O2 voltage band claims

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-232` (expected per `.go.txt` lane rule), `git status --porcelain` clean, `BASE=f38a2cf293e1fcdda1de5f833f0fddc00c141cdd`, `HLD_OBDLab.md` has 2 lines and `LLD_OBDLab.md` has 5 lines matching `0.50|0.51` (P4 before), and all preconditions printed `checked`.
(b) test fails for intended reason: `slice_check.py` for the 10 target claims exits non-zero with `SLICE FAIL open 10 of 10` (P1) before any edit; `gates.sh` passes baseline with `GATES OK 19` (P3).
(c) independently derived decisive expected value compared with test: `o2_normalizer.py` defines `_ZONE_RICH_BOUNDARY = 0.60`, `_LAMBDA_STOICH = 1.00` (`0.41–0.59 V`), `_LAMBDA_RICH = 0.95` (`0.60–0.90 V`), `_ZONE_MIN_VOLTAGE = 0.10`, and `_ZONE_MAX_VOLTAGE = 0.90`; updating the 2 HLD lines + 5 LLD lines removes all `0.50`/`0.51` lines (0 and 0, P4 after) and resolving/triaging all 10 slice claims + 3 non-slice claims yields `SLICE OK 10` (P2) and `GATES OK 19` (P3).
(d) no contradiction or missing decision prevents implementation: R1–R3 specify every doc replacement, `resync_register.py` invocation, and CSV ruling (`value`, `same_as`, `suspect` note).
(e) teach-back: Update the narrowband O2 voltage-band boundaries in `HLD_OBDLab.md` and `LLD_OBDLab.md` to match `o2_normalizer.py` (`0.41–0.59 V` / `0.60–0.90 V` / `_ZONE_RICH_BOUNDARY = 0.60`), resync `obdlab-docs`, and apply the R2–R3 rulings in `obdlab_docs_claims.csv`. Decisive checks are `slice_check.py` printing `SLICE OK 10` (P2), `gates.sh` printing `GATES OK 19` (P3), and `grep -c` printing `0` and `0` (P4 after).

## Assumptions worked past
- Lane rule (`T-AUD-232.go.txt`): working branch is `agy/T-AUD-232` instead of `fix/T-AUD-232`; `AUDIT_REPO=C:/4DApp/.agy/T-AUD-232` is prefixed on Cowork tools; no `git commit`/`push`/`switch`/`checkout` is run.

## Counts per ruling
- R1 (Doc edits + resync): 2 lines in `labs/obdlab/docs/HLD_OBDLab.md`, 5 lines in `labs/obdlab/docs/LLD_OBDLab.md`; `resync_register.py --apply` reported `moved 0 changed 7 gone 0 claims re-keyed 13`.
- R2 (Re-value in `obdlab_docs_claims.csv`): 7 claims (`RULED NOT_SAME`: 1 [`OD0188`]; `RESOLVED` slice: 3 [`OD0190`, `OD0328`, `OD0330`]; `RESOLVED` non-slice on edited lines: 3 [`OD0323`, `OD0339`, `OD0341`]).
- R3 (Clamp thresholds, `RULED TRIAGED`): 6 slice claims (`STUCK_LEAN`: 3 [`OD0192`, `OD0343`, `OD0542`]; `STUCK_RICH`: 3 [`OD0194`, `OD0345`, `OD0546`]).
- Total claims updated: 13 (10 slice + 3 non-slice).

## VERIFICATION GATE
- Baseline (before edits): Step 1 `SLICE FAIL open 10 of 10` (P1); Step 2 `GATES OK 19` (P3); `grep -c '0\.50\|0\.51'` `2` and `5` (P4 before).
- Step 1 (`slice_check.py OD0188 OD0190 OD0192 OD0194 OD0328 OD0330 OD0343 OD0345 OD0542 OD0546 | tail -1`): `SLICE OK 10` (P2, exit 0).
- Step 2 (`gates.sh | tail -1`): `GATES OK 19` (P3, exit 0).
- Step 3 (`grep -c '0\.50\|0\.51'` + `git status --porcelain`): `labs/obdlab/docs/HLD_OBDLab.md:0`, `labs/obdlab/docs/LLD_OBDLab.md:0` (P4 after); `git status --porcelain` lists only the touched files (`obdlab_docs_candidates.csv`, `obdlab_docs_claims.csv`, `HLD_OBDLab.md`, `LLD_OBDLab.md`, `T-AUD-232.md`; plus `RESULT_T-AUD-232.md` on finish).

## CODE REVIEW
- R1–R3 applied verbatim against `o2_normalizer.py` (`_ZONE_RICH_BOUNDARY = 0.60`, `_ZONE_MIN_VOLTAGE = 0.10`, `_ZONE_MAX_VOLTAGE = 0.90`).
- `obdlab_docs_claims.csv` written via `csv.DictWriter` preserving UTF-8 and `\n` line endings; `same_as` cleared on `OD0188` and `OD0339`; no out-of-scope files modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T23:58:15Z | 2026-12-07T23:59:32Z | 1.28 | ABSENT
