# Result

## Status
completed

## Summary
Evaluated the `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` overlap pair owned by the T-AUD-1030 slice per R1–R4 and Cowork correction C1 (`apps/wired/audit_tasks/corrections/T-AUD-1030_correction_1.md`):
- **Zero pairs qualified for (A)**: under `labs/gaslab/gaslab/audits.py::_separated`, the pair cannot be separated by mutually exclusive `dna` edges (`emissions.has_catalyst = true` and `fuel_delivery_type = GDI` both hold on 2000–2010 GDI vehicles with a catalyst) or disjoint `rpm_differential` `appears_in_states` (both faults operate at `STABILIZED_IDLE`), and `physical_check` / note-only edges never filter.
- **Zero pairs qualified for (B)**: outside the collision (`rule_engine.py:466-493`) and cam (`rule_engine.py:414-439`) rules, `resolution.apply_differentiators` decides idle-only (`reading_high` `None`/INVALID), the closed-loop band (`lambda <= 1.03, o2 <= 1.5`), non-clearing 2500 RPM readings, and clearing 2500 RPM readings where the catalyst dual-idle block drops `CATALYST_OVERWHELMED`. However, a positive-volume partial-drop corner stays open and is decided only by `_candidate_rank` (specificity ratio `0.977 >= 0.95`), which under R2 is not (B).
- **One pair recorded as (C)** (kept in `gate_exposed_t_aud_934` in `labs/gaslab/tests/unit/test_validators.py` with a comment documenting the decided sub-regions and the open rank-decided corner, plus 5 decided-region tests in `labs/gaslab/tests/unit/test_t_aud_1030_pair_resolution.py`): `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")`.

### Per-pair resolution table (R1 / R2)

| Pair | Outcome | Evidence / Wiki quotes / Outside-source question |
|---|---|---|
| `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` | **(C)** | Kept in `gate_exposed_t_aud_934` (not in `REASONING_RESOLVED`). Decided sub-regions (idle-only, closed-loop band, non-clearing 2500 RPM, and clearing 2500 RPM outside the partial-drop corner) are verified by 5 tests in `test_t_aud_1030_pair_resolution.py`. Open rank-decided corner (ratio `0.977`): idle in the overlap box and deposit band (`lambda > 1.03` or `o2 > 1.5`, not caught by collision/cam rules), VALID `reading_high` with `lambda_high` in `[0.97, 1.03]` and `hc_high < hc` and `o2_high < o2` (`resolution.py:166-170`), and the catalyst block keeping `CATALYST_OVERWHELMED` via `high_is_overwhelmed` (`resolution.py:612-619`) or `has_dead_both` (`resolution.py:637-653, 665`). See wiki quotes and outside-source question below. |

### Wiki quotes for outcome (C) pair

- `labs/gaslab/wiki/05_fault_atlas_part_a.md:84-87` (`FAULT_CATALYST_OVERWHELMED`):
  > `### FAULT_CATALYST_OVERWHELMED — system-wide failure {#FAULT_CATALYST_OVERWHELMED}`
  > `- **chemical_state:** CATALYST_OVERWHELMED · **dna_gate:** emissions.has_catalyst = true · **match_class:** SPECIFIC`
  > `- **gas_vector:** HC > 200 ppm | CO > 1.0 % | CO₂ < 12 % | O₂ variable | NOₓ > 500 ppm | λ variable`
  > `- **discriminator:** engine making more pollution than the cat can convert, even if the cat works. Treat as multi-fault — escalate to COMLab. CO₂ < 12 % points to an upstream combustion or dilution fault, not to the catalyst itself; a failed catalyst alone keeps CO₂ > 12 % (→ FAULT_CATALYST_NOT_LIGHTING_OFF) [T-AUD-969: 963-Q13].`

- `labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:42-45` (`FAULT_GDI_INTAKE_VALVE_CARBON`):
  > `### FAULT_GDI_INTAKE_VALVE_CARBON — carbon on intake valves (GDI only) {#FAULT_GDI_INTAKE_VALVE_CARBON}`
  > `- **chemical_state:** GDI_INTAKE_VALVE_CARBON · **dna_gate:** fuel_delivery_type = GDI · **match_class:** SPECIFIC`
  > `- **gas_vector:** HC **> 100 ppm at idle** | CO low–moderate | CO₂ 12–15 % | O₂ 0.3–1.5 % with the closed loop holding, **1–4.5 % when the deposits cause misfire** | NOₓ variable | λ **0.98–1.03 at a closed-loop idle; 1.03–1.25 with deposit misfire** (no published source gives a sustained rich λ 0.85–1.0 at warm idle; early GDI may also idle lean by design) [T-AUD-968: 963-Q11] (RULING_963, external_research/RULING_963_20261215.md)`
  > `- **discriminator:** no port-wash on GDI → carbon builds on valve backs; the deposits choke airflow and soak up fuel, so under load the ECU may read rich and trim negative (P0172/P0175, MOTOR 2018); at a warm idle the loss of swirl and sealing shows instead as misfire (HC and O₂ up, λ above 1) and **clears substantially at 2500 RPM** as air velocity overcomes the restriction. True lean/vacuum-leak faults do not normalise the same way (→ TEST_RPM_SEPARATION_MATRIX). In-scope for 2000–2010 GDI vehicles only.`

- `labs/gaslab/wiki/07_catalyst_postcat_logic.md:72-85` (`TEST_DUAL_IDLE_CATALYST`):
  > `**Step 1 — precondition (validate fuel control first).** A cat cannot process bad feed gas. Check tailpipe λ at both speeds: it must hold tightly in **0.995–1.005** (or at least 0.98–1.02 to light off).`
  > `| **Dead / melted / poisoned** | raw engine-out: CO₂ < 13.5 %, HC > 100, CO > 0.5 %, O₂ > 0.5 % | identical raw readings — **no delta** | Catastrophic loss of all oxygen-storage/conversion |`
  > `**Routing.** A clear idle-vs-2500 delta with λ in window ⇒ CATALYST_NOT_LIGHTING_OFF (recoverable, → FAULT_CATALYST_NOT_LIGHTING_OFF); raw readings at both speeds with engine-out pollution beyond cat capacity ⇒ CATALYST_OVERWHELMED (→ FAULT_CATALYST_OVERWHELMED).`

### Question for outside source (R2 (C))
On a 2000–2010 catalyst-equipped GDI vehicle whose warm-idle reading falls in the overlap box (`HC >= 200 ppm`, `CO 1.0–1.5 %`, `CO₂ 11–12 %`, `NOₓ >= 500 ppm`) and deposit-misfire band (`λ > 1.03` or `O₂ > 1.5 %`), what separates `CATALYST_OVERWHELMED` from `GDI_INTAKE_VALVE_CARBON` when a 2500 RPM reading drops HC and O₂ into the closed-loop band (`λ_high` in `[0.97, 1.03]`, `hc_high < hc`, `o2_high < o2`) yet still exhibits elevated raw emissions at 2500 RPM (either inside the `CATALYST_OVERWHELMED` box or satisfying the dead-catalyst dual-idle criteria `CO₂ < 13.5 %`, `HC > 100 ppm`, `CO > 0.5 %`, `O₂ > 0.5 %` with both speeds in `λ` `[0.98, 1.02]`)? Specifically: how low must 2500 RPM HC, CO, CO₂, O₂, or NOₓ clear (what quantitative delta or absolute ceiling) to attribute the idle misfire to `GDI_INTAKE_VALVE_CARBON` rather than an overwhelmed/dead catalyst (`CATALYST_OVERWHELMED`), and when both faults coexist which verdict or discriminator applies?

### v7 Accuracy comparison (R4)
- **BASE (`20a46e1e`):** `Accuracy Cases: 120/274 passed (43.80%)`
- **After (C1):** `Accuracy Cases: 120/274 passed (43.80%)`

### Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T02:06:34Z | 2026-12-19T02:10:48Z | 4.2 | ABSENT |
| correction-C1 | 2026-12-19T02:20:37Z | 2026-12-19T02:22:23Z | 1.8 | ABSENT |

## Files changed
- `labs/gaslab/tests/unit/test_validators.py` (MODIFIED: kept `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` in `gate_exposed_t_aud_934` with an inline comment documenting the decided sub-regions and the open rank-decided corner; not in `REASONING_RESOLVED`)
- `labs/gaslab/tests/unit/test_t_aud_1030_pair_resolution.py` (CREATED: 5 unit test cases for the decided sub-regions of the overlap pair; rank-corner test removed per C1)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1030.md` (CREATED, updated for C1)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1030.md` (CREATED, updated for C1)

(`labs/gaslab/gaslab/data/gas_lab_ontology.yaml` was not modified because outcome (C), not (A), applied.)

## Commands executed
- Baseline (`20a46e1e`):
  - `git status --porcelain; git branch --show-current; git rev-parse --short HEAD`
  - Preconditions file-existence check -> `checked`
  - `PYTHONPATH=$PWD\labs\gaslab C:/4DApp/.venv/Scripts/python.exe -c "import gaslab; print(gaslab.__file__)"` -> `C:\4DApp\.agy\T-AUD-1030\labs\gaslab\gaslab\__init__.py`
  - Step 1 (BASE): `pytest -p no:cacheprovider -q tests/unit/test_validators.py -k collision_audit` -> `1 passed, 7 deselected in 0.63s`
  - Step 2 (BASE): `pytest -p no:cacheprovider -q` in `labs/gaslab` -> `606 passed, 1 skipped, 4 deselected in 33.43s`
  - Step 3 (BASE): `v7/run_suite.py` in `apps/wired` -> `Accuracy Cases: 120/274 passed (43.80%)`
- Post-C1 static checks:
  - `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `test_validators.py` and `test_t_aud_1030_pair_resolution.py`
- Post-C1 Verification:
  - Step 1 (after): `1 passed, 7 deselected in 0.66s`
  - Step 2 (after): `611 passed, 1 skipped, 4 deselected in 35.31s`
  - Step 3 (after): `Accuracy Cases: 120/274 passed (43.80%)`
  - Step 4 (after): `git status --porcelain`

## Validation evidence
- Step 1 (`test_collision_audit_no_unresolved_overlaps`): `1 passed, 7 deselected in 0.66s` (exact match with `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` in `gate_exposed_t_aud_934`).
- Step 2 (`labs/gaslab` full suite): `611 passed, 1 skipped, 4 deselected in 35.31s` (606 BASE + 5 NEW, 0 failed, 0 errors).
- Step 3 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)` (unchanged from BASE).
- `py_compile`: exit 0; `ruff check`: `All checks passed!`; `ruff check --select S`: only `S101` (`assert` in pytest tests); `pyright`: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1: `1 passed, 7 deselected in 0.66s`; Step 2: `611 passed, 1 skipped, 4 deselected in 35.31s` (606 BASE + 5 NEW, no failed/error); Step 3: `Accuracy Cases: 120/274 passed (43.80%)` (reported); Step 4: `git status --porcelain` shows only authorised paths (uncommitted per lane rules; Cowork commits on promotion). |
| 2 | MET | `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` appears in the Per-pair resolution table above with outcome `(C)`, exact wiki quotes (`file:line`), and the question for an outside source. |
| 3 | MET | Only paths listed in `### Files to touch ###` were written (`test_validators.py`, `test_t_aud_1030_pair_resolution.py`, `T-AUD-1030.md`, `RESULT_T-AUD-1030.md`); no git commits run per lane rules. |

## Decisions the task did not specify
- Left `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` untouched because `audits._separated` only accepts mutually exclusive `dna` edges or disjoint `rpm_differential` `appears_in_states`, neither of which is domain-valid for this pair; outcome `(C)` applied per R2 and Cowork correction C1.
- Retained the 5 decided-region tests in `test_t_aud_1030_pair_resolution.py` (excluding the rank-corner test per C1) to document and pin the sub-regions already decided by `resolution.apply_differentiators`.

## Pre-existing changes preserved
none (starting worktree was clean at `20a46e1e`).

## Rollback
`git restore labs/gaslab/tests/unit/test_validators.py` and remove the three created files (`labs/gaslab/tests/unit/test_t_aud_1030_pair_resolution.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1030.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1030.md`).

## Remaining risks or uncertainties
- The positive-volume partial-drop dual-idle corner (documented in `gate_exposed_t_aud_934` and above) remains open for research/follow-up because both `CATALYST_OVERWHELMED` and `GDI_INTAKE_VALVE_CARBON` survive `apply_differentiators` and only `_candidate_rank` (specificity ratio `0.977 >= 0.95`) decides between them.
