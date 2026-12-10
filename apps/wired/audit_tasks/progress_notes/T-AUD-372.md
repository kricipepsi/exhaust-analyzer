# T-AUD-372 progress note

BASE_RUN: 20261210_094612

BASE: 36fae6a9 (branch `audit-T-AUD-372`)

## Baseline (First action, 2026-12-10)

- `git status --porcelain`: empty. Branch `audit-T-AUD-372`. `git rev-parse --short HEAD`: `36fae6a9`.
- `sed -n '93,102p' … | grep -E '^ +o2:'`: `      o2:  { min: 0.0, max: 0.35 }   # vocab: GAS_VOCABULARY §10.4 normal_post_cat` (P0, file line 100).
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (gaslab): `283 passed, 2 skipped, 4 deselected in 12.69s` (= P1).
- Step 2 (comlab registry tests): `1002 passed, 5 skipped in 10.85s` (= P2); `case_library.html` restored.
- Step 3 (apps/wired): `200 passed in 9.53s` (= P3).
- Step 6: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 7: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- v7 corpus base run `20261210_094612`, exit 0. Per-dimension failure counts: fault_family 94, fault_code 175,
  state 10, confidence 131, perception_gap 75, demotion_note_contains 5.

## Readiness challenge

(a) Starting state matches: clean tree, branch `audit-T-AUD-372`, BASE `36fae6a9`, P0 line at ontology line 100; P1-P3 reproduced exactly.
(b) The NEW test asserts `signature["o2"] == {"min": 0.0, "max": 0.5}`; on the base it must fail on that assert with `max 0.35 != 0.5` (recorded below after the run).
(c) Independent value: S023.md:47 reads "O2 | <.5% Balanced with <.5 CO" -> upper bound 0.5; S040.md:73 has a measured healthy row O2 0.48 at λ 1.023, which 0.35 rejects and 0.5 admits. Expected `max: 0.5`, `min: 0.0` unchanged; claim W1479 value `0.0 – 0.5`.
(d) No contradiction: Files to touch covers the ontology, the test, the four register CSVs, the note and the RESULT; R1-R6 fix every value.
(e) Teach-back: change only the NORMAL_OPERATION O2 max from 0.35 to 0.5 (comment kept, `; T-AUD-372` appended) and pin it with `test_t_aud_372_normal_o2_band`, then re-key the gaslab wiki register and rebuild facts. Decisive checks: the new test is red on base and green after, steps 1-3 green, step 5 shows only `era2_017` (fault_family FAIL->PASS, confidence PASS->FAIL), steps 6-7 OK.

## Assumptions worked past

- The `v7/runs/` folder is untracked and ignored (`git status --porcelain` stayed empty after the base run), so the run folders are not part of the write scope.

## Red gate (R3)

On BASE, with only the test added: `pytest -q tests/unit/test_ontology.py -k t_aud_372` -> `1 failed, 12 deselected`;
failing line `assert signature["o2"] == {"min": 0.0, "max": 0.5}`, `{'max': 0.35} != {'max': 0.5}`. Intended reason.

## Implementation

- Commit 1 `720e95a7`: ontology line 100 `o2:  { min: 0.0, max: 0.5 }    # vocab: GAS_VOCABULARY §10.4 normal_post_cat; T-AUD-372`
  (comment kept, one alignment space added so the `#` column holds); NEW `test_t_aud_372_normal_o2_band`.
- R5 dry run (`resync_register.py --register wiki --base 36fae6a9`): one line,
  `CHANGED C1257 gaslab/data/gas_lab_ontology.yaml:100->100 …; T-AUD-372`; summary `moved 0 changed 1 gone 0 claims re-keyed 1`.
  No GONE line, so R6 does not fire. `--apply` changed `candidates.csv` (C1257 hash and text, one line).
- W1479 `value` `0.0 – 0.35` -> `0.0 – 0.5` in `claims.csv` with Python `csv`, LF kept (one-line diff).
- `facts/facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`; both files byte-identical to HEAD (no git diff).
  W1479 stays in F0275 (status CONFIRMED). Status counts unchanged: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266.
- Commit 2 `188f2a3a`: `candidates.csv`, `claims.csv`.

## VERIFICATION GATE

| step | expected | observed |
|---|---|---|
| 1 | P1 + NEW test, no failed | `284 passed, 2 skipped, 4 deselected` (base 283 + 1) |
| 2 | P2 | `1002 passed, 5 skipped`; `case_library.html` restored |
| 3 | P3 | `200 passed` |
| 4 | counts block | fault_family 93 (base 94), fault_code 175 (175), state 10 (10), confidence 132 (131), perception_gap 75 (75), demotion_note_contains 5 (5); run `20261210_094958` |
| 5 | P5 line, then `compared` | `era2_017 exhaust_leak -> lean_condition FAIL -> FAIL` fault_family FAIL->PASS, confidence PASS->FAIL, others unchanged; `compared 314` |
| 6 | four CLAIMS OK | comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122 |
| 7 | OK facts | `OK facts: 2087 facts, 3803 claims; … CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266` |
| 8 | nothing | before commit 3: only `?? …/progress_notes/T-AUD-372.md` (and the RESULT); re-run after commit 3, see RESULT |

Absence of the previous decisive failure: the NEW test, red on BASE, is green; `era2_017` no longer gets `exhaust_leak`.
`git diff 36fae6a9 -- labs/gaslab/gaslab` shows only the R1 line (the `-`/`+` pair of line 100).

## CODE REVIEW

- Scope: every changed line traces to R1, R3 or R5. No edit to `rule_engine.py`, other boxes or other NORMAL keys (R2).
- Provenance: the new assert cites `S023 line 47`; the ontology comment keeps its vocab citation and adds the row id.
- Gates on the touched `.py` file: `py_compile` OK; `ruff check` `All checks passed!`; `pyright` `0 errors, 0 warnings`.
  `ruff --select S`: 30 S101 hits, base 29 (`git show 36fae6a9:…` copy under `C:/4DApp/recheck/`); the one new hit is
  the NEW test's `assert`, the file's own pytest pattern. Not a finding.
- Anti-orphan: no new name in production code; the test is collected by step 1 (+1 passed).
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish | 2026-12-10T08:45:20Z | 2026-12-10T08:50:30Z | 5 | ABSENT (no context meter in this session) |
