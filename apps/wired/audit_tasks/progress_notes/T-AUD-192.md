# T-AUD-192 — skills + OBDLab docs name removed fields/classes (docs slice 3/3, inline, Cowork, tier 1)

Branch `fix/T-AUD-192` from `fix/T-AUD-191`.

## Rulings
- `_comlab_skills/comlab-fusion-consumer/SKILL.md`: a "State 2026-12-07" note above the 2026-06-21 correction (the
  mirrors are gone except control_module_voltage_v and fuel_system_status; a revived consumer re-adds its field with
  its v2 reader, ADR-0003); the ECU-HW row marks the checker deleted; `updated:` bumped. The type-fidelity guidance
  stays (it applies when a field is re-added). `_INDEX.md` line 54 only says when to load the skill: left.
- obdlab `research/chunks/ecu-diagnosis/README.md`: frontmatter consumer (the deleted checker) -> `[]`. Its
  "emitted but unread" lines stay true.
- obdlab `docs/ADR_OBDLab.md`: every mention describes what OBDLab emits, which is unchanged: left.

## VERIFICATION GATE
- Both frontmatters parse (yaml.safe_load). No .py reads either file (rg). Text only.
