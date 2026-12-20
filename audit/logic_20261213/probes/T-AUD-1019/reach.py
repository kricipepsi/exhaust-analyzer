"""T-AUD-1019: Survey reachable band of COOLANT_LEAK_INTERNAL in GASLab.

Read-only probe: runs gaslab.process() at STABILIZED_IDLE with
block_test_passed=True over:
  1. The R2 grid (CO2 8.0-13.0 step 0.5, O2 0.0-4.0 step 0.25,
     CO 0.0-2.0 step 0.25, HC 200 and 600).
  2. All head-gasket / coolant-ingress gas readings in labs/gaslab/wiki/ (R3).
  3. All coolant / head-gasket rows in apps/wired/v7/data/cases_petrol_v7.csv (R4).

Writes nothing to disk.
"""

from __future__ import annotations

import csv
import importlib
import re
from pathlib import Path

from gaslab import (
    ChemicalSignature,
    EngineStateBucket,
    GasLabContext,
    GasLabDnaView,
    GasReading,
    process,
)
from gaslab.ontology_loader import load_ontology

REPO_ROOT = Path(__file__).resolve().parents[4]
CORPUS_CSV = REPO_ROOT / "apps" / "wired" / "v7" / "data" / "cases_petrol_v7.csv"

# Baseline Euro 4 warm-idle DNA view matching labs/gaslab/tests/unit/test_process.py
DEFAULT_DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="Euro 4",
    fuel_delivery_type="PORT",
    induction_type="NA",
    upstream_o2_type="WIDEBAND",
    has_catalyst=True,
    egr_equipped=False,
    confidence="HIGH",
)

# Grid axes (T-AUD-1019 R2)
CO2_VALUES: tuple[float, ...] = tuple(8.0 + 0.5 * i for i in range(11))  # 8.0..13.0 step 0.5
O2_VALUES: tuple[float, ...] = tuple(0.25 * i for i in range(17))  # 0.0..4.0 step 0.25
CO_VALUES: tuple[float, ...] = tuple(0.25 * i for i in range(9))  # 0.0..2.0 step 0.25
HC_VALUES: tuple[int, ...] = (200, 600)
GRID_NOX = 20  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL — NOx < 30 ppm

CO_O2_BANDS: tuple[tuple[str, float, float, bool], ...] = (
    ("[0.0, 1.0)", 0.0, 1.0, False),
    ("[1.0, 2.0)", 1.0, 2.0, False),
    ("[2.0, 3.0)", 2.0, 3.0, False),
    ("[3.0, 4.0)", 3.0, 4.0, False),
    ("[4.0, 5.0)", 4.0, 5.0, False),
    ("[5.0, 6.0]", 5.0, 6.0, True),
)

# Wiki head-gasket / coolant-ingress readings (T-AUD-1019 R3)
# Each entry: (label, source_ref, GasReading)
WIKI_READINGS: tuple[tuple[str, str, GasReading], ...] = (
    # 06b_fault_atlas_valvetrain_egr_combustion.md:111 — non-misfire coolant ingress (O2 <= 2.0, CO2 < 11.5, HC 200-400, NOx < 30)
    (
        "06b_coolant_no_misfire_low",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=200, co=0.2, co2=9.5, o2=0.2, nox=5),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    (
        "06b_coolant_no_misfire_mid",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=300, co=0.35, co2=10.5, o2=1.0, nox=15),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    (
        "06b_coolant_no_misfire_high",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=400, co=0.5, co2=11.4, o2=2.0, nox=25),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    # 06b_fault_atlas_valvetrain_egr_combustion.md:111 — coolant misfire regime (O2 > 2 up to ~5.5 dry O2, CO2 < 11.5, HC 200-400, NOx < 30)
    (
        "06b_coolant_misfire_low",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=200, co=0.2, co2=9.5, o2=2.1, nox=5),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    (
        "06b_coolant_misfire_mid",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=300, co=0.35, co2=10.5, o2=3.8, nox=15),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    (
        "06b_coolant_misfire_high",
        "labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111",
        GasReading(hc=400, co=0.5, co2=11.4, o2=5.5, nox=25),  # wiki: GASWIKI-06B §FAULT_COOLANT_LEAK_INTERNAL
    ),
    # 06a_fault_atlas_oil_mechanical.md:109 & 06b:113 — Head-gasket oil-to-cylinder breach at idle
    # (HC 340, CO 0.65, O2 2.6, NOx 18, lambda 1.085; CO2 omitted -> tested across <11.5% low/mid/high and dry-analyser 12.4%)
    (
        "06a_hg_oil_breach_idle_co2_low",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=340, co=0.65, co2=9.5, o2=2.6, nox=18),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_idle_co2_mid",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=340, co=0.65, co2=10.5, o2=2.6, nox=18),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_idle_co2_high",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=340, co=0.65, co2=11.4, o2=2.6, nox=18),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_idle_co2_dry",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=340, co=0.65, co2=12.4, o2=2.6, nox=18),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    # 06a_fault_atlas_oil_mechanical.md:109 & 06b:113 — Head-gasket oil-to-cylinder breach at 2500 RPM
    # (HC 440, O2 2.1, NOx 38, lambda 1.055; CO kept at idle 0.65; CO2 tested at <11.5% low/mid/high and dry 12.6%)
    (
        "06a_hg_oil_breach_2500_co2_low",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=440, co=0.65, co2=9.5, o2=2.1, nox=38),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_2500_co2_mid",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=440, co=0.65, co2=10.5, o2=2.1, nox=38),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_2500_co2_high",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=440, co=0.65, co2=11.4, o2=2.1, nox=38),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
    (
        "06a_hg_oil_breach_2500_co2_dry",
        "labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109",
        GasReading(hc=440, co=0.65, co2=12.6, o2=2.1, nox=38),  # wiki: GASWIKI-06A §CONCEPT_OILBURN_SUBMODES
    ),
)

CORPUS_PATTERN = re.compile(r"COOLANT|head_gasket|HEAD_GASKET|OV-003|MW-003", re.IGNORECASE)


def _band_for(co_plus_o2: float) -> str:
    for label, lo, hi, inclusive_hi in CO_O2_BANDS:
        if inclusive_hi:
            if lo <= co_plus_o2 <= hi + 1e-9:
                return label
        elif lo <= co_plus_o2 < hi - 1e-9:
            return label
    raise ValueError(f"CO+O2 value out of expected bands: {co_plus_o2}")


def run_grid(ctx: GasLabContext) -> tuple[int, int]:
    """Run the R2 grid and print per-(CO2, CO+O2 band) COOLANT_LEAK_INTERNAL counts."""
    hits: dict[tuple[float, str], int] = {}
    totals: dict[tuple[float, str], int] = {}
    total_hits = 0
    total_points = 0

    for co2 in CO2_VALUES:
        for o2 in O2_VALUES:
            for co in CO_VALUES:
                band = _band_for(co + o2)
                for hc in HC_VALUES:
                    reading = GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=GRID_NOX)
                    payload = process(reading, ctx)
                    key = (co2, band)
                    totals[key] = totals.get(key, 0) + 1
                    total_points += 1
                    if payload.chemical_state == ChemicalSignature.COOLANT_LEAK_INTERNAL:
                        hits[key] = hits.get(key, 0) + 1
                        total_hits += 1

    print("=== GRID: COOLANT_LEAK_INTERNAL hits / total by (CO2, CO+O2 band) ===")
    band_labels = [b[0] for b in CO_O2_BANDS]
    header = "CO2  | " + " | ".join(f"{b:>10}" for b in band_labels) + " |   ROW_TOTAL"
    print(header)
    print("-" * len(header))
    for co2 in CO2_VALUES:
        row_hits = 0
        row_tot = 0
        cells: list[str] = []
        for b in band_labels:
            h = hits.get((co2, b), 0)
            t = totals.get((co2, b), 0)
            row_hits += h
            row_tot += t
            cells.append(f"{h:>3}/{t:<3}   ")
        print(f"{co2:4.1f} | " + " | ".join(cells) + f" | {row_hits:>4}/{row_tot:<4}")
    print()
    return total_hits, total_points


def run_wiki_readings(ctx: GasLabContext) -> None:
    """Run all R3 wiki head-gasket / coolant-ingress readings."""
    print("=== WIKI READINGS (R3, block_test_passed=True) ===")
    for label, source_ref, reading in WIKI_READINGS:
        payload = process(reading, ctx)
        tri = reading.co + reading.co2 + reading.o2
        print(
            f"WIKI {label} | {source_ref} | "
            f"HC={reading.hc} CO={reading.co:.2f} CO2={reading.co2:.1f} O2={reading.o2:.2f} NOx={reading.nox} "
            f"tri={tri:.2f} | validity={payload.sample_validity.value} | state={payload.chemical_state.value}"
        )
    print()


def run_corpus_cases(ctx_block_true: GasLabContext, ctx_block_false: GasLabContext) -> None:
    """Run all R4 corpus coolant / head-gasket cases."""
    print("=== CORPUS CASES (R4) ===")
    with CORPUS_CSV.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            exp_match = any(
                CORPUS_PATTERN.search(row.get(col, ""))
                for col in ("expected_fault_family", "expected_fault_code", "expected_state")
            )
            lib_match = bool(CORPUS_PATTERN.search(row.get("library_conclusion", "")))
            if not (exp_match or lib_match):
                continue

            reading = GasReading(
                hc=int(float(row["gas_hc"])),
                co=float(row["gas_co"]),
                co2=float(row["gas_co2"]),
                o2=float(row["gas_o2"]),
                nox=int(float(row["gas_nox"])),
            )
            res_true = process(reading, ctx_block_true)
            res_false = process(reading, ctx_block_false)
            tri = reading.co + reading.co2 + reading.o2
            expected_label = (
                f"{row['expected_fault_code']}/{row['expected_fault_family']}"
                f" (lib={row['library_conclusion']})"
            )
            print(
                f"CASE {row['case_id']} | expected={expected_label} | "
                f"HC={reading.hc:.0f} CO={reading.co:.2f} CO2={reading.co2:.1f} O2={reading.o2:.2f} NOx={reading.nox:.0f} "
                f"tri={tri:.2f} csv_block_test={row['gas_block_test_passed']} | "
                f"validity={res_true.sample_validity.value} | "
                f"state_bt_true={res_true.chemical_state.value} | "
                f"state_bt_false={res_false.chemical_state.value}"
            )


def main() -> None:
    # gaslab.process() parses gas_lab_ontology.yaml on every call (~100 ms/call,
    # ~360 s across 3,366 grid points, exceeding the 120 s verification timeout).
    # Load the real ontology once and reuse it across read-only process() calls.
    ontology = load_ontology()
    process_mod = importlib.import_module("gaslab.process")
    orig_loader = process_mod.load_ontology
    setattr(process_mod, "load_ontology", lambda _path=None: ontology)
    try:
        ctx_true = GasLabContext(
            dna=DEFAULT_DNA,
            engine_state=EngineStateBucket.STABILIZED_IDLE,
            block_test_passed=True,
        )
        ctx_false = GasLabContext(
            dna=DEFAULT_DNA,
            engine_state=EngineStateBucket.STABILIZED_IDLE,
            block_test_passed=False,
        )
        hits, total = run_grid(ctx_true)
        run_wiki_readings(ctx_true)
        run_corpus_cases(ctx_true, ctx_false)
        print(f"TOTAL reaching COOLANT_LEAK_INTERNAL: {hits} of {total}")
    finally:
        setattr(process_mod, "load_ontology", orig_loader)


if __name__ == "__main__":
    main()
