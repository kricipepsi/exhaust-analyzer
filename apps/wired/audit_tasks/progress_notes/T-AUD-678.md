# T-AUD-678 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-678_logic_audit_vin_dna_symptom_678(3).md` (plan: NONE).

## Baseline (First action, 2026-12-14T11:07:56Z)

`git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `261c3ff7`. `check_area.py T-AUD-678 --list | wc -l` = `14`.
Preconditions: `checked`, no `MISSING` line.

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, 14 in-scope files, 1863 lines (`--list | tr -d '\r' | xargs wc -l`), as P1. BASE `261c3ff7` differs from the pinned-measurement sha `b2f3636c`; P1 still holds, so no stop.
- (b) Red state: `areas/T-AUD-678.md` does not exist, so `check_area.py T-AUD-678` cannot print the OK line (it reports the missing file) — the gate fails for the intended reason.
- (c) Decisive expected value, derived independently: the checker must report `14 modules read` (14 = `--list` count above); each reproduced defect's probe must exit 0 with a `REPRO D<n>` line. For L1, a direct `vinlab.decode("WDD1770441J098476")` gives `model_year=None`, `euro_emission_category=None`, `engine_displacement_liters=2.0` (from the `vds_engine_map.csv` row `MERCEDES-BENZ 17704 -> 260.920, 2.0 L, share 1.000`), `confidence=PARTIAL`, `resolved_horizon=HORIZON_LEGACY`: the charter lead values.
- (d) No contradiction prevents the work. Charter B2 (CHARTER.md:131) and VINLab wiki §10.8 (`10_decode_scope_rules.md:222`, "no model year -> HORIZON_LEGACY") disagree on L1; I record the defect against the charter invariant and name the wiki line, so the fix row decides which moves.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-678.md` (14 modules read, L1 ruled, defects with class/location/severity/probe) and one probe per reproduced defect under `probes/T-AUD-678/`. The decisive check is `check_area.py T-AUD-678` printing `OK area T-AUD-678: 14 modules read, ...` with exit 0, and the red demo printing `ERROR missing module` with exit 1.

## Assumptions worked past

- Severity experiments ran from a scratch script outside the clone (`C:/4DApp/recheck/scratch/T-AUD-678/sev.py`): it patches `vinlab.decode` output inside one process and calls `composition.diagnose` on `era3_014` (UI-form and corpus payloads). It writes no file.
- "Reachable" for the HIGH-confidence year-unknown VINs: I built VINs from a WMI of the brand + a `vds_engine_map.csv` 5-char VDS + `0` + year code `Z` (a `_YEAR_PASSTHROUGH` code) + serial. The UI accepts any 17-char VIN, so these are reachable inputs.

## Findings (summary)

L1 CONFIRMED (D1). Defects: D1 horizon LEGACY for year-unknown modern VIN (class 6, MEDIUM, probe); D2 downstream_o2_present=False for unknown year, also at HIGH (class 3, MEDIUM, probe); D3 upstream O2 year placeholder 2000 (class 3, MEDIUM, UNREPRODUCED: domain value needs a source); D4 HIGH confidence with model_year=None, DTC view dropped (class 6, MEDIUM, probe); D5 wiki §10.8 "stays EURO_1" vs code None (class 5, LOW, probe). Full table: `audit/logic_20261213/areas/T-AUD-678.md`.

## VERIFICATION GATE

- Step 1: `OK area T-AUD-678: 14 modules read, 5 defects (4 reproduced, 1 unreproduced)`, `exit=0`. The previous failure (no area file) is gone.
- Step 2 (red demo): `ERROR missing module labs/dnalab/dnalab/__init__.py`, `exit=1`.
- Step 3: `git status --porcelain` shows this row's 3 untracked paths (note, area file, probes dir) plus parallel-row T-AUD-723 paths (`M labs/gaslab/docs/BDD_GASLab.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-723.md`, `?? labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py`; the last two were later committed as `cd2ec4de`). Left alone.
- Probes: each of D1, D2, D4, D5 run alone prints `REPRO D<n> ...` and exits 0.
- `py -m ruff check` and `--select S` on the 4 probes: `All checks passed!`. pyright (1.1.410, venv interpreter): `0 errors, 0 warnings`.
- Criterion 4: `git diff 261c3ff7 --stat` lists 11 paths, none of this row: the parallel commits `9887a796`, `4ad34405`, `ece6a08a` (T-AUD-677) and `cd2ec4de` (T-AUD-723) landed on the shared branch during this session. This row's paths are untracked (no commit), so they are absent from that diff. `git diff 261c3ff7 HEAD --stat -- labs/vinlab labs/dnalab labs/symptomlab` is empty: the audited code did not change.

## CODE REVIEW

- Probes import only stdlib, `vinlab` and (D4) `wired.composition`; they write no file and open no network (vref.db is opened read-only by `lookup_engine_ref`). Each prints `NOREPRO` and exits 1 when its condition fails, so it turns green on a fix.
- D4 calls the private `composition._build_dtc_dna_view` to show the consumer effect; a rename in a fix row turns the probe into an error rather than a false REPRO (exit is non-zero).
- D5 reads the wiki sentence, so it is neutral on whether the wiki or the code moves.
- No engine, lab, UI, corpus, charter, checker or ledger file was edited (R7).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (read, probes, area file, verification) | 2026-12-14T11:07:56Z | 2026-12-14T11:14:07Z | 6 | ABSENT |
