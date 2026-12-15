# T-AUD-979 plan correction 1 (Cowork, 2026-12-15)

Plan in `progress_notes/T-AUD-979.md` approved with these corrections. Second review:
`C:/4DApp/recheck/reviews/T-AUD-979_plan_review.md` (read-only Opus, PROCEED AFTER CORRECTIONS); both findings
re-derived by Cowork.

- **C1 (F1, no-trim leak).** With `fuel_trim is None`, drop `O2_SENSOR_BIASED_HIGH` when `LEAN_MIXTURE` **or**
  `EXHAUST_AIR_LEAK` is a candidate (both are lean-chemistry states; without trim evidence the chemistry state wins).
  Otherwise the no-trim list is unchanged, so the box stays reachable. Add an R3 case: hc 50, co 0.2, co2 11.7,
  o2 4.5, nox 40, NARROWBAND and WIDEBAND, no trim -> `EXHAUST_AIR_LEAK` (base gives it; R1 alone gives O2 high).
- **C2 (F2, threshold).** The trim test is `fuel_trim < -5.0`, cited `# wiki: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH
  [T-AUD-969: 963-Q15] (-5 to -25 % trim)`, not GAS_VOCABULARY §10.8: §10.8 is scoped to the RPM differential, "not
  the §10 `STABILIZED_IDLE` baseline" (GAS_VOCABULARY.md:440-445), and -8 makes the box's own lambda 1.05-1.08 edge
  unreachable with a trim. A present trim of -5.0 or more drops `O2_SENSOR_BIASED_HIGH` (plan rule V2 otherwise as
  written). Add an R3 case: hc 50, co 0.05, co2 14.0, o2 1.3 (lambda about 1.06), trim -6 -> `O2_SENSOR_BIASED_HIGH`;
  and trim -5.0 exactly -> not `O2_SENSOR_BIASED_HIGH` (strict `<`).
- **C3.** Re-measure the suite count after C1/C2 on the real checkout; do not reuse 410. Verification step 1 and 2
  counts are the measured ones, recorded in the note.
