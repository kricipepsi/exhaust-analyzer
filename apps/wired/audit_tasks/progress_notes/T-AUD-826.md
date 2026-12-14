# T-AUD-826 progress note

## Baseline (First action, 2026-12-14T23:36:18Z)
- `git branch --show-current` → `audit-T-AUD-fixes-20261211`; `BASE` = `9c631113`.
- `git status --porcelain`: only parallel-row files (`labs/gaslab/gaslab/resolution.py`, T-AUD-808/824 notes,
  `T-AUD-824.blocker.json`, `labs/gaslab/tests/unit/test_t_aud_673_d6_persistent_lean.py`, later
  `labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py`). Left alone.
- Preconditions → `checked`, no `MISSING`.
- Verification on base:
  - Step 1: `REPRO D12 maf_per_litre(rpm=0)=0.0 LC-003_row_matched=True vs None / False (engine off)`
  - Step 2: `739 passed, 5 skipped in 3.49s` (task says 728; see Assumptions).
  - Step 3: no output. Step 4: parallel-row lines only.

## Readiness
(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `9c631113`, D12 REPRO, guard at
    `integration_shim.py:514` is `if rpm > 1100.0 or ect_c < 70.0:`.
(b) New test fails on BASE for the intended reason: `E       assert 2.0 is None` for rpm 0 and 600 (2 failed, 2 passed).
(c) Independent expected value: MAF 4.0 g/s / 2.0 L = 2.0 at rpm 650 and 800 (ECT 90 ≥ 70, rpm ≤ 1100); `None` at
    rpm 0 and 600 (< 650, wiki line 14: "Stabilised Idle (SI): 650–900 RPM, warm"). Test asserts exactly these.
(d) No contradiction prevents implementation.
(e) Teach-back: add `rpm < 650.0` to the existing `rpm > 1100.0` None-guard in `_maf_per_litre`, with a wiki SI
    comment. Decisive check: D12 probe prints `NOREPRO D12` and the new tests pass (0/600 None, 650/800 number).

## Assumptions worked past
- SOFT: registry suite base count is 739 passed, 5 skipped, not 728 (tests landed by earlier accepted rows on the
  branch, e.g. T-AUD-815). I use 739 as the base; after = 739 + 4.
- Verification step 2 uses `timeout 600`; AGENTS.md caps commands at 5 min. The suite runs in ~4 s, so the cap never
  binds; I ran the exact command.
- Criterion 3: a parallel row (T-AUD-808, commits `4e0ac1b6`, `b7784b2b`) committed on the same branch after BASE,
  and other rows hold working-tree edits (`fault_atlas_router.py`). So `git diff 9c631113 --stat` also lists their
  paths. I checked this row's scope with `git show --stat c6e9c0be`: only my two paths.

## Mutant
`rpm <= 0.0` in place of `rpm < 650.0` → `FAILED tests\test_t_aud_672_d12_maf_rpm_floor.py::test_below_si_floor_is_none[600.0]`
(1 failed, 3 passed). Fix restored; `git diff` shows `rpm < 650.0`.

## VERIFICATION GATE
- Step 1: `NOREPRO D12` (base: `REPRO D12 maf_per_litre(rpm=0)=0.0 LC-003_row_matched=True ...`).
- Step 2: `743 passed, 5 skipped in 3.40s` (base 739 + 4 NEW; no failed, no error).
- Step 3: no output.
- Step 4: no line for this row's code/test after commit `c6e9c0be`; lines left are parallel rows' files
  (`fault_atlas_router.py`, `labs/gaslab/...`, T-AUD-808/824 notes, `test_t_aud_671_d11_stage_d.py`) plus this note.
- py_compile OK; `py -m ruff check` and `--select S`: All checks passed.
- pyright: 1 error at `integration_shim.py:1150` (`Operator "+" not supported for "float | None"`), pre-existing:
  same error at line 1149 of the BASE copy (`git show 9c631113:... > recheck/T-AUD-826_base_shim.py`). Not caused here.
- Deployed-layout import: `import ok`.
Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright error only).

## CODE REVIEW
- Scope: one guard line + one comment line in `_maf_per_litre`; one new test file. Nothing else.
- Provenance: 650 cites `OBDLab_KG_Wiki.md §Stabilised Idle (SI)` (wiki line 14).
- Contracts/boundaries: no new field, no import change. Anti-orphan: no new name.
- Tests: pure-function, no network. Red on BASE, green after, mutant killed.
- Not changed: the docstring still says "P1: rpm <= 1100" only; R1 pins a comment, not a docstring edit.

## Time
phase | start | end | minutes | context at end
all (single session) | 2026-12-14T23:36:18Z | 2026-12-14T23:37:59Z | 1.7 (101 s, by `date` arithmetic) | ABSENT
