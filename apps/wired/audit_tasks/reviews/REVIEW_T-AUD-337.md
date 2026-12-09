# REVIEW T-AUD-337 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** CT-008 (no-DTC timing retard) `co2 in_range 12.5-13.0` -> `co2 < 12.0` (S032
incomplete combustion), and the `o2 in_range 1.5-2.0` row is removed (S032: no O2 change); operator decision on
CK0338/0340/0341. HC 250-300 and NOx < 40 stay. Split from T-AUD-323.

- Commits on audit-T-AUD-337 (from audit-T-AUD-323): 642b45fb (rule; NEW `test_ct008_co2_below_12_and_no_o2_band`)
  and 7978a07d (register: resync from 119414db, 30 moved, 1 changed, 5 gone, all in the replaced co2/o2 rows;
  CK0338 = co2 < 12.0 CONFIRMED; CK0339/0340/0341 retired, their rulings and crosscheck rows removed; facts OK,
  CONFIRMED 83, CONTRADICTED 4).
- Measured: comlab 982 passed, 5 skipped; apps/wired 261; apps/ui 138; v7 corpus fault_family 86 -> 87, fault_code
  169 -> 170 (`recheck/scratch/t337_after.txt`): MECH-004, the synthetic case the bands were fitted to (CO2 12.8,
  O2 1.8), now goes to MF-001. The honest delta: a synthetic case is no evidence against S032.
- Second review: Codex gpt-6.2-sol APPROVE (`recheck/codex/T-AUD-323-337_review.md`), no finding.
