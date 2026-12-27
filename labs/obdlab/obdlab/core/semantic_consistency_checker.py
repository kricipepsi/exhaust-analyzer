"""Semantic consistency checker — Physics Gate 2 and the thermal gate per OBDLab_KG_Wiki.md §4.

Applies after §3 PID validation and before §10-§12 computation.
Raises SemanticConsistencyError on Physics Gate violations.
Source: OBDLab_KG_Wiki.md §4, §4.1.
"""

import logging
from typing import Any

from obdlab.core.exceptions import SemanticConsistencyError
from obdlab.schemas.dna_view import ObdLabDnaView
from obdlab.schemas.vocabulary import FuelSystemStatus, RpmStateBucket

logger = logging.getLogger(__name__)

_CUTOFF_ECT_COLD = 75         # wiki: §4.1 — thermal gate cutoff (°C)
_CUTOFF_ECT_CLOSED = 80       # wiki: §4 — closed-loop expected threshold (°C)


class SemanticConsistencyChecker:
    """Enforces Physics Gate 2 (§4) and the thermal gate (§4.1).

    Run after PIDIngestionValidator.validate_and_convert() and before
    O2Normalizer / TrimVectorAggregator.
    """

    def evaluate(
        self, sanitized_pids: dict, dna_view: ObdLabDnaView | None,
    ) -> dict[str, Any]:
        """Run all consistency gates and return a result dict.

        Physics Gate 2 raises on violation. Thermal gate sets internal
        state only.

        Returns:
            rpm_state_bucket_override: RpmStateBucket | None
            engine_warmed: bool
        """
        rpm_override, engine_warmed = self._thermal_gate(sanitized_pids)

        self._physics_gate_2(sanitized_pids)

        return {
            "rpm_state_bucket_override": rpm_override,
            "engine_warmed": engine_warmed,
        }

    # ------------------------------------------------------------------
    # Physics_Gate_2 — closed loop expected above 80 °C
    # ------------------------------------------------------------------

    def _physics_gate_2(self, sanitized_pids: dict) -> None:
        """Gate 2: closed loop should be active at engine temperature — wiki: §4.

        coolant_temp_c >= 80 AND fuel_sys_status == "Open_Loop_Cold"
        → SemanticConsistencyError.
        ECU must enter closed loop by ~70 °C.
        """
        ect: float | None = sanitized_pids.get("coolant_temp_c")
        fuel_status = self._get_fuel_status(sanitized_pids)

        if ect is None or fuel_status is None:
            return

        if ect >= _CUTOFF_ECT_CLOSED and fuel_status == FuelSystemStatus.OL:
            raise SemanticConsistencyError(  # noqa: TRY003
                f"Physics_Gate_2: ECT={ect}°C but fuel system is "
                f"still {fuel_status.value if isinstance(fuel_status, FuelSystemStatus) else fuel_status} — closed loop should be active"
            )


    # ------------------------------------------------------------------
    # Thermal gate (§4.1)
    # ------------------------------------------------------------------

    def _thermal_gate(self, sanitized_pids: dict) -> tuple[RpmStateBucket | None, bool]:
        """Thermal gate — wiki: §4.1.

        ECT < 75 °C → set rpm_state_bucket = COLD_OPEN_LOOP_INVALID,
        block downstream trim/lambda/VE analytics, engine_warmed = false.

        Returns (rpm_state_bucket_override, engine_warmed).
        """
        ect: float | None = sanitized_pids.get("coolant_temp_c")

        if ect is None:  # T-AUD-841: no ECT, no proof of a warm engine (as AnalyticsPreconditions: ENGINE_COLD)
            return (RpmStateBucket.COLD_OPEN_LOOP_INVALID, False)

        if ect < _CUTOFF_ECT_COLD:
            return (RpmStateBucket.COLD_OPEN_LOOP_INVALID, False)

        return (None, True)

    # ------------------------------------------------------------------
    # Fuel system status helper
    # ------------------------------------------------------------------

    def _get_fuel_status(self, sanitized_pids: dict) -> FuelSystemStatus | None:
        """Helper to get and coerce fuel system status to FuelSystemStatus enum."""
        fuel_status = sanitized_pids.get("fuel_system_status")
        if fuel_status is None:
            fuel_status = sanitized_pids.get("fuel_sys_status")
        return FuelSystemStatus.from_wire(fuel_status)

