# T-AUD-675 progress note — logic audit, DTCLab

## Readiness challenge
- (a) Starting state: `git status --porcelain` shows only the parallel row T-AUD-674 (`?? apps/wired/audit_tasks/progress_notes/T-AUD-674.md`, `?? audit/logic_20261213/areas/T-AUD-674.md`, `?? audit/logic_20261213/probes/T-AUD-674/`); branch `audit-T-AUD-fixes-20261211`; BASE `5b2f3e45`; `check_area.py T-AUD-675 --list | wc -l` = `10`; `wc -l` total 1221 (P1). P2 grep = 7. Preconditions printed `checked`, no `MISSING`. Matches.
- (b) "Test fails for intended reason": before the area file exists, step 1 would print `ERROR no area file ...` and exit 1 (checker `check()` first branch). The red demo (step 2) deletes the first `## Modules read` row and must print `ERROR missing module`.
- (c) Independent decisive value: 10 in-scope modules from `wc -l` over `--list` (1221 lines) = the `10 modules read` the OK line must print; defect count `<d>` is my own (5 rows, 5 probes, derived from scratch experiments under `C:/4DApp/recheck/scratch/T-AUD-675/`).
- (d) No contradiction. Pinned values were measured on `b2f3636c`; tip is `5b2f3e45`. `git diff --stat b2f3636c HEAD -- labs/dtclab` is empty, so P1 still holds (SOFT, recorded below).
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-675.md`, which records a full read of the 10 DTCLab modules, rules leads L1..L2, and lists each logic defect with a probe under `probes/T-AUD-675/`. The decisive check is `check_area.py T-AUD-675` printing `OK area T-AUD-675: 10 modules read, ...` with exit 0, and the red copy printing `ERROR missing module` with exit 1.

## Assumptions worked past
- Base drift `b2f3636c` -> `5b2f3e45`: no change under `labs/dtclab` (command above), so P1 holds. SOFT, no blocker JSON needed (not a stop: the First action names no sha to match).
- `labs/dtclab/dtclab/config/routing_tag_map.yaml` is in the DTCLab directory but not in the checker's `.py` scope. A defect there goes under `## Out-of-scope leads` (no owning row; Cowork assigns).
- `ranking.py` and `family_map.py` have no production caller (`grep -rn "classify_top3\|rank_candidates\|families_for_tags" apps labs/comlab` finds none). A defect there is reachable only by a direct call, so it is MEDIUM at most (R4).
- Scratch experiments live in `C:/4DApp/recheck/scratch/T-AUD-675/` (outside the clone).
- Tip moved during the row: `5b2f3e45` -> `dbee4258` (commits `7dab60fa` register resync, `dbee4258` T-AUD-674 area file). `git diff --stat 5b2f3e45 HEAD -- labs/dtclab audit/logic_20261213/check_area.py audit/logic_20261213/CHARTER.md` is empty. Criterion 4's `git diff $BASE --stat` therefore lists 25 paths of those parallel commits and none of this row (`git diff 5b2f3e45 --name-only | grep -c T-AUD-675` = 0); this row's files are untracked.
- No commit: the Deliverables name no commit and Verification step 3 expects "this row's files, or nothing after the lane commit". I leave the lane commit to Cowork, as for T-AUD-674.

## Signatures read (public surface)
- `DataFusionSanitizer(dna_view: DtcLabDnaView | None = None)`; `.sanitize(raw_dtcs: dict[str, list[str]], raw_freeze_frame: dict[str, Any], raw_mode06: dict[str, float], *, codes_cleared=False, active_mil=False, mil_flashing=False) -> DTCLabPayload`; raises `DTCFormatError`, `FreezeFrameIncompleteError`, `ValueError` (MID key), pydantic `ValidationError`.
- `evaluate_monitor(mid_key, margin_pct, dictionary_path, *, monitor_incomplete=False, euro_emission_category=None) -> Mode06MonitorResult`.
- `rank_candidates(payload, *, dna_view=None) -> list[CandidateScore]`; `classify_top3(...) -> list[tuple[str, float]]`.

## Findings (detail in the area file)
- D1 MEDIUM class 4 — permanent codes never routed (`data_fusion_sanitizer.py:114`).
- D2 MEDIUM class 1 — ranking bypasses the HIGH hardware gate (`ranking.py:265`).
- D3 LOW class 4 — Euro category never forwarded to Mode $06; MONITOR_ABORTED dead (`data_fusion_sanitizer.py:107`).
- D4 MEDIUM class 6 — historical context classified with no DTC stored (`data_fusion_sanitizer.py:98`).
- D5 MEDIUM class 6 — NaN margin classifies PASSED (`mode06_evaluator.py:46`).
- Severity basis: on era3_014, routing permanent codes (monkeypatched mapper) left the verdict NF-001 0.93 for P0171, P0420, P0300, P0011, P0507 (`C:/4DApp/recheck/scratch/T-AUD-675/exp2.py`), so D1 is not HIGH. Not tried: other corpus cases.

## VERIFICATION GATE
- Step 1: `OK area T-AUD-675: 10 modules read, 5 defects (5 reproduced, 0 unreproduced)`, `exit=0`. Previous failure (`ERROR no area file`) absent.
- Step 2: `ERROR missing module labs/dtclab/dtclab/__init__.py`, `exit=1` (red demo on `C:/4DApp/recheck/scratch/T-AUD-675_red.md`).
- Step 3: `git status --porcelain` shows this row's `areas/T-AUD-675.md`, `probes/T-AUD-675/`, `progress_notes/T-AUD-675.md` (and the RESULT after it is written), plus parallel row T-AUD-676 (`progress_notes/T-AUD-676.md`, `areas/T-AUD-676.md`, `probes/T-AUD-676/`), left alone.
- Each probe run alone from `C:/4DApp/repo`: D1..D5 print `REPRO D<n> ...`, exit 0.

## CODE REVIEW
- Probes: stdlib plus app packages only; no file write, no network; `py -m ruff check audit/logic_20261213/probes/T-AUD-675/` -> `All checks passed!`.
- Each probe tests the defect condition itself and prints `NOREPRO` / exits 1 when the code is fixed (D1: permanent tags non-empty; D2: no catalyst candidate or tag present; D3: era kwarg forwarded; D4: context UNKNOWN or codes present; D5: state not PASSED or raise — note a raise makes D5 exit non-zero with a traceback, which is still red-to-green for the checker).
- D1/D4 call `wired.composition._run_dtclab` (the S6 path `diagnose` uses) with the era3_014 S1 `dtc` group, which `build_diagnose_payload` produced.
- No edit outside Files to touch (R7).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-14T11:00:03Z | 2026-12-14T11:05:25Z | 5.37 | ABSENT |
