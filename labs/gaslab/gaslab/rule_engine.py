"""Rule engine — deterministic graph traversal for GASLab.

Pure functions that walk the YAML ontology, apply validity gates,
reasoning-grammar overrides, bound matching, and differentiator resolution
to produce a single ``(ChemicalSignature, SampleValidity)`` tuple.

Source: ``GAS_WIKI §6`` (validity gates), ``GAS_WIKI §8`` (reasoning grammar),
``GAS_WIKI §7`` (fault atlas).
"""

from __future__ import annotations

from gaslab.audits import _is_catch_all
from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.resolution import _CAM_MAP_CO_FLOOR_2500, _CAM_MAP_HC_MAX_2500, _euro_thresholds, apply_differentiators
from gaslab.validity_gates import sample_validity

_GAS_KEYS: tuple[str, ...] = ("hc", "co", "co2", "o2", "nox", "lambda")
# T-AUD-987: frozen median non-catch-all widths of the shipped ontology at 02fff193 (T-AUD-673 D3
# scale); a box edit no longer rescales every fault
_RANKING_SCALE_WIDTHS: dict[str, float] = {
    "hc": 412.5, "co": 0.55, "co2": 5.0, "o2": 1.45, "nox": 100.0, "lambda": 0.165,
}


def _specificity(name: str, faults: dict) -> float:
    """Total width of a fault's signature ranges — lower is more specific.

    Raw sum across units, so the ppm gases dominate. ``ranking._raw_score`` reads it;
    ``_candidate_rank`` uses ``_ranking_specificity`` instead.
    """
    sig = faults[name]["signature"]
    return sum(
        sig[g]["max"] - sig[g]["min"]
        for g in _GAS_KEYS
    )


def _ranking_specificity(name: str, faults: dict) -> float:
    """Specificity on a unit-free scale — lower is more specific.

    A specific fault sums each gas width over that gas's median width (``_RANKING_SCALE_WIDTHS``),
    so the ppm gases no longer dominate (T-AUD-673 D3, T-AUD-921: LEAN_MISFIRE 86.05 beats
    LEAN_MIXTURE 88.39). A catch-all uses the raw sum on the same scale, ``|K| * sum(w) / sum(m)``,
    which keeps the raw order among catch-alls (POA_SIGNATURE before INCOMPLETE_OXIDATION).

    ``_RANKING_SCALE_WIDTHS`` freezes the medians of the shipped ontology at 02fff193: hc 412.5, co 0.55,
    co2 5, o2 1.45, nox 100, lambda 0.165. A box edit does not move them, so it reorders no other fault (T-AUD-987).
    """
    sig = faults[name]["signature"]
    m = _RANKING_SCALE_WIDTHS
    if _is_catch_all(faults[name]):
        return len(_GAS_KEYS) * _specificity(name, faults) / sum(m.values())
    return sum((sig[g]["max"] - sig[g]["min"]) / m[g] for g in _GAS_KEYS)


def _candidate_rank(name: str, faults: dict) -> tuple[bool, float]:
    """Return final candidate ordering with catch-all signatures last.

    Source: ``GAS_WIKI §7.23`` and ``GAS_WIKI §7.27``.
    """
    return (
        _is_catch_all(faults[name]),
        _ranking_specificity(name, faults),
    )


def _leak_co_floor_waived(reading: GasReading, ontology: dict) -> bool:
    """Return whether air dilution waives the EXHAUST_AIR_LEAK CO floor.

    Air dilution lowers CO with CO2, so below the dilution edge a CO under the floor is no
    evidence against a leak. Source: ``GAS_WIKI §7.7`` and T-AUD-528 463/Q02 (T-AUD-575).
    """
    edge = ontology.get("faults", {}).get(ChemicalSignature.EXHAUST_AIR_LEAK.value, {}).get(
        "co_floor_waiver_co_co2_max", 12.0,  # wiki: GAS_WIKI §7.7; undiluted CO2 at lambda 1.05-1.15 is 12.53-14.31 %
    )
    return reading.co + reading.co2 < edge


def _is_undiluted_lean_mixture(reading: GasReading, engine_state: EngineStateBucket, ontology: dict) -> bool:
    """Return whether a collision-band reading is undiluted lean exhaust, not an exhaust air leak.

    At or above the dilution edge (T-AUD-575) and above the leak box's own CO2 max, a reading inside the
    LEAN_MIXTURE box, in its operating state, is a closed-loop compensated intake leak (GASWIKI-05
    FAULT_LEAN_MIXTURE ``[T-AUD-968: 963-Q06]``, CO 0.1-0.45 % with a lit TWC). Source: T-AUD-971 R4.
    """
    faults = ontology.get("faults", {})
    leak_co2_max = faults.get(ChemicalSignature.EXHAUST_AIR_LEAK.value, {}).get("signature", {}).get(
        "co2", {},
    ).get("max", 13.0)  # wiki: GAS_WIKI §7.7 — low
    sum_valid_max = ontology.get("validity_gates", {}).get("exhaust_gas_triangle", {}).get(
        "sum_valid_max", 17.5,  # wiki: GAS_WIKI §6.1, vocab: GAS_VOCABULARY §10.6
    )
    lean = faults.get(ChemicalSignature.LEAN_MIXTURE.value, {})
    return (
        "signature" in lean
        # T-AUD-971 correction 1: outside the LEAN_MIXTURE state no box takes the reading, so the leak arm keeps it
        and lean.get("operating_state") == engine_state.value
        and not _leak_co_floor_waived(reading, ontology)
        # T-AUD-971 correction 2: undiluted exhaust cannot reach above sum_valid_max (T-AUD-555)
        and reading.co + reading.co2 + reading.o2 <= sum_valid_max
        and reading.co2 > leak_co2_max
        and _signature_matches(lean["signature"], _signature_values(reading))
    )


def _is_low_triangle_exhaust_air_leak(reading: GasReading, ontology: dict) -> bool:
    """Return whether a low-triangle sample matches air-ingress chemistry.

    Source: ``GAS_WIKI §7.7``, ``GAS_WIKI §4.2`` (dilution screen, T-GASA-1) and ``GAS_VOCABULARY §10.1``.
    """
    leak_signature = ontology.get("faults", {}).get(
        ChemicalSignature.EXHAUST_AIR_LEAK.value, {},
    ).get("signature", {})
    hc_bounds = leak_signature.get("hc", {})
    co_bounds = leak_signature.get("co", {})
    o2_bounds = leak_signature.get("o2", {})
    volumetric_sum = reading.co + reading.co2 + reading.o2  # wiki: GAS_WIKI §6.1

    return (
        volumetric_sum < 14.0  # wiki: GAS_WIKI §6.1; GAS_WIKI §7.7 reachability table
        # wiki: GAS_WIKI §4.2 dilution screen — CO + CO2 <= 6 % is a diluted sample, not leak chemistry (T-GASA-1)
        and reading.co + reading.co2 > 6.0
        and reading.hc <= hc_bounds.get("max", 100)  # vocab: GAS_VOCABULARY §10.1 normal_borderline.max
        and (0.0 if _leak_co_floor_waived(reading, ontology) else co_bounds.get("min", 0.1)) <= reading.co <= co_bounds.get("max", 0.5)  # wiki: GAS_WIKI §7.7; floor waived for air dilution (T-AUD-575)
        and reading.o2 > o2_bounds.get("min", 2.0)  # wiki: GAS_WIKI §7.7 — O2 > 2 %
    )


def _is_external_o2_suspect_leak(reading: GasReading, ontology: dict) -> bool:
    """Return whether an EXTERNAL_O2_SUSPECT-band sample matches leak chemistry.

    Source: ``GAS_WIKI §4.4``, ``GAS_WIKI §7.7`` and ``GAS_VOCABULARY §10.1``.
    """
    leak_signature = ontology.get("faults", {}).get(
        ChemicalSignature.EXHAUST_AIR_LEAK.value, {},
    ).get("signature", {})
    hc_bounds = leak_signature.get("hc", {})
    co_bounds = leak_signature.get("co", {})
    o2_bounds = leak_signature.get("o2", {})
    triangle = ontology.get("validity_gates", {}).get("exhaust_gas_triangle", {})
    sum_max = triangle.get("sum_external_o2_max", 18.0)  # wiki: GAS_WIKI §6.1, vocab: GAS_VOCABULARY §10.6
    volumetric_sum = reading.co + reading.co2 + reading.o2

    return (
        16.0 < volumetric_sum <= sum_max  # wiki: GAS_WIKI §4.4 — dilution-evidence floor
        # Bridge TSN 17: CO + CO2 on petrol is about 15 %; air dilution shows below it (RULINGS W1438, T-AUD-555)
        and reading.co + reading.co2 < 15.0
        and reading.hc <= hc_bounds.get("max", 100)  # vocab: GAS_VOCABULARY §10.1
        and (0.0 if _leak_co_floor_waived(reading, ontology) else co_bounds.get("min", 0.1)) <= reading.co <= co_bounds.get("max", 0.5)  # wiki: GAS_WIKI §7.7; floor waived for air dilution (T-AUD-575)
        and reading.o2 > o2_bounds.get("min", 2.0)  # wiki: GAS_WIKI §7.7
    )


def _signature_values(reading: GasReading) -> dict[str, float]:
    """Return the six gas-channel values used for bound matching.

    Source: ``GAS_WIKI §5`` and ``GAS_VOCABULARY §6``.
    """
    return {
        "hc": float(reading.hc),
        "co": reading.co,
        "co2": reading.co2,
        "o2": reading.o2,
        "nox": float(reading.nox),
        "lambda": lambda_chem(reading),
    }


def _signature_matches(signature: dict, values: dict[str, float]) -> bool:
    """Return whether all six gas-channel values sit inside ``signature``.

    Source: ``GAS_WIKI §7``.
    """
    return all(
        signature[gas_key]["min"] <= values[gas_key] <= signature[gas_key]["max"]
        for gas_key in _GAS_KEYS
    )


def _coc_adjust_normal_bounds(
    signature: dict,
    dna: GasLabDnaView,
) -> dict:
    """Return NORMAL_OPERATION signature bounds adjusted for per-vehicle CoC targets.

    Both CoC overrides apply only when ``dna.confidence == "HIGH"`` (GAS_VOCABULARY §11; T-GASA-6).

    When ``target_lambda_v112`` is present, the λ window is centered on
    ``v112 ± 0.005`` (clamped to a sane floor/ceiling). When absent, the
    generic ±0.005 window is kept.

    When ``co_low_idle`` is present, the CO max uses the per-vehicle CoC
    limit instead of the Euro-scaled idle ceiling (``_euro_thresholds``), which always replaces the
    ontology maximum (T-GASA-18).

    Source: ``GAS_VOCABULARY §11``; clamp limits GASWIKI-06A / GASWIKI-05 (F-C2-15).
    """
    _LAMBDA_FLOOR = 0.90   # wiki: GASWIKI-06A §FAULT_VACUUM_REGULATOR_DIAPHRAGM_RUPTURE — λ < 0.90 (CO ~3 %) is a gross rich fault (T-GASA-12, T-AUD-629)
    _LAMBDA_CEILING = 1.15  # wiki: GASWIKI-05 §FAULT_LEAN_MISFIRE — λ > 1.15 is lean misfire (T-GASA-12)

    adjusted = dict(signature)
    high = dna.confidence == "HIGH"  # vocab: GAS_VOCABULARY §11 — per-vehicle bounds override only at HIGH (T-GASA-6, F-C2-8)
    if high and dna.target_lambda_v112 is not None:
        lo = max(dna.target_lambda_v112 - 0.005, _LAMBDA_FLOOR)  # vocab: GAS_VOCABULARY §3
        hi = min(dna.target_lambda_v112 + 0.005, _LAMBDA_CEILING)  # vocab: GAS_VOCABULARY §3
        if lo <= hi:  # target outside the clamp inverts the window: keep the generic one (T-AUD-673 D17)
            adjusted["lambda"] = {"min": lo, "max": hi}
        # wiki: GAS_WIKI §4.7 — CoC certified window [v112 - 0.005, v112 + 0.005]
    adjusted["co"] = dict(signature.get("co", {}))
    adjusted["co"]["max"] = _euro_thresholds(dna).co_idle_ceiling
    # wiki: GASWIKI-02 §2.8 — Euro-scaled idle CO ceiling
    if high and dna.co_low_idle is not None:  # vocab: GAS_VOCABULARY §11
        adjusted["co"]["max"] = dna.co_low_idle
        # vocab: GAS_VOCABULARY §10.2 normal_with_cat — CO ceiling per CoC limit
    return adjusted


def _calibrate_o2_bias_low_bounds(
    signature: dict,
    dna: GasLabDnaView,
    triangle: dict | None = None,
) -> dict:
    """Return O2_SENSOR_BIASED_LOW signature bounds calibrated for wideband.

    Source: ``GAS_WIKI §7.14``.
    """
    if dna.upstream_o2_type and "wideband" in dna.upstream_o2_type.lower():
        adjusted = dict(signature)
        adjusted["co"] = {"min": 5.0, "max": 8.0}  # wiki: GASWIKI-05 §7.14
        adjusted["lambda"] = {"min": 0.77, "max": 0.85}  # wiki: GASWIKI-05 §7.14
        # T-GASA-8 (F-C2-10): CO2 follows from the triangle gate, so CO + CO2 + O2 can sit in [14, 16].
        gate = triangle or {}
        sum_min = gate.get("sum_valid_min", 14.0)  # wiki: GASWIKI-04 §4.1 — VALID triangle sum
        sum_max = gate.get("sum_valid_max", 16.0)  # wiki: GASWIKI-04 §4.1 — VALID triangle sum
        o2_min, o2_max = signature["o2"]["min"], signature["o2"]["max"]
        adjusted["co2"] = {
            "min": round(sum_min - adjusted["co"]["max"] - o2_max, 2),
            "max": round(sum_max - adjusted["co"]["min"] - o2_min, 2),
        }
        return adjusted
    return signature


def _calibrate_o2_bias_high_bounds(
    signature: dict,
    dna: GasLabDnaView,
) -> dict:
    """Return O2_SENSOR_BIASED_HIGH signature bounds calibrated for wideband.

    Source: ``GAS_WIKI §7.15``.
    """
    if dna.upstream_o2_type and "wideband" in dna.upstream_o2_type.lower():
        adjusted = dict(signature)
        adjusted["lambda"] = {"min": 1.12, "max": 1.18}  # wiki: GASWIKI-05 §7.15
        # T-AUD-549: under the full Brettschneider λ the §7.15 box (O2 ≤ 2.0) cannot reach λ 1.12; O2 3.42 reaches 1.18
        adjusted["o2"] = {"min": signature["o2"]["min"], "max": 3.5}  # wiki: 04_inter_gas_grammar_validity_gates.md §4.15
        return adjusted
    return signature


def _high_idle_reads_normal(reading_high: GasReading | None, signature: dict) -> bool:
    """Return whether a 2500 RPM reading, when present, is valid, stoichiometric and not above the idle HC and CO maxima.

    No reading is no evidence against health. Shared by both healthy boxes (T-AUD-1071, T-AUD-1121).
    """
    return reading_high is None or (
        sample_validity(reading_high) != SampleValidity.INVALID
        and reading_high.hc <= signature["hc"]["max"]
        and reading_high.co <= signature["co"]["max"]
        and signature["lambda"]["min"] <= lambda_chem(reading_high) <= signature["lambda"]["max"]
    )


def _is_healthy_without_catalyst(
    reading: GasReading,
    dna: GasLabDnaView,
    entry: dict,
    reading_high: GasReading | None,
    fuel_trim: float | None,
    fuel_trim_high: float | None,
    closed_loop_proven: bool = False,
) -> bool:
    """Return whether a closed-loop car without a catalyst reads as a healthy engine-out sample at warm idle.

    OBDLab must prove closed loop (closed_loop_proven); an upstream O2 sensor alone is no proof (T-AUD-1144). A known
    trim at or beyond the limit compensates a fault. A 2500 RPM reading, when present, must be valid, stoichiometric and
    not above the idle HC and CO maxima.

    Source: ``signature_no_catalyst`` and ``no_catalyst_trim_limit`` in the ontology (T-AUD-1071).
    """
    if dna.has_catalyst or dna.upstream_o2_type.upper() == "NONE" or not closed_loop_proven:
        return False
    if any(trim is not None and abs(trim) >= entry["no_catalyst_trim_limit"] for trim in (fuel_trim, fuel_trim_high)):
        return False
    signature = entry["signature_no_catalyst"]
    if not _high_idle_reads_normal(reading_high, signature):
        return False
    return _signature_matches(signature, _signature_values(reading))


def _matching_fault_candidates(
    reading: GasReading,
    engine_state: EngineStateBucket,
    ontology: dict,
    dna: GasLabDnaView | None = None,
    reading_high: GasReading | None = None,
    fuel_trim: float | None = None,
    fuel_trim_high: float | None = None,
    closed_loop_proven: bool = False,
) -> list[str]:
    """Return ontology fault names whose six-channel signature matches.

    When *dna* carries per-vehicle CoC targets, NORMAL_OPERATION bounds are
    tightened or loosened before matching so the per-vehicle baseline determines
    what counts as normal.

    Source: ``GAS_WIKI §7``.
    """
    faults = ontology.get("faults", {})
    values = _signature_values(reading)
    candidates: list[str] = []
    collision = ontology.get("reasoning_grammar", {}).get("collision_rule", {})
    # T-AUD-974 (correction 1 S2): the box obeys the collision rule's HC gate — at λ >= 1.0 a rich misfire needs HC high
    rich_box_gated = (
        values["lambda"] >= collision.get("rich_lambda_max", 1.0)  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — λ < 1.0
        and reading.hc <= collision.get("rich_ndir_hc_min", 1000)  # wiki: GAS_WIKI §7.6 — HC > 1000 ppm
    )

    for name, entry in faults.items():
        if name == ChemicalSignature.RICH_MISFIRE.value and rich_box_gated:
            continue
        if name in (
            "SAMPLE_INVALID",
            "COOLANT_LEAK_INTERNAL",
            ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM.value,
        ):
            continue  # grammar-gated — requires external context (block_test / fuel_trim) not available in bound matching
        if entry.get("requires_dtc"):
            continue  # T-AUD-506: DTC-gated (EGR_DILUTION_MISFIRE); gaslab v1 has no DTC input — wiki: GASWIKI-06B §FAULT_EGR_DILUTION_MISFIRE
        if entry.get("operating_state") != engine_state.value:
            continue

        sig = entry["signature"]
        if dna is not None:
            if name == "NORMAL_OPERATION":
                sig = _coc_adjust_normal_bounds(sig, dna)
            elif name == "O2_SENSOR_BIASED_LOW":
                sig = _calibrate_o2_bias_low_bounds(
                    sig, dna, ontology.get("validity_gates", {}).get("exhaust_gas_triangle")
                )
            elif name == "O2_SENSOR_BIASED_HIGH":
                sig = _calibrate_o2_bias_high_bounds(sig, dna)
        if name == ChemicalSignature.EXHAUST_AIR_LEAK.value and _leak_co_floor_waived(reading, ontology):
            sig = {**sig, "co": {**sig["co"], "min": 0.0}}  # wiki: GAS_WIKI §7.7 — air dilution lowers CO (T-AUD-575)

        # T-AUD-1121: a healthy idle box also needs the 2500 RPM reading, when given, to read normal
        if (
            _signature_matches(sig, values)
            and (name != "NORMAL_OPERATION" or _high_idle_reads_normal(reading_high, sig))
        ) or (
            name == "NORMAL_OPERATION"
            and dna is not None
            and _is_healthy_without_catalyst(
                reading, dna, entry, reading_high, fuel_trim, fuel_trim_high, closed_loop_proven
            )
        ):
            candidates.append(name)

    return candidates


def _resolve_candidates(
    candidates: list[str],
    reading: GasReading,
    dna: GasLabDnaView,
    ontology: dict,
    engine_state: EngineStateBucket,
    reading_high: GasReading | None = None,
    fuel_trim_high: float | None = None,
) -> list[str]:
    """Apply DNA, physical, and RPM differentiators to matched candidates.

    Source: ``GAS_WIKI §7.19/§7.20``, ``GAS_WIKI §7.23.1``,
    ``GAS_WIKI §7.8/§7.25``.
    """
    return apply_differentiators(
        candidates,
        reading,
        dna,
        ontology,
        engine_state,
        reading_high=reading_high,
        fuel_trim_high=fuel_trim_high,
    )


def _is_upstream_exhaust_air_leak(
    reading: GasReading,
    engine_state: EngineStateBucket,
    ontology: dict,
    fuel_trim: float | None,
) -> bool:
    """Return True when a reading matches an exhaust leak upstream of the O2 sensor.

    An upstream exhaust leak draws air ahead of the upstream O2 sensor; the ECU
    enriches against the false-lean reading, producing simultaneous high CO and
    elevated O2 with positive fuel trim.  Readings above ``rich_ndir_hc_min``
    are excluded so a chased rich misfire (whose O2 spike also drives positive
    trim) falls through to the collision rule's ``RICH_MISFIRE`` branch.

    Source: ``GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK`` (``RULING_963`` 963-Q14);
    ``GAS_WIKI §7.6`` / ``GASWIKI-05 §FAULT_IGNITION_MISFIRE``.
    """
    if fuel_trim is None:
        return False
    upstream = ontology.get("faults", {}).get(ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM.value, {})
    if "signature" not in upstream:
        return False
    if upstream.get("operating_state") != engine_state.value:
        return False
    if fuel_trim < upstream.get("fuel_trim_min", 10.0):  # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK; RULING_963 (963-Q14) — fuel trims +10 to +25 %
        return False
    collision = ontology.get("reasoning_grammar", {}).get("collision_rule", {})
    if reading.hc > collision.get("rich_ndir_hc_min", 1000):  # wiki: GAS_WIKI §7.6 / GASWIKI-05 §FAULT_IGNITION_MISFIRE — chased misfire keeps RICH_MISFIRE
        return False
    return _signature_matches(upstream["signature"], _signature_values(reading))


def _definitive_match(
    reading: GasReading,
    dna: GasLabDnaView,
    engine_state: EngineStateBucket,
    ontology: dict,
    block_test_passed: bool = False,
    reading_high: GasReading | None = None,
    fuel_trim: float | None = None,
    fuel_trim_high: float | None = None,
    validity: SampleValidity | None = None,
) -> tuple[ChemicalSignature, SampleValidity] | None:
    """Return any pre-bound-match definitive traversal result.

    Source: ``GAS_WIKI §6`` and ``GAS_WIKI §8``.
    """
    if _is_low_triangle_exhaust_air_leak(reading, ontology):
        return ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.EXTERNAL_O2_SUSPECT

    sum_valid_max = ontology.get("validity_gates", {}).get("exhaust_gas_triangle", {}).get(
        "sum_valid_max", 17.5,  # wiki: GAS_WIKI §6.1, vocab: GAS_VOCABULARY §10.6
    )
    if (
        fuel_trim is not None
        and _is_external_o2_suspect_leak(reading, ontology)
        # undiluted exhaust cannot reach above sum_valid_max, so only there is the trim split a leak test (T-AUD-555)
        and reading.co + reading.co2 + reading.o2 > sum_valid_max
    ):
        # wiki: GAS_WIKI §4.4
        # vocab: GAS_VOCABULARY §10.8
        if fuel_trim > 8.0:  # vocab: GAS_VOCABULARY §10.8
            return ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.EXTERNAL_O2_SUSPECT
        else:
            return ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID

    if validity is None:  # T-AUD-830: classify() passes its EXTERNAL_O2_SUSPECT upgrade; never recompute it away
        validity = sample_validity(reading)
    if validity == SampleValidity.INVALID:
        return ChemicalSignature.SAMPLE_INVALID, validity

    grammar = ontology.get("reasoning_grammar", {})

    # Coolant intrusion — wiki: GAS_WIKI §8.7 (priority 87)
    coolant = grammar.get("coolant_intrusion_rule", {})
    if (
        reading.co2 <= coolant.get("co2_threshold", 12.0)  # wiki: GAS_WIKI §8.7
        and reading.hc >= coolant.get("hc_threshold", 200.0)  # wiki: GASWIKI-06A coolant row HC 200–400 (T-AUD-629)
        and block_test_passed  # wiki: GAS_WIKI §8.7
    ):
        return ChemicalSignature.COOLANT_LEAK_INTERNAL, validity

    # Masking rule — wiki: GAS_WIKI §8.4 (priority 85)
    masking = grammar.get("masking_rule", {})
    if (
        reading.hc > masking.get("hc_threshold", 1000)  # wiki: GAS_WIKI §8.4
        and reading.o2 > masking.get("o2_threshold", 3.0)  # wiki: GAS_WIKI §8.4
        and reading.nox < masking.get("nox_threshold", 50)  # wiki: GAS_WIKI §8.4
        # T-AUD-974 R3: above the IGNITION_MISFIRE co max the reading goes on to the collision rule (rich misfire)
        and reading.co <= ontology.get("faults", {}).get("IGNITION_MISFIRE", {}).get("signature", {}).get(
            "co", {}
        ).get("max", 2.6)  # wiki: GAS_WIKI §7.4 — CO 0–2.6 %
    ):
        # T-GASA-9 (F-C2-12): §4.8 states no cylinder gate; GASWIKI-05's cylinder count is an estimate only.
        return ChemicalSignature.IGNITION_MISFIRE, validity  # wiki: GASWIKI-04 §4.8 — override any LEAN verdict

    # Cam-timing rule — wiki: GAS_WIKI §8.6 (priority 82)
    wvt = grammar.get("cam_timing_rule", {})
    # T-GASA-4 (F-C2-6): the §4.10 HC > 1000 gate excludes both lean-branch GASWIKI-06B vectors
    # (ADVANCED idle HC 250-600, RETARDED_MAF idle HC 300-900).
    # Below it, down to the 06B floor, the rule fires only on the 2500 RPM confirmation §4.10 names.
    cam_hc_gate = reading.hc > wvt.get("hc_threshold", 1000) or (  # wiki: GAS_WIKI §8.6
        reading_high is not None
        and reading.hc >= wvt.get("hc_atlas_floor", 250)  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_ADVANCED — idle HC 250-600
    )
    if (
        cam_hc_gate
        # T-AUD-829 (673 D9a): the gate opens at the lowest arm floor, the ADVANCED idle O2 1.20 %;
        # each arm below keeps its own O2 band (RETARDED_MAF 2.0-4.5 %, ADVANCED 1.2-2.5 %).
        and reading.o2 >= wvt.get("o2_threshold", 1.2)  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_ADVANCED — idle O2 1.20-2.50 %
        and reading.co > 0.0  # wiki: GAS_WIKI §8.6
    ):
        lchem = lambda_chem(reading)
        maf_hc_ok = reading.hc > wvt.get("hc_threshold", 1000) or (  # wiki: GAS_WIKI §8.6
            reading.hc >= wvt.get("hc_atlas_floor_maf", 300)  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF — idle HC 300-900
        )
        if 2.0 <= reading.o2 <= 4.5 and 1.08 <= lchem <= 1.18 and maf_hc_ok:  # wiki: GAS_WIKI §8.6
            # If reading_high is provided, verify it persists at 2500 RPM
            # high idle vector: O2 1.0-2.5%, lambda 1.03-1.09, HC 150-400, CO 0.10-0.30%, NOx 150-500
            if reading_high is not None:
                lchem_high = lambda_chem(reading_high)
                if (
                    1.0 <= reading_high.o2 <= 2.5  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAF (2500)
                    and 1.03 <= lchem_high <= 1.09
                    and 150 <= reading_high.hc <= 400
                    and 0.10 <= reading_high.co <= 0.30
                    and 150 <= reading_high.nox <= 500
                ):
                    return ChemicalSignature.CAM_TIMING_RETARDED_MAF, validity
            else:
                return ChemicalSignature.CAM_TIMING_RETARDED_MAF, validity
        elif 1.2 <= reading.o2 <= 2.5 and 1.03 <= lchem <= 1.08:  # wiki: GAS_WIKI §8.6
            # If reading_high is provided, verify NOx rises at 2500 RPM
            # high idle vector: O2 0.80-1.80%, lambda 1.01-1.05, HC 100-300, CO 0.15-0.50%, NOx 300-900
            if reading_high is not None:
                lchem_high = lambda_chem(reading_high)
                if (
                    0.80 <= reading_high.o2 <= 1.80  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_ADVANCED (2500)
                    and 1.01 <= lchem_high <= 1.05
                    and 300 <= reading_high.nox <= 900
                    and reading_high.nox > reading.nox  # T-AUD-829 (673 D9b) = resolution.py: NOx rises idle→2500
                    and 100 <= reading_high.hc <= 300
                    and 0.15 <= reading_high.co <= 0.50
                ):
                    return ChemicalSignature.CAM_TIMING_ADVANCED, validity
            else:
                return ChemicalSignature.CAM_TIMING_ADVANCED, validity

    # RPM-differential routes — wiki: GAS_WIKI §7.23.1
    rpm_routed = _resolve_candidates(
        [], reading, dna, ontology, engine_state, reading_high, fuel_trim_high=fuel_trim_high
    )
    if rpm_routed:
        return ChemicalSignature(rpm_routed[0]), validity

    # Upstream exhaust air leak (pre-O2 sensor) — wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK; RULING_963 (963-Q14)
    if _is_upstream_exhaust_air_leak(reading, engine_state, ontology, fuel_trim):
        return ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM, validity

    # Collision rule — wiki: GAS_WIKI §8.5 (priority 80)
    collision = grammar.get("collision_rule", {})
    if (
        # T-GASA-7 (F-C2-9): tier_max is the active DNA-scaled tier — with cat normal_with_cat.max, without mild_rich.max.
        reading.co > (
            collision.get("co_tier_max", 0.3)  # vocab: GAS_VOCABULARY §10.2 normal_with_cat.max — Euro 4 with cat
            if dna.has_catalyst
            else collision.get("co_tier_max_no_cat", 1.5)  # vocab: GAS_VOCABULARY §10.2 mild_rich.max — Euro 1 no-cat
        )
        and reading.o2 > collision.get("o2_threshold", 2.0)  # wiki: GAS_WIKI §8.5
    ):
        if (
            reading.co + reading.co2 < collision.get("leak_co_co2_max", 15.0)  # wiki: GASWIKI-04 §4.9 — CO + CO2 < ~15 %
            and reading.hc <= collision.get("hc_max", 100)  # wiki: GASWIKI-05 FAULT_EXHAUST_AIR_LEAK — HC normal; vocab: GAS_VOCABULARY §10.1 normal_borderline.max
            and not _is_undiluted_lean_mixture(reading, engine_state, ontology)  # T-AUD-971 R4: compensated intake leak
        ):
            return ChemicalSignature.EXHAUST_AIR_LEAK, validity  # T-GASA-2 (F-C2-2): the triangle gate's validity
        lchem = lambda_chem(reading)
        if (
            (
                lchem < collision.get("rich_lambda_max", 1.0)  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — λ < 1.0
                # T-AUD-974 R2 (963-Q10): NDIR under-counts HC, so a rich misfire can read λ up to 1.19, only with HC high
                or (
                    lchem < collision.get("rich_lambda_ndir_max", 1.19)  # wiki: GAS_WIKI §7.6 — NDIR λ 0.89–1.19
                    and reading.hc > collision.get("rich_ndir_hc_min", 1000)  # wiki: GAS_WIKI §7.6 — HC > 1000 ppm
                )
            )
            and reading.co > collision.get("rich_co_min", 0.5)  # wiki: GAS_WIKI §7.6 FAULT_RICH_MISFIRE — CO > 0.5 %
        ):
            return ChemicalSignature.RICH_MISFIRE, validity  # T-GASA-2 (F-C2-2): the triangle gate's validity

    # Rich timing branch rule (Priority 40 fallback) — wiki: GAS_WIKI §4.10, §7.24
    if (
        reading_high is not None
        and 400 <= reading.hc <= 1200
        and 3.5 <= reading.co <= 7.0
        and 0.75 <= lambda_chem(reading) <= 0.88
        and reading.o2 <= 0.5
    ):
        lchem_high = lambda_chem(reading_high)
        co_ceiling = _CAM_MAP_CO_FLOOR_2500
        if (
            # T-GASA-5 (F-C2-7): the same partial-normalisation tell as resolution.py; flat rich is the sensor family.
            lchem_high > lambda_chem(reading)  # wiki: GASWIKI-04 §4.10 — signature PARTIALLY normalises toward 2500 RPM
            and reading_high.co < reading.co  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP — CO falls idle→2500
            and 200 <= reading_high.hc  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (2500)
            and reading_high.hc <= _CAM_MAP_HC_MAX_2500  # wiki: GASWIKI-06B §FAULT_CAM_TIMING_RETARDED_MAP (2500)
            and co_ceiling <= reading_high.co <= 4.5
            and 11.0 <= reading_high.co2 <= 13.0
            and reading_high.o2 <= 0.5
            and 100 <= reading_high.nox <= 400
            and 0.85 <= lchem_high <= 0.95
        ):
            return ChemicalSignature.CAM_TIMING_RETARDED_MAP, validity

    return None


def _separate_o2_bias_high_by_trim(candidates: list[str], fuel_trim: float | None) -> list[str]:
    """Keep O2_SENSOR_BIASED_HIGH only when the fuel trim says the ECU leans the engine.

    A sensor biased high reads false rich, so the ECU leans the mixture and the trim goes negative.
    LEAN_MIXTURE and EXHAUST_AIR_LEAK hold the same lean exhaust: without trim evidence the chemistry
    state wins; a negative trim drops LEAN_MIXTURE; a flat or positive trim drops the sensor fault.
    Source: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH ``[T-AUD-969: 963-Q15]`` (T-AUD-979).
    """
    high = ChemicalSignature.O2_SENSOR_BIASED_HIGH.value
    if high not in candidates:
        return candidates
    if fuel_trim is None:
        lean_states = {ChemicalSignature.LEAN_MIXTURE.value, ChemicalSignature.EXHAUST_AIR_LEAK.value}
        if lean_states.isdisjoint(candidates):
            return candidates
        return [c for c in candidates if c != high]
    if fuel_trim < -5.0:  # wiki: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH [T-AUD-969: 963-Q15] (-5 to -25 % trim)
        return [c for c in candidates if c != ChemicalSignature.LEAN_MIXTURE.value]
    return [c for c in candidates if c != high]


def _separate_egr_evap_by_maf_trim(
    candidates: list[str],
    dna: GasLabDnaView,
    fuel_trim: float | None,
    ontology: dict,
) -> list[str]:
    """Favour EVAP_CANISTER_SATURATED over EGR_STUCK_OPEN on MAF_ONLY engines with strong negative idle trim.

    MAP engines over-fuel on a stuck-open EGR (26:133), a MAF meters the recirculated gas out
    (trade lib 'Diagnostic Dilemmas ... Vacuum Tests.md':259-268), and a loaded canister trims
    strongly negative at idle (26:114).
    """
    egr = ChemicalSignature.EGR_STUCK_OPEN.value
    evap = ChemicalSignature.EVAP_CANISTER_SATURATED.value
    if egr not in candidates or evap not in candidates:
        return candidates
    if dna.air_metering_strategy != "MAF_ONLY" or fuel_trim is None:
        return candidates
    maf_evap_trim_max = ontology["faults"][egr].get("maf_evap_trim_max")
    if maf_evap_trim_max is not None and fuel_trim <= maf_evap_trim_max:
        return [c for c in candidates if c != egr]
    return candidates


def _separate_evap_by_trim_fade(
    candidates: list[str],
    fuel_trim: float | None,
    fuel_trim_high: float | None,
    ontology: dict,
) -> list[str]:
    """Favour EVAP_CANISTER_SATURATED when a strongly negative idle trim fades at 2500 RPM.

    A loaded canister adds a near-fixed vapour flow: the trim error is largest at warm idle and falls toward
    0 % at about 2500 RPM as airflow rises (answer 26:114, 963-Q17, RULING_963; Ford GSB G0000017 cells).
    A steady fuelling fault trims flat across RPM. EGR_STUCK_OPEN stays for the MAF/MAP separator (T-AUD-1060).
    """
    evap = ChemicalSignature.EVAP_CANISTER_SATURATED.value
    if evap not in candidates or fuel_trim is None or fuel_trim_high is None:
        return candidates
    entry = ontology["faults"][evap]
    trim_max = entry.get("evap_idle_trim_max")
    fade_ratio = entry.get("evap_trim_fade_ratio")
    if trim_max is None or fade_ratio is None:
        return candidates
    if fuel_trim <= trim_max and fuel_trim_high >= fuel_trim * fade_ratio:
        keep = {evap, ChemicalSignature.EGR_STUCK_OPEN.value}
        return [c for c in candidates if c in keep]
    return candidates


_CAM_IDLE_OVERLAP: frozenset[str] = frozenset(
    {ChemicalSignature.CAM_TIMING_RETARDED_MAF.value, ChemicalSignature.CAM_TIMING_ADVANCED.value}
)


def _cam_direction_unknown(best: str, candidates: list[str], reading_high: GasReading | None) -> bool:
    """Return True when an idle-only reading lies in both the retarded (MAF) and the advanced cam boxes.

    Idle gases do not give the cam direction (RULING_963 963-Q01/Q05); a 2500 RPM reading does (T-AUD-990,
    resolution timing gate). With no ``reading_high`` and both directions surviving, the rank alone would pick one,
    so the caller emits ``CAM_TIMING_DIRECTION_UNKNOWN`` instead (T-AUD-1058).
    """
    return reading_high is None and best in _CAM_IDLE_OVERLAP and _CAM_IDLE_OVERLAP <= set(candidates)


def _separate_o2_bias_low_by_trim(candidates: list[str], fuel_trim: float | None) -> list[str]:
    """Keep O2_SENSOR_BIASED_LOW only when the fuel trim says the ECU enriches the engine.

    A sensor biased low reads false lean, so the ECU enriches the mixture and the trim goes positive.
    RICH_MIXTURE holds the same rich exhaust: without trim evidence the chemistry state wins; a
    positive trim drops RICH_MIXTURE; a flat or negative trim drops the sensor fault.
    Source: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_LOW ``[T-AUD-969: 963-Q16]`` (T-AUD-975).
    """
    low = ChemicalSignature.O2_SENSOR_BIASED_LOW.value
    rich = ChemicalSignature.RICH_MIXTURE.value
    if low not in candidates:
        return candidates
    if fuel_trim is None:
        if rich not in candidates:
            return candidates
        return [c for c in candidates if c != low]
    # wiki: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_LOW [T-AUD-969: 963-Q16] — box edge λ 0.95 needs at least +5 % fuel;
    # mirrors the -5 % of GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH (-5 to -25 % trim)
    if fuel_trim > 5.0:
        return [c for c in candidates if c != rich]
    return [c for c in candidates if c != low]


def _cranking_signature(reading: GasReading) -> tuple[ChemicalSignature, SampleValidity]:
    """Classify a cranking (will_not_start) sample.  Source: ``GAS_WIKI §4.14``.

    The triangle and dilution gates do not apply: no combustion is the finding.
    A running-engine CO2 contradicts the no-start, so that sample stays invalid.
    """
    if reading.co2 >= 8.0:  # wiki: GAS_WIKI §4.14 — running-engine combustion, not a cranking sample
        return ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID
    return _cranking_state(reading), SampleValidity.VALID


def _cranking_state(reading: GasReading) -> ChemicalSignature:
    """Cranking chemistry by CO, then CO2.  Source: ``GAS_WIKI §4.14``."""
    if reading.co >= 1.5:  # vocab: GAS_VOCABULARY §10.2 clear_rich.min — fuel arrives, does not burn
        return ChemicalSignature.RICH_MISFIRE
    if reading.co2 < 5.0:  # vocab: GAS_VOCABULARY §10.3 total_quench.max — no or too little fuel burns
        return ChemicalSignature.LEAN_MISFIRE
    return ChemicalSignature.INCOMPLETE_COMBUSTION  # some combustion, engine does not run


def classify(
    reading: GasReading,
    dna: GasLabDnaView,
    engine_state: EngineStateBucket,
    ontology: dict,
    block_test_passed: bool = False,
    reading_high: GasReading | None = None,
    fuel_trim: float | None = None,
    fuel_trim_high: float | None = None,
    closed_loop_proven: bool = False,
) -> tuple[ChemicalSignature, SampleValidity]:
    """Run the 5-step diagnostic traversal.

    Source: ``GAS_WIKI §6`` traversal diagram.
    """
    # Step 0: a cranking sample is a no-start sample, not a running-engine one — wiki: GAS_WIKI §4.14
    if engine_state == EngineStateBucket.CRANKING:
        return _cranking_signature(reading)
    # Step 0b: a cold, open-loop sample is outside the warm-engine envelope — vocab: GAS_VOCABULARY §7 (T-AUD-20)
    if engine_state == EngineStateBucket.COLD_OPEN_LOOP_INVALID:
        return ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID

    # Step 1: validity gates — wiki: GAS_WIKI §6
    # wiki: GAS_WIKI §4.4 — leak chemistry inside the VALID band cannot be told from lean exhaust: warn (T-AUD-555)
    external_o2_warning = fuel_trim is not None and _is_external_o2_suspect_leak(reading, ontology)
    validity = sample_validity(reading)
    if external_o2_warning and validity == SampleValidity.VALID:
        validity = SampleValidity.EXTERNAL_O2_SUSPECT

    definitive = _definitive_match(
        reading, dna, engine_state, ontology,
        block_test_passed=block_test_passed,
        reading_high=reading_high,
        fuel_trim=fuel_trim,
        fuel_trim_high=fuel_trim_high,
        validity=validity,
    )
    if definitive is not None:
        return definitive

    # Step 3: fault bound matching — wiki: GAS_WIKI §7
    faults = ontology.get("faults", {})
    candidates = _matching_fault_candidates(
        reading, engine_state, ontology, dna, reading_high, fuel_trim, fuel_trim_high, closed_loop_proven
    )

    # Step 4: resolution — wiki: GAS_WIKI §7.19/§7.20, §7.8/§7.25
    candidates = _resolve_candidates(
        candidates, reading, dna, ontology, engine_state, reading_high, fuel_trim_high=fuel_trim_high
    )

    # T-AUD-979: the fuel trim, not the specificity rank, decides O2_SENSOR_BIASED_HIGH against lean exhaust
    candidates = _separate_o2_bias_high_by_trim(candidates, fuel_trim)
    # T-AUD-975: the fuel trim, not the specificity rank, decides O2_SENSOR_BIASED_LOW against rich exhaust
    candidates = _separate_o2_bias_low_by_trim(candidates, fuel_trim)
    # T-AUD-1068: a strongly negative idle trim that fades at 2500, not the rank, decides EVAP against generic rich states
    candidates = _separate_evap_by_trim_fade(candidates, fuel_trim, fuel_trim_high, ontology)
    # T-AUD-1060: on a MAF engine a strongly negative idle trim, not the rank, decides EVAP against EGR
    candidates = _separate_egr_evap_by_maf_trim(candidates, dna, fuel_trim, ontology)

    # Step 5: emit — wiki: GAS_WIKI §2.3
    if not candidates:
        return ChemicalSignature.UNCLASSIFIED, validity  # rule 8: no box decides the reading (T-AUD-374)

    best = min(candidates, key=lambda n: _candidate_rank(n, faults))
    # T-AUD-1058: idle-only and both cam directions survive -> no rank-only direction
    if _cam_direction_unknown(best, candidates, reading_high):
        return ChemicalSignature.CAM_TIMING_DIRECTION_UNKNOWN, validity
    return ChemicalSignature(best), validity
