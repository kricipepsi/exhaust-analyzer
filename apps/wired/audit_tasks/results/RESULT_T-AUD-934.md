# Result

## Status
completed

## Summary
Resolved the four `EGR_STUCK_OPEN` overlap pairs owned by this T-AUD-934 slice per R1–R4:
- **Two pairs resolved by (B)** (`REASONING_RESOLVED` + new overlap tests in `test_t_aud_934_pair_resolution.py`, removed from `gate_exposed_t_aud_934`): `("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN")` and `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")`.
- **Two pairs classified as (C)** (kept in `gate_exposed_t_aud_934`, wiki quotes and outside-source questions recorded below): `("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")` and `("EGR_STUCK_OPEN", "RICH_MISFIRE")`.
- **Zero pairs qualified for (A)**: under `labs/gaslab/gaslab/audits.py::_separated`, none of the four pairs can be separated by mutually exclusive `dna` edges (`egr_equipped=true` does not exclude any of the four partner faults) or disjoint `rpm_differential` `appears_in_states` (all five faults operate at `STABILIZED_IDLE`), and `physical_check` edges never filter.

### Per-pair resolution table (R1 / R2)

| Pair | Outcome | Evidence / Code path / Research question |
|---|---|---|
| `("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN")` | **(B)** | `rule_engine._definitive_match` coolant intrusion rule (priority 87: `reading.co2 <= 12.0`, `reading.hc >= 200.0`, `block_test_passed=True`) fires before bound matching and returns `COOLANT_LEAK_INTERNAL`; when `block_test_passed=False`, `rule_engine._matching_fault_candidates` skips `COOLANT_LEAK_INTERNAL`, so `EGR_STUCK_OPEN` wins (`egr_equipped=True`). Verified by `test_t_aud_934_pair_resolution.py::test_coolant_leak_vs_egr_stuck_open_overlap_decided_by_block_test`. |
| `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")` | **(B)** | `rule_engine._definitive_match` masking rule (priority 85: `reading.hc > 1000`, `reading.o2 > 3.0`, `reading.nox < 50`, `reading.co <= 2.6`) fires before bound matching across the overlap interior (`EGR_STUCK_OPEN` `co.max == 2.5 <= 2.6`) and returns `IGNITION_MISFIRE`; below those thresholds `EGR_STUCK_OPEN` resolves. Matches the existing `REASONING_RESOLVED` pattern for `("IGNITION_MISFIRE", "INCOMPLETE_COMBUSTION")`. Verified by `test_t_aud_934_pair_resolution.py` (3 tests). |
| `("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")` | **(C)** | Stays in `gate_exposed_t_aud_934`. Both operate at `STABILIZED_IDLE` and can occur on `egr_equipped=True`; no `_definitive_match` rule or `resolution.py` co-survival resolver separates them when `co == 0.5` with `o2 <= 2.0`, or when `0.5 < co <= 2.5` with `o2 <= 2.0` and a normalising 2500 RPM reading (both survive `apply_differentiators` and tie-break only by `_ranking_specificity`). See wiki quotes and research question below. |
| `("EGR_STUCK_OPEN", "RICH_MISFIRE")` | **(C)** | Stays in `gate_exposed_t_aud_934`. Both operate at `STABILIZED_IDLE` and can occur on `egr_equipped=True`. Collision rule (`co > 0.5`, `o2 > 2.0`, `lambda < 1.0` or `lambda < 1.19 and hc > 1000`) and `resolution._resolve_egr_rich_misfire_cosurvival` (`co > 0.5` and `hc > 1000`) cover part of the overlap, but the `co == 0.5` face and the `hc <= 1000` (`rich_ndir_hc_min`) sub-region (e.g. `o2 == 2.0`, or `has_catalyst=False` with `0.5 < co <= 1.5` and a normalising 2500 RPM reading) remain open to `_ranking_specificity` tie-break (matching the existing comment in `test_validators.py`). See wiki quotes and research question below. |

### Outcome (C) wiki quotes and outside-source questions

1. **`("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")`**
   - **Wiki quotes:**
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:67`: `chemical_state: EGR_STUCK_OPEN · dna_gate: emissions.egr_equipped = true · match_class: SPECIFIC · diagnosed at idle, not under load`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:71-72`: `| Idle | ↑ 100–1500+ ppm (rough) | 0.0–2.5 % (low on MAF cars; MAP speed-density enrichment and heavy dilution raise it, documented to 2.27 %) | ↓ (12–15 %) | very low |` / `| Under load | normalises | normal | normal | low |`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:74`: `discriminator: EGR opens at idle → inert exhaust crowds out intake air → HC rises, idle rough. Same flow under load is masked by available air.`
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:105-107`: `chemical_state: INCOMPLETE_COMBUSTION · dna_gate: none · match_class: SPECIFIC` / `gas_vector: HC high | CO low | CO₂ very low | O₂ high | NOₓ very low | λ variable` / `discriminator: flame kernel formed but quenched before consuming the charge — high HC + O₂ with collapsed CO₂. Distinguished from → FAULT_IGNITION_MISFIRE by lower HC magnitude and the presence of some CO (combustion started but stopped).`
   - **Question for an outside source:** At 2500 RPM (high idle / light load) on an EGR-equipped petrol engine, does quenched partial burn (`INCOMPLETE_COMBUSTION` — e.g. low compression, weak spark/quench) persist in HC/CO/CO₂/O₂ whereas `EGR_STUCK_OPEN` normalises, or can `INCOMPLETE_COMBUSTION` also clear at 2500 RPM? And at idle with CO 0.5–2.5 % and O₂ ≤ 2.0 % (where masking and collision rules do not fire), what published gas-channel boundary (e.g., CO₂ collapse floor, O₂ floor, or idle→2500 delta) separates `INCOMPLETE_COMBUSTION` from `EGR_STUCK_OPEN`?

2. **`("EGR_STUCK_OPEN", "RICH_MISFIRE")`**
   - **Wiki quotes:**
     - `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:71-72`: `| Idle | ↑ 100–1500+ ppm (rough) | 0.0–2.5 % (low on MAF cars; MAP speed-density enrichment and heavy dilution raise it, documented to 2.27 %) | ↓ (12–15 %) | very low |` / `| Under load | normalises | normal | normal | low |`
     - `labs/gaslab/wiki/05_fault_atlas_part_a.md:64-66`: `chemical_state: RICH_MISFIRE · dna_gate: none · match_class: DEFINITIVE (via → RULE_COLLISION)` / `gas_vector: HC high (> 1000 ppm) | CO > 0.5 % (3–7.5 % for a global rich misfire; 0.5–1.5 % for a one-cylinder rich leak) | CO₂ low | O₂ > 2.0 % | NOₓ low | true λ < 1.0, but an NDIR analyser can read λ 0.89–1.19 (NDIR HC reads 0.23–0.68 of FID, so the unburnt fuel is under-counted) — do not require analyser λ < 1.0 [T-AUD-968: 963-Q10]` / `discriminator: collision pattern (CO and O₂ both high). Triangle disambiguates: high O₂ with CO + CO₂ below about 15 % ⇒ ingress (→ FAULT_EXHAUST_AIR_LEAK); sum ≈ 15.5 % ⇒ rich misfire.`
   - **Question for an outside source:** For a mild or one-cylinder `RICH_MISFIRE` at the low end of its box (`CO` near 0.5–1.5 %, `O₂` near 2.0 %, `HC` 300–1000 ppm, `λ < 1.0`), does `RICH_MISFIRE` always persist at 2500 RPM (failing the `EGR_STUCK_OPEN` normalisation check), or can a leaking-injector one-cylinder rich misfire also improve/normalise at 2500 RPM? And is `CO == 0.5 %` (or `HC <= 1000 ppm` with `O₂ == 2.0 %`) physically reachable for a one-cylinder rich misfire, or should `RICH_MISFIRE` require strictly `CO > 0.5 %` and `O₂ > 2.0 %` (or `HC > 1000 ppm`)?

### v7 Accuracy comparison (R4)
- **BASE (`cb48606d`):** `Accuracy Cases: 122/274 passed (44.53%)`
- **After:** `Accuracy Cases: 122/274 passed (44.53%)`

## Files changed
- `labs/gaslab/tests/unit/test_validators.py` (MODIFIED: `REASONING_RESOLVED` and `gate_exposed_t_aud_934` only)
- `labs/gaslab/tests/unit/test_t_aud_934_pair_resolution.py` (CREATED: 4 unit tests for the two (B) pairs)
- `apps/wired/audit_tasks/progress_notes/T-AUD-934.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-934.md` (CREATED)

(`labs/gaslab/gaslab/data/gas_lab_ontology.yaml` was not modified because no pair qualified for outcome (A).)

## Commands executed
- Baseline (`cb48606d`):
  - `git status --porcelain; git branch --show-current; git rev-parse --short HEAD`
  - Preconditions file-existence check (`checked`)
  - `PYTHONPATH=$PWD\labs\gaslab C:/4DApp/.venv/Scripts/python.exe -c "import gaslab; print(gaslab.__file__)"` -> `C:\4DApp\.agy\T-AUD-934\labs\gaslab\gaslab\__init__.py`
  - Step 1 (BASE): `pytest -p no:cacheprovider -q tests/unit/test_validators.py -k collision_audit` -> `1 passed, 7 deselected in 0.44s`
  - Step 2 (BASE): `pytest -p no:cacheprovider -q` in `labs/gaslab` -> `601 passed, 1 skipped, 4 deselected in 24.89s`
  - Step 3 (BASE): `v7/run_suite.py` in `apps/wired` -> `Accuracy Cases: 122/274 passed (44.53%)`
- Static checks:
  - `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `test_validators.py` and `test_t_aud_934_pair_resolution.py`
- After-edit Verification:
  - Step 1 (after): `1 passed, 7 deselected in 0.47s`
  - Step 2 (after): `605 passed, 1 skipped, 4 deselected in 27.39s`
  - Step 3 (after): `Accuracy Cases: 122/274 passed (44.53%)`
  - Step 4 (after): `git status --porcelain`

## Validation evidence
- Step 1 (`test_collision_audit_no_unresolved_overlaps`): `1 passed, 7 deselected in 0.47s` (exact match after removing the two (B) pairs from `gate_exposed_t_aud_934` and adding them to `REASONING_RESOLVED`).
- Step 2 (`labs/gaslab` full suite): `605 passed, 1 skipped, 4 deselected in 27.39s` (+4 new tests, 0 failed, 0 errors).
- Step 3 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 122/274 passed (44.53%)` (unchanged from BASE).
- `py_compile`: 0; `ruff check`: `All checks passed!`; `pyright`: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1: `1 passed, 7 deselected in 0.47s`; Step 2: `605 passed, 1 skipped, 4 deselected in 27.39s` (601 base + 4 NEW, no failed/error); Step 3: `Accuracy Cases: 122/274 passed (44.53%)` (reported); Step 4: `git status --porcelain` shows only authorised paths (uncommitted per lane rules; Cowork commits on promotion). |
| 2 | MET | All four R1 pairs appear in the Per-pair resolution table above with outcomes (B, B, C, C) and their code-path / test / wiki evidence and outside-source questions. |
| 3 | MET | Only paths listed in `### Files to touch ###` were written (`test_validators.py`, `test_t_aud_934_pair_resolution.py`, `T-AUD-934.md`, `RESULT_T-AUD-934.md`); no git commits run per lane rules. |

## Decisions the task did not specify
- Left `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` untouched because `audits._separated` only accepts mutually exclusive `dna` edges or disjoint `rpm_differential` `appears_in_states`, neither of which is domain-valid for these four `STABILIZED_IDLE` pairs.
- Treated `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")` as (B) despite the strict-inequality masking boundary faces (`hc == 1000`, `o2 == 3.0`, `nox == 50`), matching the existing `REASONING_RESOLVED` entry `("IGNITION_MISFIRE", "INCOMPLETE_COMBUSTION")`.

## Pre-existing changes preserved
none (starting worktree was clean at `cb48606d`).

## Rollback
`git restore labs/gaslab/tests/unit/test_validators.py` and remove the three created files (`labs/gaslab/tests/unit/test_t_aud_934_pair_resolution.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-934.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-934.md`).

## Remaining risks or uncertainties
- The two (C) pairs (`("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")` and `("EGR_STUCK_OPEN", "RICH_MISFIRE")`) remain open in `gate_exposed_t_aud_934` pending external research answers to the two questions above.

## Cowork review correction (2026-12-19)
Second review (`recheck/reviews/T-AUD-934-R_review.md`, Opus read-only, APPROVE-WITH-NOTES) upheld: the masking rule uses strict `>`/`<`, so the box faces hc == 1000, o2 == 3.0, nox == 50 fall to `_candidate_rank` (IGNITION_MISFIRE). Cowork corrected the `REASONING_RESOLVED` comment in `test_validators.py` and added `test_egr_stuck_open_vs_ignition_misfire_on_masking_face_falls_to_rank`. gaslab 606 passed, 1 skipped, 4 deselected.
