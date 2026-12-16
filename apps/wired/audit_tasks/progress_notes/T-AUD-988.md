# T-AUD-988 progress note

## Baseline

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
-> no status line; `audit-T-AUD-fixes-20261211`; `eb812fd5` (BASE).
BASE is one commit after P4's `d2635015` (`git log --oneline d2635015..HEAD` -> `eb812fd5 audit: author T-AUD-988
(GDI carbon widening, high-idle gate, plan required)`).

Preconditions: no `MISSING` line, then `1`, then `labs/gaslab/gaslab/rule_engine.py:0` and
`labs/gaslab/gaslab/resolution.py:0`.
P1: the entry is at ontology lines 330-346 with the stated bounds; `clears_at_2500_rpm: true` at line 336; no `.py`
reader (`grep -rn "clears_at_2500" labs/gaslab/gaslab --include=*.py` -> empty). A second
`clears_at_2500_rpm: true` is on WORN_VALVE_SEALS (line 392).
P2: `sed -n 44,45p labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md` prints the quoted text (closed loop O2 0.3-1.5,
misfire O2 1-4.5, λ 0.98-1.03 / 1.03-1.25, "clears substantially at 2500 RPM").
P3: PROGRESS.md line 120, as cited. P5: NORMAL_OPERATION lambda `{ min: 0.97, max: 1.03 }` (line 113).
P6: `reading_high: GasReading | None = None` at rule_engine.py lines 333, 358, 602.

Verification on BASE: step 1 file absent (`ls` -> No such file); step 2 `542 passed, 1 skipped, 4 deselected in
39.47s`; step 3 empty; step 4 empty.

## Readiness

(a) Starting state matches the task: clean tree, named branch, BASE `eb812fd5`, preconditions as expected, suite
542/1/4.
(b) The new test is not written yet (plan gate). Simulated on BASE: case (b) (replacement reading, below) classifies
UNCLASSIFIED on GDI, not GDI_INTAKE_VALVE_CARBON, because the base box has o2 max 0.5 and λ max 1.0 (reading o2 3.0,
λ 1.1337). That is the intended red. Case (a) is UNCLASSIFIED on BASE for the same reason (λ 1.0274 > 1.0).
(c) Independent values (Brettschneider `lambda_chem`): (a) pinned λ = 1.0323, (b) idle λ = 1.1342, clearing high
λ = 1.0071 (inside NORMAL_OPERATION 0.97-1.03), all VALID. Simulated R1+R2 outcomes are in the table under Plan.
(d) One spec defect, soft (blocker JSON): the pinned (b) reading resolves LEAN_MIXTURE after R1+R2, not
GDI_INTAKE_VALVE_CARBON. Pinned (a) is outside its band (licensed replacement). Nothing else blocks.
(e) Teach-back: widen GDI_INTAKE_VALVE_CARBON to o2 max 4.5 and λ 0.98-1.25, and drop it in
`resolution.apply_differentiators` when the reading is in the deposit-misfire band (λ > 1.03 or o2 > 1.5) and no
clearing 2500 RPM reading is given. Decisive check: the new test file is 17 passed (case (b) red on BASE) and the
gaslab suite is 559 passed, 1 skipped, 4 deselected.

## Assumptions worked past

- BASE is `eb812fd5`, not P4's `d2635015`: the one extra commit is the task authoring. The base suite count is the
  P4 value, so P4 holds.
- Reading (a) replaced (task R5 licence: "lands outside its band"). Pinned hc 200, co 0.3, co2 14.0, o2 1.0, nox 300
  has λ 1.0323 > 1.03, so it is in the deposit-misfire band and the gate drops it with no `reading_high`. Nearest
  valid one-channel change that stays in the closed-loop band with margin: **o2 1.0 -> 0.9** (λ 1.0274, VALID).
  o2 0.95 gives λ 1.0298 (margin 0.0002, rejected as fragile). co2 14.1/14.2 and hc 150 stay above 1.03.
- Reading (b) replaced (NOT covered by the R5 licence; recorded as a soft UNSATISFIABLE finding in
  `T-AUD-988.blocker.json`). Pinned hc 300, co 0.3, co2 13.0, o2 3.0, nox 300 is VALID and inside the new box, but it
  also matches LEAN_MIXTURE (hc 0-300, co2 0-13.6, o2 >= 2.5, λ >= 1.05). LEAN_MIXTURE ranks ahead of the GDI box
  (`_ranking_specificity` 76.68 vs 106.98 after R1), so classify gives LEAN_MIXTURE on GDI with or without the clearing
  `reading_high`, on BASE and after R1+R2. Changing `_candidate_rank` is out of scope (T-AUD-987), and R2 enumerates a
  drop, not a promotion. Chosen: **hc 300 -> 310** (just above the LEAN_MIXTURE hc max 300, "< 300 ppm" GAS_WIKI
  §7.3). Then (b) = GDI_INTAKE_VALVE_CARBON, (c) and (d) = UNCLASSIFIED (base result), and (b) is red on BASE.
  Cowork can rule a different reading in the plan review.
- The clearing test uses the raw ontology NORMAL_OPERATION λ band (0.97-1.03), not the CoC-adjusted band that
  `_matching_fault_candidates` builds at HIGH confidence. R2 names "the NORMAL_OPERATION lambda band (P5)", which is
  the ontology value.

## Plan

### Approach

1. **R1, ontology** (`gas_lab_ontology.yaml`, GDI_INTAKE_VALVE_CARBON entry only):
   - `o2:  { min: 0.0, max: 4.5 }    # wiki: GASWIKI-06A §FAULT_GDI_INTAKE_VALVE_CARBON — O₂ 0.3–1.5 % with the closed
     loop holding, 1–4.5 % when the deposits cause misfire; T-AUD-988`
   - `lambda: { min: 0.98, max: 1.25 } # wiki: GASWIKI-06A §FAULT_GDI_INTAKE_VALVE_CARBON — λ 0.98–1.03 at a
     closed-loop idle; 1.03–1.25 with deposit misfire; T-AUD-988`
   - Two new keys beside `clears_at_2500_rpm` (R2):
     `closed_loop_lambda_max: 1.03  # wiki: GASWIKI-06A §FAULT_GDI_INTAKE_VALVE_CARBON — λ 0.98–1.03 at a closed-loop
     idle; T-AUD-988` and
     `closed_loop_o2_max: 1.5  # wiki: GASWIKI-06A §FAULT_GDI_INTAKE_VALVE_CARBON — O₂ 0.3–1.5 % with the closed loop
     holding; T-AUD-988`.
   - Verification step 3 then prints 4 lines: the two R1 lines and the two R2 keys.
2. **R2/R3, gate** in `resolution.apply_differentiators`, inside the per-candidate loop, after the `dna_gate` check
   and before the `differentiator_edges` check. A new helper in `resolution.py`:

   ```python
   def _deposit_misfire_cleared(entry: dict, reading: GasReading, reading_high: GasReading | None, ontology: dict) -> bool:
       """True unless the reading is in the entry's deposit-misfire band without a clearing 2500 RPM reading (T-AUD-988)."""
   ```
   - Returns True (keep) when the entry has no `clears_at_2500_rpm: true` or no `closed_loop_lambda_max` /
     `closed_loop_o2_max` keys (so WORN_VALVE_SEALS, which carries the flag but no split keys, is unchanged).
   - Returns True when `lambda_chem(reading) <= closed_loop_lambda_max and reading.o2 <= closed_loop_o2_max`.
   - Otherwise returns True only when `reading_high is not None`, NORMAL_OPERATION λ min <= `lambda_chem(reading_high)`
     <= NORMAL_OPERATION λ max, `reading_high.hc < reading.hc` and `reading_high.o2 < reading.o2`.
   - Band edges are read from the ontology: the two new keys on the entry and
     `ontology["faults"]["NORMAL_OPERATION"]["signature"]["lambda"]`. No new literal.
   - Raises nothing new: a missing NORMAL_OPERATION entry raises `KeyError`, as `faults["CATALYST_OVERWHELMED"]`
     does today in the same function.
   - **Why here (R3):** `classify()` Step 4 and `ranking.rank_candidates()` both call
     `rule_engine._resolve_candidates`, which only calls `apply_differentiators`; `_definitive_match` also calls it
     with `[]` (nothing to drop; no rpm route targets GDI_INTAKE_VALVE_CARBON). So both paths see the same drop.
     Rejected: `_matching_fault_candidates` (it has no `reading_high` parameter; adding one changes a signature with
     four call sites). `rule_engine.py` is not edited.
3. **R1 re-pin** in `tests/unit/test_ontology.py::test_t_aud_560_gdi_carbon_rich`: assert o2 `{0.0, 4.5}` and λ
   `{0.98, 1.25}`, docstring reason: RULING_963 Q11 superseded the rich box, "no published source gives a sustained
   rich λ 0.85–1.0 at warm idle" (T-AUD-988). The test name stays (no rename, minimal diff).
4. **R5 tests**, NEW `tests/unit/test_t_aud_988_gdi_carbon.py`, STABILIZED_IDLE, the `_dna()` of `test_t_aud_979` with
   `fuel_delivery_type` as the parameter, "GDI" and "PORT_INJECTION" (choice C4). "PORT" below means that DNA:
   - (a) o2 0.9 reading, no high: GDI -> GDI_INTAKE_VALVE_CARBON; PORT -> not. 2 cases.
   - (b) hc 310 reading + clearing high (hc 60, co 0.2, co2 14.8, o2 0.3, nox 400): GDI -> GDI_INTAKE_VALVE_CARBON;
     PORT -> not. 2 cases.
   - (c) (b) idle, no high: GDI -> not GDI_INTAKE_VALVE_CARBON. 1 case.
   - (d) (b) idle with `reading_high` = the idle reading: GDI -> not. 1 case.
   - (e) one case per changed R1 edge (o2 max, λ min, λ max), read from `load_ontology()`: the value equals the R1
     value and `_signature_matches` holds at the edge and fails just past it (± 0.01). 3 cases.
   - (f) `rank_candidates(...)[0].signature == classify(...)[0]` for (a)-(d) on GDI and PORT. 8 cases.
   - n = **17**. Verification step 1 after: `17 passed`; step 2 after: `559 passed, 1 skipped, 4 deselected`.

### Choices the task leaves open

- C1 Gate place: `resolution.apply_differentiators` (taken) vs `_matching_fault_candidates` (rejected, no
  `reading_high`) vs a post-filter in both `classify` and `rank_candidates` (rejected, two copies to keep in step).
- C2 Gate trigger: data-driven on `clears_at_2500_rpm` plus both split keys (taken) vs a hard-coded fault name
  (rejected: R2 wants the flag read). WORN_VALVE_SEALS keeps its behaviour because it has no split keys.
- C3 Key names: `closed_loop_lambda_max`, `closed_loop_o2_max` (taken; they name the closed-loop band edge P2 states).
- C4 Non-GDI DNA value: "PORT_INJECTION", as R5 says. The suite uses both "PORT" (18 files) and "PORT_INJECTION"
  (`test_dna_view.py`, `test_t_aud_673_d*.py`); no gaslab code reads either value, and both fail the `dna_gate`
  (value "GDI").
- C5 Reading (a) and (b) replacements: see Assumptions.
- C6 "HC and O2 both below the idle values": strict `<` (taken; "clears" means they fall). CO and NOx are not tested
  (R2 names only λ, HC, O2).

### R4 collision audit — new raw pairs (`find_overlaps` / `find_uncovered_overlaps`, R1 in memory)

`find_uncovered_overlaps` gains 8 pairs and loses 1 (GDI_INTAKE_VALVE_CARBON / RICH_MIXTURE). Specificity ratio
(test threshold 0.95) per new pair: CAM_TIMING_ADVANCED 0.015, CAM_TIMING_RETARDED_MAF 0.049, EXHAUST_AIR_LEAK 0.009,
IGNITION_MISFIRE 0.766, LEAN_MISFIRE 0.218, LEAN_MIXTURE 0.214, O2_SENSOR_BIASED_HIGH 0.024, RICH_MISFIRE 0.797. All
are < 0.95, so `test_collision_audit_no_unresolved_overlaps` stays green with no edit (simulated full suite below
confirms). No `REASONING_RESOLVED` edit is planned. The existing `gate_exposed_t_aud_934` entry
(CATALYST_OVERWHELMED, GDI_INTAKE_VALVE_CARBON) stays (ratio 0.977 -> 0.977).

Winners (classify, R1+R2 in memory) on the grid below, for readings where both members of the pair are candidates.
Columns: GDI no high | GDI with a clearing high | PORT:
- CAM_TIMING_ADVANCED: CAM_TIMING_ADVANCED (50+6) | GDI_INTAKE_VALVE_CARBON 50, INCOMPLETE_COMBUSTION 6 (the high
  idle rejects the cam vector, resolution.py) | CAM_TIMING_ADVANCED.
- CAM_TIMING_RETARDED_MAF: no grid reading matches both.
- EXHAUST_AIR_LEAK: EXHAUST_AIR_LEAK 30 | same | same.
- IGNITION_MISFIRE: IGNITION_MISFIRE 46, RICH_MISFIRE 9, CAM_TIMING_RETARDED_MAF 17 | IGNITION_MISFIRE 61, RICH_MISFIRE
  11 | as GDI no high.
- LEAN_MISFIRE: LEAN_MISFIRE 73 | same | same.
- LEAN_MIXTURE: LEAN_MIXTURE 467, LEAN_MISFIRE 35, EXHAUST_AIR_LEAK 26 | same | same.
- O2_SENSOR_BIASED_HIGH: LEAN_MIXTURE 33, EXHAUST_AIR_LEAK 9, O2_SENSOR_BIASED_HIGH 6 | same | same.
- RICH_MISFIRE: IGNITION_MISFIRE 19, RICH_MISFIRE 9, INCOMPLETE_COMBUSTION 7, CAM_TIMING_ADVANCED 8,
  CAM_TIMING_RETARDED_MAF 2 | IGNITION_MISFIRE 19, RICH_MISFIRE 11, INCOMPLETE_COMBUSTION 8 | as GDI no high.
GDI_INTAKE_VALVE_CARBON wins a pair only on GDI with clearing high-idle evidence (CAM_TIMING_ADVANCED pair). In the
LEAN_MIXTURE overlap, LEAN_MIXTURE wins even with the clearing evidence (rank; T-AUD-987 owns `_candidate_rank`).

### Gate population, false pass, false fail

- Checked on: (1) a 640-reading VALID grid, hc {120,200,300,400,500} x co {0.1,0.3,0.6,1.0} x co2 {11..16} x o2
  {0.3..4.5, 10 steps} x nox 300, GDI DNA, no high: R1 alone moves 500 readings to GDI_INTAKE_VALVE_CARBON
  (UNCLASSIFIED 289, INCOMPLETE_OXIDATION 120, POA_SIGNATURE 91); R1+R2 moves 139 (UNCLASSIFIED 105,
  INCOMPLETE_OXIDATION 17, POA_SIGNATURE 17), all in the closed-loop band; 19 BASE GDI readings (λ < 0.98) leave the
  box (UNCLASSIFIED 12, EVAP_CANISTER_SATURATED 5, POA_SIGNATURE 2). (2) a 7008-reading VALID grid (hc to 1200, nox
  {40,300,1500}) for the pair table. (3) The full gaslab suite with R1+R2 patched in memory (`yaml.safe_load` wrapper +
  `apply_differentiators` wrapper, `pytest.main` in-process, no file written): 1 failed
  (`test_t_aud_560_gdi_carbon_rich`, the R1 re-pin), all else passed.
- Runs over: every `classify` / `rank_candidates` / `classify_top3` call with a candidate whose entry has the flag and
  both keys (today GDI_INTAKE_VALVE_CARBON on GDI DNA). Command: Verification step 2.
- False pass (gate keeps a wrong claim): a true lean or vacuum fault whose 2500 RPM reading also normalises (λ in
  0.97-1.03, HC and O2 lower). The existing §8.9 rule says a vacuum lean does normalise at high idle, so the clearing
  test does not separate GDI carbon from a vacuum leak on its own; in the LEAN_MIXTURE overlap rank still picks
  LEAN_MIXTURE. Also the closed-loop band (λ 1.0-1.03, o2 0.5-1.5) now claims GDI carbon with no high idle, as R2
  rules.
- False fail (gate drops a true carbon case): a carbon misfire whose 2500 RPM λ settles just outside 0.97-1.03, or a
  partial clear where O2 does not fall. R2 rejected a numeric "clears by X %" threshold.
- Steps that change what later steps run against: R1 widens two widths, which moves the `_typical_widths` medians
  (o2 1.2 -> 1.45, λ 0.150 -> 0.165) and so every `_ranking_specificity`. 6 pairwise rank orders flip
  (GDI_HPFP_INTERNAL_SEAL_LEAK and VACUUM_REGULATOR_DIAPHRAGM_RUPTURE against IGNITION_MISFIRE, LEAN_MISFIRE,
  LEAN_MIXTURE); none of the 6 pairs overlap (`find_overlaps` -> False for each), so no reading has both as candidates
  and no classify result moves from it.

### Mutants (in memory, after the commit; no file written)

- Revert R1 (o2 max 0.5, λ 0.85-1.0): (a) and (b) fail (λ 1.0274 and 1.1337 above λ max 1.0).
- Drop the R2 gate (helper returns True): (c) fails (GDI_INTAKE_VALVE_CARBON is the only candidate).
- Drop the clearing test (keep only `reading_high is not None`): (d) fails.

### Commands and the paths they write

- Edits: `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/gaslab/resolution.py`,
  `labs/gaslab/tests/unit/test_ontology.py`, `labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py` (new).
- Red gate: write the test file first, run Verification step 1 on BASE code (expect (a), (b) GDI cases and their (f)
  peers to fail; record).
- Inner loop: `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath
  C:/4DApp/.venv/Scripts/python.exe` on the two `.py` files (writes nothing).
- Verification steps 1-4 (pytest with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`; writes nothing).
- Mutants: `$PY -` heredoc that patches in memory (writes nothing).
- Anti-orphan: `grep -rn "closed_loop_lambda_max\|closed_loop_o2_max\|clears_at_2500" labs apps --include=*.py`.
- Commit 1 (code): `git add` the four paths, then `git -c user.name=Claude -c user.email=noreply@anthropic.com commit
  -m "fix(T-AUD-988): ..." -- <paths>`. Commit 2: this note and `results/RESULT_T-AUD-988.md`.

PLAN READY

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-16T09:54:20Z | 2026-12-16T10:00:47Z | 6 | ABSENT |
