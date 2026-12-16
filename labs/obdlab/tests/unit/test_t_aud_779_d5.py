"""T-AUD-914: OBDLab declares no orphan ObdEmissionsView (T-AUD-779 D5).

egr_equipped reaches DTCLab through DtcEmissionsView; OBDLab had no reader for its copy.
"""

from __future__ import annotations

import obdlab.schemas
import obdlab.schemas.dna_view


def test_schemas_package_has_no_obd_emissions_view():
    assert not hasattr(obdlab.schemas, "ObdEmissionsView")
    assert "ObdEmissionsView" not in obdlab.schemas.__all__


def test_dna_view_module_has_no_obd_emissions_view():
    assert not hasattr(obdlab.schemas.dna_view, "ObdEmissionsView")
