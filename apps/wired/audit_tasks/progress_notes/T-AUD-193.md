# T-AUD-193 — rename VINLab `target_rpm_u2` to `idle_rpm_high` (inline, Cowork; tier 1)

Split from T-AUD-127 (`IDLE_RPM_SOLUTION.md` decision 5): the field holds OPSI `V11_idle_rpm_high` (high idle), not
the U.2 noise speed, which already has its own field `noise_rpm`. Branch `fix/T-AUD-193` from `fix/T-AUD-127`.

## Edits
- `sed s/target_rpm_u2/idle_rpm_high/g` on the 23 files that name it (survey: `grep -rIl` outside `.git`, `Vault/`,
  `graph/`, `temp/`, `audit_tasks/`, `labs/dnalab/tasks/`): VINLab code, tools, YAML, seed.sql, tests, fixtures,
  docs; DNALab tests. 120 lines.
- `labs/vinlab/vinlab/data/vref.db`: `ALTER TABLE engine_ref RENAME COLUMN target_rpm_u2 TO idle_rpm_high`
  (sqlite 3.50.4).

## Rulings
- No read of the old JSON key in `VinDNA.from_json`: no stored payload names it outside the four renamed fixtures
  (grep). Lost: compatibility with VinDNA JSON written before this commit (none found).
- Not edited: `vref_db1.db` (no reader, DLD_VINLab.md), generated `graph/`, `temp/` logs, `Vault/` mirrors, audit
  history. The conf flag becomes `coc_null_idle_rpm_high`; its name is read nowhere (grep `coc_null`).

## VERIFICATION GATE
- vinlab `404 passed, 8 skipped`; dnalab `27 passed`; wired `193 passed`; ui `80 passed`; comlab `920 passed, 5 skipped`.
- ruff on the edited .py files: clean (the repo-wide VINLab tool findings in `build_vds_map.py` and
  `vin_engine_number_report.py` are pre-existing, files not touched).
- v7 corpus: `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.
- `grep -rIn target_rpm_u2` outside the excluded paths: 0.

## Time
phase | minutes
---|---
inline rename + verify | 6

## Second review (Codex gpt-6.2-sol, `recheck/codex/T-AUD-193_review.md`: APPROVE WITH CORRECTIONS) — Cowork rulings
- M1 (`from_json` drops the old key): not upheld. `VinDNA.from_json` has no production caller (its only caller,
  `VehicleDNA.from_json`, is called by tests only; grep `from_json` outside tests), and no stored payload names the
  old key. Cost if wrong: a pre-rename JSON round trip loses one CoC reference value that no consumer reads
  (T-DNA-4: no live consumer of the field).
- M2 (decode against a pre-rename vref.db): not upheld. vref.db is tracked and ships in the same commit as the code;
  `build_vref_db.py` writes the new column name.
