---
chunk_id: GASWIKI-05
title: "Fault Signature Atlas — Part A (Normal, Mixture, Misfire, Leak, Temp, Catalyst, Sample, Timing, O₂ Bias, Worn Engine)"
doc: GAS_WIKI
version: v2.0
summary: "Sixteen ChemicalSignature entities (7.1–7.16) as typed records: gas vector, DNA gate, match class, discriminator, cross-references. Timing entries carry the v2 RPM-differential refinements from research q7."
covers_v1_sections: ["7.1", "7.16"]
entities_defined: [FAULT_NORMAL_OPERATION, FAULT_RICH_MIXTURE, FAULT_LEAN_MIXTURE, FAULT_IGNITION_MISFIRE, FAULT_LEAN_MISFIRE, FAULT_RICH_MISFIRE, FAULT_EXHAUST_AIR_LEAK, FAULT_HIGH_COMBUSTION_TEMP, FAULT_CATALYST_NOT_LIGHTING_OFF, FAULT_CATALYST_OVERWHELMED, FAULT_SAMPLE_INVALID, FAULT_TIMING_OVER_ADVANCED, FAULT_TIMING_RETARDED, FAULT_O2_SENSOR_BIASED_LOW, FAULT_O2_SENSOR_BIASED_HIGH, FAULT_WORN_ENGINE]
related_chunks: [GASWIKI-04, GASWIKI-06A, GASWIKI-06B, GASWIKI-08]
sources: ["GAS_WIKI.md v1.0 §7.1–7.16", "research q7"]
node_type: "wiki"
lab: "gaslab"
module: "gaslab"
subsystem: "fault-atlas-core"
implements:
  - "labs/gaslab/gaslab/rule_engine.py"
  - "labs/gaslab/gaslab/resolution.py"
  - "labs/gaslab/gaslab/data/gas_lab_ontology.yaml"
consumers:
  - "comlab: labs/comlab/comlab/core/fault_atlas_router.py chemical_state routing"
  - "comlab: labs/comlab/comlab/analytics/power_loss_analytics.py gas_co/gas_hc/gas_o2"
drift_guards:
  - "labs/gaslab/tests/unit/test_rule_engine.py"
  - "labs/gaslab/tests/unit/test_rule_engine_reachability.py"
  - "labs/gaslab/tests/unit/test_resolution.py"
  - "labs/gaslab/tests/unit/test_validators.py"
tags: ["gaslab", "fault-atlas-core", "wiki"]
source: "labs/gaslab/wiki/05_fault_atlas_part_a.md"
---

# 5. Fault Signature Atlas — Part A

> **Chunk summary.** Sixteen `chemical_state` entities. Each is a typed record (gas vector + DNA gate + match class + discriminator + cross-refs). Numeric thresholds are normative; directional patterns are the lookup key. `match_class` feeds the confidence ceiling (→ CONCEPT_CONFIDENCE_CEILING, GASWIKI-10).

---

### FAULT_NORMAL_OPERATION — healthy idle {#FAULT_NORMAL_OPERATION}
- **chemical_state:** `NORMAL_OPERATION` · **dna_gate:** none · **match_class:** FALLBACK
- **gas_vector:** HC 0–35 ppm | CO 0–0.3 % | CO₂ 14.5–16 % | O₂ 0–0.5 % | NOₓ ≤ 50 ppm | λ 0.97–1.03
- Catalyst lit, mixture in window, triangle valid. Emitted by absence of any matching fault.

### FAULT_RICH_MIXTURE — too much fuel {#FAULT_RICH_MIXTURE}
- **chemical_state:** `RICH_MIXTURE` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector:** HC 50–350 ppm while CO < 3 %, 350–500 ppm at CO 3–5 % (no misfire; a steep HC rise above CO 3–4 % marks rich misfire) | CO **> 1.5 %** | CO₂ < 14 % (dry mass balance at λ < 0.955) | O₂ **< 0.5 %** | NOₓ very low | λ **< 0.97** `[T-AUD-968: 963-Q08]` (RULING_963, `external_research/RULING_963_20261215.md`)
- **discriminator:** triangle valid; CO and O₂ in pure seesaw (→ RULE_SEESAW). Causes: high fuel pressure, leaking injectors, dirty MAF over-reading, choke stuck closed, EVAP purge fault, faulty ECT.

### FAULT_LEAN_MIXTURE — too much air {#FAULT_LEAN_MIXTURE}
- **chemical_state:** `LEAN_MIXTURE` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector:** HC low (< 300 ppm) | CO **≤ 0.5 %** (0.1–0.45 % with a lit TWC, 0.5–0.9 % unlit; CO < 0.1 % misses closed-loop compensated leaks) | CO₂ ≤ 13.6 % (dry mass balance at O₂ 2.5 %, λ ≈ 1.13) | O₂ **> 2.5 %** | NOₓ very high under load | λ **> 1.05** `[T-AUD-968: 963-Q06]`
- **compensated vacuum leak (closed loop holds):** CO 0.1–0.45 %, O₂ 0.5–2.0 %, λ 1.00–1.05, positive fuel trims that fall at 2500 rpm; on MAP-sensed engines or a one-cylinder leak CO can be higher (RULING_963, `external_research/RULING_963_20261215.md`)
- **discriminator:** triangle valid, HC modest. If HC rises significantly, route to → FAULT_LEAN_MISFIRE.

### FAULT_IGNITION_MISFIRE — classic spark fault {#FAULT_IGNITION_MISFIRE}
- **chemical_state:** `IGNITION_MISFIRE` · **dna_gate:** none (cylinder math needs `cylinder_count`) · **match_class:** DEFINITIVE (via → RULE_MASKING)
- **gas_vector:** HC **> 1000 ppm** | CO 0–2.6 % (normal on a non-catalyst car; a closed-loop catalyst car often shows CO **up** as the ECU chases the O₂) | CO₂ **below the 14.5–15.5 % baseline** (10.9–13.3 % for one cylinder of 4–6; post-cat up to 15.4 %) | O₂ **> 3.0 %** | NOₓ **< 50 ppm** | λ ≥ 1.0 (false-lean) `[T-AUD-968: 963-Q09]` (RULING_963, `external_research/RULING_963_20261215.md`)
- **discriminator:** masking rule fires. `inferred_misfiring_cylinder_count ≈ round(O₂ / (21 / cylinder_count))`. Note `[v2: q6]`: ECU may chase the O₂ spike with up to 30–77 % added fuel — chemistry λ stays misfire-immune while perception swings; expect a large Δλ (→ CONCEPT_DIVERGENCE_MAGNITUDE).

### FAULT_LEAN_MISFIRE — mixture too thin to flame {#FAULT_LEAN_MISFIRE}
- **chemical_state:** `LEAN_MISFIRE` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector:** HC 200–600 ppm | CO **< 0.2 %** | CO₂ < 12 % | O₂ **> 4 %** | NOₓ variable | λ **> 1.15**
- **discriminator:** if NOₓ also high (> 500 ppm) suspect EGR failure or oil burning (chamber hot enough to make NOₓ despite lean).

### FAULT_RICH_MISFIRE — fuel dumped, partially burnt {#FAULT_RICH_MISFIRE}
- **chemical_state:** `RICH_MISFIRE` · **dna_gate:** none · **match_class:** DEFINITIVE (via → RULE_COLLISION)
- **gas_vector:** HC high (> 1000 ppm) | CO **> 0.5 %** (3–7.5 % for a global rich misfire; 0.5–1.5 % for a one-cylinder rich leak) | CO₂ low | O₂ **> 2.0 %** | NOₓ low | true λ < 1.0, but an **NDIR analyser can read λ 0.89–1.19** (NDIR HC reads 0.23–0.68 of FID, so the unburnt fuel is under-counted) — do not require analyser λ < 1.0 `[T-AUD-968: 963-Q10]` (RULING_963, `external_research/RULING_963_20261215.md`)
- **discriminator:** collision pattern (CO and O₂ both high). Triangle disambiguates: high O₂ with CO + CO₂ below about 15 % ⇒ ingress (→ FAULT_EXHAUST_AIR_LEAK); sum ≈ 15.5 % ⇒ rich misfire.

### FAULT_EXHAUST_AIR_LEAK — sample dilution {#FAULT_EXHAUST_AIR_LEAK}
- **chemical_state:** `EXHAUST_AIR_LEAK` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector (leak downstream of the O₂ sensor, trims near 0):** HC normal (0–100 ppm) | CO 0.0–0.5 %, or < 0.1 % when CO + CO₂ < 12 % (air dilution lowers CO) | CO₂ low | O₂ **> 2 %** | NOₓ low | λ falsely **> 1.05**
- **gas_vector (leak upstream of the O₂ sensor)** `[T-AUD-969: 963-Q14]`: the sensor sees the leak air, the ECU enriches (fuel trims **+10 to +25 %**) → CO **0.9–5.5 %** and O₂ **0.6–3.1 %** at the same time, CO₂ 9.9–14.2 %, HC normal to high (> 200–400 ppm once CO > 3–4 %), analyser λ **0.87–1.12 — either side of 1** (values by dry mass balance for engine λ 0.85–0.97 and 3–15 % leak air) (RULING_963, `external_research/RULING_963_20261215.md`). A published case (CO 5.6 %, HC 425 ppm, λ 0.91) fits this form.
- **discriminator:** high O₂ with CO + CO₂ below about 15 % (Bridge TSN 17), or a triangle sum > 17.5 %, is the smoking gun (air raises the sum; below 14 % the sample is invalid, not a leak: T-AUD-1164). λ reads lean because Brettschneider sees ambient O₂ dilution; air dilutes HC, CO and CO₂ alike (leak is downstream of combustion). **v2:** a physical leak and a sampling-apparatus leak look identical here — resolve via OBD STFT + probe occlusion (→ CONCEPT_LEAK_VS_SAMPLING, → TEST_PROBE_OCCLUSION).

### FAULT_HIGH_COMBUSTION_TEMP — EGR / cooling / over-advance {#FAULT_HIGH_COMBUSTION_TEMP}
- **chemical_state:** `HIGH_COMBUSTION_TEMP` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector:** HC normal | CO normal | CO₂ normal–high | O₂ normal | NOₓ **> 1000 ppm** under load | λ ≈ 1.0
- **discriminator:** all four "regular" gases look perfect — only NOₓ is off. Candidates: EGR blocked/stuck closed, coolant fault, timing over-advanced, lean under load.

### FAULT_CATALYST_NOT_LIGHTING_OFF — engine fine, cat cold / contaminated {#FAULT_CATALYST_NOT_LIGHTING_OFF}
- **chemical_state:** `CATALYST_NOT_LIGHTING_OFF` · **dna_gate:** `emissions.has_catalyst = true` · **match_class:** SPECIFIC
- **gas_vector:** HC 75–400 ppm | CO 0.5–2.0 % | CO₂ 12.5–14.7 % (stays > 12 %, 0.5–1.5 points below a working catalyst) | O₂ 0.3–1.7 % (tracks CO) | NOₓ normal | λ 0.98–1.02 (Brettschneider λ does not change with conversion) `[T-AUD-969: 963-Q13]` (RULING_963, `external_research/RULING_963_20261215.md`); the old HC 75–125 ppm came from one clean-engine chart
- **discriminator:** engine in stoich window; converter failing to oxidise the small HC/CO remainder. Confirm weak-vs-dead with the dual-idle test (→ TEST_DUAL_IDLE_CATALYST). Causes: thermal damage, oil-ash poisoning, coolant contamination, fracture, or not yet warm.

### FAULT_CATALYST_OVERWHELMED — system-wide failure {#FAULT_CATALYST_OVERWHELMED}
- **chemical_state:** `CATALYST_OVERWHELMED` · **dna_gate:** `emissions.has_catalyst = true` · **match_class:** SPECIFIC
- **gas_vector:** HC > 200 ppm | CO > 1.0 % | CO₂ < 12 % | O₂ variable | NOₓ > 500 ppm | λ variable
- **discriminator:** engine making more pollution than the cat can convert, even if the cat works. Treat as multi-fault — escalate to COMLab. CO₂ < 12 % points to an upstream combustion or dilution fault, not to the catalyst itself; a failed catalyst alone keeps CO₂ > 12 % (→ FAULT_CATALYST_NOT_LIGHTING_OFF) `[T-AUD-969: 963-Q13]`.

### FAULT_SAMPLE_INVALID — analyser cannot diagnose {#FAULT_SAMPLE_INVALID}
- **chemical_state:** `SAMPLE_INVALID` · **dna_gate:** none · **match_class:** DEFINITIVE (via → GATE_TRIANGLE)
- **discriminator:** triangle sum outside [14, 18]. Probe not seated, exhaust leak, analyser drift, water condensation, or ambient air. `sample_validity = INVALID` here, and also in (16, 18] when the sampling-leak signature holds with fuel trim ≤ 8 % (GAS_WIKI §4.4). Refuse to diagnose; instruct re-prime.

### FAULT_TIMING_OVER_ADVANCED — Over-Advanced Ignition Timing (spark firing too early) {#FAULT_TIMING_OVER_ADVANCED}
- **chemical_state:** `TIMING_OVER_ADVANCED` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector (idle):** HC slight increase (120–250 ppm) | CO slight (0.10–0.30 %) | CO₂ 13–16 % | O₂ 0–0.5 % | NOₓ 20–60 | λ 0.97–1.03 (closed loop holds λ)
- **gas_vector (2500 RPM, no load):** NOₓ 0–80 ppm with a lit TWC (engine-out NOₓ rises with advance; tailpipe NOₓ > 500 ppm needs road load or a failed TWC / lean fault), others near normal | λ ≈ 1.0–1.03 `[T-AUD-967: 963-Q02]`
- **discriminator** `[v2: q7]`: the signature is **RPM-dependent** — at idle thermal energy is low so NOₓ barely moves; under road load peak temps exceed ~1800 K (~1500 °C) and engine-out NOₓ spikes hard (a no-load 2500 rpm test with a lit TWC rarely shows it) while the closed loop holds λ ≈ 1.0 with normal MAP. Distinct from → FAULT_HIGH_COMBUSTION_TEMP by the clean idle and the NOₓ-only high-idle spike. Pinging often audible. Carbon deposits / head machining raise effective compression and mimic this. Distinct from the *cam*-timing family (→ FAULT_CAM_TIMING_ADVANCED, → FAULT_CAM_TIMING_RETARDED_MAP, → FAULT_CAM_TIMING_RETARDED_MAF, GASWIKI-06B), which show rough idle and a λ offset *at idle* rather than a clean idle with a NOₓ-only high-idle spike.

### FAULT_TIMING_RETARDED — Retarded Ignition Timing (spark firing too late) {#FAULT_TIMING_RETARDED}
- **chemical_state:** `TIMING_RETARDED` · **dna_gate:** none · **match_class:** SPECIFIC
- **gas_vector (idle):** HC **0–150 ppm** (falls or unchanged with moderate retard) | CO 0.0–0.3 % (closed loop; 0.5–2.0 % only open loop or MAP-rich) | CO₂ 14.5–15.5 % (no change) | O₂ **0–0.5 %** | NOₓ **0–5 ppm** | λ **0.97–1.03** (closed loop holds λ) `[T-AUD-967: 963-Q03]`
- **gas_vector (extreme retard, misfire):** HC > 300 ppm (to 1000+), O₂ up, CO₂ below 14 % — then the misfire rules decide
- **gas_vector (2500 RPM):** HC < 80 ppm (unchanged or lower) | CO₂ 14.5–15.5 % (unchanged; 9–11.5 % at λ ≈ 1 would need 5–9 % O₂ or CO) | NOₓ near zero | λ 0.97–1.03 `[T-AUD-967: 963-Q04]`
- **discriminator** `[v2: q7]`: late combustion continues into the exhaust stroke — peak temp and NOₓ collapse, EGT rises, cat/pipe run hot. The closed loop holds λ near 1 (0.97–1.03), so O₂ stays low and the calculated λ does not read lean (FirstFives; EPA Bozek, RULINGS W0464/GK0083). At a fixed air-fuel ratio spark retard **lowers** HC (more post-flame oxidation) until the misfire limit, and dry CO₂ does not move with timing (RULING_963 2026-12-15, `external_research/RULING_963_20261215.md`); the gas signature is weak: NOₓ near zero with otherwise near-normal gases and a hot exhaust. NOₓ stays near zero at both speeds. Check base timing, cam timing, CKP sensor. This is the *ignition*-retard signature; a mechanically retarded *cam* routes instead to → FAULT_CAM_TIMING_RETARDED_MAP (rich) or → FAULT_CAM_TIMING_RETARDED_MAF (lean) per the load-calc system (GASWIKI-06B).

### FAULT_O2_SENSOR_BIASED_LOW — sensor voltage biased low (signals false lean), ECU enriches {#FAULT_O2_SENSOR_BIASED_LOW}
- **chemical_state:** `O2_SENSOR_BIASED_LOW` · **dna_gate:** none · **match_class:** SPECIFIC (DEFINITIVE when → RULE_LAMBDA_MISMATCH fires)
- **gas_vector:** HC slight increase | CO **moderate–high increase** | CO₂ slight decrease | O₂ **low** | NOₓ slight decrease | λ(chem) **< 1.0 (rich)**
- **discriminator:** sensor signals more O₂ than present (low voltage, false lean); ECU enriches. Chemistry λ rich while ECU perceives lean — truth-vs-perception mismatch, positive fuel trims on scan tool. `[v2: q6]` expect Δλ ≈ 0.15–0.23 with CO frequently 5–8 %. Causes: contamination, ageing, heater-circuit failure. `[T-AUD-969: 963-Q16]` True false-lean in closed loop, by dry mass balance for λ 0.80–0.95: CO 1.8–7.6 %, CO₂ 10.3–14.1 %, O₂ 0–0.3 %, trims positive, rear O₂ steady high (0.75–0.90 V). An analyser λ above 1.0 (published case λ 1.25) cannot come from this fault: it is a real lean fault, dilution, or a sensor-polarity mix-up (RULING_963, `external_research/RULING_963_20261215.md`).
- **silicone-poisoning sub-case** `[v2.2: casesextra]`: Si from RTV sealant / silicone sprays / silicate coolant glazes the zirconia element: the poisoned sensor switches slowly (switch-rate < 8 / 10 s is out of specification), and the bias depends on the side it reaches (SAE 860478). **Exhaust side** (ingested silicone, the main path): silica on the sensing electrode filters O₂, the signal reads **high (false rich)**, the ECU leans the mixture, trims go negative and NOₓ rises → FAULT_O2_SENSOR_BIASED_HIGH. **Air-reference side** (external RTV or silicone sprays reaching the reference air): the signal reads **low or negative (false lean)**, the ECU enriches, trims go positive and the tailpipe runs rich while it sets a **lean DTC (P0171)** — a **negative δλ** (gas richer than OBD) → FAULT_O2_SENSOR_BIASED_LOW. The same agent then migrates to the cat → see → CONCEPT_CATALYST_POISONING_AGENTS (GASWIKI-07, Si row). Inspect the sensor tip for white/grey glassy deposit; the catalyst may already be thermally damaged. Source: `casesextra` Case 8.

### FAULT_O2_SENSOR_BIASED_HIGH — sensor voltage biased high (signals false rich), ECU leans out {#FAULT_O2_SENSOR_BIASED_HIGH}
- **chemical_state:** `O2_SENSOR_BIASED_HIGH` · **dna_gate:** none · **match_class:** SPECIFIC (DEFINITIVE when → RULE_LAMBDA_MISMATCH fires)
- **gas_vector:** HC slight increase | CO **low** | CO₂ slight decrease | O₂ slight increase | NOₓ slight increase | λ(chem) **> 1.0 (lean)**
- **discriminator:** opposite of biased-low. Chemistry λ lean while ECU perceives rich — negative fuel trims. Wiring ground offset can also shift sensor voltage high. Late-era wideband calibration-resistor damage can produce erratic large Δλ (0.12–0.18) `[v2: q6]`. `[T-AUD-969: 963-Q15]` True false-rich in closed loop, by dry mass balance for λ 1.05–1.33 (−5 to −25 % trim): CO 0–0.3 %, O₂ 1.1–5.5 %, CO₂ 11.3–14.6 %, NOₓ up, rear O₂ lean. A rich reading (published case λ 0.93, CO 2.2 %) does not fit: it is a sensor reporting a true rich mixture, open-loop default fuelling, or a polarity mix-up (RULING_963, `external_research/RULING_963_20261215.md`).

### FAULT_WORN_ENGINE — generalised mechanical wear {#FAULT_WORN_ENGINE}
- **chemical_state:** `WORN_ENGINE` · **dna_gate:** none · **match_class:** CATCH_ALL (mechanical-wear fallback)
- **gas_vector:** HC slight–moderate increase (150–300 ppm) | CO slight increase | CO₂ slight decrease (11–14.4 %, below the healthy 14.5–16 %; < 12 % = combustion problem — T-AUD-157, sourcing S04) | O₂ **slight increase (1–2 %)** | NOₓ no change/slight decrease | λ ≈ 1.0–1.03
- **discriminator:** worn rings/valve seals reduce compression and efficiency across all cylinders. **No RPM cleanup** (rules out valve seals) and **no high-idle spike** (rules out isolated piston-ring blow-by) — flat, lazy, inefficient at both speeds. Distinguish from oil burning by absence of λ mismatch / cat poisoning; from misfire by absence of a large O₂ spike. Routing detail → FAULT_POA_SIGNATURE discriminator (GASWIKI-06A).

## Graph relations (explicit)

**FAULT_NORMAL_OPERATION** INDICATES **NORMAL_OPERATION** — healthy idle, all gases in window
**FAULT_NORMAL_OPERATION** IS **FALLBACK** (match_class) — emitted by absence of any matching fault
**FAULT_RICH_MIXTURE** INDICATES **RICH_MIXTURE** — CO > 1.5 %, O₂ < 0.5 %, λ < 0.97
**FAULT_LEAN_MIXTURE** INDICATES **LEAN_MIXTURE** — CO ≤ 0.5 %, O₂ > 2.5 %, λ > 1.05
**FAULT_IGNITION_MISFIRE** INDICATES **IGNITION_MISFIRE** — HC > 1000, O₂ > 3.0 %, NOₓ < 50
**FAULT_IGNITION_MISFIRE** VERIFIED_BY **RULE_MASKING** (priority 85, DEFINITIVE)
**FAULT_LEAN_MISFIRE** INDICATES **LEAN_MISFIRE** — HC 200–600, CO < 0.2 %, O₂ > 4 %, λ > 1.15
**FAULT_RICH_MISFIRE** INDICATES **RICH_MISFIRE** — collision pattern (CO + O₂ both high, triangle ≈ 15.5 %)
**FAULT_RICH_MISFIRE** VERIFIED_BY **RULE_COLLISION** (priority 80, DEFINITIVE)
**FAULT_EXHAUST_AIR_LEAK** INDICATES **EXHAUST_AIR_LEAK** — triangle sum outside valid range, λ false-lean
**FAULT_EXHAUST_AIR_LEAK** DISAMBIGUATED_BY **CONCEPT_LEAK_VS_SAMPLING** and **TEST_PROBE_OCCLUSION**
**FAULT_HIGH_COMBUSTION_TEMP** INDICATES **HIGH_COMBUSTION_TEMP** — NOₓ > 1000 under load, all other gases normal
**FAULT_CATALYST_NOT_LIGHTING_OFF** INDICATES **CATALYST_NOT_LIGHTING_OFF** — HC 75–400, CO 0.5–2.0, weak conversion
**FAULT_CATALYST_NOT_LIGHTING_OFF** GATED_BY **emissions.has_catalyst = true**
**FAULT_CATALYST_NOT_LIGHTING_OFF** DISAMBIGUATED_BY **TEST_DUAL_IDLE_CATALYST** (weak vs dead)
**FAULT_CATALYST_OVERWHELMED** INDICATES **CATALYST_OVERWHELMED** — HC > 200, CO > 1.0, NOₓ > 500
**FAULT_CATALYST_OVERWHELMED** GATED_BY **emissions.has_catalyst = true**
**FAULT_CATALYST_OVERWHELMED** ROUTES_TO **COMLab** — multi-fault escalation
**FAULT_SAMPLE_INVALID** INDICATES **SAMPLE_INVALID** — triangle sum outside [14, 18]
**FAULT_SAMPLE_INVALID** VERIFIED_BY **GATE_TRIANGLE** (DEFINITIVE)
**FAULT_TIMING_OVER_ADVANCED** INDICATES **TIMING_OVER_ADVANCED** — clean idle; NOₓ 0–80 ppm at 2500 RPM no load with a lit TWC (tailpipe NOₓ > 500 ppm needs road load or a failed TWC)
**FAULT_TIMING_OVER_ADVANCED** DISAMBIGUATED_BY **RPM-dependence** — distinct from FAULT_HIGH_COMBUSTION_TEMP and CAM_TIMING_* family
**FAULT_TIMING_OVER_ADVANCED** CONSUMES **GasLabDnaView.cylinder_count** via `inferred_misfiring_cylinder_count`
**FAULT_TIMING_RETARDED** INDICATES **TIMING_RETARDED** — HC 0–150, NOₓ near zero, λ ≈ 1 (closed loop)
**FAULT_TIMING_RETARDED** DISAMBIGUATED_BY **ignition-retard** vs **cam-retard** (routes to CAM_TIMING_RETARDED_MAP/_MAF)
**FAULT_O2_SENSOR_BIASED_LOW** INDICATES **O2_SENSOR_BIASED_LOW** — λ(chem) rich, ECU perceives lean, Δλ ≈ 0.15–0.23
**FAULT_O2_SENSOR_BIASED_LOW** VERIFIED_BY **RULE_LAMBDA_MISMATCH** (DEFINITIVE when fires)
**FAULT_O2_SENSOR_BIASED_LOW** ROUTES_TO **CONCEPT_CATALYST_POISONING_AGENTS** (Si poisoning, GASWIKI-07)
**FAULT_O2_SENSOR_BIASED_HIGH** INDICATES **O2_SENSOR_BIASED_HIGH** — λ(chem) lean, ECU perceives rich
**FAULT_O2_SENSOR_BIASED_HIGH** VERIFIED_BY **RULE_LAMBDA_MISMATCH** (DEFINITIVE when fires)
**FAULT_WORN_ENGINE** INDICATES **WORN_ENGINE** — flat, lazy at both speeds, no RPM cleanup, no O₂ spike
**FAULT_WORN_ENGINE** IS **CATCH_ALL** (match_class) — mechanical-wear fallback
**FAULT_WORN_ENGINE** DISAMBIGUATED_BY **FAULT_POA_SIGNATURE** (GASWIKI-06A)
**match_class** GATED_BY **CONCEPT_CONFIDENCE_CEILING** (GASWIKI-10) — FALLBACK → LOW, SPECIFIC → MEDIUM, DEFINITIVE → HIGH

## Core Entities

- **FAULT_NORMAL_OPERATION** — `NORMAL_OPERATION`, FALLBACK. HC 0–35, CO 0–0.3 %, CO₂ 14.5–16 %, O₂ 0–0.5 %, NOₓ ≤ 50, λ 0.97–1.03. Consumer: `rule_engine.classify` (default output).
- **FAULT_RICH_MIXTURE** — `RICH_MIXTURE`, SPECIFIC. CO > 1.5 %, O₂ < 0.5 %, λ < 0.97. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_LEAN_MIXTURE** — `LEAN_MIXTURE`, SPECIFIC. CO ≤ 0.5 %, O₂ > 2.5 %, λ > 1.05. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_IGNITION_MISFIRE** — `IGNITION_MISFIRE`, DEFINITIVE (via RULE_MASKING). HC > 1000, O₂ > 3.0 %, NOₓ < 50. Consumer: `rule_engine._definitive_match` (priority 85).
- **FAULT_LEAN_MISFIRE** — `LEAN_MISFIRE`, SPECIFIC. HC 200–600, CO < 0.2 %, O₂ > 4 %, λ > 1.15. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_RICH_MISFIRE** — `RICH_MISFIRE`, DEFINITIVE (via RULE_COLLISION). CO+O₂ both high, triangle ≈ 15 %. Consumer: `rule_engine._definitive_match` (priority 80).
- **FAULT_EXHAUST_AIR_LEAK** — `EXHAUST_AIR_LEAK`, SPECIFIC. Triangle inside [14,18] (air raises O₂ as it lowers CO+CO₂), O₂ high, HC/CO normal. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_HIGH_COMBUSTION_TEMP** — `HIGH_COMBUSTION_TEMP`, SPECIFIC. NOₓ > 1000 under load, all other gases normal. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_CATALYST_NOT_LIGHTING_OFF** — `CATALYST_NOT_LIGHTING_OFF`, SPECIFIC. HC 75–400, CO 0.5–2.0, λ ≈ 1.0. Gated by `has_catalyst`. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_CATALYST_OVERWHELMED** — `CATALYST_OVERWHELMED`, SPECIFIC. Multi-fault escalation to COMLab. Gated by `has_catalyst`. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_SAMPLE_INVALID** — `SAMPLE_INVALID`, DEFINITIVE (via GATE_TRIANGLE). Triangle sum outside [14,18]. Consumer: `gaslab.validity_gates.sample_validity`.
- **FAULT_TIMING_OVER_ADVANCED** — `TIMING_OVER_ADVANCED`, SPECIFIC. Clean idle; NOₓ 0–80 ppm at 2500 RPM no load with a lit TWC. RPM-dependent; distinct from CAM_TIMING_* family. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_TIMING_RETARDED** — `TIMING_RETARDED`, SPECIFIC. HC 0–150, NOₓ near zero, λ ≈ 1 (closed loop). Ignition-retard; distinct from cam-retard. Consumer: `rule_engine._matching_fault_candidates`.
- **FAULT_O2_SENSOR_BIASED_LOW** — `O2_SENSOR_BIASED_LOW`, SPECIFIC→DEFINITIVE (via RULE_LAMBDA_MISMATCH). λ(chem) rich, ECU lean, Δλ 0.15–0.23. Consumer: `rule_engine._definitive_match`.
- **FAULT_O2_SENSOR_BIASED_HIGH** — `O2_SENSOR_BIASED_HIGH`, SPECIFIC→DEFINITIVE (via RULE_LAMBDA_MISMATCH). λ(chem) lean, ECU rich. Consumer: `rule_engine._definitive_match`.
- **FAULT_WORN_ENGINE** — `WORN_ENGINE`, CATCH_ALL. Flat lazy at both speeds, no RPM cleanup. Consumer: `rule_engine._candidate_rank` (last-ranked fallback).
