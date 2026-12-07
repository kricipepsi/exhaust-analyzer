# T-AUD-127 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-127; decision `C:/4DApp/external_research/IDLE_RPM_SOLUTION.md` decision 3 (sources
CONFIRMED by T-AUD-126). Surveyed on `fix/T-AUD-174` (149e1260): `C:/4DApp/recheck/scratch/survey_T-AUD-127.md`.
Tier 3 (guard logic: the band check on U.2 and on the R51 value): Hydrogen high on the lane; second-model review.

### Verified context ###
1. VinDNA already has `noise_rpm` (`vinlab/models.py` `noise_rpm: int | None = None`) and `rated_rpm`; the decoder
   reads both from the vref row (`db_dict.get("noise_rpm")`, `db_dict.get("rated_rpm")`). Decision 5's "add the U.2
   field" is already done (survey 2).
2. `lookup_engine_ref` selects by `engine_code`, the table's PRIMARY KEY (1308 rows, 1308 codes): the decision's
   step "same engine code's value" is the same row as steps 1-2 and adds nothing (survey 3).
3. vref.db: `noise_rpm` 55 rows (2500-4950), `rated_rpm` 28 rows (4900-7800). Chain census: 1 row outside 2800-5000,
   `1NZ-FE` noise 2500 (rated 6000); R51 outputs for all 28 rated rows are inside the band (survey 6,
   `recheck/scratch/s127.py`).
4. Rehearsal (scratch worktree of 149e1260, R1+R2 only, `recheck/T-AUD-127/rehearsal.diff`): VINLab
   `20 failed, 383 passed, 8 skipped` — the 6 `test_stress_rpm.py` tests, 9 `test_euro_unknown_horizon.py` asserts,
   `test_decode_isolation.py`, 4 roundtrip fixtures; every decoded value is 3750 (the four fixtures: only
   `stress_idle_rpm_target` differs, 3500/3500/3500/3000 → 3750; their `noise_rpm` and `rated_rpm` are null).
   With `PYTHONPATH` on the scratch `labs/vinlab`: dnalab 27, wired 193, ui 80 passed; corpus `changed 0 of 314`,
   `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.
5. **P1 before** `403 passed, 8 skipped` (survey 7, on 149e1260). P1 after = 403 - 6 + 6 - 1 + 2 = 404.
6. Without `PYTHONPATH`, suites outside `labs/vinlab` import the editable `C:/4DApp/repo/labs/vinlab`, not the
   worktree's: the rehearsal printed the scratch path only with it set.

### Rulings and the tradeoff that lost ###
- Drop the "same engine code" step (fact 2). A "similar engine" rule (same family, displacement) would be a new
  construction with no source. Lost: a per-family estimate for the 1246 rows with no U.2 and no P.4.
- A U.2 or R51 value outside COMLab's inbound 2800-5000 is not used (the `1NZ-FE` 2500). Lost: passing the raw
  value and letting T-AUD-130 widen COMLab first (it would fail ingestion until then).
- Model default 3000 → 3750, so one fallback value exists. Lost: keeping the dataclass default apart (two meanings).
- No confidence flag for the 3750 default: a flag would move the confidence of 1246 of 1308 engines. Lost: a visible
  marker; T-AUD-128 can read `noise_rpm`/`rated_rpm` nulls if it needs one.
- The rename of `target_rpm_u2` is split to T-AUD-193 (strict split: its own deliverable, about 25 files and vref.db).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | before `403 passed, 8 skipped` (fact 5); after R1+R2 only 20 failed (fact 4); 404 by count |
| step 2 | SIMULATED | 27 / 193 / 80 with the rehearsed code (fact 4) |
| step 3 | DEFERRED | ruff clean on the edited files; grep `0` once R1 drops `Horizon` |
| step 4 | SIMULATED | P3 and `gained 0 lost 0` (fact 4) |

### Exclusivity ###
Runs alone on the lane, base `fix/T-AUD-174` (149e1260); promote to `fix/T-AUD-127`. T-AUD-193 touches
`decoder.py`/`models.py` too: it starts after this row is accepted.

### Progress hook ###
T-AUD-127: stress target = U.2 -> R51(rated) -> 3750, band 2800-5000; vinlab 404; corpus 0 changed.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE).

### Correction history ###
