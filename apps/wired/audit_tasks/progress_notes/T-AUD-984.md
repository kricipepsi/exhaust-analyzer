# T-AUD-984 progress note

Task: `apps/wired/audit_tasks/T-AUD-984_logic_fix_dispatch_drop_alias_orphans_984(1).md` (plan: NONE).
Branch `audit-T-AUD-fixes-20261211`, BASE `131f7a99`.

## Baseline (BASE 131f7a99, before the first edit)

First action: `git status --porcelain` showed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-913.{md,blocker.json}`
(parallel row T-AUD-913; committed by that row as `ce9441cb` during this session). Branch `audit-T-AUD-fixes-20261211`,
short sha `131f7a99`. Preconditions: `checked`, no `MISSING`.

Verification on BASE:
- Step 1: `NOREPRO D13` (expected `REPRO D13 ...`; see soft finding below).
- Step 2: `772 passed, 5 skipped in 3.98s` (spec says 771 at authoring).
- Step 3: no output. Step 4: only the T-AUD-913 lines.

R1 grep (`grep -rn '"maf"\|downstream_o2_v' labs/comlab/registry --include=*.py --include=*.json`): no rule JSON hit;
the only non-test hits are the two `_PID_DISPATCH` entries (`integration_shim.py:332`, `:355`), the kept
`o2_downstream` entry (`:362`), a comment (`:360`) and a comment at `:895`. `render_case_library.py:601` reads
`case.get("maf")` from a case dict, not `obd_pids`. No hand-back stop (b).

## Readiness

- (a) Starting state matches the task except probe D13 (already NOREPRO on BASE) and the suite count (772, not 771):
  both soft, recorded below and in `T-AUD-984.blocker.json`.
- (b) The NEW test fails on BASE for the intended reason:
  `E       AssertionError: assert {'downstream_o2_v', 'maf'} == set()` (`tests/test_t_aud_984_dispatch_aliases.py:10`).
- (c) Independent expected value: from the shim source, `_PID_DISPATCH` keys minus (rule-corpus PIDs plus
  `obs.obd_pids.get(...)` readers) on BASE is `{"maf", "downstream_o2_v"}` (the existing `test_only_known_orphans_are_unread`
  pins exactly that); after R1 it must be `set()`. The new test and the edited d13 test both compare with that value.
- (d) No contradiction prevents the implementation: R1 names every edit by literal.
- (e) Teach-back: remove the two unread alias keys `maf` and `downstream_o2_v` from `_PID_DISPATCH`, and drop the four
  test asserts that read `obd_pids["maf"]`. The decisive check is the NEW test (neither key in `_PID_DISPATCH`,
  `o2_downstream` still on `("obd", "downstream_o2_v")`) plus the orphan test with an empty set.

## Assumptions worked past

- Probe D13 prints `NOREPRO D13` on BASE: it checks only the five T-AUD-889 keys. The NEW test is the decisive
  red-to-green check; the probe is not edited (soft STATE-MISMATCH in the blocker record).
- Suite count 772 on BASE vs 771 at authoring: I took my measured 772 as the base count.
- Probe `audit/logic_20261213/probes/T-AUD-672/D10.py:43,47` reads `obs.obd_pids["maf"]` (outside the R1 grep scope).
  It reaches that read only when `ect_c is None`, which is false for its input (`coolant_temp_c: 120.0`), so it
  short-circuits. Measured after the fix: `NOREPRO D10`. If that probe ever reaches its REPRO branch, it raises
  `KeyError`. Recorded as a risk for Cowork; probe not edited.
- `test_live_ect_c_and_maf_resolve_from_obd_live_data` keeps its name and docstring (both mention maf); R1 authorises
  only removing the asserts and inputs.
- The T-AUD-801 comment above `ect_c` (`integration_shim.py`, "live OBD coolant temp and MAF first") still mentions
  MAF; R1 says "drop the two R1 entries only", so it stays.
- `_KNOWN_ORPHANS` became `_KNOWN_ORPHANS: set[str] = set()` (annotation added so pyright types the empty set).

## Implementation

Commit `b2c230ef` `fix(T-AUD-984): drop unread maf and downstream_o2_v from _PID_DISPATCH`:
- `labs/comlab/registry/integration_shim.py`: two dispatch lines removed.
- `labs/comlab/registry/tests/test_integration_shim.py`: four `obd_pids["maf"]` asserts and the
  `mass_airflow_gps`/`maf_gps` inputs removed; `ect_c` asserts kept.
- `labs/comlab/registry/tests/test_t_aud_672_d13.py`: orphan set empty; `# T-AUD-984` comment removed.
- `labs/comlab/registry/tests/test_t_aud_984_dispatch_aliases.py`: NEW, two tests.

No R3 re-pin was needed: no other test failed.

## VERIFICATION GATE

```
# 1.
NOREPRO D13
# 2.
774 passed, 5 skipped in 4.36s
# 3.
(no output)
# 4. (after commit b2c230ef, before this note)
(no line for this row's files)
```
- Step 2: 772 base + 2 NEW = 774, no `failed`, no `error`.
- Mutant (R2): BASE `integration_shim.py` put back in place, NEW test run:
  `E       AssertionError: assert {'downstream_o2_v', 'maf'} == set()` / `1 failed, 1 passed`; fixed file restored
  (`git diff --stat` showed only the 2 deletions before the commit).
- `NOREPRO D10` after the fix (see assumptions).
- `py_compile` on 4 files: OK. `py -m ruff check` on 4 files: `All checks passed!`.
  `py -m ruff check --select S integration_shim.py`: `All checks passed!`; on the test files only S101 (`assert` in
  pytest tests, the existing style).
- pyright on the 4 files: `1 error` at `integration_shim.py:1144:38` (`Operator "+" not supported for types
  "float | None"`). Pre-existing: the BASE copy has the same error at `:1146:38` (2 lines shifted by the deletion).
- Import sanity: `from wired import diagnose` → `ok`.

Verdict: CLEAN-WITH-FINDINGS (the pyright error is pre-existing on BASE).

## CODE REVIEW

- Scope: every changed line traces to R1/R2. No drive-by edit. Probes untouched.
- Contracts: no new field or key; two keys removed. Anti-orphan: the NEW test file reads `_PID_DISPATCH` only.
- Provenance: no new number.
- Boundaries: no new import beyond `registry.integration_shim` in tests.
- Tests: no network; the decisive case fails on BASE and on the mutant.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, baseline, implement, verify, commit | 2026-12-15T23:44:33Z | 2026-12-15T23:46:37Z | 2 | ABSENT |
| blocker record, note, result | 2026-12-15T23:46:37Z | 2026-12-15T23:48:00Z | 1 | ABSENT |

Every stamp is a `date -u +%FT%TZ` read; minutes by shell arithmetic (integer floor). Stop rule 60 min: not reached.
