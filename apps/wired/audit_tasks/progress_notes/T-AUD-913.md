# T-AUD-913 progress note

Task: `apps/wired/audit_tasks/T-AUD-913_logic_fix_dtc_dna_view_model_absent_913(1).md` (plan: NONE).
Defect: T-AUD-779 D4 (`audit/logic_20261213/triage/S6.md:30`).

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
3e96f021
$ (preconditions loop)
checked
# Verification 1
REPRO D4 DtcLabDnaView(make='CHRYSLER', model=''); VinDNA has no 'model' key; 0 readers of .make/.model in labs/dtclab/dtclab vs each DNA-view field read by DTCLab (dtclab/schemas/dna_view.py docstring: 'Slim VehicleDNA projection consumed by DTCLab')
# Verification 2 (labs/dtclab)
618 passed in 9.82s
# Verification 3 (apps/wired)
319 passed in 61.78s (0:01:01)
# Verification 4
(empty)
```

BASE = `3e96f021`.

## Readiness

- (a) Starting state matches: clean `git status`, branch `audit-T-AUD-fixes-20261211`, BASE `3e96f021`, preconditions `checked`, probe REPRO, 618 / 319 passed (the authoring counts).
- (b) The NEW decisive test fails on BASE for the R1 reason: `E       AssertionError: assert '' is None` (`tests/test_t_aud_779_d4.py::test_view_model_is_none_for_decoded_vin`; `1 failed, 2 passed`). The two guards pass on BASE, as allowed.
- (c) Independent expected value: `decode_vin('1C3ANE9L34X009518').to_json_payload()` gives `make='CHRYSLER'` and `'model' in d == False` (one-liner run). So after R1 `view.model` must be `None` and `view.make` stays `'CHRYSLER'`; the probe condition `view.model == ""` is then false, so it prints `NOREPRO D4`.
- (d) No contradiction blocks implementation. Two soft findings (below, and in `T-AUD-913.blocker.json`).
- (e) Teach-back: `DtcLabDnaView.model` becomes `str | None = None`, and `_build_dtc_dna_view` stops passing a fabricated `""`, so a decoded VIN gives `view.model is None`. The decisive check is the D4 probe printing `NOREPRO D4` and `test_view_model_is_none_for_decoded_vin` passing (it fails on BASE).

Order note: I created `tests/test_t_aud_779_d4.py` and ran it (red gate) before I wrote this note. No production file was edited before this note.

## Assumptions worked past

- Soft STALE-ANCHOR: the task cites `composition.py` "near `:770`"; the `model=` argument is at `:836` (`grep -n 'model=str(vin_dna.get("model")' apps/wired/wired/composition.py` → `836:`). The literal is unique inside `_build_dtc_dna_view`, so I edit it there.
- Soft SCOPE (R3): `apps/wired/tests/test_t_aud_4d_dtc_dna_view.py:28` asserts the defect (`assert view.model == ""`). I re-pin it to `assert view.model is None` in a separate commit that names it.
- R1 says `Optional[str]`. The file imports nothing from `typing`, and the write scope allows "the `model` field and the class docstring only", so I write the equivalent `str | None = None` (the module docstring already uses the `X | None` form). No new import.
- Interfaces: `_build_dtc_dna_view(vin_dna: dict[str, Any]) -> DtcLabDnaView | None` is unchanged. `DtcLabDnaView.model: str | None = None`. Boundary cases: `model` key absent (decoded VIN), which is the only real case: `VinDNA` has no `model` key. No reader of `.model` exists in `labs/dtclab/dtclab` (probe `readers()` is empty), so `None` breaks no consumer. Rejected approach: remove `make`/`model` (the probe reads `view.model`; the task forbids it).

## Implementation

- Red test written first (`apps/wired/tests/test_t_aud_779_d4.py`): decisive `test_view_model_is_none_for_decoded_vin`; guards `test_decoded_vin_has_no_model_key`, `test_view_make_unchanged`.
- `labs/dtclab/dtclab/schemas/dna_view.py`: `model: str | None = None`; class docstring line "``make`` and ``model``: carried, not read by DTCLab."
- `apps/wired/wired/composition.py:836`: removed `model=str(vin_dna.get("model") or "")`, so the default `None` applies.
- R3 re-pin: `apps/wired/tests/test_t_aud_4d_dtc_dna_view.py:28` `assert view.model == ""` → `assert view.model is None` (own commit `6e6fafeb`).
- Mutant (R1 reverted with `git checkout 3e96f021 -- <2 files>`, then restored from HEAD): `E       AssertionError: assert '' is None`, `1 failed, 2 passed`. Mutant killed.
- HEAD moved during the row (Cowork commits for T-AUD-903/908/912/985/984). The edits applied cleanly; the after-run is on the moved tree.

## VERIFICATION GATE

```
# 1. probe
NOREPRO D4 view=DtcLabDnaView(make='CHRYSLER', model=None, model_year=2004, ...) readers=[]
# 2. labs/dtclab
618 passed in 7.19s            (base 618; no new dtclab test in this row)
# 3. apps/wired
322 passed in 48.22s           (base 319 + 3 NEW; no failed, no error)
# 4. git status --porcelain (after commits)
 M apps/wired/audit_tasks/DISPATCH.md                                   (Cowork, not this row)
 M apps/wired/audit_tasks/PROGRESS.md                                   (Cowork, not this row)
?? apps/wired/audit_tasks/T-AUD-984_logic_fix_dispatch_drop_alias_orphans_984(1).md  (Cowork, not this row)
?? apps/wired/audit_tasks/authoring/T-AUD-984.author.md                (Cowork, not this row)
?? apps/wired/audit_tasks/progress_notes/T-AUD-913.blocker.json         (this row; commit 2)
?? apps/wired/audit_tasks/progress_notes/T-AUD-913.md                   (this row; commit 2)
```
Previous decisive failure absent: the probe no longer prints `REPRO D4 ... model=''`. Steps 1-3 ran on the working tree before the commits; the committed content is identical (`git status` shows no code path after the commits).

## CODE REVIEW

- `py_compile`: ok on 4 files. `py -m ruff check`: All checks passed. `ruff --select S` (2 source files): All checks passed.
- pyright 1.1.410: 7 errors in `composition.py` at lines 283, 401, 758-768. The same 7 exist in `git show HEAD:apps/wired/wired/composition.py` (copy under `C:\4DApp\recheck\T-AUD-913\`), so they predate this row. 0 new errors; 0 in `dna_view.py` and the tests.
- Anti-orphan: no new field; `model` keeps its probe reader and the test readers.
- Diff review: 3 changed lines in source, each traced to R1; 1 re-pinned line under R3; nothing else.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish (one session, plan: NONE) | 2026-12-15T23:39:52Z | 2026-12-15T23:44:31Z | 4.65 | ABSENT |

I read the clock only at First action and at the finish, so there is one measured phase (no split is estimated). The total comes from `date -u` reads (start, finish): `echo $(( ($(date -d 2026-12-15T23:44:31Z +%s) - $(date -d 2026-12-15T23:39:52Z +%s)) ))` = 279 s. Context percentage: ABSENT (not exposed to the agent).
