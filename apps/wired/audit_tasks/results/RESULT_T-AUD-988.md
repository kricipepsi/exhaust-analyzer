# Result

## Status
completed

Correction 2 resolves blocker record 02 (the MW-009 regression). All Verification steps, including the new step 5
(apps/wired `322 passed`), are as expected.

## Summary
- R1: GDI_INTAKE_VALVE_CARBON o2 max 0.5 -> 4.5, lambda 0.85-1.0 -> 0.98-1.25, cited to GASWIKI-06A (RULING_963 Q11).
- R2/R3 (with corrections 1 and 2): new `resolution._deposit_misfire_cleared`, called in `apply_differentiators`
  after the `dna_gate` check, so `classify()` and `rank_candidates()` both see it.
  - It is the first reader of `clears_at_2500_rpm`. It also reads `closed_loop_lambda_max: 1.03`,
    `closed_loop_o2_max: 1.5` and the NORMAL_OPERATION λ band.
  - A reading in the closed-loop band drops the candidate, with or without a high-idle reading (correction 2).
  - In the deposit-misfire band the candidate stays only with a VALID 2500 RPM reading whose λ is in the
    NORMAL_OPERATION band and whose HC and O2 are below the idle values (correction 1 N1).
- Tests:
  - R1 re-pin of `test_t_aud_560_gdi_carbon_rich`.
  - New 18-case `test_t_aud_988_gdi_carbon.py`; case (a) now expects not GDI carbon (correction 2).
  - One high-idle-gated GDI_INTAKE_VALVE_CARBON probe each in `test_rule_engine_reachability._collect_reachable`
    and `test_validators.test_chemical_signature_30_values_emit`.
- R4: the collision audit stays green with no edit (8 new raw pairs, all with specificity ratio < 0.95; see the
  plan).

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (GDI_INTAKE_VALVE_CARBON entry only)
- `labs/gaslab/gaslab/resolution.py`
- `labs/gaslab/tests/unit/test_ontology.py`, `test_rule_engine_reachability.py`, `test_validators.py`
- `labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-988.md`, `T-AUD-988.blocker.02.json`, this file

## Commands executed
- The baseline and Preconditions; Verification steps 1-4 on BASE; steps 1-5 after correction 2.
- Red gates: the new test file on BASE code, and case (a) on the correction-1 code.
- Five mutants in memory (`pytest.main` with patched functions).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright`, the `from wired import diagnose` import check,
  and `audit/tools/isolation.py`.
- Consumer suites: `apps/wired`, `labs/comlab`, `labs/comlab registry/tests`, `apps/ui tests`, `apps/wired v7/tests`.

## Validation evidence
- Step 1: `18 passed in 0.43s` (BASE: file absent).
- Step 2: `560 passed, 1 skipped, 4 deselected in 32.31s` (BASE: `542 passed, 1 skipped, 4 deselected`).
- Step 3: ontology lines 337, 338 (R2 keys), 343 (o2) and 345 (lambda) carry `T-AUD-988`.
- Step 4: no code-file lines after commit `f4d4b796`.
- Step 5: apps/wired `322 passed in 31.57s`. This was `1 failed, 321 passed` after correction 1, so the previous
  decisive failure, `test_oil_cases_route_to_expected_faults: assert 'CF-001' == 'MW-009'`, is gone.
- No step prints `failed` or `error`.
- Red on BASE: `5 failed, 13 passed`, including (b)[GDI]. Case (a) fails on the correction-1 code (closed-loop
  pass-through).
- Mutants:
  - Restore the pass-through: 2 failed (both (a) cases).
  - Drop the gate: 5 failed.
  - Drop the clearing test: (d) fails.
  - Drop the validity check: (g) fails.
  - Revert R1: 4 failed ((b)[GDI] and the three (e) cases).
- Other consumer suites: comlab 1293 passed, 5 skipped; registry 774 passed, 5 skipped; apps/ui 169 passed;
  v7 61 passed.
- Static checks:
  - ruff passes on every touched `.py` file.
  - `ruff --select S`: 0 in `resolution.py`; the test files have only pytest `assert` hits (S101).
  - pyright: 0 errors.
  - Isolation: `violations: 1`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-5, as above |
| 2 | MET | (b)[GDI] fails on BASE and passes after; (c) gives not-GDI-carbon after, and the drop-gate mutant makes it fail |
| 3 | MET | `git show --stat 51117fba f4d4b796`: only gaslab ontology, `resolution.py` and `tests/unit/` paths, all in Files to touch (correction 2 names the two reachability tests) |

## Decisions the task did not specify
- Reading (a) o2 1.0 -> 0.9 (pinned λ 1.0323 is outside the closed-loop band). Reading (b) hc 300 -> 310 (correction 1
  S1).
- Non-GDI DNA: `PORT_INJECTION`. The clearing test uses the raw ontology NORMAL_OPERATION λ band (0.97-1.03), not the
  CoC-adjusted band. "Below" is strict `<`.
- The gate applies only to an entry with `clears_at_2500_rpm` and both split keys, so WORN_VALVE_SEALS is not gated.
- Correction 2, case (a): the two GDI cases (no high, clearing high) replace the PORT_INJECTION (a) case, so n stays
  18.
- Reachability probes: `dna_variants[1]` (GDI) in `_collect_reachable`; `dna_gated` (GDI, EGR) in the validators
  test. Both give GDI_INTAKE_VALVE_CARBON.
- `baseline.sh` was not run (each package may take 600 s, over the 5-minute limit). Each consumer suite was run
  instead.

## Pre-existing changes preserved
None existed: the tree was clean at each start.

## Rollback
`git -C C:/4DApp/repo revert f4d4b796 51117fba` (the code). The note, blocker and result files are this row's records.

## Remaining risks or uncertainties
- GDI carbon is now claimed only with a clearing high-idle reading. A GDI carbon car tested at idle only, or one in the
  closed-loop band, is not named (this is the ruled trade-off).
- In the LEAN_MIXTURE overlap, LEAN_MIXTURE wins even with clearing evidence (rank; T-AUD-987).
- A vacuum leak whose 2500 RPM reading also normalises passes the clearing test.

Branch and log (before the final docs commit, which adds the note and this file):
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline eb812fd5..HEAD
f4d4b796 fix(T-AUD-988): correction 2, closed-loop band drops GDI carbon; high-idle-gated reachability probes
f8e912b1 audit: T-AUD-988 result correction 2 (closed-loop band excluded; MW-009)
db01666b docs(T-AUD-988): progress note, blocker record 02 (apps/wired MW-009 regression), result
51117fba fix(T-AUD-988): GDI_INTAKE_VALVE_CARBON on its 963-Q11 bounds; deposit-misfire band needs a clearing VALID 2500 RPM reading
dfdf0db2 audit: T-AUD-988 plan approved with correction 1
```
The `audit:` commits are Cowork's; the `fix(`/`docs(` commits are this row's.
