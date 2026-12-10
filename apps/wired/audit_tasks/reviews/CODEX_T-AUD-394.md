1. R1 · `_maf_per_litre` · `if rpm > 1100.0 or ect_c < 70.0:` · PASS. Both limits are inclusive. The preceding guard rejects missing inputs and nonpositive displacement before division.
2. R2 · `_resolve_derived` · `_resolve_pid_from_payload(payload, "rpm"),` and `_resolve_pid_from_payload(payload, "ect_c"),` · PASS. Arguments three and four resolve the freeze-frame RPM and coolant temperature.
3. R3 · LC-003 rule · `"pid": "maf_per_litre"` and `"operator": "lt"` · PASS. The rule uses the strict `0.30` cutoff in `g/s per litre` and preserves the tier and wiki reference.
4. R3 · SF-004 rule · `the OEM warm-idle window (below 0.30 or above 3.5 g/s/L; T-AUD-394)` · PASS. The description matches the ruling, and the MAF row uses strict `gt` at `3.5` in `g/s per litre`.
5. R4 · New warm-idle tests · `assert _maf_per_litre(3.0, 2.0, 1100.0, 70.0) == 1.5` · PASS. The file covers the normal ratio, inclusive limits, all four abstention cases, off-idle observation wiring, and both loaded rule rows.
6. R5 · Existing ratio tests · `assert _maf_per_litre(3.0, None, 800.0, 90.0) is None` · PASS. All shown calls supply warm-idle arguments, and the observation fixture supplies the corresponding freeze-frame fields.
7. R5 · Sensor-fault test · `if obd.pid == "maf_per_litre":` · PASS. The predicate, docstring, and failure message all use the revised PID.
8. R6 · Wired prune test · `rule, obs = _rule_and_obs("LC-003", maf_per_litre=0.2)` · PASS. The fixture supplies a value below the new cutoff and preserves the weak-support assertion.
9. Goal · `_check_obd_evidence` · `val = obs.obd_pids.get(ev.pid)` · PASS. The evaluator treats `None` as unsatisfied, so an unavailable ratio contributes no MAF evidence.

APPROVE