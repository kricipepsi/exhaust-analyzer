# T-AUD-351 progress note

BASE_RUN: 20261210_004438

## Baseline (First action, 2026-12-09T23:43:58Z)
- `git status --porcelain`: empty; branch `audit-T-AUD-351`; `BASE` = `2968665f`.
- P0: `IF-001 shrtft1 ge 5.0`.
- Preconditions: `checked`, no `MISSING`.
- Step 1 (comlab `registry tests`): `994 passed, 5 skipped in 9.56s` (P1 said 986; an earlier row added tests, per task).
- Step 2 (`apps/wired`): `200 passed in 8.50s` (= P2).
- Step 3 base counts (run `20261210_004438`): fault_family 96, fault_code 175, state 8, confidence 132,
  perception_gap 75, demotion_note_contains 5.
- Step 5: four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 113,
  CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 272`.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-351`, P0 line exact.
- (b) The NEW test fails on the base for the intended reason (shrtft1 value 5.0, not 10.0); failing line recorded below.
- (c) Independent expected value: S030 normal band is +/-8-10 %, so a healthy-car-excluding edge is +10 %;
  MF-002 shrtft1 already uses `ge 10.0` (test_t_aud_343_fix_values). Test asserts `("ge", 10.0)`.
- (d) No contradiction. IF-001's description has no `+5 %` (`grep -n '+5 %'` on the JSON: no hit), so R3's description
  edit is a no-op. The `json.dumps` round trip is NOT byte-identical (`roundtrip_identical False`), so per R3 the
  edit is by hand (one `"value": 5.0,` line).
- (e) Teach-back: change IF-001 shrtft1 from `ge 5.0` to `ge 10.0` (and wiki CW0103 `> +5 %` to `> +10 %`), pinned by the
  new `test_t_aud_351_fix_values`. Decisive checks: that test red on base and green after, and the re-keyed
  register gives four `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- R1's `json.dumps` instruction is overridden by R3 (round trip not byte-identical); hand edit used.
- No rows are deleted, so the test has no "row gone" assertion.
- crosscheck CK0410 `wiki_value` also set to `> +10`: R3 moved CW0103, so the old `> +5` would be stale; verdict stays MATCH.
- Note texts use ASCII `>=` and `+/-`, as the T-AUD-343 notes do; the `claims_comlab.csv` value keeps the file's `≥`.
- Note and RESULT committed as a third commit so step 7 prints nothing (T-AUD-340..350 notes are tracked).

## Red gate (NEW test on base, before the JSON edit)
`cd labs/comlab && $PY -m pytest -p no:cacheprovider -q registry/tests/test_ignition_fault_rules.py -k t_aud_351`:
`E  AssertionError: IF-001 shrtft1: {'pid': 'shrtft1', 'operator': 'ge', 'value': 5.0, ...}` /
`assert ('ge', 5.0) == ('ge', 10.0)`. Intended reason.

## Work
- Commit 1 `fcdd6e46`: `ignition_fault.json` line 20 `5.0` -> `10.0` (hand edit), NEW test, wiki line 153 `> +5 %` -> `> +10 %`.
- R6 dry runs: comlab-code `CHANGED K2831 ...ignition_fault.json:20->20 "value": 10.0,` (base line 20 = `"value": 5.0,`);
  comlab-wiki `CHANGED C0173 wiki/02_lab_input_contract.md:153->153` (base line 153 = the `> +5 %` line). gone 0 in both.
  Pairing correct. Applied with `--apply --drop-gone`.
- CSV edits (Python `csv`, `lineterminator="\n"`, all four files LF): claims CK0410 `≥ 10.0`; crosscheck CK0410
  code_value `≥ 10.0`, wiki_value `> +10`, note appended; comlab_wiki_claims CW0103 `> +10`; RULINGS CK0410 CONFIRMED.
  `git diff` showed exactly one changed line per file.
- `facts.py build`: FACTS.csv one line changed; FACT_MEMBERS.csv and retired.csv unchanged.
- Commit 2 `a0a4909d`.

## VERIFICATION GATE
- step 1: `995 passed, 5 skipped` (base 994 + NEW test), no failed. case_library.html restored.
- step 2: `200 passed`, no failed.
- step 3: fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75, demotion_note_contains 5
  (identical to base).
- step 4: no moved case; `compared 314`.
- step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- step 6: `OK facts: ... CONFIRMED 114, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 271`.
- step 7: only this note before commit 3; empty after commit 3.
- report-only `apps/ui`: `138 passed` (= baseline).
Verdict: CLEAN.

## CODE REVIEW
- Scope: every changed line traces to R1, R3, R4, R6. No adjacent edits. Out-of-scope files untouched.
- Test: `py -m ruff check` all passed; `ruff --select S` only S101 (assert in tests; 24 on base, +2 from the new
  test, same as sibling tests); pyright `0 errors, 0 warnings`.
- Provenance: the test carries `# CK0410`, the docstring cites S030; follows `test_t_aud_343_fix_values`.
- No new field, key or function outside tests (anti-orphan n/a).
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-09T23:43:58Z | 2026-12-09T23:48:42Z | 4.7 | ABSENT |
