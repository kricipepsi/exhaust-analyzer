# Result

## Status
completed (with one SOFT finding for Cowork to rule on: `progress_notes/T-AUD-814.blocker.json`)

## Summary
EF-004's P0606 `dtc_evidence` row is now `GATING`, so EF-004 does not fire on TIMING_RETARDED gas without P0606.
Probe D2 prints `NOREPRO D2`. A new registry test pins both sides: no DTC means no EF-004, and P0606 fires EF-004.
The four D2-artefact pins are re-pinned per R3a-d. R3c as written cannot pass: the running session now abstains on
the floor (MW-006 at 0.65). I replaced only its `assert not v.abstained` with the not-gated signature
(`fault_family != "non_starter" and abstain_reason != "no_rule"`). I reproduced the failure on Cowork's rehearsal
commit a112cbca and on BASE, so no parallel row caused it.

## Files changed
- `labs/comlab/registry/rules/ecu_fault.json`: EF-004 P0606 row, `DEFINITIVE` to `GATING` (line 223).
- `labs/comlab/registry/tests/test_t_aud_775_d2_ef004_gating.py`: NEW, tests R2(a) and R2(b).
- `labs/comlab/registry/tests/test_ecu_fault_rules.py`: R3a (rename, tier, message, docstring).
- `labs/comlab/registry/tests/test_no_fault_rules.py`: R3b (two asserts).
- `apps/wired/tests/test_t_coma_1_non_starter_family_gate.py`: R3c (assert, docstring, and the SOFT one-line substitution).
- `apps/wired/tests/test_t_coma_6_firing_predicate.py`: R3d (`family` parameter and its assert dropped).
- `apps/wired/audit_tasks/progress_notes/T-AUD-814.md`, `T-AUD-814.blocker.json`, this RESULT (commit 2).

## Commands executed
- First action, Preconditions and Verification steps 1-4 on base and after the edits (outputs in the note).
- Red run: `pytest -q tests/test_t_aud_775_d2_ef004_gating.py` on BASE.
- Isolation of the R3c failure: `git archive a112cbca` and `git archive 7b85c2b8` into `C:/4DApp/recheck/t814/`, R1
  plus the R3c edit applied, and the wired test file run with PYTHONPATH on the exported tree.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S --ignore S101`, `py -m pyright --pythonpath ...`, the
  import sanity one-liner, and the blocker validator (`OK`).

## Validation evidence
- Step 1: base `REPRO D2 no DTC, TIMING_RETARDED gas -> EF-004(ecu_fault) 0.9 ...`; after `NOREPRO D2`.
- Step 2: base `728 passed, 5 skipped`; after `730 passed, 5 skipped` (no failed, no error).
- Step 3: no output (case_library.html restored).
- Step 3b: base `282 passed`; after `282 passed in 56.66s`. The earlier decisive failure is gone: before the SOFT
  substitution the after-run printed `1 failed, 281 passed` (R3c's `assert not v.abstained`).
- New test red on BASE: `E       AssertionError: assert 'EF-004' != 'EF-004'`, `1 failed, 1 passed`.
- ruff: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`. Import: `import-ok`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1, 2, 3, 3b and 4 print their after-states (above). 3b reaches `282 passed` only with the SOFT R3c substitution. |
| 2 | MET | R2(a) fails on BASE with `assert 'EF-004' != 'EF-004'` (EF-004 wins with no DTC). R2(b) passes on BASE by design. |
| 3 | MET (on this row's commit) | `git show --stat e99e51d4` lists the six scope paths only. A literal `git diff 7b85c2b8 --stat` shows 22 files, because parallel rows (T-AUD-821, T-AUD-825, Cowork ledger) committed on the shared branch after BASE. |

## Decisions the task did not specify
- R3c: I replaced `assert not v.abstained` with `assert v.fault_family != "non_starter" and v.abstain_reason != "no_rule"`.
  Reason: the kept assert fails with R1 on a112cbca and on BASE (see the blocker record). The replacement is the
  opposite of the gated verdict that the sibling test pins.
- R3a docstring: changed "DEFINITIVE tier" to "GATING tier" so it matches the re-pinned assertion.
- R3d parametrize: `@pytest.mark.parametrize("case_id", ["YAML-PDF_4G_05"])`. I left the T-AUD-798 comment above it
  unchanged.
- BASE is `7b85c2b8`: Cowork's correction commit landed between my First-action commands.

## Pre-existing changes preserved
I did not touch the parallel rows' files. At the finish the uncommitted lines were
`labs/comlab/comlab/core/horizon_context_injector.py`, `labs/comlab/tests/unit/test_horizon_context_injector.py`,
`labs/comlab/tests/unit/test_t_aud_671_d12_injector_copy.py` and `apps/wired/audit_tasks/progress_notes/T-AUD-825.md`
(T-AUD-825). T-AUD-825 has since committed some of them as f67fe314.

## Rollback
`git revert e99e51d4` on `audit-T-AUD-fixes-20261211` (and the docs commit). To undo only the R3c substitution,
restore that one line.

## Remaining risks or uncertainties
- Cowork must rule on the R3c substitution.
- After R1, the idle-stoich running session abstains on the floor instead of naming EF-004. This is the intended effect
  of D2, but any UI or golden path that expected an ECU verdict on gas alone now gets an abstention. Only the four named
  pins showed it in the registry and wired suites. I did not run the apps/ui suite, because the task did not name it.
- `C:/4DApp/recheck/t814/` holds the two exported trees from the isolation run (throwaway).

## Branch and log
See the appended lines below.

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 7b85c2b8..HEAD (this row: e99e51d4, 516b3f70; others are parallel rows)
516b3f70 docs(T-AUD-814): progress note, blocker record and result
44ec3198 docs(T-AUD-825): progress note and RESULT
e99e51d4 fix(T-AUD-814): EF-004 P0606 row GATING so EF-004 needs P0606 (T-AUD-775 D2)
f67fe314 fix(T-AUD-825): injector returns a deep copy of the aggregator's horizon mask (T-AUD-671 D12)
d7f02e3b ledger: T-AUD-821 accepted (score 5, tier 1 Cowork review; probe NOREPRO, comlab 1159 passed)
6f390eab docs(T-AUD-821): progress note, blocker record and result
829d50f2 audit: T-AUD-803 accepted (score 5, Codex APPROVE; soft >=3 re-pin upheld); T-AUD-825 correction 01 (B65)
28847ce3 ledger: T-AUD-820 (score 4; Cowork mutant-guard test after Codex) and T-AUD-818 (score 5; Codex R3(c) finding ruled out of scope: DNA-ticked triage unchanged by design) accepted
8c1c123a fix(T-AUD-821): VPWR rail qualifier set before detect() early returns (T-AUD-671 D8)
36e9dbed test(T-AUD-820): mutant guard for the raw-score margin (Codex second review)
269bf6b1 docs(T-AUD-803): progress note, blocker record and result
$ git status --porcelain (before this docs amendment)
```
