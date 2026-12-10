# T-AUD-361 progress note

BASE_RUN: 20261210_014334

## Baseline (First action, 2026-12-10T00:42:53Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-361`. BASE `4e5e379b`.
- P0: `MF-004 hc lt 50.0` (matches).
- Preconditions: `checked`, no MISSING.
- Step 1: `1000 passed, 5 skipped in 10.25s` (= P1). Step 2: `200 passed in 8.56s` (= P2).
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`; gaslab 188/191; rest 406/447; vinlab 122/122.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`
- v7 base run `20261210_014334`: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75,
  demotion_note_contains 5.
- `json.dumps(d, indent=2, ensure_ascii=True)` reproduces `misfire.json` byte for byte: `True`.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-361`, P0 line `MF-004 hc lt 50.0`, P1/P2 counts equal.
- (b) Test fails for intended reason: see `## Red gate` below (recorded before the rule edit).
- (c) Independent expected value: S023 healthy warm-idle HC is 0-35 ppm. MF-004 (ghost misfire, pristine chemistry)
  must accept only healthy HC, so the edge is the band's upper end inclusive: `le 35.0`. This is the same edge as
  CF-002 CK0352 (`≤ 35.0`, T-AUD-346). It equals the test's expected `("le", 35.0)`.
- (d) No contradiction. R3 is a no-op: MF-004's description has no `< 50` ppm text (it says "pristine combustion
  chemistry").
- (e) Teach-back: change MF-004's hc row in `misfire.json` from `lt 50.0` to `le 35.0` and pin it with
  `test_t_aud_361_fix_values`, then re-key the register (CK0524 value, crosscheck note, and the CK0352 RULINGS note)
  and rebuild facts. The decisive checks are the new test red then green, four `CLAIMS OK` lines and `OK facts`.

## Assumptions worked past
- R3: no description edit, because the MF-004 description states no HC number.

## Red gate
On the base rule file, `test_t_aud_361_fix_values` fails with
`AssertionError: MF-004 hc: {... 'operator': 'lt', 'value': 50.0 ...}` / `assert ('lt', 50.0) == ('le', 35.0)`.
The reason is the intended one: the old edge is still present.

## Register (R6)
- Dry run `resync_register.py --register comlab-code --base 4e5e379b`: `CHANGED K3213 misfire.json:228->228 "value": 35.0,`;
  `moved 0 changed 1 gone 0 claims re-keyed 1`. Check: `git show 4e5e379b:labs/comlab/registry/rules/misfire.json | sed -n '228p'`
  = `"value": 50.0,`, the line I edited. No GONE line. Applied with `--apply --drop-gone` (same counts).
- CK0524: `claims_comlab.csv` value `< 50.0` -> `≤ 35.0`; `crosscheck_comlab.csv` code_value `≤ 35.0`, note appended
  `T-AUD-361: now <= 35.0 (S023 healthy warm-idle HC 0-35 ppm; = wiki W0402 and CF-002 (T-AUD-346)).`
- RULINGS.csv CK0352 (fact F0134): status CONFIRMED kept, row `T-AUD-346` -> `T-AUD-361`, note appended. No CK0524 row.
- `facts/facts.py build`: only F0134's ruling cell changed in FACTS.csv; FACT_MEMBERS.csv and retired.csv unchanged.
  Status counts are the same as base: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266.
- The CSVs were edited with `csv` (LF line ending). Before the edit, a plain round-trip was byte-identical for all three.

## VERIFICATION GATE
- Step 1: `1001 passed, 5 skipped in 9.59s` (base 1000 + NEW test; no failed). case_library.html restored.
- Step 2: `200 passed in 8.42s` (= P2; no failed).
- Step 3: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5
  (same as base run 20261210_014334). After-run folder: 20261210_014655.
- Step 4: no moved case; `compared 314`.
- Step 5: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2087 facts, 3803 claims; ... CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- Step 7: before the note commit, only this note was untracked. After commit 3, empty (see RESULT).
- Report-only apps/ui: `138 passed in 10.90s` (= baseline 138).
- Test file: py_compile OK; `ruff check` "All checks passed!"; `ruff --select S`: only S101 (pytest `assert`), the
  existing pattern of the whole file; pyright `0 errors, 0 warnings, 0 informations`.
Verdict: CLEAN.

## CODE REVIEW
- Scope: misfire.json diff is the two lines of MF-004 hc (operator, value). Test: one new function, the pattern of
  `test_t_aud_343_fix_values`. Register: 5 one-line changes. No other file touched.
- Provenance: the value is S023 (0-35 ppm), = W0402 and CF-002; the row keeps `wiki_ref GAS_VOCABULARY §2`.
- Anti-orphan: no new field or function outside the test. Boundaries and contracts: untouched.
Verdict: CLEAN, no finding.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-10T00:42:53Z | 2026-12-10T00:47:42Z | 4.8 | ABSENT (no context meter in this session) |
