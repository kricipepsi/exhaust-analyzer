# REVIEW T-GASA-23 — thermal NO 1800 K, copies outside the gaslab wiki (inline, Cowork, tier 1)

**Verdict: ACCEPT 2026-12-08.** Operator 2026-12-08: "do gasa 23". Same ruling and source as T-GASA-22
(Sufe & Sroka 2026, petrol SI, md:469 "typically above 1800 K"). Branch `fix/T-GASA-23` stacks on `fix/T-GASA-22`.

## Change (5 lines)
- `labs/obdlab/research/chunks/delta-relations/07_gas-transition-matrix-2speed.md:39` and
  `Vault/labs/obdlab/wiki/delta-relations/07_gas-transition-matrix-2speed.md:39`: "NOx runaway past 1370 °C" →
  "past ~1800 K (~1500 °C)".
- `Vault/labs/gaslab/wiki/02_combustion_foundations.md:39`, `03_five_gases_reference.md:105`,
  `05_fault_atlas_part_a.md:86`: same text as the T-GASA-22 edits of the live wiki.

## Checks
- `grep -rn -E "1370 ?°C|2500 ?°F" labs/*/wiki Vault/labs/*/wiki labs/obdlab/research/chunks` → no hit.
- Left as written (sources, not wiki): `v3/research/`, `labs/comlab/research/`, `labs/obdlab/research/sources/`,
  `labs/obdlab/research/formula-wiki/PENDING_STRIPPED_FORMULAS.md` (a status list quoting a source).
