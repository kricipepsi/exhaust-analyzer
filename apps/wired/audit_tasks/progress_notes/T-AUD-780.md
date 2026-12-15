# T-AUD-780 progress note — logic audit, area `apps/ui/app.py`

## Readiness

- (a) Starting state matches the task. `git status --porcelain` shows only files of parallel rows
  (T-AUD-778, T-AUD-779 notes, area and probes). Branch `audit-T-AUD-fixes-20261211`. BASE `f361b40d`.
  `check_area.py T-AUD-780 --list | wc -l` = `1`. `wc -l apps/ui/app.py` = 1106 (P1). Preconditions print `checked`
  with no `MISSING` line.
- (b) The test fails for the intended reason: no area file exists yet, so `check_area.py T-AUD-780` cannot print the
  OK line before the area file is written.
- (c) Independent expected values: `grep -c '^[1-7]\. \*\*' CHARTER.md` gives the 7 classes (P2). Each defect probe
  was first run as a scratch script under `C:/4DApp/recheck/scratch/T-AUD-780/` with the observed and expected values
  printed (see `## Evidence`).
- (d) No contradiction or missing decision prevents the work.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-780.md` with the module row, the rulings of L1 and L2,
  each defect with its location, class, severity and a probe that prints `REPRO D<n>`. The decisive check is
  `check_area.py T-AUD-780` printing `OK area T-AUD-780: 1 modules read, ...` with exit 0, and the red demo printing
  `ERROR missing module` with exit 1.

## Assumptions worked past

- HEAD is `f361b40d`, not the pinned `b2f3636c`. P1 still holds (1 file, 1106 lines), so the pin is valid.
- T-AUD-677's area file names three `app.py` leads for this row (`:434`, `:628`, `:751`). I rule them here as D5, D6
  and D3.
- Probes use Streamlit `AppTest` (the app's own dependency, already in the venv) to show what the real form renders
  and sends. Each run takes about 2 s.

## Evidence

Scratch scripts (outside the clone): `C:/4DApp/recheck/scratch/T-AUD-780/explore1.py` .. `explore5.py`.
- Key diff, `app.py` `widgets` dict against `build_diagnose_payload` literal reads: 0 missing either way.
- GASLab only + `adv_stft_idle_pct=15.0`: payload keys `gas, overrides, triage, vin`, no `obd` (D2).
- Default triage `{occurs_during: always, engine_state: running, load_state: idle}` against no triage on 4 gas
  payloads (normal, rich, lean, misfire): identical verdict and score each time (not a defect).
- Basic mode + C4 `downstream_o2_v` 0.7 or 0.1 against absent, OBD lean payload: LC-001 0.95 each time (D3 MEDIUM).
- Mode $06 rows after deleting row #1: `[MID_01_TID_01 -20.0]`, expected `[MID_21_TID_01 30.0]`. With a full freeze
  frame, MID_21 -20, MID_01 30, MID_A2 -20, MID_21 30 all give CF-004 0.8 (D4 MEDIUM).
- A symptom changes the verdict: rich gas MF-001 0.901 -> 1.0 with rough idle / constant shudder; won't start /
  prolonged crank -> NS-NO-RULE abstained `no_rule` (D5 HIGH).
- Confidence band (`app.py:932-940`) matches wiki 09 `CONCEPT_CONF_TIER` (0.80 / 0.50); `abstain_reason` literals
  `floor`, `margin`, `no_rule` (`response.py:106`) are all handled at `app.py:984-989`.

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| Preconditions | `for p in ...; do test -f ...; done; echo checked` | `checked`, no `MISSING` |
| 1 | `check_area.py T-AUD-780` | `OK area T-AUD-780: 1 modules read, 6 defects (6 reproduced, 0 unreproduced)`, `exit=0` |
| 2 | red demo on `C:/4DApp/recheck/scratch/T-AUD-780_red.md`, `--no-probes` | `ERROR missing module apps/ui/app.py`, `exit=1` |
| 3 | `git status --porcelain` | this row: `apps/wired/audit_tasks/progress_notes/T-AUD-780.md`, `audit/logic_20261213/areas/T-AUD-780.md`, `audit/logic_20261213/probes/T-AUD-780/`; parallel row (not mine, left alone): `audit/LOGIC_BASELINE_20261213.md`, `audit/logic_20261213/merge_areas.py` |
| probes | each `D1..D6.py` run alone from `C:/4DApp/repo` | each prints `REPRO D<n> ...`, exit 0, about 2 s |
| lint | `py -m ruff check audit/logic_20261213/probes/T-AUD-780/` | `All checks passed!` |

Previous decisive failure (no area file, so no OK line) is absent: step 1 prints the OK line.

## CODE REVIEW

- Scope: the writes are the area file, 6 probes, this note and the RESULT. No app, lab, charter, checker or ledger
  edit (R7). `git diff f361b40d --name-only` shows only T-AUD-778/779 files and `PROGRESS.md`, all from Cowork's
  commits of other rows; 0 paths of this row are tracked.
- Probes: stdlib plus Streamlit `AppTest` and `apps/ui`; no file write, no network; each prints `REPRO`/`NOREPRO`
  and exits 0/1 (R5).
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-14T11:34:16Z | 2026-12-14T11:41:09Z | 6 | ABSENT (no context meter in this session) |

Stop rule 60 min; budget 40 min; not reached.
