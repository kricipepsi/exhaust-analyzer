# T-AUD-633 progress note: wiki gas-vector calc check

Task: `apps/wired/audit_tasks/T-AUD-633_wikiaudit_calc_plausibility_633(3).md` (plan: REQUIRED). Pass 1 = plan stop.
No file in the clone was edited. Throwaway prototypes are in `C:/4DApp/recheck/t633/` (outside the clone).

## Baseline (First action, 2026-12-13T16:01:58Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE = 31677810`.
- P1: `{'claims.csv': 69, 'comlab_docs_claims.csv': 5, 'comlab_wiki_claims.csv': 5, 'dtclab_wiki_claims.csv': 2,
  'gaslab_docs_claims.csv': 26, 'obdlab_docs_claims.csv': 2, 'obdlab_wiki_claims.csv': 1} 110`. Matches.
- P2: `1.0 1.44 14.37 12.95`. Matches. `CALC_T-AUD-624.py` imports by path with no edit (R8 not triggered).
- Preconditions: `checked`, no `MISSING`, no `EXISTS calc`.
- At the plan stop (16:05Z) `git status` showed 7 modified files of a parallel row, none in my scope and none a
  register: `codeaudit/crosscheck_gaslab.csv`, `case_library.html`, `gas_lab_ontology.yaml`, `resolution.py`,
  `rule_engine.py`, `test_rule_engine.py`, `06a_fault_atlas_oil_mechanical.md`. Left alone. If the parallel row
  regenerates `claims.csv` from the changed ontology/wiki before redispatch, P1 must be re-run.

## Readiness challenge

- (a) Starting state matches the task: clean tree, named branch, P1 = 110 and P2 exact (commands above).
- (b) The tests do not exist yet. The plan writes them first against an empty `calc_check.py` and expects
  ImportError/AttributeError on every test (R6). Not yet run: plan stop.
- (c) Independent decisive values (corner `brett` via the by-path import, `recheck/t633`):
  worn-seal C1 computed 0.961..1.013 vs stated 0.96..1.04 (±0.03) → PASS. C2 on CO 2 + CO2 15: lo sum
  1.9 + 14.9 = 16.8 > 16.0 → FLAG. C4 at lambda 0.95/0.97: burn CO 1.812/1.079 → band 0.054..2.718, CO 0.8..1.2
  overlaps → PASS. C3 lambda 1.05..1.10 with O2 hi 0.2 < 0.3 → FLAG. **Coolant box: C1 does not flag** (see
  finding F1).
- (d) One spec defect, SOFT (F1 below, in `T-AUD-633.blocker.json`): R6 names a "C1 FLAG" test that the corner
  method cannot give, and no C2-C4 check catches the vector. R6 itself says to hand back SOFT in this case. No other
  contradiction.
- (e) Teach-back: `calc_check.py` groups the gas claims of the registers into vectors, parses each value into an
  interval, runs checks C1-C4 with overlap semantics and writes `calc_check.csv` (one row per vector, PASS/FLAG/
  NOT_CALCULABLE). The decisive checks are the R6 pytest file and `run`/`check` printing the same
  `CALC OK vectors N ...` line.

## Finding F1 (SOFT): the coolant box is not caught

Corners of CO [0, 0.5], CO2 [0, 12], O2 [0, 22], HC [300, 20000]:
- 8 of 16 corners have CO2 = 0, where `brett` raises `ZeroDivisionError` (`CO/CO2`).
- The other 8 give 0.500..2.216. That overlaps the stated 1.0..2.5 widened to 0.97..2.53, so C1 = PASS. (A CO2 floor
  makes it wider: 0.1 → 0.008..53.9.) As CO2 → 0+ with O2 > 0, `brett` → ∞, so the true range is unbounded and C1
  can never flag this box.
- C2: lo sum 0 + 0 = 0 → PASS. C3: lambda_lo 1.0 is not > 1.02 and lambda_hi 2.5 is not < 0.98 → does not run.
  C4: lambda not below 1 → does not run.
- Verdict: PASS (C2 ran). No check catches it. The box is wrong only because its ranges are so wide that they say
  nothing; interval overlap cannot falsify a vacuous claim.

Chosen interpretation: the test asserts what the code gives and is named for it (`test_c1_coolant_box_not_caught`):
C1 = `-` under the plan's undefined-corner rule (below), C2 PASS, C3 `-`, C4 `-`, verdict PASS. Cowork can add a
check later (for example "lambda_hi > 1.5 needs O2_lo ≥ burn(lambda_hi).O2 − tol", which uses the lo end of O2);
the plan does not invent it (autonomy rule: no silent fourth approach).

## Assumptions worked past

1. **CO2 lo ≤ 0 (brett undefined).** Chosen: C1 does not run (`-`), and `reason` says `C1: CO2 lo 0, brett
   unbounded`. Rejected: skip the undefined corners and report PASS (0.50..2.22). That PASS looks informative but the
   true range is unbounded. Rejected: a CO2 floor (an arbitrary number that moves the range by orders of magnitude).
2. **Multi-gas quantities are not gas values.** 103 non-NON_DOMAIN claims name 2 or more gases (`CO+CO2+O2` triangle
   sums, `CO/HC breakthrough lambda`, `NOx O2-equivalence weight in lambda5gas`, mole ratios). Chosen: skip them.
   Rejected: assign the first match (would read a CO+CO2 sum of 14–16 as CO2 or a weight 0.5 as lambda).
3. **Unit filter.** O2-*sensor* claims share the word O2 (units V 73, count 19, Hz 11, ms 8, Ω 4, …). Chosen:
   accept CO/CO2/O2 only with unit `% vol` or `%`, HC and NOx only with `ppm`, lambda only with `-` or empty. Other
   units are skipped (not a gas concentration). Rejected: no filter (0.45 V would become O2 0.45 % vol).
4. **Two claims of one gas in one vector** (4 vectors, all ontology, e.g. COOLANT_LEAK_INTERNAL with 3 CO2 claims):
   take the hull [min lo, max hi] and list every claim id. Rejected: intersection (can be empty → false FLAG).
5. **Parser forms.** R3 forms only, plus the ASCII `>=`/`<=`, `≈`/`~` in front of a range (`≈ 0.76–0.85` → the
   range), and a thin-space/space thousands group (`20 000`). Every other text (`→ 1.0`, `low`, `≫ 1`, `below 14`,
   `[14, 16]`) makes the vector NOT_CALCULABLE with claim id and text. Measured on the prototype: 7 of 203 vectors.
   Rejected: a wider synonym list (`below`, `up to`, `near`, `[a, b]`): it is scope growth; Cowork can add it.
6. **Clamp at 0.** A gas interval never goes below 0 (`≈ 0` for CO → [0, 0.1]; `~0` O2 → [0, 0.1]).
7. **`> x` span** is chosen by gas: 1.0 for CO/CO2/O2, 500 for HC, 0.5 for lambda (R3). So `> 2` for CO → [2, 4].
8. **NOx** is parsed and shown, and does not count toward the "2 or more gases" rule (it is not checked).
9. **Lambda Δλ / % units** (`- (Δλ)` 12, `%` 3) are excluded by assumption 3: they are deviations, not lambda.

## Plan

### Approach

One file `calc/calc_check.py`, pure core + thin `main`:

```
load_calc() -> module                         # importlib.util.spec_from_file_location on CALC_T-AUD-624.py
gas_of(quantity: str, unit: str) -> str | None   # 'co','co2','o2','hc','lambda','nox' or None (skip)
parse_value(text: str, gas: str) -> tuple[float, float]   # raises ValueError on an unparsed text
group(rows: list[dict]) -> list[Vector]        # rows carry 'register'; R2 key; vector_id V0001.. in register, line order
check(vec: Vector, calc) -> dict               # c1..c4, computed_lambda, verdict, reason
build(registers: dict[str, list[dict]]) -> list[dict]   # report rows, R5 column order
main(argv) -> int                              # run | check ; 0 OK, 1 FAIL, 2 usage
```

`Vector` is a small dataclass: register, file, line (for an ontology vector: the lowest line), condition,
claim_ids, gases `{gas: (lo, hi)}`, parse_errors list.
- C1: needs co2, o2, lambda; co default [0, 0.1], hc default [0, 300]. 16 corners; CO2 lo ≤ 0 → `-` (assumption 1).
- C2: needs co and co2; FLAG when co_lo + co2_lo > 16.0.
- C3, C4 as R4. C4 uses `burn(lambda_lo)`, `burn(lambda_hi)` CO; band [0.05·min, 1.5·max].
- Verdict and reason exactly as R4/R5; reason format `C1: computed a..b vs stated c..d (±0.03)`, numbers to 3 d.p.
- Cells: `lo..hi` with `:g`-style trimmed numbers (fixed 3 d.p. formatting, then the same function in `check`, so
  `run` and `check` agree byte for byte). UTF-8, `newline='\n'`, rows sorted by `vector_id`.
- `check` rebuilds in memory and compares the row list with the CSV read back; on mismatch it prints
  `CALC FAIL first diff <vector_id>` and exits 1.
- Paths are resolved from `Path(__file__)` (`../claims.csv`, `../local_ruling/CALC_T-AUD-624.py`, repo root four
  levels up for `apps/wired/audit_tasks/labaudit/*_claims.csv`), so `-I` from the calc dir works. Register name in
  the CSV is its repo-relative path with `/`.

### Tests first (R6), `calc/test_calc_check.py`

Imports the module by path (the dir is not a package). Tests: the six parser cases (`300–500` HC → (300, 500);
`< 0.5` CO → (0, 0.5); `> 2` CO → (2, 4); `≈ 0` CO → (0, 0.1); `0.95–0.97` lambda; `1.0 – 2.5` lambda), C1 PASS
seal (computed 0.961..1.013), coolant box as in F1, C2 FLAG, C3 FLAG, C4 PASS, plus one `parse_value` ValueError
case and one `group` case (2-gas vector, ontology key). Red run: with `calc_check.py` holding only a docstring, every
test must fail on ImportError/AttributeError; I record the output.

### Rules and gates this plan adds

| rule | checked on | will run over | false pass | false fail |
|---|---|---|---|---|
| multi-gas skip (asm 2) | 103 claims, all 9 sampled kinds read | every non-NON_DOMAIN claim of the P1 registers (`calc_check.py run`) | a real reading written as `CO/HC 0.5/300` is lost (none seen) | none: it only removes claims |
| unit filter (asm 3) | unit histogram over 1651 gas rows (`recheck/t633/proto.py 1`) | same | an O2 reading with a missing or odd unit is dropped | an O2 sensor value with unit `%` would pass as gas (not seen) |
| CO2-lo-0 → C1 `-` (asm 1) | coolant box | every C1-eligible vector | a vector with CO2 lo 0 is never C1-flagged | none |
| strict parser (asm 5) | 203 prototype vectors: 7 NOT_CALCULABLE | same | none | a valid claim in a free-text form becomes NOT_CALCULABLE (reason names it) |

Steps that change later inputs: `run` writes `calc_check.csv`; `check` reads it. Nothing else is written.
Population effect, measured: with the filters, 203 vectors; 69 of the 110 P1 groups fall inside a vector. The other
41: 36 are one multi-gas claim alone (a sum or ratio, not a vector), 5 have two claims that are both filtered.
Criterion 2 (N ≥ 110) still holds (203). I flag this so Cowork can rule on it.

### Commands and paths written

1. Write `test_calc_check.py`, an empty `calc_check.py`; red run (Verification step 1). Writes nothing else.
2. Write `calc_check.py`; inner loop: `py_compile`, `py -m ruff check`, `--select S`, pyright on both files.
3. Verification 1-4. Step 2 writes `calc/calc_check.csv`.
4. Commits on `audit-T-AUD-fixes-20261211`: (1) the two .py files, (2) the CSV, (3) note + RESULT. No push.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-13T16:01:58Z | 2026-12-13T16:05:17Z | 3 | ABSENT |

---

# Pass 2: implementation (plan APPROVED, correction 1 C1-C9)

## Baseline (redispatch, 2026-12-13T16:10:44Z)

- `git status --porcelain`: ` M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (parallel row, not mine,
  left alone), plus my own note and blocker JSON (untracked). Branch `audit-T-AUD-fixes-20261211`.
  HEAD `b80f9909` (Cowork's commits 27397da7, b80f9909 for the plan approval since 31677810). `BASE = b80f9909`.
- P1: `{'claims.csv': 69, 'comlab_docs_claims.csv': 5, 'comlab_wiki_claims.csv': 5, 'dtclab_wiki_claims.csv': 2,
  'gaslab_docs_claims.csv': 26, 'obdlab_docs_claims.csv': 2, 'obdlab_wiki_claims.csv': 1} 110`. Matches.
- P2: `1.0 1.44 14.37 12.95`. Matches. R8 not triggered. Preconditions: `checked`, no MISSING, no EXISTS.
- The correction file has no `### Plan-time digest ###` table: no digest to recompute.

## Readiness challenge (pass 2)

- (a) Starting state matches: P1 110, P2 exact, branch right, `calc/` absent; the one modified file is a parallel
  row's (allowed by Verification step 4).
- (b) The tests import the names at module level (C7); on an empty `calc_check.py` the run must fail on ImportError.
  Run next, output recorded below.
- (c) Independent values (corner `brett` with the C4 CO2 raise, by-path import): seal 0.961..1.013 vs 0.96..1.04 →
  C1 PASS. Coolant box 0.008..53.898 vs 0.97..2.53 → C1 PASS, reason carries `CO2 lo raised to 0.1 for C1`; C2 PASS
  (lo sum 0), C3 `-`, C4 `-`, verdict PASS. C2: 1.9 + 14.9 = 16.8 > 16 → FLAG. C3: lambda lo 1.05 > 1.02 with O2 hi
  0.2 < 0.3 → FLAG. C4: burn CO 1.812 / 1.079 → band 0.054..2.718, CO 0.8..1.2 overlaps → PASS.
- (d) No contradiction left: F1 is closed by C4 (the coolant test asserts C1 PASS with the raise).
- (e) Teach-back: `calc_check.py` groups the gas claims of the registers into vectors, parses each value into an
  interval and runs C1-C4 with overlap semantics, writing `calc_check.csv` with one PASS/FLAG/NOT_CALCULABLE row per
  vector. The decisive checks are the R6 pytest file and `run`/`check` printing the same `CALC OK vectors N ...` line.

## Assumptions worked past (pass 2)

- Plan assumption 1 (C1 `-` on CO2 lo 0) is withdrawn by C4; plan assumption 8 (NOx does not count) is withdrawn by
  C2. The other plan assumptions stand.
- NOx is parsed with the HC rules (`≈ x` → ±10 %, `> x` span 500 ppm): R3 names no NOx tolerance and NOx is not
  checked, so the choice only sets the displayed cell.
- C4 runs when lambda_hi < 1 (the whole stated range is rich). A range that reaches 1.0 does not run C4.
- An unparsed value makes the vector NOT_CALCULABLE with every check `-`; the gas cells show the hull of the values
  that did parse.

## Red run (C7)

Command: Verification step 1 on `calc_check.py` with only a docstring. Output:
`E   ImportError: cannot import name 'build' from 'calc_check'` … `1 error in 0.42s` (collection error: every test
fails on ImportError, none on AttributeError). After the code: `14 passed in 0.29s`.

## Coolant box (R6, C4) and decisive values

`check()` gives computed_lambda `0.008..53.898` vs stated 1.0..2.5 (±0.03) → C1 PASS, reason
`CO2 lo raised to 0.1 for C1`; C2 PASS, C3 `-`, C4 `-`, verdict PASS. No check catches this box: with CO2 lo at
0.1 the corner range is so wide that it overlaps any stated lambda. Seal 0.961..1.013 → PASS. Values match
readiness line (c).

## C2: the five P1 groups the filters remove

| register | file:line | claims and the filter that removed each |
|---|---|---|
| claims.csv | wiki/02_combustion_foundations.md:201 | W0153 'catalyst NOx breakthrough lambda' multi-gas; W0154 'catalyst CO/HC breakthrough lambda' multi-gas |
| claims.csv | wiki/04_inter_gas_grammar_validity_gates.md:213 | W0361 'CO + CO2 for rich misfire' multi-gas; W0362 'CO + CO2 for downstream ingress (high O2)' multi-gas |
| comlab_wiki_claims.csv | wiki/11_two_point_delta.md:124 | CW0461 'dilution gate CO+CO2' multi-gas; CW0462 'O2 validity gate' kept (one gas alone: no vector) |
| gaslab_docs_claims.csv | docs/HLD_GASLab.md:77 | GD0090, GD0091 'triangle INVALID low/high (CO+CO2+O2)' multi-gas |
| gaslab_docs_claims.csv | docs/BDD_GASLab.md:31 | GD0440, GD0441 'triangle INVALID low/high (CO+CO2+O2)' multi-gas |

## Outcome

`CALC OK vectors 207 PASS 121 FLAG 0 NOT_CALCULABLE 86 C1 45/0/162 C2 57/0/150 C3 67/0/140 C4 33/0/174
C1_CO2_RAISED 16` (per check: PASS/FLAG/-). NOT_CALCULABLE: 79 `no check applies`, 7 `unparsed`
(V0005 W1000 `→ 0`, V0029 W0950 `→ 1.0`, V0054 W1051 `≫ 1000`, V0075 W0647 `→< 0.99`, V0088 W0665 `low`,
V0175 CW0259 `≪ 0.95`, V0187 GD0471 `toward 1.0` + GD0472 `below 1`).
FLAG 0 was checked, not assumed: the closest C1 pass is V0023 (computed 0.941..0.987 vs 0.99..1.01, 0.027 inside
the 0.03 tolerance); the highest C2 lo sum is 15.1 (V0123) against 16.0. The FLAG paths are covered by the C2 and
C3 tests. Negative control for C8: one byte appended to the CSV → `CALC FAIL calc_check.csv differs from rebuild at
line 209` exit 1; `run` restored it.

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| 1 | pytest `test_calc_check.py` | `14 passed in 0.29s`, no `failed` |
| 2 | `calc_check.py run` | `CALC OK vectors 207 PASS 121 FLAG 0 NOT_CALCULABLE 86 …` exit 0 |
| 3 | `calc_check.py check` | same line, exit 0 |
| 4 | `git status --porcelain` | only this row's note and blocker JSON before commit 3; no parallel-row lines at the finish |
| - | usage | `calc_check.py bogus` → `usage: calc_check.py run|check` exit 2 |
| - | py_compile, `ruff check`, `ruff check --select S calc_check.py` | clean (S101 only on pytest asserts in the test file; clean with `--ignore S101`) |
| - | pyright 1.1.410 on both files | `0 errors, 0 warnings` |

Verdict: CLEAN. The baseline suite, isolation and the deployed-layout import (skill gates 3, 5, 7) were NOT RUN:
the row adds a standalone audit tool under `wikiaudit/calc/` that no app or lab module imports, and changes no
app code.

## CODE REVIEW

- Scope: 3 new files under `calc/`, plus the note, RESULT and blocker JSON. `CALC_T-AUD-624.py`, the registers,
  wiki, RULINGS and FACTS are not touched (`git diff b80f9909 --stat`).
- Provenance: every R4 constant carries its rule or source comment (T_LAMBDA Warguła/T-AUD-518, CO2_RAISE C4,
  CARBON_CEILING petrol max).
- Boundaries: no lab import; `burn`/`brett` come by path (R1).
- Byte stability: LF writer (C6), `.gitattributes` gives the CSV `eol: lf`, `check` compares the decoded bytes (C8).
- Anti-orphan: every new function is called by `main`, `build` or the tests.
- Findings: none blocking. Warning: C1 cannot flag a vector whose CO2 range reaches 0.1 with a wide O2 range
  (the coolant box); a tighter check for that is Cowork's decision.

## Time (pass 2)

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| redispatch: baseline, readiness, tests, code, verification | 2026-12-13T16:10:44Z | 2026-12-13T16:14:59Z | 4 | ABSENT |
| finish: note, RESULT, commits | 2026-12-13T16:14:59Z | 2026-12-13T16:15:58Z | 1.0 | ABSENT |
