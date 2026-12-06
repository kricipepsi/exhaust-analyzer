"""T-AUD-96 (fix plan G15, P107): FAULT_VE_SENSOR_SKEW at VE > 85 % (wiki OBDLab §6.4 OW0071, COMLab vocabulary)."""

from obdlab.core import ve_engine


def test_ve_skew_cutoff_is_85() -> None:
    assert ve_engine._CUTOFF_VE_SKEW == 85.0
