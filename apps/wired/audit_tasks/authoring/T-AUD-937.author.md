# T-AUD-937 — authoring sidecar (Windows Cowork, 2026-12-15, day, session 5)

Input: ledger row T-AUD-937 (restated at the T-AUD-936 review; operator priority 2026-12-15). Tier 3 (new
construction), headless Opus 5.5 medium (agy out; operator 2026-12-15 "still no agy proceed with opus"). Plan NONE:
a tool under audit_tasks, no app code changes. Survey: `C:/4DApp/recheck/scratch/survey_T-AUD-937.md`.

### Verified context ###
1. v6 CSV: 274 data rows, 69 columns (P1; survey item 1, 936 sidecar fact 1).
2. `gaslab`, `obdlab`, `wired` import under `C:/4DApp/.venv/Scripts/python.exe -I` (run at authoring: both
   `__file__` paths under `C:/4DApp/repo/labs`).
3. GasReading bounds `contracts.py` (`if not (0 <= self.hc <= 20_000):` ... nox 5_000); `lambda_measured` 0.5-2.0;
   GasReading has no lambda field (survey item 4).
4. `sample_validity`: triangle INVALID < 14.0 or > 18.0, EXTERNAL_O2_SUSPECT (17.5, 18], dilution `co+co2 > 6.0`
   (validity_gates.py, read at authoring).
5. OBDLab payload bounds: rpm 0-8000, coolant -40-140, trims -100.0-99.22, MAF 0-655.35, vacuum 0-255,
   normalized_obd_lambda 0.7-1.3; O2 volts 0-1.275 in `o2_normalizer.py` (survey item 7).
6. No GASLab or wired lambda tolerance exists; COMLab `_DEFAULT_LAMBDA_TOLERANCE = 0.05` (mid era mask) is the
   only code default (survey item 3).

### Rulings and the tradeoff that lost ###
- Import the GASLab formula and gates. Lost: an independent re-implementation (would catch a lab formula bug, but
  duplicates the formula that `test_brettschneider.py` already pins; the case audit must match the code the cases
  run against).
- Lambda tolerance 0.05 from the COMLab default. Lost: era-dependent 0.02/0.05/0.10 (needs the era per case; the
  check is a flag for the slice auditor, not a verdict).
- Two consistency checks only (C_CRANK on the code's 6 % dilution floor, C_NOFAULT). Lost: further domain
  consistency rules, each needing a new domain number with a primary source.
- Partial idle gas set is ABSENT, not FAIL (GASLab takes no 4-gas reading; T-AUD-852 ignores a blank high idle).

### Finding classified (not a row) ###
`labs/gaslab/gaslab/rule_engine.py:219` default `16.0` and `contracts.py` SampleValidity comments `[14, 16]` /
`(16, 18]` differ from the live 17.5 (ontology `sum_valid_max: 17.5`, passed at rule_engine.py:278). The default is
not reached on the live path: comment and dead-default drift, too small for a row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | test file is the deliverable; observable `<n> passed`, n >= 18 |
| step 2 | DEFERRED | script is the deliverable; P1 gives 274 rows |
| step 3 | DEFERRED | needs step 2 output |
| step 4 | DEFERRED | needs the script; CSV-001 is row 1 of v6 (survey item 1) |
| step 5 | RAN | `git status --porcelain` empty at authoring before this file |

### Exclusivity ###
apps/wired/audit_tasks/testcsv_v7/check_case.py and test_check_case.py only. Slices 938-955 start after acceptance.

### Progress hook ###
T-AUD-937: check_case.py — nine calculation checks per test case, 18+ tests, run over 274 v6 rows.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
