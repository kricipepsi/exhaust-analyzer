# T-AUD-429 progress note

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-429`; `git status --porcelain` empty;
  `grep -c '"TB"' cylinder_heuristic.py` = 1. HEAD a07dd1d1, one commit above `audit-T-GASA-59` (0c5210e4, the
  task-authoring commit). Preconditions print `checked`, no `MISSING`.
- (b) The tests fail for the intended reason: the R11 tests pin the TecDoc values, and the unmodified module returns
  the P1 values. Red-gate run below (before R1-R10).
- (c) Expected values derived from R1-R10 by hand: 4 corrected + 1 decoder + 18 of 21 new cases fail = 23 failures.
  `N20B20` (tens 2, `N` → I4), `G4KC` (G4 → I4) and the 0.7 L case (≤ 1.2 → I3 before; ≤ 0.8 → I3 after) pass before.
  `AER` 1.0 SEAT gives I3 before (≤ 1.2) and I4 after. Evidence lines agree: EVIDENCE_T-AUD-415.md:14 (≤ 1.2 band
  {4: 493}), :26 (M73 = 12), :34 (VK = 8), :64 (JZ inline 6, G6/G8 V, B8 V8), :70 (VW 1.2 L 20 x 3).
- (d) No contradiction. Side checks: `test_seat_dispatches_vw_audi` (CGPA 1.2 SEAT → I3) stays green through R8;
  `test_i3_induction_turbo` (B38) stays green through R2 (tens 3 + `B` → I3, `_induction` gives TURBOCHARGED).
- (e) Teach-back: I change ten rules in `cylinder_heuristic.py` so the heuristic returns the TecDoc 1Q2019 majority
  count and layout, and I correct the R11 tests and add 21 parametrised cases. The decisive check is the VINLab suite
  at `441 passed, 8 skipped`, with DNALab `27 passed` and wired `209 passed` unchanged.

## Assumptions worked past

- R12 says "run both test files once". I run the two files together in one pytest call from `labs/vinlab`.
- R12 "the 4 corrected heuristic tests fail": only 3 fail. `test_dacia_renault_i3` with the R11 inputs
  (`H4BT` 0.9 DACIA) already passes on the unmodified module, because the 0.9 L fallback gives 3 I3. SOFT; the record
  is `progress_notes/T-AUD-429.blocker.json` (validator `OK`). I kept the R11 test as written. After R10 it passes
  through the brand rule.
- No commit. The task's Verification expects `git status` to list the module, the two test files, the note and the
  RESULT, so I left the work uncommitted on `fix/T-AUD-429` for Cowork's review.

## R12 red gate (after R11, before R1-R10)

`cd labs/vinlab && pytest -p no:cacheprovider -q tests/unit/test_cylinder_heuristic.py tests/unit/test_decoder.py`

```
FAILED test_cylinder_heuristic.py::test_disp_fallback_1_0l
FAILED test_cylinder_heuristic.py::test_disp_fallback_5_5l
FAILED test_cylinder_heuristic.py::test_nissan_tb_i6
FAILED test_cylinder_heuristic.py::test_t_aud_429_tecdoc_counts[...]  x 18 (all except N20B20, G4KC, UNKNOWN_CODE-0.7)
FAILED test_decoder.py::TestHeuristicBanks::test_heuristic_v_engine_emits_two_banks
22 failed, 108 passed, 2 skipped in 2.99s
```

22 failed, against the 23 that R12 predicts: `test_dacia_renault_i3` passes before the change (see the assumption above).
`test_i3_induction_turbo` stayed green before and after the change.

## VERIFICATION GATE

Run from `C:/4DApp/repo` with the task's exact commands.

```
# 1.
441 passed, 8 skipped in 15.10s
# 2.
27 passed in 0.76s
209 passed in 17.68s
# 3.
All checks passed!
 M labs/vinlab/tests/unit/test_cylinder_heuristic.py
 M labs/vinlab/tests/unit/test_decoder.py
 M labs/vinlab/vinlab/overlay/cylinder_heuristic.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-429.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-429.md
```

(The RESULT was written after this run.) Previous decisive failure is gone: the 22 red-gate failures are now green,
and step 1 is P2 + 21 (420 → 441). Step 2 equals P2.

The P1 after-probe gives `M73B54` 12 V12, `VK56DE` 8 V8, `G6BA` 6 V6, `B8444S` 8 V8, `2JZGE` 6 I6 brand_rule,
`KLZE` 6 V6, `B38` 3 I3 TURBOCHARGED, and `CGPA` 1.2 SEAT 3 I3.

Extra gates: `py -m ruff check --select S` gives only S101 (asserts in tests): 250 after, against 248 before. The +2
are the asserts in the new parametrised test. `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe
cylinder_heuristic.py` gives `0 errors, 0 warnings, 0 informations`.

## CODE REVIEW

- Scope: every changed line maps to R1-R11. No other brand rule changed (Mercedes, Subaru, Mitsubishi, PSA and the
  BMW numeric branch are untouched).
- Contracts: no new field or payload key. The new names `_TOYOTA_I6`, `_NISSAN_V8` and `_NISSAN_I6` are module-private,
  and each is read in its brand function. `_NISSAN_TURBO_I4` is gone; grep shows no other reader.
- Provenance: the R1 and R8 comments cite T-AUD-415, as the task gives them.
- Boundaries: no new import in the module. The test file adds `import pytest`.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T20:28:50Z | 2026-12-10T20:32:07Z | 3.3 | ABSENT |
