# T-AUD-187 — remove SessionMetadata.air_metering_strategy (inline, Cowork; re-tiered 2 -> 1)

Branch `fix/T-AUD-187` from `fix/T-AUD-186`. Ruling T-AUD-183 (remove, ADR-0003).

## Survey
- No reader of `SessionMetadata.air_metering_strategy`: rg `metadata.air_metering` 0; the aggregator's sanitized
  `metadata` dict carries session_id, resolved_horizon, cylinder_count, degradation_mode, fuel_delivery_type only;
  the shim reads fuel_delivery_type and vin_confidence. delta_engine reads `SecondOperatingPointFrame
  .air_metering_strategy` (its own frame field), and the ERR-CONTRACT-002 validator reads `VinDNA`'s copy: both stay.

## Rulings
- Re-tier 2 -> 1 inline: 4 deletions + 1 test assert; Codex second review kept (code row). Lost: lane dispatch.
- ingestion.py: the field + comment; the `air_metering_strategy=vin.air_metering_strategy` line in the vehicle_dna
  -> metadata derivation. composition.py `_build_metadata`: the strategy lines, the kwarg + comment, and the now
  unused `AirMeteringStrategy` import.
- test_t_aud_4l: asserts the field is not in SessionMetadata and the VinDNA copy still reads MAF_ONLY.

## VERIFICATION GATE
- ruff clean (3 files). comlab (tests registry) 933 passed, 5 skipped; wired 193; ui 79 (all unchanged).
- v7 corpus vs recheck/T-AUD-148/before.json: changed 0 of 314, 223 of 314 (before 223), gained 0 lost 0.
