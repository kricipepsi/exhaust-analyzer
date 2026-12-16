# T-AUD-915 progress note

Row T-AUD-915 (defect T-AUD-779 D6, `audit/logic_20261213/triage/S6.md:32`). Branch `audit-T-AUD-fixes-20261211`.
BASE = `145aecdf`.

## Baseline (on BASE)

First action: `git status --porcelain` showed only parallel row T-AUD-914 files
(`labs/obdlab/obdlab/schemas/__init__.py`, `labs/obdlab/obdlab/schemas/dna_view.py`,
`apps/wired/audit_tasks/progress_notes/T-AUD-914.md`, `labs/obdlab/tests/unit/test_t_aud_779_d5.py`);
branch `audit-T-AUD-fixes-20261211`; sha `145aecdf`. Preconditions: `checked`, no `MISSING`.

Verification on BASE:
- Step 1: `422 passed, 1 skipped, 4 deselected in 95.39s (0:01:35)` (matches the authoring count).
- Step 2: the four T-AUD-914 lines above only.

R1 reader grep (`grep -rn "LambdaBand\|GasBehavior\|CatalystStatus" labs apps --include=*.py`): hits only in
`labs/gaslab/gaslab/contracts.py` (definitions), `labs/gaslab/gaslab/__init__.py` (re-export) and
`labs/gaslab/tests/unit/test_contracts.py` (a test, not production). No production reader: no stop (b).

Red gate (NEW `labs/gaslab/tests/unit/test_t_aud_779_d6.py` on BASE): `3 failed`, each
`AssertionError: assert 'reserved contract surface' in 'Discretised lambda regions.  Source: ...'` (and the
GasBehavior and CatalystStatus equivalents).

## Readiness

(a) Starting state matches: branch, base count 422/1/4 and the status lines are as the task states (parallel T-AUD-914 lines only).
(b) The NEW test fails on BASE because no docstring has "reserved contract surface", which is the R1 defect.
(c) Derived expected value: after R1, 3 NEW cases pass, so step 1 gives 425 passed, 1 skipped, 4 deselected; the test checks the same two literals R1 names.
(d) No contradiction: R1 pins the file, the three docstrings and both literals; DTCState is at `vocabulary.py:57-66` (task says "near :54-62"), which is within the "near" tolerance.
(e) Teach-back: add the DTCState-form note ("reserved contract surface", "Not consumed by production code") to the docstrings of LambdaBand, GasBehavior and CatalystStatus, and change nothing else. The decisive check is the NEW parametrised test: green after the edit, red on revert, with the full gaslab suite at 425 passed.

Assumptions worked past:
- The DTCState note sits a few lines lower than the cited `:54-62` (now `:57-66`); same text, so not a stop.
- CatalystStatus already says "Internal-only in v1". I keep that phrase and add the note, because R1 says "add".
- The probe `T-AUD-779/D6` stays REPRO (R1); not run as a gate, per `### Context ###` ("Probe(s): none in Verification").

## Implementation

`labs/gaslab/gaslab/contracts.py`: the docstrings of `LambdaBand`, `GasBehavior` and `CatalystStatus` now have the
DTCState-form note ("— reserved contract surface." / "Not consumed by production code.  The enum is kept for future
typed-API consumers."), with each `Source:` citation kept. No member and no reader changed. NEW
`labs/gaslab/tests/unit/test_t_aud_779_d6.py`: one test, parametrised over the three enums, that asserts both literals.
Commit 1: `5a68fa68`.

## VERIFICATION GATE

- Step 1: `425 passed, 1 skipped, 4 deselected in 65.00s` (BASE 422 + 3 NEW cases; no `failed`, no `error`). PASS.
- Step 2: after commit 1, `git status --porcelain` has no line for this row's code or test files. The other lines belong to
  parallel rows (T-AUD-903, 908 notes; comlab, composition and probe `T-AUD-779/D5.py` edits). They were left alone. PASS.
- Red/mutant: on BASE the NEW test gives `3 failed` (`assert 'reserved contract surface' in 'Discretised lambda regions. ...'`).
  In-memory mutant (HEAD~ source of `contracts.py` exec'd, no tree change): `MUTANT LambdaBand False`, `GasBehavior False`,
  `CatalystStatus False`. PASS.
- Scoped: `pytest tests/unit/test_t_aud_779_d6.py tests/unit/test_contracts.py` gives `41 passed`.
- R3 re-pins: none needed (no existing test failed).

## CODE REVIEW

- py_compile: both files OK. `py -m ruff check`: All checks passed. pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
- `ruff --select S`: `contracts.py` clean. The test has 2× S101 (`assert`), which is the suite norm
  (`test_contracts.py` has 26 S101). This is not a finding.
- Anti-orphan (gate 8): no new field, key, enum value or function. The only new thing is docstring text, and the NEW test reads it.
- Diff review: every changed line is in one of the three docstrings or in the NEW test. Each `Source:` citation is kept.
- Not run: `baseline.sh`, isolation.py and the deployed-layout import (task-end gates 3, 5 and 7). The task's
  Verification does not name them, and a docstring-only edit cannot change imports. Status: NOT RUN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T23:29:43Z | 2026-12-15T23:34:02Z | 4.3 | ABSENT |
| finish (note, RESULT) | 2026-12-15T23:34:02Z | 2026-12-15T23:34:19Z | 0.3 | ABSENT |
