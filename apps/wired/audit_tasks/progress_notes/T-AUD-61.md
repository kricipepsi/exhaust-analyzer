# T-AUD-61 progress note

## Readiness
- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-61`, `git status --porcelain` empty, `rehearsal` printed; preconditions printed `checked`, no `MISSING`. HEAD `2d67360`; `git log fix/T-AUD-60..HEAD` = 2 spec commits (2d67360, c102c2b), no code.
- (b) Base fails for the intended reason: the router yields SF-001 `('ge', 0.55, 'DEFINITIVE')`, SF-002 `('le', 0.35, 'DEFINITIVE')`, SF-003 `('ge', 0.8, 'GATING')` (python one-liner over `RegistryV2Router().rules` from `labs/comlab`), so the three parametrised cases miss their row; the three text files hold `0.85 V` 0 times and `> 0.7 V`/`> 0.80 V` 4 times (`grep -c`, `grep -o`), so the text test fails. Expected 4 failed (P1); confirmed by running the copied test before the production edits.
- (c) Independent expected value: after R2, `0.85 V` occurs 2 (global_fault_registry) + 1 (kg) + 1 (SF-003 description) = 4 >= 4, and no `> 0.7 V`/`> 0.80 V` remain; the SF-003 `le 0.2` row is untouched, so `("gt", 0.85, "GATING") in rows` holds. Wired goes 189 + 4 new = 193; registry and comlab counts unchanged (P2).
- (d) No contradiction: R2 lists five files (criterion 3 says six; see Assumptions), all in `### Files to touch ###`; all four files are LF (`file`), so in-place edits keep line ends (R3).
- (e) Teach-back: change the three COMLab O2 voltage gates to SF-001 `gt 0.6`, SF-002 `lt 0.4`, SF-003 `gt 0.85` and make every stuck-rich text say 0.85 V, exactly as `rehearsal.patch`. The decisive checks are the new test going 4 failed → 4 passed with the suites at P2, the corpus `changed 0 of 314`, and step 4 printing nothing.

## Assumptions worked past
- `C:/4DApp/recheck/T-AUD-61/after.json` already exists (Cowork's rehearsal output); step 3 overwrites it, as `### Files to touch ###` authorises (RUNTIME).
- Success criterion 3 says "the six files of R2"; R2 lists five files (`sensor_fault.json` rules, `global_fault_registry.json`, `kg/sensor_fault.json`, `test_t_coma_15_o2_bias_direction.py`, `test_t_aud_61_o2_voltage_thresholds.py`). I read it as "the R2 files": one commit (`34f5515`) holds all five. The note and RESULT go in a second commit so that `git status --porcelain` is empty at the end, following the T-AUD-60 precedent (`f98a145` committed its note and result). This is a count mismatch with a clear intent, not a stop. No blocker JSON is written.
- I made the R2 edits with `git apply C:/4DApp/recheck/T-AUD-61/rehearsal.patch` (in-place hunks; JSON not re-serialised; files stay LF per `file`), and the test file with `cp` (`cmp` identical).

## Red → green
- Base (test copied, before the production edits): `4 failed in 0.45s` (SF-001, SF-002, SF-003 rows, stuck-rich text).
- After: `4 passed in 0.34s`.

## VERIFICATION GATE
Run from `C:/4DApp/repo`, Git Bash, `PYTHONDONTWRITEBYTECODE=1`, `$PY` = venv.
- step 1: `510 passed, 5 skipped in 2.32s`; `614 passed in 11.63s`; `case_library.html` restored (status clean of it). Expected P2: MET.
- step 2: `193 passed in 8.26s`; `4 passed in 0.34s`. Expected P2: MET. Previous decisive failure (`4 failed`) is absent.
- step 3: `changed 0 of 314`; `family accuracy 224 of 314 (before 224)`; `gained 0 lost 0`; exit 0. Expected P2: MET.
- step 4 (after commit `34f5515`): no output (grep exit 1); a full `diff` of the tracked diff against `rehearsal.patch` also exits 0 (byte-identical).
- ruff: `py -m ruff check` on both test files: `All checks passed!`.

## CODE REVIEW
- Diff: 5 files, the exact hunks of `rehearsal.patch` plus the new test file identical to Cowork's copy. No other value moved: the SF-003 `le 0.2` stuck-lean row and every `base_weight 0.55` are untouched (they appear in no hunk).
- Operators `gt`/`lt` are used by the existing registry (the router loaded them; 510 registry tests pass), so no new operator path.
- Line ends and layout: unchanged (`file` reports the same types; the diff is value-only lines).
- Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-06T08:56:25Z | 2026-12-06T08:58:41Z | 2 (136 s, `date -d` arithmetic) | ABSENT (no context meter in session) |
