# T-AUD-815 progress note

BASE = d415eab9 (branch `audit-T-AUD-fixes-20261211`). Start 2026-12-14T23:20:21Z.

## Baseline (Verification on BASE)

```
1. REPRO D1 P0507->NF-001 0.93, P0305->NF-001 0.93 (active_mil=True) vs no NF-001 with a confirmed DTC (NF-001 description)
2. REPRO D2 P0171+P0301+P0420 -> NF-002 no_fault 0.96 vs no no_fault verdict (NF-002: 'a lone lean-history code')
3. 733 passed, 5 skipped in 4.84s
4. (no output)
5. 284 passed in 45.18s
6.  M labs/comlab/comlab/core/fault_atlas_router.py
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-819.blocker.json
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-819.md
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-823.md
   ?? apps/wired/audit_tasks/results/RESULT_T-AUD-819.md
   ?? labs/comlab/tests/unit/test_t_aud_671_d10_override_no_cat.py
```
Step 6 lines are parallel rows (T-AUD-819, T-AUD-823); left alone.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, HEAD d415eab9, only parallel-row files dirty;
  preconditions print `checked` with no MISSING. Base counts differ from the task (733/5 not 728/5; 284 not 282):
  parallel rows added tests since authoring. Soft; the measured base is used.
- (b) The NEW tests (a), (c) fail on BASE because NF-001/NF-002 still score (0.93/0.96); (e) fails because
  `DTCEvidence(strategy="only_codes")` is rejected by the Literal.
- (c) Derived: NF-001 with `only_codes []` and P0507 confirmed: `{P0507} <= {}` is False, GATING fails, score None.
  NF-002 with P0171+P0301: `{P0171,P0301} <= {P0171}` False, None. P0171 alone: True and any_match True, score 0.96.
  Mutant (only_codes as any_match): `{} & {}` empty, NF-001 GATING fails on clean gas, so (b) fails.
- (d) No contradiction prevents implementation.
- (e) Teach-back: add an `only_codes` DTC strategy (subset of the row's list; empty list = no confirmed DTC), treat it as
  an exclusion not evidence, and gate NF-001 on `only_codes []` and NF-002 on `only_codes [P0171]`. Decisive check:
  probes D1/D2 print NOREPRO and the new test file passes, with the registry and wired suites otherwise unchanged.

## Assumptions worked past

- Base suite counts in the task are stale (see (a)); the comparison uses the measured base 733/5 and 284.
- R2 "wherever the shim excludes that strategy from positive evidence": four sites exclude `none_present`
  (T-AUD-568 helper, `_strict_support` `sat` filter, `_score_rule_raw` T-AUD-108 predicate, `_prune_attribution`
  T-AUD-108 predicate). The parenthetical names two; I apply all four so the firing predicate and its prune
  complement stay identical. The T-AUD-568 helper already uses a positive allow-list (`any_match`, `all_match`), so it
  needs a docstring change only.

## Signatures

- `DTCEvidence`: `dtc_codes: list[str]` (min_length moved into a `model_validator(mode="after")`: empty allowed only
  for `only_codes`, else `ValueError`). Pattern: `OBDEvidence._check_operator_values`.
- `_check_dtc_evidence(ev, obs) -> bool`: new branch `only_codes` -> `observed.issubset(expected)`.
- Rejected approach: a separate `allow_empty` flag field (schema addition with no consumer).

## Red gate (NEW tests on BASE, before the code edit)

```
FAILED test_a_nf001_blocked_by_unlisted_confirmed_dtc   AssertionError: assert 0.93 is None
FAILED test_c_nf002_blocked_by_second_confirmed_dtc     AssertionError: assert 0.96 is None
FAILED test_e_only_codes_is_not_positive_evidence       ValidationError: strategy Input should be 'any_match', 'all_match' or 'none_present'
FAILED test_empty_dtc_codes_allowed_only_for_only_codes ValidationError: dtc_codes List should have at least 1 item
4 failed, 2 passed in 0.61s   ((b) and (d) are regression guards; they pass on BASE)
```
Mutant (`only_codes` evaluated as `bool(expected & observed)`, i.e. any_match): `FAILED test_b_nf001_fires_without_dtc_on_clean_gas`
(and test_c); `2 failed, 4 passed`. Shim restored afterwards (diff stat unchanged).

## VERIFICATION GATE

Commands: the task's `### Verification ###` block, from `C:/4DApp/repo`, after commit 1 (303969a4).
```
1. NOREPRO D1                         (base: REPRO D1 ... NF-001 0.93)
2. NOREPRO D2                         (base: REPRO D2 ... NF-002 no_fault 0.96)
3. 739 passed, 5 skipped in 4.74s     (base 733/5 + 6 NEW; no failed, no error)
4. (no output)
5. 284 passed in 57.35s               (base 284, unchanged)
6. only parallel-row paths remain (T-AUD-809 note/blocker, labs/gaslab/gaslab/resolution.py,
   labs/gaslab/tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py) plus this row's note/result before commit 2
```
Task-end gate items:
- py_compile (ast.parse) ok on 3 .py files; `py -m ruff check` All checks passed.
- `ruff --select S`: shim and schema clean; the test file has 8 x S101 (`assert`), the repo's test convention
  (sibling `test_t_aud_776_d4_ov_ect_gating.py` gives 3 x S101 too).
- pyright 1.1.410: 1 error, `integration_shim.py:1149 Operator "+" not supported for "float | None"`. Pre-existing:
  the same error is at line 1146 of the BASE copy (`git show d415eab9:labs/comlab/registry/integration_shim.py`
  checked under `C:/4DApp/recheck/T-AUD-815/`). Outside this row's hunks.
- Import sanity: `from wired import diagnose` in the deployed layout: `import ok`.
- Anti-orphan: `only_codes` is read by `_check_dtc_evidence` and the exclusion filters, and used by `no_fault.json`
  (11 non-test, non-schema references).
- Baseline.sh, isolation.py: NOT RUN (the task's Verification does not name them; the change is inside COMLab registry).

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright error, S101 convention; soft spec findings in the blocker JSON).

## CODE REVIEW

- Scope: every changed line traces to R1-R4. The shim changes are `_check_dtc_evidence` plus the four `none_present`
  exclusion sites and their docstrings. The NF-001 ECT row (T-AUD-816) and other shim defects are untouched.
- Contracts: no new payload field. The new Literal value is read by the shim (anti-orphan above).
- Provenance: no new numeric literal. Both NF rows keep `wiki_ref DTC_VOCABULARY §4`.
- Boundaries: no cross-lab import; schema stays stdlib + Pydantic.
- Behaviour: `only_codes` reads `obs.dtcs` (confirmed) only; pending codes do not block NF (same population as
  `none_present` before). Empty `dtc_codes` is still rejected for the other three strategies (test).
- Finding (WARNING, not fixed, out of scope): the `_score_rule_raw` comment at shim:1243 still names only none_present;
  the line under it covers both strategies.

## Decisions the task did not specify

- R2 applied at four sites (helper, `sat`, `_score_rule_raw`, `_prune_attribution`); see Assumptions worked past.
- Empty-list rule implemented as a `model_validator` (pattern `OBDEvidence._check_operator_values`) in place of
  `min_length=1`.
- Test (e) also covers the T-AUD-108 firing predicate and `_strict_support`; an extra schema test covers R1.
- The soft blocker record is committed with deliverable 2.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify + close-out | 2026-12-14T23:20:21Z | 2026-12-14T23:27:54Z | 7.5 | ABSENT |
