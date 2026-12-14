# T-AUD-723 progress note — GASLab BDD orphans (F-D2-26)

## Baseline

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `261c3ff7`.
- Preconditions: `checked`, no `MISSING` line.
- `git diff --stat ffdc5aa1 HEAD -- labs/gaslab/docs/BDD_GASLab.md`: empty, so the cited line numbers hold on `BASE`.
- Verification step 1 on `BASE`:

```
ORPHAN    BDD_GASLab.md:68 'NOx is included when the analyser reports it' keys=['lambda_chem', 'nox_correction'] live=0
ORPHAN    BDD_GASLab.md:73 'A degenerate all-zero sample returns a safe value' keys=['co=0.0', 'co2=0.0', 'lambda_chem'] live=0
ORPHAN    BDD_GASLab.md:144 'A catalyst fault is impossible on a catalyst-free vehicle' keys=['has_catalyst=False'] live=0
ORPHAN    BDD_GASLab.md:274 'A wear pattern with no matching leaf drops the whole family' keys=['WORN_', 'not in', 'reading_high', 'POA_SIGNATURE', 'WORN_ENGINE', 'WORN_VALVE_SEALS', 'WORN_PISTON_RINGS', '== set()'] live=0
ORPHAN    BDD_GASLab.md:293 'Catch-all signatures are chosen last' keys=['_candidate_rank', 'catch_all'] live=0
ORPHAN    BDD_GASLab.md:298 'No surviving candidate yields normal operation' keys=['apply_differentiators', 'NORMAL_OPERATION', '== []'] live=0
ORPHAN    BDD_GASLab.md:303 'Identical candidates resolve deterministically' keys=['declaration order'] live=0
ORPHAN    BDD_GASLab.md:322 'A directly-measured lambda is passed through when supplied' keys=['process(', 'lambda_measured='] live=0
ORPHAN    BDD_GASLab.md:328 'No directly-measured lambda leaves the field null' keys=['process(', 'lambda_measured is None'] live=0
RESULT: scenarios=40 orphans=9
```

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, `BASE` 261c3ff7, 9 orphans at the cited lines.
- (b) The probe fails for the intended reason: no test function in `labs/gaslab/tests` contains the key tokens of the 9 scenarios (`live=0` on each).
- (c) Expected values, derived independently from the code (`$PY -c` runs against the real ontology):
  NOx term for CO 0.5 / CO2 14.5 / O2 1.0 / NOx 1000 = 1000e-6 × 0.5 / 0.16 = 0.003125;
  all-zero sample → `lambda_chem` 1.0 and `classify` (SAMPLE_INVALID, INVALID);
  HC 100 / CO 0.7 / CO2 14.0 / O2 0.5 / NOx 50 → CATALYST_NOT_LIGHTING_OFF with a catalyst, VVT_FAILURE without;
  HC 300 / CO 2.0 / CO2 11.5 / O2 0.5 / NOx 600 → CATALYST_OVERWHELMED with a catalyst, EVAP_CANISTER_SATURATED without;
  HC 250 / CO 1.0 / CO2 13.0 / O2 0.4 / NOx 20 → candidates include EVAP_CANISTER_SATURATED (catch-all, width 5416.5) and INCOMPLETE_COMBUSTION (specific, width 19940.03); verdict INCOMPLETE_COMBUSTION;
  HC 10 / CO 0.1 / CO2 16.5 / O2 0.1 / NOx 50 → no candidate; verdict UNCLASSIFIED, not NORMAL_OPERATION.
- (d) No contradiction prevents implementation. One scenario contradicts the code (line 298, see Findings): R2 rules it, so no test for it and it stays an orphan.
- (e) Teach-back: I add one test module, `labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py`, with one test per orphan scenario that asserts its Then clause and holds its trace keys, and I correct the scenario at `BDD_GASLab.md:30-34` to the code. The decisive check is the F-D2-26 probe printing `orphans=1` (only the contradicted line-298 title) with the gaslab suite green.

## Assumptions worked past

- R1 asks for a test per orphan scenario, and R2 forbids a test of wrong behaviour. Line 298 is contradicted, so it gets
  no test. The expected step 1 result is `orphans=1` with that title, as the Verification step 1 expectation allows.
- Self-correction (no handback needed, git-only undo): my first read took `BDD_GASLab.md:30-34` to be the air-rich
  scenario (it starts at line 38). I edited line 39, then found the error with
  `git show ffdc5aa1:labs/gaslab/docs/BDD_GASLab.md | sed -n 28,36p` and reverted it with
  `git restore labs/gaslab/docs/BDD_GASLab.md` before any commit. The cited lines were right; the misread was mine.
  The readiness line (e) above named the air-rich scenario; the corrected target is the diluted-sample scenario (30-36).
- R3 on lines 30-34 ("A diluted or contaminated sample halts the diagnosis"): the parenthetical says a low-sum reading
  that matches the EXHAUST_AIR_LEAK bounds for HC, CO and O2 returns EXHAUST_AIR_LEAK. The code also requires
  CO + CO2 > 6 (`rule_engine._is_low_triangle_exhaust_air_leak`, T-GASA-1; wiki
  `04_inter_gas_grammar_validity_gates.md:57`). Evidence (`classify`, STABILIZED_IDLE):
  HC 50 / CO 0.2 / CO2 5.0 / O2 8.0 (sum 13.2, CO+CO2 5.2) → (SAMPLE_INVALID, INVALID);
  HC 50 / CO 0.2 / CO2 7.0 / O2 6.0 (sum 13.2, CO+CO2 7.2) → (EXHAUST_AIR_LEAK, EXTERNAL_O2_SUSPECT).
  Verdict: scenario wrong, code right. I edited lines 32-33 only, to add the CO + CO2 > 6 condition.
- The CO-floor waiver (T-AUD-575: CO min 0.0 when CO + CO2 < 12) also widens the effective leak CO bound beyond the
  ontology's 0.1. I left it out of the scenario text: "the EXHAUST_AIR_LEAK bounds" reads as the effective bounds, and
  the waiver has no wiki section I could cite.
- The task gives the base suite as `314 passed`; the base measured here is `321 passed, 1 skipped, 4 deselected`
  (`pytest --ignore=tests/unit/test_t_aud_723_bdd_orphans.py`). Tests landed between authoring (ffdc5aa1) and BASE.
- Cowork committed T-AUD-677 (9887a796, 4ad34405, ece6a08a) on this branch during the session, so
  `git diff 261c3ff7 --stat` shows their 9 paths too. Criterion 4 is checked on the diff of this row's own commits.

## Findings (for Cowork, no edit made)

- F1 (R2, line 298 "No surviving candidate yields normal operation"): `rule_engine.classify` returns `UNCLASSIFIED`
  for an empty candidate set (commit 63e63ee1, T-AUD-374; wiki `06b_fault_atlas_valvetrain_egr_combustion.md:153`).
  The scenario says NORMAL_OPERATION. Evidence: HC 10 / CO 0.1 / CO2 16.5 / O2 0.1 / NOx 50 → candidates `[]`, verdict
  (UNCLASSIFIED, VALID). The code follows the wiki, so the scenario is stale; lines 298-301 are outside this row's scope.
- F2: `BDD_GASLab.md:39` (air-rich scenario) gives the EXTERNAL_O2_SUSPECT band as 16-18. The code
  (`validity_gates.triangle_gate`) and wiki (`04_inter_gas_grammar_validity_gates.md:48-49`, T-AUD-555) give (17.5, 18].
- F3: `BDD_GASLab.md:24` gives the VALID band as 14-16. The code and wiki give [14, 17.5].

## R4 mutations (each in a throwaway copy under `C:/4DApp/recheck/T-AUD-723/`, run with pytest)

| test | mutation of the asserted value | result |
|---|---|---|
| nox | `pytest.approx(0.003125)` → `0.004` | 1 failed, 8 passed |
| all-zero | `lambda_chem(reading) == 1.0` → `== 0.0` | 1 failed, 8 passed |
| catalyst | `CATALYST_* survivors == []` → `== [catalyst_fault]` | 2 failed (both params), 7 passed |
| wear family | `== set()` → `== {"WORN_ENGINE"}` | 1 failed, 8 passed |
| catch-all | verdict `INCOMPLETE_COMBUSTION` → `EVAP_CANISTER_SATURATED` | 1 failed, 8 passed |
| tie (in-process) | `RICH_MIXTURE` → `LEAN_MIXTURE` | 1 failed, 8 passed |
| tie (process restarts) | `{"RICH_MIXTURE VALID"}` → `{"LEAN_MIXTURE VALID"}` | 1 failed, 8 passed |
| lambda_measured passed | `== 1.07` → `== 1.08` | 1 failed, 8 passed |
| lambda_measured null | `is None` → `== 1.0` | 1 failed, 8 passed |

Unmutated: `9 passed in 1.51s`.

## Interfaces used (no production code changed)

`lambda_chem(reading, hcv=None) -> float`; `classify(reading, dna, engine_state, ontology, ...) -> (ChemicalSignature,
SampleValidity)`; `_matching_fault_candidates(...) -> list[str]`; `_resolve_candidates(...) -> list[str]`;
`apply_differentiators(...) -> list[str]`; `_candidate_rank(name, faults) -> (bool, float)`;
`process(reading, GasLabContext) -> GasLabPayload`. Approach chosen: assert on the public `classify`/`process`
results plus the internal candidate list where the Then clause names candidates. Rejected: a synthetic ontology for
the catch-all case, because the real ontology has a decisive pair (a narrower catch-all against a broader specific fault).

## VERIFICATION GATE

```
# 1. F-D2-26 probe
ORPHAN    BDD_GASLab.md:298 'No surviving candidate yields normal operation' keys=['apply_differentiators', 'NORMAL_OPERATION', '== []'] live=0
RESULT: scenarios=40 orphans=1
# 2. gaslab suite
330 passed, 1 skipped, 4 deselected in 13.41s      (base 321 passed + 9 new)
# 3. git status --porcelain (after commit 1, before commit 2)
?? apps/wired/audit_tasks/progress_notes/T-AUD-678.md        (parallel row T-AUD-678, left alone)
?? apps/wired/audit_tasks/progress_notes/T-AUD-723.md        (this note, commit 2)
?? audit/logic_20261213/areas/T-AUD-678.md                   (parallel row T-AUD-678, left alone)
?? audit/logic_20261213/probes/T-AUD-678/                    (parallel row T-AUD-678, left alone)
```

Gate items: `py_compile` OK; `py -m ruff check` "All checks passed!"; `ruff --select S`: 23 x S101 (`assert` in a
test), the convention of the suite (`test_rule_engine.py`: 166 S101), no other S code; pyright `0 errors, 0 warnings`;
deployed-layout import `from wired import diagnose` OK. Lab isolation and baseline.sh: NOT RUN (no production code or
import changed; the row's test length is the gaslab suite).
Previous decisive failure absent: 8 of the 9 `ORPHAN` lines are gone; the one left is the R2 contradiction.

Verdict: CLEAN.

## CODE REVIEW

- Scope: commit 1 touches `labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py` (new) and
  `labs/gaslab/docs/BDD_GASLab.md` lines 32-33 (inside 30-34). No production code changed.
- Contracts / provenance / boundaries: no new field, key or function in production code. The test imports only gaslab.
- Tests: no network. The tie test starts 3 short subprocesses with `sys.executable` (PYTHONHASHSEED 0, 1, 4242) to
  check "identical across process restarts"; timeout 60 s each, about 1 s in total.
- Skip detection: the trace script counts a test as skipped when its decorator text has "skip"; no decorator here does.
- No finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line (one session, plan: NONE) | 2026-12-14T11:07:56Z | 2026-12-14T11:14:28Z | 6 | ABSENT (no context meter in this session) |
