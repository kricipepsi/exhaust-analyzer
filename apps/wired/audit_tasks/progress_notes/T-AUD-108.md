# T-AUD-108 progress note

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-108`; `git status --porcelain` empty;
  `rehearsal.patch` present; preconditions print `checked` with no `MISSING`. HEAD `e4c62b5`; base `fix/T-AUD-107` = `9c3a72e`.
  Both target files are LF (`grep -c $'\r'` = 0), which matches the `\n` anchors of `add_dtc_exclusion.py`.
- (b) Red run: see `## Red gate` below (expected P1: `7 failed, 5 passed`).
- (c) Independent derivation: SF-001/SF-002 score 0.85 + 0.10 (DEFINITIVE o2 row) = 0.95 > 0.90 stuck-rule ceiling, so
  with no DTC exclusion the biased rules win at 0.15 V / 0.90 V. A GATING `none_present` P0131/P0132 row stops them firing
  when the code is present, so SF-009 (P0131, 0.15 V) and SF-003 (P0132, 0.90 V) win. Registry count: 515 + 12 new tests
  = 527 passed, 5 skipped; matches P2. Corpus: only CASE-010 carries a P013x code near the biased band and it is P0134,
  not in the list, so 224 stays 224 (matches P2).
- (d) No contradiction: R3 names three files, all in `### Files to touch ###`; R2 is implemented by the shim hunks.
- (e) Teach-back: apply Cowork's JSON script, shim hunks and test file verbatim so an O2 circuit DTC excludes the
  lazy/biased rules and a `none_present` row alone fires no rule. Decisive check: the new test passes (registry
  527 passed, 5 skipped), the corpus is `changed 0 of 314`, and step 4's diff against `rehearsal.patch` prints nothing.

## Assumptions worked past

- Step 3 overwrites the existing `C:/4DApp/recheck/T-AUD-108/after.json` (rehearsal output); the task names it RUNTIME.
- Criterion 3 asks for an empty `git status --porcelain` after the R3 commit, but this note and the RESULT are
  Deliverables inside the clone. Following the T-AUD-105 precedent (`05ddec2 docs(T-AUD-105): progress note and
  RESULT`), I commit them in a second `docs(T-AUD-108)` commit on the same branch; the R3 commit holds exactly the three
  R3 files. Porcelain is empty after the docs commit.

## Red gate

`cd labs/comlab && $PY -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_108_o2_dtc_ranking.py` on the base
(test copied in, no code edit): `7 failed, 5 passed` = P1. Failures are the intended ones: winner `SF-002` not `SF-009`
(P0131, 0.15 V, x2 chemistry), `SF-001` not `SF-003` (P0132, 0.90 V, x2), `MW-006` not `__NONE__` (empty payload),
and SF-001/SF-002 `dtc_evidence` rows `[]` (x2).

## Edits

- `add_dtc_exclusion.py labs/comlab/registry/rules/sensor_fault.json` printed `ok`.
- `git apply --include=labs/comlab/registry/integration_shim.py rehearsal.patch`: clean.
- Test copied unchanged (`cmp` exit 0).
- Inner loop: `py_compile` OK; `ruff check` and `ruff check --select S`: `All checks passed!`; pyright 1.1.410:
  `0 errors, 0 warnings, 0 informations` (base also 0).

## VERIFICATION GATE

| step | expected (P2) | printed |
|---|---|---|
| 1 registry | `527 passed, 5 skipped` | `527 passed, 5 skipped in 2.17s` |
| 1 comlab | `614 passed` | `614 passed in 10.85s` |
| 2 wired | `193 passed` | `193 passed in 8.20s` |
| 2 ui | `79 passed` | `79 passed in 5.15s` |
| 2 obdlab | `416 passed, 2 skipped` | `416 passed, 2 skipped in 1.03s` |
| 3 corpus | `changed 0 of 314` / `224 of 314 (before 224)` / `gained 0 lost 0` | same three lines |
| 4 diff vs rehearsal.patch | no output | no output (grep exit 1); the full `diff` is also empty (exit 0) |

Previous decisive failure absent: the 7 red tests pass (registry 515 → 527 passed), MW-006 no longer wins on an
empty payload. `case_library.html` restored after step 1.

## CODE REVIEW

- Diff `fix/T-AUD-107..HEAD -- labs` (excluding the new test) is byte-identical to `rehearsal.patch`; the test file is
  byte-identical to Cowork's copy. JSON edited in place (LF, layout kept, R4).
- R2 consistency: `_score_rule_raw` and `_prune_attribution` both exclude `none_present` rows from predicate (b); a
  satisfied `none_present` row still gates (`_gating_passes` untouched) and still scores its tier bonus.
- Population effect: five rules use `none_present` (CT-008, MW-006, MW-007, MF-005, NF-001) plus SF-001/SF-002 now;
  corpus 314 cases unchanged (step 3), so no verdict moved.
- No finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-06T13:17:10Z | 2026-12-06T13:19:44Z | 3 | ABSENT |
