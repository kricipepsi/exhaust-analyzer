# Result

## Status
completed

## Summary
MW-007's O2 gate is now `(o2 - 0.5) x cylinders < 21.0` (S040), using a new derived pid `o2_rise_x_cylinders`. The pid
reads `metadata.cylinder_count_decoded` and is `None` (the gate abstains) when the count is unknown or below 2. The
P030x `none_present` row is now GATING. The comlab-code register is resynced, CK0484 and CK0488 hold `< 21.0`, and the
RULINGS row CK0484 is CONFIRMED.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-10T15:21:33Z | 2026-12-10T15:26:26Z | 4.9 | ABSENT |

Branch: `git -C repo branch --show-current` -> `audit-T-AUD-408`

`git -C repo log --oneline 98ccc0f6..HEAD` (before the note/result commit):
```
a10f286b audit(T-AUD-408): resync comlab-code register; CK0484/CK0488 now < 21.0; CK0484 CONFIRMED; rebuild facts
7a489d93 fix(T-AUD-408): MW-007 O2 edge scales with decoded cylinder count (S040); P030x none_present GATING
```
A third commit on the same branch adds this RESULT and the progress note, so step 7 prints nothing.

## Files changed
- Commit 1 (`7a489d93`): `labs/comlab/registry/integration_shim.py` (R1, R2), `labs/comlab/registry/rules/mechanical_wear.json`
  (R3), `labs/comlab/registry/tests/test_t_aud_408_o2_rise_x_cylinders.py` (NEW, R4),
  `labs/comlab/registry/tests/test_mechanical_wear_rules.py` (R5).
- Commit 2 (`a10f286b`): `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv`,
  `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`.
  `FACT_MEMBERS.csv` was rebuilt and is byte-identical (no diff).
- Commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-408.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-408.md`.

## Commands executed
- First action, Preconditions, and Verification steps 1, 2, 3, 5 and 6 on the base. Base run `BASE_RUN: 20261210_162213`.
- NEW test file on the base (red gate): `pytest -q registry/tests/test_t_aud_408_o2_rise_x_cylinders.py` gave
  `1 error` (ImportError).
- Scoped tests: `pytest -q registry/tests/test_t_aud_408_... test_mechanical_wear_rules.py test_t_aud_393_...` gave `45 passed`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the touched `.py` files.
- `resync_register.py --register comlab-code --base 98ccc0f6` (dry run), then with `--apply`.
- A `csv`-module edit of claims, crosscheck and RULINGS. Then `facts/facts.py build`.
- Verification steps 1-7, and the report-only `apps/ui` suite.

## Validation evidence
- Step 1: `1044 passed, 5 skipped in 9.25s` (base `1038 passed, 5 skipped`; +6 NEW tests; no failures).
- Step 2: `209 passed in 8.00s`.
- Step 3 (run `20261210_162441`):
  ```
  fault_family 84, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5
  ```
  This equals P3 and the base.
- Step 4:
  ```
  CSV-120 MF-001 -> MF-001 PASS -> PASS
  compared 314
  ```
  This equals P2. The MW-007 sibling `confidence_score` in CSV-120 goes from `1.0` to `0.9500000000000001`.
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`, `gaslab 188/191`, `rest 406/447`, `vinlab 122/122`.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 130,
  DESIGN_PARAMETER 508, OPEN 1132, PARTLY 317`.
- Status counts against the base step 6: **CONFIRMED 129 -> 130, PARTLY 318 -> 317** (CK0484). DESIGN_PARAMETER 508 and
  OPEN 1132 did not change.
- Step 7: empty after commit 3.
- The previous decisive failure is gone: the NEW file failed on import on the base, and now 6 of 6 pass. MW-007 has no
  `o2 lt 4.0` row.
- Report-only `apps/ui`: `138 passed in 12.29s` (baseline 138).
- pyright: `0 errors, 0 warnings, 0 informations`. ruff: `All checks passed!`. ruff S: only S101 (`assert` in tests;
  43 base + 9 NEW). Deployed-layout import: `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | NEW file: `1 error` (ImportError) on the base, 6 passed after. Step 1 `1044 passed, 5 skipped`, step 2 `209 passed`. |
| 2 | MET | `git diff 98ccc0f6 -- labs/comlab/registry/rules/mechanical_wear.json`: description, pid, value and units on the o2 row, and the DTC tier. Nothing else. |
| 3 | MET | Step 3 output equals P3. Step 4 prints `CSV-120 MF-001 -> MF-001 PASS -> PASS`, then `compared 314` (pasted above). |
| 4 | MET | Four `CLAIMS OK` lines and `OK facts`. RULINGS CK0484: `CONFIRMED,,,T-AUD-408,Stale verdict: it attacked o2 < 4.0; the code now holds (o2 - 0.5) x cylinders < 21.0 (S040).` |
| 5 | MET | `git status --porcelain` is empty after commit 3 on `audit-T-AUD-408`. |

## Decisions the task did not specify
- **CK0482 and CK0483.** These claims sit on the CHANGED description line, but their literals did not change, so their
  `value` was left as it was. CK0482's `condition` still reads `MW-007 none_present gate, DEFINITIVE`. R7 names only
  the `value` column, so I left that text as it was.
- **Commit 3.** The note and RESULT go in a third commit, because step 7 must print nothing.
- **R4 test (5) payload.** Gas O2 is supplied as `gas_lab_output.gas_o2`, which is the source of the shim's `o2`
  dispatch.
- **Step 1 baseline.** The base gave `1038 passed`, not the task's `1037`. My own base run is the baseline, as the
  task says.

## Pre-existing changes preserved
None existed. `git status --porcelain` was empty at the First action. The `case_library.html` rewrite was restored
after each step 1 run.

## Rollback
On `audit-T-AUD-408`: `git -C repo reset --keep 98ccc0f6` (this is the task branch, never `main`), or revert the
three commits.

## Remaining risks or uncertainties
- P4 was NOT RUN in isolation. A copy of the base test file outside the clone fails on its `__file__`-relative rule
  path, so it measures nothing. By inspection, only the two R5 tests assert the old o2 edge and the DEFINITIVE tier.
- CK0482 `condition` text says `DEFINITIVE`, but the code is now GATING. Cowork may want a register touch-up.
- CK0484 and CK0488 keep `unit` `% vol` while the code units are now `% x cyl`. R7 asked only for `value`.
- The crosscheck verdict for CK0484 and CK0488 stays `MISMATCH`, because W0419 still says `> 3.0`. R7 did not ask to
  change it.
