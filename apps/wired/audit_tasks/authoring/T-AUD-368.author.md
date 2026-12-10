# T-AUD-368 — authoring sidecar (Windows Cowork, 2026-12-10)

Registered (T-AUD-360) as a build row: new lean ghost rule LC-006 mirroring MF-004, oracles set to it, tier 3. Re-scoped
to a read-only survey before authoring the build, because the premise did not hold. Tier 2, Opus 5.5 medium headless.

### Verified context ###
1. Scan of run `20261210_100148` over v7 cases whose `library_conclusion` or `viability_note` contains `host`: 12 cases
   oracle MF-001 and engine MF-001 (fault_family and fault_code PASS); CSV-068 and YAML-CSV68 oracle LC-002, engine
   NF-002 (FAIL); era2_016 oracle ERR-MF-008, engine NF-001. MF-004 (`misfire.json`, chemistry NORMAL_OPERATION
   DEFINITIVE, hc <= 35 SUGGESTIVE, P030x any_match SUGGESTIVE, ceiling 0.7, passes_cases CSV-066 ...) wins none.
2. CSV-068 / YAML-CSV68 inputs (cases CSV): gas hc 10 co 0.08 co2 15.2 o2 0.3 nox 35; P0171; FF STFT 2.0 / LTFT -2.0
   and 0.0 / 0.0; oracle confidence 0.90-1.00.

### Rulings and the tradeoff that lost ###
- Survey first. Lost: build LC-006 now (it copies a rule the corpus does not use; the misfire convention is the
  family's primary rule firing on the DTC).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | four `## Q` headings |
| step 2 | DEFERRED | three `??` files only |

### Exclusivity ###
Read-only (Q3 edits are restored). No other row runs meanwhile.

### Progress hook ###
T-AUD-368: survey — why MF-001 wins ghost misfires; lean analogue for P0171 + healthy gas; options a/b/c measured.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
