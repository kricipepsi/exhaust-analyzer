# T-AUD-370 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: the T-AUD-367 survey (Q2) and the Cowork probe `C:/4DApp/recheck/scratch/t370/survey.md`. The handoff's single
row "step-5 fallback" was split strictly (operator 2026-12-05) into T-AUD-370 (contract value, tier 2), T-AUD-372
(emitter, tier 3, plan) and T-AUD-373 (other vocabulary copies, docs). Tier 2, Opus 5.5 medium headless (agy out).

### Verified context ###
1. Probe over v7 (314 classify calls, base `audit-T-AUD-359`): definitive/early 68, step-5 single 63, step-5 multi 183,
   empty 0. Multi with NORMAL 56; catch-all only 31; one non-catch-all 80; two or more non-catch-all 16
   (TIMING_RETARDED 13, FLAT_CAMSHAFT 2, WORN_PISTON_RINGS 1). Command: `recheck/scratch/t370/probe.py`.
2. `integration_shim.py::_build_observation`: `ChemistryState(chem_raw)` inside `try`, `except ValueError: None`.
3. Enum-count pins of 34: gaslab `test_contracts.py` (two), comlab `test_chemical_signature_surface.py`,
   `test_vocabulary.py` `(V.ChemicalSignature, OBD, 34)`, registry `test_schema_v2.py`. `test_family_map.py`
   `test_all_32_signatures_mapped` is a set equality.
4. `test_vocabulary.py::test_wiki_drift_guard` asserts each value appears in `docs/Vocabulary/OBD_VOCABULARY.md`: the
   §17 edit must land with the code (so it is in this row, not T-AUD-373).
5. `UNCLASSIFIED` occurs nowhere in the code or the two vocabulary files (grep count 0).
6. Base: gaslab 281 passed, 2 skipped, 4 deselected; comlab 1001 passed, 5 skipped; apps/wired 200 passed.

### Rulings and the tradeoff that lost ###
- R1 new member. Lost: SAMPLE_INVALID reuse (false claim about the sample); None signature (type change everywhere).
- R2 no family. Lost: `no_fault` (calls an undecided reading healthy).
- R3 explicit None in the shim. Lost: a live UNCLASSIFIED observation (would pass `_strict_support` as a fault state).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED (after B28) | WIP commit 6b9322ff + the three B28 test edits, then restored: `283 passed, 2 skipped, 4 deselected` |
| step 2 | RAN (base) | `1001 passed, 5 skipped` |
| step 3 | RAN (base) | `200 passed` |
| step 4 | DEFERRED | counts block equal to the base |
| step 5 | DEFERRED | only `compared 314` |
| step 6, step 7 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 8 | DEFERRED | empty |

### Exclusivity ###
Touches the code and docs registers (R6): one register row at a time. T-AUD-372 waits for this row.

### Progress hook ###
T-AUD-370: chemical-state value UNCLASSIFIED in 3 mirrors + 2 vocab sections; no family; shim no evidence; corpus 0.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

### Correction history ###
- 2026-12-10 (B27): hard hand-back, SCOPE. `### Files to touch ###` wrapped bullets lost their `MODIFY` tag on the
  continuation lines, and the R6 bullet named no path, so `impl_guard.parse_allow_list` allowed 9 of the paths. Rewritten
  one path per line, the R6 register CSVs named (29 allow-list entries, checked with `parse_allow_list`). Resumed in the
  same session.
- 2026-12-10 (B28): hard hand-back, UNSATISFIABLE. Three gaslab pins tie every enum value to an ontology box or to
  reachability (`test_ontology.py::test_34_fault_entries`, `test_resolution.py::test_no_orphan_after_resolution`,
  `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable`); R4 forbade touching them. Ruling:
  exclude UNCLASSIFIED from the two ontology pins, defer it in reachability until T-AUD-372. Author missed them because
  step 1 was DEFERRED, not simulated.
