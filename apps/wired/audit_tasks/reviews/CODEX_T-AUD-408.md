### Rulings

| Ruling | Status | Quoted evidence |
|---|---|---|
| R1 | MET | `if o2 is None or cylinders is None or cylinders < 2:` returns `None`. The other path is `return (o2 - 0.5) * cylinders`. |
| R2 | NOT MET | The dispatch entry `"o2_rise_x_cylinders": (("derived", "o2_rise_x_cylinders"),),` is present. The resolver reads `.get("cylinder_count_decoded")` and calls `_resolve_pid_from_payload(payload, "o2")`. The upstream check `if vin_dna.get("confidence") != "NONE" and type(count) is int and 2 <= count <= 12:` allows a count through when confidence is missing. |
| R3 | NOT MET | The O₂ row uses `"pid": "o2_rise_x_cylinders"`, `"operator": "lt"`, `"value": 21.0`, and `"tier": "GATING"`. The `none_present` row also becomes GATING. The updated description says `P0300-P0314 and P0316 none_present GATING`, leaving P0315 outside the stated P0300–P0316 range. |
| R4 | MET | The new tests cover scaling, the six-cylinder boundary, unknown and invalid inputs, and observation wiring. The integration assertions include `assert obs.obd_pids["o2_rise_x_cylinders"] == 18.0` and `assert obs.obd_pids["o2_rise_x_cylinders"] is None`. |
| R5 | MET | The existing O₂ test now checks `obd.pid == "o2_rise_x_cylinders" and obd.operator == "lt"` and `obd.value == 21.0 and obd.tier == EvidenceTier.GATING`. The existing DTC test now checks `and dtc.tier == EvidenceTier.GATING`. |

### Success criteria

| Criterion | Status | Quoted Cowork result |
|---|---|---|
| COMLab | MET | “pytest comlab 1044 passed 5 skipped” |
| Wired | MET | “wired 209” |
| UI | MET | “ui 138” |
| v7 corpus and failure counts | MET | “v7 corpus 314 cases: failure counts unchanged” |
| Only the expected sibling score changes, with the verdict preserved | MET | “only change: CSV-120's MW-007 sibling score 1.0 -> 0.95 (verdict MF-001 unchanged)” |
| Register checks | MET | “register checks OK” |

### Findings

- **Missing VIN confidence can produce a numeric O₂ value where MW-007 should abstain.** With confidence omitted and `cylinder_count=6`, `vin_dna.get("confidence") != "NONE"` is true. The producer passes `cylinder_count_decoded=cylinders` while `vin_confidence=VinConfidence(str(vin_dna.get("confidence", "NONE")))` records confidence as `NONE`. At 3.5% O₂, the resolver then produces 18.0, which satisfies the O₂ gate.
- **P0315 alone leaves the DTC gate satisfied.** The updated description lists `P0300-P0314 and P0316 none_present GATING`. The evaluator uses `return not (expected & observed)`, so a case with only P0315 can still fire MW-007 if its other requirements are satisfied.

APPROVE WITH CORRECTIONS