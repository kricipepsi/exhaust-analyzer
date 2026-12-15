# Result

## Status
completed

## Summary
I read the 15 lab contract modules in full against `CHARTER.md`, using the COMLab mirrors and the composition projections as reference (R1). All 22 mirrored enum pairs have equal member sets. The `GasLabPayload`, `DTCLabPayload`, `FreezeFrameRecord` and `Mode06MonitorResult` bounds equal their COMLab mirrors. The OBD and gas bounds equal the UI widget constants. Lead L1 is CONFIRMED on `OBDLivePayload`: D1 is `control_module_voltage_v` defaulting to 14.0 V (charter B5) and D2 is `fuel_system_status` being required where the mirror is Optional. Both are the schema half of T-AUD-674 D1/D2. Five LOW findings follow: a docstring that contradicts the mirror (D3), and four declarations with no reader (D4-D7). All 7 defects have a probe that prints `REPRO`. Four out-of-scope leads go to T-AUD-778 (3) and T-AUD-673 (1).

## Files changed
- `audit/logic_20261213/areas/T-AUD-779.md` (new)
- `audit/logic_20261213/probes/T-AUD-779/D1.py` .. `D7.py` (new, 7 files)
- `apps/wired/audit_tasks/progress_notes/T-AUD-779.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-779.md` (this file, new)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`), `git rev-parse --short HEAD` (`00648c3c`), `check_area.py T-AUD-779 --list | wc -l` (`15`); `wc -l` on the list gave `1611 total`. P2 `grep -c` gave `7`. Preconditions printed `checked`.
- Red state: `check_area.py T-AUD-779` printed `ERROR no area file ...` and `exit=1`.
- Scratch diffs, outside the clone: `C:/4DApp/recheck/scratch/t779_diff.py` (model/enum diff) and `t779_exp.py` (UI payload to `_run_obdlab`).
- The 7 probes, each run alone; `compile`, `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the probes.
- Verification steps 1-3 exactly as written in the task.

## Validation evidence
- Step 1: `OK area T-AUD-779: 15 modules read, 7 defects (7 reproduced, 0 unreproduced)`, `exit=0`. The previous decisive failure, `ERROR no area file`, is gone.
- Step 2: `ERROR missing module labs/dnalab/dnalab/models.py`, `exit=1`.
- Step 3 after the commit: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-778.md`, `?? audit/logic_20261213/areas/T-AUD-778.md` and `?? audit/logic_20261213/probes/T-AUD-778/`. These belong to the parallel row T-AUD-778 and I left them alone. This RESULT is committed in a second commit.
- Probe lint: ruff `All checks passed!` (both runs); pyright `0 errors, 0 warnings`.

Branch and log (taken after the first commit):
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 00648c3c..HEAD
26237102 audit(T-AUD-779): lab contract modules logic area file, 7 defects with probes, note
f361b40d T-AUD-775: accept (ledger)
b67ff07a audit(T-AUD-775): COMLab schema and rule files C-L logic area file, 8 defects with probes, result (committed by Cowork)
```
`f361b40d` and `b67ff07a` are Cowork's T-AUD-775 commits, which landed during this run. This row's commits are `26237102` and the RESULT commit that follows it.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK area T-AUD-779: 15 modules read, 7 defects (7 reproduced, 0 unreproduced)`, `exit=0` |
| 2 | MET | Step 2 prints `ERROR missing module labs/dnalab/dnalab/models.py`, `exit=1` |
| 3 | MET | `## Leads` rules L1 as CONFIRMED (D1, D2), with `file:line` for both the producer and the mirror (the reviewer confirms by reading) |
| 4 | MET | This row's commit `26237102` changes only Files-to-touch paths: `git diff --stat f361b40d 26237102` gives 9 files, all under `audit/logic_20261213/{areas,probes}/T-AUD-779` and the note. `git diff 00648c3c --stat` also lists the T-AUD-775 files that Cowork committed during the run; those are not this row's |

## Decisions the task did not specify
- Split with T-AUD-674: that row filed the translator and validator fills (`sensor_signal_translator.py:258`, `pid_ingestion_validator.py:222`) and named this row the owner of the schema half. D1 and D2 are located on `obdlab/schemas/payload.py` and cross-reference those rows instead of filing the fills again.
- D2 severity is MEDIUM, not HIGH. The `None` rejection is reachable only by a direct call; the verdict flip caused by the `CL` fill is already counted HIGH under T-AUD-674 D2.
- Declarations with no reader (D4-D7) are class 4, LOW (R4 "dead code"). Their probes prove "no reader" with a read-only scan of production `.py` files under `labs/` and `apps/`.
- D1 reproduces through `diagnose` with a `build_diagnose_payload` payload. The probe patches `LabPipelineAggregator.process` in-process to read the request; it writes no file.
- Not filed as defects, with the reason recorded in `## Modules read`: `VinDNA.from_json`/`_derive_horizon_from_euro(None) -> MODERN` and `VehicleDNA.from_json_payload` have no production caller, and `resolved_horizon` is always set by `decoder.py:742`. The `0.0`/`0` displacement and cylinder sentinels are mapped to `None` by `_build_metadata`, and GASLab reads neither field.
- The `WIDEBAND_NB_SIM` wideband calibration question is an out-of-scope lead (T-AUD-673), marked "domain value needs a source".

## Pre-existing changes preserved
None existed at the start (`git status --porcelain` was empty). The T-AUD-778 untracked files appeared during the run. I did not stage, edit or delete them.

## Rollback
`git -C repo revert <this row's commits>` on `audit-T-AUD-fixes-20261211`. The row adds files only, so the revert removes them. Scratch files under `C:/4DApp/recheck/scratch/` (`t779_diff.py`, `t779_exp.py`, `T-AUD-779_red.md`) are outside the clone.

## Remaining risks or uncertainties
- D4-D7 scan text for symbol names. A dynamic reader (`getattr` by string) would not be seen. None was found by grep.
- D1's verdict impact depends on `enable_vpwr_gate`, which is off by default. If it is turned on, 14.0 V still lies inside the band, so a real out-of-band rail can never be flagged while the voltage stays unmeasured.
- HEAD moved from `00648c3c` to `f361b40d` during the run. In-scope code is identical (`git diff --stat 00648c3c HEAD` on the in-scope paths is empty).
