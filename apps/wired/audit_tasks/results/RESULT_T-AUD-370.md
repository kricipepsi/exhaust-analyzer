# Result

## Status
partial

## Summary
Over three rounds, R1-R5, B28 and R6 (comlab-docs, wiki) are done and committed on `audit-T-AUD-370`. `UNCLASSIFIED`
is now the 35th member of the GASLab enum and both COMLab mirrors. It maps to no family, and the COMLab shim treats it
as no chemistry evidence. Steps 1-5 and 7 pass, and the v7 corpus is unchanged (`compared 314`, no case moved).

Step 6 still prints `CLAIMS FAIL` for comlab and gaslab. The comlab-code and gaslab-code registers also rewrite
`codeaudit/crosscheck_{comlab,gaslab}.csv`, which `### Files to touch ###` does not list. The task's rule (line 174)
says to skip such an apply, and I did. That is a soft hand-back: `progress_notes/T-AUD-370.blocker.03.json`.
Earlier records: `blocker.json` (round 1, guard parse) and `blocker.02.json` (round 2, the 3 GASLab pins); B27 and
B28 resolved them.

## Files changed
- `6b9322ff` (R1-R5): `labs/gaslab/gaslab/{contracts,family_map}.py`, `labs/comlab/comlab/schemas/vocabulary.py`,
  `labs/comlab/registry/{schema_v2,integration_shim}.py`, `labs/gaslab/tests/unit/{test_contracts,test_family_map}.py`,
  `labs/comlab/registry/tests/{test_integration_shim,test_schema_v2}.py`,
  `labs/comlab/tests/e2e/test_chemical_signature_surface.py`, `labs/comlab/tests/unit/test_vocabulary.py`,
  `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md`, `labs/gaslab/docs/GAS_VOCABULARY.md`.
- `5543bfe8` (B28): `labs/gaslab/tests/unit/{test_ontology,test_resolution,test_rule_engine_reachability}.py`.
- `eeb9f9dc` (R6): `apps/wired/audit_tasks/labaudit/comlab_docs_{candidates,claims}.csv`,
  `labs/gaslab/audit_tasks/wikiaudit/{candidates,claims}.csv`.
- Commit 3: the progress note, `T-AUD-370.blocker.json`, `.blocker.02.json`, `.blocker.03.json`, and this RESULT.

## Commands executed
- First action, Preconditions, base steps 1, 2, 3, 6 and 7, and the base v7 run (`BASE_RUN: 20261210_092123`).
- The NEW tests on the base (red), then after the change (green). The R3 mutant run.
- `resync_register.py --register <name> --base 77a18ba0` for all 19 registers, then `--apply` for comlab-docs and wiki.
  comlab-code and gaslab-code were applied, then undone with `git restore`.
- Verification steps 1-8.
- py_compile, `py -m ruff check`, `py -m ruff check --select S`, and `py -m pyright --pythonpath ...`.

## Validation evidence
- Step 1: `283 passed, 2 skipped, 4 deselected` (P1 + 2 NEW).
- Step 2: `1002 passed, 5 skipped` (P2 + 1 NEW).
- Step 3: `200 passed` (P3).
- Step 4: 94/175/10/131/75/5, equal to the base run.
- Step 5: `compared 314`, no case line (P5 = 0, P6 = 314).
- Step 6: comlab `CLAIMS FAIL 61 error(s)`, gaslab `CLAIMS FAIL 18 error(s)`; rest and vinlab `CLAIMS OK`. All 79 are
  `drift` in the edited code files (shim 54, contracts 18, schema_v2 7).
- Step 7: `OK facts: 2087 facts, 3803 claims`.
- Red gate: `AssertionError 'UNCLASSIFIED' in {...}`, `AttributeError ... no attribute 'UNCLASSIFIED'`, and
  `ValueError: 'UNCLASSIFIED' is not a valid ChemistryState`.
- Mutant: `assert <ChemistryState.UNCLASSIFIED: 'UNCLASSIFIED'> is None` fails.
- Previous decisive failures absent: no guard refusal, and step 1 has 0 failed (round 2 had 3).
- pyright: `0 errors, 0 warnings, 0 informations`. ruff: `All checks passed!`

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW tests red on the base, green after; mutant fails; steps 1-3 show no failure |
| 2 | MET | `git diff 77a18ba0 -- labs/gaslab/gaslab labs/comlab/comlab 'labs/comlab/registry/*.py'`: only R1-R3 lines. The git glob also matches the R4 registry test files |
| 3 | MET | step 5 prints only `compared 314` |
| 4 | NOT MET | step 6: comlab and gaslab `CLAIMS FAIL` (code-register applies skipped, blocker.03); step 7 `OK facts` |
| 5 | MET | `git status --porcelain` empty after commit 3 (pasted below) |

## Decisions the task did not specify
- `BASE` = `77a18ba0`, the last commit before any code change, for R6 and criterion 2. HEAD at the round-3 First
  action was `278995c1`, which already holds my R1-R5 commit.
- R1-R5 stay in the round-2 WIP commit `6b9322ff`. I did not rewrite history.
- comlab-code and gaslab-code: I skipped the whole register (candidates, claims and crosscheck), not just the
  crosscheck file. A partial apply would leave a register out of step with itself.
- The blocker records of all three rounds are committed in commit 3 as evidence, so that step 8 prints nothing.

## Pre-existing changes preserved
The tree was clean at round 1. The round-1 and round-2 hand-back files are kept and committed.

## Rollback
`git -C repo reset --hard 278995c1` drops `5543bfe8`, `eeb9f9dc` and commit 3. `git -C repo reset --hard 77a18ba0`
also drops `6b9322ff`, but it removes Cowork's B28 correction commit too; to keep that, cherry-pick `278995c1`
afterwards. Both resets are on `audit-T-AUD-370` only.

## Remaining risks or uncertainties
- To close step 6, put `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and `crosscheck_gaslab.csv` in scope.
  Then run `resync_register.py --register comlab-code --base 77a18ba0 --apply` and the same for gaslab-code. Both dry
  runs are clean: no GONE, no CHANGED.
- Nothing emits `UNCLASSIFIED` yet (T-AUD-372). Other "34-value" prose copies are T-AUD-373.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-370`. `git -C repo status --porcelain` after commit 3: empty
(step 8). `git -C repo log --oneline 77a18ba0..HEAD` before this RESULT-only commit:
```
75890f1c docs(T-AUD-370): progress note, hand-back records and RESULT
eeb9f9dc chore(T-AUD-370): resync comlab-docs and wiki registers (R6; code registers skipped, see note)
5543bfe8 test(T-AUD-370): exclude UNCLASSIFIED from 3 gaslab enum-to-ontology pins (B28)
278995c1 correct T-AUD-370: R4 excludes UNCLASSIFIED from 3 gaslab enum pins (B28)   (Cowork)
6b9322ff feat(T-AUD-370): add UNCLASSIFIED chemical state (R1-R5; WIP, blocked: 3 gaslab tests)
```
