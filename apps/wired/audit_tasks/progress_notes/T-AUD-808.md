# T-AUD-808 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-808_logic_fix_persistent_lean_cosurvival_808(2).md` (plan: NONE).

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-824.md
audit-T-AUD-fixes-20261211
26b3102b
```
BASE = `26b3102b`. The untracked files belong to parallel rows (T-AUD-824, and T-AUD-816 appeared later). Left alone.

Preconditions: `checked`, no `MISSING` line. Ledger: T-AUD-809 is `done` (accepted 2026-12-14).

Verification on BASE:
```
1. REPRO D6 idle_only=LEAN_MIXTURE with_persistent_high=UNCLASSIFIED diagnose=CF-001/catalyst_failure(abstained=True) vs LEAN_MIXTURE (LC-001)
2. 353 passed, 1 skipped, 4 deselected in 23.51s
3. 284 passed in 40.73s
4. ?? apps/wired/audit_tasks/progress_notes/T-AUD-816.md
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-824.md
```

## Wiki quotes (R1)

- GASWIKI-05 §FAULT_LEAN_MIXTURE (`labs/gaslab/wiki/05_fault_atlas_part_a.md:47-50`):
  "**gas_vector:** HC low (< 300 ppm) | CO **< 0.1 %** | CO₂ < 13 % | O₂ **> 2.5 %** | NOₓ very high under load | λ **> 1.05**"
  and "**discriminator:** triangle valid, HC modest. If HC rises significantly, route to → FAULT_LEAN_MISFIRE."
  The fault has no RPM gate. A lean that persists at 2500 RPM is still a lean mixture (for example fuel starvation).
- GASWIKI-08 §8.9 (`labs/gaslab/wiki/08_diagnostic_tactics.md:61-71`):
  "The defining question for each family is **does the signature normalise, persist, or worsen with RPM?**"
  and the row "**Lean (vacuum/fuel)** | ... | O₂ < 1 %, CO₂ 14–15 %, HC < 50, λ → 1.0 | A fixed vacuum leak becomes
  insignificant against metered air at 2500 → **normalises**".
  §8.9 uses the idle→2500 behaviour to separate families. It does not say that a non-normalising lean is not lean.
  The separation is against a competing family: `_resolve_lean_timing_cosurvival()` already encodes the
  lean vs CAM_TIMING_RETARDED_MAF split (normalise → lean, persist → cam MAF).

## Readiness challenge

(a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, BASE `26b3102b`, preconditions `checked`,
    probe REPRO with the exact base text. Exception (soft): suite counts are 353/284, not the task's 345/282
    (later accepted rows such as T-AUD-809/810/819 added tests after the spec's counts). Recorded in the blocker JSON.
(b) The NEW test (a) fails on BASE because `apply_differentiators` deletes `LEAN_MIXTURE` when the lean does not
    normalise at 2500 (`resolution.py:334-335`), before `_resolve_lean_timing_cosurvival()` sees it.
(c) Independent expected value: the probe high reading (O₂ 3.5, λ_chem 1.194) fails the CAM_MAF 2500 window
    (O₂ 1.0-2.5, λ 1.03-1.09), so `cam_maf_persists_at_high_idle` is False and the cosurvival helper keeps
    `LEAN_MIXTURE`; classify must return `LEAN_MIXTURE`. For the timing pair (idle O₂ 3.0, λ 1.160; high HC 250,
    CO 0.2, O₂ 1.2, NOx 300, λ 1.047) CAM_MAF persists, so the helper removes `LEAN_MIXTURE`.
(d) No contradiction prevents implementation. Criterion 2 ("each NEW test fails on BASE") cannot hold for R2(b):
    BASE already removes LEAN_MIXTURE for that pair. R2 itself names only (a) as the mutant-sensitive test. Soft;
    recorded in the blocker JSON.
(e) Teach-back: delete the unconditional `LEAN_MIXTURE` removal in the Rule 8.9 branch so a persistent lean reaches
    `_resolve_lean_timing_cosurvival()`, which removes it only when CAM_TIMING_RETARDED_MAF persists. The decisive
    check is probe D6 printing `NOREPRO D6` and the new test (a) failing on BASE / with the mutant and passing after.

## Interfaces

- `apply_differentiators(candidates, reading, dna, ontology, engine_state=None, reading_high=None, fuel_trim=None) -> list[str]` (unchanged).
- `_resolve_lean_timing_cosurvival(survivors, *, lean_normalises_at_high_idle: bool, cam_maf_persists_at_high_idle: bool) -> list[str]` (unchanged; now reachable with LEAN_MIXTURE present when the lean persists).
- Approach chosen: remove the two-line `if not lean_normalises_at_high_idle:` deletion only. Rejected: a new gate
  that re-tests the lean against CAM_MAF in the Rule 8.9 block (duplicates the helper, adds code, R1 says reach the helper).
- Boundary: `reading_high is None` → `lean_normalises_at_high_idle` stays False and the timing block is skipped;
  LEAN_MIXTURE survives, the same as BASE.

## Assumptions worked past

- Suite counts 353/284 at BASE replace the task's 345/282 as the comparison base (soft, blocker JSON).
- Criterion 2 applies to R2(a) only; R2(b) is a regression guard that passes on BASE (soft, blocker JSON).
- (added after the first edit) Existing test `test_rule_engine.py::test_lean_mixture_vacuum_leak_normalises` step 3
  asserts the D6 defect (a persistent lean is not LEAN_MIXTURE). After R1 it fails. The file is not in the write
  scope. Triage: SOFT (one assertion, isolated in commit `b7784b2b`, one `git revert` drops it). I flipped the
  assertion to `==` (the behaviour R1 mandates), not weakened it. Recorded as a SCOPE finding in the blocker JSON.

## Red gate (criterion 2)

NEW tests on BASE `resolution.py`:
```
>       assert survivors == ["LEAN_MIXTURE"]
E       AssertionError: assert [] == ['LEAN_MIXTURE']
1 failed, 1 passed in 0.67s
```
R2(a) `test_d6_persistent_lean_keeps_lean_mixture` fails for the R1 reason: the unconditional deletion leaves `[]`.
R2(b) passes on BASE (guard; see Assumptions).

Mutant (unconditional deletion restored in `C:/4DApp/recheck/T-AUD-808/gaslab`, imported from that copy):
```
FAILED tests/unit/test_t_aud_673_d6_persistent_lean.py::test_d6_persistent_lean_keeps_lean_mixture
1 failed, 1 passed in 0.68s
```

## Change

`labs/gaslab/gaslab/resolution.py` Rule 8.9 branch: the two-line `if not lean_normalises_at_high_idle:` deletion is
replaced by a two-line comment. `lean_normalises_at_high_idle` is still computed and passed to
`_resolve_lean_timing_cosurvival()`, which now sees LEAN_MIXTURE with CAM_TIMING_RETARDED_MAF and removes LEAN only
when `cam_maf_persists_at_high_idle` is True (D16: the helper's persist branch is now reachable). No new number.

## VERIFICATION GATE

```
1. NOREPRO D6                                            (base: REPRO D6 idle_only=LEAN_MIXTURE with_persistent_high=UNCLASSIFIED ...)
2. 355 passed, 1 skipped, 4 deselected in 24.70s         (base 353 + 2 NEW; no failed/error)
3. 284 passed in 40.43s                                  (base 284, unchanged)
4.  M labs/comlab/comlab/core/fault_atlas_router.py      (parallel row, not this row)
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-808.md (this row's note, commit 2)
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json, T-AUD-824.md (parallel row)
   ?? labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py (parallel row)
```
Task-end gate: py_compile OK; `py -m ruff check` and `--select S`: All checks passed; pyright 1.1.410:
`0 errors, 0 warnings, 0 informations`; deployed-layout import `from wired import diagnose`: import ok.
Previous decisive failure absent: the probe no longer prints REPRO, and `with_persistent_high` is LEAN_MIXTURE.
Verdict: CLEAN (all in-scope gates passed; one soft SCOPE edit recorded).

## CODE REVIEW

- Scope: commit `4e0ac1b6` touches only `resolution.py` (Rule 8.9 branch, 2 lines) and the NEW test. Commit
  `b7784b2b` touches `test_rule_engine.py` (out of scope, soft SCOPE finding, 3 lines). No other change.
- Contracts: no new field, key, enum or function. Anti-orphan: nothing new to read.
- Provenance: no new numeric literal.
- Boundaries: no cross-lab import; the test imports gaslab only.
- Tests: no network; `apply_differentiators` and `classify` only.
- Boundary case: `reading_high is None` keeps LEAN_MIXTURE, the same as BASE (the branch did not run then either).
- Findings: none blocking.

## Time

phase | start | end | minutes | context at end
--- | --- | --- | --- | ---
implement (one session, plan NONE) | 2026-12-14T23:31:49Z | 2026-12-14T23:39:34Z | 7 | ABSENT (no context meter in this session)

Stop rule 60 min; expected 30 min.
