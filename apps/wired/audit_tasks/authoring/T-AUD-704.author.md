# T-AUD-704 — authoring sidecar (Windows Cowork, 2026-12-19, day)

Input: ledger row T-AUD-704 and its 2026-12-19 ruling from answer 31 (704-Q01; claims
`recheck/scratch/ans_20261219/31.claims.md`). Tier 2, agy lane gemini-4-neon-medium. Plan NONE.

### Verified context ###
1. Branch tip at authoring `5164558f`. Probe F-C6-6: `derive_upstream_o2_type(2003, 'PORT_INJECTION', '') =
   WIDEBAND_AFR`; `real VIN decodes dated >=2001: 431; WIDEBAND_AFR: 430`.
2. Suites at authoring: vinlab `452 passed, 8 skipped in 11.88s`; obdlab `675 passed in 2.79s`; gaslab
   `672 passed, 1 skipped, 5 deselected in 24.79s` (run for T-AUD-1032 on `683ef5fb`; no gaslab change since).
3. The live module is `labs/vinlab/vinlab/overlay/switches.py` (imported by `labs/vinlab/vinlab/decoder.py`);
   `Vault/labs/vinlab/` is a copy. Callers and pins (grep `derive_upstream_o2_type`): decoder.py (two calls),
   `tests/unit/test_switches.py` (4 tests, one pins the 2001 PFI wideband default), `tests/unit/test_decoder.py`
   (asserts at the `(2005, "PORT_INJECTION", "")` line pin WIDEBAND_AFR).
4. Consumers of the type: `labs/gaslab/gaslab/rule_engine.py` ("wideband" in `dna.upstream_o2_type`, two sites),
   `labs/obdlab/obdlab/core/o2_normalizer.py`, `labs/obdlab/obdlab/core/sensor_signal_translator.py`. Steps 3-5 measure them.
5. OBD_VOCABULARY §4.3 states no year; no vocab edit is needed.

### Rulings and the tradeoff that lost ###
- NARROWBAND for PFI 2001-2010 without a hint; GDI and PFI 2011+ unchanged. Lost: an UNKNOWN value (a contract
  change across three labs) and NARROWBAND for every PFI year (beyond the claim's 2001-2010 scope).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | P1 |
| step 2 | RAN | `452 passed, 8 skipped` |
| step 3 | RAN | `675 passed` |
| step 4 | RAN | `672 passed, 1 skipped` |
| step 5 | DEFERRED | the implementer records the base line (the suite rewrites tracked T-TH reports; not run during a lane run) |
| step 6 | RAN | empty at authoring |

### Exclusivity ###
labs/vinlab/vinlab/overlay/switches.py; the three vinlab test files in Files to touch.

### Progress hook ###
T-AUD-704: no-hint PFI 2001-2010 upstream O2 is NARROWBAND (answer 31, CARB EOs).

### Cold read ###
arm reader (trigger: patched task, B127): DELTA read by spec-cold-reader, `recheck/scratch/coldread_T-AUD-704.md`: 0 findings. Its one unsettled item (does the roundtrip test compare the full JSON) is settled: `test_vindna_roundtrip.py:23` asserts `json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)`.

### Correction history ###
- 2026-12-19, after hand-back B127 (hard UNSATISFIABLE, upheld): R3 named only two pins. A simulation of R1 on a vinlab copy
  (`recheck/scratch/sim704/`) fails 6 vinlab tests: the two named, `test_renault_2002_petrol`, and three Renault
  golden JSON fixtures in `test_vindna_roundtrip.py`. R3 now names all six; Files to touch adds the three fixtures.
  apps/ui suite (172 passed), dnalab (27) and `test_t_aud_692_wideband_abort.py` pass on the simulation.
  Domain: Renault D4F/K4M PFI engines used switching upstream sensors (answer 31 cites K4M), so NARROWBAND is right.
