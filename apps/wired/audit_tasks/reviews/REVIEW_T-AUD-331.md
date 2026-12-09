# REVIEW T-AUD-331 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** The `rest` code-claim register group: CLAIMS FAIL 108 on base 08d3bbf7 (from
b496e0c7 T-AUD-266, after the last resync 6332bd61 T-AUD-260), and 128 after T-AUD-329.

- `resync_register.py --register rest-code --base 6332bd61`: dry run moved 128, changed 0, gone 0 (no deletion, so
  the mis-pairing hazard does not apply); applied, with claims re-keyed 91.
- New line from T-AUD-329: `composition.py:126` `"fuel_rail_pressure_desired_load_kpa": (0.0, 250000.0, float),`
  -> candidate K3797, claims RK0452/RK0453 (plausible min 0.0 / max 250000.0 kPa, ANALYSER_SPEC), copied from the
  neighbour K0216 (RK0266/RK0267).
- All four groups: CLAIMS OK (gaslab 188/191, comlab 772/832, rest 406/447, vinlab 122/122). facts build + check OK
  (2102 facts). Commit ad6a94f1 on audit-T-AUD-329.
- Routing: registered tier 2, done inline as tier 1 (a tool run with a clean dry run). No second review: a register
  resync, not a code change.
