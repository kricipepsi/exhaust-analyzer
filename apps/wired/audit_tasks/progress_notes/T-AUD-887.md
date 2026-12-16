# T-AUD-887 progress note

Row T-AUD-887 (defect T-AUD-671 D14). Branch `audit-T-AUD-fixes-20261211`. BASE `0ac512b8`.

## Baseline (on BASE, 2026-12-15T23:03Z)

First action: branch `audit-T-AUD-fixes-20261211`, short sha `0ac512b8`. `git status --porcelain` showed only
untracked notes of parallel rows (`T-AUD-884.*`, `T-AUD-890.*`, later `T-AUD-905.md`).
Preconditions: `checked`, no `MISSING` line.

| step | base output |
|---|---|
| 1 probe | `REPRO D14 cold_start_mode=True UI claims warm-only rules down-weighted, but read_in_routing=False and verdicts are identical vs cold_start_mode consumed or notice corrected` |
| 2 apps/ui | `167 passed in 48.77s` |
| 3 labs/comlab | `1278 passed, 5 skipped in 20.45s` |
| 4 git status | `?? apps/wired/audit_tasks/progress_notes/T-AUD-905.md` (parallel row) |

## Readiness

(a) Starting state matches: branch and preconditions as stated; the base counts (167, 1278+5s) differ from the
authoring counts (165, 1273+5s) because parallel rows of the batch have committed tests; the "after" check uses my
measured base. The probe is REPRO as expected.
(b) The new test `apps/ui/tests/test_t_aud_671_d14.py` must fail on BASE because the `cold_start_mode` notice contains
"down-weighted" and lacks "no rule was re-weighted" (red run recorded below).
(c) Expected value derived from R1: the notice for `cold_start_mode=True` is exactly "Cold-start symptom noted — the
diagnosis is for a warm engine at idle; no rule was re-weighted."; the probe's `claims_downweight` becomes False, so it
prints `NOREPRO D14 read_in_routing=False`.
(d) No contradiction prevents implementation. `test_t_aud_10d_result_panels.py:36` pins the old D14 text: R3 re-pin,
separate commit, soft SCOPE finding.
(e) Teach-back: replace the false cold-start notice in `ROUTING_NOTICES` with the R1 text, and change the
`LabRoutingDirective` consumer line so that `cold_start_mode` is read only by the UI notice. The decisive check is the
probe printing `NOREPRO D14` and the new test failing on BASE and passing after.

### Assumptions worked past

- R1 names "the `RoutingDirective` docstring near `:602`". The class is `LabRoutingDirective`; its consumer line is
  `vocabulary.py:603`. Same docstring, soft literal mismatch (settled by `grep -n cold_start_mode
  labs/comlab/comlab/schemas/vocabulary.py`).
- The `cold_start_mode` attribute docstring (`vocabulary.py:619-620`) also says fault_atlas_router reads the flag. R1
  authorises "the consumer line only", so I leave it and record it as a finding.
- Verification uses `timeout 600` while the contract caps commands at 5 minutes. I ran the suites with `timeout 280`;
  each takes under 1 minute.
- Triage cites `ui_payload.py:1410`; the notice is at `:1420`. The task itself pins no line for it.

## Red run (BASE, before the R1 edit)

`pytest tests/test_t_aud_671_d14.py`: `1 failed, 1 passed`. Decisive failure line:
`E       AssertionError: assert 'down-weighted' not in 'Cold-start ...wn-weighted.'`
(the guard case `test_no_notice_without_cold_start` passes on BASE, as allowed).

Mutant (R1 reverted with `git show HEAD:apps/ui/ui_payload.py`, then restored): same decisive failure, `1 failed, 1 passed`.

## VERIFICATION GATE

| step | after | expected | verdict |
|---|---|---|---|
| 1 probe | `NOREPRO D14 read_in_routing=False` | `NOREPRO D14` | PASS |
| 2 apps/ui | `169 passed in 37.54s` | base 167 + 2 new, no failed/error | PASS |
| 3 labs/comlab | `1280 passed, 5 skipped`; with `--ignore=tests/test_t_aud_774_d4.py` (T-AUD-897's new file): `1278 passed, 5 skipped` | base 1278 + 0 new (this row adds no comlab test) | PASS |
| 4 git status | only parallel-row lines (`M apps/wired/wired/composition.py`, `?? T-AUD-894.md`, `?? apps/wired/tests/test_t_aud_676_d3.py`) plus this note before commit 2 | nothing for this row's files | PASS |

Step 3 first run printed `1 failed, 1279 passed, 5 skipped` while T-AUD-897 had `delta_engine.py` and
`tests/test_t_aud_774_d4.py` uncommitted mid-edit. A rerun after its commit `1299e7e9` printed `1280 passed, 5 skipped`
with no failure. This row touched no comlab code that a test executes (docstring only).

Task-end gates: `py_compile` OK on 4 files; `ruff check` all passed; `ruff check --select S` all passed on the two
production files (S101 `assert` only in the test files, the suite's norm); pyright `0 errors, 0 warnings`; deployed
import `from wired import diagnose` OK. Anti-orphan: no new name. Baseline `audit/tools/baseline.sh`: NOT RUN (the task's
Verification names the two suites; it does not name baseline.sh).

## CODE REVIEW

- Scope: 3 lines of production text (`ui_payload.py:1420`, `vocabulary.py:603-604`), 1 new test file, 1 re-pin line.
  Every line traces to R1, R2 or R3. CLEAN.
- Contracts / provenance / boundaries: no new field, number or import. CLEAN.
- SCOPE finding (soft, R3): `apps/ui/tests/test_t_aud_10d_result_panels.py::test_routing_notices_follow_the_flags`
  pinned the old D14 text; re-pinned in its own commit `23293e05`.
- Finding (not fixed, outside "consumer line only"): the `cold_start_mode` attribute docstring
  `vocabulary.py:620-621` still says "fault_atlas_router activates cold-start hypothesis branch". It now contradicts the
  corrected class docstring. Cowork to decide a follow-up.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, baseline, implement, verify | 2026-12-15T23:03:28Z | 2026-12-15T23:09:32Z | 6 | ABSENT |
