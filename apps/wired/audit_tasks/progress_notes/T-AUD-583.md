# T-AUD-583 progress note

BASE_RUN: 20261212_102842

BASE: 079cc24d (branch `audit-T-AUD-fixes-20261211`, `git status --porcelain` empty at First action).

## First action

- `grep -n` printed `959:def _has_own_strong_evidence`, `971:def _score_rule`, `1000:` (P0, C3 block) and `1038:` (C4 PERSIST_BIAS). P0 is the first.
- Preconditions: `checked`, no `MISSING`.
- P2 probe (`_score_rule` from `labs/comlab`): C3 state `CONTROL_REFERENCE_FAULT`; MF-001 on `_C3_REF` = 0.951; with P0300 = 1.0; on `{"hc": 200, "o2": 1.5}` C3 state `None`, MF-001 = 0.951.
- P1: `variants572.out` line 4 `G FAIL->PASS 6 [CSV-045, CSV-125, EXP-N019, YAML-CSV45, YAML-RULE_NOx_1, YAML-TC47] PASS->FAIL 0 []`.

Baseline:
- Step 1: `1063 passed, 5 skipped in 14.01s`. Step 2: `212 passed in 16.49s`.
- Step 3 (base): fault_family 80, fault_code 146, state 7, confidence 108, perception_gap 67, demotion_note_contains 5.
- Step 5: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE 079cc24d, P0 at line 1000 (first of two).
- (b) Test (a) will fail for the intended reason: the P2 probe gives MF-001 = 0.951 (not `None`) on `_C3_REF` on the base.
- (c) Independent expectation: after R1, MF-001 on `_C3_REF` has no DEFINITIVE row or DTC satisfied, so `None`; with P0300 the any_match DTC row holds, so a score (1.0 on base); without ground drop C3 is `None`, so 0.951 stays. Corpus expectation P1: 6 FAIL->PASS on fault_family, 0 PASS->FAIL.
- (d) No contradiction: R1 names the exact insertion point and text; Files to touch covers all writes.
- (e) Teach-back: add a two-line guard in the C3 block of `_score_rule` so MF-001/CF-001 return `None` under a C3 reference fault unless `_has_own_strong_evidence` holds, plus three tests. The decisive check is test (a) red on base and green after, mutants M1-M3 each red on its named test, and the v7 corpus showing the P1 six FAIL->PASS with no PASS->FAIL.

## Assumptions worked past

- The resync dry run prints one summary line, not one line per entry: `RESYNC comlab-code base=079cc24d moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3 (dry run)`. I read "only MOVED lines in `integration_shim.py`" as: changed 0, gone 0, and every changed register row names `integration_shim.py`. After `--apply` the check gave 0 non-shim lines of 54 (candidates), 22 (claims) and 6 (crosscheck).
- Cowork committed T-AUD-578 (`60ae126e`, `a1d5de1d`) and T-AUD-579 (`461acd57`, `53212e0f`) on this branch during the session. They changed `cases_petrol_v7.csv`, `score_v3_yardstick.py` and `PROGRESS.md` and no comlab code. I left them alone.

## Implementation

- R1: 3 lines inserted in the C3 block of `_score_rule` directly before P0 (now line 1003), after the SF-001/SF-002 prune. `_has_own_strong_evidence` unchanged. C4/C5/C6/C9 blocks unchanged.
- R2: `labs/comlab/registry/tests/test_t_aud_583_c3_prunes_weak_mf_cf.py`, with 3 tests.
- Red gate (base): `1 failed, 2 passed`. (a) failed with `assert 0.9510000000000001 is None`.
- After: `3 passed`.
- Mutants (each run once, then the file was restored from a copy and `git diff --stat` showed only the 3-line R1 diff):
  - M1 (guard body replaced by `if False:`) -> FAILED `test_c3_reference_fault_prunes_mf001_on_suggestive_gas_only`.
  - M2 (no `not _has_own_strong_evidence` condition) -> FAILED `test_c3_reference_fault_keeps_mf001_with_misfire_dtc`.
  - M3 (guard moved before `if c3_state == ...`) -> FAILED `test_no_c3_keeps_mf001_on_suggestive_gas`.
- Commit 1 `0afafd6e`. Commit 2 `2dfdc104` (register).

## Corpus (R3)

BASE_RUN `20261212_102842` -> after `20261212_103117`, `compared 314`.

| dimension | before | after |
|---|---|---|
| fault_family | 80 | 74 |
| fault_code | 146 | 139 |
| state | 7 | 7 |
| confidence | 108 | 108 |
| perception_gap | 67 | 67 |
| demotion_note_contains | 5 | 5 |

Step 4 lines:
```
CSV-045 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
CSV-125 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
CSV-126 misfire -> rich_mixture 0.9510000000000001 -> 0.9500000000000001 FAIL -> FAIL
ECU-002 ecu_fault -> ecu_fault 0.8 -> 0.8 FAIL -> PASS
EXP-N019 catalyst_failure -> ecu_fault 0.9510000000000001 -> 0.9 FAIL -> FAIL
YAML-CSV45 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
YAML-RULE_NOx_1 catalyst_failure -> ecu_fault 0.9510000000000001 -> 0.9 FAIL -> FAIL
YAML-TC47 catalyst_failure -> ecu_fault 0.901 -> 0.9 FAIL -> FAIL
compared 314
```
- Per-dimension change: `fault_family` FAIL -> PASS on exactly CSV-045, CSV-125, EXP-N019, YAML-CSV45, YAML-RULE_NOx_1 and YAML-TC47. That is P1, and P1 held.
- CSV-126 (MF-001 -> RM-001): this row's effect. Family misfire -> rich_mixture, with fault_family still FAIL. No dimension changed.
- `fault_code` FAIL -> PASS on CSV-043, ECU-002, EXT-213, PDF-HI-006, YAML-CSV43, YAML-PDF_HI_006 and YAML-TC22. This is the parallel effect: each case is in the T-AUD-578/579 relabel diff of `cases_petrol_v7.csv`, and each emits the same fault_code in both runs (EF-003 or CF-001).
- No outcome or dimension went PASS -> FAIL.

## Register (R4)

- Dry run: `moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3`. `--apply`: the same counts, written to candidates/claims/crosscheck_comlab.csv.
- `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`. Status counts were unchanged (CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699), and `git status` shows no diff in FACTS.csv or FACT_MEMBERS.csv, so there was nothing to commit there.

## VERIFICATION GATE

| step | result |
|---|---|
| 1 | `1066 passed, 5 skipped` (base 1063 + 3 new), no `failed`; case_library.html restored |
| 2 | `212 passed`, no `failed` |
| 3 | counts block above |
| 4 | 8 lines + `compared 314`; no outcome PASS -> FAIL |
| 5 | `CLAIMS OK` x4 (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 6 | `OK facts: 2079 facts, 3797 claims; ...` |
| 7 | only this note (untracked, committed in commit 3) |
| crit 2 | `git diff 079cc24d --stat -- labs/comlab apps/wired/wired`: integration_shim.py (+3), new test (+44) |
| py_compile / ruff / pyright | compiled; ruff `All checks passed!`; pyright `0 errors`; `ruff --select S` only S101 on the 3 pytest `assert`s in the new test (same pattern as the T-AUD-568 test) |
| import sanity | `from wired import diagnose` -> `import ok` |

Verdict: CLEAN.

## CODE REVIEW

- Scope: every changed line traces to R1/R2/R4. The out-of-scope files are untouched.
- Contracts: no new field, key or function. The guard reuses `_has_own_strong_evidence`, which is already read by C6 and is now read by C3 too.
- Provenance: no new numeric literal in production code. The test's 0.25 V sits above the C3 gate `> 0.20` (`integration_shim.py` line 742).
- Boundaries: no new import.
- Tests: no network. Each test fails on the base or under its named mutant.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (first action -> finish) | 2026-12-12T09:27:32Z | 2026-12-12T09:33:17Z | 5 | ABSENT |

(Minutes from `date -d` arithmetic. Note: the v7 run folder names are local time, UTC+1.)
