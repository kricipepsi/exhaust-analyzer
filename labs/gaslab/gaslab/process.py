"""Public entry point for GASLab.

The ``process`` function is the single public surface of GASLab. It converts
five technician-entered analyser readings plus a slim DNA view into a canonical
``GasLabPayload`` (chemical state) for COMLab. See ``GAS_WIKI §2.1`` for the
contract.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

from gaslab.brettschneider import lambda_chem, lambda_combustion
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasLabPayload, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify
from gaslab.validity_gates import sample_validity

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class GasLabContext:
    """Engine-state + DNA-view bundle consumed by ``process()``.

    Source: ``GAS_WIKI §2.1``.
    """

    dna: GasLabDnaView
    engine_state: EngineStateBucket
    lambda_measured: float | None = None  # wiki: GAS_VOCABULARY §2/§6 — optional technician-entered analyser λ;
                                          # consumer: COMLab perception-contradiction detector (T-FX-7 no-OBD path)
    block_test_passed: bool = False  # wiki: GAS_WIKI §8.7 — chemical block test for combustion gases in coolant
    reading_high: GasReading | None = None  # wiki: GAS_WIKI §8.9 — optional high-idle (2500 RPM) reading (T-GV2-4)
    fuel_trim: float | None = None  # total fuel trim (STFT+LTFT, %) at stabilized idle; consumers: rule_engine leak and O2-bias rules (T-AUD-1043)
    fuel_trim_high: float | None = None  # vocab: GAS_VOCABULARY §10.8 — total fuel trim (STFT+LTFT, %) at 2500 RPM / high idle (T-AUD-1043)
    closed_loop_proven: bool = False  # OBDLab proved closed loop (fuel status CL, trim gate VALID); consumer: rule_engine._is_healthy_without_catalyst (T-AUD-1144)


def process(reading: GasReading, context: GasLabContext) -> GasLabPayload:
    """Run the 5-gas diagnostic pipeline.  Source: ``GAS_WIKI §2.1``."""
    ontology = load_ontology()
    reading_high = context.reading_high
    high_dropped = False
    if reading_high is not None:
        high_validity = sample_validity(reading_high)
        if high_validity == SampleValidity.INVALID:
            logger.warning(
                "Dropping high-idle reading with sample_validity=%s",
                high_validity.value,
            )
            reading_high = None
            high_dropped = True

    chem_state, validity = classify(
        reading, context.dna, context.engine_state, ontology,
        block_test_passed=context.block_test_passed,
        reading_high=reading_high,
        fuel_trim=context.fuel_trim,
        fuel_trim_high=context.fuel_trim_high,
        closed_loop_proven=context.closed_loop_proven,
    )
    # T-AUD-1121: a 2500 RPM sample that was given but dropped as invalid cannot confirm health
    if high_dropped and chem_state == ChemicalSignature.NORMAL_OPERATION:
        chem_state = ChemicalSignature.UNCLASSIFIED
    lambda_val = lambda_chem(reading)
    # Clamp to Pydantic bounds; classify() already gates via chemical_state +
    # sample_validity.  Extreme lambda values (non-starters, ambient-air samples)
    # are a chemical reality but must stay within the payload contract.
    # consumer: COMLab perception-contradiction detector (gated by sample_validity)
    lambda_val = min(max(lambda_val, 0.5), 2.5)  # wiki: 04_inter_gas_grammar_validity_gates.md §4.15
    # T-AUD-1061: combustion λ (HC left out) for the COMLab MW-009 turbo-seal gate (RULING_22_23 023-Q02)
    lambda_comb = min(max(lambda_combustion(reading), 0.5), 2.5)  # wiki: 04_inter_gas_grammar_validity_gates.md §4.15

    high_idle_hc = None
    high_idle_co = None
    high_idle_co2 = None
    high_idle_o2 = None
    high_idle_nox = None
    high_idle_lambda = None

    if reading_high is not None:
        high_idle_hc = reading_high.hc
        high_idle_co = reading_high.co
        high_idle_co2 = reading_high.co2
        high_idle_o2 = reading_high.o2
        high_idle_nox = reading_high.nox
        high_idle_lambda = lambda_chem(reading_high)
        high_idle_lambda = min(max(high_idle_lambda, 0.5), 2.5)  # wiki: 04_inter_gas_grammar_validity_gates.md §4.15

    return GasLabPayload(
        chemical_state=chem_state,
        gas_co=reading.co,
        gas_hc=reading.hc,
        gas_co2=reading.co2,
        gas_o2=reading.o2,
        gas_nox=reading.nox,
        lambda_chem=lambda_val,
        sample_validity=validity,
        lambda_measured=context.lambda_measured,  # T-FX-7: pass-through to COMLab boundary
        high_idle_hc=high_idle_hc,
        high_idle_co=high_idle_co,
        high_idle_co2=high_idle_co2,
        high_idle_o2=high_idle_o2,
        high_idle_nox=high_idle_nox,
        high_idle_lambda=high_idle_lambda,
        lambda_combustion=lambda_comb,
    )
