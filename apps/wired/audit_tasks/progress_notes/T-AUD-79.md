# T-AUD-79 progress note

## Readiness
(a) Starting state matches: `git branch --show-current` → `fix/T-AUD-79`; `git status --porcelain` empty; `rehearsal`
    printed; preconditions print `checked`, no MISSING. HEAD bed82e1 (one authoring commit over fix/T-AUD-78 f94228f).
    The three target blocks sit at the lines the rehearsal patch names (sed -n 255,264p / 665,674p / 874,884p).
(b) Red test: expected `4 failed, 4 passed` on base (P1); run below after copying the test and before the registry edit.
    Intended reasons: MW-003 -15 pruned by lower -10; CT-003 -20 and 6 KeyError `longft1` (base gate is on shrtft1);
    CF-006 +15 admitted by `>= -10` with no upper bound.
(c) Independent derivation from `evaluate_operator` (fault_atlas_router.py:795) over the 8 cases: base → 4 fail
    (MW -15, CT -20, CT 6, CF 15), 4 pass; after R2 → MW [-25,10]: -15 T, -26 F, 11 F; CT <= -10: -20 T, 6 F;
    CF [-10,10]: -7 T, 15 F, -11 F → 8 passed. Agrees with P1/P2.
(d) No contradiction: R2 edits equal `rehearsal.patch` hunk for hunk; `git apply --check` passes on base; file is LF
    (`git ls-files --eol` i/lf w/lf), so applying the patch edits in place without re-serialising (R3).
(e) Teach-back: change three v1 obd_live_pids trim gates (MW-003 STFT lower bound -25, CT-003 LTFT <= -10, CF-006 LTFT
    in [-10,10]) and add Cowork's 8-case test. Decisive check: the new test goes 4/4 → 8 passed while registry, comlab,
    wired suites and the 314-case corpus stay at P2, and the registry diff equals rehearsal.patch.

## Assumptions worked past
- R2 edits applied with `git apply rehearsal.patch` (the reference) rather than by hand: identical bytes, in-place, LF kept.
- Criterion 3 says `git status --porcelain` is empty after the commit, but Deliverables 2-3 put this note and the
  RESULT inside the clone (tracked folder; Cowork commits them on acceptance, as for T-AUD-119). I committed only the
  two R2 files; after the commit the porcelain shows only these two deliverables as `??`. SOFT: the reviewer sees it
  from the status line below.

## Red run (before the registry edit, test copied, `cmp` same)
`pytest -q tests/unit/test_t_aud_79_trim_gates_g5c.py` → `4 failed, 4 passed`: MW-003 -15 (AssertionError),
CT-003 -20 and 6 (KeyError `longft1`, line 28), CF-006 +15 (AssertionError). Equals P1 and readiness (c).

## Edit
`git apply C:/4DApp/recheck/T-AUD-79/rehearsal.patch` → 9 insertions, 6 deletions; eol still i/lf w/lf; json.load ok.
`py -m ruff check` on the test file: All checks passed.

## VERIFICATION GATE
| step | expected (P2) | got |
|---|---|---|
| 1 registry | 557 passed, 5 skipped | `557 passed, 5 skipped in 2.27s` |
| 1 comlab | 629 passed | `629 passed in 10.89s` |
| 2 wired | 193 passed | `193 passed in 8.22s` |
| 2 new test | 8 passed | `8 passed in 0.41s` (was `4 failed, 4 passed`) |
| 3 corpus | changed 0 of 314; 223 of 314 (before 223); gained 0 lost 0 | identical three lines |
| 4 patch equality | no output | no output (grep exit 1); the unfiltered `diff` also exits 0 |
`case_library.html` restored by step 1's `git checkout --`; not in the status.
Previous decisive failure absent: MW-003 -15 admitted, CT-003 has `longft1`, CF-006 +15 rejected.

## CODE REVIEW
- Scope: commit 110a876 touches exactly the two R2 files (`2 files changed, 77 insertions(+), 6 deletions(-)`).
- Registry diff equals rehearsal.patch byte for byte (step 4 unfiltered diff exit 0); layout and LF kept (R3).
- ERR-CT-003 VVT_FAILURE entry untouched (only the CAM_TIMING_RETARDED_MAP hunk at @@ -876 changed).
- Test file identical to Cowork's copy (`cmp`). No findings.

## Git
`git branch --show-current` → `fix/T-AUD-79`
`git log --oneline fix/T-AUD-78..HEAD` →
110a876 fix(T-AUD-79): G5c v1 trim gates per ruling T-AUD-78 (MW-003 shrtft1 [-25,10], CT-003 longft1 <= -10, CF-006 longft1 [-10,10])
bed82e1 T-AUD-79 authored (G5c code gates, tier 3, rehearsed); T-AUD-120 registered (v1 duplicate fault_ids)
(bed82e1 is Cowork's authoring commit, present at the baseline.)

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish (single session, plan NONE) | 2026-12-06T16:37:43Z | 2026-12-06T16:39:47Z | 2.1 | ABSENT (no context meter exposed) |
Minutes computed with `$PY -c` datetime subtraction. Budget 20 min, tripwire 35 min: not reached.
