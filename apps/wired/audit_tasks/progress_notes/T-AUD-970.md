# T-AUD-970 progress note — ontology cam-timing idle bands

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; BASE `efe380cb`.
  Preconditions: no `MISSING` line; `grep -c "T-AUD-967"` on the 06b wiki = `3`.
- (b) The three new cases will fail on BASE for the R2 reason: the old CO2 max (MAP 10.5, MAF 11.5, ADV 12.5) is below
  the sample CO2 (11.6, 13.0, 14.0), and the MAF sample HC 1000 is above the old HC max 900.
- (c) Independent check: `lambda_chem` on the three samples gives MAP 0.8551, MAF 1.1243, ADV 1.0437 (equal to R2).
  Each sample sits inside every new bound on all six channels (table below), so each fault is in
  `_matching_fault_candidates` after R1.
- (d) No contradiction prevents implementation. The garbled R2 phrase ("imported at …:14 does") reads as "import it
  as `test_rule_engine.py:14` does".
- (e) Teach-back: change eight `signature` bounds of the three cam faults in `gas_lab_ontology.yaml` to the R1 values,
  and add a test file with one idle sample per fault. The decisive check is that each fault appears in
  `_matching_fault_candidates(sample, STABILIZED_IDLE, ontology)`: red on BASE, green after R1.

## Assumptions worked past
- "ranks the fault in its signature window" = the fault name is in the list that `_matching_fault_candidates` returns.
- The comment rule of R1 replaces the `wiki: GAS_WIKI §7.24` part of each changed line. I keep the
  `vocab: GAS_VOCABULARY §…` part, because R1 says to keep every other key and names only the wiki citation.
- `§<FAULT>` is filled with the ontology fault name (for example `§CAM_TIMING_RETARDED_MAP`).
- The tests pass `dna=None` (the matcher default). No DNA adjustment applies to the cam faults.

## R1 check — dry mass balance (petrol CH1.85, air O2:N2 = 1:3.773, water-gas K = 3.5)
| lambda | dry CO2 % (my model) | task figure |
|---|---|---|
| 0.82 | 10.84 | ~10.6 |
| 0.91 | 13.13 | ~12.9 |
| 1.00 | 15.34 | ~15.3 |
| 1.03 | 14.86 | ~14.9 |
| 1.05 | 14.56 | ~14.6 |
| 1.08 | 14.13 | ~14.1 |
| 1.18 | 12.86 | ~12.9 |

My model agrees with the task figures within 0.25 points. New boxes against it:
- MAP CO2 10.5-13.0 at lambda 0.82-0.91: covers 10.8-13.1 (the old 8.0-10.5 lies below it).
- MAF CO2 11.5-14.0 at lambda 1.05-1.18: covers the lean end (12.9) and extends down for the high-HC unburned
  fraction; the old 9.0-11.5 lies 1.4-3 points below.
- ADV CO2 13.0-15.0 at lambda 1.03-1.08: covers 14.1-14.9 (the old 10.0-12.5 lies below it).

## Sample membership (old box → new box)
| fault | hc | co | co2 | o2 | nox | lambda_chem | old fails on |
|---|---|---|---|---|---|---|---|
| MAP | 600 | 5.0 | 11.6 | 0.3 | 5 | 0.8551 | co2 > 10.5 |
| MAF | 1000 | 0.3 | 13.0 | 3.5 | 5 | 1.1243 | hc > 900, co2 > 11.5 |
| ADV | 400 | 0.4 | 14.0 | 1.5 | 20 | 1.0437 | co2 > 12.5 |

## Baseline (BASE efe380cb)
```
# 1.
no tests ran in 0.29s
# 2.
376 passed, 1 skipped, 4 deselected in 45.32s
# 3.
440-      hc:  { min: 400, max: 1200 }    # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.1
442-      co2: { min: 8.0, max: 10.5 }    # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.3
443-      o2:  { min: 0.0, max: 0.5 }     # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.4
445-      lambda: { min: 0.75, max: 0.88 } # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §6
452-      hc:  { min: 300, max: 900 }     # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.1
454-      co2: { min: 9.0, max: 11.5 }    # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.3
455-      o2:  { min: 2.0, max: 4.5 }     # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.4
457-      lambda: { min: 1.08, max: 1.18 } # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §6
464-      hc:  { min: 250, max: 600 }     # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.1
466-      co2: { min: 10.0, max: 12.5 }   # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.3
467-      o2:  { min: 1.20, max: 2.50 }   # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §10.4
469-      lambda: { min: 1.03, max: 1.08 } # wiki: GAS_WIKI §7.24, vocab: GAS_VOCABULARY §6
# 4.
(empty)
```

## Red gate (criterion 2) — new tests on BASE ontology
```
E       AssertionError: assert 'CAM_TIMING_RETARDED_MAP' in ['POA_SIGNATURE', 'INCOMPLETE_OXIDATION']
E       AssertionError: assert 'CAM_TIMING_RETARDED_MAF' in ['POA_SIGNATURE', 'EGR_STUCK_OPEN']
E       AssertionError: assert 'CAM_TIMING_ADVANCED' in ['EGR_STUCK_OPEN']
3 failed in 0.50s
```
Reason: the old CO2 max (and the HC max for MAF) excludes each sample (table above). Mutant (BASE ontology restored
over commit 1, then `git restore`): `3 failed in 0.53s`.

## Soft findings (recorded in `T-AUD-970.blocker.json`, validator `OK`)
1. STALE-ANCHOR: the wiki severe-idle O2 differs from R1 for two lines: MAF O2 is 2.0–6.0 in the wiki and 2.0–5.0 in
   R1; ADVANCED O2 is 0.6–2.5 in the wiki and 1.00–2.50 in R1. I applied R1 (binding; "No other new domain number").
2. STALE-ANCHOR: the wiki section ids are `FAULT_CAM_TIMING_*`, so the comments cite `§FAULT_CAM_TIMING_<…>`, as
   `rule_engine.py` cites `§FAULT_EGR_DILUTION_MISFIRE`.
3. CONTRADICTION (R3 SCOPE re-pin): `test_cam_timing_retarded_map_partially_normalises` failed because its idle sample
   moved INTO the new MAP box, not out of it. Re-pinned to a sample just outside the new box. No assertion changed.

## R3 re-pins (commit 02e06e2c, SCOPE findings)
- `test_rule_engine.py::test_cam_timing_advanced_nox_rises`: idle CO2 12.0 → 14.0 (λ_chem 1.0642). Inside the new
  ADVANCED box. The three assertions give the BASE results (ADV, ADV, not ADV).
- `test_rule_engine.py::test_cam_timing_retarded_map_partially_normalises`: idle CO2 11.0 → 10.3 (λ_chem 0.8526).
  Bound candidates: `['POA_SIGNATURE', 'INCOMPLETE_OXIDATION']`. Results: p1 POA_SIGNATURE, p2 MAP, p3
  INCOMPLETE_OXIDATION.
- No other test failed: the full suite before the re-pins gave `2 failed, 377 passed`, and both failures are these two tests.

## Observations for Cowork (out of scope, not edited)
- Hard-coded copies of the old bands remain in the code: `gaslab/resolution.py:352-353` (MAF idle O2 2.0–4.5,
  λ 1.08–1.18), `resolution.py:392` and `rule_engine.py:461` (MAP idle λ 0.75–0.88), and the `cam_timing_rule`
  comments (`rule_engine.py:385-393`). A MAP sample with λ 0.88–0.91, or a MAF sample with λ 1.05–1.08 or O2 4.5–5.0,
  now matches the signature, but the 2500-RPM differentiator drops it when `reading_high` is given.
- The wiki summary table (`06b…md:146-148`, `:161`) still shows the old MAP λ 0.75–0.88 and MAF HC 300–900 /
  O2 2–4.5. The wiki belongs to Cowork.

## VERIFICATION GATE
```
# 1.
3 passed in 0.40s
# 2.
379 passed, 1 skipped, 4 deselected in 35.83s
# 3.
442-      co2: { min: 10.5, max: 13.0 }   # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (...)
445-      lambda: { min: 0.82, max: 0.91 } # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (...)
452-      hc:  { min: 300, max: 1500 }    # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF (...)
454-      co2: { min: 11.5, max: 14.0 }   # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF (...)
455-      o2:  { min: 2.0, max: 5.0 }     # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF (...)
457-      lambda: { min: 1.05, max: 1.18 } # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF (...)
466-      co2: { min: 13.0, max: 15.0 }   # wiki: GASWIKI-06B §FAULT_CAM_TIMING_ADVANCED (...)
467-      o2:  { min: 1.00, max: 2.50 }   # wiki: GASWIKI-06B §FAULT_CAM_TIMING_ADVANCED (...)
# 4.
?? apps/wired/audit_tasks/progress_notes/T-AUD-970.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-970.md   (both committed in the last commit)
```
Previous decisive failure absent: no `failed` in step 2 (base 376 → 379 = +3). Verdict: CLEAN.
Task-end extras: pyright 0 errors on the new test; ruff check clean; `ruff --select S` reports S101 (pytest `assert`),
the same rule the neighbour `test_rule_engine.py` trips (166 S findings); `isolation.py` `violations: 0`; deployed
import `from wired import diagnose` ok. `baseline.sh` NOT RUN (the task scopes Verification to the gaslab suite).

## CODE REVIEW
- Scope: commit 382fb41d changes the 8 R1 lines and creates the test file. Commit 02e06e2c changes 2 sample lines in
  the two R3-named tests. No other line.
- Contracts / anti-orphan: no new field or key. The test reads the existing ontology keys.
- Provenance: each changed bound line cites GASWIKI-06B, T-AUD-967 and RULING_963. Each test sample cites its section.
- Boundaries: the test imports only gaslab, with no cross-lab import.
- Tests: no network. Assertions: none loosened or removed.
- Findings: the 3 soft findings above. CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T19:30:10Z | 2026-12-15T19:36:47Z | 6 | ABSENT |
