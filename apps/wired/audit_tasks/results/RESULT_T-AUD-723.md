# Result

## Status
completed

## Summary
F-D2-26: 8 of the 9 orphan scenarios of `labs/gaslab/docs/BDD_GASLab.md` now have a test that the BDD trace finds,
in the new module `labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py` (9 tests: the catalyst test runs for both
catalyst faults). The ninth scenario (line 298, "No surviving candidate yields normal operation") contradicts the code
(R2). It gets no test and stays an orphan, and is recorded below as finding F1.

**Verdict on `BDD_GASLab.md:30-34`** ("A diluted or contaminated sample halts the diagnosis"): **the scenario was wrong and
the code is right.** Its parenthetical said that a sum below 14 matching the EXHAUST_AIR_LEAK bounds for HC, CO and O2
returns EXHAUST_AIR_LEAK. The code also requires CO + CO2 > 6 (`rule_engine._is_low_triangle_exhaust_air_leak`,
T-GASA-1; wiki `04_inter_gas_grammar_validity_gates.md:57` dilution screen). Evidence from `classify`:
HC 50 / CO 0.2 / CO2 5.0 / O2 8.0 → (SAMPLE_INVALID, INVALID), but the same with CO2 7.0 / O2 6.0 →
(EXHAUST_AIR_LEAK, EXTERNAL_O2_SUSPECT). I edited lines 32-33 to state the CO + CO2 > 6 condition. No other line changed.

## Files changed
- `labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py` (created, commit 1)
- `labs/gaslab/docs/BDD_GASLab.md` (lines 32-33, commit 1)
- `apps/wired/audit_tasks/progress_notes/T-AUD-723.md` (created, commit 2)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-723.md` (created, commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → empty, `audit-T-AUD-fixes-20261211`, `261c3ff7` (BASE).
- Preconditions loop → `checked`, no `MISSING`.
- Verification steps 1-3 (exact commands of the task), before and after.
- `pytest -q tests/unit/test_t_aud_723_bdd_orphans.py`; `pytest --ignore=<new file>` for the base count.
- R4 mutations: 9 sed mutations of the asserted values in copies under `C:/4DApp/recheck/T-AUD-723/` (table in the note).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …`, deployed-layout import of `wired.diagnose`.

## Validation evidence
- Step 1 before: `RESULT: scenarios=40 orphans=9` (lines 68, 73, 144, 274, 293, 298, 303, 322, 328).
- Step 1 after: `ORPHAN BDD_GASLab.md:298 'No surviving candidate yields normal operation' … live=0` / `RESULT: scenarios=40 orphans=1`. The only orphan left is the contradicted title (F1), as step 1 allows.
- Step 2 after: `330 passed, 1 skipped, 4 deselected in 13.41s`. Base measured without the new file: `321 passed, 1 skipped, 4 deselected`. 321 + 9 = 330; no `failed`, no `error`. (The task's base figure of 314 is stale: tests landed between ffdc5aa1 and BASE.)
- Step 3: see `## Pre-existing changes preserved`.
- ruff: All checks passed; `--select S`: 23 × S101 (`assert` in a test), the same convention as `test_rule_engine.py` (166 × S101); pyright: 0 errors, 0 warnings; import sanity OK.
- R4: every test fails when its asserted value is changed (note, `## R4 mutations`).

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Step 1 prints the after-state | MET | `orphans=1`, the contradicted title only (F1) |
| 2 | RESULT states the verdict on `BDD_GASLab.md:30-34` | MET | `## Summary`: scenario wrong, code right, lines 32-33 edited |
| 3 | Step 2 passes | MET | `330 passed, 1 skipped, 4 deselected` |
| 4 | `git diff $BASE --stat` lists only Files-to-touch paths | MET for this row's commits | `git diff 261c3ff7 --stat` also lists 9 T-AUD-677 paths from Cowork's commits 9887a796, 4ad34405, ece6a08a, made on this branch during the session. The diff of this row's own commits (`git diff ece6a08a HEAD --stat`) lists only the 4 Files-to-touch paths |

## Decisions the task did not specify
- Line 298 gets no test (R2 beats R1 for a contradicted scenario). Step 1 therefore expects `orphans=1`.
- In the lines 30-34 edit I left out the T-AUD-575 CO-floor waiver. "The EXHAUST_AIR_LEAK bounds" reads as the effective bounds, and I found no wiki section to cite for the waiver.
- "Identical across process restarts" is tested with 3 subprocesses at PYTHONHASHSEED 0, 1, 4242. The tie itself uses a two-fault synthetic ontology, because the real ontology has no co-surviving full tie (the one exact rank tie, VR diaphragm / GDI HPFP, is split by DNA gates).
- The catch-all test uses a real ontology pair: EVAP_CANISTER_SATURATED (catch_all, width 5416.5) against INCOMPLETE_COMBUSTION (specific, width 19940.03). Only the catch_all flag can make the specific fault win there.
- Self-correction: I first edited the air-rich scenario (line 39) by misreading the range. I reverted it with `git restore` before any commit (note, `Assumptions worked past`).

## Findings for Cowork (no edit made, outside the write scope)
- **F1** `BDD_GASLab.md:298-301`: the Then clause says NORMAL_OPERATION. The code emits UNCLASSIFIED for an empty candidate set (63e63ee1, T-AUD-374; wiki `06b_fault_atlas_valvetrain_egr_combustion.md:153`). The scenario is stale. Evidence: HC 10 / CO 0.1 / CO2 16.5 / O2 0.1 / NOx 50 → candidates `[]`, (UNCLASSIFIED, VALID). Once the scenario is fixed, its trace keys need a new mapping and a test.
- **F2** `BDD_GASLab.md:39`: the air-rich band reads 16-18. The code and wiki (`04_…validity_gates.md:48-49`, T-AUD-555) use (17.5, 18].
- **F3** `BDD_GASLab.md:24`: the VALID band reads 14-16. The code and wiki use [14, 17.5].

## Pre-existing changes preserved
Files of parallel row T-AUD-678, untracked and not touched: `apps/wired/audit_tasks/progress_notes/T-AUD-678.md`,
`audit/logic_20261213/areas/T-AUD-678.md`, `audit/logic_20261213/probes/T-AUD-678/`. Cowork's T-AUD-677 commits on the
branch were not touched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> <commit 1>` on `audit-T-AUD-fixes-20261211`. Both commits touch only this row's 4 paths.

## Remaining risks or uncertainties
- The tie test pins `min()` keeping the first of equal keys in candidate order, plus candidate order following ontology declaration order. A refactor to a sort with a different tie rule would fail it, which is the intended guard.
- The wear-family test calls `apply_differentiators` directly with a hand-built candidate list, because no single real reading makes all four family members co-survive. It checks the resolution step, not a full `classify` path.

## Branch and log
Taken just before commit 2 (this file is in commit 2, so commit 2's own sha cannot be pasted here; it is the next
commit on top of cd2ec4de, `docs(T-AUD-723): note and result`):

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 261c3ff7..HEAD
cd2ec4de test(T-AUD-723): back 8 GASLab BDD orphan scenarios with tests; align diluted-sample scenario to the dilution screen
ece6a08a docs(T-AUD-677): note and result (committed by Cowork)
4ad34405 T-AUD-677: accept (ledger)
9887a796 audit(T-AUD-677): UI payload logic area file, 5 defects with probes
```

The T-AUD-677 commits are Cowork's; cd2ec4de and commit 2 are this row's.
