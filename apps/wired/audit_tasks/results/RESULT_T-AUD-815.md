# Result

## Status
completed

## Summary
The DTC DSL now has an `only_codes` strategy: satisfied when every confirmed DTC is in the row's list (an empty list
means no confirmed DTC). It is an exclusion, never positive evidence. NF-001 now gates on `only_codes []` in place of
the 19-code `none_present` row. NF-002 keeps `any_match [P0171]` and gains an `only_codes [P0171]` GATING row. Probes
D1 and D2 now print NOREPRO.

## Files changed
- `labs/comlab/registry/schema_v2.py`: `only_codes` in the `strategy` Literal and description; `min_length=1` replaced
  by a `model_validator` that allows an empty `dtc_codes` for `only_codes` only.
- `labs/comlab/registry/integration_shim.py`: `_check_dtc_evidence` `only_codes` branch (`observed.issubset(expected)`)
  and docstring; `only_codes` added beside `none_present` in the `_strict_support` `sat` filter, the `_score_rule_raw`
  and `_prune_attribution` T-AUD-108 predicates, and the T-AUD-568 helper docstring.
- `labs/comlab/registry/rules/no_fault.json`: NF-001 DTC row -> `only_codes []`; NF-002 gains `only_codes [P0171]`.
- `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py` (NEW, 6 tests).
- `apps/wired/audit_tasks/progress_notes/T-AUD-815.md`, `T-AUD-815.blocker.json` (soft-only, `stopped: false`), and this file.

## Commands executed
- First action, Preconditions, and Verification steps 1-6 on BASE d415eab9 and after commit 303969a4 (outputs in the note).
- `pytest tests/test_t_aud_776_d1_nf_only_codes.py` on BASE (red), after (green), and with the any_match mutant.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 .py files.
- Deployed-layout import sanity; anti-orphan grep; blocker validator (`OK`).

## Validation evidence
| step | base | after |
|---|---|---|
| 1 D1 | `REPRO D1 P0507->NF-001 0.93, P0305->NF-001 0.93 (active_mil=True) ...` | `NOREPRO D1` |
| 2 D2 | `REPRO D2 P0171+P0301+P0420 -> NF-002 no_fault 0.96 ...` | `NOREPRO D2` |
| 3 registry | `733 passed, 5 skipped` | `739 passed, 5 skipped` (+6 NEW; no failed/error) |
| 4 restore | no output | no output |
| 5 wired | `284 passed` | `284 passed` |
| 6 status | parallel rows only | parallel rows only (T-AUD-809 note/blocker, `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py`) |

Red gate on BASE: `4 failed, 2 passed` ((a) `assert 0.93 is None`, (c) `assert 0.96 is None`, (e) and the schema test
`ValidationError` on `only_codes` / empty list). Mutant only_codes-as-any_match: (b) FAILED, as R4 requires.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification table above: NOREPRO D1, NOREPRO D2, 739/5, 284, parallel-row-only status |
| 2 | MET | NEW (a), (c), (e) fail on BASE for the ruled reasons (note § Red gate); (b), (d) are guards, (b) kills the mutant |
| 3 | MET (on this row's commits; soft finding) | `git show --stat 303969a4` lists only the 4 code/test paths; commit 2 only note/result/blocker. Literal `git diff d415eab9 --stat` also lists parallel rows' commits (blocker finding 2) |

## Decisions the task did not specify
- R2 applied at all four `none_present` exclusion sites (the parenthetical names two). The T-AUD-108 predicates in
  `_score_rule_raw` and `_prune_attribution` must stay complements, so both changed. The T-AUD-568 helper already uses
  a positive allow-list, so it needed a docstring change only.
- The empty-list rule is a `model_validator` (pattern `OBDEvidence._check_operator_values`).
- `only_codes` reads confirmed DTCs only (`obs.dtcs`); pending codes do not block NF.
- Base counts: the measured 733/5 and 284 replace the stale 728/5 and 282 (blocker finding 1).

## Pre-existing changes preserved
Parallel rows' files untouched and unstaged: T-AUD-809 note/blocker, `labs/gaslab/gaslab/resolution.py`,
`labs/gaslab/tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py` (and the earlier T-AUD-819/823 files, since committed by their rows).

## Rollback
`git -C C:/4DApp/repo revert <commit>` for this row's two commits on `audit-T-AUD-fixes-20261211` (no push made).

## Remaining risks or uncertainties
- Pyright reports 1 pre-existing error at `integration_shim.py:1149` (the same error is at base line 1146).
- `ruff --select S`: 8 x S101 in the new test file. This is the repo's test convention.
- Any curated case that passed NF-001 with a confirmed code outside the old list would now not get NF-001. The registry suite
  (including case passes) stays green, so none is known.
- baseline.sh and isolation.py NOT RUN (not in the task's Verification).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline d415eab9..HEAD
df35c7df docs(T-AUD-815): progress note, soft blocker record and result
59c15bbe ledger: T-AUD-823 accepted (score 5; Codex criterion-2 point = guard test, ruled B71)
809b2260 fix(T-AUD-809): Rule 7.6 routes a catalyst dead at both speeds to CATALYST_OVERWHELMED when no catalyst box matched (T-AUD-673 D7)
303969a4 fix(T-AUD-815): only_codes DTC strategy gates NF-001 and NF-002 on unlisted confirmed DTCs (T-AUD-776 D1/D2)
f6c1a23a audit: T-AUD-819 correction 01 (B72)
0f366dc7 docs(T-AUD-823): progress note, soft blocker record and result
f0e691c2 audit: T-AUD-809 precheck: probe base text after 803 (VVT_FAILURE now DTC-gated -> UNCLASSIFIED)
4d78f548 fix(T-AUD-823): catalyst-damage override changes nothing when has_catalyst is false (T-AUD-671 D10)
fb43c37c ledger: T-AUD-810 accepted (score 4; Codex REDESIGN overruled: variable O2/lambda bands, guard tests)
```
This row's commits: 303969a4 (code + test), df35c7df (note, blocker, result), and a final commit that appends this
log and the finish time. The other commits are parallel rows on the shared branch. No push.
Final `git status --porcelain`: only parallel-row files (T-AUD-809 note/blocker, T-AUD-819 note).
