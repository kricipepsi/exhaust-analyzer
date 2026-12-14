# T-AUD-677 progress note: logic audit, area `apps/ui/ui_payload.py`

## Readiness
- (a) Starting state matches: `git status --porcelain` shows only the parallel row T-AUD-675's 3 untracked paths. Branch `audit-T-AUD-fixes-20261211`. BASE `5ac76c43` (P1 was pinned on `b2f3636c`; `git diff --stat b2f3636c HEAD -- apps/ui/ui_payload.py` is empty, so P1 still holds). `--list | wc -l` = 1, and `wc -l apps/ui/ui_payload.py` = 1468 (P1). The preconditions print `checked` with no `MISSING` line.
- (b) The test fails for the intended reason: before the area file exists, step 1 must print `ERROR no area file`. Each probe prints `REPRO` only while the defect shows.
- (c) Decisive expected values, derived by hand before the probes ran: L1 `triage` key present for a selected symptom (CHARTER B1), observed absent. L2 `stored_dtc_count=3` -> `int 3`, and `km_since_clear=1186` -> `int 737` (1186/1.609344 = 736.94), observed `float`. L3 `era1_005`: MF-001 sibling confidence is 0.951 on the corpus payload and 1.0 with the UI tag (CHARTER `## Trace deviations`).
- (d) No contradiction or missing decision prevents the work. The task is read-only on the app, and every write is in `### Files to touch ###`.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-677.md`. It records the full read of `apps/ui/ui_payload.py`, rules on L1..L3, and lists each defect with a probe that prints `REPRO`. The decisive check is `check_area.py T-AUD-677`, which prints the `OK area` line and exits 0. The red demo then shows `ERROR missing module` on a copy with the module row removed.

## Assumptions worked past
- R3 reachability for L1: `app.py:434` shows the symptom expander only when `dna_module` is ticked. The drop is therefore reachable only by a direct `build_diagnose_payload` call, so R4 gives MEDIUM. I record the app.py gate as an out-of-scope lead for T-AUD-780.
- L3 expected behaviour: the source is `labs/comlab/comlab/config/symptom_prior.yaml`. Its header says a prior is applied only for a non-blank tag, and the 90 % purity was measured on tagged rows. The second source is the v7 corpus: 250 of 307 rows with the tier pair (`rough_idle_shudder`, `constant_vibration_shudder`) are blank. This is a count from the repo, not an invented domain value.

## Work
- I read `apps/ui/ui_payload.py` in full (lines 1-1468). I read these as reference only: `app.py` widget gates (`:328-424`, `:425-436`, `:548-568`, `:622-632`, `:745-752`), `composition.validate_triage` and `_symptom_without_vin` (`:292-322`), `load_corpus.row_to_raw_inputs`, and the `symptom_prior.yaml` header.
- Corpus count (the L3 evidence): `csv.DictReader(cases_petrol_v7.csv)` gives 314 rows. The pair (`rough_idle_shudder`, `constant_vibration_shudder`, `running`) has 250 blank tags and 57 `running_rough`.
- Candidates I ruled out: `load_state="idle"` makes triage `{load_state: idle}` with no symptom, but `validate_triage` and `_symptom_without_vin` treat an incomplete triage as absent, so it is harmless. km->miles rounding with whole-km input (`step=1`) cannot cross the 200-mile threshold early (321 km -> 199). `distinct_family_siblings`, `routing_notices` and the banner helpers match their docstrings.
- Mid-run, Cowork committed T-AUD-675 and T-AUD-676 (`bc0f307c`, `ca408402`, `261c3ff7`), and HEAD moved to `261c3ff7`. `git diff --stat 5ac76c43 261c3ff7 -- apps/ui apps/wired` is empty, so the code I audited is unchanged.

## VERIFICATION GATE
- Step 1: `OK area T-AUD-677: 1 modules read, 5 defects (5 reproduced, 0 unreproduced)`, `exit=0`.
- Step 2 (red demo): `ERROR missing module apps/ui/ui_payload.py`, `exit=1`.
- Step 3: `git status --porcelain` before the commit showed only this row's 3 paths. After commit `9887a796`, only the note and the RESULT stay untracked.
- Probes D1..D5, each run alone: `REPRO D<n>` and exit 0. The previous decisive failure (`ERROR no area file`) is gone.

## CODE REVIEW
- `py -m ruff check` and `py -m ruff check --select S` on `probes/T-AUD-677/`: `All checks passed!`. `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe probes/T-AUD-677/*.py`: `0 errors, 0 warnings, 0 informations`. The first pyright run found 3 errors in D3 (the `load_corpus` import resolved only at run time, and `round(float | None)`). I fixed both and reran.
- The probes write no file and open no network. A `__pycache__` came from my own `py_compile` run without `PYTHONDONTWRITEBYTECODE`; I removed it before the commit. Each probe exits 1 with `NOREPRO` when the behaviour is correct.
- Every `file:line` in the area file was re-checked with `grep -n` (`app.py:561` corrected from 563).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (first action -> finish) | 2026-12-14T11:05:46Z | 2026-12-14T11:10:32Z | 4.8 | ABSENT |
