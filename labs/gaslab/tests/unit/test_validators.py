"""Validation suite tests for GASLab — T-P5-1 + T-P6-0.

Six tests covering collision audit, masking-rule override, boundary
permutation, wiki-drift guard, DNA-gate count, and 30-value coverage.
Source: ``GasLabIteration §5``.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from gaslab.audits import find_uncovered_overlaps, parse_vocabulary_thresholds
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import find_overlaps
from gaslab.rule_engine import classify
from tests.fixtures.synthetic_grid import boundary_grid, iter_edge_probes


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.fixture(scope="module")
def vocab_thresholds() -> dict[str, dict[str, dict[str, float]]]:
    vocab_path = (
        Path(__file__).resolve().parent.parent.parent / "docs" / "GAS_VOCABULARY.md"
    )
    return parse_vocabulary_thresholds(vocab_path)


def _dna(**overrides: object) -> GasLabDnaView:
    """Build a minimal valid ``GasLabDnaView`` with optional overrides."""
    defaults: dict[str, object] = dict(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="NON_GDI",
        induction_type="NA",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    defaults.update(overrides)
    return GasLabDnaView(**defaults)  # type: ignore[arg-type]


def _fault_probe_readings(ontology: dict) -> list[tuple[str, GasReading]]:
    """Generate probe readings for each fault signature in the ontology.

    Returns (fault_name, GasReading) pairs at three positions within each
    fault's signature: midpoint, min-corner (all mins), and max-corner
    (all maxes).  At least one of these typically falls outside competing
    faults' bounds.  SAMPLE_INVALID is excluded.
    """
    faults = ontology.get("faults", {})
    result: list[tuple[str, GasReading]] = []
    for name, entry in faults.items():
        if name == "SAMPLE_INVALID":
            continue
        sig = entry.get("signature")
        if sig is None:
            continue

        def _round(val: float) -> int:
            return int(round(val))

        hc_min = int(sig["hc"]["min"])
        hc_max = int(sig["hc"]["max"])
        co_min = sig["co"]["min"]
        co_max = sig["co"]["max"]
        co2_min = sig["co2"]["min"]
        co2_max = sig["co2"]["max"]
        o2_min = sig["o2"]["min"]
        o2_max = sig["o2"]["max"]
        nox_min = int(sig["nox"]["min"])
        nox_max = int(sig["nox"]["max"])

        # Midpoint
        result.append((
            name,
            GasReading(
                hc=_round((hc_min + hc_max) / 2),
                co=(co_min + co_max) / 2,
                co2=(co2_min + co2_max) / 2,
                o2=(o2_min + o2_max) / 2,
                nox=_round((nox_min + nox_max) / 2),
            ),
        ))
        # Min-corner (offset by 1 unit to stay inside bound when min=0)
        result.append((
            name,
            GasReading(
                hc=hc_min + 1 if hc_min == 0 and hc_max > 1 else max(hc_min, 1),
                co=co_min + 0.01 if co_min == 0.0 and co_max > 0.01 else max(co_min, 0.01),
                co2=co2_min + 0.1 if co2_min == 0.0 and co2_max > 0.1 else max(co2_min, 0.1),
                o2=o2_min + 0.1 if o2_min == 0.0 and o2_max > 0.1 else max(o2_min, 0.1),
                nox=nox_min + 1 if nox_min == 0 and nox_max > 1 else max(nox_min, 1),
            ),
        ))
        # Max-corner (clamp to analyser envelope)
        result.append((
            name,
            GasReading(
                hc=min(hc_max, 20000),
                co=min(co_max, 15.0),
                co2=min(co2_max, 22.0),
                o2=min(o2_max, 22.0),
                nox=min(nox_max, 5000),
            ),
        ))

    return result


def _specificity(name: str, faults: dict) -> float:
    """Total width of a fault's signature ranges — lower is more specific."""
    sig = faults[name]["signature"]
    return sum(
        sig[g]["max"] - sig[g]["min"]
        for g in ("hc", "co", "co2", "o2", "nox", "lambda")
    )


# ---------------------------------------------------------------------------
# 1. Collision audit
# ---------------------------------------------------------------------------


def test_collision_audit_no_unresolved_overlaps(ontology: dict) -> None:
    """Every overlapping fault pair has a resolution path.

    Resolution can be an explicit ``differentiator_edges`` list, a
    ``dna_gate`` field, or a meaningful specificity gap (≥ 25 % narrower).
    Catch-all faults (VVT_FAILURE, EVAP_CANISTER_SATURATED,
    POA_SIGNATURE, SAMPLE_INVALID) are exempt — their wide signatures
    are intentional and the resolution gap is tracked as T-P3-1b.
    """
    CATCH_ALL_EXEMPT = {
        "VVT_FAILURE", "EVAP_CANISTER_SATURATED",
        "POA_SIGNATURE", "SAMPLE_INVALID",
        "INCOMPLETE_OXIDATION",
    }
    # Pairs resolved by reasoning-grammar priority, not differentiators.
    REASONING_RESOLVED: set[tuple[str, str]] = {
        ("LEAN_MISFIRE", "LEAN_MIXTURE"),     # priority 60 vs 70
        ("RICH_MISFIRE", "CAM_TIMING_RETARDED_MAF"),  # cam-timing rule (priority 82) fires before collision (priority 80)
        ("IGNITION_MISFIRE", "INCOMPLETE_COMBUSTION"),  # masking rule (HC>1000, O2>3%, NOx<50) → IGNITION_MISFIRE override; below thresholds → INCOMPLETE_COMBUSTION
        ("INCOMPLETE_COMBUSTION", "RICH_MISFIRE"),  # collision rule: CO>0.45 + O2>2% → RICH_MISFIRE; O2<2% → INCOMPLETE_COMBUSTION
        ("COOLANT_LEAK_INTERNAL", "IGNITION_MISFIRE"),  # coolant rule (pri-87) fires before masking (pri-85); block_test gate
        ("COOLANT_LEAK_INTERNAL", "INCOMPLETE_COMBUSTION"),  # coolant rule (pri-87) fires before bound matching; block_test gate
        ("COOLANT_LEAK_INTERNAL", "RICH_MISFIRE"),  # T-AUD-974: coolant rule (pri-87) fires before collision; block_test gate
        ("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN"),  # T-AUD-934: rule_engine._definitive_match coolant rule (pri-87: co2<=12, hc>=200, block_test_passed) fires before bound matching; _matching_fault_candidates skips COOLANT_LEAK_INTERNAL when block_test_passed=False
        ("IGNITION_MISFIRE", "RICH_MISFIRE"),  # T-AUD-974 R3: masking (co <= IGNITION co max 2.6) → IGNITION; above it collision → RICH
        ("EGR_STUCK_OPEN", "IGNITION_MISFIRE"),  # T-AUD-934: rule_engine._definitive_match masking rule (pri-85: hc>1000, o2>3%, nox<50, co<=2.6) fires before bound matching across the overlap interior (EGR co max 2.5<=2.6); on the faces hc == 1000, o2 == 3.0, nox == 50 masking does not fire and _candidate_rank gives IGNITION_MISFIRE (Cowork review correction)
        ("CATALYST_OVERWHELMED", "EXHAUST_AIR_LEAK_UPSTREAM"),  # T-AUD-973: rule_engine._definitive_match fires on fuel_trim >= +10 % (and hc <= rich_ndir_hc_min); _matching_fault_candidates skips EXHAUST_AIR_LEAK_UPSTREAM otherwise
        ("EXHAUST_AIR_LEAK_UPSTREAM", "GDI_INTAKE_VALVE_CARBON"),  # T-AUD-973: rule_engine._definitive_match fires on fuel_trim >= +10 % (and hc <= rich_ndir_hc_min); _matching_fault_candidates skips EXHAUST_AIR_LEAK_UPSTREAM otherwise
    }
    # Near-identical specificity (ratio ≥ 0.98) — these three faults share
    # very similar tailpipe signatures.  Technicians distinguish them via
    # cylinder-contribution test, O2 sensor voltage, and RPM-differential.
    # Tracked as T-P5-1b: needs differentiator_edges review.
    KNOWN_NEAR_IDENTICAL: set[tuple[str, str]] = {
        ("FLAT_CAMSHAFT", "O2_SENSOR_BIASED_LOW"),
        ("FLAT_CAMSHAFT", "WORN_PISTON_RINGS"),
        ("O2_SENSOR_BIASED_LOW", "WORN_PISTON_RINGS"),
    }
    # DTC-gated faults (requires_dtc: true, today EGR_DILUTION_MISFIRE) cannot collide at
    # classification: rule_engine._matching_fault_candidates never matches them, and gaslab v1
    # has no DTC input (GASWIKI-06B §FAULT_EGR_DILUTION_MISFIRE). T-AUD-506.
    dtc_gated = {
        name for name, entry in ontology.get("faults", {}).items() if entry.get("requires_dtc")
    }

    uncovered = find_uncovered_overlaps(ontology)
    truly_unresolved: list[tuple[str, str]] = []
    faults = ontology.get("faults", {})

    for name_a, name_b in uncovered:
        if name_a in CATCH_ALL_EXEMPT or name_b in CATCH_ALL_EXEMPT:
            continue
        pair = (name_a, name_b) if name_a < name_b else (name_b, name_a)
        if name_a in dtc_gated or name_b in dtc_gated:
            continue
        if pair in REASONING_RESOLVED or pair in KNOWN_NEAR_IDENTICAL:
            continue
        spec_a = _specificity(name_a, faults)
        spec_b = _specificity(name_b, faults)
        ratio = min(spec_a, spec_b) / max(spec_a, spec_b) if max(spec_a, spec_b) > 0 else 1.0
        if ratio >= 0.95:
            truly_unresolved.append((name_a, name_b))

    # T-AUD-835 (673 D15): a one-sided or shared gate no longer hides a pair. These pairs surfaced; each pair's
    # gate passes on some vehicle where both survive. Resolution (a differentiator edge or a reasoned entry) is owed
    # in row T-AUD-934. Exact match: a new pair fails here, and a resolved pair must leave this set.
    # T-AUD-972: R1 widened CATALYST_NOT_LIGHTING_OFF (963-Q13); the specificity gap (ratio 0.36 < 0.95) resolves
    # its TIMING_RETARDED pair, so that pair left this set.
    gate_exposed_t_aud_934 = {
        # T-AUD-1030 (C, correction C1): outside collision/cam rules, resolution.apply_differentiators decides
        # idle-only (reading_high None/INVALID), the closed-loop band (lambda<=1.03, o2<=1.5), and non-clearing
        # 2500 RPM readings (_deposit_misfire_cleared drops GDI_INTAKE_VALVE_CARBON), plus clearing 2500 RPM
        # readings where the catalyst dual-idle block drops CATALYST_OVERWHELMED. A positive-volume corner stays
        # open and is decided only by _candidate_rank (ratio 0.977): idle in the overlap box and deposit band
        # (lambda>1.03 or o2>1.5, not caught by collision/cam rules), VALID reading_high with lambda_high in
        # [0.97, 1.03] and hc_high < hc and o2_high < o2 (resolution.py:166-170), and the catalyst block keeping
        # CATALYST_OVERWHELMED via high_is_overwhelmed (resolution.py:612-619) or has_dead_both (resolution.py:637-653, 665).
        ("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON"),
        ("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION"),
        # T-AUD-974: the RICH_MISFIRE co min 0.5 meets the EGR_STUCK_OPEN co band. T-AUD-982: EGR co max 2.5
        # (963-Q18); above co 0.5 EGR needs a normalising 2500 RPM reading and gives way to RICH_MISFIRE at
        # HC > rich_ndir_hc_min (R4). The co == 0.5 face and HC <= rich_ndir_hc_min stay open.
        ("EGR_STUCK_OPEN", "RICH_MISFIRE"),
        ("HIGH_COMBUSTION_TEMP", "TIMING_OVER_ADVANCED"),
    }
    assert set(truly_unresolved) == gate_exposed_t_aud_934, (
        f"{len(truly_unresolved)} overlapping pairs have no resolution path "
        f"(specificity ratio ≥ 0.95). "
        f"Add differentiator_edges or dna_gate. Pairs: {truly_unresolved}"
    )


# ---------------------------------------------------------------------------
# 2. Masking-rule override
# ---------------------------------------------------------------------------


def test_masking_rule_overrides_all_lean_misfires(ontology: dict) -> None:
    """Synthetic inputs matching misfire signatures resolve to misfire labels.

    Per ``GAS_WIKI §8.4``, the masking rule must override any LEAN verdict
    for IGNITION_MISFIRE patterns.  LEAN_MISFIRE and RICH_MISFIRE should
    resolve via bound matching, never to LEAN_MIXTURE or RICH_MIXTURE.
    """
    dna = _dna()
    engine_state = EngineStateBucket.STABILIZED_IDLE

    # IGNITION_MISFIRE pattern — masking rule fires
    # wiki: GAS_WIKI §7.4 — hc > 1000, o2 > 3.0, nox < 50
    reading_ign = GasReading(
        hc=1500, co=0.2, co2=10.0, o2=5.0, nox=25,
    )
    chem_ign, _ = classify(reading_ign, dna, engine_state, ontology)
    assert chem_ign == ChemicalSignature.IGNITION_MISFIRE, (
        f"Masking rule should produce IGNITION_MISFIRE, got {chem_ign}"
    )

    # LEAN_MISFIRE pattern — wiki: GAS_WIKI §7.5
    reading_lm = GasReading(
        hc=400, co=0.15, co2=12.0, o2=5.0, nox=500,
    )
    chem_lm, _ = classify(reading_lm, dna, engine_state, ontology)
    assert chem_lm == ChemicalSignature.LEAN_MISFIRE, (
        f"Bound matching should produce LEAN_MISFIRE, got {chem_lm}"
    )

    # RICH_MISFIRE pattern — wiki: GASWIKI-05 FAULT_RICH_MISFIRE (HC high, CO > 1.0 %, O2 > 2.0 %, lambda 0.923 < 1.0)
    reading_rm = GasReading(
        hc=500, co=5.0, co2=8.8, o2=2.2, nox=50,
    )
    chem_rm, _ = classify(reading_rm, dna, engine_state, ontology)
    assert chem_rm == ChemicalSignature.RICH_MISFIRE, (
        f"Collision rule should produce RICH_MISFIRE, got {chem_rm}"
    )


# ---------------------------------------------------------------------------
# 3. Boundary permutation — no orphans
# ---------------------------------------------------------------------------


def test_boundary_permutation_no_orphans(ontology: dict) -> None:
    """Every grid point produces a valid chemical_state.

    Iterates the full 5-D boundary grid (HC × CO × CO₂ × O₂ × NOₓ) and
    asserts that every point resolves to a concrete ``ChemicalSignature``
    value — never an uncaught exception, never an empty string.
    ``SAMPLE_INVALID`` is a valid outcome (triangle gate halts evaluation).
    """
    dna = _dna()
    engine_state = EngineStateBucket.STABILIZED_IDLE
    failures: list[tuple[GasReading, str]] = []

    for reading in boundary_grid():
        try:
            chem, _ = classify(reading, dna, engine_state, ontology)
        except Exception as exc:
            failures.append((reading, f"exception: {exc}"))
            continue
        if not isinstance(chem, ChemicalSignature):
            failures.append((reading, f"unexpected type: {type(chem).__name__}"))
            continue
        if chem.value == "":
            failures.append((reading, "empty string chemical_state"))
            continue

    assert failures == [], (
        f"{len(failures)} grid points failed to resolve. "
        f"First 5: {failures[:5]}"
    )


# ---------------------------------------------------------------------------
# 4. Wiki-drift guard
# ---------------------------------------------------------------------------


def test_wiki_drift_thresholds_match_vocab(
    ontology: dict, vocab_thresholds: dict[str, dict[str, dict[str, float]]]
) -> None:
    """Key ontology thresholds match the source-of-truth in GAS_VOCABULARY §10.

    This test verifies two things:
    1. The vocabulary §10 markdown YAML blocks are parseable with all 7 gas
       sections present (structural integrity check).
    2. The ontology's reasoning grammar and validity gate thresholds match
       the vocabulary anchor values they cite.  If these drift, the rule
       engine is out of sync with the wiki.
    """
    # --- Structural: all 7 gas sections present ---
    expected_gases = {"hc", "co", "co2", "o2", "nox", "volumetric_sum", "lambda"}
    assert set(vocab_thresholds.keys()) == expected_gases, (
        f"Vocabulary gases mismatch: {set(vocab_thresholds.keys())}"
    )
    for gas_key in expected_gases:
        tiers = vocab_thresholds[gas_key]
        assert tiers, f"No thresholds found for {gas_key} in §10"

    # --- Reasoning grammar anchor checks ---
    # These are the executable thresholds the rule engine reads from the
    # ontology.  They must match the vocabulary tier values exactly.

    # Masking rule thresholds — wiki: GAS_WIKI §8.4
    masking = ontology["reasoning_grammar"]["masking_rule"]
    assert masking["hc_threshold"] == vocab_thresholds["hc"]["ignition_misfire_floor"]["min"], (
        f"Masking hc_threshold {masking['hc_threshold']} != "
        f"vocab ignition_misfire_floor {vocab_thresholds['hc']['ignition_misfire_floor']['min']}"
    )
    assert masking["nox_threshold"] == vocab_thresholds["nox"]["misfire_suppression"]["max"], (
        f"Masking nox_threshold {masking['nox_threshold']} != "
        f"vocab misfire_suppression {vocab_thresholds['nox']['misfire_suppression']['max']}"
    )

    # Collision rule — wiki: GAS_WIKI §8.5
    collision = ontology["reasoning_grammar"]["collision_rule"]
    assert collision["co_tier_max"] == vocab_thresholds["co"]["normal_with_cat"]["max"], (
        f"Collision co_tier_max {collision['co_tier_max']} != "
        f"vocab normal_with_cat max {vocab_thresholds['co']['normal_with_cat']['max']}"
    )

    # Validity gates — wiki: GAS_WIKI §6
    gates = ontology["validity_gates"]
    tri = gates["exhaust_gas_triangle"]
    vol = vocab_thresholds["volumetric_sum"]

    assert tri["sum_valid_min"] == vol["borderline_low"]["min"], (
        f"Triangle sum_valid_min {tri['sum_valid_min']} != "
        f"vocab borderline_low min {vol['borderline_low']['min']}"
    )
    assert tri["sum_valid_max"] == vol["normal"]["max"], (
        f"Triangle sum_valid_max {tri['sum_valid_max']} != "
        f"vocab normal max {vol['normal']['max']}"
    )
    assert tri["sum_external_o2_max"] == vol["external_o2_suspect"]["max"], (
        f"Triangle sum_external_o2_max {tri['sum_external_o2_max']} != "
        f"vocab external_o2_suspect max {vol['external_o2_suspect']['max']}"
    )

    # Dilution screen co_plus_co2_floor (6.0) is CO+CO₂ only, not
    # CO+CO₂+O₂ — it does not correspond to a volumetric_sum tier.
    # The value derives from GAS_WIKI §6.2 and is cross-checked
    # against the ontology's own citation chain, not §10.6 directly.
    dil = gates["dilution_screen"]
    assert dil["co_plus_co2_floor"] == 6.0, (
        f"Dilution co_plus_co2_floor drifted: {dil['co_plus_co2_floor']}"
    )


# ---------------------------------------------------------------------------
# 5. DNA-gate count — matches wiki §3.1
# ---------------------------------------------------------------------------


def test_dna_gate_count_matches_wiki() -> None:
    """Ontology ``dna_gate`` count matches ``GAS_VOCABULARY §3.1`` (6 gates).

    Closes the T-P2-2 spec drift where the task file said "7 DNA-gated
    values" but the canonical wiki table lists exactly 6 non-\"none\" gates.
    """
    import re

    repo_root = Path(__file__).resolve().parent.parent.parent

    # Count dna_gate keys in ontology
    ontology = load_ontology()
    ontology_gate_count = sum(
        1 for entry in ontology["faults"].values() if "dna_gate" in entry
    )

    # Parse GAS_VOCABULARY §3.1 table for non-"none" gate rows
    vocab_path = repo_root / "docs" / "GAS_VOCABULARY.md"
    text = vocab_path.read_text(encoding="utf-8")

    m = re.search(
        r"### 3\.1 Per-value DNA gate summary\n\n(.*?)(?=\n---|\n## |\Z)",
        text,
        re.DOTALL,
    )
    assert m is not None, "Could not locate §3.1 table in GAS_VOCABULARY.md"
    section = m.group(1)

    wiki_gate_count = 0
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if "---" in stripped:
            continue
        if "DNA gate (must be true to emit)" in stripped:
            continue
        cells = [c.strip() for c in stripped.split("|")]
        if len(cells) >= 4:
            gate_cell = cells[2]
            if gate_cell and not gate_cell.lower().startswith("none"):
                wiki_gate_count += 1

    # EGR_DILUTION_MISFIRE uses requires_dtc (not dna_gate) — wiki table
    # lists it as a DNA gate but the ontology represents it differently.
    # This is a known gap; the wiki count (7) is one ahead of ontology (6).
    if ontology_gate_count != wiki_gate_count:
        assert ontology_gate_count == 6 and wiki_gate_count == 7, (
            f"Unexpected gap: ontology={ontology_gate_count}, wiki={wiki_gate_count}"
        )
    else:
        assert ontology_gate_count == 6, (
            f"Expected 6 DNA gates per GAS_VOCABULARY §3.1, "
            f"got {ontology_gate_count}"
        )


# ---------------------------------------------------------------------------
# 6. ChemicalSignature 30-value coverage
# ---------------------------------------------------------------------------


def test_chemical_signature_30_values_emit(ontology: dict) -> None:
    """All 30 ChemicalSignature values appear in the verdict set.

    Uses three probe sources:
    1. Boundary-permutation grid (coarse coverage of analyser envelope).
    2. Midpoint + min/max-corner fault probes per ontology signature.
    3. Hand-tuned edge probes for four hard-to-reach signatures whose
       boxes are near-subsets of narrower competitors (see
       ``iter_edge_probes()`` in ``tests/fixtures/synthetic_grid.py``).

    Gaps closed by T-P6-3 (CAM_TIMING_RETARDED_MAF via cam-timing rule),
    T-P6-5 (rpm_differential via engine_state), and T-P6-6 (four
    edge probes for FLAT_CAMSHAFT, VRDR, WORN_ENGINE, WORN_VALVE_SEALS).
    Final slack: 0 — all 31 values must appear.
    """
    dna_default = _dna()
    dna_gated = _dna(
        fuel_delivery_type="GDI",
        egr_equipped=True,
        has_catalyst=True,
    )
    engine_state = EngineStateBucket.STABILIZED_IDLE
    seen: set[str] = set()

    # 1. Boundary grid — coarse coverage of the analyser envelope
    for reading in boundary_grid():
        for dna in (dna_default, dna_gated):
            chem, _ = classify(reading, dna, engine_state, ontology)
            seen.add(chem.value)

    # 2. Targeted probe readings — midpoint + min/max corners per fault
    for fault_name, reading in _fault_probe_readings(ontology):
        # Pick the DNA view that satisfies this fault's gates
        entry = ontology["faults"][fault_name]
        dna_gate = entry.get("dna_gate", {})
        if dna_gate.get("field") == "fuel_delivery_type":
            dna = dna_gated if dna_gate.get("value") == "GDI" else dna_default
        elif dna_gate.get("field") == "emissions.egr_equipped":
            dna = dna_gated  # has egr_equipped=True
        elif dna_gate.get("field") == "emissions.has_catalyst":
            dna = dna_gated  # has has_catalyst=True
        else:
            dna = dna_default

        chem, _ = classify(reading, dna, engine_state, ontology)
        seen.add(chem.value)

    # 3. Manual edge probes for faults whose signatures are subsets of
    #    narrower competitors.  Each reading sits just outside the
    #    narrower competitors' bounds so only the target fault matches.
    _MANUAL_PROBES: dict[str, GasReading] = {
        # FLAT_CAMSHAFT: escape NORMAL_OPERATION (hc > 35), TIMING_RETARDED
        # (nox > 50), O2_SENSOR_BIASED_LOW (co < 0.5), WORN_PISTON_RINGS
        # (co2 < 14.5).  wiki: GAS_WIKI §7.17
        "FLAT_CAMSHAFT": GasReading(
            hc=50, co=0.3, co2=13.5, o2=0.2, nox=75,
        ),
        # VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: escape RICH_MIXTURE (hc > 500, T-AUD-971).
        # hc=600 is above RICH_MIXTURE's max.  wiki: GAS_WIKI §7.19
        "VACUUM_REGULATOR_DIAPHRAGM_RUPTURE": GasReading(
            hc=600, co=5.0, co2=9.0, o2=0.2, nox=25,
        ),
        # WORN_ENGINE: escape FLAT_CAMSHAFT + WORN_VALVE_SEALS (hc > 250).
        # hc=260 is above both.  wiki: GAS_WIKI §7.16
        "WORN_ENGINE": GasReading(
            hc=260, co=0.15, co2=14.0, o2=0.3, nox=75,
        ),
        # CAM_TIMING_RETARDED_MAF: escape masking rule (nox >= 50) and collision
        # rule (WVT priority 82 fires first).  wiki: GAS_WIKI §8.6
        "CAM_TIMING_RETARDED_MAF": GasReading(
            hc=1200, co=0.6, co2=10.0, o2=3.49, nox=80,  # T-AUD-549: λ 1.130
        ),
        # CAM_TIMING_ADVANCED: escape invalid triangle range (vol_sum >= 14.0)
        # and collision rule.  wiki: GAS_WIKI §8.6
        "CAM_TIMING_ADVANCED": GasReading(
            hc=300, co=0.3, co2=12.5, o2=1.5, nox=20,
        ),
    }

    for fault_name, reading in _MANUAL_PROBES.items():
        entry = ontology["faults"][fault_name]
        dna_gate = entry.get("dna_gate", {})
        if dna_gate.get("field") == "fuel_delivery_type":
            dna = dna_gated if dna_gate.get("value") == "GDI" else dna_default
        elif dna_gate.get("field") == "emissions.egr_equipped":
            dna = dna_gated
        elif dna_gate.get("field") == "emissions.has_catalyst":
            dna = dna_gated
        else:
            dna = dna_default
        chem, _ = classify(reading, dna, engine_state, ontology)
        seen.add(chem.value)

    # 4. CAM_TIMING_RETARDED_MAF (§8.6) is now reachable via the WVT rule
    #    (priority 82, GAS_VOCABULARY §14) implemented in T-P6-3.  Added
    #    manual probe above to ensure it appears in the verdict set.

    # 5. Hand-tuned edge probes for four hard-to-reach signatures
    #    (FLAT_CAMSHAFT, VRDR, WORN_ENGINE, WORN_VALVE_SEALS) whose
    #    boxes are near-subsets of narrower competitors.  Closes T-P5-1d
    #    → T-P6-6.  Each probe is tuned per GAS_WIKI §7.16/§7.17/§7.19/§7.21.
    for reading in iter_edge_probes():
        for dna in (dna_default, dna_gated):
            chem, _ = classify(reading, dna, engine_state, ontology)
            seen.add(chem.value)

    # 6. COOLANT_LEAK_INTERNAL (§8.7) — grammar-gated; requires
    #    block_test_passed=True (chemical block test positive).
    #    T-P8-2 reachability probe.
    coolant_probe = GasReading(hc=450, co=0.15, co2=11.2, o2=2.7, nox=5)  # wiki: GAS_WIKI §8.7
    chem, _ = classify(coolant_probe, dna_default, engine_state, ontology, block_test_passed=True)  # wiki: GAS_WIKI §8.7
    seen.add(chem.value)

    # CAM_TIMING_DIRECTION_UNKNOWN witness (T-AUD-1058): idle-only, inside both cam direction boxes.
    chem, _ = classify(GasReading(hc=400, co=0.4, co2=13.9, o2=2.0, nox=14), dna_default, engine_state, ontology)
    seen.add(chem.value)

    # 7. UNCLASSIFIED witness (T-AUD-549): λ 0.3846 is below every box's λ floor.
    unclassified_probe = GasReading(hc=15000, co=12.0, co2=4.0, o2=0.1, nox=10)
    chem, _ = classify(unclassified_probe, dna_default, engine_state, ontology)
    seen.add(chem.value)

    # 8. Trim-gated: O2_SENSOR_BIASED_LOW (T-AUD-975 separator). Its box lies inside RICH_MIXTURE
    #    (T-AUD-971 R3), so it wins only with fuel trim above +5 %. Box midpoint, NARROWBAND DNA.
    o2_low_probe = GasReading(hc=50, co=4.7, co2=12.2, o2=0.15, nox=50)
    chem, _ = classify(o2_low_probe, dna_default, engine_state, ontology, fuel_trim=15.0)
    seen.add(chem.value)

    # Trim-gated: O2_SENSOR_BIASED_HIGH (T-AUD-1161). Without trim it is always dropped,
    # so it wins only with fuel trim below -5 %. G3 reading, NARROWBAND DNA.
    o2_high_probe = GasReading(hc=30, co=0.05, co2=13.7, o2=2.3, nox=60)
    chem, _ = classify(o2_high_probe, dna_default, engine_state, ontology, fuel_trim=-10.0)
    seen.add(chem.value)

    # 9. High-idle-gated: GDI_INTAKE_VALVE_CARBON (T-AUD-988 correction 2). Claimed only in the deposit-misfire band
    #    with a clearing VALID 2500 RPM reading. Idle λ 1.1337, high idle λ 1.0071; GDI DNA.
    gdi_carbon_probe = GasReading(hc=310, co=0.3, co2=13.0, o2=3.0, nox=300)
    gdi_carbon_high = GasReading(hc=60, co=0.2, co2=14.8, o2=0.3, nox=400)
    chem, _ = classify(gdi_carbon_probe, dna_gated, engine_state, ontology, reading_high=gdi_carbon_high)
    seen.add(chem.value)

    # High-idle-gated: WORN_VALVE_SEALS and WORN_PISTON_RINGS (T-AUD-1160). Idle-only samples name neither wear part;
    # dual-idle probes with a VALID 2500 RPM reading and WIDEBAND DNA reach both leaves.
    wear_dna = _dna(upstream_o2_type="WIDEBAND")
    valve_seals_probe = GasReading(hc=500, co=0.9, co2=13.0, o2=0.2, nox=50)
    valve_seals_high = GasReading(hc=30, co=0.15, co2=15.2, o2=0.1, nox=50)
    chem, _ = classify(valve_seals_probe, wear_dna, engine_state, ontology, reading_high=valve_seals_high)
    seen.add(chem.value)

    piston_rings_probe = GasReading(hc=120, co=0.15, co2=14.0, o2=0.2, nox=50)
    piston_rings_high = GasReading(hc=350, co=0.8, co2=13.0, o2=0.50, nox=50)
    chem, _ = classify(piston_rings_probe, wear_dna, engine_state, ontology, reading_high=piston_rings_high)
    seen.add(chem.value)

    # 10. Trim-gated EXHAUST_AIR_LEAK_UPSTREAM (T-AUD-973, GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK 963-Q14).
    upstream_leak_probe = GasReading(hc=350, co=3.5, co2=11.0, o2=2.5, nox=30)
    chem, _ = classify(upstream_leak_probe, dna, engine_state, ontology, fuel_trim=15.0)
    seen.add(chem.value)

    # T-AUD-506: requires_dtc faults are never matched (gaslab v1 has no DTC input), so they
    # must be exactly the values not emitted.
    dtc_gated = {name for name, entry in ontology["faults"].items() if entry.get("requires_dtc")}
    all_values = set(ChemicalSignature.__members__.values())
    missing = all_values - seen

    assert missing == dtc_gated, (
        f"Only {len(seen)}/{len(all_values)} ChemicalSignature values seen. "
        f"Missing ({len(missing)}): {sorted(v.value for v in missing)}; DTC-gated: {sorted(dtc_gated)}"
    )


# ---------------------------------------------------------------------------
# 7. T-P6-2: catch_all signature flag
# ---------------------------------------------------------------------------


def test_catch_all_flag_present(ontology: dict) -> None:
    """VVT_FAILURE, EVAP_CANISTER_SATURATED, and POA_SIGNATURE each carry
    ``signature_type: catch_all`` in the ontology.

    These three faults have deliberately broad signatures that serve as
    last-resort labels when narrower faults do not match.  The flag tells
    the overlap-detection helpers to skip them when pairing.
    """
    faults = ontology["faults"]

    for name in ("VVT_FAILURE", "EVAP_CANISTER_SATURATED", "POA_SIGNATURE"):
        entry = faults[name]
        assert entry.get("signature_type") == "catch_all", (
            f"{name}: expected signature_type: catch_all, "
            f"got {entry.get('signature_type')!r}"
        )


def test_catch_all_skipped_in_overlap_audit(ontology: dict) -> None:
    """No catch-all fault appears in ``find_uncovered_overlaps`` or
    ``find_overlaps`` output.

    Before the catch-all flag, the three broad faults (VVT_FAILURE,
    EVAP_CANISTER_SATURATED, POA_SIGNATURE) produced up to 75 spurious
    overlap pairs against narrower faults.  After filtering, those 75
    pairs are gone.  The remaining overlaps are non-catch-all pairs
    resolved elsewhere (masking/collision rules, specificity gaps,
    near-identical triple per T-P5-1c).
    """
    catch_all_names = {
        "VVT_FAILURE", "EVAP_CANISTER_SATURATED",
        "POA_SIGNATURE", "SAMPLE_INVALID",
    }

    uncovered = find_uncovered_overlaps(ontology)
    for name_a, name_b in uncovered:
        assert name_a not in catch_all_names, (
            f"catch-all fault {name_a} leaked into find_uncovered_overlaps"
        )
        assert name_b not in catch_all_names, (
            f"catch-all fault {name_b} leaked into find_uncovered_overlaps"
        )

    overlaps = find_overlaps(ontology)
    for name_a, name_b in overlaps:
        assert name_a not in catch_all_names, (
            f"catch-all fault {name_a} leaked into find_overlaps"
        )
        assert name_b not in catch_all_names, (
            f"catch-all fault {name_b} leaked into find_overlaps"
        )
