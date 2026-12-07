# T-AUD-63 — G1b fix (Windows Cowork inline, tier 1, 2026-12-06)

## Ruling P020 (fix plan ruling 2026-12-06: a trip threshold is ruled, not sourced)
- Bounds: Pico AGT-022 ~1 cycle/s in closed loop (steady idle, light load, cruise); smog-tech cross counts "one every
  two seconds to five per second" at 2500 RPM (0.25-2.5 Hz full cycles); the wiki's own research source
  (`labs/obdlab/research/sources/o2-logic/master_o2_sensor_guide.md:33`) gives 2-5 Hz healthy and < 0.5 Hz slow,
  both **at 2500 RPM**.
- Choice: the code's warm-idle lazy threshold `< 0.25 Hz` stays: it is below the slowest healthy rate any source
  states. Lost: the wiki's `< 0.5 Hz` at idle (a 2500 RPM figure; it would flag idle sensors the sources call normal).
- Side: P018, P019 (T-AUD-62: WIKI) and P020 (triage said CODE; overturned): the wiki dropped the condition. No code
  value changes.

## Edit
`labs/obdlab/wiki/OBDLab_KG_Wiki.md:483` and `:736` (OW0146, OW0229): the 2-5 Hz and < 0.5 Hz values now name StI
(source: 2500 RPM); SI (warm idle) states ~1 Hz, > 0.5 Hz healthy, < 0.25 Hz sluggish. In place, no line shift.
Snapshots left as they are: `graph/v1_baseline/`, `research/sources/_reference/`.

## Verification
OBDLab suite 556 passed, 2 skipped. `git diff --stat`: 1 file, 2 lines.
