# T-AUD-148 — progress note (v1 switch and route() v1 tail)

## Baseline (before any edit)
- First action: `fix/T-AUD-148`, `git status --porcelain` empty, router `2416` lines. HEAD `02084510`.
- Preconditions: `checked`, no `MISSING`.
- Step 1: **33** lines (P1 pins 32). See the soft findings below.
- Step 2: comlab `513 passed in 9.90s`; wired `193 passed in 9.24s`; ui `79 passed in 5.73s` (= P2).
- Step 4 control on the unedited tree: `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0`.
  This proves the delta tool reproduces `before.json` on this host.

## Readiness challenge
(a) Starting state matches the task, except P1: 33 lines, not 32 (soft STATE-MISMATCH; the code equals the T-AUD-161 tip,
    `git diff --stat HEAD~1 HEAD` touches only task docs and the ledger). P2 matches.
(b) There is no new test. The "red" is step 1: 33 lines today, because the switch exists. It goes to 0 only when R1-R4 and
    the one docstring line are applied.
(c) Decisive values derived independently: step 1 → 0 lines; comlab 513 − 3 = 510 (`grep -n "^def test_"` on
    `test_fault_atlas_router_registry_select.py` gives 2 tests, plus `test_default_is_v2` = 3; matches P3); corpus →
    `changed 0`, because the v2 block is moved, not changed, and the v1 tail never ran on the default path (the control
    run already prints `changed 0` against `before.json`).
(d) One contradiction (criterion 1 vs R4 on `test_fault_atlas_router_v2.py:92`); soft, resolved below. Nothing else
    prevents the edit.
(e) Teach-back: delete the `use_v2_registry` argument and env switch from the router and aggregator, un-indent the v2 block
    of `route()` and delete the v1 tail and `_sentinel_echo_audit`, and strip the flag from the tests (deleting the 3 flag-only
    tests). Decisive checks: step 1 prints nothing, the suites print 510/193/79, and the corpus prints `changed 0 of 314`.

## Assumptions worked past
- **Soft, CONTRADICTION** (`T-AUD-148.blocker.json`): `test_fault_atlas_router_v2.py:92` holds
  ``"""``use_v2_registry=True`` → router's ``route()`` delegates to the shim.``; criterion 1 needs it gone, R4 lists no
  rule for it. Chosen: reword that one line to ``"""Router's ``route()`` delegates to the shim.``.
- **Soft, STATE-MISMATCH**: P1 33 not 32; the 33rd line is the same docstring line.
- Aggregator docstring: R2 deletes the paragraph starting `*use_v2_registry*`. I also delete the blank line before it, so
  the docstring does not end in an empty line.
- Out-of-scope readers that will break (not in step 2's population): `audit/scratch/C1/test_c1_stage_a.py:97`
  (`aggregator(use_v2_registry=False)`), `audit/scratch/P4/probes/test_p4_tag_lift_probe.py:21`
  (`use_v2_registry=False`), `audit/scratch/C4/reader_census.py:21` (looks for the `_use_v2_registry` `if`). Not in
  `### Files to touch ###`; listed as a risk in the RESULT.
- R3 and the `TYPE_CHECKING` block: after R1, ruff reports `UserInputEchoAudit` (the only import inside
  `if TYPE_CHECKING:`) as F401. Deleting it leaves an empty `if` block, so I deleted `if TYPE_CHECKING:` too. Then ruff
  reports `TYPE_CHECKING` as F401, so R3 deletes it from `from typing import ...`. Ruff's own fix (`pass` in the block)
  would also add a line, and it would keep a dead block.

## Implementation
One commit `7753c074` on `fix/T-AUD-148`:
- Router (R1): deleted the `use_v2_registry` parameter and `self._use_v2_registry`; replaced the `route()` docstring and
  the 5-line comment and `if self._use_v2_registry:` with the one docstring line; dedented lines 1978-2210 by 4 spaces
  (script asserts every non-blank line started with 4 spaces); deleted the v1 tail (old 2211-2404) and
  `_sentinel_echo_audit` (old 2407-2416). File 2416 → 2187 lines.
- Router (R3): ruff F401 on `DiagnosticVerdict`, `ExecutionMeta`, `FaultEnrichment`, `LabRoutingDirectiveOut`,
  `LabRoutingDirectiveReason`, `UserInputEchoAudit`, then `TYPE_CHECKING`; deleted those only.
- Aggregator (R2): deleted the parameter, the docstring paragraph (and its leading blank line), the two env lines, the
  `use_v2_registry=` argument and `import os` (`grep -n "\bos\b"` showed only the import left). Ruff F401: none.
- Tests (R4): dropped `use_v2_registry=True` in 6 files; `_router` helper lost its `*, use_v2_registry: bool` and use;
  in `test_fault_atlas_router_v2.py` deleted the assert line, `test_default_is_v2`, replaced the docstring body, and
  reworded line 92 (soft finding); `git rm` of `test_fault_atlas_router_registry_select.py`.

## VERIFICATION GATE
| step | expected | observed | verdict |
|---|---|---|---|
| 1 | no output | no output | PASS |
| 2 | 510 / 193 / 79 passed | `510 passed in 9.43s` / `193 passed in 8.55s` / `79 passed in 5.78s` (before: 513/193/79) | PASS |
| 3 | `All checks passed!` | `All checks passed!` | PASS |
| 4 | P4 + `gained 0 lost 0` | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` | PASS |
| 5 | `1` | **`2`** | FAIL (spec, see below) |
| status | note + RESULT only | `?? ...T-AUD-148.blocker.json`, `?? ...T-AUD-148.md` (+ RESULT) | PASS |

Step 5 counts these two added lines (`git diff -w -U0 HEAD~1 HEAD -- <router> | grep "^+[^+]"`):
1. `+from typing import Any, Literal, TypedDict, cast` — R3 (`TYPE_CHECKING` became F401; see Assumptions).
2. `+        """Stage B → E entry point: delegate to the v2 registry shim (lld: §6.4)."""` — R1.

The pin `1` was simulated on R1 alone (task § criterion 5: "Cowork simulated R1 on a copy"); R3 then changes one more
line. No v2 block line changed other than indentation: the `-w` hunks are only the import lines, lines 610 and 639, the
docstring/comment/`if` at 1964-1977, and the deleted tail 2211-2416.

Extra gates (skill task-end gate):
- `py -m ruff check --select S` on router and aggregator: `All checks passed!`. On the edited tests: S101 asserts only
  (the suite's normal state).
- pyright on router and aggregator: `4 errors` after, and the same `4 errors` before (via `git stash`). All are
  `reportOptionalMemberAccess` in v1 code that was not touched (after 969/1261/1299, aggregator 398; before 979/1271/1309/407).
- Deployed-layout import: `from wired import diagnose` → `import ok`.
- Anti-orphan: no new name. `rg _sentinel_echo_audit labs apps audit -g '*.py'` → no hits.

## CODE REVIEW
- Scope: CLEAN. Every changed line traces to R1-R4, or to the one soft finding (line 92). The `enable_*` args,
  `execute_triage_loop` and the v1 helpers are kept (T-AUD-163).
- Contracts: CLEAN. A field with a `# consumer:` comment was removed together with its only reader.
- Provenance / boundaries: CLEAN. No new literal and no new import.
- Tests: CLEAN. No assertion was weakened except the `_use_v2_registry` asserts. R4 deletes those, because their
  subject is gone.
- Finding (out of scope, risk): these out-of-population audit probes still pass or read the removed flag and will now
  break: `audit/scratch/C1/test_c1_stage_a.py:97`, `audit/scratch/P4/probes/test_p4_tag_lift_probe.py:21`,
  `audit/scratch/C4/reader_census.py:21`. They are not in step 2 and not in `### Files to touch ###`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck (baseline, steps 1/2/4 control) | 2026-12-07T00:36:45Z | 2026-12-07T00:38:32Z | 1.8 (107 s) | ABSENT |
| implement + steps 1-5 | 2026-12-07T00:38:32Z | 2026-12-07T00:42:06Z | 3.6 (214 s) | ABSENT |
| note + RESULT | 2026-12-07T00:42:06Z | 2026-12-07T00:42:57Z | 0.9 (51 s) | ABSENT |
