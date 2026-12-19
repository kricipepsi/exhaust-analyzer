# T-AUD-704 progress note

## Baseline

Start clock (UTC): `2026-12-19T18:53:25Z`.

- `git status --porcelain`: empty
- `git branch --show-current`: `agy/T-AUD-704` (expected per lane rules)
- `git rev-parse --short HEAD` (`BASE`): `0dc72776`
- Preconditions: `checked` (no `MISSING` line)
- Python import check:
  - `vinlab.__file__` -> `C:\4DApp\.agy\T-AUD-704\labs\vinlab\vinlab\__init__.py`
  - `obdlab.__file__` -> `C:\4DApp\.agy\T-AUD-704\labs\obdlab\obdlab\__init__.py`
  - `gaslab.__file__` -> `C:\4DApp\.agy\T-AUD-704\labs\gaslab\gaslab\__init__.py`
  - `comlab.__file__` -> `C:\4DApp\.agy\T-AUD-704\labs\comlab\comlab\__init__.py`
- Verification baseline on `BASE` (`0dc72776`):
  - Step 1 (probe F-C6-6): `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 430` (matches P1)
  - Step 2 (vinlab): `452 passed, 8 skipped in 11.73s` (matches P2)
  - Step 3 (obdlab): `675 passed in 2.16s` (matches P2)
  - Step 4 (gaslab): `672 passed, 1 skipped, 5 deselected in 36.76s` (matches P2)
  - Step 5 (harness fast): `60 passed, 1 skipped, 2 deselected in 89.21s (0:01:29)` (rewrote tracked `T-TH-1_boundary_report.md` and `T-TH-2_overlap_report.md`; restored via `git restore`)

## Readiness

(a) Starting state matches task: clean worktree, branch `agy/T-AUD-704` (per lane rules), BASE `0dc72776`, preconditions `checked`, probe P1 (`431; WIDEBAND_AFR: 430`) and suites P2 (`452 passed, 8 skipped`, `675 passed`, `672 passed, 1 skipped`) match pinned values.
(b) Test fails for intended reason: `derive_upstream_o2_type` in `labs/vinlab/vinlab/overlay/switches.py` returned `WIDEBAND_AFR` for `year >= 2001 and fuel_delivery in {"GDI", "PORT_INJECTION"}` with no hint, causing decisive NEW tests `(2005, "PORT_INJECTION", "")` and `(2010, "PORT_INJECTION", "")` to fail on `BASE` while the three PIN cases passed (`2 failed, 3 passed in 0.35s`).
(c) Independently derived decisive expected value: per R1/P3, with no `o2_type_hint`, `GDI` returns `WIDEBAND_AFR` from `year >= 2001` and `PORT_INJECTION` returns `WIDEBAND_AFR` only from `year >= 2011`; therefore `PORT_INJECTION` for years 2001–2010 (including 2005 and 2010) falls through to `UpstreamO2Type.NARROWBAND`, while `(2005, "GDI", "")`, `(2011, "PORT_INJECTION", "")`, and `(2005, "PORT_INJECTION", "WB")` return `UpstreamO2Type.WIDEBAND_AFR`.
(d) No contradiction or missing decision prevents implementation (see Assumptions worked past below regarding the duplicated block in the task file).
(e) Teach-back: Narrow the no-hint wideband default in `labs/vinlab/vinlab/overlay/switches.py::derive_upstream_o2_type` so `PORT_INJECTION` without a hint defaults to `WIDEBAND_AFR` only from 2011 onward (keeping `GDI` from 2001 and explicit `WB`/`NB` hints unchanged), add the five R2 unit tests, and apply the R3 re-pins. Decisive check: the two decisive R2 tests fail on `BASE` and pass after R1, probe `F-C6-6.py` keeps 431 dated decodes with `WIDEBAND_AFR` strictly below 431, vinlab passes `457 passed, 8 skipped`, and obdlab/gaslab/harness stay green with no regressions.

## Assumptions worked past

- The task file `apps/wired/audit_tasks/T-AUD-704_logic_fix_pfi_upstream_o2_narrowband_704(2).md` contains a duplicated mid-file block (lines 68–114) whose repeated R3 omits `test_renault_2002_petrol` and the three golden JSON fixtures. The first R3 (lines 56–68) matches `### Files to touch ###` (lines 147–156), which explicitly authorizes all three R3 parts `(a)`, `(b)`, and `(c)`. Following the complete R3(a)–(c).
- Per `T-AUD-704.go.txt`, git commits are skipped in this worktree (Cowork commits on promotion); the three R3 re-pin groups are recorded as soft `SCOPE` findings in `apps/wired/audit_tasks/progress_notes/T-AUD-704.blocker.json`.

## Red gate on BASE (`0dc72776`, before editing `switches.py`)

Command: `pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_704_pfi_o2_default.py` (from `labs/vinlab`):
- `FAILED tests/unit/test_t_aud_704_pfi_o2_default.py::test_pfi_2005_no_hint_defaults_to_narrowband` — `AssertionError: assert <UpstreamO2Type.WIDEBAND_AFR: 'WIDEBAND_AFR'> == <UpstreamO2Type.NARROWBAND: 'NARROWBAND'>`
- `FAILED tests/unit/test_t_aud_704_pfi_o2_default.py::test_pfi_2010_no_hint_defaults_to_narrowband` — `AssertionError: assert <UpstreamO2Type.WIDEBAND_AFR: 'WIDEBAND_AFR'> == <UpstreamO2Type.NARROWBAND: 'NARROWBAND'>`
- 3 PIN tests passed (`2 failed, 3 passed in 0.35s`).

## Implementation

- **R1 (`labs/vinlab/vinlab/overlay/switches.py`):** Updated `derive_upstream_o2_type` no-hint branch to `(fuel_delivery == "GDI" and year >= 2001) or (fuel_delivery == "PORT_INJECTION" and year >= 2011)` with one-line comment citing P3 (answer 31, T-AUD-704). Kept `WB`/`NB` hint branches first and unchanged; changed nothing else in the file.
- **R2 (`labs/vinlab/tests/unit/test_t_aud_704_pfi_o2_default.py`):** Created 5 unit tests covering (a) 2005 PFI no-hint -> NARROWBAND, (b) 2010 PFI no-hint -> NARROWBAND, (c) 2005 GDI no-hint -> WIDEBAND_AFR, (d) 2011 PFI no-hint -> WIDEBAND_AFR, (e) 2005 PFI WB hint -> WIDEBAND_AFR.
- **R3(a) (`labs/vinlab/tests/unit/test_switches.py`):** Renamed `test_post_2001_injected_petrol_defaults_to_wideband` to `test_post_2001_injected_petrol_defaults_to_narrowband` and re-pinned assertion to `UpstreamO2Type.NARROWBAND`.
- **R3(b) (`labs/vinlab/tests/unit/test_decoder.py`):** Re-pinned `TestValidDecodes::test_renault_2002_petrol` (`upstream_o2_type == "NARROWBAND"`) and `TestO2NarrowbandHint` (`derive_upstream_o2_type(2005, "PORT_INJECTION", "") == O.NARROWBAND`).
- **R3(c) (`labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1357K0F17697151.json`, `VF1BB0FCF23935016.json`, `VF1CB05CF25935016.json`):** Changed only `upstream_o2_type` from `"WIDEBAND_AFR"` to `"NARROWBAND"`.
- Soft `SCOPE` findings for R3(a)–(c) recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-704.blocker.json` (`stopped: false`).

## VERIFICATION GATE

Run from `C:\4DApp\.agy\T-AUD-704` with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH=C:/4DApp/.agy/T-AUD-704/labs/vinlab;C:/4DApp/.agy/T-AUD-704/labs/obdlab;C:/4DApp/.agy/T-AUD-704/labs/gaslab;C:/4DApp/.agy/T-AUD-704/labs/comlab;C:/4DApp/.agy/T-AUD-704/harness`:

- Inner loop checks (`py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`): all exit 0, 0 errors, 0 warnings.
- Step 1 (probe `F-C6-6.py`):
  - Base: `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 430`
  - After: `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 11` — **PASS** (same decode count 431; WIDEBAND_AFR 11 < 431)
- Step 2 (vinlab):
  - Base: `452 passed, 8 skipped in 11.73s`
  - After: `457 passed, 8 skipped in 13.21s` — **PASS** (P2 + 5 NEW tests, 0 failed/error)
- Step 3 (obdlab):
  - Base: `675 passed in 2.16s`
  - After: `675 passed in 2.39s` — **PASS**
- Step 4 (gaslab):
  - Base: `672 passed, 1 skipped, 5 deselected in 36.76s`
  - After: `672 passed, 1 skipped, 5 deselected in 35.51s` — **PASS**
- Step 5 (harness fast):
  - Base: `60 passed, 1 skipped, 2 deselected in 89.21s (0:01:29)`
  - After: `60 passed, 1 skipped, 2 deselected in 91.24s (0:01:31)` — **PASS** (0 failures; restored rewritten `T-TH-1_boundary_report.md` and `T-TH-2_overlap_report.md` via `git restore`)
- Step 6 (`git status --porcelain`): shows only the authorized paths in `### Files to touch ###` plus `T-AUD-704.blocker.json` (no commits run per lane rules; Cowork commits on promotion) — **PASS**.

## CODE REVIEW

- **Scope:** Only `switches.py`, the new R2 test file, R3(a)-(c) re-pins, and the progress note / blocker JSON / RESULT were touched. Out-of-scope files (`Vault/labs/vinlab/`, `decoder.py`, `04_horizon_eras.md`, `audit/` probes, `PROGRESS.md`) untouched.
- **Contracts & Provenance:** `switches.py` keeps explicit `WB`/`NB` hints first, narrows only the no-hint PFI threshold to `>= 2011` (keeping GDI `>= 2001`), and cites P3 (answer 31, T-AUD-704) directly above the branch.
- **Boundaries & Tests:** No cross-lab imports added; unit tests have no network access and cover both decisive cases and all three PIN cases.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-19T18:53:25Z | 2026-12-19T18:58:18Z | 4.9 | ABSENT (CLI session does not expose context %) |
