## G1: REFUTE — incomplete removal and incorrectly attributed regression

I applied `d11844/g1.diff` in memory. All 52 form-probe outputs matched `m_g1.txt`. The reported examples reproduce, but the root-cause claim fails.

| Probe | Baseline | G1 |
|---|---|---|
| P2188 | Abstain | RM-001 1.00 |
| P0421 | Abstain | CF-001 1.00 |
| P0314 | Abstain | MF-001 1.00 |
| P2187, diluted | Abstain | VL-002 .75 abstained |
| PDF-HI-006 + P0141, basic | SF-001 1.00 | CF-001 .951 abstained |
| PDF-HI-006 + P0325, basic | SF-001 1.00 | CF-001 .951 abstained |

**T-AUD-1191 is reproducible.** The report missed the ledger's PDF-HI-006 example. P0137 reproduces it too. G1 fixes all three.

**T-AUD-1192 remains incomplete.** On the supplied rich five-gas fixture, in both modes, G1 gives P0171 → RM-004 .90 and P2187 → RM-001 1.00. `_ecu_reads_lean` at `integration_shim.py:1102` still reads literal P0171/P0174. Making that check consume the new family mapping changes P2187 to RM-004 .90. The duplicate owner survives.

**T-AUD-1196/1197 confirmed as contract defects.** I measured unsupported lean, thermal, misfire and ECU tags on the named circuit codes. G1 removes them. The existing permanent-code behavior survived my checks. The four historical patch markers lack independent proof of present harm.

**DISPUTE:** `REPORT.md:14-15` attributes CASE-010 to P0101 and the lean lift. `cases_petrol_v7.csv:58` contains **P0134**, upstream oxygen sensor inactivity (`SAE.md:1365`). Removing only `O2_HISTORY` from the baseline discriminator reproduced EL-001 .901. Restoring P0134's sensor-family mapping in G1 recovered SF-008 .88 abstained.

**Safety.** Independent v7 replay, 293 cases per mode, zero exceptions. Basic moved 0, full moved 1, new FALSE-HEALTHY 0 in both. Eleven additional confidence-only changes were omitted from the report.

**NEEDS SOURCE.** The .10 lift, treating different operating conditions as interchangeable evidence, and promoting P0010/P0013/P0020/P0023 actuator-circuit codes to cam-timing evidence. The latter contradicts G1's own exclusion of circuit codes (`g1.diff:432`, `SAE.md:1050-1075`).

**Smaller removal tested.** I retained the existing channel, removed unsupported mappings and coolant inference, and normalized aliases for matching and lean detection. The key member probes passed, PDF-HI-006 recovered, and all 586 v7 records remained identical to baseline. This avoids the demonstrated regression and makes the unrelated schema deletions unnecessary for these fixes.

## G3: NARROW — accept the demonstrated corrections, keep the broader causes open

I applied `d11844/g3.diff` independently. All 52 form-probe outputs matched `m_g3.txt`.

| Probe | Baseline | G3 |
|---|---|---|
| P0335/P0230, running, full | NS-005/004 .80 | Abstain |
| P0190, HC 120 | NS-004 .80 | Abstain |
| P0327 full / P0332 HC 120 | IF-002 .86 | Abstain |
| P0087, clean gas | RM-004 .85 | Abstain |
| P0128, CL | EF-003 .80 | Abstain |
| P0301 | MF-001 1.00, failed ignition component | MF-001 1.00, neutral checks |

The reciprocal gate at `integration_shim.py:2115`, DTC evidence rows and `misfire.json:9` are genuine deciding locations. The abstentions retain the code, although they do not explicitly name its circuit.

Three counterexamples prevent broader closure.

- **1190.** P0324 still gives IF-002 .86 in full mode. `SAE.md:1814` identifies a knock-control system error. Weak spark or pre-ignition remains **NEEDS SOURCE**.
- **1193.** Clean-gas P0087 correctly abstains on both HIGH Honda R18A2 and Opel A14NET. With rich gas and P0087 + P0171, both decoded `PORT_INJECTION` vehicles receive RM-004 .90, a direct-injection pump leak. `_hardware_gate` at `integration_shim.py:1827-1839` still admits them.
- **1200.** P0201, P0206 and P0128 + P0201 still give EF-003 .80 with live CL and zero trims. `ecu_fault.json:171-177` preserves the unsupported inference. An injector circuit code establishes neither disabled control nor frozen trims (`SAE.md:1477`).

**Safety.** Both modes moved exactly CSV-043, ECU-002, YAML-CSV43 and YAML-TC22 from EF-003 to `NOT_ASSESSED`, with zero new FALSE-HEALTHY. Two YAML cases have missing live trims, which `load_corpus.py:277-283` defaults to zero. Their readings cannot establish frozen trims.

**Smaller removal tested.** Keeping G3 but removing only P0128 from EF-003, retaining P0113/P0118, reproduced every saved member output and preserved all 586 baseline corpus records. This is a narrower correction for the demonstrated member, with the wider unsupported inference still open.

## Other

- Baseline confirmed at `8f9e66cf`, requested branch, clean workspace. Combined G1+G3 replay moved 4 basic and 5 full, zero new FALSE-HEALTHY, zero exceptions.
- **Session provenance risk.** `d11844/m_base.txt` is empty. Root `p_base.txt` belongs to a different 39-probe script. Root `g3.json` was written during the overlap, and root `work/g3.py` lacks the display-name edit present in `d11844/work/g3.py`. `d11844/base.json` and all four baseline test logs are byte-identical copies of the earlier root files. The shared `g1_dead.py` also matches byte-for-byte. Independent replay validates the final `r3_g1.json` and `r3_g3.json` verdict records.
- G1's actual diff is **+55/−940, net −885**, making both diffs together −908. The reported −742 is incorrect.
- The complete G1 COMLab log attributes all 14 collection errors to removed `DTCRoutingTag` symbols. The report's three missing-harness exceptions are unsupported by that log. I inspected the saved pytest results without rerunning file-writing suites.

VERDICT: REJECT