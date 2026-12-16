# Result

## Status
blocked

The task's deliverables are done and its Verification is clean (all three criteria MET). The row is `blocked`
because of one consumer regression this change causes: `apps/wired/tests/test_oil_cases.py`, fixture MW-009. The fix
is outside the write scope and needs a Cowork ruling (soft finding, `progress_notes/T-AUD-988.blocker.02.json`).

## Summary
- R1: GDI_INTAKE_VALVE_CARBON o2 max 0.5 -> 4.5, lambda 0.85-1.0 -> 0.98-1.25, cited to GASWIKI-06A (RULING_963 Q11).
- R2/R3: new `resolution._deposit_misfire_cleared`, called in `apply_differentiators` after the `dna_gate` check, so
  `classify()` and `rank_candidates()` both see it. It is the first reader of `clears_at_2500_rpm`. It also reads two
  new keys, `closed_loop_lambda_max: 1.03` and `closed_loop_o2_max: 1.5`, and the NORMAL_OPERATION lambda band. Above
  the closed-loop band, the candidate stays only with a VALID 2500 RPM reading whose λ is in that band and whose HC
  and O2 are below the idle values (correction 1 N1: an INVALID high reading is no evidence).
- R1 re-pin of `test_t_aud_560_gdi_carbon_rich`; new 18-case `test_t_aud_988_gdi_carbon.py`.
- R4: the collision audit stays green with no edit (8 new raw pairs, all with specificity ratio < 0.95; see the
  plan).

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (GDI_INTAKE_VALVE_CARBON entry only)
- `labs/gaslab/gaslab/resolution.py`
- `labs/gaslab/tests/unit/test_ontology.py`
- `labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-988.md`, `T-AUD-988.blocker.02.json`, this file

## Commands executed
- The baseline and Preconditions from the First action; Verification steps 1-4 on BASE and after.
- The red gate: the new test file on BASE code.
- Four mutants in memory (`pytest.main` with patched functions).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright`, the `from wired import diagnose` import check,
  and `audit/tools/isolation.py`.
- Consumer suites, each run under the new ontology and under the old one patched in memory: `apps/wired`,
  `labs/comlab`, `labs/comlab registry/tests`, `apps/ui tests` and `apps/wired v7/tests`.

## Validation evidence
- Step 1: `18 passed in 0.46s` (BASE: file absent).
- Step 2: `560 passed, 1 skipped, 4 deselected in 34.47s` (BASE: `542 passed, 1 skipped, 4 deselected`). No `failed`
  or `error` line appears.
- Step 3: ontology lines 337, 338, 343 and 345 carry `T-AUD-988`.
- Step 4: no code-file lines after commit `51117fba`.
- Red on BASE: `5 failed, 13 passed`, including (b)[GDI]. Mutants: revert R1 -> 5 failed; drop the gate -> (c), (d)
  and (g) fail; drop the clearing test -> (d) fails; drop the validity check -> (g) fails.
- Consumer regression: `apps/wired` `1 failed, 321 passed` (old ontology in memory: `322 passed`). The failure is
  `test_oil_cases_route_to_expected_faults: assert 'CF-001' == 'MW-009'`. Other consumer suites show no change.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4, as above |
| 2 | MET | red gate: (b)[GDI] fails on BASE, passes after; (c) gives not-GDI-carbon after (the drop-gate mutant makes it fail) |
| 3 | MET | `git show --stat 51117fba`: four paths, all in Files to touch |

## Decisions the task did not specify
- Reading (a) o2 1.0 -> 0.9 (pinned λ 1.0323 is outside the closed-loop band). Reading (b) hc 300 -> 310 (correction 1
  S1).
- Non-GDI DNA: `PORT_INJECTION`. The clearing test uses the raw ontology NORMAL_OPERATION λ band (0.97-1.03), not the
  CoC-adjusted band. "Below" is strict `<`.
- The gate applies only to an entry with `clears_at_2500_rpm` and both split keys, so WORN_VALVE_SEALS is not gated.
- `baseline.sh` was not run (each package may take 600 s, over the 5-minute limit). Each consumer suite was run
  instead.
- The approved change was committed despite the apps/wired regression (soft triage: one local commit, reversible).

## Pre-existing changes preserved
None existed: the tree was clean at the start.

## Rollback
`git -C C:/4DApp/repo revert 51117fba` (the code). The note and result files are this row's records.

## Remaining risks or uncertainties
- **The open finding:** the closed-loop band (λ 0.98-1.03, O2 up to 1.5) claims GDI carbon from idle gas alone on any
  GDI car. MW-009 (GDI turbo, worn turbo seals, λ 1.0, O2 0.65) is now GDI_INTAKE_VALVE_CARBON, then CF-001. Its high
  idle also "clears", so requiring `reading_high` would not save it. Options for Cowork: re-pin the fixture expectation,
  rule a narrower closed-loop band (the wiki's O2 floor 0.3 would not exclude O2 0.65), or revert.
- In the LEAN_MIXTURE overlap, LEAN_MIXTURE wins even with clearing evidence (rank; T-AUD-987).
- A vacuum leak whose 2500 RPM reading also normalises passes the clearing test.

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline eb812fd5..HEAD
51117fba fix(T-AUD-988): GDI_INTAKE_VALVE_CARBON on its 963-Q11 bounds; deposit-misfire band needs a clearing VALID 2500 RPM reading
dfdf0db2 audit: T-AUD-988 plan approved with correction 1
```
`dfdf0db2` is Cowork's approval commit; `51117fba` is this row's code commit. The note and result go in a second
commit (below).
