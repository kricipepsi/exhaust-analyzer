# T-AUD-196 — VINLab docs to the T-AUD-127 stress chain (inline, Cowork; tier 1, docs)

Branch `fix/T-AUD-196` from `fix/T-AUD-195`. The VINLab slice of T-AUD-131.

## Edits (grep `stress_idle_rpm|3000` with stress|rpm over the VINLab docs)
- `docs/DLD_VINLab.md` default 3000 → 3750; `docs/LLD_VINLab.md` default and the decode chain; `docs/PRD_VINLab.md`
  field-table source; `docs/HLD_VINLab.md` overlay signature `(noise_rpm, rated_rpm)`; `docs/BDD_VINLab.md` scenario
  (EURO_1 NA = 3000 → rated 4000 with no U.2 = 3000 by R51); `BUILD_DATA_SOURCES.md` three lines (derivation,
  P14 role, post-decode list).
- Unchanged: `DLD_VINLab.md` tree line `stress_rpm.py ← stress_idle_rpm()` (the name stays), `VIN_VOCABULARY.md`
  field list (no value).

## VERIFICATION GATE
- vinlab `404 passed, 8 skipped` (docs only).

## Time
phase | minutes
---|---
edit + verify | 5
