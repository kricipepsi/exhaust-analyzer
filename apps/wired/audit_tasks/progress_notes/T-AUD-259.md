# T-AUD-259 — UI per-monitor readiness (app row, tier 2)

## Readiness challenge

- **(a) Starting state matches task:** `git branch --show-current` prints `agy/T-AUD-259` (expected per lane rules for `T-AUD-259` worktree); `git status --porcelain` is empty; `apps/ui/app.py` has 3 lines matching `adv_readiness_supported_complete_bool` (lines 132, 739, 871); all precondition files exist; `apps/ui` baseline is `104 passed` (P1) and `apps/wired` baseline is `195 passed` (P4).
- **(b) Test fails for intended reason:** `apps/ui/tests/test_t_aud_259_readiness_monitors.py` does not exist yet; once written against R1–R5, it fails on `ImportError` (`READINESS_MONITORS`, `READINESS_STATES`, `derive_readiness_supported_complete` absent from `ui_payload`) and `AppTest` missing the 7 `adv_readiness_<monitor>` selectboxes.
- **(c) Independently derived decisive expected value compared with test:** Under SAE J1979 Mode $01 PID $01, if any non-continuous monitor is `"Not complete"` readiness is `False`; if none is `"Not complete"` and at least one is `"—"` (unread) or none is `"Complete"` (all `"Not supported"`), readiness must abstain (`None`) so C9 never receives a false `True`; only when all 7 are `"Complete"` or `"Not supported"` with at least one `"Complete"` is it `True`. Matches all 7 parametrized cases in R5.
- **(d) No contradiction or missing decision prevents implementation:** R1–R5 specify exact symbol names, order, strings, placement, tooltip, and test cases.
- **(e) Teach-back:** Replace the single `readiness_supported_complete_bool` selectbox in C9 of `apps/ui/app.py` with seven per-monitor Mode $01 PID $01 selectboxes and derive `obd["readiness_supported_complete_bool"]` fail-closed in `apps/ui/ui_payload.py`. The decisive check is the 12-test suite `apps/ui/tests/test_t_aud_259_readiness_monitors.py` plus the mutant check (removing `"—" in states or ` yields `2 failed, 10 passed`).

## Assumptions worked past
- Lane rules in `T-AUD-259.go.txt` override the task header's branch (`agy/T-AUD-259` instead of `fix/T-AUD-259`), forbid git commits, and skip the RESULT's git branch/log paste.
- `Select-String -AllMatches` counted 4 matches across 3 lines in `apps/ui/app.py` (line 739 has `adv_readiness_supported_complete_bool` twice, matching `grep -c` = 3 lines).

## Signatures and boundary cases (pre-edit)
- `READINESS_MONITORS: tuple[tuple[str, str], ...]`
- `READINESS_STATES: tuple[str, ...] = ("—", "Not supported", "Complete", "Not complete")`
- `derive_readiness_supported_complete(widgets: dict[str, Any]) -> bool | None`
- Boundary cases: `{}` -> `None`; `None` or `""` widget value treated as `"—"`; any `"Not complete"` overrides `"—"` -> `False`; any `"—"` without `"Not complete"` -> `None`; all `"Not supported"` -> `None`; mix of `"Complete"` and `"Not supported"` -> `True`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + readiness + impl + verification | 2026-12-08T11:20:34Z | 2026-12-08T11:22:31Z | 2 | ABSENT |

## Mutant check (criterion 5)
- Mutation: removed `"—" in states or ` from `if "—" in states or "Complete" not in states:` in `apps/ui/ui_payload.py` (`derive_readiness_supported_complete`).
- Command: `cd apps/ui && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_259_readiness_monitors.py | tail -1`
- Output: `2 failed, 10 passed in 1.78s`
- Restored `if "—" in states or "Complete" not in states:` immediately after.

## VERIFICATION GATE
- Status: PASS
- Step 1 (`tests/test_t_aud_259_readiness_monitors.py`): `12 passed in 1.72s` (P2: `12 passed`)
- Step 2 (`apps/ui` suite): `116 passed in 10.58s` (P3: `116 passed`; baseline P1: `104 passed in 12.69s`)
- Step 3 (`apps/wired` suite): `195 passed in 10.70s` (P4: `195 passed`; baseline P4: `195 passed in 13.92s`)
- Step 4 (`ruff check --no-cache` on `apps/ui/app.py`, `apps/ui/ui_payload.py`, `apps/ui/tests/test_ui.py`, `apps/ui/tests/test_t_aud_259_readiness_monitors.py`): `All checks passed!`
- Red gate: `tests/test_t_aud_259_readiness_monitors.py` failed collection before R1–R4 with `ImportError: cannot import name 'READINESS_MONITORS' from 'ui_payload'`.

## CODE REVIEW
- Verdict: CLEAN
- Scope (BLOCKING): Only `apps/ui/ui_payload.py` (R1–R3), `apps/ui/app.py` (R4), `apps/ui/tests/test_ui.py` (R5), `apps/ui/tests/test_t_aud_259_readiness_monitors.py` (R5), `apps/wired/audit_tasks/progress_notes/T-AUD-259.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-259.md` were touched. Out-of-scope `labs/comlab`, `apps/wired/wired/composition.py`, and PID $13 / basic-mode defaults were untouched.
- Contracts (BLOCKING): `derive_readiness_supported_complete` maps the 7 PID $01 monitor selects to `obd["readiness_supported_complete_bool"]` (read by `labs/comlab/registry/integration_shim.py::_health_confirmation_state`), abstaining (`None`, key omitted) whenever any monitor is `"—"` (and none is `"Not complete"`) or all are `"Not supported"`. The seven monitor keys are not sent to the labs.
- Provenance (BLOCKING): SAE J1979 Mode $01 PID $01 seven non-continuous petrol monitors documented in the R1 comment above `READINESS_MONITORS`.
- Boundaries (BLOCKING): No cross-lab imports introduced.
- Tests: 12 new tests (including `AppTest` of `app.py`) + `test_ui.py` PIN update; no network.
