# T-AUD-125 — idle-RPM data survey (evidence-verifier, Windows Cowork ruling, 2026-12-06)

- Deliverable: `codeaudit/idle_rpm_data_survey.md` (copy of `recheck/scratch/survey_T-AUD-125.md`).
- Built `vref.db` (1308 engine rows) fill rates: V10 idle_rpm_low 45 (3.4 %), V11 target_rpm_u2 72 (5.5 %), U.2
  noise_rpm 55 (4.2 %), P.4 rated_rpm 28 (2.1 %); 0 implausible values. 62 of 1308 engine codes have U.2 or P.4.
  The source CSV (`DBS/docs/vehicles_petrol_specimens.csv`) is not on this host (no D:/ or E:/ drive).
- `stress_idle_rpm_target` is always filled today, by `decoder.py:720` through `overlay/stress_rpm.py` (a euro /
  induction / fuel / displacement / horizon table); it does not use V10, V11, U.2 or P.4.
- Ruling for T-AUD-127: the OPSI chain (U.2 -> R51 from P.4 -> similar engine) can fill at most ~5 % of engine codes;
  the remaining ~95 % keep a fallback. The existing `stress_rpm.py` table is the fallback, not the flat 3750
  (it already varies by engine class). Lost: flat 3750 default (drops information the table holds). T-AUD-127 still
  waits on T-AUD-126 (verified R51 values).
