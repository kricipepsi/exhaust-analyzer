# T-AUD-157 — progress note (GASLab WORN_ENGINE co2 band)

## Baseline (before any edit)
- Start UTC: `2026-12-07T16:07:46Z` (clean First action re-run `2026-12-07T16:08:25Z`).
- First action: branch `agy/T-AUD-157` (expected per `T-AUD-157.go.txt` lane rule), `git status --porcelain` empty, HEAD `98e38fd4`, `grep -c` prints `1`.
- Preconditions: `checked`, no `MISSING`.
- Plan-time digest (`sha256sum | cut -c1-16`): all 6 files match `T-AUD-157_plan_correction_20261207.md` (`7dad74b01ab22be4`, `d4d84bd5c7f437ac`, `0ae49d02936be309`, `5fd904e1379f3f96`, `b2027a5818e63772`, `8ae4f6465be51896`).
- Step 1 before any edit: `280 passed, 2 skipped, 4 deselected in 14.42s` (= P1 "before").

## Readiness challenge
(a) Starting state matches task: branch `agy/T-AUD-157` (lane override for `fix/T-AUD-157`), clean status, ontology count `1`, all 6 plan-time digests match, and step 1 prints P1 "before" (`280 passed, 2 skipped, 4 deselected`).
(b) Test fails for intended reason: under R1 (`co2: { min: 11.0, max: 14.4 }`), readings at `co2 >= 14.5` (`14.8`, `14.87`) fall outside `WORN_ENGINE` and into `VVT_FAILURE`, reachability lacks an in-band probe escaping `WORN_VALVE_SEALS` (`hc > 250`), the manual validator probe had `lambda < 0.97`, and `descriptor.py` still holds `(13, 16)`.
(c) Independently derived decisive expected value compared with test: in-memory check under P0 shows `edge_probe`, `band_edge`, and `manual_probe` all classify as `WORN_ENGINE VALID`; `FLAT_CAMSHAFT` specificity is `204.06` vs `WORN_ENGINE` `369.66` (comment uses R4(a) literal `(204 vs 368)`); P1 stays `280 passed, 2 skipped, 4 deselected` because no test is added or removed.
(d) No contradiction or missing decision prevents implementation: `plan: APPROVED` (`T-AUD-157_plan_correction_20261207.md`) + R1 + R4 specify every edit.
(e) Teach-back: Narrow the `WORN_ENGINE` `co2` bound in `gas_lab_ontology.yaml` to `11.0-14.4` below the `NORMAL_OPERATION` floor (`14.5`), and apply the approved R4 test and fixture edits across five test files. Decisive checks: GASLab passes at `280 passed, 2 skipped, 4 deselected` (P1), COMLab/wired/UI pass at P2, ruff passes cleanly, and the v7 corpus stays at `changed 0 of 314` / `gained 0 lost 0` (P3).

## Assumptions worked past
- Lane override (`T-AUD-157.go.txt`): `agy/T-AUD-157` in place of `fix/T-AUD-157`, no git commit/push/switch/checkout, and skip RESULT branch/log paste. If step 2 modifies `labs/comlab/registry/docs/case_library.html` (CRLF), use `git restore` instead of `git checkout --` to avoid `git checkout` while keeping status clean.
- R4(a) literal `(204 vs 368)`: `T-AUD-157.go.txt` mandates implementing R1 + R4 as written (`(204 vs 368)`), though `_specificity("WORN_ENGINE", faults)` under P0 (`11.0-14.4`, width `3.4`) computes to `369.66` (`369.26 + 0.40`). Kept `(204 vs 368)` per R4(a) and recorded the measured figure here.

## Implementation
Uncommitted on worktree `agy/T-AUD-157` (per `T-AUD-157.go.txt` lane rule: no git commit):
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (R1): `WORN_ENGINE.signature.co2` changed from `{ min: 13.0, max: 16.0 }` to `{ min: 11.0, max: 14.4 }` with the T-AUD-157 Walker/Smog Tech citation comment.
- `labs/gaslab/tests/fixtures/synthetic_grid.py` (R4a): `FLAT_CAMSHAFT` comment updated from `(204 vs 369)` to `(204 vs 368)`; `WORN_ENGINE` edge probe updated to `GasReading(hc=260, co=0.15, co2=14.0, o2=0.30, nox=65)` escaping `WORN_VALVE_SEALS` (`hc > 250`) with `lambda ≈ 0.972`.
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py` (R4b): added `GasReading(hc=260, co=0.15, co2=14.0, o2=0.30, nox=65)  # wiki: GAS_WIKI §7.16` to `test_t_p8_6_target_reachable` and `_collect_reachable`; no `iter_edge_probes` import, no shared helper, no other population changed.
- `labs/gaslab/tests/unit/test_rule_engine.py` (R4c): updated band-edge row `(258, 0.13, 14.87, 0.25, 9)` to `(258, 0.13, 14.4, 0.26, 9)`.
- `labs/gaslab/tests/unit/test_validators.py` (R4c): updated `_MANUAL_PROBES["WORN_ENGINE"]` to `hc=260, co=0.15, co2=14.0, o2=0.3, nox=75`.
- `labs/gaslab/tests/fixtures/descriptor.py` (R4d): updated `WORN_ENGINE` `"gas_co2"` from `(13, 16)` to `(11, 14.4)`.

## VERIFICATION GATE
| step | expected | observed | verdict |
|---|---|---|---|
| 1 | `280 passed, 2 skipped, 4 deselected` (P1) | `280 passed, 2 skipped, 4 deselected in 14.68s` (before: `280 passed, 2 skipped, 4 deselected in 14.42s`) | PASS |
| 2 | `920 passed, 5 skipped` / `194 passed` / `80 passed` (P2) | `920 passed, 5 skipped in 12.78s` / `194 passed in 10.75s` / `80 passed in 8.55s` (`case_library.html` restored via `git restore`) | PASS |
| 3 | `All checks passed!` | `All checks passed!` | PASS |
| 4 | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` (P3) | `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0` (`C:/4DApp/recheck/T-AUD-157/after.json`) | PASS |
| 5 | 1 line matching `co2: { min: 11.0, max: 14.4 }` | `294:      co2: { min: 11.0, max: 14.4 }  # T-AUD-157: ...` | PASS |
| status | only write-scope paths (`M` 6 files, `??` note + RESULT) | `M` the 6 R1/R4 files, `??` note (+ RESULT) | PASS |

## CODE REVIEW
- Scope: CLEAN. Every changed line (`git diff --stat`: 6 files, +19/-11) traces to R1 or R4. Wiki and `rule_engine.py` remain untouched.
- Contracts / Provenance: CLEAN. New ontology bound carries Walker and Smog Tech citations in the R1 comment; `WORN_ENGINE` probe readings carry `# wiki: GAS_WIKI §7.16`.
- Boundaries: CLEAN. No cross-lab imports added.
- Tests: CLEAN. No assertion was weakened; every edited test keeps its original assertion on readings inside P0 (`11.0-14.4`).
- Structural craft: NOTE (non-blocking). In `synthetic_grid.py`, `FLAT_CAMSHAFT` comment uses R4(a) literal `(204 vs 368)` while `_specificity("WORN_ENGINE", faults)` under P0 evaluates to `369.66`.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement (R1 + R4) | 2026-12-07T16:07:46Z | 2026-12-07T16:09:55Z | 2.1 | ABSENT |
| verification (steps 1-4) + closeout | 2026-12-07T16:09:55Z | 2026-12-07T16:11:32Z | 1.6 | ABSENT |
| total | 2026-12-07T16:07:46Z | 2026-12-07T16:11:32Z | 3.8 | ABSENT |

