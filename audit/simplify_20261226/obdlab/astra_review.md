## G1: NARROW — retain the recently-cleared safeguard

I reproduced **56/56 identical probes and 0/586 changed corpus results**, with zero new FALSE-HEALTHY verdicts.

The dead-code conclusion is too broad. `load_corpus.py:157` explicitly accepts `drive_cycles_since_clear`. The ledger’s T-AUD-1185 also explicitly excludes Gate 5 and assigns it to T-AUD-1181.

I replayed CASE-009 through the actual corpus loader, changing one existing CSV field at a time.

| Input | Baseline | G1 |
|---|---|---|
| `obd_drive_cycles_since_clear=0` | Abstain, NOT_ASSESSED | NF-001, green |
| `obd_throttle_pos_pct=95` | Abstain, NOT_ASSESSED | NF-001, green |

Both modes reproduced these changes. These are additional loader probes, outside the unchanged corpus. The form’s recently-cleared case O11a remains incorrectly green in both versions.

The 17-field reduction is real, from 32 to 15 fields. The offline `o2_failure_mode` reader already fails to find that field on the baseline COMLab mirror.

**Smaller removal:** retain Gate 5 and its enum, and separate the unused VE machinery and unread outputs from deletion of supported loader inputs. The reported 339 failures and 29 errors with compatibility substitutes remain unresolved.

## G2: NARROW — remove the fabricated lambda and replace the new numeric gate

The central cause is confirmed. The stated COMLab line references are imprecise. Line 233 is a comment. The decisive path includes the zone guards at `perception_contradiction.py:200–218` and the registry’s independent delta thresholds in `sensor_fault.json:19,67`.

My baseline detector trace measured:

| Probe | Emitted lambda | Delta | Era tolerance | Verdict |
|---|---:|---:|---:|---|
| O8f, O8g | 0.95 | −0.0573 | 0.10 | SF-001 |
| O8h | 1.05 | +0.0525 | 0.10 | SF-002 |

All three had `bias_verdict=None`. Suppressing the delta evidence alone removed those sensor verdicts.

The supplied patch reproduced all 56 O probes and 40 X probes. O6a–d became informational abstentions, O8a–i became NF-001, and the five wideband controls were unchanged.

**Safety measured independently**

| Mode | Moved | Right family | New FALSE-HEALTHY |
|---|---:|---:|---:|
| Basic | 22 | 238 → 236 | 0 |
| Full | 7 | 235 → 233 | 0 |

All 29 moves lost their synthetic lambda and acquired a zero perception delta. The report leaves several consequences unexplained, including EXP-N004 EF-001 → MF-002, CSV-128 SF-001 → CF-004, case_044 SF-002 → MF-001 in both modes, and eight transitions from abstention to an asserted verdict without changing fault code.

**Smaller removal tested:** I deleted the added `longft1` GATING row and required presence of the existing patched `o2_channel_fault` PID in NF-001 scoring. This reproduced **586/586 patched corpus records, 56/56 O probes and 40/40 X probes**. No-OBD and pending-code freeze-frame controls did not receive NF-001. The existing `_trims_contradict_health` already checks LTFT.

Two defects remain.

- `perception_contradiction.py:165–170` converts unknown lambda into delta `0.0`, displayed as `0.000`. This violates the skill’s unknown-state invariant.
- At 0.05 V with +12/+13 trims, LC-001 survives, but the complete returned result contains no outside-range sensor notice. The same omission occurs with the rich control.

**DISPUTE:** DENSO OW0078/79 supports the 0.1–0.9 V switching range. A single sample cannot establish a stuck sensor. Retain the range warning. A persistent-failure diagnosis from one sample is **NEEDS SOURCE**.

## G4: REFUTE — T-AUD-1172 is not closed

The exception removal works. The unhandled call is at `composition.py:233`, not line 237.

| Probe | Patched result |
|---|---|
| O4a, O4b, X4e, X4f | OPEN_LOOP internally, informational abstention |
| O4d, X4a, X4b, X4d | OBD_INPUT_OUT_OF_RANGE |
| X4c | NF-001 0.93 |

I also tested 6350 and 8000 rpm on Subaru, Citroën and BMW HIGH. All six returned structured refusals.

**The decisive failure remains.** T-AUD-1172 requires a result naming open loop. I searched every returned result component for O4a and O4b. Both contained **zero occurrences** of `open loop` or `OPEN_LOOP`. The mechanic receives “The readings match no known fault or healthy pattern.” The probe observes an internal gate that the result never communicates.

There is also a validation regression on the raw interface. With the existing −40 °C sensor-fault case and 1.5 V narrowband or 5.0 wideband input, baseline refuses the invalid channel. G4 bypasses normalization and returns an informational abstention. These values exceed the form limits, so this is a raw-interface finding.

Corpus results were **0/586 moved, zero new FALSE-HEALTHY**.

Deleting Physics_Gate_2 removes the disputed 80 °C assumption. The cited fuel-trim document supports withholding trim interpretation during open loop. It does not establish that every displayed trim becomes zero.

Keep the handler and the gate deletion, preserve validation before thermal suppression, and expose the existing OPEN_LOOP reason. T-AUD-1183 remains partial.

## G5: NARROW — approve trim unblocking only

The copied list at `analytics_preconditions.py:17–28` causes the trim suppression. The supplied O1b–d and O2a–b probes all use P0141. I independently tested P0161 and the entire 24-code removal across basic and BMW full modes.

| Status | Cases | Patched result |
|---|---:|---|
| Pending | 48 | VALID, LC-001 0.95 |
| Confirmed | 48 | VALID, SF-008 0.88 abstained |
| Permanent | 48 | VALID, SF-008 0.88 abstained |

P0131 continued blocking trims. Corpus results were **0/586 moved, zero new FALSE-HEALTHY**.

I established the previously unproven second cause. `fault_atlas_router.py:324–345` applies the O2_HISTORY family boost. For confirmed P0141, SF-008 rises from 0.86 to 0.96 internally, overtaking LC-001 at 0.95, despite measured perception delta −0.007251. Removing only that router boost in memory for the rear-code probes restored LC-001 0.95 for confirmed and permanent P0141 and P0161.

Deleting only P0141 and P0161 also reproduces the named member probes. The broader deletion has substantially better coverage after the additional 144 probes.

**DISPUTE:** Ford’s cited document, lines 4218–4223, identifies front sensors as primary fuel-control sensors and explicitly describes rear sensors participating in very-long-term trim. The patch’s categorical claim that rear codes say nothing about fuel control is too strong. Universal independence across all petrol architectures is **NEEDS SOURCE**.

## Other

- Reviewed clean clone `8f9e66cf` on `audit-T-AUD-fixes-20261211`. Applied each supplied diff independently in memory. All **2,930** baseline and patched corpus records matched their saved counterparts exactly.
- The duplicate-session risk is real. All 56 individual output files for each of G2, G4 and G5 were rewritten during the overlap. Their saved results nevertheless reproduced. The separate `s98` snapshots also agree on all accepted-group corpus records.
- **Unusable evidence:** `s20/g3c.diff` and `s20/p_gall.txt` are empty. `s20/sc_gall.txt` contains 49 import failures. Root `gall.json` mixes the combined tree with the live clone’s GASLab, invalidating `d_gall.txt` as combined proof. The separate `s98` combined run includes rejected G3 changes.
- Pytest was not rerun under the read-only review constraint. The report’s outstanding test failures and missing runs remain acceptance gaps.

The individual corpus measurements are reproducible. The proposed ledger closures overstate what the removals accomplish, particularly G1 and G4.

VERDICT: REJECT