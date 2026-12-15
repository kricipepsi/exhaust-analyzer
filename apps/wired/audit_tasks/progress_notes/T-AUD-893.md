# T-AUD-893 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-893_logic_fix_sanitizer_forwards_euro_era_893(2).md` (plan: NONE).
Defect: T-AUD-675 D3 (`audit/logic_20261213/triage/S5.md:28`).

## Baseline (First action, 2026-12-15T23:14:52Z)

- `git status --porcelain`: only parallel-row files (`apps/wired/audit_tasks/progress_notes/T-AUD-889.{md,blocker.json}`,
  `apps/wired/audit_tasks/results/RESULT_T-AUD-889.md`; later also `labs/comlab/registry/tests/test_t_aud_672_d13.py`).
- branch `audit-T-AUD-fixes-20261211`; `BASE` = `2ae84331`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE:
  - Step 1: `REPRO D3 evaluate_monitor kwargs=['dictionary_path', 'margin_pct', 'mid_key'] with dna EURO_6 vs euro_emission_category forwarded (evaluate_monitor docstring: 'DNA-derived emissions era gate'); MONITOR_ABORTED branch dead`
  - Step 2: `614 passed in 15.77s`
  - Step 3: the parallel-row lines above only.
- NEW test on BASE (`pytest -q tests/test_t_aud_675_d3.py`): `1 failed, 1 passed`. Failure line:
  `At index 0 diff: {'mid_key': 'MID_A1_TID_53', 'monitor_incomplete': False, 'euro_emission_category': None} != {... 'euro_emission_category': <EuroEmissionCategory.EURO_6: 'EURO_6'>}`.
  The guard (`dna_view=None`) passes on BASE, as allowed.

## Readiness challenge

(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `2ae84331`, only parallel-row lines in `git status`, probe prints `REPRO D3`, suite `614 passed`.
(b) The decisive test fails for the intended reason: the MONITOR_ABORTED gate receives `euro_emission_category=None` from a EURO_6 DNA view.
(c) Independent expected value: `DtcLabDnaView.euro_emission_category` (`dna_view.py:94`) is `EURO_6` in `make_dna_view()` (`tests/conftest.py:194`); `evaluate_monitor` passes it unchanged to `_is_can_portable_monitor_aborted` (`mode06_evaluator.py:123-127`), so the gate must see `EURO_6`. The test asserts exactly that.
(d) No contradiction blocks the work. One soft finding (S1 below) is recorded and worked past.
(e) Teach-back: `sanitize` passes `self._dna_view.euro_emission_category` to `evaluate_monitor` (or `None` without a DNA view) and leaves `monitor_incomplete` at `False` with a comment. The decisive check is that the MONITOR_ABORTED gate receives `EURO_6` for a EURO_6 view, and the probe prints `NOREPRO D3`.

## Interfaces (unchanged)

- `DataFusionSanitizer.sanitize(raw_dtcs, raw_freeze_frame, raw_mode06, *, codes_cleared, active_mil, mil_flashing) -> DTCLabPayload`.
- `evaluate_monitor(mid_key, margin_pct, dictionary_path, *, monitor_incomplete=False, euro_emission_category=None) -> Mode06MonitorResult`; raises `ValueError` on a bad key or non-finite margin.
- Boundary cases: `dna_view=None` → pass `None` (the parameter default, so the result equals today's call); a view always has `euro_emission_category` (required field, `UNKNOWN` allowed, which the gate rejects).
- Approach chosen: one conditional expression in the existing call. Rejected: building a kwargs dict to omit the key when `dna_view=None`; passing the default `None` gives the same result with less code.

## Assumptions worked past

- **S1 (SOFT, R1 vs R2).** R2 says the EURO_6 case "reaches the `MONITOR_ABORTED` branch". R1 keeps `monitor_incomplete=False`, and the branch returns `MONITOR_ABORTED` only when `monitor_incomplete` is `True` (`mode06_evaluator.py:149-153`). So the state cannot be `MONITOR_ABORTED` from `sanitize`. Interpretation chosen: the test spies on the branch gate `_is_can_portable_monitor_aborted` and asserts it receives `euro_emission_category=EURO_6` (and `monitor_incomplete=False`); it also asserts the state is not `MONITOR_ABORTED`. A reviewer can change this test alone if the intent differs; no data loss. Recorded in `T-AUD-893.blocker.json`.
- Verification step 2 names `timeout 600`, above the 5-minute command limit. I ran it with `timeout 280`; the suite took about 16 s.
- Test fixtures: I first imported `make_dna_view`/`make_freeze_frame_raw` from `tests.conftest`. Pyright cannot
  resolve that import in this layout (the same 8 errors on the existing `tests/test_cases.py` and
  `tests/generative/test_fuzz.py`). So the test builds the DNA view inline (as the probe does) and uses the era3_014
  freeze frame inline (as `tests/test_t_aud_675_d4.py` does). Pyright on the touched files: 0 errors.

## Implementation

- `labs/dtclab/dtclab/core/data_fusion_sanitizer.py` Step 4: compute `euro_emission_category` from `self._dna_view`
  (`None` without a view) and pass it to `evaluate_monitor`. A comment says `monitor_incomplete` stays `False`
  because `sanitize` has no source for it. No new domain number.
- `labs/dtclab/tests/test_t_aud_675_d3.py` (NEW): a spy on `mode06_evaluator._is_can_portable_monitor_aborted`.
  The decisive case is EURO_6 → the gate receives `EURO_6`, `monitor_incomplete=False`, and the state is not
  `MONITOR_ABORTED`. The guard is `dna_view=None` → the gate receives `None`, and the result equals a direct
  `evaluate_monitor` call with today's arguments.
- Mutant (R1 reverted with `git apply -R`): `FAILED tests/test_t_aud_675_d3.py::test_euro6_dna_era_reaches_monitor_aborted_gate`,
  `1 failed, 1 passed`. R1 re-applied after the check.
- No R3 re-pin was needed: no existing test failed.
- Commit 1: `58180f66 fix(T-AUD-893): DTCLab sanitizer forwards the DNA euro era to evaluate_monitor (T-AUD-675 D3)`.

## VERIFICATION GATE

| step | command | base | after |
|---|---|---|---|
| 1 | `D3.py` probe | `REPRO D3 evaluate_monitor kwargs=['dictionary_path', 'margin_pct', 'mid_key'] ...` | `NOREPRO D3 kwargs=['dictionary_path', 'euro_emission_category', 'margin_pct', 'mid_key']` |
| 2 | dtclab suite (`timeout 280`) | `614 passed in 15.77s` | `616 passed in 8.57s` (614 + 2 NEW; no failed, no error) |
| 3 | `git status --porcelain` | parallel-row lines only | no line for this row's code or test files after commit 1. Other lines: `M apps/wired/audit_tasks/PROGRESS.md`, `M apps/wired/wired/composition.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-895.*`, `T-AUD-900.*`, `?? apps/wired/tests/test_t_aud_676_d4.py` (parallel rows / Cowork; left alone) |

Task-end gate (skill): py_compile OK; `py -m ruff check` "All checks passed!" on both files; `ruff --select S`:
0 hits on the sanitizer, 4 × S101 (`assert`) in the test file, the same as in every pytest file (for example
`tests/test_t_aud_675_d5.py`); pyright `0 errors, 0 warnings, 0 informations`; deployed-layout import `import ok`;
`audit/tools/isolation.py` `violations: 0`; anti-orphan: no new field, key, enum or function. `baseline.sh`: NOT RUN
(the task's Verification does not name it; the dtclab suite it covers ran in step 2). Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff is 6 added lines in Step 4 of `sanitize` plus the new test. No other line changed. CLEAN.
- Contracts: no new payload field. CLEAN.
- Provenance: no numeric literal added in production code. CLEAN.
- Boundaries: no cross-lab import. The test imports only `dtclab`. CLEAN.
- Tests: no network. The spy wraps the real gate and does not change its result. CLEAN.
- Craft: `dna_view=None` passes the parameter default `None`, so the call result is the same as before. CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, baseline, red test, fix, verification, commit 1 | 2026-12-15T23:14:52Z | 2026-12-15T23:19:07Z | 4 | ABSENT |
| note, RESULT | 2026-12-15T23:19:07Z | 2026-12-15T23:20:11Z | 1 | ABSENT |

Total: 5 min (expected 25, stop rule 60).

Minutes come from `date -u` arithmetic on the clock readings above. No clock reading was taken between the red test and commit 1, so those steps share one phase. Context use is ABSENT: no meter is available in this session.
