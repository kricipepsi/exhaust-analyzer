# Result

## Status
partial

The work is done, Correction 1 included. Criterion 1 is not met: one comlab test is red, in a file that this row may not edit.

## Summary

COMLab no longer reads `FLAT_CAMSHAFT`, and only CT-006 still reads `TIMING_RETARDED`, as Correction 1 (B152) rules. No rule score moves on any gas
state that can arrive.

- **One red test needs Cowork.** `labs/comlab/tests/e2e/test_chemical_signature_surface.py:18` pins 37 members; there are now 36.
  `### Files to touch ###` does not list `tests/e2e/`. Fix: `37` -> `36` on that line.
- **Correction 1 arrived mid-session.** `db8475e7` changed the task file after I read it. My first commit `7eb88457` cut the CT-006 row and the
  `TIMING_RETARDED` members; `7994e02d` restores them. Between those two commits CT-006 fires at 0.7 on healthy gas with one cam code, so take the pair together.

The blocker record has three SOFT findings: CT-006 (closed by the correction), the e2e pin, and CT-002's description.

## Files changed

- `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/schema_v2.py`, `labs/comlab/comlab/schemas/vocabulary.py`
- `labs/comlab/registry/rules/`: `cam_timing.json` (CT-002 description only), `catalyst_failure.json`, `ecu_fault.json`, `sensor_fault.json`
- 13 test files in `labs/comlab/registry/tests/`, 3 in `labs/comlab/tests/unit/`, 2 in `apps/wired/tests/` (one comment and one docstring)
- `apps/wired/audit_tasks/codeaudit/`: `candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
- `RULINGS.csv`, `FACTS.csv`, `FACT_MEMBERS.csv` and `labaudit/`: no change was needed

### Deleted tests (11 ids)

| test | why |
|---|---|
| `test_catalyst_failure_rules.py::test_timing_retarded_as_suggestive` | subject is a deleted row |
| `test_ecu_fault_rules.py::test_ef004_timing_retarded_suggestive` | subject is a deleted row |
| `test_sensor_fault_rules.py::test_timing_retarded_suggestive_in_at_least_two_rules` | subject is two deleted rows |
| `test_t_aud_1103_*::test_lone_suggestive_chemistry_fires_nothing[SF-005]`, `[SF-006]`, `[CF-005]` | subject is a deleted row; the RM-002 case stays, without parameters |
| `test_t_aud_1110_*::test_p0606_fires_alone[FLAT_CAMSHAFT]` | a re-pin would repeat the `NORMAL_OPERATION` case |
| `test_t_aud_1146_*::test_reached_rule_wins[CF-005]` | score includes the deleted row's bonus; no state makes CF-005 win on this input |
| `test_t_aud_1147_*::test_pin_reached_rule_wins[SF-005]`, `[SF-006]` | score includes the deleted row's bonus |
| `test_t_aud_778_d5_d6.py::test_every_signature_validates[FLAT_CAMSHAFT]` | generated from the enum; file not edited |

One assertion also left `test_t_aud_1103_*::test_second_row_still_fires` (SF-005 at 0.75, the same bonus); its RM-002 assertion stays.
CF-005, SF-005 and SF-006 have no "reached rule wins" pin now.

### Re-pinned tests

| test | state used |
|---|---|
| `test_no_fault_rules.py::test_clean_no_dtc_payload_routes_to_no_fault` | `NORMAL_OPERATION` |
| `test_no_fault_rules.py::test_no_fault_does_not_shadow_clean_gas_ecu_sensor_fault` | `NORMAL_OPERATION` (`POA_SIGNATURE` gives IF-003) |
| `test_schema_v2.py` `VALID_RULESET` | `POA_SIGNATURE` |
| `test_t_aud_1109_*` (5 cases) | `UNCLASSIFIED` (`POA_SIGNATURE` gives IF-003; `NORMAL_OPERATION` gives "No fault detected" in the no-code case) |
| `test_t_aud_1147_*` `[SF-007]` | `POA_SIGNATURE` |
| `test_t_aud_590_*` (3 tests, renamed `flat_cam` -> `clean_gas`) | `NORMAL_OPERATION` |
| `test_t_aud_775_d2_*` (2 tests, renamed `timing_retarded` -> `shared_state`) | `POA_SIGNATURE` |
| `test_t_aud_904_*` detector guard | `POA_SIGNATURE` |
| `test_t_coma_28_*::test_lc002_does_not_fire_without_its_chemistry` | `POA_SIGNATURE` |
| `test_schema_v2.py::test_chemistry_state_count`, `test_vocabulary.py::test_wiki_drift_guard[ChemicalSignature]` | count 37 -> 36 |

## Commands executed

The Verification steps before and after; `resync_register.py --register comlab-code --base 98e0c190 --apply --drop-gone`; `check_code_claims.py`;
`extract_code_candidates.py --coverage`; `facts.py build`; ruff, ruff S, pyright; `audit/tools/isolation.py`; before/after rule-score and `diagnose()` comparisons.

## Validation evidence

| step | base `98e0c190` | after, `947b6efd` |
|---|---|---|
| 1 comlab | 1596 passed, 5 skipped | **1 failed**, 1584 passed, 5 skipped |
| 2 wired | 401 passed | 401 passed |
| 3 ui | 214 passed | 214 passed |
| 4 v7 (exported trees) | 125/270 | 125/270 |
| 5 grep | the R1 lines | `FLAT_CAMSHAFT`: nothing. `TIMING_RETARDED`: CT-006 (`cam_timing.json:123` description, `:127` row) and the two members |
| 6 register sweep | 2 failed (`rest`, uncommitted T-AUD-1362 edit); 49 passed once that row committed | 49 passed |
| 7 status | clean | this row's three documents, before the last commit, and `T-AUD-1356.md` of a parallel row |

- Score comparison (Correction 1), export of the base against the clone, 1,262,625 scores of 75 rules: 0 moves on every state that can arrive. On
  `TIMING_RETARDED` itself CF-005, EF-004 (0.90 -> 0.85), SF-005 and SF-006 move, because their rows for it are cut. CT-006 does not move.
- R3: no test pinned EF-004's score on `TIMING_RETARDED` gas, so no EF-004 pin changed.

## Criteria

| # | result | evidence |
|---|---|---|
| 1 | NOT MET | 1 failed: the e2e count pin, outside the scope. The 11 lost ids are named above |
| 2 | MET | wired 401, ui 214, no `failed` |
| 3 | MET | 125/270 on exports of `98e0c190` and `947b6efd` |
| 4 (Correction 1) | MET | step 5 above |
| 5 | MET | `49 passed`; `CLAIMS OK group=comlab` |
| 6 | MET | the file lists of `7eb88457`, `f7f2f1f8`, `7994e02d` and `947b6efd` hold only listed paths |

## Decisions the task did not specify

1. The e2e pin: left red, not edited.
2. CT-002's description: dropped "(TIMING_RETARDED is handled by CT-006; single-state chemistry cannot satisfy both)". Neither R1 nor the correction
   lists it, but criterion 4 lets the grep print only the CT-006 row. The text is still true, so restore it if you prefer.
3. CF-005's description is one sentence that names the state. I kept its other clause: "Marginal catalyst — knock-avoidance timing pull masks catalyst degradation".
4. CF-005's `display_name` still says "masked by retarded ignition timing", with no gas row behind the words ("change no other field").
5. Re-pinned tests stay re-pinned after the correction, because `TIMING_RETARDED` still cannot arrive. I restored the CT-002/CT-006 row test, the
   LC-002 absent-row test and the CT-006 reached-rule case.
6. The docstring counts of the two enums say 36. `_lone_weak_row`'s docstring names neither state, so it is unchanged.
7. The correction and its resync are two more commits, not an amend, because parallel rows had committed on top.

## Pre-existing changes preserved

Parallel rows (T-AUD-1356, 1357, 1358, 1361, 1362, 1364) wrote files or commits on this branch during the session. I staged none of their files.

## Rollback

`git revert 947b6efd 7994e02d f7f2f1f8 7eb88457`, in this order.

## Remaining risks or uncertainties

- CT-006's silence on healthy gas still rests on a row that cannot match (T-AUD-1363).
- Scratch exports and three helper scripts are in `C:/4DApp/recheck/t1353/`. `impl_guard` refused an Edit-tool change to one script there. I stopped
  using the scripts and ran the comparisons in memory; later I wrote only two more `git archive` exports there, for criterion 3.

## Branch

`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 98e0c190..HEAD`, this row's commits only (the others in the range belong to parallel rows; this file is in one more commit on top):

```
947b6efd chore(T-AUD-1353): comlab-code register resync after correction 1; facts rebuilt, unchanged
7994e02d fix(T-AUD-1353): correction 1 (B152): restore the CT-006 TIMING_RETARDED row, the enum member and their tests
f7f2f1f8 chore(T-AUD-1353): comlab-code register resync (274 moved, 5 changed, 4 gone dropped, no claim dropped); facts rebuilt, unchanged
7eb88457 refactor(T-AUD-1353): delete COMLab's TIMING_RETARDED and FLAT_CAMSHAFT readers (GASLab emits neither); 1 e2e count pin outside scope stays red
```
