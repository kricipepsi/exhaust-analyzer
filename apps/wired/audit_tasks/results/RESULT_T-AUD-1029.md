# Result

## Status
completed

## Summary
Evaluated the two `TIMING_OVER_ADVANCED` overlap pairs owned by the T-AUD-1029 slice per R1–R4:
- **Zero pairs qualified for (A)**: under `labs/gaslab/gaslab/audits.py::_separated`, neither pair can be separated by mutually exclusive `dna` edges (`TIMING_OVER_ADVANCED` has `dna_gate: none` and occurs on both EGR and non-EGR engines) or disjoint `rpm_differential` `appears_in_states` (all three faults have `operating_state: STABILIZED_IDLE`, and the wiki states all three require road load for high tailpipe NOₓ with a lit TWC), and `physical_check` / note-only edges never filter.
- **Zero pairs qualified for (B)**: empirical tracing of `rule_engine.classify()` on `GasReading(hc=50, co=0.2, co2=14.8, o2=0.2, nox=1500)` inside both overlap boxes (`egr_equipped=True` and `egr_equipped=False`) confirmed that `_definitive_match` returns `None`, `resolution.py:517-531` (`toa_clean_idle`: `120 <= hc <= 250`, `20 <= nox <= 60`) is completely disjoint from the overlap boxes (`hc <= 100`, `nox >= 1000`), no `resolution.py` co-survival resolver separates either pair, and `classify()` falls through solely to `_candidate_rank` (box width).
- **Both pairs classified as (C)** (kept in `gate_exposed_t_aud_934`, wiki quotes with `file:line` and outside-source questions recorded below): `("EGR_STUCK_CLOSED", "TIMING_OVER_ADVANCED")` and `("HIGH_COMBUSTION_TEMP", "TIMING_OVER_ADVANCED")`.

### Per-pair resolution table (R1 / R2)

| Pair | Outcome | Evidence / Code path / Research question |
|---|---|---|
| `("EGR_STUCK_CLOSED", "TIMING_OVER_ADVANCED")` | **(C)** | Stays in `gate_exposed_t_aud_934`. Specificity ratio `0.999610` (`4102.46` vs `4104.06`). Both operate at `STABILIZED_IDLE` and survive `apply_differentiators` on `egr_equipped=True` for readings in the shared box (`hc 0–100, co 0.1–0.5, co2 14.5–16.0, o2 0.0–0.5, nox 1000–5000, λ 0.97–1.03`). No `_definitive_match` rule or `resolution.py` filter decides them (`toa_clean_idle` requires `hc 120–250` and `nox 20–60`, disjoint from the overlap); `classify()` tie-breaks only by `_candidate_rank` (`41.978` vs `42.460`). See wiki quotes and research question below. |
| `("HIGH_COMBUSTION_TEMP", "TIMING_OVER_ADVANCED")` | **(C)** | Stays in `gate_exposed_t_aud_934`. Specificity ratio `0.999976` (`4103.96` vs `4104.06`). Both operate at `STABILIZED_IDLE` and survive `apply_differentiators` on `egr_equipped=False` for readings in the shared box (`hc 0–100, co 0.1–0.5, co2 13.0–16.0, o2 0.0–0.5, nox 1000–5000, λ 0.97–1.03`). No `_definitive_match` rule or `resolution.py` filter decides them (`toa_clean_idle` is disjoint from the overlap); `classify()` tie-breaks only by `_candidate_rank` (`42.278` vs `42.460`). See wiki quotes and research question below. |

### Outcome (C) wiki quotes and outside-source questions

1. **`("EGR_STUCK_CLOSED", "TIMING_OVER_ADVANCED")`**
   - **Wiki quotes:**
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:61`: `- **chemical_state:** EGR_STUCK_CLOSED · **dna_gate:** emissions.egr_equipped = true · **match_class:** SPECIFIC`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:62`: `- **gas_vector:** HC normal | CO normal | CO₂ normal | O₂ normal | NOₓ **> 1000 ppm under load**`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:63`: `- **discriminator:** same gas pattern as → FAULT_HIGH_COMBUSTION_TEMP; GASLab emits the specific class only when DNA confirms EGR equipment. If DTC later confirms, COMLab renames.`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:64`: `- **dual-idle NOₓ-escalation signature** [v2.2: casesextra]: with zero recirculation, peak combustion temperature climbs hard with RPM. NOₓ steps from **~1200 ppm at idle to > 2500–3000 ppm at 2500 RPM (Δ > 1500 ppm is decisive)** while **HC and CO stay pristine throughout** (combustion is complete; there is simply no thermal suppression). DTC context P0401.`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:94`: `- **chemical_state:** TIMING_OVER_ADVANCED · **dna_gate:** none · **match_class:** SPECIFIC`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:95`: `- **gas_vector (idle):** HC slight increase (120–250 ppm) | CO slight (0.10–0.30 %) | CO₂ 13–16 % | O₂ 0–0.5 % | NOₓ 20–60 | λ 0.97–1.03 (closed loop holds λ)`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:96`: `- **gas_vector (2500 RPM, no load):** NOₓ 0–80 ppm with a lit TWC (engine-out NOₓ rises with advance; tailpipe NOₓ > 500 ppm needs road load or a failed TWC / lean fault), others near normal | λ ≈ 1.0–1.03 [T-AUD-967: 963-Q02]`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:97`: `- **discriminator** [v2: q7]: the signature is **RPM-dependent** — at idle thermal energy is low so NOₓ barely moves; under road load peak temps exceed ~1800 K (~1500 °C) and engine-out NOₓ spikes hard (a no-load 2500 rpm test with a lit TWC rarely shows it) while the closed loop holds λ ≈ 1.0 with normal MAP. Distinct from → FAULT_HIGH_COMBUSTION_TEMP by the clean idle and the NOₓ-only high-idle spike.`
   - **Question for an outside source:** On an EGR-equipped petrol engine, can a single-point tailpipe 5-gas reading (HC 0–100 ppm, CO 0.1–0.5 %, CO₂ 14.5–16.0 %, O₂ 0.0–0.5 %, NOₓ > 1000 ppm, λ 0.97–1.03) distinguish `EGR_STUCK_CLOSED` from `TIMING_OVER_ADVANCED` at all without external context (ignition timing / knock / EGR DTC P0401)? Specifically, `05_fault_atlas_part_a.md:95-96` (`[T-AUD-967: 963-Q02]`) states that `TIMING_OVER_ADVANCED` produces NOₓ 20–60 ppm at idle and only 0–80 ppm at 2500 RPM no load with a lit TWC (needing road load or a failed TWC for tailpipe NOₓ > 500 ppm), whereas `gas_lab_ontology.yaml:248-257` still keeps a `STABILIZED_IDLE` box with `nox: 1000–5000`, and `06b_fault_atlas_valvetrain_egr_combustion.md:64` cites ~1200 ppm idle NOₓ rising to > 2500–3000 ppm at 2500 RPM for `EGR_STUCK_CLOSED` (even though EGR is normally closed at idle on many petrol engines). Should `TIMING_OVER_ADVANCED`'s `STABILIZED_IDLE` high-NOₓ box be retired/moved to a dual-idle or road-load route (and with what tailpipe NOₓ thresholds with vs without a lit TWC), and does `EGR_STUCK_CLOSED` physically produce ~1200 ppm tailpipe NOₓ at warm idle with a lit TWC or only under load?

2. **`("HIGH_COMBUSTION_TEMP", "TIMING_OVER_ADVANCED")`**
   - **Wiki quotes:**
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:75`: `- **chemical_state:** HIGH_COMBUSTION_TEMP · **dna_gate:** none · **match_class:** SPECIFIC`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:76`: `- **gas_vector:** HC normal | CO normal | CO₂ normal–high | O₂ normal | NOₓ **> 1000 ppm** under load | λ ≈ 1.0`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:77`: `- **discriminator:** all four "regular" gases look perfect — only NOₓ is off. Candidates: EGR blocked/stuck closed, coolant fault, timing over-advanced, lean under load.`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:94-97`: (quoted above — `TIMING_OVER_ADVANCED` `dna_gate: none`, idle NOₓ 20–60 ppm, 2500 RPM no load 0–80 ppm with lit TWC `[T-AUD-967: 963-Q02]`, road load / failed TWC needed for > 500 ppm; older `[v2: q7]` text says "Distinct from → FAULT_HIGH_COMBUSTION_TEMP by the clean idle and the NOₓ-only high-idle spike").
   - **Question for an outside source:** `05_fault_atlas_part_a.md:77` explicitly lists `timing over-advanced` as one of the root-cause candidates of `HIGH_COMBUSTION_TEMP`, while `05_fault_atlas_part_a.md:97` claims `TIMING_OVER_ADVANCED` is distinct from `HIGH_COMBUSTION_TEMP` by a clean idle and NOₓ-only high-idle spike — yet `05_fault_atlas_part_a.md:96` (`[T-AUD-967: 963-Q02]`) states that no-load 2500 RPM with a lit TWC gives only 0–80 ppm NOₓ. On a non-EGR engine (`egr_equipped = false`), is there any measurable 5-gas difference (at idle, 2500 RPM no load, or under road load) between `TIMING_OVER_ADVANCED` and non-EGR `HIGH_COMBUSTION_TEMP` (e.g. cooling fault, carbon deposits / raised compression), or should `TIMING_OVER_ADVANCED` have no standalone `STABILIZED_IDLE` NOₓ > 1000 ppm box (letting `HIGH_COMBUSTION_TEMP` own high-NOₓ-only tailpipe readings and separating over-advanced ignition in COMLab via OBD ignition advance / knock / base-timing check)?

### v7 Accuracy comparison (R4)
- **BASE (`590f09fa`):** `Accuracy Cases: 120/274 passed (43.80%)`
- **After:** `Accuracy Cases: 120/274 passed (43.80%)`

### Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T01:36:25Z | 2026-12-19T01:40:49Z | 4.4 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/progress_notes/T-AUD-1029.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1029.md` (CREATED)

(`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/tests/unit/test_validators.py`, and `labs/gaslab/tests/unit/test_t_aud_1029_pair_resolution.py` were not modified/created because neither pair qualified for outcome (A) or (B).)

## Commands executed
- Baseline (`590f09fa`):
  - `git status --porcelain; git branch --show-current; git rev-parse --short HEAD`
  - `PYTHONPATH=$PWD\labs\gaslab C:/4DApp/.venv/Scripts/python.exe -c "import gaslab; print(gaslab.__file__)"` -> `C:\4DApp\.agy\T-AUD-1029\labs\gaslab\gaslab\__init__.py`
  - Preconditions file-existence check -> `checked`
  - Step 1 (BASE): `pytest -p no:cacheprovider -q tests/unit/test_validators.py -k collision_audit` -> `1 passed, 7 deselected in 0.44s`
  - Step 2 (BASE): `pytest -p no:cacheprovider -q` in `labs/gaslab` -> `606 passed, 1 skipped, 4 deselected in 28.64s`
  - Step 3 (BASE): `v7/run_suite.py` in `apps/wired` -> `Accuracy Cases: 120/274 passed (43.80%)`
- Empirical overlap probe:
  - `python -c` checking `_specificity`, `_candidate_rank`, `_matching_fault_candidates`, `apply_differentiators`, and `classify` for both pairs on `GasReading(hc=50, co=0.2, co2=14.8, o2=0.2, nox=1500)` (`egr_equipped=False` and `True`).
- After-state Verification:
  - Step 1 (after): `1 passed, 7 deselected in 0.45s`
  - Step 2 (after): `606 passed, 1 skipped, 4 deselected in 26.68s`
  - Step 3 (after): `Accuracy Cases: 120/274 passed (43.80%)`
  - Step 4 (after): `git status --porcelain`

## Validation evidence
- Step 1 (`test_collision_audit_no_unresolved_overlaps`): `1 passed, 7 deselected in 0.45s`
- Step 2 (`labs/gaslab` full suite): `606 passed, 1 skipped, 4 deselected in 26.68s` (0 failed, 0 errors; 0 NEW because 0 (B) pairs)
- Step 3 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)` (unchanged from BASE)
- Step 4 (`git status --porcelain`): only the two created audit files in the worktree (uncommitted per lane rules; Cowork commits on promotion).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1: `1 passed, 7 deselected in 0.45s`; Step 2: `606 passed, 1 skipped, 4 deselected in 26.68s` (BASE + 0 NEW, no failed/error); Step 3: `Accuracy Cases: 120/274 passed (43.80%)` (reported); Step 4: `git status --porcelain` shows only authorised paths (uncommitted per lane rules). |
| 2 | MET | Both R1 pairs (`("EGR_STUCK_CLOSED", "TIMING_OVER_ADVANCED")` and `("HIGH_COMBUSTION_TEMP", "TIMING_OVER_ADVANCED")`) appear in the Per-pair resolution table with outcome `(C)`, exact wiki quotes (`file:line`), and outside-source questions. |
| 3 | MET | Only paths listed in `### Files to touch ###` were written (`apps/wired/audit_tasks/progress_notes/T-AUD-1029.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1029.md`); no git commits run per lane rules. |

## Decisions the task did not specify
- Left `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/tests/unit/test_validators.py`, and `labs/gaslab/tests/unit/test_t_aud_1029_pair_resolution.py` untouched because both slice pairs took outcome `(C)` under R2 (no `(A)` separating edge and no `(B)` deciding code path exists).

## Pre-existing changes preserved
none (starting worktree was clean at `590f09fa`).

## Rollback
Remove the two created files (`apps/wired/audit_tasks/progress_notes/T-AUD-1029.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-1029.md`).

## Remaining risks or uncertainties
- Both pairs remain open in `gate_exposed_t_aud_934` pending external research on whether `TIMING_OVER_ADVANCED`'s `STABILIZED_IDLE` high-NOₓ box should be retired/moved and whether `EGR_STUCK_CLOSED` vs `HIGH_COMBUSTION_TEMP` vs `TIMING_OVER_ADVANCED` are distinguishable by 5-gas chemistry alone.
