# T-AUD-167 progress note: retire dead v1 flags and constants

Branch `fix/T-AUD-167` in `C:/4DApp/repo`, base `421f6060` (HEAD at start).

## Baseline (before any edit)

- First action: `fix/T-AUD-167`, `git status --porcelain` empty, router `802` lines.
- Preconditions: `checked`, no `MISSING` line.
- Step 1: 43 `left ...` lines, then `LEFT 43` (= P1).
- Step 2: `466 passed in 9.76s` / `193 passed in 8.43s` / `79 passed in 5.30s` (= P2).

## Readiness

- (a) Starting state matches the task: branch, clean tree, 802 lines, P1 and P2 all reproduced (above).
- (b) The check fails for the intended reason: step 1 prints `LEFT 43`, one line per R1-R3 item still present.
- (c) Independent count: R2 names 30 constants, R1 names 11 arguments plus `_ecu_hw_checker`, R3 names 1 = 43, equal
  to P1. Expected after the edit, under the soft finding below: `LEFT 1` (`MIN_CONFIDENCE_THRESHOLD`), not `LEFT 0`.
- (d) One contradiction found, triaged SOFT (see `## Assumptions worked past` and `T-AUD-167.blocker.json`); nothing
  else prevents implementation.
- (e) Teach-back: delete the dead v1 router arguments, attributes, module constants, orphan banners and the
  aggregator's `enable_delta`, deletions only, in one commit. The decisive checks are step 1 (`LEFT` count) and the
  three suites plus the v7 corpus staying at P2 and P3.

## Assumptions worked past

1. **SOFT CONTRADICTION (blocker record written).** R2 deletes `MIN_CONFIDENCE_THRESHOLD`, but
   `labs/comlab/tests/unit/test_router_spans.py:62` runs `monkeypatch.setattr(router_mod, "MIN_CONFIDENCE_THRESHOLD",
   0.0)` (raising=True) in fixture `_threshold_relaxed`, used by `in_memory_exporter`. Settling command:
   `python -c "import pytest, comlab.core.fault_atlas_router as m; del m.MIN_CONFIDENCE_THRESHOLD;
   pytest.MonkeyPatch().setattr(m, 'MIN_CONFIDENCE_THRESHOLD', 0.0)"` →
   `AttributeError: <module 'comlab.core.fault_atlas_router' ...> has no attribute 'MIN_CONFIDENCE_THRESHOLD'`.
   The test file is outside `### Files to touch ###` and R4 says "Change no test". Chosen: keep the constant and its
   comment block, do everything else. Criterion 1 becomes `LEFT 1` (NOT MET); status `partial`.
2. Comment ownership in the constant block: the file places most `# wiki:` source comments on the line *below* the
   constant they cite (for example `_BANK_ASYMMETRY_BOUND_PCT = 5.0` then `# wiki: 08_...`). Every such comment in
   lines 68-120 cites only a deleted constant, so I delete it with that constant. The `# Abstain thresholds ...` comment
   (heads `ABSTAIN_FLOOR`/`ABSTAIN_MARGIN`/`_MARGIN_EPSILON`, all kept) stays.
3. R5 "with the dash lines that frame them": for the PID resolver banner I delete lines 221-226 (dash, title, dash,
   blank, two comment lines); the next dash line (227) is the top frame of `# FaultAtlasRouter` and stays.

## Work done

- Router: deleted the 11 R1 parameters, their 11 `self._enable_<name>` lines and `self._ecu_hw_checker`; 29 of the 30
  R2 constants with their own comment lines (all except `MIN_CONFIDENCE_THRESHOLD`, see assumption 1); the R5 banners
  (PID resolver block, step 6, steps 2+3+4, step 5 + scoring, Remediation lookup) with their dash frames.
- R4: ruff then reported exactly two F401 in the router: `ECUHardwareChecker` (line 23) and `VEValidity` (the only
  name in a three-line `from comlab.schemas.vocabulary import (...)`); both deleted. Aggregator: none.
- Aggregator: deleted the `enable_delta` parameter and the `enable_delta=enable_delta,` argument.
- Test: deleted the `# _resolve_pid` banner, its two `# ===` lines and the two blank lines after it, so two blank
  lines still separate the functions.
- Commit `83ed7f3e` on `fix/T-AUD-167`: 3 files, 112 deletions, 0 insertions.

## VERIFICATION GATE

| step | expected | printed | verdict |
|---|---|---|---|
| 1 | `LEFT 0` | `left const MIN_CONFIDENCE_THRESHOLD` / `LEFT 1` (before: `LEFT 43`) | NOT MET (soft finding, by choice) |
| 2 | P2 | `466 passed in 8.95s` / `193 passed in 8.20s` / `79 passed in 5.20s` | MET |
| 3 | `All checks passed!` | `All checks passed!` | MET |
| 4 | P3 + `gained 0 lost 0` | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` | MET |
| 5 | `0` | `0` | MET |
| 6 | no output | no output | MET |
| status | note + RESULT only | note, `.blocker.json` (header-authorised), RESULT | MET |

Absence of the previous failure: step 1 dropped from 43 `left` lines to 1; the only remaining line is the item kept
on purpose.

## CODE REVIEW

- Diff is deletions only (`git show --stat HEAD`: 112 deletions, 0 insertions); no logic line changed.
- `enable_delta_v2` and `enable_ctxmod` are kept, with their `self._enable_*` lines (read at `route()`).
- Kept banners: `# FaultAtlasRouter`, `# §4.2 step 1`, `# §4.2 step 7 — catalyst-damage override`, `# §4.4 → §4.5`,
  and the docstrings.
- No live caller passes a deleted argument: `rg` over `*.py` outside `audit/scratch` and `Vault` finds none.
- pyright: NOT RUN to a verdict. `py -m pyright --pythonpath ... <files>` printed only the `pyrightconfig.json`
  `venvPath \agent_workspace` warnings and no summary line in the `tail -1`. Not a task gate.
- Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + readiness | 2026-12-07T01:01:25Z | 2026-12-07T01:02:55Z | 1.5 (90 s) | ABSENT |
| edits + gates 1-3 | 2026-12-07T01:02:55Z | ABSENT (no clock read before the session paused) | ABSENT | ABSENT |
| resume: commit, gates 4-6, note, RESULT | 2026-12-07T06:14:12Z | 2026-12-07T06:15:40Z | 1.5 (88 s) | ABSENT |

The gap 01:0x → 06:14 is idle time between dispatches, not work time. Stop rule (35 min) was not reached.
