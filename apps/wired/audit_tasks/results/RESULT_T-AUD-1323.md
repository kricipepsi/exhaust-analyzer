# Result

## Status
completed

## Summary
GASLab no longer names a worn-engine part: the wear block, the four boxes (`WORN_ENGINE`, `WORN_VALVE_SEALS`, `WORN_PISTON_RINGS`, `POA_SIGNATURE`)
and the ring route are deleted. A catalyst dead at both speeds stays `CATALYST_OVERWHELMED`. v7 moves only `EXP-N018` and `MECH-005`.
**Please check two results:** the `MW-002` oil fixture now reads `RM-001` at confidence 1.0, and two facts changed status (Remaining risks).

## Files changed
- Code: `resolution.py`, `rule_engine.py`, `gas_lab_ontology.yaml` (35 faults to 31).
- New test: `test_t_aud_1323_no_wear_leaf.py` (10 cases).
- Registers: `candidates_gaslab.csv`, `claims_gaslab.csv`, `crosscheck_gaslab.csv` (25 rows dropped), `gaslab_docs_claims.csv` (2 `same_as` cleared),
  wikiaudit `candidates.csv`, `claims.csv`, `RULINGS.csv` (27 dropped, 12 added), `FACTS.csv`, `FACT_MEMBERS.csv`. 57 claims dropped.

### Tests deleted (gaslab 65 cases, wired 2)
- Whole files: `test_t_aud_1036_poa_co2_max.py` (3), `test_t_aud_1043_trim_split.py` (6), `test_t_aud_989_ring_route.py` (12), `test_t_aud_994_worn_pair_idle_only.py` (4).
- `test_rule_engine.py` (22): `test_worn_valve_seals_idle_hc_drops_at_2500`, `test_worn_piston_rings_load_hc_co_high`, `test_worn_engine_generalised_wear`,
  `test_poa_routes_to_worn_valve_seals_on_sharp_hc_dropoff`, `test_mild_valve_seals_keep_verdict_when_2500_confirms`,
  `test_valve_seal_route_band_edges_with_2500_cleanup` (3), `test_t_aud_635_severe_idle_band_with_2500_cleanup_is_valve_seals` (3),
  `test_t_aud_637_seal_idle_co2_band_is_valid_valve_seals`, `test_poa_routes_to_worn_piston_rings_on_rising_hc_loaded_co`,
  `test_worn_valve_seals_trim_in_stable_band`, `test_worn_piston_rings_trim_negative_load_cut`, `test_valve_seal_hc_but_negative_trim_falls_through`,
  `test_worn_routing_unchanged_when_fuel_trim_none`, `test_poa_routes_to_worn_engine_on_flat_hc_no_cleanup`,
  `test_poa_stays_on_severe_persistent_hc_lambda_mismatch`, `test_mechanical_single_candidate_unchanged`, `test_turbo_seal_submode_gated_on_forced`,
  `test_t_aud_629_valve_seal_2500_lambda_band_is_closed_loop`.
- `test_ontology.py` (2): `test_t_aud_557_rings_2500_co`, `test_t_aud_558_rings_idle_hc`.
- `test_resolution.py` (2): `test_flat_camshaft_vs_worn_piston_rings_resolves_deterministic`, `test_o2_sensor_vs_worn_piston_rings_resolves_deterministic`.
- `test_t_aud_1056_...` (6): tests b (3), c, d, e. `test_t_aud_1160_...` (3): `test_pin_idle_only_worn_engine_stays`, `test_pin_dual_idle_routes_to_wear_parts` (2).
- One each: `test_poa_reading_keeps_poa_signature` (673_d3), `test_wear_family_dropped_when_no_leaf_matches` (723),
  `test_box_edit_does_not_flip_worn_pair` (987), and the `WORN_ENGINE` cases of `test_each_hard_signature_appears` and `test_t_p8_6_target_reachable`.
- Wired: `test_oil_cases_route_to_expected_faults`, `test_o2_zero_turbo_seal_routes_mw009` (1061).

### Tests re-pinned
- `test_35_fault_entries` (now `test_31_fault_entries`), `test_loader_default_path_works`, `test_no_orphan_after_resolution`: 35 to 31.
- `test_t_aud_1334_...::test_no_hc_box_ends_at_the_old_cap`: 16 to 14 (the POA box and the ring route each held one).
- `test_specificity_pairs_have_differentiators`, `test_catch_all_flag_present`: the deleted name removed.
- `test_chemical_signature_30_values_emit`, `test_all_chemical_signature_values_reachable`: the four wear values are now expected to be absent.
- `test_t_aud_673_d5_...::test_valid_reading_high_is_preserved_...`: `WORN_VALVE_SEALS` to `UNCLASSIFIED`.
- `test_t_aud_673_d15_...::test_one_sided_gate_pair_is_reported`: pair `EGR_STUCK_OPEN` / `INCOMPLETE_COMBUSTION`.
- `test_t_aud_987_...::test_box_edit_does_not_rescale_unrelated_fault` (2): `FLAT_CAMSHAFT` 3.46, `TIMING_RETARDED` 3.36.
- `test_t_aud_723_...` (3 tests) and `test_t_aud_991_...`: call `apply_differentiators` in place of the deleted `_resolve_candidates`.
- Wired `test_oil_cases.py`: `test_run_case_cli_prints_fault_code` (`MW-002` to `RM-001`); `test_known_blocked_oil_cases_...` gains MW-001, MW-002, MW-009.
- Two wear probes removed from the fixture `synthetic_grid.py`.

## Commands executed
The six Verification steps before and after; `v7_impact.py`, `v7_diff.py`, `gl_probes.py`; `resync_register.py --apply --drop-gone` (both registers);
`facts.py build`; `check_code_claims.py --group gaslab`; ruff; pyright; `isolation.py`. Raw outputs: `C:/4DApp/recheck/scratch/aud1323/`.

## Validation evidence
| step | base | after |
|---|---|---|
| gaslab | 741 passed, 1 skipped | 686 passed, 1 skipped (-65 deleted, +10 new) |
| comlab | 1633 passed, 5 skipped | 1635 passed, 5 skipped (+2 from T-AUD-1341; this row changed none) |
| wired | 405 passed | 403 passed (-2 deleted) |
| v7 | 125/270 | 125/270 |
| register sweep | 49 passed | 49 passed |

After these runs one docstring line changed (`5472ca6a`); gaslab and the sweep were rerun on it with the same counts.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | new file passes; on the plain report cut: `FAILED ...::test_dead_catalyst_at_both_speeds_stays_overwhelmed`, `INCOMPLETE_COMBUSTION != CATALYST_OVERWHELMED`, `1 failed, 7 passed` (run before the last 2 cases were added) |
| 2 | MET | no `failed`; counts reconcile in the table above |
| 3 | MET | BASIC and FULL_CITROEN10 each: `EXP-N018` RM-002 -> OPTIMAL_HEALTH~, `MECH-005` IF-003~ -> OPTIMAL_HEALTH~; `NEW FALSE-HEALTHY 0`; WEAR probes: 0 lines with MW-001, 002, 004 or 009 |
| 4 | MET | `49 passed`; `CLAIMS OK group=gaslab candidates 178 covered claims 181` |
| 5 | NOT MET | `git diff $BASE --stat` also lists files of T-AUD-1341, T-AUD-1349 and Cowork, which commit to the same branch. This row's own commits hold only paths in scope |

`markers_gl.py` was NOT RUN: it compares the report's own tree copies and does not measure v7.

## Decisions the task did not specify
- `_definitive_match` calls `apply_differentiators([], ...)`, the first of the two forms R1 offers.
- Yaml section headers go with their own box. `g2.py` would have left `FLAT_CAMSHAFT` under the §7.16 header.
- Tests that could only assert "not a wear state" are deleted, because nothing can make them fail now.
- The new file also pins ignition over-advance and, through `process`, the 2500 RPM trim. The deleted trim-split file covered that forwarding.
- Ten rulings re-anchored: GK0092 to CW0443, GK0093 to W0580, GK0097 to W0592, GK0098 to W0645, GK0099 to W0647, GK0100 to W0597, GK0101 to W0648,
  GK0102 to W0487, GK0103 to W0650, GK0104 to W0651.
- W0652 and W0654 are new ruling rows. Their facts had PARTLY from the `verdicts.csv` rows of GK0105 and GK0107, not from a ruling, and would be `OPEN`.
- Verification step 2 names a path git does not know; no restore was needed (soft finding in the blocker record).
- A third small commit corrects a `rule_engine.py` docstring that still named the deleted box.

## Pre-existing changes preserved
Files of T-AUD-1341, T-AUD-1349 and Cowork were not edited or staged. `T-AUD-1341.blocker.json` and `T-AUD-1349.md` were untracked at the end.

## Rollback
`git revert` this row's commits, newest first (list below).

## Remaining risks or uncertainties
- **`MW-002` (worn valve seals) now gives `RM-001`, rich mixture, at confidence 1.0.** Idle CO is 0.9 % and the 2500 RPM reading is clean. The wear state used to
  replace `RICH_MIXTURE`. The report shows the same move for probe 1289, but this is a confident wrong answer for that fixture, not an abstention.
- On a BMW decode, three WEAR probes (1248 idle only, 1160 CO2 14.4 and 14.5) read `EGR_STUCK_OPEN` / MF-008 0.9. The first two moved there from MW-004. The report notes this.
- **Two facts moved from DESIGN_PARAMETER to PARTLY** (5 surviving claims: CK0460, W0573, W0639, W0670, W0582). Their rulings GK0091 and GK0094 were about the
  deleted code bands, and R4 re-anchors only `OPEN` facts, so an older verdict now decides.
- COMLab rules keyed on the four states get no gas state now: MW-001, 002, 004, 009 and those keyed on `POA_SIGNATURE` in `ignition_fault.json` and `rich_mixture.json`.
- Stale text outside this row's scope: `audits.py:83` names `_append_rpm_routes`; the enum in `contracts.py` and `family_map.py` keep the four values with no producer;
  `labs/gaslab/docs/*` and `labs/gaslab/wiki/*` still describe the wear routes. `test_audits_filtering_edges.py` has the same docstring reference.
- `codeaudit/mismatch_triage.csv` and `triage_input.csv` still name GK0091 and GK0094; both are outside scope and the sweep passes.
- NOT RUN: `audit/tools/baseline.sh`, the audit probes, the ui suite.

## Time
implement, 2026-12-26T23:46:23Z to 2026-12-27T00:11:52Z, 25.5 min, context ABSENT (not shown).

## Branch and log
This row's commits are the T-AUD-1323 `fix`, `chore` and `docs` lines; the commit that holds this file comes after them.
```
audit-T-AUD-fixes-20261211
5472ca6a docs(T-AUD-1323): _candidate_rank docstring no longer names the deleted box
4746869a chore(T-AUD-1323): resync the gaslab-code and wiki registers and facts after the wear route deletion
323b417d T-AUD-1350 registered (research prompt for OBD G2/G5 disputes)
5e3c6ee3 T-AUD-1349: author (OBD G1 split survey)
50c3ee05 fix(T-AUD-1323): gas names no worn-engine part; the dead catalyst keeps its precedence
6ce0b4a1 Ledger: T-AUD-1341 accepted (Opus APPROVE); 1347 widened; T-AUD-1348 registered
da9d52be docs(T-AUD-1341): progress note and RESULT
d6173b4b fix(T-AUD-1341): route_symptom gives cranking the will_not_start directive
416739e0 T-AUD-1341, T-AUD-1323 correction 1: directory lines in Files to touch end with /
61b027b4 T-AUD-1341: author (router cranking is a no-start)
```
