"""Slim DNA projection consumed by GASLab.

Declared locally so GASLab has no cross-lab Python imports.
Built by the composition (``apps/wired/wired/composition.py`` ``_build_gas_dna_view``).
Source: ``GAS_WIKI §2.4``.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class GasLabDnaView(BaseModel):
    """The 10-field DNA slice GASLab consumes.

    GASLab does not consume the full ``VehicleDNA``.  COMLab's projector
    hands it this typed slice.  Source: ``GAS_WIKI §1.4`` table.
    """

    model_config = ConfigDict(frozen=True)

    engine_displacement_liters: float = Field(..., gt=0.0)  # wiki: GAS_WIKI §1.4
    cylinder_count: int = Field(..., ge=1, le=16)  # wiki: GAS_WIKI §1.4
    number_of_banks: int = Field(..., ge=1, le=4)  # wiki: GAS_WIKI §1.4
    euro_emission_category: str  # wiki: GAS_WIKI §1.4
    fuel_delivery_type: str  # wiki: GAS_WIKI §1.4
    induction_type: str  # wiki: GAS_WIKI §1.4
    upstream_o2_type: str  # wiki: GAS_WIKI §1.4
    has_catalyst: bool  # wiki: GAS_WIKI §1.4
    egr_equipped: bool  # wiki: GAS_WIKI §1.4
    air_metering_strategy: str = "UNKNOWN"  # consumer: T-AUD-1060 EVAP vs EGR separator (MAF vs MAP)
